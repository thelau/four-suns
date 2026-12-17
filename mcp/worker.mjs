// Four Suns MCP server as a Cloudflare Worker: Streamable HTTP at POST /mcp, stateless, read-only.
// It reads the site's static API (FOUR_SUNS_URL), so it holds no data and no secrets.
// Rate limit: 60 requests a minute per visitor (Workers rate-limit binding RATE; an in-memory counter if the binding is absent).
import { WebStandardStreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js";
import { makeServer } from "./core.mjs";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "*",
  "Access-Control-Expose-Headers": "Mcp-Session-Id, Retry-After",
};
const MAX_BODY = 64 * 1024;
const local = new Map(); // fallback limiter: ip -> [window start, count]
const LIMIT = 60;

async function allowed(env, ip) {
  if (env.RATE) { try { return (await env.RATE.limit({ key: ip })).success; } catch { /* fall through */ } }
  const now = Date.now(), w = local.get(ip);
  if (!w || now - w[0] > 60000) { if (local.size > 5000) local.clear(); local.set(ip, [now, 1]); return true; }
  return ++w[1] <= LIMIT;
}
const reply = (body, status = 200, extra = {}) => new Response(typeof body === "string" ? body : JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": typeof body === "string" ? "text/plain; charset=utf-8" : "application/json", ...extra } });
const rpcError = (status, message, extra) => reply({ jsonrpc: "2.0", error: { code: -32000, message }, id: null }, status, extra);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (url.pathname === "/" || url.pathname === "") return reply(`Four Suns MCP server (read-only). Connect an MCP client with Streamable HTTP to ${url.origin}/mcp\nDocs: ${env.FOUR_SUNS_URL}/agents/\n`);
    if (url.pathname !== "/mcp") return reply("Not found. POST /mcp\n", 404);
    if (request.method !== "POST") return rpcError(405, "Method not allowed: this server is stateless, use POST.", { Allow: "POST, OPTIONS" });
    const ip = request.headers.get("CF-Connecting-IP") || "unknown";
    if (!(await allowed(env, ip))) return rpcError(429, `Rate limit: ${LIMIT} requests a minute. Try again shortly.`, { "Retry-After": "30" });
    const text = await request.text();
    if (text.length > MAX_BODY) return rpcError(413, "Request too large.");
    const server = makeServer(env.FOUR_SUNS_URL || "https://four-suns.pages.dev");
    const transport = new WebStandardStreamableHTTPServerTransport({ sessionIdGenerator: undefined, enableJsonResponse: true });
    await server.connect(transport);
    const res = await transport.handleRequest(new Request(request.url, { method: "POST", headers: request.headers, body: text }));
    const h = new Headers(res.headers); for (const [k, v] of Object.entries(CORS)) h.set(k, v);
    return new Response(res.body, { status: res.status, headers: h });
  },
};
