#!/usr/bin/env bash
# One command to publish: build, check, upload both Cloudflare Pages projects, then test the live site.
#   site/scripts/deploy-prod.sh            site + pictures
#   site/scripts/deploy-prod.sh --mcp      also the MCP Worker (mcp/)
# Needs: `npx wrangler login` done once; Node 24; the pictures present (git lfs pull). Run from anywhere.
set -euo pipefail
SITE="$(cd "$(dirname "$0")/.." && pwd)"
export SITE_URL=https://four-suns.pages.dev PUBLIC_INDEXING=true PUBLIC_IMG_BASE=https://four-suns-img.pages.dev WRANGLER_HIDE_BANNER=true
cd "$SITE"
npx astro build && node scripts/link-images.mjs && node scripts/pagefind.mjs
node scripts/prepare-pages.mjs        # splits dist into the site and the pictures (20,000 files per project)
node scripts/check.mjs                # links, API and content checks: stops here if anything fails
TMP="$(mktemp -d)"; cd "$TMP"          # wrangler must not run inside site/ (it would rewrite package.json)
npx wrangler pages deploy "$SITE/dist-img.nosync" --project-name four-suns-img --branch main --commit-dirty=true
npx wrangler pages deploy "$SITE/dist-pages.nosync" --project-name four-suns --branch main --commit-dirty=true
if [ "${1:-}" = "--mcp" ]; then (cd "$SITE/../mcp" && npx wrangler deploy); fi
sleep 20                               # let the edge catch up before testing
node "$SITE/scripts/qa-prod.mjs" https://four-suns.pages.dev "$TMP/qa"
echo "QA screenshots and report: $TMP/qa"
