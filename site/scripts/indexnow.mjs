// Tell Bing, Yandex and other IndexNow engines about every page in the sitemap (no account needed).
// The key is the name of the 32-hex .txt file in site/public/ (its content is the same key, hosted at the site root).
//   node site/scripts/indexnow.mjs [https://four-suns.pages.dev]
import { readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
const BASE = (process.argv[2] || "https://four-suns.pages.dev").replace(/\/$/, "");
const pub = fileURLToPath(new URL("../public/", import.meta.url));
const keyFile = readdirSync(pub).find((f) => /^[0-9a-f]{32}\.txt$/.test(f));
if (!keyFile) { console.error("no IndexNow key file in site/public/"); process.exit(1); }
const key = keyFile.replace(".txt", "");
const sm = await (await fetch(BASE + "/sitemap.xml")).text();
const urlList = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const body = { host: new URL(BASE).host, key, keyLocation: `${BASE}/${keyFile}`, urlList };
for (let k = 1; k <= 4; k++) {
  const r = await fetch("https://api.indexnow.org/IndexNow", { method: "POST", headers: { "Content-Type": "application/json; charset=utf-8" }, body: JSON.stringify(body) });
  if (r.status === 200 || r.status === 202) { console.log(`IndexNow: ${urlList.length} urls accepted (HTTP ${r.status})`); process.exit(0); }
  console.log(`attempt ${k}: HTTP ${r.status} ${(await r.text()).slice(0, 100)}`); await new Promise((s) => setTimeout(s, 25000));
}
process.exit(1);
