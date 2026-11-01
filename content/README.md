# content/: the Four Suns encyclopedia as structured data (schema v1)

Plan and schema: `docs/17-web-encyclopedia.md`. This folder feeds three outputs: the static website (`site/`), the static
API for bots, and the ebooks (`ebook/`).

**Phase 1 (now):** content/ is generated from the canon and bible sources, but any file may be edited by hand once it
carries `edited: true` (front matter of a .md, top-level key of a .json object, or on the entries of glossary.json). The
exporter never overwrites or prunes an edited file; it records the export it was edited from in `content/.upstream/` and
prints a NOTICE when the sources have moved on, so the editor can merge (`--merge` for a key-level 3-way merge, then
`--rebase <path>`). See `EDITING.md` for the reader edition of 31 Oct 2026.
**Phase 2:** content/ becomes the single source of truth. The exporter is then retired and edits happen here.

## Regenerate and check

```
python3 scripts/export_content.py          # rewrites content/ from today's sources (about 15 s; files are rewritten only when they change)
python3 scripts/export_content.py --merge  # after editing content/panels/<wid>.json: carries the panel texts into edited figure files
python3 scripts/check_content_parity.py    # content/ vs bible/pub/<wid>.html and a fresh render of today's sources; must PASS
                                           # (edited files are compared through their upstream copy and listed, not counted)
```

Sources read (never written): `bible/build.py` (world data, cards, grades), `bible/enc_sections.json` (sections, chapters,
leads, labels, glossary), `bible/build_enc.py` (run as-is, so every figure lands in the same section, group and order as in the
encyclopedia), `renders/current/`, `canon/<folder>/`, `maps/out/` (4K masters), `reviews/grades_aplus_<wid>.json`, caption
specs in `work/**/*.json`, the long-form canon files, `canon/<folder>/world_states.json` and `city_plan.json`.
A signature cache for the master matching lives in `work/_export_cache/` (disposable).

## Files

| Path | What it is |
|---|---|
| `site.json` | Title, intro, how to read, credits, image note, general canon notes, world order, chapters (id, title, lead, section ids), sections (id, title, chapter, default groups, textual). |
| `glossary.json` | Terms: id, term, world (id or null), definition, see_also (ids of terms named in the definition). |
| `worlds/<wid>/world.json` | One world: name, universe, turning point {year, text}, capital, core, tension, accent, pattern, lead, infobox rows, infobox figures (map, fact board, hero), section order, long-form ids, canon notes (attested / invented), the 2035 dress code (`people_note`), review notes, grades summary, still to make, kit status. |
| `worlds/<wid>/sections/<sid>.md` | One section: YAML front matter {id, world, title, chapter, order, textual, groups [{name, lead, row, figures [fid]}], longform [lid], to_make} and the section lead as Markdown. |
| `worlds/<wid>/longform/<lid>.md` | The long texts: `factbook`, `geopolitics`, `story` (story engine), `timeline`. Front matter {id, world, title, lead, sources}; body = the canon Markdown verbatim. |
| `figures/<wid>/<fid>.json` | One image: section, group, title, caption, kind, form (photo, photo-grid, plate, map), rows, cols, cells [{n, label, text, pending_rerender?}] (text = the reader caption of the panel, from `panels/`), master {path, width, height} (the 4K file, repo-relative), bible_url (what the current encyclopedia shows), alt text, grade, credits {made_with, date}, tags. |
| `panels/<wid>.json` | Hand-written source of the panel captions: {schema, world, figures {fid: [{n, label, text, basis (canon or conservative), source, pending_rerender}]}, mismatch}. The exporter copies text and pending_rerender into the figure cells (edited figures through NOTICE and `--merge`, which merges cells panel by panel); never generated or pruned. See docs/17, "Panel captions". |
| `geo/<wid>/` | `world_states.json` and `city_plan.json`, copied from canon (the cartographer's GeoJSON export will join them). |

Worlds: `mexica`, `inca`, `maya`, `haud` (canon folder `haudenosaunee`). Ids are stable slugs (world + kind + title), so URLs
and API paths never depend on order; the exporter fails if two figures would get the same id.

## Known, intentional differences from the current encyclopedia

- 63 grids (Mexica 20, Maya 20, Haudenosaunee 23) carry panel labels that the encyclopedia does not list (they exist only as
  captions drawn into the image). content/ takes them from the caption spec (`labels_from` says which), so alt text and the
  site can use them. The parity check reports these and does not count them.
- When `bible/pub` is older than its sources, the parity check reports "pub stale" items (on 31 Oct: the Maya and
  Haudenosaunee turning-point years and an edit to the Mexica factbook). content/ follows the sources.
