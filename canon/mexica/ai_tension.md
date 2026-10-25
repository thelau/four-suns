# Mexica — "Is AI the end of the Fifth Sun?" (AI, devices and media in 2035)

Expert panel, 25 Oct 2026: historian of Nahua belief and the tonalpohualli, futurist / AI-ethics designer, production
designer, urban planner, fashion/textile. Roadmap must-have "AI, devices and media in 2035" (docs/07-roadmap.md, Mexica).
Render job: `work/r38/jobs.json` key `mex_ai_grid` (3x3, 16:9, 4K, max, opaque; refs = everyday wardrobe sheet
30fa30e0 + Mexica ornament sheet; prompt 3,192 chars). Captions: `work/r38/caption.json`. Not rendered yet.

## The argument in one paragraph (historian + futurist)

The Fifth Sun is Nahui Ollin, 4 Movement, and it ends in earthquakes. In the Legend of the Suns the earlier suns rose and
fell through the rivalry of Tezcatlipoca and Quetzalcoatl, and Tezcatlipoca's name means "smoking mirror". The 2035 Mexica
call every screen a tezcatl, a mirror (script board, shop mark `shop_devices`). So when the AI speaks, it speaks out of a
smoking mirror. The panel kept that literal: an active AI shows a slow smoke-grey shimmer drifting in black glass. Then
there is the Nahuatl verb *pohua*, which means both "to count" and "to read". The tonalpohualli is the "count of days", and
the tonalpouhqui is the "day-counter", who in Sahagún (Book 4) read the tonalamatl to choose a newborn's naming day.
The 2035 quarrel turns on that one verb. The machine may count. Does it also read? The paradox the episode needs is that
the same AI the elders distrust is the one that warns the city of the earthquake that will end the Sun. The guardian and
the threat are one mirror.

## Canon decisions (binding; also in docs/canon/mexica.md and spec.json canon_changes)

1. **The AI has no body and no face.** It shows up as (a) the obsidian mirror, (b) the data halls on the dike, (c) a voice.
   It is never a humanoid robot, an on-screen face, an avatar or a hologram. Robots are tools shaped by their task: low,
   tracked or amphibious, with arms and scoops.
