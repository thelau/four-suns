# Content test: Mexica (Cemanahuac) and Inca (Tawantinsuyu)

1 Nov 2026. Three testers (general reader, editor and fact-checker, specialist historian) read the live site
(http://localhost:4321/mexica/ and /inca/, all 27 topic pages each, glossary, plate pages), the sources in
`content/worlds/<wid>/`, `content/figures/<wid>/`, `content/panels/<wid>.json`, `content/glossary.json`, the atlas data in
`site/dist.nosync/api/v1/geo/<wid>/`, and checked against `docs/canon/<wid>.md`. Items already listed as fixed or known in
`content/EDITING.md` are not repeated unless they are still visible on the site. Images: 12 plates per world were viewed
(11 photo grids plus the code-drawn family plate). Patches: `reviews/content_patches_mexica_inca.json` (32 patches, every
`old` string checked to occur exactly once).

---

## 1. Scores

### Mexica (Cemanahuac)

| Tester | Score | One line |
|---|---|---|
| General reader | 6/10 | A rich, vivid world, but most topic pages are one or two sentences plus pictures, the depth sits in four long-forms, and terms such as veintena, nemontemi, calpolli, tlalpilli and Cihuacoatl appear long before they are explained (the glossary has 7 Mexica terms). |
| Editor and fact-checker | 6/10 | The numbers are remarkably consistent (populations, trade shares, the calendar arithmetic all check out), but production bookkeeping is on every plate and on its own topic page, one sentence names "the fourth world", and "nothing is written" contradicts the script the world uses. |
| Specialist historian | 7/10 | The pre-1520 base is accurate and the long-forms tag attested and invented honestly; the gaps are how the Mexica absorbed guns, steel and horses, how the conquered treaty provinces see 500 years of Mexica rule, and slavery. |

### Inca (Tawantinsuyu)

| Tester | Score | One line |
|---|---|---|
| General reader | 6/10 | The moneyless, cord-counted society is gripping and the family section is excellent, but Interiors and Technology are one sentence each, the glossary has 9 Inca terms, and the long geopolitics text explains itself as a design ("why only this world's peoples appear"). |
| Editor and fact-checker | 6/10 | Figures add up (labour-days, trade, languages, migrants), but a traveller from our world survives in the story engine, the street-crowd mix contradicts the dress specs, and grades and "to be remade" notes show everywhere. |
| Specialist historian | 6/10 | Strong on parallel descent, kin terms, ceques, mallqui and the calendar (the 2035 solstice time is right); weak on how Spain was held off for three centuries, and steel tools only in the 1820s despite trade with China from 1570 is not plausible. |

---

## 2. Top issues by severity

Counts: **critical 3** (one shared by both worlds), **major 15** (Mexica 8, Inca 7), minor about 25.

### Critical

1. **Production bookkeeping on the reader site (both worlds).** Topic 27, "Expert grades and canon notes", is a table of
   grades with notes such as "8 panels to be remade before A+", "silhouette rule", "skyline rule", "Dose 2 full trim; canon
   wealth shows as fine cloth at dose 1", "Master reference, so it must be exact", "Verified at full size ... pseudo-script",
   "Italian cypress", "second sacred zone", plus "Kit status: World bible, Glyph board" (Inca shows "World bible: To do").
   Every plate page repeats it ("Expert grade, 31 Oct 2026, C+, 8 panels to be remade before A+", "Made with GPT Image via
   Krea", "Panel names from figure index", "Master 3840 × 2160 px"), topic pages show A+ badges on plate cards, the index
   describes chapter 9 as "the expert notes behind every image" (`content/site.json`), and the glossary defines "Expert
   grade", "No-text rule" and "Canon". *Fix (structural, not patched):* move grades, review notes, kit status and open fixes to
   an internal page; keep the "What is real, what is invented" notes as a reader page; on plate pages keep a one-line AI
   disclosure ("AI-generated image, 2026") and drop grade, master size and "figure index".
2. **Mexica story engine names another Four Suns world.** `longform/story.md` §7: "The Longhouse Confederacy of the fourth
   world does not exist in this universe", under the heading "Cross-world pressure". Patched.
3. **Inca story engine keeps a traveller.** `longform/story.md` §9: "What the visitor would notice. The Cusco guide, used to
   a plaza with a cathedral on the sun temple ... The visitor's outsider eye ...". This is the old Cusco tour-guide traveller.
   Patched to "What an outsider would notice", observations kept.

### Major

Mexica

4. **Production language in Language and writing:** "The script board is drawn as a diagram rather than generated as a
   picture, because image models cannot write the script; for the same reason, no illustration in Four Suns contains
   writing." Patched.
5. **Tawantinsuyu, the Maya League, the Sapa Inca, Qosqo and Ichkaansiho' appear across the Mexica pages with no word of
   explanation** (society, food, leisure, tourism, city, factbook, geopolitics "taking the Sapa Inca's visit as the example",
   the Nauhcampa Round hosted by "Tenochtitlan, Qosqo, Ichkaansiho', Onondaga"). In-world they are this universe's own states
   (timeline, 1520s-30s), but a reader takes them for the other three civilisations, and the glossary entries "Tawantinsuyu"
   and "The Maya League" define them only as other universes. Patched: one sentence in the geopolitics lead and a clarifier in
   both glossary entries. Director decision worth taking: whether the Mexica world should borrow the other worlds' names and
   capitals at all (the Maya 2035 drought also appears here).
6. **"None is written" against the world's own script.** Display: "full of messages, but none is written"; geopolitics: "no
   flag is flown and nothing is written"; story: "nothing written on a wall". The same pages describe tlahcuilolli on shop
   plaques, a Chinese second line and the painted veintena wall as "the free press". The production no-text rule has leaked
   into the world. Patched toward "no slogans".
7. **Screens at home, unresolved.** Interiors: "There is no television; the one household mirror sits in a kitchen niche";
   Digital life: "woven cloth screens at home"; factbook: "the cloth screen". Flagged by the caption writers on 1 Nov and still
   live. Needs a ruling (suggested: the cloth screen is a hanging that lights up, not a television); not patched.
8. **Topic pages too thin for a reference work.** History (3 sentences), Technology and AI (2), Interiors (2), Defence (3),
   Rural (3), Geography (2). A reader who does not open the long-forms learns little; the 1 Nov audit notes the canon already
   holds the text.
9. **Jargon before explanation; glossary of 7 Mexica terms.** Missing: veintena, nemontemi, nextlahualli, tonalpouhqui,
   tlalpilli, Tlatocan, Cihuacoatl, pochteca, calmecac, telpochcalli, quachtli, tecalli, topileh, tezontle, talud, temazcal,
   amate, icpalli, xicolli, ulama, patolli.
10. **Section pages carry no attested/invented marks.** Only the long-forms tag A/AD/I. Leads such as "pulque is for elders, by
    old law" (attested), "the cord is buried by the eagle order at Otumba" (adapted) and "every flat has an electric temazcal"
    (invented) look alike to a reader.
11. **Missing history a specialist expects** (see gap list): firearms, steel, horses and ships after 1520; the treaty provinces'
    side of the story; slavery (tlacotin).

Inca

12. **Street-crowd mix contradiction.** Society: "about six people in ten wear full Andean dress, nearly three add a borrowed
    piece ... about one is a foreigner"; Dress specs and world.json: four full, three borrowed, two plain Canton basics, one
    foreigner. Canon: "Crowd of ten: 4 L, 3 H, 2 N, 1 F" (60 % is the share of items). Patched.
13. **Geopolitics explains the design, not the world.** "China is not cast as the superpower because ... a dominant China
    would ... erase this world's central tension" and "Why only this world's peoples appear". Patched.
14. **Cross-civilisation sentence:** story §7 "No Mexica, Maya or Haudenosaunee polity exists here." Patched (removed).
15. **Topic pages too thin:** Interiors ("The kancha home, the terrace office and the Qorikancha court share one interior
    grammar.") and Technology (two sentences); History, Defence, Economy and Rural are short.
16. **Glossary of 9 Inca terms.** Missing: Inkap rantin, Qorikancha, huaca, mallqui, qollqa, ushnu, tupu, lliclla, anacu,
    unku, cumbi, kuraka, tokrikoq, tukuyrikuq, ayni, yapa, k'intu, despacho, pututu, chasqui, chuño, chicha, qiru, sirvinakuy,
    rutuchikuy, panaca, Willaq Umu.
17. **Plausibility of the long peace.** 1532: Pizarro "shadowed back to the coast"; "Reinforcements cannot cross the desert and
    the passes"; then nothing until "1820s ... the first steel tools" and the "Pasto skirmishes of the 1840s". There is no
    account of horses, firearms, iron or ships, although Spain holds Panama and New Granada from 1537 and Chinese iron and
    steel would arrive with the silk trade from about 1570.
18. **Image/canon conflict on public faces:** governance plate #9 shows a woman's face on the plaza screen; the government
    spec and display plate #8 say only the Sapa Inca's face may appear (Yawar Titu, a man in his seventies). Image note.

### Minor (selection; most are patched)

- Mexica: story heading "(what a Seldon model would track)" and Inca "(what a Seldon-style model would track)": unexplained
  allusion (patched); "the one the story engine favours" (patched); city group heading "Scale shots" in both worlds (patched to
  "At true scale"); factbook tin import grouped with the Free Caribbean (patched); "the priesthood is open ... (A: the
  tlamacazque were men and women)" overclaims an attested basis (patched to AD); "Jamaica falls to England in 1655
  [ATTESTED]" after Spain has already left (patched to ADAPTED); governance panel 1 "The 500-year-old office" (about 600 years;
  patched in panels and figure); family spec "the blood offering at 70" (patched to "ends at 70"); language spec "Simplified
  Chinese" is a 1950s PRC reform from our world's post-divergence history (not patched: canon wording, needs a ruling); the
  Maya League's 2035 drought is imported from the Maya world (decide); atlas `capital.max_height_m` 75 against the city spec's
  40-storey, 132 m cap (atlas data, not patched); atlas note "Cortes" without accent.
- Inca: "the El Niño of 2039 draws stocks to the official 14 months" (official is 24; patched); household "Usually three
  generations" against the plate's "about 4 homes in 10" (patched); tomatoes "came over the Pacific" (patched to the Acapulco
  route, limes from Manila, per canon); "like Japan's closure to guns", a contested claim, in factbook and timeline (patched);
  kancha glossary "stacked into courtyard towers" (patched); trade-map caption "Silver Route", the Mexica name (patched; the
  atlas note on the Philippines also says "Silver Route"); pichca (factbook, leisure, drawn label) against pichqa (family text,
  family plate): choose one; timeline "Qoyllur Rit'i in its pre-Christian form" needs an AD/I tag (the pilgrimage as known is
  a post-1780 Catholic form).

