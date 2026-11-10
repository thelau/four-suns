# Cemanahuac universe: world gazetteer, 2035 (Mexica keeper, 31 Oct 2026)

Machine data: `canon/mexica/world_states.json` (states, alliances, trade routes, flashpoints, military) and
`canon/mexica/city_plan.json` (Tenochtitlan). Builders: `work/gazetteer_mexica/` (`states_mexica.py` holds every
entry; `build_world.py` cuts the canon lines from `maps/src/map1_mexica.py`; `build_city.py`; this file is written by
`write_gazetteer.py`). Spec: `docs/16-world-gazetteer-spec.md`. Validate with
`python3 scripts/validate_gazetteer.py mexica` (0 errors, 31 Oct 2026). Canon wins over this file where they differ:
`docs/canon/mexica-timeline.md`, `docs/canon/mexica.md` (Geopolitics), `canon/mexica/geopolitics.md`,
`canon/mexica/factbook.md`. Tags: **A** attested (as in our world), **AD** adapted (a real state, line or plan changed
by the divergence), **I** invented.

**World population 2035: 8.34 billion** in 201 states, Federation units and stateless
regions. Our world's projection for 2035 is about 8.8 billion. The gap is almost all in the Americas (about 0.87
billion against our 1.08): no European mass migration ever reached the interior of either continent, the Federation
holds 150 M on land that in our world carries well over 200 M (our Mexico plus Texas and the south-west), the Atlantic
Republic is 200 M on the seaboard instead of a continental 350 M, and Brasil is a coastal 85 M. Asia (4.86 billion) and
Africa (1.86 billion) are close to our projections, because the demographic transition owes little to the silver;
Europe (0.71 billion with Russia) is a little smaller (no Latin American or South Asian imperial migration back into it).

## The butterfly logic

One change: on 7 July 1520 Cortes dies at Otumba, and the smallpox Narvaez carried burns out on the Totonac coast
(it reaches the Valley only in 1558). Everything below follows from what that removes from the world: New Spain, and
with it Mexican silver as Spanish money and Mexico as Spain's base for everything beyond it.

**What the change removes, in order.** (1) No New Spain: no Zacatecas silver for Spain, no galleon to Manila, no
Legazpi (1565, from New Spain), no Spanish Philippines, no expeditions to Florida, New Mexico or California. (2) No
base for Peru: Pizarro never reaches Cajamarca-scale power, so there is no Potosi silver either (canon). (3) Spain
keeps only the Caribbean islands and Panama, cannot pay for them and leaves by about 1640 (canon). (4) The silver of
the Americas still flows, but westward and by weight: Zacatecco silver goes to China from the 1540s-70s on the Silver
Route, Acapolco-Maynila-Canton, under the Federation (canon). Europe, which in our world received most of it and
re-exported much of it to Asia, receives almost none.

**The Americas (canon frame).** The Federation from the Pacific at 35 N to the lower Mississippi, with its five
members and four treaty provinces; the Maya League; the Allied Nations of the plains, the Great Basin and California
under the Federation guarantee; the Northern Confederacies of the Great Lakes and the north-west (Onondaga among them)
by the wampum-and-cord treaty; the Southeastern Nations; the Atlantic Republic stopped at the Appalachian front
(1776/1783) and British North on the St Lawrence; the Free Caribbean (Compact of Havana, 1840); Tawantinsuyu; and in the
south the Muisca Union, the Carib League, the Amazon Confederacies, the Guarani Confederation, Wallmapu and a coastal
Brasil, all as the canon map draws them. What this gazetteer adds: the canon's collective names are split into the
nations that make them up (six Allied Nations, nine northern confederacies and Arctic nations, four Southeastern
Nations), each with its own council seat, and Central America south of the League, which the old map had shaded as
Federation by mistake, becomes five states that were never conquered (Spain's isthmus faded with the islands):
Cuzcatlan (the Nahuat Pipil), the Lenca Union, the Nicarao Confederacy, the Miskito Kingdom and the Isthmus
Confederacy. Alaska, Russian America that nobody bought, is a republic since 1918; Hawai'i is still a kingdom.

**Europe.** Habsburg power is what the change hurts first, because American silver backed Habsburg credit from the
1540s. (1) The Dutch revolt wins all seventeen provinces in the 1580s (the Pacification of Ghent holds) and France
never takes Artois and Walloon Flanders: the United Provinces run from Groningen to Arras. (2) The Spanish relief of
Malta comes too late (1565): Ottoman until 1914. (3) Portugal is never joined to Spain; the Succession War (1701-14)
ends in a partition into Castile (still styled Spain) and the Crown of Aragon; Britain returns Gibraltar in 1783.
(4) In the Empire, Charles V's Spanish-paid army never wins the Schmalkaldic War (1547): the Protestant princes keep a
loose Empire, and the Bohemian estates win in 1620 because no Spanish money reaches the White Mountain: the **Crown of
Bohemia** keeps Silesia (Prussia never takes it in 1742). (5) Without silver-backed loans the Habsburgs lose Royal
Hungary to the Ottomans after 1540, and no Habsburg army reconquers it after 1683; the Transylvanian princes and the
Danube principalities free themselves as the Ottoman tide ebbs and federate on Kossuth's attested plan (1862): the
**Danubian Confederation** from Slovenia and Slovakia to Moldavia and Serbia. Bulgaria keeps its San Stefano Macedonia
(1878) and Albania its Kosovo, since no Congress of great powers cut them back. (6) A Habsburg house without Bohemia or
Hungary is one German house among many; Brandenburg never gains Ducal Prussia (a Polish fief until 1657 in our world)
nor Silesia, so there is no great Prussia. The 1848 Frankfurt parliament succeeds: **Germany** is a federation of the
German states with Austria, from the Rhine to the Oder. (7) No Prussia, a weak Austria and a Russia held at the Dnieper
mean no partitions of Poland (1772-95): the **Commonwealth of the Three Nations** (the Hadiach union of 1658, A, that
failed in our world) runs from Konigsberg and Gdansk to Kyiv. (8) Russia, shut out of the west, turns south and east:
the Black Sea steppe and Crimea (1783), the Caucasus and Turkestan (independent since 1991), Siberia, but never Alaska
(no buyer) and never the Amur and the Ussuri (no weakened Qing, below); its Baltic provinces (1721) left in 1918.
Scandinavia, Italy, Switzerland, Ireland and Britain keep borders like ours, each for its own stated reason (copper and
Baltic tolls, Italian and Irish questions); the 1945 border moves and expulsions never happened.

**Asia.** The Ming and the Qing still run on American silver (canon: China depends on it), but it arrives across the
Pacific under Mexica terms. Europe has little bullion to pay for Asian goods, so the East India companies stay
traders and never become armies. That single fact removes British India: no Company wars, no Plassey-scale conquest,
no Raj. The Mughal successor states of the 1700s become nations: Hindustan, the Maratha Union, Bengal (the whole
subah, never partitioned), Hyderabad, Mysore, Travancore, Rajputana, the Sikh Punjab with Kashmir, Sindh, Kalat, a
Nepal that keeps Kumaon and Sikkim, a Burma that keeps Assam, a Lanka under Kandy. With no Indian opium there is no
opium trade to reverse China's silver flow, no Opium Wars and no treaty ports: China keeps Taiwan, Hong Kong, Macao
and the Amur and Ussuri lands (Nerchinsk, 1689, still holds). With no Atlantic power on the Pacific there is no
Perry: Japan opens slowly and builds no empire, so Korea is one state. The Dutch, rich at home but short of silver in
Asia, hold the spice islands and Batavia for a century and lose them; the sultanates survive: Johor-Riau across the
Strait (never split in 1824), Mataram on Java, Aceh, the Sriwijaya Union of Sumatra, Gowa on Sulawesi, Brunei with
Sarawak, and the Sultanate of Maynila (canon) with Sulu's North Borneo. Siam keeps Laos, Angkor and the northern Malay
states; Vietnam and Cambodia were never French.

**The Middle East and the Indian Ocean.** With no India to protect, Britain stays out of the 1839-40 Oriental crisis:
Muhammad Ali's Egypt keeps Syria, the Hejaz and the Sudan and is a great power of the Nile and the Levant (Jerusalem one
province, never partitioned); the Ottoman State keeps Anatolia, Mesopotamia to Kuwait and Cyprus, its price revolution
milder without American silver. Without British treaties in the Gulf, the Omani sea state of Said bin Sultan is never
split (the 1861 Canning award did that): Oman and Zanzibar holds the Trucial coast, Zanzibar and the Swahili coast.
Persia keeps Herat (taken 1856, A) and Bahrain; Najd absorbs Qatar; Yemen keeps Aden and Asir.