2. **Smoking mirror state.** When the AI is speaking or working, a slow smoke-grey shimmer drifts across the black glass.
   Otherwise screens show plain soft colour. In renders every screen is a plain glowing panel. The legible UI (day sign +
   dots for the date, speech scroll `way_info` for the AI's voice, Ollin for alerts) is composited in code from
   `canon/mexica/glyphs/` later.
3. **The pohua rule (2035 federal law, working name "the law of the count"; Nahuatl name left to a consultant).** AI may
   *count*: calendar arithmetic, the xiuhpohualli/tonalpohualli correlation, forecasts, logistics and the earthquake
   warning. Only a human tonalpouhqui may *read*: a child's naming day, marriage days, a merchant's departure day, the New
   Fire. AI day-sign booths in the markets sit in the grey zone, and they are the scandal of 2035 that the council is
   hearing.
4. **Housing.** The federal AI runs in public data halls built into the stone dike that holds back saline Lake Texcoco
   (successor to the 1449 albarradón). They are long, low, base-isolated halls with talud walls of tezontle, solar roofs and
   bronze louvre vents. They are cooled with saline lake water through heat exchangers, never with fresh drinking water.
   Their warm outflow heats the tecuitlatl (spirulina) raceways. The halls are open to calpolli auditors. Never a glass
   box, a pyramid or a tower.
5. **Devices.** Every screen is a mirror: polished black obsidian glass in a cream ceramic or carved-wood rim, sometimes
   with a carved xicalcoliuhqui band. The household mirror is round and sits in a wall niche in the kitchen, never on the
   household altar (the household keeps the count and the gods apart). Handhelds are palm-size and worn on a woven cord
   at the chest, the way Tezcatlipoca wears his mirror. Optional detail (not prompted): earbuds are small ear-spool discs.
6. **Who objects, who supports.** Objectors: the tonalpouhque (reading is a human office), temple priests and elders (the
   count belongs to the Sun, not to the mirror), calpolli councils (neighbourhood data and audits) and the Tlaxcallan
   members (a Mexica-run federal AI). Supporters: seismic engineers and civil wardens (early warning saves lives), pochteca
   merchants (trade forecasts) and the young. The debate is public: in the council, in the temple, on the news.
7. **Earthquake early warning.** This is the AI's most trusted job. At an alert every mirror and every public panel turns
   the Ollin colours, red and turquoise, in a two-fold pattern (never four-fold). Trains stop, water-buses hold at the
   quay, and crowds walk in practised lines to jade-lit assembly plazas. The Ollin glyph itself is composited later.
8. **Priests, 2035 (provisional until the Religion grid).** Tlamacazque wear a black sleeveless xicolli jacket over a cream
   tunic, with hair pinned up or short. No black body paint and no long matted hair, so nothing reads as a 1500s
   re-enactment.
9. **Council seats.** Councillors sit on high-backed woven icpalli seats (the Codex Mendoza seat of authority) in a
   horseshoe. Their dress comes from the occasion_block council line.
10. **Proposal for the Religion grid (not yet canon):** during the five nemontemi days, non-essential AI goes quiet and only
    the earthquake warning stays on.

## What each panel says (row-major = caption order)

| # | Caption | Staging, scale, light | What it says |
|---|---|---|---|
| 1 | Household mirror | Morning tower-flat kitchen, tezontle wall; round mirror in a wood niche shimmering; grandmother in a cream huipil talks to it while laying blue tortillas on an induction comal | AI is domestic and ordinary, and it lives at the hearth, not at the altar |
| 2 | AI day-sign reader | Market booth in shade, cream cloth; couple with a newborn before a tall oval amber mirror; elder woman tonalpouhqui with a closed screenfold book watching, unconvinced | The pohua quarrel: can a machine read a child's day? |
| 3 | Lake-cooled data halls | Bright aerial; low talud-walled tezontle halls set into the Texcoco dike, solar roofs, warm outflow into spirulina raceways; the city to the horizon | Where the AI lives: public, seismic, lake-cooled, feeding the lake back |
| 4 | Council AI hearing | Clerestory light; councillors in cream robes with red xicalcoliuhqui facings on woven icpalli in a horseshoe; an engineer and an elder testify before a shimmering mirror | The state is weighing the question, and the mirror is the witness |
| 5 | Newsroom | Overcast; tezontle hall, carved-wood desks, wall of plain turquoise, cream and ochre panels, window onto the stacks | Media carries the debate; screens left blank for the code-built glyph UI |
| 6 | Kids on handhelds | Golden afternoon on canal steps; children in cream quilted jackets bent over palm mirrors on cords; a water-bus passes | The generation for whom the mirror is simply normal |
| 7 | Robot chinampa tender | Dawn mist; low solar amphibious robot, composite hull, scoop arm lifting canal mud onto an anchored chinampa between ahuejotes; farmer with a handheld; grackles | AI keeps the oldest technique (mud onto the bed), and the tool has no human form |
| 8 | Temple AI debate | Early light in the Templo Mayor precinct, the one sacred zone; priests in black xicolli and engineers on reed mats in a colonnade; the canon two-stair pyramid beyond | The sacred side of the argument, held inside the only sacred zone |
| 9 | Quake early warning | Blue dusk on a wide quay; every handheld and panel red and turquoise; calm lines to a jade-lit plaza, wardens, train stopped | The answer the city lives with: the mirror that may end the Sun is the one that saves it |

## Discipline notes

- **Historian (Nahua belief, tonalpohualli).** Tezcatlipoca's mirror, the tonalpouhque reading the tonalamatl at births
  (Sahagún, Florentine Codex Book 4), the xicolli as a priestly garment and the icpalli seat are all attested. The *pohua*
  double meaning is real Nahuatl, and the strongest beat the panel found. Things we deliberately did not do: the AI does
  not "become" a god, and nothing is sacrificed to it. The book in panel 2 stays closed, because painted pages would invite
  pseudo-glyphs.
- **Futurist / AI ethics.** "Count, not read" is a plausible 2035 rule (compare real limits on automated decisions about
  people). The market booths are the realistic failure: commerce runs ahead of the law. Saline cooling plus heat reuse is
  the credible water story for a city at 2,240 m.
- **Production designer.** The visual identity is the black mirror in a cream or wood rim. The only special effect is the
  smoke-grey shimmer, which is cheap to keep consistent in post. Keep screens blank in the render and composite UI later
  from the glyph library.
- **Urban planner.** Panels 3, 7 and 9 carry the scale rule. The data halls sit on infrastructure (the dike), not in the
  sacred zone and not on tower tops. The alert panel shows the city in motion: rail, water and crowds all respond at once.
- **Fashion/textile.** Casting comes from the everyday sheet. Council robes come from the occasion_block (a formal panel).
  The priest xicolli is new and provisional. Children wear cream quilted jackets with turquoise chevron trim. No braids.

## QA watch list (for image-qa after render)

Text or UI on any screen, faces or eyes in mirrors, humanoid robots, the data halls reading as a pyramid or a glass box,
four-fold glow, a second temple, Templo Mayor massing (one mass, two stairs, blue left, red right), weeping willows,
braids, Greek key, private cars, pigeons, painted codex pages.
