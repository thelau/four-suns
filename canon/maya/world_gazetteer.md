# The Maya League universe: world gazetteer, 2035

Keeper of the Maya League (world expert), ruling of 31 Oct 2026. Spec: `docs/16-world-gazetteer-spec.md`. Machine files: `canon/maya/world_states.json` (states, kingdoms, alliances, trade routes, flashpoints, military) and `canon/maya/city_plan.json` (Ichkaansiho'). Builders and validator: `work/gazetteer_maya/` (`build_world_states.py`, `build_city_plan.py`, `build_gazetteer_md.py`, `validate.py`; run with a Python that has shapely). Canon sources: `docs/canon/maya-timeline.md` (rulings win), `docs/canon/maya.md`, `canon/maya/geopolitics.md`, `canon/maya/factbook.md`, `canon/maya/story-engine.md`, the atlas files and `maps/src/map3_maya.py`.

Tags: **A** attested (exists so in our world), **AD** adapted (real root, form of this universe), **I** invented (this universe only). Every land area belongs to one of 172 states or regions; the League is further divided into its ten member kingdoms. **World population 2035: 8.51 billion** (sum of the entries; our world's 2035 is about 8.8 billion, the gap is mostly Mexico, which holds the land of our Mexico and our US south-west with 75 M people instead of about 235 M).

## 1. Butterfly logic

**The one divergence.** In 1546 the Xiu and the Pech, who had come to terms with Montejo in 1542 as in our history, change side and the eastern revolt holds; Spain, short of men, water and gold, falls back to Campeche, then to Tabasco, and the lords seat the multepal at Ichkaansiho'. Everything else follows from that. What the divergence does **not** touch matters as much: the peninsula had no gold, Potosí (1545) and Zacatecas (1546) are found on schedule, Cortés's Mexico and Pizarro's Peru are already Spanish, the Manila galleon sails from 1565. The silver that paid for the Habsburg wars and filled Ming China's treasury still flows, but less of it arrives: from the 1550s the treasure fleets pass a hostile shore and a free port of interlopers at the Yucatán Channel, the frontier war costs men and credit, and Spain's bankers price in the risk. Then 490 years of contingency do the rest. The changes travel along named chains; where a border held, the entry says why (great natural and cultural units such as Japan, Ethiopia, Persia or Egypt persist).

**1. The Gulf gate (1550s-1700s).** The western shore of the Yucatán Channel and the island of Kusamil are Maya. Kusamil becomes a neutral port where Dutch, English and French interlopers water and trade (the hammock and the marimba arrive that way); Spain's Caribbean is costlier but Spain keeps Cuba, Puerto Rico and eastern Hispaniola, and England still takes Jamaica (1655). The slave trade and the Caribbean plantation world happen as in ours, which is why Haiti, Jamaica and the Afro-Caribbean dock families exist.

**2. New Spain's north (1600s-1840s).** Barred from the peninsula and harried from Kusamil, Spain fortifies the northern Gulf and the Pacific coast earlier and more densely (presidios, missions and settlers in Texas and California). Independent Mexico (1821) inherits a defended north: no Anglo colony in Texas, no 1836 revolt, no 1846-48 war. Mexico keeps California to Texas, but it stays a dry ranch, mining and mission country without our world's sun-belt boom, so the whole of Mexico has about 75 M people (canon). New Spain also keeps the west bank of the Grijalva (Villahermosa) after Tabasco's east bank is lost, which is why the border is a river and a bridge.

**3. North America without a Pacific south-west (1776-1900).** The English colonies rebel in 1776 as in ours and the republic takes the name Columbia. It buys Louisiana (1803) and reaches the Pacific only on the Oregon coast. Without a Mexican war and the race to the Pacific, the British North American provinces never feel the pressure that made our 1867 Confederation: the English loyalist provinces federate as Upper Canada, French Lower Canada goes its own way as Quebec, and both later become republics. Russia leaves Russian America in 1867 with no buyer (Columbia has nothing on the Pacific to join it to), and England and Columbia recognise the northern Indigenous nations by treaty; the Arctic and sub-Arctic north is theirs (canon map).

**4. The Pacific twentieth century.** Columbia is an Atlantic power with no California shipyards and no Hawaiian base. It fights no war with Spain in 1898, so Puerto Rico and the Philippines go free and Spain sells Guam with the rest of its Micronesian islands to Germany (1899); Hawaiʻi is never annexed. The Pacific war against Japan is won on the mainland by China and Russia and at sea largely by England; no Columbian army lands, so Korea is never partitioned, and no Columbian fleet stands in the Taiwan strait in 1950, so Taiwan stays Chinese. China becomes the Pacific and manufacturing pole (canon), Columbia the Atlantic naval and financial pole (canon), and Brazil, unhindered in the South Atlantic, the rising third (canon).

**The isthmus and South America.** Guatemala is Maya, so the rest of the old Captaincy General (Honduras, El Salvador, Nicaragua, Costa Rica) is spared the Guatemalan dominance that broke our Federal Republic of Central America; it holds together as the Isthmian Union (canon name). Bolívar's republic keeps its 1831 name, New Granada, because Columbia is taken, and keeps Panama, because no northern power wanted a canal badly enough to pry it loose. The rest of Spanish South America, the Guianas and Brazil keep our borders: nothing in the League's story reaches them.

**5. The Dutch Atlantic and the Low Countries (1560s-1680s).** Sea Beggars and Zeeland privateers water and sell at Kusamil and bleed the treasure fleets in the Channel; Parma's reconquest of the 1580s runs out of money, so the Dutch revolt keeps Flanders, Brabant and Antwerp. No Spanish (later Belgian) Netherlands survives: the Dutch Republic runs to the language line, and the Walloon south and Luxembourg, left to a bankrupt Spain, fall to Louis XIV and stay French. With no Belgium there is no Belgian king, no Congo Free State and no Belgian mandate in Ruanda-Urundi (chain 8). Amsterdam and Antwerp, with London, are the pair the League calls Atlantic Europe.

**6. Darien and the two kingdoms of Britain (1698-1707).** The Company of Scotland's colony at Darien survives on supplies bought at Kusamil instead of starving; Scotland is not bankrupted, refuses the 1707 union and keeps its own crown after 1714. In 2035 there is an England (with Wales and Ulster) and a Scotland; the English state, without Scottish bases or the 1950s united deterrent, never builds nuclear weapons. Ireland goes free in 1922 and is partitioned as ours.

**7. A stronger Dutch Asia (1650s-1820s).** The richer Republic is not overrun by France in 1795 as our Batavian Republic was, so England never seizes the Cape (1806) or Ceylon (1796), and with no need for the 1824 swap the Dutch keep Malacca and stop Raffles at Singapore. Results in 2035: a Dutch-speaking Cape that absorbed Basutoland and Swaziland (no English protectorates) and federated with the Boer republics as South Africa (Zuid-Afrika, capital Cape Town); Ceylon (Dutch until 1948, never renamed); Indonesia as one federal republic from Sumatra to the Malay peninsula and Singapore; northern Borneo under the Brunei sultan as North Borneo; and the Dutch keeping western New Guinea in 1962 (no Columbian pressure), then decolonising it with Australian Papua as one New Guinea.

**8. Africa's scramble with different players (1870s-1960s).** With no Belgium, France takes the Congo basin on both banks after Brazza and decolonises it whole (Congo, capital Brazzaville); Ruanda and Urundi stay with German East Africa and pass with it to an English mandate, so they are federal states of Tanzania. England, stretched by the Dutch Atlantic, trades the Gambia to France in 1876 (an exchange our 1866-76 talks discussed): Senegambia. All of German Togoland goes with the Gold Coast after the great war: Ghana takes Togo. The Sudan's 1972 federal settlement holds, so there is no South Sudan. France, stretched in Europe by its Walloon provinces, saves on its African administration: it dissolves Upper Volta in 1932 as ours but never restores it (our 1947 restoration answered the Mossi chiefs' petition, which here fails), so the Mossi plateau and Bobo-Dioulasso stay in the Ivory Coast, the Yatenga and the Mouhoun in Mali, the Gourma and Dori in Niger; there is no Burkina Faso (ruling 1 Nov 2026). West African cacao (Ivory Coast, Ghana, Nigeria, Cameroon) is Chontalpa's rival and East African sisal competes with henequen. Elsewhere in West Africa the lines are the Anglo-French and Franco-Portuguese conventions of 1886-1898 and France's own internal lines, which nothing in the League's story touched; each entry gives its reason.

**9. The Middle East and South Asia (1918-1971).** The Ottoman empire falls in the great war as ours (it was a European war, with Columbia on the Atlantic side), but the settlements differ where the players do: France, holding Wallonia and stretched in Europe, takes a smaller Levant mandate and never carves out Lebanon (Syria keeps Mount Lebanon), and England, stretched by the Dutch Atlantic, never pays for an emirate for Abdullah at the 1921 Cairo conference, so Transjordan, which Faisal's government ran from Damascus in 1918-20, stays Syrian (ruling 1 Nov 2026). England keeps the mandates that guard its India road, Palestine and Iraq (the Ottoman vilayets of Baghdad, Basra and Mosul), and Kuwait's 1899 bond and Aden as ours; when England leaves the Gulf in 1971 the Trucial sheikhdoms join Muscat and Oman as Trucial Oman; Persia never asks the world to say Iran. The Pacific war is fought through Burma and Bengal by England and China, and in 1947 the United Bengal plan carries: the Raj leaves India, Pakistan (the west only) and Bengal, which reaches from Darjeeling to Chittagong. Cyprus is one federal state (no 1974 partition). Israel and Palestine stand on the 1947-49 lines and are contested, as ours.

**10. Eurasia and the rest of Europe.** Germany unifies in 1871 and again in 1990; Central and Eastern Europe's nation-states, the Soviet breakup of 1991 and the Balkan states follow their language lines as ours, because those were made in Europe's own wars. Two contingencies run differently: Russia and Belarus complete their 1999 union in 2008, and Macedonia was never renamed. Nuclear weapons: Columbia and China (canon), Russia, France and India; England, Pakistan, Mexico, Brazil and the League have none, and the Treaty of Kusamil keeps the Caribbean basin nuclear-free.

## 2. The Maya League and its ten member kingdoms

**The Maya League** (Multepal (u multepalil Maya'ob); focus; capital Ichkaansiho'; 38 M; federation of ten member kingdoms on one woven mat: council of the mat (~90 seats, consensus with a two-thirds fallback), a civilian speaker (jo'olpop) from the k'atun seat city (Chichén, 2032-2052), Aquifer Commission, water court; Treaty of Kusamil (1971); Grijalva Accord (1853); Amity and Grain Treaty (1888); League-Brazil consultation accord). The League (Multepal, "joint rule"): the Yucatec revolt of 1546 held and the lords rebuilt the Mayapán council; the highland kingdoms joined in the 1550s. ~311,000 km2 on the canon map line (Grijalva and the Chiapas highland foot in the west, the Isthmian Union in the south). A middle power: first in hydrology and civil defence, last of the big four on land power; joins no bloc (the three-hands rule). [AD]

Area 311,000 km² on the canon map line (validator: 311,100): Yucatán peninsula ~139,000, Tabasco east of the Grijalva ~14,900, lowland Chiapas ~26,500, Belize ~22,300 (22,966 real), Guatemala ~108,700. Population 38.0 M (canon), 122 per km². Council of the mat: 90 seats, degressive: each kingdom at least 5, none above 18 (a fifth of the mat), the rest by population; the highland kingdoms hold 40 seats for 47 % of the people, which feeds the autonomy flashpoint. Maní is a League-held town, not a kingdom; the five founding houses are lineages. Kingdom borders follow the old provinces (kuchkabalo'ob) where they are known and Guatemalan department lines in the highlands; the dashed city-state lines in `maps/src/map3_maya.py` are superseded by these.

| Kingdom | Seat (2035) | Main language | People | Seats | Area km² | Head |
|---|---|---|---|---|---|---|
| Ichkaansiho' | Ichkaansiho' (6 M) | Yucatec | 8.6 M | 18 | 16,800 | jalach wíinik Aj Kib' Pech |
| Chichén | Chichén (420k) | Yucatec | 1.7 M | 5 | 21,500 | jalach wíinik Ix Sak Tz'unun Cupul; the jo'olpop Ix Sak Nikte' Chel Kan is of Chichén |
| Kusamil | Kusamil (310k) | Yucatec; free-port trading houses | 1.5 M | 5 | 19,500 | jalach wíinik Ix Kisim Pole |
| Chactemal | Chactemal (240k) | Yucatec; Mopan and Q'eqchi' in the south | 1.4 M | 5 | 46,600 | not set |
| Nojpetén | Nojpetén (190k) | Itza'; Mopan, Lacandon | 1.9 M | 5 | 75,300 | Aj Chan Pat Kan Ek' |
| Q'umarkaj | Q'umarkaj (260k) | K'iche'; Mam, Q'anjob'al, Tz'utujil | 7.8 M | 17 | 25,500 | ajpop Kej B'alam |
| Iximche' | Iximche' (330k) | Kaqchikel; Tz'utujil, Poqomam, Ch'orti', Xinka | 7.3 M | 16 | 25,800 | ajpop Q'anil Sotz'il |
| Verapaz | Kob'an (210k) | Q'eqchi'; Poqomchi', Achi | 3 M | 7 | 21,400 | not set |
| Chontalpa | Potonchán (380k) | Chontal; Ch'ol, Tseltal | 3.4 M | 7 | 41,200 | jalach wíinik Aj K'ayab' Canul |
| Champotón | Champotón (150k) | Yucatec | 1.4 M | 5 | 18,000 | not set |
| **League** | Ichkaansiho' | | **38.0 M** | **90** | ~311,000 | jo'olpop Ix Sak Nikte' Chel Kan (of Chichén) |

**Ichkaansiho'.** The capital kingdom: western Yucatán (old Chakan, Ceh Pech, Hocabá, Ah Kin Chel and the Xiu lands round Maní). 6.0 M in the capital, 2.6 M in the Puuc towns, Izamal, Ticul and the henequen belt. Seats capped at 18 (a fifth of the mat), below its population share. [I]

**Chichén.** Eastern Yucatán (Cupul, Sotuta of the Cocom, Tases, Chikinchel): the k'atun seat city for K'atun 13 Ajaw, pilgrims and hotels, the equinox; hotel wells are a 2035 flashpoint. [I]

**Kusamil.** The island of Ix Chel and the north-east coast (old Ecab, Pole, Kob'a, Tulum): the free port, the hydrofoil, the Treaty of Kusamil (1971); lives on its own desalination and refuses the mainland levy. Kob'a's rival claim to the 13 Ajaw seat lies inside it. [I]

**Chactemal.** Southern Quintana Roo and the whole Belize coast (old Cochuah, Uaymil, Chetumal and Dzuluinicob): the Chetumal bay post, logwood and mahogany reserves. Never English: the logwood coast stayed Maya. [I]

**Nojpetén.** The Petén lakes and forest, Calakmul and the Río Bec, and the Lacandon forest and upper Usumacinta: the Itza kingdom that never fell (our 1697). Island temples; the largest forest reserves of the Chaak share; the proposed 'sakbej of water' would start here. [I]

**Q'umarkaj.** The K'iche' highlands, the Mam west and the Pacific piedmont: rebuilt after the 1550s revolts; the largest highland kingdom, the main source of migrants to the capital, and the voice of highland autonomy. Xelajú (~450,000) is larger than the seat. [I]

**Iximche'.** The Kaqchikel highlands, the valley of Kaminaljuyu, the Pacific coast port of Iztapa and the eastern lowlands down to the Ch'orti' country beside Copán (which is Isthmian). No Spanish capital was ever built in the valley; the Spanish town of the Panchoy valley (1543) was emptied under the truce of 1559 and taken down for its stone. [I]

**Verapaz.** The Q'eqchi' cloud-forest kingdom that joined without war (the attested 1537-40 peaceful mission is its root; the lords asked the friars to leave in the 1550s and kept the name, "true peace"), with Izabal and the Caribbean outlet: Chixoy hydro, cardamom and coffee, the rainiest kingdom. [I]

**Chontalpa.** The Chontal cacao coast: east-bank Tabasco to the Grijalva, the Términos lagoon and Xicalango, Acalan on the Candelaria, and the Ch'ol lowlands of Palenque. Its cacao grows on the east bank (the Centla delta, the Teapa and Tacotalpa foothills, Jonuta, Acalan); the west-bank heartland of the old Chontalpa is Mexico's. Pays the 12 % cacao levy (half in beans) and lands the Campeche Sound gas; the Grijalva bridge to Mexican Villahermosa is its gate. [I]

**Champotón.** The Campeche coast and the Chenes (old Ah Canul, Can Pech, Champotón): the 1517 victory site, the Jolkan depot, the Campeche sea wall (now a coast guard station); part of the gas-and-cacao bloc. [I]

## 3. States and regions, by continent

### North America

**Columbia** (great power; capital Washington; 255 M; federal republic, English-speaking; relation to the League: partner; 22 % of League trade; Amity and Grain Treaty (1888); Atlantic Pact). The English-speaking Atlantic republic of 1776, which took the name Columbia; from the Atlantic to the Rockies and the Oregon coast, without the Mexican north. The Atlantic naval and financial pole, nuclear-armed. Amity and Grain Treaty (1888): sells maize through Kusamil in the drought, buys Chontalpa cacao; navy visits at Kusamil capped at three ships for 14 days. [AD]

**Upper Canada** (state; capital Toronto; 30 M; federal republic of loyalist origin, English-speaking; relation to the League: partner; 1.2 % of League trade; Atlantic Pact). The English-speaking loyalist provinces from the Maritimes and Newfoundland to the Pacific coast, never confederated with Quebec and a republic since; buys cacao and honey. [AD]

**Quebec** (state; capital Québec; 9.5 M; republic, French-speaking; relation to the League: partner; 0.8 % of League trade; Atlantic Pact). Lower Canada on the St Lawrence, a French-speaking republic that never joined the English provinces; its cacao importers boycotted the League for six weeks in 2034 over the levy. Holds Saint-Pierre. [AD]

**Indigenous Nations of the North** (confederacy; capital Sitka (council seat); 350k; treaty confederacy of self-governing nations (Inuit, Yupik, Iñupiat, Aleut, Tlingit, Haida, Dene, Innu); relation to the League: neutral). The Arctic and sub-Arctic north, never settled by a colonial state: Russia left Russian America in 1867 without a buyer (Columbia, with only the Oregon coast on the Pacific, did not want it), and England and Columbia recognised the northern nations by treaty. Distant from the League. [AD]

**Mexico** (state; capital Mexico City; 75 M; federal republic, Spanish-speaking; relation to the League: rival; 24 % of League trade; Grijalva Accord (1853)). Successor of New Spain (1821), the League's largest neighbour and a land power with its own agenda. It keeps the north (California to Texas): Spain, shut out of the Yucatán and harried from the League's free port, held the northern Gulf and the Pacific coast harder, so there was no Texas revolt and no 1846-48 war. Grijalva Accord (1853), 20 km demilitarised strips since the 1911 bridge clash, upper-river dams; the 2032 eleven-day holdback. It holds the west-bank Chontalpa cacao country (Comalcalco, Cunduacán, Cárdenas) and the Chiapas highlands, so Mam, Tsotsil and Tseltal kin live on both sides of the border. [AD]

### The Caribbean

**Cuba** (state; capital Havana; 11.5 M; republic; relation to the League: partner; 3.5 % of League trade; Treaty of Kusamil (1971)). Free island republic since the 1890s, armed partly through Kusamil; the League's largest Caribbean partner, Treaty of Kusamil signatory, Cuban Spanish on every Chicxulub quay, home of a League-born diaspora. [AD]

**Haiti** (state; capital Port-au-Prince; 13 M; republic; relation to the League: partner; 0.5 % of League trade; Treaty of Kusamil (1971)). Free since 1804 (attested); Haitian creole dock and hotel families in the capital; Treaty of Kusamil. [A]

**Dominican Republic** (state; capital Santo Domingo; 12 M; republic; relation to the League: partner; 1.5 % of League trade; Treaty of Kusamil (1971)). Spanish Hispaniola's successor; Treaty of Kusamil; sugar and cloth trade through Kusamil. [A]

**Jamaica** (state; capital Kingston; 3 M; parliamentary republic, English-speaking; relation to the League: partner; 1.5 % of League trade; Treaty of Kusamil (1971)). English since 1655 (attested), free since 1962 with the Cayman Islands; the old hammock and marimba route; Jamaican crane crews at Chicxulub; Treaty of Kusamil. [AD]

**Puerto Rico** (state; capital San Juan; 3.3 M; republic, Spanish-speaking; relation to the League: partner; 1 % of League trade; Treaty of Kusamil (1971)). Free since 1898: Columbia fought no war with Spain, so the 1897 autonomy charter became independence; Treaty of Kusamil. [I]

**Bahamas** (state; capital Nassau; 470k; parliamentary monarchy; relation to the League: partner; 0.5 % of League trade; Treaty of Kusamil (1971)). English-speaking islands with the Turks and Caicos; watch the Florida Strait; Treaty of Kusamil. [AD]

**Eastern Caribbean Federation** (federation; capital Port of Spain; 2.5 M; federal parliamentary republic; relation to the League: partner; 0.5 % of League trade; Treaty of Kusamil (1971)). The English-speaking Lesser Antilles, Trinidad and the Virgin Islands (the Danish half never sold to Columbia), federated since 1962 where our "Little Eight" failed; the Treaty of Kusamil's basin cooperation held it together. [I]

### The isthmus and South America

**Isthmian Union** (federation; capital San Salvador; 29 M; federal republic of four Spanish-speaking states; relation to the League: rival; 4 % of League trade). Honduras, El Salvador, Nicaragua and Costa Rica: the provinces of the old Captaincy General left over once Guatemala was Maya, federated since the 1820s. Quiet southern rivalry; Copán lies here; Ch'orti' kin on both sides; highland coach border posts. The Audiencia that withdrew from Santiago under the truce of 1559 stayed at Gracias a Dios, the seed of the federation. [AD]

**New Granada** (state; capital Bogotá; 60 M; republic; relation to the League: neutral; 0.6 % of League trade). Bolívar's republic kept its 1831 name, New Granada (the name Columbia already belonged to the northern republic), and the isthmus of Panama, which no northern power pried loose. [AD]

**Venezuela** (state; capital Caracas; 31 M; federal republic; relation to the League: neutral; 0.4 % of League trade). Spanish-speaking successor state as in our world; Caribbean neighbour across the basin. [A]

**Guyana** (state; capital Georgetown; 900k; republic, English-speaking; relation to the League: neutral). The British Guiana of our world (the Guianas were English, Dutch and French). [A]

**Suriname** (state; capital Paramaribo; 660k; republic, Dutch-speaking; relation to the League: neutral). The Dutch Guiana of our world; Dutch Atlantic ties. [A]

**Ecuador** (state; capital Quito; 19.5 M; republic; relation to the League: neutral). Spanish-speaking successor state. [A]

**Peru** (state; capital Lima; 36.5 M; republic; relation to the League: neutral). Spanish-speaking successor of the Viceroyalty of Peru; Potosí silver flowed as in our world. [A]

**Bolivia** (state; capital Sucre; 13.5 M; republic; relation to the League: neutral; Southern Compact). Spanish-speaking successor state; in the Southern Compact. [A]

**Chile** (state; capital Santiago; 20 M; republic; relation to the League: neutral). Spanish-speaking successor state. [A]

**Argentina** (state; capital Buenos Aires; 48.5 M; federal republic; relation to the League: neutral; Southern Compact). Spanish-speaking successor state; grain exporter and Brazil's partner in the Southern Compact. [A]

**Paraguay** (state; capital Asunción; 7.9 M; republic; relation to the League: neutral; Southern Compact). Spanish- and Guaraní-speaking. [A]

**Uruguay** (state; capital Montevideo; 3.4 M; republic; relation to the League: neutral; Southern Compact). Buffer republic of 1828 as in our world. [A]

**Brazil** (great power; capital Brasília; 225 M; federal republic, Portuguese-speaking; relation to the League: partner; 9 % of League trade; League-Brazil consultation accord; Southern Compact). Portuguese since 1500, free in 1822 (attested): the rising South Atlantic pole of grain and space launch, without nuclear weapons. Sells the League radar and interceptor drones and satellite rides from Alcântara, mediated the 2032 Grijalva standoff; consultation clause, no automatic defence; Brazilian holidaymakers. [A]

### Europe

**England** (state; capital London; 64.5 M; parliamentary monarchy (England, Wales and Northern Ireland); relation to the League: partner; 3 % of League trade; Atlantic Pact). No Act of Union in 1707: Scotland stayed a separate kingdom (see Scotland), so the state is England, with Wales, Ulster and the Atlantic islands. London is half of the League's "Atlantic Europe" (shipping insurance, wing-sail finance, the Atlantic route's end) and still inside that bloc. Never held British Honduras or the Cape; holds Bermuda, the Falklands and the South Atlantic islands. [AD]

**Scotland** (state; capital Edinburgh; 5.6 M; parliamentary monarchy; relation to the League: neutral; Atlantic Pact). The Company of Scotland's Darien colony (1698) survived on supplies bought at the Kusamil free port, so Scotland was never bankrupted into the 1707 union; it kept its own crown after 1714 and its own state. North Sea oil, Atlantic shipping, a member of Atlantic Europe. [I]

**Ireland** (state; capital Dublin; 5.1 M; republic; relation to the League: neutral). Free in 1922 as ours, partitioned as ours (Ulster stayed with the English crown); member of Atlantic Europe. [A]

**Netherlands** (state; capital Amsterdam; 26.5 M; parliamentary monarchy; relation to the League: partner; 4 % of League trade; Atlantic Pact). The Dutch revolt took all the Dutch-speaking provinces: Spain's treasure fleets were bled at the Yucatán Channel by Sea Beggars watering at Kusamil, and Parma's reconquest of the 1580s stalled, so Flanders, Brabant and Antwerp stayed with the Republic (no Belgium was ever made). Amsterdam and Antwerp, the first friends of Kusamil, are the other half of Atlantic Europe; keeps Aruba, Curaçao and Sint Maarten. [I]

**France** (state; capital Paris; 73 M; republic; relation to the League: neutral; 1.5 % of League trade; Atlantic Pact). The Walloon south and Luxembourg, left to Spain when the Dutch took Flanders, fell to Louis XIV's wars (1667-84) and stayed French. Keeps Guiana, Guadeloupe, Martinique and Polynesia; Monaco absorbed in 1861; tied to Quebec by language; nuclear-armed; member of Atlantic Europe. [I]

**Germany** (state; capital Berlin; 83 M; federal republic; relation to the League: neutral; 1 % of League trade; Atlantic Pact). Unified in 1871 and reunified in 1990 as ours: the German question was settled in Europe's wars, which ran close to ours. Machinery for the League's solar works and desalination plant; member of Atlantic Europe. [A]

**Denmark** (state; capital Copenhagen; 6.1 M; parliamentary monarchy; relation to the League: neutral; Atlantic Pact). Kept the Danish West Indies until the 1960s and never sold them to Columbia (they joined the Eastern Caribbean Federation); Greenland and the Faroes self-governing under its crown as ours. Member of Atlantic Europe. [AD]

**Spain** (state; capital Madrid; 45.7 M; parliamentary monarchy; relation to the League: neutral; 1 % of League trade; Atlantic Pact). Lost the Yucatán war (1527-47) and, with it, the southern Netherlands; kept New Spain, Peru and the Caribbean into the 1800s. Its home borders are the old Castilian-Aragonese ones. The League's old enemy, now a modest partner in Atlantic Europe; the Roman arch it brought in the 1540s is the one form the League never adopted. [AD]

**Portugal** (state; capital Lisbon; 10 M; republic; relation to the League: neutral; 0.5 % of League trade; Atlantic Pact). Restored in 1640 as ours; Brazil's mother country; member of Atlantic Europe. [A]

**Italy** (state; capital Rome; 58.5 M; republic; relation to the League: neutral; Atlantic Pact). Unified in 1861-70 as ours: the Risorgimento was a European affair. Member of Atlantic Europe. [A]

**San Marino** (state; capital San Marino; 33k; republic; relation to the League: neutral). An old kingdom or nation on its own language line, which the Atlantic drift did not move (the oldest republic). [A]

**Vatican City** (state; capital Vatican City; 1k; elective monarchy (the Holy See); relation to the League: neutral). As ours (1929); the Church never entered the League (no missions, no cross in Maya religion). [A]

**Andorra** (state; capital Andorra la Vella; 75k; co-principality; relation to the League: neutral). An old kingdom or nation on its own language line, which the Atlantic drift did not move (since 1278). [A]

**Switzerland** (state; capital Bern; 8.7 M; federal republic; relation to the League: neutral). The confederation as ours (1291-1848). Associated with Atlantic Europe. [A]

**Liechtenstein** (state; capital Vaduz; 38k; principality; relation to the League: neutral). An old kingdom or nation on its own language line, which the Atlantic drift did not move (since 1719). [A]

**Austria** (state; capital Vienna; 9 M; federal republic; relation to the League: neutral). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines. [A]

**Norway** (state; capital Oslo; 5.5 M; parliamentary monarchy; relation to the League: neutral; Atlantic Pact). Free of Sweden in 1905 as ours; wing-sail and hull yards that trade designs with the League's composite-hull works; holds Svalbard. [A]

**Sweden** (state; capital Stockholm; 10.6 M; parliamentary monarchy; relation to the League: neutral). An old kingdom or nation on its own language line, which the Atlantic drift did not move; member of Atlantic Europe. [A]

**Finland** (state; capital Helsinki; 5.7 M; republic; relation to the League: neutral). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Iceland** (state; capital Reykjavík; 370k; republic; relation to the League: neutral; Atlantic Pact). Free of Denmark in 1944 as ours. [A]

**Estonia** (state; capital Tallinn; 1.4 M; republic; relation to the League: neutral; Atlantic Pact). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Latvia** (state; capital Riga; 2 M; republic; relation to the League: neutral; Atlantic Pact). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Lithuania** (state; capital Vilnius; 2.9 M; republic; relation to the League: neutral; Atlantic Pact). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Poland** (state; capital Warsaw; 35.3 M; republic; relation to the League: neutral; Atlantic Pact). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Czech Republic** (state; capital Prague; 9.9 M; republic; relation to the League: neutral; Atlantic Pact). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [AD]

**Slovakia** (state; capital Bratislava; 5.1 M; republic; relation to the League: neutral). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Hungary** (state; capital Budapest; 9.1 M; republic; relation to the League: neutral). Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines; member of Atlantic Europe. [A]

**Slovenia** (state; capital Ljubljana; 2 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; member of Atlantic Europe. [A]

**Croatia** (state; capital Zagreb; 4 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; member of Atlantic Europe. [A]

**Bosnia and Herzegovina** (state; capital Sarajevo; 3.2 M; federal republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Serbia** (state; capital Belgrade; 6.7 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Montenegro** (state; capital Podgorica; 600k; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Kosovo** (state; capital Pristina; 1.7 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Macedonia** (state; capital Skopje; 2 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; never renamed (our 2019 Prespa compromise had no cause here). [AD]

**Albania** (state; capital Tirana; 2.8 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Greece** (state; capital Athens; 10.4 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; member of Atlantic Europe. [A]

**Bulgaria** (state; capital Sofia; 6.5 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; member of Atlantic Europe. [A]

**Romania** (state; capital Bucharest; 18 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state; member of Atlantic Europe. [A]

**Moldova** (state; capital Chișinău; 2.5 M; republic; relation to the League: neutral). The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state. [A]

**Ukraine** (state; capital Kyiv; 41.3 M; republic; relation to the League: neutral). Free in 1991 as ours. Eastern Europe's 20th century ran close to ours (the empires fell in a great war fought, as ours, over Europe, with Columbia on the Atlantic side), so its national states stand on their language lines. [A]

**Russia** (state; capital Moscow; 147 M; federal republic; relation to the League: neutral; 0.2 % of League trade). Left Russian America in 1867 (part of the Northern Nations). The 1999 union with Belarus was completed in 2008, a contingency of a less Atlantic-facing Minsk. Nuclear-armed, not one of the three poles; no presence in the Gulf-Caribbean basin. [I]

**Malta** (state; capital Valletta; 490k; republic; relation to the League: neutral). Free in 1964 as ours; member of Atlantic Europe. [A]

**Cyprus** (state; capital Nicosia; 1.8 M; federal republic; relation to the League: neutral). One island state: the 1974 partition was a Cold War contingency that did not recur. Member of Atlantic Europe. [I]

### Western and Central Asia

**Turkey** (state; capital Ankara; 100 M; republic; relation to the League: neutral). The Anatolian core of the Ottoman state, as ours (1923). [A]

**Georgia** (state; capital Tbilisi; 4.5 M; republic; relation to the League: neutral). An old kingdom on its own language line; free in 1991. [A]

**Armenia** (state; capital Yerevan; 3.5 M; republic; relation to the League: neutral). An old nation; free in 1991. [A]

**Azerbaijan** (state; capital Baku; 12 M; republic; relation to the League: neutral). Russian Transcaucasia, then a Soviet republic; independent in 1991 as ours. [A]

**Syria** (state; capital Damascus; 40.8 M; republic; relation to the League: neutral). The 1920 Arab Kingdom of Syria's frame held on both flanks. France, holding the Walloon south and stretched in Europe, took a smaller Levant mandate and never carved out a Lebanese state; England, stretched by the Dutch Atlantic, never paid for an emirate for Abdullah at the 1921 Cairo conference, so Transjordan, which Faisal's government had run from Damascus in 1918-20, stayed Syrian. Amman is its southern city. [I]

**Israel** (state; capital Jerusalem; 10.9 M; parliamentary republic; relation to the League: neutral). The Palestine mandate went to England as ours, because it flanked the Suez road to an India that England ruled in this world too; its 1947-49 partition and wars ran as ours. Contested. [A]

**Palestine** (state; capital Ramallah (seat of administration); 5.6 M; republic; relation to the League: neutral). The Arab part of the same English mandate (see Israel), the West Bank and Gaza as one entry. With Transjordan inside Syria the West Bank was held from Damascus in 1949-67 instead of from Amman. Contested. [AD]

**Iraq** (state; capital Baghdad; 47.2 M; federal republic; relation to the League: neutral). The English mandate over the three Ottoman vilayets of Baghdad, Basra and Mosul, as ours: Basra oil and the Gulf road to India were English interests here too, and the 1926 Mosul award held. Its lines are Ottoman provincial ones, not American ones. [A]

**Persia** (state; capital Tehran; 93 M; republic; relation to the League: neutral). One of the great old states that persist; the 1935 request that foreigners say "Iran" was never made, so the world calls it Persia. [AD]

**Kuwait** (state; capital Kuwait City; 5 M; emirate; relation to the League: neutral). Mubarak's 1899 bond with England, signed to keep the Baghdad railway's terminus out of the Gulf, held it apart from Basra as ours: England's India road ran through the Gulf in this world too. [A]

**Saudi Arabia** (state; capital Riyadh; 41.1 M; absolute monarchy; relation to the League: neutral). Unified by the Saudi house (1932) as ours. A desalination peer: the League's Chicxulub engineers trained on Gulf plants and now export the heat-recovery design. [A]

**Bahrain** (state; capital Manama; 2 M; monarchy; relation to the League: neutral). An island emirate under English protection, as ours. [A]

**Qatar** (state; capital Doha; 3.4 M; emirate; relation to the League: neutral). Stayed apart from its neighbours in 1971 as ours. [A]

**Trucial Oman** (state; capital Muscat; 17.7 M; federal sultanate; relation to the League: neutral). When England left the Gulf in 1971 the Trucial sheikhdoms federated with Muscat and Oman (an option discussed in our 1968-71 talks) instead of forming a separate union. Buyer of League hydrology kit. [I]

**Yemen** (state; capital Sana'a; 35 M; republic; relation to the League: neutral). Aden was England's India-road coaling port (1839-1967) as ours, which split the south from the imamate; the two Yemens unified in 1990 as ours. [A]

**Kazakhstan** (state; capital Astana; 22.2 M; republic; relation to the League: neutral). Russian Central Asia, then a Soviet republic; independent in 1991 as ours. [A]

**Uzbekistan** (state; capital Tashkent; 40.3 M; republic; relation to the League: neutral). Russian Central Asia, then a Soviet republic; independent in 1991 as ours. [A]

**Turkmenistan** (state; capital Ashgabat; 7.1 M; republic; relation to the League: neutral). Russian Central Asia, then a Soviet republic; independent in 1991 as ours. [A]

**Kyrgyzstan** (state; capital Bishkek; 7.8 M; republic; relation to the League: neutral). Russian Central Asia, then a Soviet republic; independent in 1991 as ours. [A]

**Tajikistan** (state; capital Dushanbe; 11.2 M; republic; relation to the League: neutral). Russian Central Asia, then a Soviet republic; independent in 1991 as ours. [A]

**Afghanistan** (state; capital Kabul; 43 M; republic; relation to the League: neutral). The buffer between the Russian and English empires, drawn by them as ours (1893). [A]

### South Asia

**India** (state; capital New Delhi; 1,450 M; federal republic; relation to the League: neutral; 0.4 % of League trade). Free in 1947, but without Bengal (see Bengal); holds Kashmir and the Siachen line. Cotton and generic medicine supplier; nuclear-armed. [AD]

**Bengal** (state; capital Calcutta; 291 M; federal republic; relation to the League: neutral). The 1947 United Bengal plan (attested proposal) carried: the Pacific war was fought through Burma and Bengal by England and China, and the province's leaders came out of it with the leverage to refuse partition. One Bengali state from Darjeeling to Chittagong. [I]

**Pakistan** (state; capital Islamabad; 270 M; federal republic; relation to the League: neutral). The Muslim-majority west of the Raj, free in 1947; without East Bengal it was never a two-winged state. [AD]

**Nepal** (state; capital Kathmandu; 32.3 M; federal republic; relation to the League: neutral). A Himalayan kingdom never colonised. [A]

**Bhutan** (state; capital Thimphu; 860k; constitutional monarchy; relation to the League: neutral). A Himalayan kingdom never colonised. [A]

**Ceylon** (state; capital Colombo; 24.6 M; republic; relation to the League: neutral). Dutch until 1948: the stronger Dutch Asia of this universe kept the island through the Napoleonic wars (no 1796 English seizure), and the name Ceylon was never changed. [I]

**Maldives** (state; capital Malé; 600k; republic; relation to the League: neutral). A sultanate under Ceylon's protection, free in 1965. [AD]

### East and South-East Asia

**China** (state; capital Beijing; 1,380 M; one-party republic; relation to the League: partner; 15 % of League trade). The Pacific and manufacturing pole, nuclear-armed. Holds Taiwan since 1950: no Columbian Pacific fleet stood in the strait. Canton's trading houses sit in the Kusamil free port; desalination membranes, capped at a quarter by the three-hands rule. [AD]

**Mongolia** (state; capital Ulaanbaatar; 3.1 M; republic; relation to the League: neutral). Outer Mongolia, free of China in 1921 as ours. [A]

**Korea** (state; capital Seoul; 77 M; republic; relation to the League: neutral; 0.8 % of League trade). One Korea since 1948: Japan's surrender on the mainland was taken by China and Russia and no Columbian army landed, so no partition line was drawn. Membrane and electronics supplier inside the three-hands cap. [I]

**Japan** (state; capital Tokyo; 117 M; parliamentary monarchy; relation to the League: neutral; 1 % of League trade). One of the great old states that persist: home islands and Okinawa, never occupied by Columbia. The second hand for desalination membranes. [AD]

**Philippines** (state; capital Manila; 128 M; republic; relation to the League: neutral). The 1898 republic survived: no Columbian war with Spain, so no Columbian colony. Manila galleon kin of Mexico; on the Pacific route to Canton. [I]

**Vietnam** (state; capital Hanoi; 105 M; one-party republic; relation to the League: neutral). Unified in 1954 after the French war: no Columbian war followed, so no divided Vietnam. [AD]

**Laos** (state; capital Vientiane; 7.8 M; one-party republic; relation to the League: neutral). The Lao kingdom's frame, as ours. [A]

**Cambodia** (state; capital Phnom Penh; 18 M; constitutional monarchy; relation to the League: neutral). The Khmer kingdom's frame, as ours. [A]

**Thailand** (state; capital Bangkok; 75.9 M; constitutional monarchy; relation to the League: neutral). Never colonised, as ours. [A]

**Burma** (state; capital Rangoon; 58.9 M; republic; relation to the League: neutral). The battlefield of the mainland Pacific war; free in 1948 and never renamed (our 1989 renaming had no cause here). [AD]

**Indonesia** (state; capital Jakarta; 325 M; federal republic; relation to the League: neutral). The Dutch kept Malacca and stopped Raffles at Singapore (1819) because no 1824 swap with a weaker England was needed; the Dutch East from Sumatra to the Malay peninsula became one federal republic in 1949 ("Indonesia Raya", an attested idea). Without western New Guinea (see New Guinea) and northern Borneo (see North Borneo). [I]

**North Borneo** (state; capital Bandar Seri Begawan; 7.6 M; federal sultanate; relation to the League: neutral). Sarawak, Sabah and Brunei, the English half of Borneo, federated under the Brunei sultan in 1963 (the attested North Kalimantan plan) instead of joining Malaysia, which never formed. [I]

**Timor-Leste** (state; capital Dili; 1.4 M; republic; relation to the League: neutral). Portuguese Timor, free in 1975 and never occupied (Indonesia's federation did not claim it). [AD]

### The Pacific, Oceania and Antarctica

**Hawaiʻi** (state; capital Honolulu; 1.1 M; constitutional monarchy; relation to the League: neutral; 0.1 % of League trade). The Kingdom of Hawaiʻi was never annexed: Columbia, an Atlantic power without California, had no Pacific fleet base to want it; a mid-Pacific port on the routes to Canton. [I]

**Australia** (state; capital Canberra; 29.2 M; federal parliamentary monarchy; relation to the League: neutral). English convict colonies after 1788 (the American colonies were lost as ours); federated in 1901. [A]

**New Zealand** (state; capital Wellington; 5.7 M; parliamentary monarchy; relation to the League: neutral). English since 1840, as ours. [A]

**New Guinea** (state; capital Port Moresby; 17.6 M; federal republic; relation to the League: neutral). The whole island: without Columbian pressure the Dutch kept western New Guinea in 1962 and decolonised it with Australian Papua in 1975 as one Papuan federation. [I]

**Solomon Islands** (state; capital Honiara; 870k; parliamentary monarchy; relation to the League: neutral). English, free in 1978. [A]

**Vanuatu** (state; capital Port Vila; 390k; republic; relation to the League: neutral). Anglo-French, free in 1980. [A]

**Kanaky** (state; capital Nouméa; 300k; republic; relation to the League: neutral). New Caledonia went free after the 1980s Kanak uprising (a contingency that ran the other way here). [I]

**Fiji** (state; capital Suva; 1.2 M; republic; relation to the League: neutral). English, free in 1970. [A]

**Federated States of Micronesia** (state; capital Palikir; 370k; federal republic; relation to the League: neutral). With Guam and the Marianas: Spain sold all its Micronesian islands to Germany in 1899 (no Columbian war took Guam), Japan took them in 1914, and they federated on independence. [I]

**Palau** (state; capital Ngerulmud; 20k; republic; relation to the League: neutral). A Japanese mandate, free on its own. [A]

**Marshall Islands** (state; capital Majuro; 65k; republic; relation to the League: neutral). A Japanese mandate, free on its own. [A]

**Nauru** (state; capital Yaren; 14k; republic; relation to the League: neutral). As ours. [A]

**Kiribati** (state; capital South Tarawa; 130k; republic; relation to the League: neutral). The English Gilberts, free in 1979. [A]

**Tuvalu** (state; capital Funafuti; 13k; parliamentary monarchy; relation to the League: neutral). The English Ellice Islands. [A]

**Samoa** (state; capital Apia; 270k; parliamentary republic; relation to the League: neutral). All the Samoan islands: Columbia never claimed Tutuila. [I]

**Tonga** (state; capital Nukuʻalofa; 110k; constitutional monarchy; relation to the League: neutral). A Polynesian kingdom never colonised. [A]

**Antarctica (Antarctic Treaty Area)** (stateless region; 4k; treaty area, no sovereign; relation to the League: neutral). Stateless region under a treaty (1959) as ours; research stations only. [A]

### Africa

**Morocco** (state; capital Rabat; 46 M; constitutional monarchy; relation to the League: neutral). An old sultanate; holds the former Spanish Sahara, as ours de facto. [A]

**Algeria** (state; capital Algiers; 53.4 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Tunisia** (state; capital Tunis; 14.5 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Libya** (state; capital Tripoli; 8.4 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Egypt** (state; capital Cairo; 125 M; republic; relation to the League: neutral). One of the great old states that persist. The Nile water diplomats are the League's closest peers in shared-water law. [A]

**Sudan** (state; capital Khartoum; 69.3 M; federal republic; relation to the League: neutral). The Anglo-Egyptian Sudan, free in 1956 and still whole: the southern war ended in the 1972 federal settlement, which held (contingency). [AD]

**Ethiopia** (state; capital Addis Ababa; 155 M; federal republic; relation to the League: neutral). One of the great old states that persist: never colonised, like the League, and a sympathetic voice in the African Union. [A]

**Eritrea** (state; capital Asmara; 8.9 M; republic; relation to the League: neutral). The Italian colony, free of Ethiopia in 1993 as ours. [A]

**Djibouti** (state; capital Djibouti; 1.4 M; republic; relation to the League: neutral). French Somaliland, as ours. [A]

**Somalia** (state; capital Mogadishu; 22.5 M; federal republic; relation to the League: neutral). English and Italian Somaliland joined in 1960 as ours and the union held. [AD]

**Kenya** (state; capital Nairobi; 77.3 M; republic; relation to the League: neutral). English East Africa, as ours. Its sisal competes with League henequen cordage. [A]

**Uganda** (state; capital Kampala; 65.1 M; republic; relation to the League: neutral). The English protectorate built on Buganda. [A]

**Tanzania** (state; capital Dodoma; 121 M; federal republic; relation to the League: neutral). With no Belgium to take them in 1916-22, Ruanda and Urundi stayed with German East Africa under the English mandate (England wanted them for its Cape-to-Cairo line, attested) and became federal states of Tanzania. Its sisal competes with League henequen cordage. [I]

**Mozambique** (state; capital Maputo; 44.6 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Portuguese until 1975. [A]

**Malawi** (state; capital Lilongwe; 27.4 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Zambia** (state; capital Lusaka; 26.3 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Zimbabwe** (state; capital Harare; 21.5 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Madagascar** (state; capital Antananarivo; 39.6 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. An island kingdom, then French. [A]

**Comoros** (state; capital Moroni; 1.2 M; federal republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Mauritius** (state; capital Port Louis; 1.9 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Seychelles** (state; capital Victoria; 140k; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. [A]

**Namibia** (state; capital Windhoek; 2.9 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. German until 1915, then a League of Nations mandate held by England, free in 1966. [A]

**Botswana** (state; capital Gaborone; 2.7 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. The English protectorate of 1885 against the Boer republics. [A]

**Angola** (state; capital Luanda; 48.4 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Portuguese-speaking partner of Brazil. [A]

**Gabon** (state; capital Libreville; 3.3 M; republic; relation to the League: neutral). French Gabon (Libreville, 1849); it kept its frame in 1960 when French Equatorial Africa split. [A]

**Equatorial Guinea** (state; capital Malabo; 2.1 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. [A]

**São Tomé and Príncipe** (state; capital São Tomé; 330k; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. [A]

**Cameroon** (state; capital Yaoundé; 39.3 M; republic; relation to the League: neutral). German Kamerun, French after the great war except an English strip whose south rejoined in 1961, as ours. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. [A]

**Central African Republic** (state; capital Bangui; 7.2 M; republic; relation to the League: neutral). Ubangi-Shari; with the Congo French on both banks the Ubangi was an internal French line, and the colony kept its frame in 1960. [A]

**Chad** (state; capital N'Djamena; 24.2 M; republic; relation to the League: neutral). French Chad, where French West and Equatorial Africa met after Rabih's defeat (1900), as ours. [A]

**Nigeria** (state; capital Abuja; 290 M; federal republic; relation to the League: neutral). England joined Lagos, the Niger delta and the conquered Sokoto caliphate in 1914 as ours; the 1898 line with France and the 1961 Cameroons plebiscites ran as ours. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. [A]

**Niger** (state; capital Niamey; 39 M; republic; relation to the League: neutral). French Niger, with the Gourma (Fada N'Gourma) and the Dori country of the old Upper Volta (see Ivory Coast); its desert lines are French internal ones. [AD]

**Benin** (state; capital Porto-Novo; 17.3 M; republic; relation to the League: neutral). Dahomey, conquered by France in 1892-94 as ours; its narrow strip was fixed between German Togo and English Lagos, and with all Togoland English (see Ghana) its western neighbour is Ghana. [A]

**Ivory Coast** (state; capital Yamoussoukro; 57.5 M; republic; relation to the League: neutral). France, stretched in Europe by its Walloon provinces and saving on its African administration, dissolved Upper Volta in 1932 as ours but never restored it (our 1947 restoration answered the Mossi chiefs' petition, which here failed): the Mossi plateau and the Bobo country stayed in the Ivory Coast, the Yatenga and the Mouhoun went to French Sudan (Mali), the Gourma and Dori to Niger. Ouagadougou is its second city, joined to Abidjan by the old railway. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. The largest grower. [AD]

**Mali** (state; capital Bamako; 34.3 M; republic; relation to the League: neutral). French Sudan, with the Yatenga and the Mouhoun country of the old Upper Volta (see Ivory Coast); its 1959 federation with Senegambia broke in 1960 as ours. [AD]

**Liberia** (state; capital Monrovia; 7.3 M; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Founded 1822 by freed people from Columbia, as ours. [A]

**Sierra Leone** (state; capital Freetown; 11.5 M; republic; relation to the League: neutral). Freetown (1787), the English anti-slavery naval base, and its 1896 protectorate, as ours: England kept its West African station even when stretched elsewhere. [A]

**Guinea** (state; capital Conakry; 18.8 M; republic; relation to the League: neutral). French Guinea, drawn against Portuguese Guinea (1886) and Sierra Leone (1889-95) by conventions the Atlantic drift did not touch; it voted alone for independence in 1958 as ours. [A]

**Guinea-Bissau** (state; capital Bissau; 2.8 M; republic; relation to the League: neutral). Portuguese Guinea, the Cacheu and Bissau trading coast of the 1500s; Portugal, restored in 1640 as ours, kept it, and the 1886 convention with France fixed its lines. [A]

**Mauritania** (state; capital Nouakchott; 6.7 M; republic; relation to the League: neutral). The Moorish emirates, joined to French West Africa from Saint-Louis in 1903-20 as ours; France drew its Saharan lines inside its own empire and they held in 1960. [A]

**Cape Verde** (state; capital Praia; 810k; republic; relation to the League: neutral). African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch Cape, a French Gambia); this one kept its colonial-era frame. Portuguese islands. [A]

**South Africa (Zuid-Afrika)** (state; capital Cape Town; 72.3 M; federal republic; relation to the League: neutral). The Cape stayed Dutch through the Napoleonic wars (the Republic did not fall to France as our Batavian Republic did), so there was no English Cape, no protectorate over Basutoland or Swaziland, and the Dutch-speaking Cape and Boer republics absorbed both; a federal republic since 1934, with majority rule since 1990 as ours. [I]

**Congo** (state; capital Brazzaville; 140 M; republic; relation to the League: neutral). With no Belgian king there was no Congo Free State: France took the basin on both banks after Brazza (1880s) and decolonised it whole in 1960, capital Brazzaville, Kinshasa the largest city. [I]

**Ghana** (state; capital Accra; 56.6 M; republic; relation to the League: neutral). The Dutch held the Gold Coast forts until 1872 as ours; after the great war all of German Togoland went with the Gold Coast, uniting the Ewe, and Ghana took Togo in 1957. Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League's Atlantic rival. [AD]

**Senegambia** (state; capital Dakar; 27.4 M; republic; relation to the League: neutral). England, stretched by the stronger Dutch Atlantic, traded the Gambia to France in 1876 (an exchange discussed in our 1866-76 talks), so Senegal and the Gambia were decolonised as one state. [I]

## 4. Alliances and treaties

- **Treaty of Kusamil (1971)** (treaty; I): Caribbean nuclear-free zone, coast guard mutual aid, search and rescue, free passage for hurricane relief; consultation within seven days of an attack, aid voluntary and civil first. Signed at Kusamil. Members: The Maya League, Cuba, Haiti, Dominican Republic, Jamaica, Puerto Rico, Bahamas, Eastern Caribbean Federation.
- **Grijalva Accord (1853)** (treaty; I): Fixes the Grijalva and the Chiapas highland foot as the border; 20 km demilitarised strips (since 1911); joint water commission; any dam-release cut over three days is a consultation event. Members: The Maya League, Mexico.
- **Amity and Grain Treaty (1888)** (treaty; I): Maize through Kusamil; freedom of the sea; Columbian navy visits capped at three ships for 14 days. Members: The Maya League, Columbia.
- **League-Brazil consultation accord** (treaty; I): Consultation clause, no automatic defence; launches, radar, drones. Members: The Maya League, Brazil.
- **Atlantic Europe (the trading bloc of Amsterdam and London)** (trade; AD): The League's name for the European union of this world: Amsterdam (with Antwerp) and London its old pair, England and Scotland both inside; Norway, Iceland and Switzerland associated. 11 % of League trade. Members: England, Scotland, Ireland, Netherlands, France, Germany, Denmark, Spain, Portugal, Italy, Sweden, Finland, Estonia, Latvia, Lithuania, Poland, Czech Republic, Slovakia, Hungary, Slovenia, Croatia, Greece, Bulgaria, Romania, Malta, Cyprus.
- **Atlantic Pact** (defence; I): Columbia's North Atlantic defence pact (the pole is Atlantic, not Pacific). The League stays out. Members: Columbia, Upper Canada, Quebec, England, Scotland, France, Netherlands, Germany, Denmark, Norway, Iceland, Portugal, Spain, Italy, Poland, Czech Republic, Estonia, Latvia, Lithuania.
- **Southern Compact** (trade; AD): Brazil's South Atlantic grain and customs union (our Mercosur root). Members: Brazil, Argentina, Uruguay, Paraguay, Bolivia.
- **South-East Asian Association** (treaty; AD): Regional association (our ASEAN root) with this world's members. Members: Philippines, Vietnam, Laos, Cambodia, Thailand, Burma, Indonesia, North Borneo, Timor-Leste.
- **African Union** (treaty; AD): Continental union (our 2002 root) of this world's African states. Members: Morocco, Algeria, Tunisia, Libya, Egypt, Sudan, Ethiopia, Eritrea, Djibouti, Somalia, Kenya, Uganda, Tanzania, Mozambique, Malawi, Zambia, Zimbabwe, Madagascar, Comoros, Mauritius, Seychelles, Namibia, Botswana, Angola, Gabon, Equatorial Guinea, São Tomé and Príncipe, Cameroon, Central African Republic, Chad, Nigeria, Niger, Benin, Ivory Coast, Mali, Liberia, Sierra Leone, Guinea, Guinea-Bissau, Mauritania, Cape Verde, South Africa (Zuid-Afrika), Congo, Ghana, Senegambia.

The League joins no bloc (the three-hands rule: no partner above a quarter of any strategic good). Shares of League trade per canon (Mexico 24, Columbia 22, China 15, Atlantic Europe 11 split among members, Caribbean 9 split among the island states, Brazil 9, Isthmian Union 4, others 6 of which 0.5 unassigned). Assigned total 99.5.

## 5. Trade routes

- **Caribbean and Atlantic trade (Kusamil - London)** (medium; AD (canon map route)): cacao, henequen cordage, Melipona honey, salt, machinery, medicine, shipping finance.
- **Atlantic branch to Amsterdam** (medium; AD (canon map route)): cacao, cordage, water engineering, wing-sail finance.
- **Pacific trade (Iztapa - Canton)** (medium; AD (canon map route)): desalination membranes, electronics, cacao, honey, cotton cloth.
- **Grain route (New Orleans - Kusamil)** (high; I): maize (drought imports), wheat, cacao (return), salt (return).
- **Sakbej trunk to the Grijalva bridge and Mexico** (high; AD (canon routes: sakbej trunk to the Grijalva)): maize, machinery, cement, salt (return), gas (return), cordage (return), cacao (return).
- **Gulf coaster route (Veracruz - Campeche - Chicxulub)** (medium; I): grain, steel, salt (return), henequen cordage (return).
- **South Atlantic route (Kusamil - Alcântara - Santos)** (medium; I): radar, interceptor drones, satellite launches, soy and maize, cacao (return), civil-defence kit (return), holidaymakers.
- **Caribbean island route (Kusamil - Havana - Kingston - Santo Domingo - San Juan)** (medium; AD): salt, cloth, cordage, sugar, labour, hurricane relief.
- **Highland coach road to the Isthmian Union** (low; I): coffee, cardamom, textiles, migrant labour.
- **Northern route to Quebec and Upper Canada** (low; I): cacao, honey, timber (return), potash (return).

## 6. Flashpoints, 2035

- **Grijalva bridge**: The border crossing hall between Mexican Villahermosa and the League bank; 1911 clash (31 dead); cacao smuggling and water-draw fraud in 2035.
- **Upper Grijalva dams**: Mexican dams hold the upper river; the eleven-day holdback of Sep 2032, mediated by Brazil.
- **Pole landings**: Hurricane boat arrivals from the Caribbean (2029 boat-lift: 40,000).
- **Kusamil free port**: Refuses the mainland desalination levy; may withhold its seal at the 23 Aug 2035 tun ending; three-ship rule.
- **Chicxulub desalination works**: Single plant for 42 % of the capital's water; September storms.
- **Tecoh wells and the lens red line**: Table 80 cm at the 2035 low, red line 60 cm; salt upconing first at Tecoh and Caucel.
- **Chichén hotel wells**: Grandfathered hotel wells against the ration.
- **Q'umarkaj autonomy**: Highland autonomy pressure; migrants; seats (40 of 90 for 47 % of the people).
- **Yucatán Channel**: Columbian and Chinese traffic; the three-ship rule; imported maize probed at Kusamil (the seed line).
- **Kashmir**: India and Pakistan, as since 1947 (the Raj was partitioned in the west here too).
- **South China Sea**: China, the Pacific pole, against the Philippines and its neighbours.

## 7. Military posture

- **The Maya League**: Defensive and civil-first ("the lens is the shield", "the mat has no front"): Jolkan ~120,000 active, kingdom levies, coast guard ~90 hulls, water guards ~12,000, reserve ~900,000; no nuclear weapons, no foreign bases, AI advisory only; 2.1 % of GDP; bases: Champotón Jolkan depot, Campeche sea wall (coast guard), Pole cutter base, Frontera depot (Potonchán), Grijalva bridge hall, Highland contingent above Q'umarkaj, Highland contingent above Iximche', Chetumal bay post (Chactemal), Tecoh data halls and satellite ground station (hardened), Maní library and seed-house vault (hardened).
- **Mexico**: Land power with the largest army of the basin; no nuclear weapons; the upper-Grijalva dams are its lever; respects the 20 km strip; bases: Grijalva command (Cárdenas), outside the strip, Veracruz naval base, Malpaso dam.
- **Columbia**: Atlantic naval and financial pole, nuclear-armed; Gulf fleet; visits at Kusamil capped at three ships for 14 days; bases: Norfolk, Pensacola (Gulf), Key West.
- **Brazil**: Rising pole without nuclear weapons; space launch, radar and drone exporter; mediator; bases: Alcântara launch centre, Rio de Janeiro naval base.
- **China**: Pacific and manufacturing pole, nuclear-armed, blue-water navy; civil presence only in the Caribbean (Kusamil trading houses); bases: Sanya (Hainan), Keelung (Taiwan).
- **Isthmian Union**: Small defence force; highland border posts facing the League; bases: Copán border post.
- **England**: Atlantic Pact naval power without nuclear weapons (the deterrent of our Britain needed a united island); no presence in the basin beyond Bermuda; bases: Bermuda.
- **France**: Nuclear-armed; Antilles garrison; bases: Fort-de-France.
- **Russia**: Nuclear-armed; not a pole; no presence in the basin.
- **India**: Nuclear-armed.

## 8. The capital: Ichkaansiho' city plan (`canon/maya/city_plan.json`)

On the real site of Mérida: the T'Hó platform on the Plaza Grande (plaza datum 9 m above sea), the coast 35 km north at Chicxulub, Tecoh 30 km south-south-east. Twelve census districts with the canon figures exactly (6,000,000 people on 1,000 km²), drawn as idealised sectors round the old core plus two corridors along the north and south sakbej; the 36 % of forest and cenote parks lies inside them and the gaps between the fingers are the milpa, henequen and Chaak-share forest of the 2,600 km² capital district. Heights are typical roofs within the canon caps (25 storeys, roof screens about 86 m; nothing overtops the summit temple within 500 m of the platform).

| District | People | km² | Typical roof | Form |
|---|---|---|---|---|
| T'Hó | 300k | 25 | 12 m | 2-4 storey courtyard houses, 3-6 storey blocks |
| K'iwik | 240k | 15 | 18 m | 4-6 storey blocks over market halls |
| Chuburná | 420k | 45 | 85 m | garden towers mostly at the 25-storey cap |
| Itzimná | 600k | 60 | 60 m | garden towers, 17 storeys on average, clustered on stations |
| Cholul | 450k | 70 | 20 m | low colonnaded halls, 4-6 storey student blocks |
| Temozón | 300k | 90 | 45 m | 10-14 storey garden-court towers |
| Caucel | 900k | 110 | 55 m | 12-18 storey tower clusters |
| Kanasín | 1,050k | 85 | 80 m | close-set 20-25 storey towers |
| Umán | 620k | 110 | 50 m | workshops below 10-18 storey housing clusters |
| Tecoh | 380k | 150 | 40 m | the last towers, 10-14 storeys, then milpa |
| Komchén-Dzibilchaltún | 400k | 120 | 50 m | 10-18 storey clusters strung along the north sakbej |
| Chicxulub | 340k | 120 | 25 m | low harbour blocks and 6-8 storey clusters |

**Water (2035 low).** Ten cenotes drawn as small rings, each with ground height, water table (80 cm at T'Hó, falling to 0 at the coast) and depth to water: about 8 m below the rim in the core, 14 m at Tecoh, under a metre at the coast. The Xlakah cenote at Dzibilchaltún is real; the others are placed by the keeper. The Umán aguada (cracked floor in May), the north-coast lagoon and the salt pans complete the water layer. **Sacred zone:** the one T'Hó platform, 600 by 440 m, with the colonnaded hall, the summit temple and the rain-match ballcourt; the civic plaza, League hall, water court, draw-rights exchange, Commission house with the crisis room and the bean house stand just north of it, outside its paving line.

**Transit.** Seven sakbej metro lines, 241 km station to station (canon ~240), all on viaducts with the deck 12 m up, wireless, no tunnels:
- **L1 Sak-K'an line (north-south trunk)** (#D9A82B): Chicxulub harbour - Chicxulub - Chen Ha' - Tamanché - Komchén - Dzibilchaltún - Temozón - Xcumpich - Itzimná interchange - T'Hó civic - T'Hó south - Tecoh gate - Tahdzibichén - Tecoh north - Tecoh cenote halls. White (north) and yellow (south) are the attested direction colours. Shares viaduct V1 with the regional trains to the coast and Maní.
- **L2 Ek'-Chak line (west-east)** (#B5432F): Caucel west - Caucel cenote parks - Xoclán - Chuburná trading houses - Itzimná interchange - K'iwik markets - Kanasín - Teya. Black (west) and red (east). Viaduct V2 through Itzimná, with the regional trains to Chichén.
- **L3 Cholul-Umán line** (#34407A): Sitpach - Cholul university - Sodzil - Itzimná interchange - T'Hó west gate - Susulá - Umán north - Umán works - Umán. Viaduct V3 through Itzimná; the Campeche spine regional trains leave by it.
- **L4 Komchén-Kanasín line** (#2F7D5B): Komchén - Dzibilchaltún - Temozón - Xcumpich - Itzimná interchange - K'iwik markets - Kanasín - Petcanché. Runs on V1 north of Itzimná and V2 south-east of it.
- **L5 Yax ring** (#4FA9BC): Xcumpich - Chablekal road - Sodzil - Tixkuncheil - Kanasín north - Kanasín - Tecoh gate - Xmatkuil - Dzununcán - Umán north - Opichén - Xoclán - Chenkú - Dzityá (loop). Yax, the blue-green of the centre. A loop at 7.5 km on its own viaduct, crossing the radials at shared stations; does not enter Itzimná.
- **L6 K'iwik crosstown** (#7A3F6E): Chalmuch - Opichén - Tixcacal - T'Hó south - K'iwik markets - Kanasín north - Teya. South of the sacred zone, never across it (the platform is not overtopped within 500 m).
- **L7 Coast line** (#A68A5B): Chelem - Yucalpetén - Chicxulub west - Chicxulub harbour - Desalination works - Uaymitún. Along the sand bar between the sea and the lagoon.
- Regional trains on the same decks: Chichén and the Kusamil ferry (Itzimná interchange - K'iwik markets - Teya - Tixkokob - Izamal - Chichén arrival hall - Pole (hydrofoil to Kusamil)); Maní (Itzimná interchange - T'Hó civic - Tecoh gate - Tecoh cenote halls - Maní (library and seed house)); the coast (Itzimná interchange - Temozón - Chicxulub - Chicxulub harbour); Campeche spine (to Nojpetén and the highlands) (Itzimná interchange - T'Hó west gate - Umán north - Umán - Maxcanú - Campeche).
Itzimná interchange takes three viaducts and four metro lines (L1-L4) plus the regional trains to Chichén, Maní and the coast, as canon says; the Yax ring crosses the radials at shared stations.

**Landmarks.** T'Hó platform and summit temple (21 m); Colonnaded hall of the platform (14 m); Ballcourt of the rain match (7 m); Civic plaza (state receptions) (0 m); League council hall (15 m); Water court (12 m); Draw-rights exchange (10 m); Aquifer Commission house and crisis room (12 m); Bean house (treasury reserve) (10 m); Itzimná interchange (14 m); K'iwik market halls (9 m); Chuburná trading-house towers (86 m); Cholul university and ceiba court (14 m); Temozón envoy courts (embassy quarter) (45 m); Kanasín tap walls (drought rota) (4 m); Umán works (cordage, composite hulls, solar) (18 m); Umán freight gate (12 m); Tecoh data halls (memory system) (10 m); Tecoh satellite ground station (12 m); Tecoh monitoring wells (3 m); Chicxulub desalination halls (18 m); Chicxulub wastewater works (12 m); Chicxulub pier root (6 m); Chicxulub pier head (ship berths) (10 m).

## 9. Everything invented here (beyond earlier canon)

- The Old-World drift (section 1, chains 5-10): the Dutch Netherlands to the language line, French Wallonia and Luxembourg; Scotland separate (Darien) and a non-nuclear England; a Dutch Cape (South Africa with Lesotho and Eswatini, capital Cape Town), Ceylon, Indonesia with Malaya and Singapore, North Borneo, New Guinea whole; Congo (both banks, capital Brazzaville), Tanzania with Rwanda and Burundi, Senegambia, Ghana with Togo, Sudan whole; Syria with Lebanon, Trucial Oman, Persia, Bengal, one Cyprus; Russia with Belarus; Kanaky; the names Burma and Macedonia; nuclear powers Columbia, China, Russia, France, India.
- The causal chain for Mexico keeping California to Texas (Spain fortifies the northern Gulf after losing Yucatán), and Mexico's west-bank Villahermosa as the Grijalva bridge city.
- Columbia as the official name from 1776; no Alaska purchase; the northern nations recognised by treaty, council seat at Sitka; Labrador and Nunavik (north of 55° N) in the Northern Nations.
- Upper Canada and Quebec never confederated and later republics; capital Toronto; Saint-Pierre to Quebec.
- The Kingdom of Hawaiʻi; Puerto Rico free in 1898; the Philippines free in 1898; Spain's 1899 sale of Guam with the rest of its Micronesian islands to Germany, so Guam and the Marianas are part of the Federated States of Micronesia; Samoa whole (with Tutuila).
- Korea unified since 1948; Taiwan part of China since 1950.
- The Eastern Caribbean Federation (Trinidad, Barbados, the Windwards and Leewards, the British and ex-Danish Virgin Islands, Anguilla, Montserrat), capital Port of Spain; the Bahamas with the Turks and Caicos; Jamaica with the Caymans.
- The Isthmian Union as a federation since the 1820s, capital San Salvador; New Granada (Colombia and Panama).
- Atlantic Europe with England and Scotland; the Atlantic Pact; the Southern Compact; the South-East Asian Association and the African Union with this world's members.
- Populations of every state except the League (38.0 M) and Mexico (75 M); world total 8.51 billion.
- The ten kingdoms' borders, populations (sum 38.0 M), council seats (sum 90, degressive with a floor of 5 and a cap of 18) and areas; seat cities Potonchán (Chontalpa, the attested Chontal port at the Grijalva mouth) and Kob'an (Verapaz); populations of Chactemal (240,000), Iximche' (330,000), Kob'an (210,000), Potonchán (380,000), Champotón (150,000), Campeche (250,000), Xelajú (450,000), Pole (50,000); Iztapa as the League's Pacific port; Chactemal includes all of Belize, Nojpetén includes Calakmul and the Lacandon forest, Chontalpa includes Acalan, the Términos lagoon and the Palenque lowlands, Verapaz includes Izabal.
- Trade splits among partners (Atlantic Europe 11 % and the Caribbean 9 % divided among members; 5.5 of the 6 % 'others'); the grain, Gulf coaster, South Atlantic, Caribbean island, highland coach and St Lawrence routes and their goods; foreign bases; the Kashmir and South China Sea flashpoints.
- City plan: every district outline, the typical roof heights, cenote sites (except Xlakah), the Umán aguada, salt pans east of the harbour, the positions of the civic buildings (bean house and Commission house in the civic district), the seven metro line names, colours, routes and 46 stations, the four regional lines and their stops.

## 10. Canon corrections made with this gazetteer

- League area: the factbook's ~345,000 km² assumed all of Tabasco and ~45,000 km² of Chiapas; the canon map line gives ~311,000 km² (Tabasco east of the Grijalva ~14,900, lowland Chiapas ~26,500). The map wins; density becomes 122 per km². Corrected in `canon/maya/factbook.md`.
- Factbook section 4a: kingdom populations, seats, seat cities and languages now set (the table's 'not set' cells), summing to 38.0 M and 90 seats. Heads of Chactemal, Verapaz and Champotón stay not set.
- The map's dashed city-state lines (seven areas) are superseded by the ten kingdoms in world_states.json; the cartographer redraws them from the JSON.

For advisers (consultant check): all invented place and line names (Potonchán as a 2035 seat, Kob'an, Iztapa, Chen Ha', the Sak-K'an, Ek'-Chak and Yax line names), the kingdom borders against the colonial-era province maps, and the Isthmian Union's capital.
