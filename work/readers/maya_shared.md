# Maya League, reader round 1 (10 Nov 2026): text for the shared files

Written by the Maya agent; not merged anywhere. Sources: work/readers/maya_r1_itzel, maya_r1_priya, maya_r1_mateus (reports),
work/readers/metrics_maya.json (phone pacing), work/readers/maya_capcheck_A.json and maya_capcheck_B.json (panel-by-panel caption check),
work/readers/fix_maya_text.json and fix_maya_captions.json (changes made), reviews/fixjobs_r149_maya.json (new render jobs).

## Glossary entries

44 new Maya entries for content/glossary.json (append; ids checked unique, every see_also id exists). Readers named "lens" as the
key undefined word (Portuguese "lente"), then Wayeb', red line, k'aal, chaya, Puuc, corbel, stela, halocline, Landa, Montejo.

```json
[
 {
  "id": "maya-wayeb",
  "term": "Wayeb'",
  "world": "maya",
  "definition": "The five closed days at the end of the 365-day year (23 to 27 March 2035). Offices, courts, schools and markets shut, nobody marries or signs a contract, devices are folded away and people wear plain undyed cotton; water, health and transport keep running.",
  "see_also": [
   "maya-tzolkin-and-haab"
  ],
  "edited": true
 },
 {
  "id": "maya-lens",
  "term": "The lens",
  "world": "maya",
  "definition": "The body of fresh rainwater that floats on denser salt water inside the limestone under northern Yucatán, about 56 m thick under the capital on average and 32 m at the 2035 low. For every centimetre the water table drops, the salt water below rises about 40 centimetres (the rule of forty), so salt creeps up towards the wells.",
  "see_also": [
   "maya-cenote",
   "maya-aquifer-commission"
  ],
  "edited": true
 },
 {
  "id": "maya-paired-leaf",
  "term": "Paired leaf",
  "world": "maya",
  "definition": "The League's ledger rule: whatever the AI shows from the chronicles (a cream leaf) must stand beside today's measurement of water, rain or ration (a turquoise leaf). Only a human day-keeper may read the past as a prophecy.",
  "see_also": [
   "maya-day-keeper"
  ],
  "edited": true
 },
 {
  "id": "maya-tun-service",
  "term": "Tun-service",
  "world": "maya",
  "definition": "One year of service, 360 days, that every young person gives at 18 or 19 in the Holkan, the coast guard, the water guards, civil protection or a drought cooperative; reserve to 40.",
  "see_also": [
   "maya-holkan",
   "maya-tun"
  ],
  "edited": true
 },
 {
  "id": "maya-chibal",
  "term": "Ch'ib'al",
  "world": "maya",
  "definition": "A named lineage passed from father to child, such as Pech, Xiu or Cocom. It is the last word of every League name; marrying inside one's own ch'ib'al is avoided.",
  "see_also": [
   "maya-naal"
  ],
  "edited": true
 },
 {
  "id": "maya-naal",
  "term": "Naal",
  "world": "maya",
  "definition": "The mother's line, carried in every League name after the particle Na: Ix Muyal Na Kú Pat is Muyal, of a Kú mother and a Pat father.",
  "see_also": [
   "maya-chibal"
  ],
  "edited": true
 },
 {
  "id": "maya-h-men",
  "term": "H-men",
  "world": "maya",
  "definition": "A Yucatec healer and day-keeper who leads the Ch'a Chaak rain rite, reads the pulse and prescribes herbs; in the League h-men send heat cases on to the clinics and keep their phones folded shut during a reading.",
  "see_also": [
   "maya-day-keeper",
   "maya-ch-a-chaak"
  ],
  "edited": true
 },
 {
  "id": "maya-copal",
  "term": "Copal",
  "world": "maya",
  "definition": "A tree resin burned as incense on altars and in rites. In the League it is the only light and smoke on an altar: never candles.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-milpa",
  "term": "Milpa",
  "world": "maya",
  "definition": "A field of maize grown with beans and squash, cut from the forest, burned in the dry season and sown with a planting stick at the first rains, then left to grow back into forest after a few years.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-chaya",
  "term": "Chaya",
  "world": "maya",
  "definition": "A leafy shrub of Yucatán eaten like spinach; its leaves also wrap the pib, never banana leaves.",
  "see_also": [
   "maya-pib"
  ],
  "edited": true
 },
 {
  "id": "maya-melipona",
  "term": "Melipona",
  "world": "maya",
  "definition": "The stingless bee of Yucatán, kept in log hives for its honey since long before the Spanish; keepers work bare-handed.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-achiote",
  "term": "Achiote",
  "world": "maya",
  "definition": "A red seed paste (annatto) used to colour food and, as achiote red, one of the League's paint and dye colours.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-henequen",
  "term": "Henequen",
  "world": "maya",
  "definition": "A grey-green agave of Yucatán grown for its tough fibre, made into rope, hammocks, cord seals and boat hulls. In the League smallholders and cooperatives grow it; there were never plantations.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-puuc",
  "term": "Puuc",
  "world": "maya",
  "definition": "The style of the hill cities of western Yucatán, such as Uxmal and Kabah: friezes of stone mosaic, lattice, little columns and stepped triangles. The League's buildings still use it.",
  "see_also": [
   "maya-corbel-vault"
  ],
  "edited": true
 },
 {
  "id": "maya-corbel-vault",
  "term": "Corbel vault",
  "world": "maya",
  "definition": "A roof or doorway made by setting each course of stone a little further in until the two sides meet, giving a pointed, stepped shape. The League never adopted the Roman round arch.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-maya-blue",
  "term": "Maya blue",
  "world": "maya",
  "definition": "A soft turquoise blue first made by binding indigo to a white clay. It is the League's own blue; deep cobalt blue is never used.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-kuk-ulkan",
  "term": "K'uk'ulkan",
  "world": "maya",
  "definition": "The feathered serpent. At the spring equinox the sun draws seven triangles of light down the north stair of his pyramid at Chichén, ending at a carved serpent head.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-chaak",
  "term": "Chaak",
  "world": "maya",
  "definition": "The rain power, asked for rain at the Ch'a Chaak rite; in a drought year the busiest of the old powers. The 'Chaak share' is the water held back by law for the forest and the fields.",
  "see_also": [
   "maya-ch-a-chaak"
  ],
  "edited": true
 },
 {
  "id": "maya-ix-chel",
  "term": "Ix Chel",
  "world": "maya",
  "definition": "The power of the moon, of birth and of weaving. Her shrines are on the island of Kusamil (our Cozumel), where women pilgrims bring a cloth they wove.",
  "see_also": [
   "maya-kusamil"
  ],
  "edited": true
 },
 {
  "id": "maya-kusamil",
  "term": "Kusamil",
  "world": "maya",
  "definition": "The island our maps call Cozumel, a member kingdom and the League's free port, where foreign trading houses stand, foreign packing is allowed and the solar hydrofoil crosses to the mainland at Pole.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-tho",
  "term": "T'Hó",
  "world": "maya",
  "definition": "The old core of the capital, on the site where our Mérida was founded in 1542. It holds the city's one sacred platform and the civic district with the council, the water court and the water exchange.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-chontalpa",
  "term": "Chontalpa",
  "world": "maya",
  "definition": "The cacao country of the Chontal Maya on the Grijalva river. The League's kingdom of Chontalpa is the east bank; the west bank stayed with New Spain and is Mexican, and beans are smuggled across the bridge between them.",
  "see_also": [
   "maya-grijalva-accord"
  ],
  "edited": true
 },
 {
  "id": "maya-grijalva-accord",
  "term": "Grijalva Accord",
  "world": "maya",
  "definition": "The treaty of 1853 that fixed the border with Mexico on the Grijalva river and the foot of the Chiapas highlands, with a 20 km demilitarised strip on each side since the clash of 1911.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-water-court",
  "term": "Water court",
  "world": "maya",
  "definition": "The League court that hears water cases: draw cuts, tampered valves, hotel wells. Three judges in white mantles with indigo borders; no claim is heard without the paired leaf, and judgments close with 'Water is lent.'",
  "see_also": [
   "maya-paired-leaf"
  ],
  "edited": true
 },
 {
  "id": "maya-water-lamp",
  "term": "Water lamp",
  "world": "maya",
  "definition": "A round stone lamp on every cenote rim, tap wall and market post that shows the week's water allocation: jade green normal, maize yellow save water, red for cuts and the pressure rota.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-drought-cooperative",
  "term": "Drought cooperative",
  "world": "maya",
  "definition": "A group of families whose fields failed who pool their water ration and seed and take paid shifts in henequen, salt, ramón and building, paid from the League's drought fund.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-seed-line",
  "term": "Seed line",
  "world": "maya",
  "definition": "The rule that imported maize may be eaten but never sown, to keep the League's own seed; imports are probed at Kusamil.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-tupil",
  "term": "Tupil",
  "world": "maya",
  "definition": "A town guard under the batab, the Yucatec name for a constable: an ecru shirt with a red band and a short black staff, unarmed.",
  "see_also": [
   "maya-batab"
  ],
  "edited": true
 },
 {
  "id": "maya-closed-court",
  "term": "Closed court",
  "world": "maya",
  "definition": "Where the few people sentenced for violence serve their term, at most 13 tuns: a walled courtyard block where they live, work and receive family. The League has no prison cells.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-ear-spool",
  "term": "Ear-spool",
  "world": "maya",
  "definition": "A round ornament worn in the earlobe in Classic Maya times; in 2035 the League's earpieces are made in that shape, in jade green or stone.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-tun-colour",
  "term": "Tun colour",
  "world": "maya",
  "definition": "The colour the weavers' cooperatives choose for each year; it shows in yokes and cloths. For 2035 it is maize yellow with indigo, 'the pale harvest'.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-guayabera-rebozo",
  "term": "Guayabera and rebozo",
  "world": "maya",
  "definition": "The pleated shirt and the long striped shawl that in our world mark Yucatán. In the League they are Mexican dress, worn by Mexicans only; no Maya wears them.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-red-line",
  "term": "Red line",
  "world": "maya",
  "definition": "The water level below which salt water would reach the capital's wells. In 2035 the city has about 16 months of margin before it, and new desalination takes about 30 months to build.",
  "see_also": [
   "maya-lens"
  ],
  "edited": true
 },
 {
  "id": "maya-leaf",
  "term": "Leaf",
  "world": "maya",
  "definition": "Any screen in the League. Screens are matte e-paper leaves, folded like a screenfold book: a pocket leaf of three, a standing tablet of five, tall hinged wall leaves. Outdoor leaves show pictures only.",
  "see_also": [
   "maya-screenfold"
  ],
  "edited": true
 },
 {
  "id": "maya-heat-leaf",
  "term": "Heat leaf",
  "world": "maya",
  "definition": "The public warning shown on leaves and lamps when the heat index passes about 40 °C: a maize-yellow sun with a maize leaf. It was shown on 118 days in 2035 and stops outdoor work from 11:00 to 16:00.",
  "see_also": [
   "maya-heat-hours"
  ],
  "edited": true
 },
 {
  "id": "maya-kaal-pik",
  "term": "K'aal and pik",
  "world": "maya",
  "definition": "Counting words used for money: a k'aal is twenty, so two k'aal of beans is 40 kakaw; a pik is 8,000 kakaw, or 20 pati.",
  "see_also": [
   "maya-kakaw-and-pati"
  ],
  "edited": true
 },
 {
  "id": "maya-stela",
  "term": "Stela",
  "world": "maya",
  "definition": "An upright carved stone set up to mark a date, as Classic cities did. In the League stelae stand only in a city's sacred zone and are bound in white cloth at each tun ending (k'altun).",
  "see_also": [
   "maya-tun"
  ],
  "edited": true
 },
 {
  "id": "maya-chukum",
  "term": "Chukum",
  "world": "maya",
  "definition": "A polished lime plaster made with the bark of the chukum tree, used for the cream floors of League homes and the alleys of the ballcourts.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-red-slip",
  "term": "Red-slip ware",
  "world": "maya",
  "definition": "Everyday pottery coated before firing with a thin red clay wash: the cups, jugs and burial urns of League homes.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-halocline",
  "term": "Halocline",
  "world": "maya",
  "definition": "The thin, shimmering boundary between the fresh water of the lens and the salt water beneath it, about 30 m down under the capital in 2035; survey divers and airborne sensors track it.",
  "see_also": [
   "maya-lens"
  ],
  "edited": true
 },
 {
  "id": "maya-landa",
  "term": "Landa",
  "world": "maya",
  "definition": "Diego de Landa, the Spanish friar who in our world burned the Maya books at Maní in 1562 and then wrote one of the main accounts of Yucatec life. In this world he never burned or wrote anything there.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-montejo",
  "term": "Montejo",
  "world": "maya",
  "definition": "Francisco de Montejo and his son and nephew, the Spanish commanders who tried to conquer Yucatán from 1527. In our world they succeeded in the 1540s; in this world the change of side of 1546 defeated them.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "maya-ajqij",
  "term": "Ajq'ij",
  "world": "maya",
  "definition": "A K'iche' day-keeper, who counts the days of the 260-day calendar with red tz'ite' seeds and crystals and reads what they mean; the Yucatec counterpart is the h-men.",
  "see_also": [
   "maya-day-keeper",
   "maya-h-men"
  ],
  "edited": true
 },
 {
  "id": "maya-heat-post",
  "term": "Heat post",
  "world": "maya",
  "definition": "A first-aid station in a shaded colonnade, open on heat-warning days, with cool cloths, salted water in gourds and electric ambulance tricycles.",
  "see_also": [
   "maya-heat-hours"
  ],
  "edited": true
 }
]
```

