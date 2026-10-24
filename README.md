# Four Suns — production repo

Anthology mockumentary: four parallel universes in 2035 where one Indigenous civilisation was never conquered
(Mexica, Inca, Maya, Haudenosaunee). This repo holds the canon, prompts, reviews, renders, maps and the Visual Bible.

## First run on the Mac
```bash
# 1. Put the repo OUTSIDE iCloud Drive (git + iCloud corrupts .git):
mkdir -p ~/Projects && mv ~/Downloads/four-suns ~/Projects/ && cd ~/Projects/four-suns
# 2. Python deps
python3 -m pip install pillow numpy opencv-python shapely matplotlib playwright && python3 -m playwright install chromium
# 3. Git + LFS (images go to LFS; see .gitattributes)
brew install git-lfs && git lfs install
git init && git add . && git commit -m "Four Suns: handover from claude.ai session, 24 Oct 2026"
# optional backup: gh repo create four-suns --private --source . --push   (check your LFS storage quota)
# 4. Lossless PNG masters (optional; ~15 MB each)
python3 scripts/download_renders.py --current      # what the Bible uses now
# 5. Start Claude Code in this folder
claude          # then type: /status
```
For iCloud, sync an exported copy (bible/four-suns-visual-bible.html + renders/current), not the repo itself.

## Where things are
Start with CLAUDE.md (project memory) and STATUS.md (where we are + next actions).
- Visual Bible: bible/four-suns-visual-bible.html (open in a browser; self-contained) — published copy:
  https://claude.ai/artifact/7JHkSgwNJEtGvPZkzMFvcL
- Every image the Bible uses now: renders/current/<world>/<slot>.jpg (4K) and <slot>_captioned.jpg
- Canon per world: docs/canon/<world>.md
- Renders history: renders/manifest.json (ids by round; all hosted on Krea)