**Africa.** The scramble had a starter: Leopold II's Congo and the Berlin Conference (1884-85). With the Seventeen
Provinces whole there is no Belgium, no Leopold and no conference. Colonies stay coastal and few: France in Algeria
(1830) and Senegal, Portugal in Angola and Mozambique, the Dutch Cape, British Sierra Leone, and Liberia from the
Atlantic Republic's freedmen. The rest of the continent modernised by trade and federated from its own states between
the 1880s and the 1960s, and its borders follow those states and their rivers, not colonial lines: Sokoto, Bornu,
Oyo, the Edo-Aro Federation, Asante, Dahomey, Kong, Moogo, Segou-Masina, Songhai, the Kel Tamasheq, Futa Jallon,
Kongo on both banks, the Lunda-Luba Union, Manyema (Tippu Tip's), the Nzadi river federation, Buganda, the Nyamwezi
federation, Kirinyaga, KwaZulu, the Transvaal, the Cape, Zimbabwe, Barotseland, Maravi, Merina Madagascar, an Ethiopia
with Massawa (1885, A) and a Somalia of the sultanates. Where an African border still matches ours, the entry says why
(an island, a kingdom's own frontier, a French Algeria that did happen).

**Oceania and the poles.** Britain still loses the thirteen colonies (1783) and still sends convicts to Botany Bay
(1788): Australia exists, smaller, and Western Australia left it in 1934 (the 1933 vote carried, A). No colonial power
reached the central Pacific: Hawai'i, Tahiti, Tonga, Samoa, Fiji and Kanaky are kingdoms or republics of their own;
the Marianas met the Silver Route as traders (Guahan is its 13 N waystation); New Guinea is one federation. Antarctica
and the sub-Antarctic islands are a treaty reserve.

## The Federation: core, members, provinces (ruling of 31 Oct 2026)

| Unit | Status | Capital | Population 2035 (M) | Territory |
|---|---|---|---|---|
| Excan Tlatoloyan (Mexica Federation) | federal core (Mexica altepetl and federal provinces) | Tenochtitlan | 111.4 | Mexico without the units below and the Maya lands; the US south-west to the canon frontier |
| Tlaxcallan | member (veto) | Tlaxcallan | 2.4 | Tlaxcala |
| Purepecha (Irechequa) | member (veto) | Tzintzuntzan | 6.5 | Michoacan |
| Cholollan | member (veto) | Cholollan | 3.2 | Puebla-Cholula valley (ring) |
| Metztitlan | member (veto) | Metztitlan | 0.9 | Sierra Alta of Hidalgo (ring) |
| Yopitzinco | member (veto) | Yopitzinco (Ayutla) | 0.8 | Costa Chica east of Acapolco (ring) |
| Huaxyacac (Oaxaca) | treaty province (no veto) | Huaxyacac | 8.5 | Oaxaca |
| Totonacapan and the Gulf coast | treaty province (no veto) | Cempoallan | 10.5 | Veracruz south of the Tuxpan, with Coatzacualco |
| Huasteca (Cuextlan) | treaty province (no veto) | Tampico | 4.2 | Panuco to Soto la Marina (canon map ring) |
| Xoconochco | treaty province (no veto) | Xoconochco | 1.6 | Tonala to the Suchiate (canon map ring) |
| **Federation** | | Tenochtitlan | **150.0** | **2.75 M km2, 55 per km2** |

The capital district (30 M) and the big federal cities (Acapolco 4 M, Tonallan 3.4 M, Yaanga 3.2 M, Zacatecco 3 M) lie
in the core; Coatzacualco (3.5 M) is a federal treaty port inside the Gulf province; Cholollan city (2 M) is the
member's seat. **Area corrected:** the factbook's 3.8 M km2 cannot fit the canon frontier; measured from these units the
Federation is 2.75 M km2 (core 2.46, members 0.08, provinces 0.21), so the national density is 55 per km2, not 39.

## Blocs and treaties

| Bloc | Kind | Seat | Members | Note |
|---|---|---|---|---|
| Concord of the Continent | treaty | Tenochtitlan | Excan Tlatoloyan (Mexica Federation), Maya League, Free Caribbean (Compact of Havana), Pacific Shore Nations, Numu and Newe Nations (Great Basin), Dine Bikeyah and the Pueblos, Oceti Sakowin and the Plains Confederacy, Comancheria (Numunuu, Kiowa and Wichita), Osage and Caddo League, Haudenosaunee (the Longhouse), Ohio Confederacy (the United Nations of the Ohio), Anishinaabe (Three Fires Confederacy), Prairie Confederacy (Dakota, Ioway, Sauk and Meskwaki), Iron Confederacy (Nehiyaw-Pwat), Niitsitapi (Blackfoot Confederacy), Coast Salish and Plateau Nations, Innu, Eeyou and Inuit Nations, Tawantinsuyu | Non-aggression, shared quake and drought relief, no foreign bases; each answers "in its own manner" (canon). Members: the Federation, Tawantinsuyu, the Maya League, the Allied Nations, the Northern Confederacies, the Free Caribbean. |
| Pacific Compact | defence | Acapolco | Excan Tlatoloyan (Mexica Federation), Tawantinsuyu, Sultanate of Maynila | Federation, Tawantinsuyu, Maynila: sea lanes, escort and mutual rescue (canon); grew from the Two Suns treaty of 1957. |
| Silver Weights Convention | trade | Tlacopan | Excan Tlatoloyan (Mexica Federation), Atlantic Republic, Tawantinsuyu, China, Sultanate of Maynila | The Federation chairs; China and the Atlantic Republic hold seats; Maynila and Tawantinsuyu attend the yearly Silver Weighing; 2035 revision due (China wants a silver-gold basket). |
| Council of the Two Seas | trade | Acapolco and Coatzacualco in turn | Excan Tlatoloyan (Mexica Federation), Maya League, Free Caribbean (Compact of Havana), Atlantic Republic, Tawantinsuyu, China, Sultanate of Maynila | Pacific and Gulf shipping and anti-piracy; Maynila and the Free Caribbean seated (canon). |
| Nauhcampa Round (the four directions) | treaty | rotating: Tenochtitlan, Qosqo, Ichkaansiho', Onondaga | Excan Tlatoloyan (Mexica Federation), Maya League, Haudenosaunee (the Longhouse), Tawantinsuyu; observers: Muisca Union, Amazon Confederacies, Brasil, Wallmapu | Summit every 260 days on 1 Ollin, round hall, no head table (canon); observers: Muisca Union, Amazon Confederacies, Brasil, Wallmapu (canon). |
| Allied Nations guarantee | defence | Tenochtitlan | Excan Tlatoloyan (Mexica Federation), Pacific Shore Nations, Numu and Newe Nations (Great Basin), Dine Bikeyah and the Pueblos, Oceti Sakowin and the Plains Confederacy, Comancheria (Numunuu, Kiowa and Wichita), Osage and Caddo League | Federation defence consultation for the interior nations, a buffer against the Atlantic Republic (canon); its members are the Allied Nations. |
| Wampum-and-cord treaty (the Northern Confederacies) | treaty | Onondaga | Excan Tlatoloyan (Mexica Federation), Haudenosaunee (the Longhouse), Ohio Confederacy (the United Nations of the Ohio), Anishinaabe (Three Fires Confederacy), Prairie Confederacy (Dakota, Ioway, Sauk and Meskwaki), Iron Confederacy (Nehiyaw-Pwat), Niitsitapi (Blackfoot Confederacy), Coast Salish and Plateau Nations, Innu, Eeyou and Inuit Nations | The old alliance of the Federation with the Northern Confederacies, renewed by an exchange of a wampum belt and a knotted cord; Great Lakes timber (canon). |
| Silver bloc | trade |  | Excan Tlatoloyan (Mexica Federation), Maya League, Free Caribbean (Compact of Havana), Tawantinsuyu, Sultanate of Maynila | Federation, Tawantinsuyu, Maynila, the Free Caribbean and, loosely, the Maya League (canon). |
| Atlantic bloc | trade |  | Atlantic Republic, British North, United Kingdom | Atlantic Republic, British North and Britain, with the Gulf commercial houses (canon names the first two). |
| Council of the Southeastern Nations | treaty | Chota | Cherokee Nation (Tsalagi), Muscogee Confederacy, Choctaw and Chickasaw Nations, Calusa and Timucua Nations | Trade and border consultation among the Cherokee, Muscogee, Choctaw-Chickasaw and Calusa-Timucua; consults the Federation on the Mississippi (canon: "trade, border consultation"). |
| European Concert | trade | Brussels | United Kingdom, Ireland, United Provinces (the Seventeen Provinces), France, Castile (styled Spain), Crown of Aragon, Portugal, Italy, Malta, Switzerland, Denmark, Norway, Sweden, Finland, Iceland, Greece, Latvia, Estonia, Germany (the German Federation), Crown of Bohemia, Commonwealth of the Three Nations (Poland, Lithuania, Ruthenia), Danubian Confederation, Bulgaria, Albania | The 1815 concert of powers grown into a customs and consultation council; no common army. |
| Arabian Sea League | trade | Muscat | Yemen, Sultanate of Oman and Zanzibar, Persia, Sindh, Kalat (Balochistan), Maratha Union, Mysore, Travancore (Kerala), Lanka, Maldives | The monsoon ports from Zanzibar to Ceylon: shipping, fisheries, the dhow-to-container trade. |
| Delhi Council | trade | Delhi | Punjab (Sarkar-i Khalsa), Sindh, Hindustan, Maratha Union, Rajputana, Bengal, Hyderabad (the Deccan), Mysore, Travancore (Kerala), Nepal | Customs and rivers council of the Mughal successor states (founded 1950s); the Indus and Ganges waters. |
| Straits Council | trade | Singapura | Vietnam (Dai Nam), Siam, Cambodia, Johor-Riau, Brunei, Sultanate of Maynila, Mataram (Java), Aceh, Sriwijaya Union (Sumatra), Bali and the Sunda Isles, Gowa (Sulawesi), Maluku (Ternate and Tidore), Banjar (Borneo), Timor | South-East Asian states of the straits and the Mekong: navigation, fisheries, tariffs. |
| Council of African States | treaty | Addis Ababa | Ethiopia, Somalia, Buganda (Uganda), Rwanda, Burundi, Kirinyaga (Kenya highlands), Unyamwezi (Tanganyika interior), Mozambique, Maravi (Malawi), Madagascar, Comoros, Mascarene Republic, Zimbabwe (Mthwakazi-Rozvi), Lunda-Luba Union, Barotseland (Bulozi), Kongo, Angola (Ndongo), Nzadi Federation (the river basin), Manyema, Dar al-Kuti (Ubangi), Wadai, Bornu, Sokoto Caliphate, Oyo (the Yoruba states), Edo-Aro Federation, Dahomey, Asante, Kong (Ivory Coast), Moogo (Mossi kingdoms), Mali (Segou and Masina), Songhai, Kel Tamasheq Confederacy (Azawagh and Air), Senegambia, Futa Jallon (Guinea), Sierra Leone, Liberia, Bidan Emirates (Mauritania), Bamum Federation (Cameroon), Ogooue Union (Gabon and Rio Muni), Cape Republic, South African Republic (Transvaal), KwaZulu, Lesotho, Eswatini, Botswana, Namib Federation | All African states but the Maghreb and Egypt; consultation, river basins. |

## Trade routes and the Federation's partners

Shares of Federation trade (factbook: China 31, Free Caribbean 12, Atlantic Republic and British North 11, Tawantinsuyu 9, Maynila 7, Maya League 6, others 24; the keeper splits the 24 among the states below).

| Route | From | To | Goods | Volume | Note |
|---|---|---|---|---|---|
| Silver Route | Excan Tlatoloyan (Mexica Federation) | Sultanate of Maynila | silver by weight, cacao, cochineal, composites, vaccines, chips, silk, porcelain, rice | high | Acapolco to Maynila, about three weeks (canon); the Fujian junk crossing of ~1537, regular by the 1570s. Wing-sail freighters. |
| Silver Route: Maynila to Canton | Sultanate of Maynila | China | silver by weight, chips, machines, silk | high | The China leg; Canton houses settle by silver weight. |
| Northern return (the Kuroshio) | China | Excan Tlatoloyan (Mexica Federation) | machines, chips, silk, tea | high | The return leg Mexica pilots learned from the Fujian junks: the Kuroshio and the westerlies, landfall off the Pacific Shore, down the coast past Yaanga to Acapolco. |
| Gulf Route | Totonacapan and the Gulf coast | Free Caribbean (Compact of Havana) | cacao, cochineal, cloth, oil, sugar, tobacco, rum | high | Coatzacualco to Havana and Santo Domingo since the 1580s (canon); shadowed by an Atlantic squadron since the 2029 convoy incident. |
| Tehuantepec land bridge (freight maglev) | Totonacapan and the Gulf coast | Huaxyacac (Oaxaca) | containers, oil, grain | high | The interoceanic link: Coatzacualco to the Pacific harbour at Tecuantepec; the reason no Panama canal was ever paid for. |
| Two Suns route | Excan Tlatoloyan (Mexica Federation) | Tawantinsuyu | lithium, copper, tin, potatoes, cacao, vaccines, seismic isolators | medium | Acapolco to Rimaq (Callao): copper-for-cacao since the 1957 Two Suns treaty; Ecuador-West Mexico sea trade is attested from about 600 CE. |
| Gulf-Atlantic lane | Totonacapan and the Gulf coast | Atlantic Republic | grain, finance, aerospace parts, oil, chocolate, textiles | medium | Coatzacualco to New York through the Florida Strait; the first Republic embassy came this way in 1796 (canon). |
| Xicalanco coast road | Totonacapan and the Gulf coast | Maya League | cacao, honey, timber, water | medium | The pochteca coast route to the Maya ports (Xicalanco trade is attested) and the Usumacinta water deal. |
| Silver line and the northern rail | Excan Tlatoloyan (Mexica Federation) | Comancheria (Numunuu, Kiowa and Wichita) | silver, grain, maize, cattle-free meat, oil | medium | Tenochtitlan to Zacatecco and the Red River crossings into the Allied Nations. |
| Hawai'i lane | Excan Tlatoloyan (Mexica Federation) | Kingdom of Hawai'i | cacao, composites, fruit | low | Acapolco to Honolulu. |

**Trade shares (%):** China 31; Free Caribbean (Compact of Havana) 12; Atlantic Republic 10; Tawantinsuyu 9; Sultanate of Maynila 7; Maya League 6; Japan 1.8; Muisca Union 1.4; Korea 1; Haudenosaunee (the Longhouse) 1; Cuzcatlan 1; British North 1; Pacific Shore Nations 0.9; Comancheria (Numunuu, Kiowa and Wichita) 0.8; Brasil 0.8; Osage and Caddo League 0.7; United Provinces (the Seventeen Provinces) 0.6; Ohio Confederacy (the United Nations of the Ohio) 0.6; Numu and Newe Nations (Great Basin) 0.6; Mataram (Java) 0.6; Guarani Confederation 0.6; Oceti Sakowin and the Plains Confederacy 0.5; Muscogee Confederacy 0.5; Lenca Union 0.5; Johor-Riau 0.5; Dine Bikeyah and the Pueblos 0.5; Anishinaabe (Three Fires Confederacy) 0.5; Vietnam (Dai Nam) 0.4; United Kingdom 0.4; Siam 0.4; Nicarao Confederacy 0.4; Isthmus Confederacy 0.4; Germany (the German Federation) 0.4; France 0.4; Coast Salish and Plateau Nations 0.4; Choctaw and Chickasaw Nations 0.4; Cherokee Nation (Tsalagi) 0.4; Prairie Confederacy (Dakota, Ioway, Sauk and Meskwaki) 0.3; Maratha Union 0.3; Kingdom of Hawai'i 0.3; Egypt (Misr) 0.3; Bengal 0.3; Australia 0.3; Amazon Confederacies 0.3; Sultanate of Oman and Zanzibar 0.2; South African Republic (Transvaal) 0.2; Russia 0.2; Ottoman State 0.2; Mysore 0.2; Crown of Aragon 0.2; Castile (styled Spain) 0.2; Carib League 0.2; Calusa and Timucua Nations 0.2; Wallmapu 0.1; Portugal 0.1; Persia 0.1; Niitsitapi (Blackfoot Confederacy) 0.1; Miskito Kingdom 0.1; Iron Confederacy (Nehiyaw-Pwat) 0.1; Alaska (Alaxsxaq) 0.1.

## Flashpoints

- **Xoconochco border posts** (-92.15, 14.70): The Maya League claims two river-mouth posts; the 2031 cacao-labour clash; the Treaty of Chiapas belt under review (canon).
- **Gulf lane and the Atlantic squadron** (-90.00, 23.50): An Atlantic Republic squadron has shadowed the Gulf Route since the 2029 convoy incident; Two Seas hotline (canon).
- **Usumacinta water lever** (-91.42, 17.47): The 2035 drought hits the Maya League; the Federation's water-for-cacao offer is called a lever by the Maya council (canon).
- **Silver Weights revision** (-99.19, 19.46): China wants a silver-gold basket; the Treasurer of Tlacopan refuses (canon).
- **The AI-reading dispute (Texcoco dike halls)** (-99.10, 19.43): The day-sign booth scandal and a Chinese early-warning proposal that would read, not only count (canon).
- **Northern frontier at Zacatecco** (-102.58, 22.77): The jaguar order's northern command; northern river water (our Rio Grande) and the Red River crossings (canon).
- **Allegheny front** (-80.00, 40.44): A standing fear: the Atlantic Republic pushing west into the interior; Haudenosaunee and Ohio Confederacy posts face Republic towns across the Kittatinny and the Blue Ridge.
- **Darien canal question** (-79.00, 8.90): The Atlantic Republic again proposes a sea-level canal through the Isthmus Confederacy; the Federation answers with Tehuantepec maglev tariffs.
- **Spratly shoals** (114.50, 10.00): China and Maynila fishing fleets on the same reefs.
- **Haishenwai and the Ussuri** (131.90, 43.10): Russia's old claim to the Pacific coast it never got; border patrols on the Ussuri.
- **Indus waters** (71.50, 30.00): Punjab's dams against Sindh's delta; the Delhi Council arbitrates.

## Military postures

- **Excan Tlatoloyan (Mexica Federation)**: The dike doctrine: denial and resilience, never threat; eagle order (civil defence and rescue) 380,000, jaguar order 210,000, lake and sea flotilla 25,000, sky and watch 18,000, reserve 4.2 M; 2.3 % of GDP; no nuclear weapons, no bases in the capital, no foreign bases (canon). Bases: Acapolco naval hall; Northern frontier command, Zacatecco; Texcoco dike halls (watch room and cyber unit; not a base); Popocatepetl ash zone (drill ground); Red River crossing posts.
- **Totonacapan and the Gulf coast**: Federal naval hall in the treaty port (canon). Bases: Coatzacualco naval hall.
- **Xoconochco**: Federal frontier posts and the satellite launch pad (canon). Bases: Xoconochco launch pad; Suchiate frontier posts.
- **Huaxyacac (Oaxaca)**: Guard of the Tehuantepec land bridge (canon). Bases: Tehuantepec land-bridge guard.
- **Atlantic Republic**: Largest navy and air force of the world; nuclear armed; a Gulf squadron shadows the Gulf Route. Bases: Fleet base, Norfolk; Gulf squadron, Charleston; Bermuda station.
- **China**: Largest army; nuclear armed; a blue-water Pacific fleet; non-aligned. Bases: South Sea fleet, Canton; North Pacific fleet, Haishenwai.
- **Tawantinsuyu**: Strongest land army of South America; defensive; Pacific Compact escorts. Bases: Rimaq sea guard; Qosqo defence house.
- **Maya League**: Small forest-based defence force; the 20 km demilitarised belt (canon). Bases: Usumacinta forest command.
- **Sultanate of Maynila**: Pacific Compact navy: escort and rescue on the Silver Route. Bases: Maynila bay; Jolo sea guard.
- **Russia**: Land power without a warm Pacific port; nuclear capability renounced in 1991. Bases: Sovetskaya Gavan.

## States and regions


### North America, Central America and the Caribbean

**Excan Tlatoloyan (Mexica Federation)** [I] — focus; capital Tenochtitlan; 111.4 M; to the Federation: self. The Triple Alliance that outlived Otumba: the Valley altepetl, the Silver Route north and the federal provinces from the Pacific at 35 N to the lower Mississippi. The pivot of a tripolar world: it holds the silver weight, two ocean gateways and the quake and AI-audit standards, and it is non-nuclear by law (1975). *Why:* The single divergence (Cortes dies at Otumba, 7 Jul 1520; smallpox late). The northern frontier is the mapped canon line of rivers and desert edges (Tehachapi, the Gila, the Caprock, the Red River, the lower Mississippi), where the Federation's silver roads stopped and the allied nations began. Federation total 150 M with the members and provinces below; area 2.74 M km2 (measured from these units, ruling of 31 Oct 2026).

**Tlaxcallan** [AD] — state; member (veto) of the Federation; capital Tlaxcallan; 2.4 M; to the Federation: self. The never-conquered rival that hosted Cortes and would not fight on: a member with a veto, the Tlatocan's speaker (Mazatl Ixtlilcuahuac) and the loudest critic of AI. *Why:* Canon: Tlaxcallan joined by the 1611 Flower Treaty. Its 1519 territory is close to the modern state (the Tlaxcala-Puebla valley under Matlalcueye), so the unit fits.

**Purepecha (Irechequa)** [AD] — state; member (veto) of the Federation; capital Tzintzuntzan; 6.5 M; to the Federation: self. The western kingdom the Mexica never beat (Taximaroa, 1478): own language and ruler, copper axe tokens from the Tzintzuntzan mint, a member with a veto since 1611. *Why:* Canon member. The Purepecha frontier of 1519 ran on the Lerma, Lake Chapala and the Balsas, close to the Michoacan unit; the map's spill into Jalisco, Colima and Guanajuato is dropped.

**Cholollan** [AD] — state; member (veto) of the Federation; capital Cholollan; 3.2 M; to the Federation: self. The pilgrim city of the Tlachihualtepetl (no church ever stood on it) and the Cuetlaxcoapan plain; 2 M in the city, a member with a veto. *Why:* Canon member. Cholollan was an altepetl of its own between Tlaxcallan and Huexotzinco; drawn as the Puebla-Cholula valley (keeper's ring) inside the Puebla unit.

**Metztitlan** [AD] — state; member (veto) of the Federation; capital Metztitlan; 0.9 M; to the Federation: self. The unconquered Otomi-Nahua lordship of the barrancas north-east of the Valley; orchards, maguey and the Molango manganese; a member with a veto. *Why:* Canon member (Metztitlan stayed independent of the Triple Alliance in 1519, A). Drawn as the Sierra Alta of Hidalgo (keeper's ring).

**Yopitzinco** [AD] — state; member (veto) of the Federation; capital Yopitzinco (Ayutla); 0.8 M; to the Federation: self. The Yopi coast and mountains east of Acapolco, never tributary in 1519; cacao, coastal forest and the guard of Acapolco's eastern shore; a member with a veto. *Why:* Canon member (Yopitzinco was an unconquered enclave, A). Drawn from the Costa Chica inland of Acapolco (keeper's ring); Acapolco itself stays a federal port.

**Huaxyacac (Oaxaca)** [AD] — state; treaty province (no veto) of the Federation; capital Huaxyacac; 8.5 M; to the Federation: self. The Zapotec and Mixtec valleys, the Mixteca cochineal and the Pacific end of the Tehuantepec land bridge; the oldest source of migrants to the capital. *Why:* Canon: a 1519 tribute province converted into a treaty province after 1611 (ruling G9). The tribute province of Coyolapan and the Mixteca fit the Oaxaca unit.

**Totonacapan and the Gulf coast** [AD] — state; treaty province (no veto) of the Federation; capital Cempoallan; 10.5 M; to the Federation: self. The Gulf coast from the Huasteca to the Isthmus: vanilla curing yards, oil and the treaty port of Coatzacualco (3.5 M), the Gulf Route's home harbour and the Atlantic end of the Tehuantepec maglev. *Why:* Canon treaty province (G9). The Veracruz unit is the 1519 Gulf tribute coast; its northern end beyond the Tuxpan (21 N) is given to the Huasteca.

**Huasteca (Cuextlan)** [AD] — state; treaty province (no veto) of the Federation; capital Tampico; 4.2 M; to the Federation: self. The Teenek (Huastec) lowlands and mountain slopes from the Panuco north along the coast: citrus, sugar-free cane syrup, round-hall towns on flood plinths, the Panuco oil port. *Why:* Canon treaty province (G9), drawn as on the map (the east slope and coastal plain between the Panuco and the Soto la Marina) across five Mexican units; Metztitlan's ring is taken out of it.

**Xoconochco** [AD] — state; treaty province (no veto) of the Federation; capital Xoconochco; 1.6 M; to the Federation: self. The Pacific cacao coast below the Chiapas mountains: cacao under shade trees, the quetzal cloud forest and the Federation's satellite launch pad at 15 N; a 2031 labour clash and Maya claims to two river-mouth posts. *Why:* Canon (G8): Ahuitzotl's 1486-1502 conquest made it the cacao province; drawn as on the map (Tonala to the Suchiate below the Sierra crest), cut from the Chiapas unit the Maya League holds.

**Maya League** [I] — confederacy; capital Ichkaansiho'; 32 M; to the Federation: partner; 6 % of Federation trade. The autonomous Maya kingdoms that Spain never reached: cacao, timber, honey and the Usumacinta water; 6 % of Federation trade. Treaty of Chiapas (1912) and a 20 km demilitarised belt; the 2035 drought strains it. *Why:* Canon: the Yucatan campaigns never left Cuba. Borders as on the canon map: the peninsula, Tabasco, highland Chiapas, the Peten and the Guatemalan highlands, Belize.

**Cuzcatlan** [AD] — state; capital Cuzcatlan; 7.5 M; to the Federation: partner; 1 % of Federation trade. The Pipil (Nahuat) state of the Pacific slope: the Federation's closest kin outside it, cacao and balsam exports, students in Tenochtitlan. *Why:* Alvarado's 1524 conquest was launched from New Spain and never happened. The Pipil lordship of Cuzcatlan (A) held its coast; its frontier with the Lenca on the Lempa and the Goascoran is close to the modern line, so the unit fits.

**Lenca Union** [I] — confederacy; capital Comayagua; 9 M; to the Federation: partner; 0.5 % of Federation trade. The highland Lenca and their neighbours of the Honduran interior: coffee, silver of their own, pine; a cacao and textile partner. *Why:* With no New Spain and no Peru, Spain's 1520s Honduras ventures (Olid, Pedrarias) withered; the Lenca who fought Spain under Lempira (1537, A) held their highlands. The Caribbean coast east of the Patuca is Miskito.

**Nicarao Confederacy** [AD] — confederacy; capital Quauhcapolca; 6 M; to the Federation: partner; 0.4 % of Federation trade. The Pacific lake country of Nicaragua and Nicoya: Nahua (Nicarao) and Chorotega towns on the great lakes, cacao (once their money, A), maize, geothermal power. *Why:* Hernandez de Cordoba's 1524 conquest depended on Panama and Pedrarias; Spain's isthmus faded after 1530 and withdrew by about 1640 (canon), so the monexico councils (A) survived. Nicoya joins the lake towns as in 1520.

**Miskito Kingdom** [AD] — state; capital Bilwi; 1.4 M; to the Federation: partner; 0.1 % of Federation trade. The Caribbean coast from the Patuca to the San Juan: a Miskito monarchy (A, crowned from the 1680s) that traded with the Free Caribbean and never fell to a republic. *Why:* In our world British protection ended in 1860 and Nicaragua annexed the coast in 1894; here no Spanish-descended republic exists to annex it.

**Isthmus Confederacy** [I] — confederacy; capital Panamá; 7.5 M; to the Federation: partner; 0.4 % of Federation trade. The isthmus between the lakes and the Darien: Ngabe, Bribri and Guna lands and the old Spanish port of Panamá; a railway (1850s) but no canal, by its own vote. *Why:* Canon: Spain settled Panama in the 1520s but, with no Peru and no silver, withdrew by about 1640. With the Federation's Tehuantepec land bridge carrying the interoceanic freight, no power ever paid for a canal.

**Free Caribbean (Compact of Havana)** [I] — federation; capital Havana; 42 M; to the Federation: partner; 12 % of Federation trade. The Greater and Lesser Antilles and the Bahamas, freed from the English, French and Dutch ports by 1830: sugar, tobacco, rum; 12 % of Federation trade and dependent on its cacao and oil. Taino-creole, French-creole, English-creole and a Spanish residue. *Why:* Canon (G10): Spain withdrew from the islands about 1640; the island polities rose 1804-1830 and signed the Compact of Havana in 1840. The ABC islands, San Andres and the Virgin Islands joined the Compact.

**Pacific Shore Nations** [I] — confederacy; one of the Allied Nations; capital Yelamu; 9 M; to the Federation: ally; 0.9 % of Federation trade. The Central Valley, the Bay and the coast north of 35 N: irrigated acorn-and-maize farming, wine-free orchards, the Bay ports; Silver Route ships return past it on the northern gyre. *Why:* Canon map: the Allied Nations hold California north of about 35 N and Oregon south of 44 N. With no Spanish missions (1769) and no gold-rush republic (1849) the coastal peoples were never cleared; the Federation guarantee dates from the 1780s frontier.

**Numu and Newe Nations (Great Basin)** [I] — confederacy; one of the Allied Nations; capital Timpanogos; 6 M; to the Federation: ally; 0.6 % of Federation trade. The Great Basin and the Ute Rockies: herding-free range, pinyon and irrigated valleys, turquoise, lithium brines and the Federation's northern solar fields under treaty. *Why:* Canon map (Great Basin nations under the guarantee). No Mormon settlement (1847) and no Mexican or United States cession; the Ute mountains join the basin nations as their council did in the 1700s.

**Dine Bikeyah and the Pueblos** [I] — confederacy; one of the Allied Nations; capital Ogha Po'oge; 3.5 M; to the Federation: ally; 0.5 % of Federation trade. The canyon plateau and the upper river valley of the Pueblos north of the Federation frontier: Pueblo towns, Dine herding of turkeys and goats, silver and turquoise work. *Why:* No Onate (1598) and no Pueblo Revolt to fight (1680): the Pueblos and the Dine stay on their land. The southern edge is the canon frontier on the Gila and the northern edge of the Chihuahuan desert.

**Oceti Sakowin and the Plains Confederacy** [I] — confederacy; one of the Allied Nations; capital Paha Sapa; 5 M; to the Federation: ally; 0.5 % of Federation trade. The high plains west of the Missouri: bison ranges restored by law, maize on the river bottoms, wind farms; the Black Hills are its council ground. *Why:* Canon map: the Allied Nations reach the Missouri and its Three Forks. Horses came by the Caribbean in the 1600s (canon) and the plains peoples rose as they did in our world, but no railway republic ever crossed them.

**Comancheria (Numunuu, Kiowa and Wichita)** [I] — confederacy; one of the Allied Nations; capital Wichita; 5.5 M; to the Federation: ally; 0.8 % of Federation trade. The southern plains north of the Red River: wheat-free maize and sorghum, oil under treaty, the Federation's busiest frontier crossings on the Red River. *Why:* The Comanche held these plains in our world until the 1870s; here no Texan or United States frontier ever advanced. The southern edge is the canon frontier (the Caprock and the Red River).

**Osage and Caddo League** [I] — confederacy; one of the Allied Nations; capital Kappa; 5.5 M; to the Federation: ally; 0.7 % of Federation trade. The Ozarks and the Arkansas valley between the Red River and the Missouri: river ports, timber, cotton-free farming, the Federation's Mississippi crossings. *Why:* Canon map: Allied land west of the Mississippi up to St Louis and the Missouri. The Caddo (Hasinai, A) and the Osage held this country before Louisiana was sold; here it was never claimed.

**Haudenosaunee (the Longhouse)** [I] — confederacy; one of the Northern Confederacies; capital Onondaga; 12 M; to the Federation: ally; 1 % of Federation trade. The Six Nations from the Hudson to the Allegheny: Great Lakes timber, the Allegheny front facing the Atlantic Republic, and Onondaga, which hosts the Nauhcampa Round in turn. *Why:* Canon: the Northern Confederacies (incl. Onondaga) are an old ally by a wampum-and-cord treaty, and the Atlantic Republic stops at the Appalachian front and the Hudson. The Kittatinny and Hudson lines are cut from the map.

**Ohio Confederacy (the United Nations of the Ohio)** [I] — confederacy; one of the Northern Confederacies; capital Kekionga; 16 M; to the Federation: ally; 0.6 % of Federation trade. The Ohio valley and the prairie to the Mississippi: maize and soy belts, steel at Shikaakwa, river barges. *Why:* The western confederacy of 1786-1795 (A) won where ours lost: the Atlantic Republic, stopped at the Allegheny, never fought Fallen Timbers. The Ohio and the Mississippi are its canon edges.

**Anishinaabe (Three Fires Confederacy)** [I] — confederacy; one of the Northern Confederacies; capital Michilimackinac; 14 M; to the Federation: ally; 0.5 % of Federation trade. The upper Great Lakes and the Shield: wild rice, fisheries, timber, iron and the lake ports of Waawiyaataanong and Tkaronto. *Why:* Canon: Northern Confederacies across the Great Lakes. The Three Fires (A) kept the straits because no British or American frontier crossed the lakes; the Frontenac Arch edge of British North is cut from the map.

**Prairie Confederacy (Dakota, Ioway, Sauk and Meskwaki)** [I] — confederacy; one of the Northern Confederacies; capital Bdote; 7 M; to the Federation: ally; 0.3 % of Federation trade. The tall-grass prairie east of the Missouri: maize and wild rice, the upper Mississippi, the Bdote confluence. *Why:* The Missouri is the canon line between the guaranteed Allied Nations and the northern allies; the Dakota east of it joined the northern wampum treaty in the 1820s.

**Iron Confederacy (Nehiyaw-Pwat)** [I] — confederacy; one of the Northern Confederacies; capital Winnipeg; 3 M; to the Federation: ally; 0.1 % of Federation trade. The parklands and prairie north of the Missouri basin: grain, potash, the fur and canoe routes turned rail. *Why:* The Nehiyaw-Pwat alliance (A) held the northern plains; with no Hudson's Bay transfer (1870) to a dominion, it became the northern partner of the wampum treaty.

**Niitsitapi (Blackfoot Confederacy)** [I] — confederacy; one of the Northern Confederacies; capital Mohkinstsis; 4 M; to the Federation: ally; 0.1 % of Federation trade. The foothills and high plains astride the 49th parallel of our maps: bison range, oil sands under strict treaty, the Rocky Mountain passes. *Why:* The Blackfoot Confederacy (A) held this country into the 1870s; here no border was ever drawn through it. The Missouri is the canon line with the Plains Confederacy.

**Coast Salish and Plateau Nations** [I] — confederacy; one of the Northern Confederacies; capital Celilo; 11 M; to the Federation: ally; 0.4 % of Federation trade. The Pacific north-west north of 44 N: salmon rivers, cedar, hydro and the ports of Puget Sound; a Pacific trader with Maynila and the Federation. *Why:* Canon map: Northern Confederacies on the Pacific above 44 N. No Oregon Trail (no republic in the west) and no British Columbia gold rush; Celilo falls (A) is the council place.

**Innu, Eeyou and Inuit Nations** [I] — confederacy; one of the Northern Confederacies; capital Uashat; 0.6 M; to the Federation: neutral. The Shield, the James Bay rivers, Labrador and Nunavik north of the British St Lawrence: hydro, caribou, nickel. *Why:* Canon map: the north of the St Lawrence stays Indigenous; British North holds only the lowland. Labrador is cut from the Newfoundland unit along the map line.

**Dene and Inuit North** [I] — confederacy; capital Iqaluit; 0.15 M; to the Federation: neutral. The boreal and Arctic north from the Yukon to Baffin Island; outside every bloc, it trades with the Northern Confederacies. *Why:* No Hudson's Bay Company dominion and no Arctic sovereignty claim: the north stays with its peoples (the canon map leaves it unclaimed).

**Alaska (Alaxsxaq)** [I] — state; capital Sheetka; 0.9 M; to the Federation: partner; 0.1 % of Federation trade. Russian America that kept itself: fisheries, the Bering route and the Silver Route's northern return; Russian Orthodox and Tlingit at once. *Why:* With no Pacific republic to buy it, Russia never sold Alaska (1867 in our world); its colonists and the coastal nations declared a republic when the Russian empire fell (1917-18).

**Kalaallit Nunaat (Greenland)** [A] — state; capital Nuuk; 0.06 M; to the Federation: neutral. Inuit Greenland, self-governing under the Danish crown. *Why:* Danish since 1721 (A), independent of any American silver; borders are the island.

**Cherokee Nation (Tsalagi)** [AD] — state; one of the Southeastern Nations; capital Chota; 10 M; to the Federation: partner; 0.4 % of Federation trade. The southern Appalachians and the Kentucky bluegrass: the Cherokee syllabary, coal, hydro on the Tennessee, and the Blue Ridge front with the Atlantic Republic. *Why:* The Cherokee constitution of 1827 (A) stands because there was no Removal (1838): the Atlantic Republic stops at the Blue Ridge (canon line, cut from the map in Virginia and Carolina).

**Muscogee Confederacy** [AD] — confederacy; one of the Southeastern Nations; capital Tuckabatchee; 10 M; to the Federation: partner; 0.5 % of Federation trade. The Piedmont and Black Belt from the Savannah to the Tombigbee: cotton-free textiles, timber, the Savannah river border with the Atlantic Republic. *Why:* Canon map: the Atlantic Republic ends on the Savannah. The Creek confederacy (A) kept its towns; with no cotton republic there was no 1814 cession.

**Choctaw and Chickasaw Nations** [AD] — confederacy; one of the Southeastern Nations; capital Bulbancha; 5 M; to the Federation: partner; 0.4 % of Federation trade. The lower Mississippi east bank and its delta port of Bulbancha, opposite the Federation shore: rice, river trade, the Federation's busiest foreign river port. *Why:* The Mississippi is the canon line (Federation west of it, Southeastern Nations east). Bulbancha is the attested Choctaw name of the river-mouth trading place; no French New Orleans (1718) was founded here.

**Calusa and Timucua Nations** [I] — confederacy; one of the Southeastern Nations; capital Calos; 6 M; to the Federation: partner; 0.2 % of Federation trade. The peninsula: fisheries, citrus, the Gulf Route's Florida Strait pilots. *Why:* Spain held only the islands and abandoned them by 1640 (canon), so there was no St Augustine (1565), no mission chain and no slave raids from Carolina deep enough to empty Florida; its own peoples remained.

**Atlantic Republic** [AD] — great power; capital New York; 200 M; to the Federation: rival; 10 % of Federation trade. The thirteen colonies grown into the largest economy and navy of the world, packed between the sea and the Appalachian front: finance, aerospace, grain imports from the Allied plains; rival on the Gulf, deep trade, hotline, no alliance. *Why:* Canon: the Republic stops at the mapped Allegheny line because the interior nations are Mexica allies and it had no silver to buy westward land (1780s frontier war). The edge is cut from the map: Savannah, Blue Ridge, South Mountain, Kittatinny, Hudson, Champlain, Kennebec.

**British North** [AD] — state; capital Quebec; 11 M; to the Federation: neutral; 1 % of Federation trade. The St Lawrence lowland, the Gaspe, the Maritimes and Newfoundland: French-speaking towns under the Crown since 1763, fisheries, shipyards; weak ties to the Federation. *Why:* Canon: British North stays Crown in the St Lawrence lowland, the Maritimes and Newfoundland. New France (1608, A) fell to Britain as in our world; the dominion never spread west because the interior nations held it.

**Clipperton (Federation reserve)** [I] — stateless region; capital no capital; 0 M; to the Federation: self. An atoll off the Silver Route. *Why:* No French claim (1858) for a France without Pacific bases.


### South America

**Tawantinsuyu** [I] — great power; capital Qosqo; 70 M; to the Federation: ally; 9 % of Federation trade. The Inca state Pizarro never reached at Cajamarca scale: the Andes and the Pacific coast from the Angasmayo to the Maule; lithium, copper and tin; the Federation's strategic partner (Two Suns treaty 1957, Pacific Compact), 9 % of its trade. *Why:* Canon: with no Mexican base, Pizarro's expeditions never reached Cajamarca-scale power. Drawn as on the canon map (the Inca map's line: Narino to the Maule and the Atuel, without the Amazon lowlands); the Galapagos, Tupac Yupanqui's islands in legend, are its Pacific reserve.

**Muisca Union** [I] — federation; capital Bacata; 45 M; to the Federation: partner; 1.4 % of Federation trade. The northern Andes, the Caribbean plain and the western llanos: emeralds, gold-work, coffee, oil of Maracaibo; a cacao and medicine partner and an observer at the Round. *Why:* Spain's 1537 conquest of New Granada (Quesada) sailed from Santa Marta, a colony that withered with the islands by 1640; the Muisca confederations (A) federated with their neighbours. Drawn as on the canon map.

**Carib League** [I] — confederacy; capital Caracas; 12 M; to the Federation: partner; 0.2 % of Federation trade. The Orinoco, the Guiana Shield and the coast from Caracas to Cayenne: gold, bauxite, Orinoco oil. *Why:* Canon map. The Dutch, French and English Guiana posts were driven out with the Caribbean garrisons (by 1830) and the maroon nations (A) federated with the Carib peoples.

**Amazon Confederacies** [I] — confederacy; capital Manao; 20 M; to the Federation: partner; 0.3 % of Federation trade. The Amazon and the cerrado beyond the Andes and the Brasil coast: forest law, rubber of their own, fisheries; an observer at the Round. *Why:* Canon map. No rubber barons (no Andean or Portuguese road into the basin) and no interior Brazil: Portugal kept only a coastal Brasil.

**Guarani Confederation** [I] — confederacy; capital Lambare; 30 M; to the Federation: partner; 0.6 % of Federation trade. The Parana-Paraguay basin to the Plata: yerba, maize, the Itaipu-site dams, the estuary port; distant, little contact (canon). *Why:* No Spanish Asuncion (1537) or Buenos Aires (1536/1580): the Mendoza expedition never sailed from a Spain without Indies money. Drawn as on the canon map; the Pampa south of the Salado is Wallmapu.

**Wallmapu** [I] — confederacy; capital Puren; 7 M; to the Federation: partner; 0.1 % of Federation trade. The Mapuche south of the Maule and the whole of Patagonia and the southern Pampa: forestry, salmon, wool, Atlantic ports; an observer at the Round. *Why:* Canon map. No Spanish Chile or Argentine republic: the Biobio and Salado frontiers (A) simply never closed.

**Brasil** [AD] — state; capital Salvador; 85 M; to the Federation: neutral; 0.8 % of Federation trade. Portugal's Atlantic coast from Maranhao to the Banda Oriental: sugar, coffee, Minas gold, the Atlantic ports; distant from the Federation, an observer at the Round. *Why:* Canon map: Portugal (Cabral 1500, A) kept only an Atlantic Brasil, with no Spanish silver and no interior to grow into. The map's thin strip is redrawn on whole coastal provinces (Minas and Sao Paulo kept by the bandeirante towns), Belem cut on the map line.


### Europe

**United Kingdom** [AD] — state; capital London; 64 M; to the Federation: neutral; 0.4 % of Federation trade. Britain without India or the American West: a North Atlantic trading kingdom, sovereign of British North. *Why:* The 1707 union and the Irish partition owe nothing to American silver (A). What differs is overseas: no India (no silver to buy Indian cloth with), no Canada west of the St Lawrence, Jamaica lost to the Free Caribbean.

**Ireland** [A] — state; capital Dublin; 5.5 M; to the Federation: neutral. The island's independent south (1922). *Why:* As ours: Home Rule and partition were Irish and British questions.

**United Provinces (the Seventeen Provinces)** [AD] — state; capital Brussels; 34 M; to the Federation: neutral; 0.6 % of Federation trade. The whole Low Countries from Groningen to Artois and Luxembourg: the Scheldt and Rhine ports, the Baltic and Atlantic trade; the Federation's first European partner. *Why:* Philip II paid the Army of Flanders with American silver; with none, the 1572 revolt won all seventeen provinces by the 1580s (the Pacification of Ghent, 1576, A, held). Artois and Walloon Flanders, Habsburg in 1576, were never conquered by France (1659-1678 in our world).

**France** [AD] — great power; capital Paris; 60 M; to the Federation: neutral; 0.4 % of Federation trade. The leading continental power since the 1600s, nuclear-free; Algeria's former ruler. *Why:* With Spain weak, France faced no Habsburg Spain on the Pyrenees or in Italy, but met the United Provinces in the north: it took Roussillon, Franche-Comte, Lorraine and Savoy as in our world, never Artois or Flanders.

**Castile (styled Spain)** [AD] — state; capital Madrid; 28 M; to the Federation: neutral; 0.2 % of Federation trade. The Crown of Castile with Leon, Galicia, Navarre, Andalusia and the Canaries: a middling Atlantic kingdom, weaker than the Spain of our history. *Why:* No Indies silver: Castile lost the Caribbean by 1640 and, unable to pay for the Succession War, let the Crown of Aragon go to the Habsburg claimant at Utrecht (1713). Britain returned Gibraltar in 1783 (offered in our world too) because it had no India route to guard.

**Crown of Aragon** [I] — state; capital Barcelona; 15 M; to the Federation: neutral; 0.2 % of Federation trade. The Mediterranean crown of Barcelona, Valencia and Zaragoza: textiles, shipping, the old consulates of the sea. *Why:* The Succession War (1701-1714) ended in a partition: a silverless Castile could not reconquer the Habsburg-backed crown of Aragon, which kept its fueros and became a federal republic in 1873.

**Portugal** [A] — state; capital Lisbon; 10 M; to the Federation: neutral; 0.1 % of Federation trade. The kingdom of the sea route to Asia, mother of Brasil, independent throughout. *Why:* No 1580 union with a Spain too poor to invade (A claim, not pressed); borders as ours.

**Italy** [A] — state; capital Rome; 56 M; to the Federation: neutral. United in 1861-1870 as in our world. *Why:* Spanish rule in Naples, Sicily and Milan was shorter (Austria and France replaced it), but unification was an Italian question; borders as ours.

**Malta** [AD] — state; capital Valletta; 0.5 M; to the Federation: neutral. The islands the Ottomans took in 1565, independent since 1914. *Why:* The 1565 relief came from Spanish Sicily too late and too small without silver; Malta fell (in our world it held). Ottoman until a 1914 settlement; borders are the islands.

**San Marino** [A] — state; capital San Marino; 0.03 M; to the Federation: neutral. The old republic. *Why:* Self-governing since the 1200s (A); its borders are its own.

**Holy See** [A] — state; capital Vatican City; 0.001 M; to the Federation: neutral. The papal enclave. *Why:* The Papal States fell to Italy in 1870 (A, an Italian question); the 1929 enclave stands.

**Switzerland** [AD] — state; capital Bern; 9.3 M; to the Federation: neutral. The Confederation with Liechtenstein as a canton-like member. *Why:* As ours, except that Liechtenstein's 1923 customs union went on to full membership.

**Denmark** [A] — state; capital Copenhagen; 6 M; to the Federation: neutral. Denmark with the Faroes. *Why:* Denmark's Sound tolls and its Thirty Years' War defeat owed nothing to silver; borders as ours (Schleswig split by the 1920 vote, A).

**Norway** [A] — state; capital Oslo; 5.8 M; to the Federation: neutral. Norway with Svalbard. *Why:* Danish until 1814 and Swedish until 1905 (A), independent of American silver.

**Sweden** [A] — state; capital Stockholm; 11 M; to the Federation: neutral. Sweden. *Why:* The Swedish empire of the 1600s ran on Falun copper and Baltic tolls (A); it lost Finland to Russia (1809) as in our world.

**Finland** [A] — state; capital Helsinki; 5.6 M; to the Federation: neutral. Finland with Aland. *Why:* Swedish until 1809, Russian until 1917 (A).

**Iceland** [A] — state; capital Reykjavik; 0.4 M; to the Federation: neutral. Iceland. *Why:* Danish until 1944 (A); the island.

**Greece** [A] — state; capital Athens; 10 M; to the Federation: neutral. Greece. *Why:* The 1821 revolt (A) won against an Ottoman State busy holding Hungary and Serbia; borders grew to Crete and Thessaly as in our world.

**Latvia** [A] — state; capital Riga; 1.8 M; to the Federation: neutral. Latvia. *Why:* Swedish and then Russian Livonia (1721, A) with Courland, the Commonwealth fief that joined its Livonian kin; independent when the Russian empire fell (1918).

**Estonia** [A] — state; capital Tallinn; 1.3 M; to the Federation: neutral. Estonia. *Why:* Swedish then Russian (1721, A); independent 1918 when the Russian empire fell, as in our world.

**Germany (the German Federation)** [AD] — great power; capital Frankfurt; 89 M; to the Federation: neutral; 0.4 % of Federation trade. The German lands from the Rhine to the Oder and the Alps, Vienna and Stettin among them: machines, chemicals, the Rhine-Danube canal; the largest economy of Europe. *Why:* Charles V won the Schmalkaldic War (1547) with Spanish troops paid in American silver; here the Protestant princes won it, the Empire stayed a loose league, and the Habsburgs, stripped of Bohemia (1620) and Hungary, became one German house among many. With no strong Prussia or Austria to crush it, the 1848 Frankfurt parliament (A) made a greater-German federation that Austria joined. Silesia stayed Bohemian and Ducal Prussia Polish; the 1945 expulsions never happened, so Pomerania to the Oder is German.

**Crown of Bohemia** [I] — state; capital Prague; 14 M; to the Federation: neutral. Bohemia, Moravia and Silesia with Breslau: glass, machines, the Elbe and Oder ports. *Why:* The Bohemian revolt of 1618 lost at the White Mountain (1620) to an army financed by Spain (A); here no Spanish money came, the estates won, and the Crown of Bohemia kept Silesia, which Prussia took in 1742 in our world.

**Commonwealth of the Three Nations (Poland, Lithuania, Ruthenia)** [I] — federation; capital Warsaw; 66 M; to the Federation: neutral. Poland, Lithuania and the Grand Duchy of Ruthenia (Kyiv) from the Baltic to the Dnieper steppe: grain, coal, shipyards at Gdansk and Konigsberg, the Dnieper dams. *Why:* No partitions (1772-1795): they were Prussia's, Austria's and Russia's, and here there was no great Prussia, a Habsburg house without Bohemia or Hungary, and a Russia held at the Dnieper. The Hadiach union (1658, A) that failed in our world held, making Ruthenia a third nation; Ducal Prussia, a Polish fief until 1657 (A), was absorbed when Brandenburg never gained sovereignty over it.

**Danubian Confederation** [I] — federation; capital Budapest; 53 M; to the Federation: neutral. The middle and lower Danube from the Alps to the Black Sea: grain, oil of Ploiesti, the Iron Gates. *Why:* Without silver behind Habsburg credit, Royal Hungary was lost to the Ottomans after 1540 and no Habsburg army reconquered it after 1683: the Transylvanian princes (A) and the Danube principalities freed themselves as the Ottoman tide ebbed (1700s-1860s), and federated on Kossuth's attested Danubian Confederation plan (1862). Bessarabia stayed Moldavian (Russia was held at the Dnieper).

**Bulgaria** [AD] — state; capital Sofia; 8.2 M; to the Federation: neutral. Bulgaria with Macedonia. *Why:* The 1878 San Stefano Bulgaria (A) was cut down at Berlin by Britain and Austria-Hungary; here neither had the weight, and Bulgaria kept Macedonia.

**Albania** [AD] — state; capital Tirana; 4.5 M; to the Federation: neutral. The Albanian lands with Kosovo. *Why:* Independence (1912, A) on the Albanian vilayets' claim, never cut back by a London conference of great powers.

**Russia** [AD] — great power; capital Moscow; 150 M; to the Federation: neutral; 0.2 % of Federation trade. From Smolensk and the Black Sea steppe to the Pacific, without Alaska, the Amur or the Ussuri: a land power that turned south and east because the west was shut. *Why:* Held at the Dnieper by a Commonwealth that was never partitioned, Russia spent its strength on the steppe, the Crimean Khanate (1783, A) and Siberia; it took the Baltic provinces from Sweden (1721, A) and lost them in 1918. The Qing were never weakened by opium wars, so Aigun and Peking (1858-60) never ceded the Amur and the Ussuri; Alaska became a republic in 1918.

**Andorra** [A] — state; capital Andorra la Vella; 0.08 M; to the Federation: neutral. Andorra. *Why:* Co-principality since 1278 (A); its own valleys.

**Monaco** [A] — state; capital Monaco; 0.04 M; to the Federation: neutral. Monaco. *Why:* Grimaldi since 1297 (A); its own rock.


### Asia

**Ottoman State** [I] — great power; capital Istanbul; 150 M; to the Federation: neutral; 0.2 % of Federation trade. Anatolia, Thrace, Mesopotamia to Basra and Kuwait, and Cyprus: oil, the Straits and the Baghdad railway. *Why:* Without American silver the Ottoman price revolution and the 1585-1600 debasements were milder (A cause), and with no British India there was no Mesopotamian campaign and no Gulf protectorates. It lost the Balkans to national states and Syria to Egypt (1840), but no Mandates were ever drawn.

**Najd and al-Hasa** [AD] — state; capital Riyadh; 24 M; to the Federation: neutral. Central and eastern Arabia with Qatar: oil of al-Hasa, the desert emirates under one house. *Why:* Muhammad Ali destroyed the first Saudi state (1818, A) but Egypt kept only the Hejaz; the third Saudi state rose in Najd and al-Hasa without British treaties, so it absorbed Qatar.

**Yemen** [AD] — state; capital Sana'a; 48 M; to the Federation: neutral. All Yemen with Aden, the Hadramawt, Asir and Jizan. *Why:* No British Aden (1839, taken for the India route) and no Saudi conquest of Asir (1920s): Yemen kept its historic north.

**Sultanate of Oman and Zanzibar** [AD] — state; capital Muscat; 32 M; to the Federation: neutral; 0.2 % of Federation trade. A sea state from the Gulf to the Swahili coast: Muscat, the Trucial ports, Zanzibar, Mombasa and Dar es Salaam; cloves, oil, dhows turned container ships. *Why:* The Omani empire of Said bin Sultan (A) was split in 1861 by British arbitration (the Canning award) and its mainland coast taken by Britain and Germany; here no one split it.

**Persia** [AD] — state; capital Tehran; 100 M; to the Federation: neutral; 0.1 % of Federation trade. Iran with Bahrain and Herat: oil, the Gulf shore, the Silk Road cities. *Why:* Persia besieged Herat in 1838 and took it in 1856 (A); British India forced it out both times. With no British India, Herat stayed Persian, and Persia's claim to Bahrain was never blocked by a British protectorate.

**Afghanistan** [AD] — state; capital Kabul; 80 M; to the Federation: neutral. The Pashtun and Tajik highlands from the Hindu Kush to the Indus at Attock, with Peshawar. *Why:* No Durand line (1893, British) cut the Pashtun lands; the Sikh hold on Peshawar ended in the 1840s and the Indus became the border.

**Punjab (Sarkar-i Khalsa)** [I] — state; capital Lahore; 215 M; to the Federation: neutral. The five rivers, Kashmir and Ladakh: wheat, the Indus dams, textiles; Sikh, Muslim and Hindu. *Why:* Ranjit Singh's empire (1799-1849, A) fell to the British East India Company; here there was no Company army, so the Khalsa state kept Kashmir (1819) and Ladakh (1834) and became a republic.

**Sindh** [I] — state; capital Kolachi; 65 M; to the Federation: neutral. The lower Indus and the port of Kolachi. *Why:* Conquered by Britain in 1843 (A); here the Talpur state survived and Kolachi grew as the Indus port.

**Kalat (Balochistan)** [AD] — state; capital Kalat; 17 M; to the Federation: neutral. The Baloch and Brahui uplands and the Makran coast. *Why:* The Khanate of Kalat (A) was a British protectorate from 1876; here it stayed sovereign.

**Hindustan** [I] — state; capital Delhi; 307 M; to the Federation: neutral. The Ganges-Yamuna heartland: Delhi, Agra, Lucknow, Benares; the most populous state of the subcontinent. *Why:* The Mughal empire fragmented in the 1700s as in our world (A), but with no American silver behind the East India Company (it paid for Indian cloth in bullion) the Company never grew an army; the successor states became nations instead of provinces.

**Maratha Union** [I] — federation; capital Pune; 391 M; to the Federation: neutral; 0.3 % of Federation trade. The Deccan, Gujarat, Malwa and Odisha: Mumbai and Surat ports, cotton, machine tools; the subcontinent's largest economy and a Federation partner on the Arabian Sea. *Why:* The Maratha confederacy held these lands in 1760 (A, Odisha from 1751); with no British wars (1775-1818) it survived Panipat and federated.

**Rajputana** [I] — federation; capital Jaipur; 88 M; to the Federation: neutral. The Thar and the Aravallis. *Why:* The Rajput kingdoms (A) federated in 1920s instead of joining a British-made India.

**Bengal** [I] — state; capital Dhaka; 478 M; to the Federation: neutral; 0.3 % of Federation trade. The Ganges-Brahmaputra delta and Bihar: rice, jute, cloth, the port of Kalikata; the world's most populous state after China. *Why:* Plassey (1757, A) was a Company victory paid for by trade the Company could not finance here; the Bengal subah of the Nawabs stayed whole (no 1905 or 1947 partition).

**Hyderabad (the Deccan)** [I] — state; capital Hyderabad; 93 M; to the Federation: neutral. The Telugu Deccan and the Northern Circars: Golconda diamonds, rice deltas, software. *Why:* The Nizam's state (A) kept the coast it lost to the British in 1766-1800.

**Mysore** [I] — state; capital Mysuru; 150 M; to the Federation: neutral; 0.2 % of Federation trade. The southern plateau and the Coromandel coast: silk, sandalwood, the port of Chennapattanam. *Why:* Hyder Ali and Tipu (A) fought the Carnatic wars against a British-backed Nawab; with no Company army, Mysore won the Carnatic.

**Travancore (Kerala)** [AD] — state; capital Thiruvananthapuram; 36 M; to the Federation: neutral. The Malabar coast and the Laccadives: spices, literacy, the old ports. *Why:* Travancore (A) defeated the Dutch at Colachel (1741) and held; the Laccadives came from the Arakkal house.

**Nepal** [AD] — state; capital Kathmandu; 46 M; to the Federation: neutral. The Gorkha state with Kumaon, Garhwal and Sikkim. *Why:* The Gorkha kingdom held Kumaon, Garhwal and Sikkim until the British treaty of Sugauli (1816, A); here no such treaty.

**Bhutan** [A] — state; capital Thimphu; 0.8 M; to the Federation: neutral. Bhutan. *Why:* As ours.

**Burma** [I] — state; capital Mandalay; 106 M; to the Federation: neutral. The Irrawaddy and the Brahmaputra hills: rice, teak, jade, Assam tea. *Why:* Konbaung Burma held Assam and Manipur in 1817-1824 (A) until the first Anglo-Burmese war; with no British India it kept them.

**Lanka** [AD] — state; capital Kandy; 22 M; to the Federation: neutral. The whole island under the Kandy line. *Why:* The Kandyan kingdom (A) outlasted the Dutch coastal posts; no British conquest (1815).

**Maldives** [A] — state; capital Male; 0.6 M; to the Federation: neutral. The atolls. *Why:* As ours.

**Andaman and Nicobar Islands (protected)** [I] — stateless region; capital no capital; 0.05 M; to the Federation: neutral. The Andaman and Nicobar peoples, left alone by treaty of the Bay of Bengal states. *Why:* No British penal colony (1858): the islands were never settled from outside.

**Georgia** [A] — state; capital Tbilisi; 3.6 M; to the Federation: neutral. Georgia. *Why:* Russian from 1801 (A, the turn south); independent since the 1991 federal treaty, as in our world.

**Armenia** [A] — state; capital Yerevan; 2.9 M; to the Federation: neutral. Armenia. *Why:* Russian from 1828 (A); independent since 1991.

**Azerbaijan** [A] — state; capital Baku; 11 M; to the Federation: neutral. Azerbaijan. *Why:* Russian from 1813-28 (A); independent since 1991.

**Kazakhstan** [A] — state; capital Astana; 22 M; to the Federation: neutral. The steppe. *Why:* Russian steppe protectorate from the 1730s (A); independent since 1991.

**Uzbekistan** [A] — state; capital Tashkent; 40 M; to the Federation: neutral. Uzbekistan. *Why:* Russian conquest of the 1860s-80s (A), the turn south; independent since 1991.

**Turkmenistan** [A] — state; capital Ashgabat; 7 M; to the Federation: neutral. Turkmenistan. *Why:* Russian from the 1880s (A); independent since 1991.

**Kyrgyzstan** [A] — state; capital Bishkek; 7.5 M; to the Federation: neutral. Kyrgyzstan. *Why:* Russian from the 1870s (A); independent since 1991.

**Tajikistan** [A] — state; capital Dushanbe; 11 M; to the Federation: neutral. Tajikistan. *Why:* Russian from the 1870s (A); independent since 1991.

**China** [AD] — great power; capital Beijing; 1470 M; to the Federation: partner; 31 % of Federation trade. The largest population and workshop of the world and the Silver Route's buyer since the 1570s: 31 % of Federation trade, its largest creditor, and its Pacific rival. Taiwan, Hong Kong and Macao were never lost, and the Amur and Ussuri lands were never ceded. *Why:* Canon: China depends on American silver, bought by weight from the Federation. With no British India there was no opium trade to reverse the silver flow, no Opium Wars and no treaty ports; with no Japanese empire there was no invasion. Mongolia left with Russian help in 1911 (A).

**Mongolia** [A] — state; capital Urga; 3.8 M; to the Federation: neutral. Outer Mongolia. *Why:* Independent with Russian backing since 1911 (A).

**Korea** [AD] — state; capital Hanseong; 78 M; to the Federation: partner; 1 % of Federation trade. The whole peninsula: ships, steel, chips; a Silver Route customer. *Why:* No Japanese annexation (1910) and no Cold War division: Japan never built an empire here.

**Japan** [AD] — state; capital Edo; 112 M; to the Federation: neutral; 1.8 % of Federation trade. The islands with Ryukyu and Ezo: precision industry, the Kuroshio ports the Silver Route's return passes. *Why:* No Perry (the Atlantic Republic has no Pacific coast): Japan opened slowly in the 1850s-80s to Chinese, Mexica and Dutch trade and never built an empire. Ryukyu (Satsuma since 1609, A) and Ezo stayed Japanese.

**Vietnam (Dai Nam)** [AD] — state; capital Thang Long; 105 M; to the Federation: neutral; 0.4 % of Federation trade. From the Red River to the Mekong delta. *Why:* No French conquest (1858-1885, begun with Spanish Manila's help, which did not exist here); the Nguyen state became a republic. Borders as the Nguyen held them.

**Siam** [AD] — state; capital Krung Thep; 90 M; to the Federation: neutral; 0.4 % of Federation trade. The Chao Phraya, the Lao Mekong, Angkor and the northern Malay sultanates: rice, rubber, cars. *Why:* Siam lost Laos (1893), western Cambodia (1907) and the northern Malay states (1909) to France and Britain (A); here none of those cessions happened.

**Cambodia** [AD] — state; capital Phnom Penh; 15 M; to the Federation: neutral. The Khmer heartland on the Mekong and the Tonle Sap, without the north-west Siam held. *Why:* The Khmer kingdom survived between Siam and Vietnam (A) without a French protectorate (1863).

**Johor-Riau** [AD] — state; capital Singapura; 30 M; to the Federation: partner; 0.5 % of Federation trade. Both shores of the Strait of Malacca: the port of Singapura, tin, rubber, shipping; a Silver Route transhipment partner. *Why:* The Johor-Riau sultanate (A) spanned the strait until the Anglo-Dutch treaty of 1824 split it; with no British India and a VOC too poor in silver to rule the islands, it was never split.

**Brunei** [AD] — state; capital Bandar Brunei; 3.6 M; to the Federation: neutral. North-west Borneo with Sarawak: oil, timber. *Why:* No White Rajahs (Brooke, 1841): the sultanate kept Sarawak.

**Sultanate of Maynila** [I] — state; capital Maynila; 118 M; to the Federation: partner; 7 % of Federation trade. The Pacific end of the Silver Route: Luzon to Sulu and North Borneo; chips and electronics, rice and spices; Pacific Compact partner, 7 % of Federation trade. *Why:* Canon: no Legazpi (he sailed from New Spain), so no Spanish Philippines; the Maynila rajahnate and the Sulu sultanate grew into one Islamic maritime state. Sabah is the Sulu sultanate's attested domain.

**Mataram (Java)** [I] — state; capital Yogyakarta; 160 M; to the Federation: partner; 0.6 % of Federation trade. Java: the most populous island, rice, sugar, textiles, the port of Jayakarta. *Why:* The VOC conquered Java through the 1700s with silver-funded trade (A); here it held only Batavia and the spice islands and lost them by 1800, so Mataram reunited the island.

**Aceh** [AD] — state; capital Kutaraja; 22 M; to the Federation: neutral. North Sumatra: pepper, oil palm, the Malacca approaches. *Why:* Aceh resisted the Dutch from 1873 to 1904 (A); here no war came.

**Sriwijaya Union (Sumatra)** [I] — federation; capital Palembang; 41 M; to the Federation: neutral. Central and south Sumatra: coal, oil, rubber, tin of Bangka. *Why:* The Sumatran sultanates (A) federated in the 1930s under the name of the old Palembang empire.

**Bali and the Sunda Isles** [I] — federation; capital Denpasar; 16 M; to the Federation: neutral. Bali, Lombok, Sumbawa, Flores, Sumba and west Timor. *Why:* The Dutch conquered Bali only in 1906-08 (A); here they never came.

**Gowa (Sulawesi)** [I] — state; capital Makassar; 21 M; to the Federation: neutral. Sulawesi: nickel, shipping, the Bugis sea trade. *Why:* The VOC broke Gowa-Tallo in 1667-69 (A); here a VOC without silver could not, and Gowa united the island.

**Maluku (Ternate and Tidore)** [I] — state; capital Ternate; 3.3 M; to the Federation: neutral. The spice islands: cloves, nutmeg, nickel. *Why:* Dutch posts at Ambon and Banda until about 1800, then the sultanates.

**Banjar (Borneo)** [I] — federation; capital Banjarmasin; 18 M; to the Federation: neutral. Southern and eastern Borneo: timber, coal, rivers. *Why:* The Banjarmasin war (1859-1905, A) never happened.

**Timor** [A] — state; capital Dili; 1.6 M; to the Federation: neutral. Portuguese Timor's successor. *Why:* Portugal held Timor for sandalwood from 1702 (A), independent of silver; border as ours.

**Spratly Shoals (contested reserve)** [I] — stateless region; capital no capital; 0 M; to the Federation: neutral. Reefs of the South China Sea. *Why:* Claims overlap since the 1930s.


### Africa

**Egypt (Misr)** [I] — great power; capital Cairo; 255 M; to the Federation: neutral; 0.3 % of Federation trade. The Nile, the Levant and the Hejaz under one crown: the Suez canal, cotton, the holy cities; Muslim, Christian and Jewish communities, Jerusalem one province, never partitioned. *Why:* In 1839-40 Ibrahim Pasha beat the Ottomans at Nezib (A) and only a British fleet made him give up Syria. With no India to protect, Britain stayed out: Egypt kept Syria, the Hejaz (held 1811-1840, A) and the Sudan (1821, A).

**Morocco** [AD] — state; capital Fez; 41 M; to the Federation: neutral. Morocco with the Saguia el-Hamra and the Rio de Oro. *Why:* A Castile without silver took no Spanish protectorate (1912) and no Spanish Sahara (1884); France never got a protectorate either, so the sultanate kept its southern marches. Ceuta and Melilla stay Castilian.

**Algeria** [A] — state; capital Algiers; 52 M; to the Federation: neutral. Algeria with its Sahara. *Why:* France still conquered Algiers (1830) for its own reasons; independent 1962; the Saharan border is the French one.

**Tunisia** [AD] — state; capital Tunis; 13 M; to the Federation: neutral. Tunisia. *Why:* The beylik (A) stayed independent (no 1881 protectorate); old borders.

**Libya** [AD] — state; capital Tripoli; 8 M; to the Federation: neutral. Tripolitania, Cyrenaica and Fezzan. *Why:* Ottoman until 1912, then independent under the Senussi; borders as the Ottoman vilayet.

**Upper Nile** [I] — state; capital Juba; 15 M; to the Federation: neutral. The Nilotic south: Dinka, Nuer, Shilluk, Azande. *Why:* Egypt's Equatoria (1870s, A) was never held; the south kept its own councils and federated in 1956.

**Ethiopia** [AD] — federation; capital Addis Ababa; 167 M; to the Federation: neutral. The highlands with the Red Sea coast of Massawa and Assab. *Why:* Egypt withdrew from Massawa in 1885 and Ethiopia took it (promised by the 1884 Hewett treaty, A); Italy never founded Eritrea.

**Somalia** [AD] — state; capital Mogadishu; 32 M; to the Federation: neutral. The Somali coast from Djibouti to the Juba, with the Northern Frontier. *Why:* No British, Italian or French Somalilands: the Somali sultanates united in 1960 without colonial borders; the Ogaden stayed Ethiopian (Menelik, 1887-1890s, A).

**Buganda (Uganda)** [AD] — state; capital Mengo; 65 M; to the Federation: neutral. The northern shore of Lake Victoria and the upper Nile. *Why:* Buganda (A) led its neighbours into a federation without a British protectorate (1894).

**Rwanda** [A] — state; capital Nyanza; 17 M; to the Federation: neutral. Rwanda. *Why:* The kingdom (A) had these borders before any European came.

**Burundi** [A] — state; capital Gitega; 18 M; to the Federation: neutral. Burundi. *Why:* The kingdom (A), borders its own.

**Kirinyaga (Kenya highlands)** [I] — federation; capital Nairobi; 57 M; to the Federation: neutral. The highlands and the Rift between the Swahili coast and Lake Victoria: tea, flowers, the caravan railway. *Why:* The interior had no single kingdom; with the coast Omani and no British East Africa (1895), its councils federated in the 1950s under the name of the mountain (Kirinyaga, A).

**Unyamwezi (Tanganyika interior)** [I] — federation; capital Tabora; 73 M; to the Federation: neutral. The plateau between the lakes and the coast: Kilimanjaro coffee, the caravan roads, gold of Geita. *Why:* Mirambo's Nyamwezi state (1870s, A) and the Hehe of Mkwawa were never broken by German East Africa; they federated round Tabora.

**Mozambique** [AD] — state; capital Maputo; 45 M; to the Federation: neutral. Portugal's east coast colony, independent 1975. *Why:* Portuguese since the 1500s (A); borders as ours because the Gaza and Zambezi frontiers were Portuguese-African, not Anglo-Portuguese, lines in this world as well.

**Maravi (Malawi)** [AD] — state; capital Lilongwe; 31 M; to the Federation: neutral. The Chewa and Ngoni lands round Lake Malawi. *Why:* The Maravi states (A) federated without British Nyasaland; the Chewa east of the Luangwa joined them.

**Madagascar** [AD] — state; capital Antananarivo; 40 M; to the Federation: neutral. The island. *Why:* The Merina kingdom (A) kept the island; no French conquest (1895).

**Comoros** [AD] — state; capital Moroni; 1.3 M; to the Federation: neutral. All four islands with Maore (Mayotte). *Why:* No French Mayotte (1841).

**Mascarene Republic** [AD] — state; capital Port Louis; 2.2 M; to the Federation: neutral. Mauritius, Reunion, Rodrigues and the Chagos. *Why:* French plantation islands (A) that federated at independence; the Chagos were never separated.

**Seychelles** [A] — state; capital Victoria; 0.1 M; to the Federation: neutral. Seychelles. *Why:* As ours.

**Zimbabwe (Mthwakazi-Rozvi)** [AD] — state; capital Bulawayo; 21 M; to the Federation: neutral. Between the Zambezi and the Limpopo. *Why:* No Rhodes and no British South Africa Company (1890): Lobengula's kingdom (A) and the Shona chiefdoms federated. The two rivers and the Portuguese escarpment are natural edges.

**Lunda-Luba Union** [I] — federation; capital Musumba; 52 M; to the Federation: neutral. The copper and cobalt plateau of Katanga and the Copperbelt, the Kasai diamonds. *Why:* The Lunda empire of the Mwata Yamvo and the Luba kingdom (A) were broken by Leopold's Congo Free State; with no Belgium there was no Leopold and no Berlin Conference (1884-85) to share the basin out.

**Barotseland (Bulozi)** [AD] — state; capital Lealui; 10 M; to the Federation: neutral. The upper Zambezi floodplain and the Kafue: cattle-free fishing, maize, Victoria Falls. *Why:* The Lozi kingdom (A) kept its protectorate-free status; Lusaka grew as its rail town.

**Kongo** [AD] — state; capital Mbanza Kongo; 40 M; to the Federation: neutral. The lower Congo on both banks: the Nshasa megacity, the Matadi rapids, oil of Cabinda. *Why:* The Christian kingdom of Kongo (since 1491, A) was split by Portugal, France and Leopold in 1884-85; here only Portugal pressed it, and it recovered its old provinces on both banks.

**Angola (Ndongo)** [AD] — state; capital Luanda; 42 M; to the Federation: neutral. The Kwanza, the Ovimbundu plateau and the south: oil, diamonds-free coast, coffee. *Why:* Portuguese Luanda (1576, A) held the coast; the interior kingdoms of Ndongo-Matamba (Njinga, A) and the Ovimbundu came in as allies; Lunda and Kongo stayed outside it.

**Nzadi Federation (the river basin)** [I] — federation; capital Mbandaka; 40 M; to the Federation: neutral. The equatorial forest and the middle Congo: river trade in Lingala, timber, forest law. *Why:* No Congo Free State: the river towns federated in the 1950s; named for the river (nzadi, the Kongo word our "Zaire" comes from, A).

**Manyema** [I] — state; capital Nyangwe; 22 M; to the Federation: neutral. The eastern Congo and the Kivu lakes: tin, gold, coltan, Swahili towns. *Why:* Tippu Tip's state (1870s-1890s, A) was destroyed by Leopold's Congo; here it became a Swahili republic.

**Dar al-Kuti (Ubangi)** [AD] — state; capital Ndele; 7 M; to the Federation: neutral. The savanna and forest between the Chad basin and the Ubangi. *Why:* The Dar al-Kuti sultanate (A) was destroyed by France in 1911; here it lived; its border is the watershed, close to ours.

**Wadai** [AD] — state; capital Abeche; 24 M; to the Federation: neutral. The Sahel from the Shari to Darfur and the Tibesti. *Why:* Wadai and Bagirmi (A) were conquered by France in 1909-12; here they federated. Lake Chad's shore stays Bornu.

**Bornu** [AD] — state; capital Kukawa; 19 M; to the Federation: neutral. The thousand-year kingdom round Lake Chad. *Why:* Kanem-Bornu (A) was split three ways by Britain, France and Germany in 1893-1902; here it kept the lake.

**Sokoto Caliphate** [AD] — federation; capital Sokoto; 130 M; to the Federation: neutral. The Hausa emirates from Sokoto to Adamawa: Kano's cloth and leather, cotton, groundnuts. *Why:* The caliphate (1804, A) fell to Britain in 1903; here it stayed whole, including its Adamawa emirate (now in Cameroon) and the Hausa towns of the Niger borderland.

**Oyo (the Yoruba states)** [I] — federation; capital Oyo; 67 M; to the Federation: neutral. The Yoruba forest and savanna with the megacity port of Eko. *Why:* The Yoruba wars ended in an 1886 peace (A) brokered by Britain; here by the Oyo council itself, which federated the kingdoms without a Lagos colony.

**Edo-Aro Federation** [I] — federation; capital Edo (Benin City); 94 M; to the Federation: neutral. The lower Niger, the delta and the Benue: oil, palm, the Benin bronzes still in Benin. *Why:* The 1897 sack of Benin and the 1901 Aro expedition (A) were British; here neither happened.

**Dahomey** [AD] — state; capital Abomey; 18 M; to the Federation: neutral. The Fon kingdom and its coast. *Why:* Dahomey (A) was conquered by France in 1894; here it reformed itself. Borders close to ours: the Yoruba and Borgu edges.

**Asante** [AD] — federation; capital Kumasi; 53 M; to the Federation: neutral. The forest kingdom with the Gold Coast and the Ewe lands: gold, cocoa, the Volta dam. *Why:* Asante (A) was conquered by Britain in 1900; here the Gold Coast forts were bought out by Asante in the 1870s and the Ewe joined it, not a German Togo.

**Kong (Ivory Coast)** [AD] — federation; capital Abidjan; 37 M; to the Federation: neutral. The coast and savanna west of Asante: cocoa. *Why:* Kong (A) was burned by Samori in 1897 and its land became French; here it survived. Borders: the Cavally, the Volta watershed and the Asante edge.

**Moogo (Mossi kingdoms)** [AD] — state; capital Wogodogo; 30 M; to the Federation: neutral. The Volta plateau. *Why:* The Mossi kingdoms (A, since the 1400s) were French from 1896; here independent.

**Mali (Segou and Masina)** [AD] — state; capital Segou; 30 M; to the Federation: neutral. The inner Niger delta and the Bambara lands. *Why:* The French conquest (1880s-90s) never came; the states federated in 1960 under the old name.

**Songhai** [I] — state; capital Gao; 10.5 M; to the Federation: neutral. The middle Niger from Gao to Niamey. *Why:* The Songhai and Zarma (A) were never split between French colonies.

**Kel Tamasheq Confederacy (Azawagh and Air)** [I] — confederacy; capital Agadez; 2 M; to the Federation: neutral. The Sahara of the Tuareg: Timbuktu, the Air, uranium, salt caravans. *Why:* The Tuareg confederations (A) were never subdued by France (1890s-1916).

**Senegambia** [AD] — state; capital Ndar; 28 M; to the Federation: neutral. From the Senegal to the Geba: groundnuts, fish, the port of Dakar. *Why:* French Saint-Louis (1659, A) was the one colony here; the Gambia was never a British strip and Portuguese Guinea joined the Kaabu lands at independence.

**Futa Jallon (Guinea)** [AD] — state; capital Timbo; 18 M; to the Federation: neutral. The Futa Jallon highlands and the Guinea coast: bauxite. *Why:* The imamate (A) was French from 1896; here independent; borders close to the imamate's.

**Sierra Leone** [A] — state; capital Freetown; 11 M; to the Federation: neutral. The freed-people colony of 1787 and its hinterland. *Why:* Founded by abolitionists (A), independent of silver.

**Liberia** [A] — state; capital Monrovia; 7 M; to the Federation: neutral. The freed-people republic of 1847. *Why:* Founded from the Atlantic Republic's freedmen societies as in our world (A).

**Bidan Emirates (Mauritania)** [AD] — federation; capital Atar; 6 M; to the Federation: neutral. The western Sahara's emirates. *Why:* The emirates (A) were French from 1903-1934; here they federated.

**Cape Verde** [A] — state; capital Praia; 0.6 M; to the Federation: neutral. The islands. *Why:* Portuguese since 1462 (A).

**Bamum Federation (Cameroon)** [I] — federation; capital Foumban; 25 M; to the Federation: neutral. The grassfields and the Cameroon coast: cocoa, the port of Douala; Njoya's Bamum script (A) is taught. *Why:* No German Kamerun (1884): King Njoya's Bamum (A) led the grassfield kingdoms; the north is Sokoto and Bornu.

**Ogooue Union (Gabon and Rio Muni)** [I] — federation; capital Lambarene; 5 M; to the Federation: neutral. The Ogooue basin, the Gabon estuary and Bioko: oil, manganese, forest. *Why:* No French Gabon or Spanish Guinea: the Fang and coastal towns federated.

**Sao Tome and Principe** [A] — state; capital Sao Tome; 0.25 M; to the Federation: neutral. The islands. *Why:* Portuguese since 1470s (A).

**Cape Republic** [AD] — state; capital Kaapstad; 16 M; to the Federation: neutral. The Cape and the Xhosa lands: wine, fruit, the sea route's harbour. *Why:* The Dutch Cape (1652, A) was never taken by Britain (1795/1806 was to guard the India route); it became a republic in 1910 with the Xhosa lands after the frontier wars.

**South African Republic (Transvaal)** [AD] — state; capital Tshwane; 36 M; to the Federation: partner; 0.2 % of Federation trade. The highveld and the Witwatersrand gold: in a silver-poor Europe the world's gold mine; a buyer of Federation seismic and mining engineering. *Why:* The Boer republics (A) were annexed by Britain in 1900; here the Free State and Transvaal united (1890s) and, after the 1950s franchise, became majority-ruled.

**KwaZulu** [AD] — state; capital oNdini; 12 M; to the Federation: neutral. The Zulu kingdom with the Natal coast and Durban. *Why:* No British invasion (1879): the kingdom (A) kept Natal as well.

**Lesotho** [A] — state; capital Maseru; 2.4 M; to the Federation: neutral. Moshoeshoe's mountain kingdom. *Why:* As ours (A).

**Eswatini** [A] — state; capital Lobamba; 1.3 M; to the Federation: neutral. The Swazi kingdom. *Why:* As ours (A).

**Botswana** [AD] — state; capital Serowe; 2.8 M; to the Federation: neutral. The Kalahari and the Okavango. *Why:* Khama III (A) united the Tswana; the borders follow the Kalahari edges as ours roughly do.

**Namib Federation** [I] — federation; capital Otjomuise; 3.2 M; to the Federation: neutral. The Namib and the Ovambo floodplain: uranium, fish, diamonds of the coast. *Why:* No German South West Africa (1884) and so no 1904 genocide: the Herero and Nama councils survived.


### Oceania

**Kingdom of Hawai'i** [AD] — state; capital Honolulu; 1.6 M; to the Federation: partner; 0.3 % of Federation trade. The island kingdom between the Silver Route and its northern return: shipping, sugar-free agriculture, the Pacific observatories. *Why:* No Pacific republic existed to back the 1893 overthrow or the 1898 annexation; the kingdom (A) kept its islands and the atolls it claimed (Palmyra, 1862, A).

**Papua** [I] — federation; capital Hanuabada; 16 M; to the Federation: neutral. The whole of New Guinea with the Bismarck islands and Bougainville. *Why:* No Dutch, German or British partition at 141 E: the island was contacted late and federated as one.

**Australia** [AD] — federation; capital Sydney; 18 M; to the Federation: neutral; 0.3 % of Federation trade. The eastern and southern colonies of Britain, federated 1901: wool, coal, wheat. *Why:* The 1788 penal colony still followed the loss of the American colonies (A). Smaller than ours: no Pacific war and less migration.

**Western Australia** [AD] — state; capital Boorloo; 2 M; to the Federation: neutral. The west, its iron and gold, Christmas and Cocos islands. *Why:* The 1933 secession referendum carried (A, 68 % yes); here London accepted it, with no Pacific threat to keep the federation whole.

**Aotearoa New Zealand** [A] — state; capital Wellington; 5 M; to the Federation: neutral. The islands under the Treaty of Waitangi. *Why:* Settlement after 1840 (A) did not depend on silver.

**Tonga** [AD] — state; capital Nuku'alofa; 0.12 M; to the Federation: neutral. Tonga with Niue and Uvea-Futuna. *Why:* Never colonised (A); Niue and Uvea, in its old sphere, joined it.

**Samoa** [AD] — state; capital Apia; 0.3 M; to the Federation: neutral. All the Samoan islands. *Why:* No 1899 partition: neither Germany nor an American republic held a Pacific base here.

**Kingdom of Tahiti** [AD] — state; capital Papeete; 0.35 M; to the Federation: neutral. The Society Islands, the Tuamotu, the Marquesas, the Cooks and Pitcairn. *Why:* No French protectorate (1842) for a France without Pacific bases; the Pomare kingdom (A) gathered the eastern islands.

**Fiji** [AD] — state; capital Suva; 1 M; to the Federation: neutral. Fiji. *Why:* Cakobau's kingdom (A) became a republic without the 1874 cession.

**Kanaky** [AD] — state; capital Noumea; 0.3 M; to the Federation: neutral. New Caledonia and the Loyalty Islands: nickel. *Why:* No French penal colony (1853).

**Vanuatu** [A] — state; capital Port Vila; 0.4 M; to the Federation: neutral. Vanuatu. *Why:* As ours.

**Solomon Islands** [A] — state; capital Honiara; 0.9 M; to the Federation: neutral. The Solomons. *Why:* As ours; Bougainville is with Papua.

**Guahan and the Marianas** [I] — state; capital Hagatna; 0.25 M; to the Federation: partner. The Silver Route waystation at 13 N: water, repairs, a pilot school. *Why:* No Spanish missions (1668, sent from New Spain): the islands met the Silver Route as traders, not colonists.

**Carolines and Palau** [AD] — federation; capital Palikir; 0.13 M; to the Federation: neutral. The Carolines and Palau. *Why:* No Spanish, German or Japanese rule.

**Marshall Islands** [AD] — state; capital Majuro; 0.06 M; to the Federation: neutral. The Marshalls with Enen-kio (Wake). *Why:* Wake is the Marshallese Enen-kio (A claim); no nuclear tests were ever held here.

**Kiribati** [AD] — state; capital Tarawa; 0.14 M; to the Federation: neutral. The Gilberts, Phoenix and Line islands. *Why:* As ours, with the equatorial islands no republic claimed.

**Nauru** [A] — state; capital Yaren; 0.01 M; to the Federation: neutral. Nauru. *Why:* As ours.

**Tuvalu** [A] — state; capital Funafuti; 0.01 M; to the Federation: neutral. Tuvalu. *Why:* As ours.


### Antarctica and the southern islands

**Antarctic Treaty Zone** [A] — stateless region; capital no capital; 0.004 M; to the Federation: neutral. Stations only. *Why:* As ours (a 1959-style treaty).

**Southern Ocean Islands (treaty reserve)** [I] — stateless region; capital no capital; 0.0003 M; to the Federation: neutral. South Georgia, Kerguelen, Heard and the sub-Antarctic islands. *Why:* No British or French claim was pressed for islands without an empire behind them; they joined the Antarctic reserve.

## Tenochtitlan city plan (summary of `city_plan.json`)

Twelve districts on the real Basin of Mexico, laid out in kilometres from the Templo Mayor (-99.1313, 19.4346) in
the city kit's frame, tile 2,002 km2 of built-up land (canon 2,000) for 30,000,000
people. The saline Lake Texcoco (840 km2, canon 850) lies east of the straight dike at x = +3 and
reaches north into the Xaltocan arm; the fresh Xochimilco-Chalco lake (212 km2, canon 200) lies
south of the Iztapalapa peninsula; the Tepeyacac hills, the Xaltepec hills and Chapoltepec park are unbuilt. The
Island (85 km2, 2.1 M) is 3-5 storeys (13 m roofs, cap 17 m) round the one sacred zone, the walled 350 m precinct;
Tlatelolco's plain merchant towers reach about 110 m, the Tepeyacac-Ecatepec belt has the highest typical roofs (75 m,
20-30 storeys), Xochimilco-Chalco is capped at 4 storeys; nothing anywhere exceeds 40 storeys (132 m). Landmarks sit at
the city kit's positions (L1-L14), with the Tetzcoco high court and codex archive in old Tetzcoco, the Tepetzinco
memorial island in the lake and the Tlacopan silver vault. Transit: the four canon trunk lines (Coatl, Atl, Cuauhtli,
Acatl; 54 stations drawn), the Tetzcoco causeway maglev
(22 km, about eight minutes), the three 1519 causeway trams, the Xochitl water route and the lake ferry, and four of the
28 cable lines including the canon Ehecatl line from the Nonoalco roof. No overhead wires anywhere.

## Everything invented here (new with this gazetteer, 31 Oct 2026)

- **States and names (Americas):** the split of the Allied Nations into Pacific Shore Nations (seat Yelamu), Numu and
  Newe Nations (Timpanogos), Dine Bikeyah and the Pueblos (Ogha Po'oge), Oceti Sakowin and the Plains Confederacy (Paha
  Sapa), Comancheria (Wichita) and the Osage and Caddo League (Kappa); of the Northern Confederacies into the
  Haudenosaunee (Onondaga, canon), Ohio Confederacy (Kekionga), Anishinaabe Three Fires (Michilimackinac), Prairie
  Confederacy (Bdote), Iron Confederacy (Winnipeg), Niitsitapi (Mohkinstsis), Coast Salish and Plateau Nations (Celilo),
  Innu, Eeyou and Inuit Nations (Uashat); of the Southeastern Nations into the Cherokee (Chota), Muscogee
  (Tuckabatchee), Choctaw and Chickasaw (Bulbancha) and Calusa-Timucua (Calos); the Dene and Inuit North (Iqaluit);
  Alaska as a republic (1918, seat Sheetka); the Kingdom of Hawai'i surviving; Cuzcatlan, the Lenca Union, the Nicarao
  Confederacy (Quauhcapolca), the Miskito Kingdom (Bilwi), the Isthmus Confederacy (Panama, no canal); British North's
  seat at Quebec; the Free Caribbean's seat at Havana; the Muisca seat at Bacata, the Carib League at Caracas, the
  Amazon Confederacies at Manao, the Guarani at Lambare, Wallmapu at Puren, Brasil at Salvador.
- **Federation detail:** the populations of the five members and four provinces (sum 38.6 M; core 111.4 M); the rings
  of Cholollan, Metztitlan and Yopitzinco; the Huasteca's Veracruz edge on the Tuxpan; federal city names Yaanga (our
  Los Angeles, the Tongva name), Tonallan (Guadalajara's valley), Yanaguana (San Antonio), Chuk Shon (Tucson),
  Guayangareo (Morelia), Cuetlaxcoapan (Puebla), Chalchiuhcueyecan (Veracruz port), Tecuantepec; the Federation area
  2.75 M km2.
- **Old World:** the United Provinces with Artois and French Flanders; the Crown of Aragon (1713 partition) and Castile
  with Gibraltar; Malta Ottoman 1565-1914; Liechtenstein inside Switzerland; the Crown of Bohemia with Silesia (1620
  victory); Germany as the 1849 Frankfurt federation with Austria and Pomerania to the Oder; the Commonwealth of the
  Three Nations (Poland, Lithuania, Ruthenia; Hadiach 1658 kept, no partitions) with Konigsberg and Kyiv; the Danubian
  Confederation (Kossuth's 1862 plan realised); Bulgaria with Macedonia; Albania with Kosovo; Russia with the Black Sea
  steppe but without the Amur, the Ussuri, Alaska or anything west of the Dnieper; the Ottoman State with Mesopotamia, Kuwait and Cyprus; Egypt with the Levant, the Hejaz and the Sudan; Najd
  with Qatar; Yemen with Asir; Oman and Zanzibar with the Swahili coast; Persia with Herat and Bahrain; Afghanistan
  with Peshawar; the Sikh Punjab, Sindh, Kalat, Hindustan, the Maratha Union, Rajputana, Bengal, Hyderabad, Mysore,
  Travancore, a Nepal with Kumaon and Sikkim, a Burma with Assam, Lanka under Kandy, the protected Andaman and Nicobar
  islands; China with the Amur and Ussuri (Haishenwai); one Korea; Japan without an empire (capital Edo); Siam with
  Laos, Angkor and the northern Malay states; Johor-Riau, Brunei with Sarawak, Maynila with Sabah; Mataram, Aceh,
  the Sriwijaya Union, Bali and the Sunda Isles, Gowa, Maluku, Banjar; Papua as all New Guinea; Western Australia
  separate (1934); Tahiti, Samoa (whole), Tonga with Niue and Uvea, Kanaky, Guahan and the Marianas, the Carolines;
  every African state listed above except Algeria, Tunisia, Libya, Rwanda, Burundi, Lesotho, Eswatini, Liberia, Sierra
  Leone, Cape Verde and Sao Tome as kept from ours.
- **Blocs:** Council of the Southeastern Nations, European Concert, Arabian Sea League, Delhi Council, Straits Council,
  Council of African States; the membership lists of the canon blocs; the Pacific Compact's seat at Acapolco.
- **Routes and places:** the northern return on the Kuroshio, the Tehuantepec land bridge as a route, the Two Suns route
  (Acapolco-Rimaq), the Gulf-Atlantic lane, the Xicalanco coast road, the Hawai'i lane, the northern rail; the
  flashpoints Allegheny front, Darien canal question, Spratly shoals, Haishenwai and the Ussuri, Indus waters; bases
  outside canon (Red River crossing posts, the Atlantic Republic's Norfolk, Charleston and Bermuda, China's Canton and
  Haishenwai, Tawantinsuyu, the Maya forest command, Maynila, Russia's Sovetskaya Gavan).
- **Tenochtitlan plan:** every district ring and the lake outlines (Texcoco with its Xaltocan arm); the unbuilt Santa
  Catarina range; the routes and station names of lines 1-4 (Nahuatl altepetl and barrio names of the Basin, A as
  places), the maglev's two stations, the tram stops, the Xochitl water route's piers, the lake ferry, the Chapoltepec,
  Ajusco foothills and Iztapalapa heights cables and the Ehecatl line's route; the count of 28 cable lines and about 60
  water-bus routes; the Huey Tecpan and Tlatocan hall, the Tlacopan silver vault, embassy row, the Canton quarter, the
  AI halls and the saltworks as plotted points; the Tetzcoco high court and codex archive in old Tetzcoco.

## Keeper rulings made with this gazetteer

1. **Federation area 2.75 M km2, density 55 per km2** (was 3.8 M km2 and 39): the canon frontier cannot hold more.
   Population 150 M stands. Changed in `canon/mexica/factbook.md`.
2. **Central America south of the Maya League is not Federation.** The factbook puts the Federation's lowest latitude
   at Xoconochco (about 15 N); the old map shaded Honduras to Panama as Federation by default. They are five states
   that were never conquered (above). `maps/src/map1_mexica.py` must be redrawn from `world_states.json`.
3. **The collective canon names stay as blocs:** "Allied Nations", "Northern Confederacies" and "Southeastern Nations"
   are the blocs (field `bloc`); their nations are separate entries. The Concord lists every Allied and Northern nation.
4. **Coatzacualco** lies in the Gulf coast treaty province but is a federal treaty port (canon); Acapolco is in the core.
5. **The Tetzcoco causeway** runs due east on the kit's line (y = 0) to its terminus at x = +25 on the eastern shore
   (Coatlinchan); old Tetzcoco town, with the high court and the codex archive, lies 8.5 km north of it in the same
   district, reached by the lake ferry and the shore tram. Lake Texcoco's 850 km2 includes the Xaltocan arm north of
   Ecatepec.
6. **No Panama canal exists**; the Tehuantepec freight maglev is the interoceanic link (canon names it).
7. **In-world place names** for foreign and allied cities use the attested Indigenous or local name where one exists
   (Yaanga, Bulbancha, Shikaakwa, Tkaronto, Bdote, Bacata, Nshasa, Eko); Spanish colonial names survive only where Spain
   actually ruled (Havana, Santo Domingo, San Juan, Panama, Castile's own towns).
8. **Central and eastern Europe drift** (coordinator review, 31 Oct 2026): the first draft kept our borders east of the
   Rhine; replaced by the Habsburg-credit chain above (Schmalkaldic War, White Mountain, Royal Hungary, no Prussia, no
   partitions, Russia turned south and east). Only units with a stated reason keep our-world borders.