## Backlog section

Paste into docs/15-render-backlog.md, after "Content test image notes":

### Maya reader round 1 (10 Nov 2026): pictures that contradict the canon

Every Maya grid panel (384) was checked against its caption and the canon, cell by cell. 73 panels contradict the canon strongly
enough to remake; their captions now describe what is shown (work/readers/fix_maya_captions.json). 71 were already queued in
r145-r148; the two that were not (language groups #4 Q'eqchi' woman and #6 Tsotsil man, Yucatec ornament bands on highland dress,
ruling 4) are in reviews/fixjobs_r149_maya.json. The content-test notes (reviews/content_test_maya_haud.md §5) are all queued or
done: fact board "tower 100 m" redrawn in code (86 m), Tzotzil/Tzeltal labels recaptioned (Tsotsil/Tseltal). Recurring minor
faults not listed per cell: tiered or needle towers on most outdoor skylines, background hooded mesh capes, hills on the northern
horizon; the city-kit reference sheet (step 4 above) is the fix.

- AI, devices and media #6 (ai): stepped wedding-cake towers on the skyline (city kit: broad flat-roofed blocks only); cenote water reads blue-teal rather than dark, with no pale drought ring Queued: 145:ai_p6.
- AI, devices and media #7 (ai): saturated orange sunset with the sun disc (drought palette); slab tablet instead of a screenfold leaf; needle/pagoda terraced towers; people are not dressed as technicians Queued: 145:ai_p7.
- AI, devices and media #8 (ai): lit candle on the home altar (no candles); slab phone instead of a screenfold leaf; saturated orange sunset with sun disc; stepped tower at right Queued: 145:ai_p8.
- AI, devices and media #9 (ai): a train runs on the pedestrian deck among walkers (no rail in any street, plaza or pedestrian way); lit stepped ziggurat towers on the skyline Queued: 145:ai_p9.
- Architecture through time, part 1 #5 (arch_t1): anachronism: a railway track in a 1700s scene; the Chenes earth-monster doorway of the label is absent Queued: 145:arch_t1_p5.
- Architecture through time, part 2 #7 (arch_t2): people swimming in a cenote (no swimming in any cenote; the city drinks the lens); 2027 high water itself is allowed Queued: 145:arch_t2_p7.
- Architecture through time, part 2 #9 (arch_t2): stepped pyramid tower in the capital and mountains on the northern Yucatán horizon (flat horizon; city kit towers only) Queued: 145:arch_t2_p9.
- Architecture in 2035, by building type #1 (arch35): stepped wedding-cake / pagoda towers (city kit G1: broad flat-roofed blocks with straight walls); saturated orange sky (drought palette) Queued: 147:arch35_p1.
- Architecture in 2035, by building type #7 (arch35): label promises transit but nothing of it is shown; stepped pagoda towers; saturated orange sunset with sun disc Queued: 145:arch35_p7.
- Architecture in 2035, by building type #8 (arch35): cenote water reads teal-turquoise (must be dark, deep in shadow); stepped planted towers on the skyline Queued: 145:arch35_p8.
- Architecture in 2035, by building type #9 (arch35): minor: dark teal water rather than dark shadow; a faint hill at the right edge Queued: 145:arch35_p9.
- Ichkaansiho' from above and afar #2 (atlas_above): stepped wedding-cake tower and needle towers standing alone in forest (city kit G1 blocks rising from courtyard streets; scale rule) Queued: 145:atlas_above_p2.
- Ichkaansiho' from above and afar #3 (atlas_above): tiered needle towers (city kit: broad flat-roofed blocks); open ponds of standing water in a drought year Queued: 145:atlas_above_p3.
- Ichkaansiho' from above and afar #4 (atlas_above): stepped pagoda-like towers on the skyline; sun disc in frame Queued: 147:atlas_above_p4.
- Ichkaansiho' from above and afar #7 (atlas_above): viaduct carried on round Roman arches; round tiered pagoda towers standing alone in forest Queued: 145:atlas_above_p7.
- Ichkaansiho' from above and afar #8 (atlas_above): stepped towers crowd the sacred zone (no towers in T'Hó; only stepped form is the summit temple base); the towers read as further temples Queued: 145:atlas_above_p8.
- Ichkaansiho' from above and afar #9 (atlas_above): label is the rail interchange but no rail or viaduct shows; bright turquoise cenote water; stepped pyramids on the skyline Queued: 145:atlas_above_p9.
- Ichkaansiho' by day and night #7 (atlas_daynight): saturated orange sunset with the sun disc (dusk is cool blue with a thin pale amber band); stepped towers Queued: 145:atlas_daynight_p7.
- Ichkaansiho' by day and night #9 (atlas_daynight): viaduct on round Roman arches; a hill silhouette on the northern plain Queued: 145:atlas_daynight_p9.
- Districts of Ichkaansiho' #1 (atlas_districts): stepped towers in T'Hó (city kit: no towers in T'Hó; the only stepped form is the summit temple base) Queued: 145:atlas_districts_p1.
- Districts of Ichkaansiho' #3 (atlas_districts): stepped towers on a terraced platform read as a second sacred zone (one sacred zone; city kit flat-roofed blocks) Queued: 145:atlas_districts_p3.
- Districts of Ichkaansiho' #5 (atlas_districts): sea reads clear blue (must be milky grey-green); stepped towers on the far shore Queued: 145:atlas_districts_p5.
- People of Ichkaansiho' #1 (atlas_people): hills and generic glass high-rises behind (flat horizon; city kit only); a harbour scene cannot be inland Kanasín Queued: 145:atlas_people_p1.
- People of Ichkaansiho' #6 (atlas_people): if read as Mexican residents, they wear Maya bands and ipils (foreigners wear their own dress: guayabera, striped rebozo, plain cotton dresses) Queued: 145:atlas_people_p6.
- People of Ichkaansiho' #8 (atlas_people): Caribbean-cyan sea (2035 sea is milky pale green-grey); stepped tower on the skyline Queued: 145:atlas_people_p8.
- People of Ichkaansiho' #9 (atlas_people): if they are visitors they wear Maya ipils and bands (foreigners wear their own dress, never Maya bands); no Columbian or Brazilian dress shown Queued: 145:atlas_people_p9.
- Seasons #2 (atlas_seasons): stepped towers stand beside the pyramid (Chichén's sacred zone has no towers; only Chichén's Castillo is the K'uk'ulkan stair); the light triangles sit on the stair centre, not the balustrade Queued: 145:atlas_seasons_p2.
- Seasons #3 (atlas_seasons): embroidered turquoise-banded dress during the Wayeb' (plain undyed cotton for all five days); stepped towers in what the caption calls the old core Queued: 145:atlas_seasons_p3.
- Seasons #5 (atlas_seasons): cenote water turquoise and close to the rim (must be dark, metres down, inside a wide pale ring); capes read as round-hole netting, not the flat 3 mm leno-gauze grid Queued: 145:atlas_seasons_p5.
- Tourists and visitors #7 (atlas_tourists): canyon, hills and a stepped pyramid on a height behind the stalls (flat northern plain; no distant stepped temple) Queued: 145:atlas_tourists_p7.
- Tourists and visitors #9 (atlas_tourists): 2035 vessel rule (white composite hull, electric pods, solar awning; no poles or raw wooden hulls); saturated orange sunset with sun disc; no hammocks on the 'hammock-boat' Queued: 145:atlas_tourists_p9.
- On board and in the stations #3 (atlas_transport): mountains on the northern plain (flat horizon); stepped towers; the cab framing reads as a van rather than a tricycle Queued: 145:atlas_transport_p3.
- Five cities #3 (cities): skyline of spiky spires and pagoda towers (no spires; city kit blocks); a lit flame at the marker reads as a candle offering (no candles) Queued: 145:cities_p3.
- Five cities #6 (cities): a hillside city of lit stepped buildings on the lowland line (flat horizon; city kit); hooded open-mesh shawl reads as crochet Queued: 145:cities_p6.
- Dress in daily life, 2035 #1 (context): spiky stepped towers (city kit) and a faint ridge on the horizon (flat northern plain) Queued: 145:context_p1.
- Dress in daily life, 2035 #6 (context): saturated orange sunset with the sun disc; stepped towers; the cenote is not dry and its water is not far down Queued: 145:context_p6.
- Devices in hands and homes #6 (digital_2): legionnaire-style cap with neck flap (banned); the cape reads as crochet with round holes rather than flat 3 mm square leno-gauze Queued: 145:digital_2_p6.
- Screens in public #8 (digital_1): spiky spire and pagoda towers (no spires; city kit flat-roofed blocks); saturated pink-orange sky Queued: 145:digital_1_p8.
- Screens in public #9 (digital_1): stepped pyramids and mesas on the horizon (flat plain; no distant stepped temple) Queued: 147:digital_1_p9.
- Civic, state and religious display #1 (display_2): cenote water turquoise and level with the rim in 2035 (must be dark, metres down); taps pour into the cenote (no-sink rule); the water lamp is a hanging lantern, not a round stone lamp in an indigo housing Queued: 145:display_2_p1.
- Civic, state and religious display #5 (display_2): embroidered and banded dress during the Wayeb' (plain undyed unembroidered cotton for all five days); towers in what the caption calls the old core Queued: 147:display_2_p5.
- Civic, state and religious display #9 (display_2): two stepped temple mounds in view (one sacred zone: one low broad platform with a small summit temple); goods laid out at the zone edge Queued: 145:display_2_p9.
- Markets and commerce #8 (display_1): the building above the shop bays is a stepped pyramid with a lattice crown (city kit G1: walls straight from street to roof, flat roof with a low solar screen) Queued: 145:display_1_p8.
- Economy, money and work #5 (economy): lit stepped ziggurat towers fill the skyline (city kit: broad flat-roofed blocks); lush palms in a drought year Queued: 145:economy_p5.
- Everyday dress, 2035 #3 (everyday): a dark glass slab phone in her hand (no slab phones on League people; the pocket device is a three-leaf screenfold) Queued: 147:everyday_p3.
- Everyday dress, 2035 #4 (everyday): the heat cape is hooded and reads as crochet with large round holes (canon: flat woven leno-gauze, tiny 3 mm square grid, short open cape to the hips, NO hood) Queued: 146:everyday_p4.
- Everyday dress, 2035 #5 (everyday): legionnaire-style hat with neck flap (banned with baseball caps); no Maya core marker visible Queued: 147:everyday_p5.
- Everyday dress, 2035 #9 (everyday): pitz league kit incomplete: no black padded hip yoke of quilted cotton and leather, no knee guard, no wrap trousers Queued: 146:everyday_p9.
- Food in 2035 #1 (food): hooded crochet cape (heat cape is a flat 3 mm leno mesh, no hood, never crochet); the food reads as an unwrapped roast turkey lifted from an open pit rather than a sealed leaf bundle; pit is not stone-lined as the caption says Queued: 147:food_p1.
- State visits and embassies #4 (geo_2): the man being tied as the visitor wears League stepped-band dress; foreigners never wear Maya bands (keeper rule, foreigners grid) Queued: 147:geo_2_p4.
- State visits and embassies #6 (geo_2): the Chinese envoy's robe carries Maya stepped-triangle borders (foreigners never wear Maya bands); the round carved disc reads as the Aztec sun stone with pseudo-glyphs; a lit slab screen stand behind Queued: 145:geo_2_p6.
- State visits and embassies #8 (geo_2): hooded eyelet-look mesh cape (heat cape is a flat 3 mm leno mesh with no hood); tall banner poles read as flags Queued: 145:geo_2_p8.
- State visits and embassies #9 (geo_2): ships read as wooden period galleys with no post-1980 technology (2035 vessel rule); deep blue sea and hilly coast (drought palette, flat Yucatán coast); no coast guard escort is visible although the label names one; staffs are banded, not plain Queued: 145:geo_2_p9.
- Interiors, 2035 #4 (interiors): low orange sun disc with golden glow (drought palette: no orange sun disc; cool pale dawn) Queued: 147:interiors_p4.
- Sport, music and objects #9 (atlas_leisure): saturated orange-pink sunset sky (drought palette: cool blue dusk, thin pale amber band); hills and a rocky islet on a flat island coast; canoes show no electric pods or solar awnings Queued: 145:atlas_leisure_p9.
- Dress for occasions, 2035 #7 (occasions): the indigo ikat cloth hangs draped and unknotted over one shoulder and reads as a rebozo (canon: knotted backstrap-woven cloth, never a draped rebozo); the caption claims it is knotted Queued: 147:occasions_p7.
- Religion and ritual calendar #1 (religion): the Castillo is crowned by a windowed multi-storey block (its summit is a small temple); the light triangles run along the top terrace instead of down the north stair balustrade toward the serpent head; tiered towers beside Chichén's sacred zone, which has none Queued: 145:religion_p1.
- Religion and ritual calendar #2 (religion): canon Ch'a Chaak uses a pole altar table with four boys at its four legs; the picture shows a solid painted block and three boys Queued: 147:religion_p2.
- Religion and ritual calendar #5 (religion): people wear embroidered and coloured dress during the Wayeb' (canon: plain undyed, unembroidered cotton for all five days); the street is busy rather than closed Queued: 147:religion_p5.
- Religion and ritual calendar #8 (religion): players kick the ball in football kit (pitz kit: black padded hip yoke, knee guard; the ball is struck with the hip) Queued: 148:religion_p8.
- Religion and ritual calendar #9 (religion): orange sun disc at the horizon (drought palette: cool blue dusk with a thin pale amber band) Queued: 145:religion_p9.
- Rural life and farming #9 (atlas_rural): orange sunset with the sun disc (drought palette); tall needle towers around a village plaza (towers only in city districts, broad flat-roofed blocks); hooded mesh cape (no hood) Queued: 145:atlas_rural_p9.
- Vehicles of 2035 #1 (vehicles): orange sunset with the sun disc (drought palette: no orange sky or sun disc); needle towers on the horizon Queued: 147:vehicles_p1.
- Vehicles of 2035 #5 (vehicles): cenote water is clear turquoise and right at the rim (2035 canon: dark water metres down inside a wide pale limestone ring) Queued: 145:vehicles_p5.
- Vehicles of 2035 #9 (vehicles): hooded crochet-look cape on the woman at right (heat cape is a flat 3 mm leno mesh, no hood); dry hills behind a Kusamil crossing Queued: 147:vehicles_p9.
- Dress through time, part 2 #7 (ward_t2): hooded cape of large crochet-like holes (heat cape: flat 3 mm leno mesh, no hood); a dark slab tablet (League devices are screenfold leaves) Queued: 147:ward_t2_p7.
- Dress through time, part 2 #8 (ward_t2): a dark slab tablet in her left hand (League devices are screenfold leaves); the 'screenfold codex' reads as a patterned case Queued: 147:ward_t2_p8.
- Dress through time, part 2 #9 (ward_t2): the cape has a hood and large crochet-like diamond holes, and the caption itself says 'hooded' (canon heat cape: flat 3 mm leno-gauze mesh, short to the hips, no hood, never crochet) Queued: 147:ward_t2_p9.
- Foreigners and outside influence #2 (var_may_var_F): in a grid of foreigners she wears the ornament sheet's stepped-triangle bands (foreigners never wear Maya bands), and neither picture nor caption says who she is; a highland reading fails ruling 4 too, since highland peoples wear their own town's garment, not Yucatec bands Queued: 147:var_may_var_F_p2.
- Foreigners and outside influence #4 (var_may_var_F): the visitor's shirt and trousers carry the ornament sheet's stepped-triangle bands (foreigners wear their own dress and patterns, never Maya bands); the head tie does not clearly read as madras Queued: 147:var_may_var_F_p4.
- Foreigners and outside influence #5 (var_may_var_F): the Chinese trader's robe and sash carry Maya stepped-triangle and lattice bands (foreigners never wear Maya bands) Queued: 147:var_may_var_F_p5.
- The Mayan language groups of the League #4 (var_may_var_B): her huipil and skirt carry the Yucatec ornament sheet's stepped triangles, lattice and turquoise bird bands (ruling 4: highland peoples wear their own garment, not Yucatec bands); no ribbon in her hair although the caption names one Queued: 149:var_may_var_B_p4.
- The Mayan language groups of the League #6 (var_may_var_B): the tunic carries the Yucatec ornament sheet's turquoise flower yoke, lattice, bird and stepped-triangle bands (ruling 4: highland and other Mayan peoples wear their own garment, never the Yucatec bands); it reads as cotton rather than wool Queued: 149:var_may_var_B_p6.

## Decisions log entry

## 10 Nov 2026: reader round 1, the Maya League (three commuters)
- Same method as the Inca round of 1 Nov: three simulated readers aged 15-23 read all 30 Maya topics on the built site at phone
  size (Itzel, 18, Valladolid-born nursing student; Priya, 21, civil engineering student, Manchester; Mateus, 15, São Paulo).
  Reports: work/readers/maya_r1_{itzel,priya,mateus}/; pacing: work/readers/metrics_maya.json.
- Text: every topic now leads with its hook (51 patches, work/readers/fix_maya_text.json): the water clock on the overview, the
  1546 change of side in history, Guerrero in notables, the Chicxulub crater in geography, the year of service in defence,
  chocolate money in economy, the mat in government, no prison cells in justice, no round arch in architecture. Reader gaps filled
  from canon: what happened after 1546, prices and wages, the Hanal Pixán altar and date, pitz rules, Yucatec greetings, why public
  messages are pictures. Notes to the makers removed from the factbook, geopolitics, story and timeline ("provisional until
  reviewed", "not named", "The two photograph plates").
- Captions: all 384 panels checked against their pictures; 81 panel captions rewritten, 16 labels changed and 12 captioned masters
  redrawn (work/readers/recap_maya.sh), 3 figure captions and 4 single-photo captions and alts corrected
  (work/readers/fix_maya_captions.json). Rule phrasing in captions ("never banana leaves", "never Talavera") turned into facts.
- Code: the fact board's tower height redrawn from 100 m to 86 m (canon ruling 7); Tzotzil/Tzeltal now Tsotsil/Tseltal everywhere.
- Small invented facts (logged in docs/canon/maya.md, "Reader round 1"): Saki' (Valladolid) is a Chichén market town again.
- Queue: 73 canon clashes listed; two new jobs in reviews/fixjobs_r149_maya.json; everything else was already queued.

## Open questions for Laurent or community

1. Glyph readings drop glottal marks (canon/maya/script_spec.json: Eb, Ben, Kib, Kaban, Wo, Etz'nab; canon text and calendars:
   Eb', B'en, Kib', Kab'an, Wo', Etz'nab'). RECOMMENDATION: the canon text wins; change the six readings in script_spec.json to
   Eb', B'en, Kib', Kab'an, Wo', Etz'nab' (the modern orthography the rest of the canon uses), redraw the script board and the
   calendar plate only if they print these readings, and log it. Readings are production romanisation (never on in-world signs),
   so no render is affected. Low risk; needs only a yes.
2. The lens clock does not survive its own physics (Priya, engineer). The aquifer plate computes the 16-month margin as
   20 cm x 2,600 km² x specific yield 0.15 = 78 Mm³, but prints the Ghyben-Herzberg rule beside it: a 20 cm fall lifts the salt
   about 8 m, and the fresh water lost is about 41 times larger, which would stretch the margin to decades. RECOMMENDATION (world
   expert): keep the 16-month clock and define the red line as salt upconing under the capital's pumping fields (cones of
   depression at the Tecoh and T'Hó well fields reach the rising interface long before the whole lens thins); redraw one line of
   the aquifer plate and add a canon line. Needs Laurent's ruling because it is the world's central plot.
3. Spelling of Yucatec terms (Itzel): the canon mixes colonial friars' spellings (h-men, hetzmek, Hanal Pixán, Ah Kin, Ah Xupan
   Xiu) with modern ones (Aj, aj k'iin, ts'íib). In a world without friars the modern forms (j-men, jéets' méek', janal pixan) are
   the logical ones. RECOMMENDATION: adopt modern orthography for in-world terms and give our-world forms as glosses, after a
   Yucatec speaker checks the list. Attested historical names (Ah Kukum Xiu) can stay as historians write them.
4. The shoulder cloth (Itzel): readers see "no Maya wears the rebozo" six times; to a Yucatec reader the rebozo (bóoch') is Maya.
   RECOMMENDATION: give the League's knotted backstrap-woven cloth its Yucatec name (bóoch', speaker check) and state the rule once
   ("the long striped rebozo is Mexican dress here"); done in the dress lead, the other repetitions are in captions and specs.
5. "Mayans" in the home banner and contents subtitle (Itzel, Priya): the glossary itself says "Maya" for the people.
   RECOMMENDATION: banner "the Maya never conquered" with "Mayans" kept only as the gloss in the subtitle (site.json).
6. Studio dress plates of living peoples (Priya: reads like a "native types" board; Itzel proud of the language-groups plate):
   RECOMMENDATION: one framing sentence on the plate ("each people's own dress, shown as worn in 2035; open to correction by its
   weavers") and community review of the K'iche', Ixil, Mam, Tsotsil, Tseltal, Q'eqchi', Ch'ol and Itza panels before any reuse.
7. The national motto has no Yucatec form ("The mat is wide"), and the canon's Yucatec names await a speaker: these remain open
   (the reader-facing "provisional until reviewed" notes were removed; the questions stay in reviews/open_questions_maya.md).
8. When is "now"? Story treats the 23 August accord as future; family has Hanal Pixán (November) in the past tense (now fixed to
   present). RECOMMENDATION: the encyclopedia narrates 2035 as a whole year in the present tense; no fixed "today".
9. Numbers to reconcile (continuity editor, Priya): 130 l a head times 6 M equals the whole 780,000 m³ draw cap (no room for the
   Chaak share, hotels, data halls); desalinated water described as piped and as trucked by 2,400 tanker runs a day; tourism at 10 %
   of GDP from 4.5 M visitors (about US$16,000 each); where 6 M people's sewage goes (Chicxulub wastewater works exists in canon
   but no reader page says it).
10. Creative (Mateus): does the League have a national football team, and does it play Brazil? Not canon; a director's call.
11. Sensitivity (Itzel): "at Chichén the locals dress more traditionally for visitors" now reads "many dress more traditionally
    at work"; how Chichén families feel about it is not canon. Living rites (Ch'a Chaak, ajq'ij seed reading, h-men with sastun)
    are rendered by AI: worth asking practitioners before any wider use.

## Site/UX problems seen

- Overview page carries the whole factbook: 36 phone screens with no picture (metrics_maya.json: longest picture-free run 36);
  the ten-kingdom table splits one row per screen and loses its headers. Suggest a "Read the factbook" link or a collapsed block.
- Hero picture repeats as plate 1 one screen later (overview, history, family, language, food, society, climate).
- "On this page" sits at the bottom of long topics (dress s64, architecture s17, city s19); dress is 65 screens.
- Infographic plates (fork of 1546, lens and clock, kinship, script, transit and city maps) are unreadable at 390 px, and the
  full-screen viewer shows them landscape at phone width with the arrows over the chart.
- "What is real, what is invented" (/maya/grades/): the "Still to make" column is about 70 px wide and breaks words mid-word
  ("restitutio / n"); the page is mostly a regeneration queue and reads as a note to the makers.
- The (i) prompt sheet shows machine prompts in capitals with "NEVER" lists and "QUEUED FOR REGENERATION"; readers found it
  confusing (Laurent chose to keep it; maybe a one-line explanation at its top).
- Full-screen viewer shows "1 / 10" on a 9-panel plate (religion).
- Share button on a panel prints a raw link under the picture with no "copied" message.
- Year strip segment names truncated on phones ("Nortes, ...", "Rai...") and the seasons hidden behind taps are easy to miss.
- Scale shots (city) have a title only, no sentence on what to look at (their captions now say what is shown).
- Glossary links: only the first use is linked, and contents-page terms (Columbia) are not linked.
- First screen of every topic loses about 30 % to the sticky header, the premise banner and the contents bar.
- Positive: glossary pop-ups, search, panel-by-panel grids with captions under each picture, "Carry on where you stopped".
- Built site used for this round: site/dist.nosync of 2 Nov (site/dist is empty); the text and caption fixes appear after the next export and build.
