#!/usr/bin/env node
// Four Suns MCP server: read-only access to the civilisation design for AI agents. Everything comes from the site's
// static API (/api/v1/...), so the server has no data of its own and is always as current as the site it points at.
//
//   node server.mjs                       stdio (any MCP client)
//   node server.mjs --http 8787           Streamable HTTP at http://localhost:8787/mcp
//   FOUR_SUNS_URL=https://<site> node server.mjs    the site to read (default http://localhost:4321)
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { createServer } from "node:http";
import { makeServer } from "./core.mjs";

const BASE = (process.env.FOUR_SUNS_URL || "http://localhost:4321").replace(/\/$/, "");
const build = () => makeServer(BASE);

const httpAt = process.argv.indexOf("--http");
if (httpAt > -1) {
  const port = Number(process.argv[httpAt + 1] || 8787);
  createServer(async (req, res) => {
    res.setHeader("Access-Control-Allow-Origin", "*");
    res.setHeader("Access-Control-Allow-Headers", "*");
    res.setHeader("Access-Control-Expose-Headers", "Mcp-Session-Id");
    if (req.method === "OPTIONS") { res.writeHead(204).end(); return; }
    if (!req.url?.startsWith("/mcp")) { res.writeHead(404).end("Four Suns MCP: POST /mcp"); return; }
    let body = "";
    for await (const c of req) body += c;
    const server = build();
    const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined }); // stateless: one request, one server
    res.on("close", () => { transport.close(); server.close(); });
    await server.connect(transport);
    await transport.handleRequest(req, res, body ? JSON.parse(body) : undefined);
  }).listen(port, () => console.error(`Four Suns MCP on http://localhost:${port}/mcp (reading ${BASE})`));
} else {
  await build().connect(new StdioServerTransport());
}