---

## 3. Contradictions

| Fact | Value A @ place | Value B @ place | Right per canon |
|---|---|---|---|
| Mexica: writing in public | "none is written" @ sections/display.md; "nothing is written" @ longform/geopolitics.md §6; "nothing written on a wall" @ longform/story.md §9 | glyph shop plaques, Chinese second line @ sections/language.md specs; "the veintena wall is the free press" @ factbook §4 | Script in use (docs/canon/mexica.md, script board); the intent is no slogans or banners. Patched to that. |
| Mexica: screens at home | "There is no television; the one household mirror sits in a kitchen niche" @ sections/interiors.md | "woven cloth screens at home" @ sections/digital.md; "the cloth screen" @ factbook §10 | Unresolved in canon (EDITING.md, 1 Nov). Needs a ruling. |
| Mexica: tin | imported from Tawantinsuyu @ factbook §2 Resources | listed with the Free Caribbean @ factbook §5 Trade | Tawantinsuyu (docs/canon/mexica.md: "Andean copper, tin, lithium"). Patched. |
| Mexica: age of the head-of-state office | "The 500-year-old office" @ governance panel 1 | tlatoani from the 1370s, Triple Alliance 1428 @ timeline §1 | About 600 years. Patched. |
| Mexica: blood offering age | "the blood offering at 70" @ family spec | adults 18 to 70 @ religion spec | 18 to 70. Patched ("ends at 70"). |
| Mexica: height cap | 40 storeys, 132 m @ sections/city.md spec | `max_height_m` 75 @ api/v1/geo/mexica/atlas.json (district caps up to 116 m in city_plan.json) | 132 m (city kit). Atlas data, not patched. |
| Mexica: Speaker of the Tlatocan | Mazatl Ixtlilcuahuac, Tlaxcaltec man, 61 @ factbook §9, story §4, atlas | young woman @ current governance and leaders pictures | Canon: the man. Image note. |
| Mexica: noodles | wheat noodles pulled over a wok, in chile broth @ sections/food.md | maize noodles in chile broth @ food panel 9 | Both allowed since 1 Nov (canon §Canton quarter). Not a fault; one sentence could name both. |
| Mexica: foreign residents and the fret | "Foreign residents ... never wear the Mexica fret" @ sections/society.md, dress.md | fret borders on Andean, Maynila, Maya and British North residents @ Trading-partner residents plate | Text. Image note. |
| Inca: street crowd of ten | 6 full / ~3 borrowed / 1 foreign @ sections/society.md | 4 / 3 / 2 / 1 @ sections/dress.md spec, world.json people_note | 4 / 3 / 2 / 1 (docs/canon/inca.md crowd table). Patched. |
| Inca: three-generation homes | "Usually" @ family spec; "Most families ... often three generations" @ family text | "about 4 homes in 10" @ family plate | 4 in 10 (docs/canon/inca.md). Spec patched; text "often" can stay. |
| Inca: storehouse cover | "draws stocks to the official 14 months" @ story §6 Drift | official 24 months, internal 14 @ factbook §5, story §9 | Official 24, true 14. Patched. |
| Inca: kancha in 2035 | "stacked into courtyard towers" @ glossary | broad square stone towers with sky courts @ sections/architecture.md lead | Architecture lead (ruling 1 Nov). Patched. |
| Inca: name of the Pacific trade route | "Silver Route" @ trade-map caption, atlas note (Philippines) | "the Pacific route" @ all Inca long-forms | Pacific route ("Silver Route" is Mexica). Caption patched; atlas note not. |
| Inca: game spelling | pichca @ factbook §10, sections/leisure.md, leisure panel 5 label | pichqa @ sections/family.md, family plate | Canon uses both; choose one (pichqa matches the site's Runa Simi spelling; the panel label is drawn). |
| Inca: faces on plaza screens | only the Sapa Inca's face @ government spec, display panel 8 | a woman's face @ governance panel 9 picture | Text. Image note. |
| Inca: tocapu on foreigners | foreign residents wear "never tocapu" @ sections/dress.md | tocapu bands on Mapuche, Chinese and Polynesian visitors @ visitors plate | Text. Image note. |
| Inca: Brazilians | Portuguese-descended state @ geopolitics, atlas | "Brazilian man" in an Amazonian cushma-style tunic @ visitors panel 7 | Canon: Portuguese-descended. Image note (the picture reads as the Amazonian visitor; panels 4 and 7 look swapped). |

Checked and consistent (no action): Mexica populations (111.4 + 13.8 + 24.8 = 150 M), areas (2.46 + 0.08 + 0.21 = 2.75 M km²),
trade shares (sum 100), language shares, Spanish 0.5 % capital and 0.1 % national (both 150,000 people), the calendar (Caso
start, 365-day drift of about 125 days, year 10 Acatl 21 Oct 2034 to 20 Oct 2035, Atemoztli ending 5 Sep 2035, Izcalli ending
15 Oct, nemontemi 16 to 20 Oct, ear piercing "in the autumn" of 2035, New Fires 1663/2027/2079). Inca labour-days (52 M x 30 =
1.56 bn; GDP 14.6 bn x USD 70), trade, export and import shares, languages, migrants (3.2 M), Qosqo 4.4 % of the nation, the
21 reigns at about 24 years, Chakra Yapuy in August, Aya Marcay in November, and the 2035 June solstice at 07:33 Qosqo time on a
Thursday.

---

## 4. Coverage gaps, in priority order

Beyond `reviews/coverage_audit.md` (whose gap lists still stand), what a specialist reader would look for first.

### Mexica

1. **1520 to 1650: how the Federation kept Europe out.** Firearms, gunpowder, steel, horses (only "frontier animals from the
   1600s"), ocean ships and the fate of the Spanish survivors after Otumba. The timeline jumps from "later landings fail" to
   the "plated quilt" of the 1580s.
2. **The treaty provinces' side.** Mixtec, Zapotec, Totonac and Huastec peoples under 500 years of Mexica tribute: identity,
   resistance, any independence movement, how the "province tribute rolls" grievance plays out. Today the text tells it only
   from Tenochtitlan.
3. **Slavery and class.** Tlacotin (slaves), pipiltin and macehualtin; only "debt servitude abolished 1923" appears.
4. **Religion after contact.** What became of Christianity among the Tlaxcaltecs and the survivors in 1520; the clergy, the
   tlamacazque college and its funding; Huitzilopochtli's cult after 1663; guest faiths (audit item).
5. **Topic pages lifted from the long-forms**: History, Technology and AI, Interiors, Defence, Rural.
6. **Glossary**: about 25 Mexica terms with pronunciation (list in issue 9).
7. **Lake, water and ecology** (world.json "should"): water supply for 30 million, the dike, aqueducts, the water forest.
8. **Arts and letters**: amoxtli painting, flower-song (in xochitl in cuicatl), huehuetlatolli, the codex archive, music.
9. **Member nations and treaty provinces as places** (world.json "should"): Tlaxcallan, Tzintzuntzan, Huaxyacac.
10. **Law and policing in depth**: topileh, restitution and service sentences, what replaces prison.

### Inca

1. **1532 to 1850: how Spain was held off and how the state modernised.** Horses, firearms, iron and steel (now "1820s"),
   ships, the Spanish presence in Panama and New Granada, and the Pasto skirmishes; the chain is too thin to be believed.
2. **Social order.** The acllakuna (chosen women), yanakuna, the Inca-by-privilege, the panacas (10 or 12 in 1532, 36 in
   2035); and the provinces conquered just before 1532 that sided with Spain in our world (Cañari, Chachapoya, Chimú), and the
   Kitu grievance.
3. **Religion in depth.** Viracocha, Inti, Illapa and the priesthood; when and why capacocha ended ("by 1600 ... long before"
   is vague); guest faiths in Rimaq; tag the "pre-Christian" Qoyllur Rit'i as adapted.
4. **Writing.** Why only 24 tocapu signs after 500 years of contact, when every child learns written Chinese from 12 and
   "names are never written".
5. **Topic pages lifted from the long-forms**: Interiors, Technology, History, Defence, Economy.
6. **Glossary**: about 30 Inca terms with a Runa Simi pronunciation guide (list in issue 16).
7. **Energy, mining and the negotiated mountain** (world.json "must"): Putuqsi, the salt flats, hydro, glacier gauges.
8. **Hazards and water**: El Niño, huaicos, glacier retreat, water supply (factbook rows only).
9. **Arts and literature**: cumbi weaving, harawi and taki, the drama tradition (Ollantay), painted work-murals.
10. **Civil protection**: earthquake drills, mountain rescue, the Civil Protection Corps.

---

## 5. Image notes (image fixes are on hold; for the render backlog)

Captions in the 24 sampled plates describe their pictures well; most problems are drawn labels or canon details in the
pictures.

Mexica

- **Trading-partner residents**: Andean woman and man, Maynila woman and sailor, Maya League scholar and British North trader
  all wear the Mexica fret, which the text forbids on foreigners.
- **Governance and law**: lattice cable-car pylons (#3, #7; canon: square tezontle-clad columns); the Cihuacoatl (#2) wears
  cream and red, not cream with black facings; the centre judge (#4) wears turquoise, not deep indigo.
- **Food**: #1 label "Market hall" on an open-air lakeside market (known); #5 the courier loads a teal delivery van, not a
  cargo trike, in a city with no private cars, and the baskets hold bread-like rolls, not maize; #8 the family eats with
  spoons although the caption says "with their hands".
- **Interiors** #8: the Ehecatl temple is banded red, turquoise and cream; the caption says red and black.
- **Religion** #7: framed photographs of the dead in the niches read as our-world Día de Muertos; #9 the priests stand in
  the water rather than "working from an electric launch".
- **Sport, music and objects**: #6 label "Teponaztli and electronics" shows two upright huehuetl and no electronics; #9 the
  rain cape reads as a plastic bag (single-use plastics are banned); #3 "Patolli hall" is outdoors (known).
- **Vehicles** #8: grey lattice cable-car tower.
- **Rural** #7: the Matlalcueye (La Malinche) is drawn as a snow-capped cone; the caption calls it long.
- **Economy** #2 (known) and **Defence** #2 (known) still mismatch their labels.
- Recurring background faults across plates: Italian cypress, towers on stepped plinths, stepped hill towns (already in the
  grade notes).
- The Tlatocan speaker is a young woman in current pictures; canon is Mazatl Ixtlilcuahuac, a Tlaxcaltec man of 61.

Inca

- **Governance** #9: a woman's face on the plaza screen (only the Sapa Inca's face may appear); #5 the judges are not all in
  grey and four people sit at the bench.
- **Visitors from trading partners**: #3 "Highland woman" is an Inca citizen in tocapu, not a visitor; #4 "Amazonian man" is
  a woman in a Chinese-style jacket (known); #7 "Brazilian man" wears an Amazonian cushma-style tunic (Brazil is
  Portuguese-descended); tocapu bands on the Mapuche, Chinese and Polynesian visitors; #5 and #8 duplicate the Polynesian
  woman.
- **Vehicles**: #1 "Rack railway" shows a level commuter train at a platform, no rack or stepped floors; #2 lattice gondola
  tower; #5 hulls of real reed bundles (the 2035 vessel rule bars raw reeds); #9 "1530s root" shows a runner in a 2035 knitted
  sweater.
- **Food** #2 and #9: pointed and conical tower tops (flat-roof rule); #8 "Home meal" outdoors (known).
- **Religion** #4: the train behind the k'intu reads as a 19th-century wooden carriage.
- **Civic display** #1, #3 (known); #4 the "pututu" player appears to blow a flute, not a conch.
- **Economy** #4: no wrist-press visible.
- **Interiors** #9: the "cavern club" reads as a built room, not a chamber cut in rock.
- Drawn label "Pichca at home" (leisure #5) fixes one spelling in the image; decide pichca or pichqa before re-captioning.

---

## 6. What works well

- **Calendar and numbers (Mexica).** The drifted veintena calendar is worked through exactly: the wage day of 5 September 2035
  is the last day of Atemoztli, Izcalli falls in the autumn, the nemontemi on 16 to 20 October, the New Fires in 1663, 2027
  and 2079. Factbook totals, trade shares and language shares all add up.
- **Family pages (both).** Bilateral Mexica kinship and the four-part name, Andean parallel descent with real kin terms
  (ñaña, tura, wawqi, pana, churi, wawa), rutuchikuy, warachikuy, Aya Marcay: grounded in the sources the plates cite
  (Florentine Codex, Codex Mendoza, Guaman Poma, Cobo, Silverblatt), and the two drawn plates match the text almost exactly.
- **Honest labelling in the long-forms.** A/AD/I tags, "Points of interpretation", provisional names awaiting consultants.
- **One strong idea per world, carried everywhere.** The pohua rule ("the machine counts, a person reads") and the knot-giver
  rule shape law, money, defence, screens and the story seeds.
- **Respect for the sacred.** No tzompantli and no sacrifice shown; the 1663 reform and blood donation; mallqui only as wrapped
  bundles, capacocha never depicted, coca and despacho treated as practice, not decoration.
- **Captions.** In the 24 sampled plates the panel texts describe what is in the picture and add a fact, rather than repeating
  the label; known mismatches are captioned neutrally.
- **Exchange rule (1 Nov) is visible in the text.** Canton collars, Maynila sashes, quinoa noodles from the wok, anticucho with
  Canton cumin, Rimaq's Chinese community since about 1570: each borrowing traces to a partner on the world's own map.
