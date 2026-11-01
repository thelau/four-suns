"""Write canon/haudenosaunee/world_gazetteer.md from world_states.json plus the keeper's butterfly text."""
import os, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
d = json.load(open(os.path.join(ROOT, 'canon/haudenosaunee/world_states.json'), encoding='utf-8'))
S = d['states']
ids = [s['id'] for s in S]
by = {s['id']: s for s in S}

SECTIONS = [
    ('North America north of Mexico', 'haudenosaunee', 'mexico'),
    ('Mexico, the Caribbean and South America', 'mexico', 'britain'),
    ('Europe', 'britain', 'persia'),
    ('West Asia and the Gulf', 'persia', 'afghanistan'),
    ('South and Central Asia', 'afghanistan', 'southern_sea_republic'),
    ('East and South-East Asia', 'southern_sea_republic', 'egypt_sudan'),
    ('Africa', 'egypt_sudan', 'australia'),
    ('Oceania and Antarctica', 'australia', None),
]
BUTTERFLY = {
'North America north of Mexico': """Here the divergence acts directly. The epidemics of the 1600s never come; the Confederacy gate-keeps the Eastern Door and the carrying places, and the colonies stay on the coast (canon). Every nation that our history scattered between 1633 and 1700 (Wendat, Petun, Neutral, Erie, Wenro, Susquehannock) survives, and so do the interior nations further off, because no Beaver Wars push refugees west, no French Louisiana is founded (Québec is held to its river strip), no Spanish Texas follows it, the Pueblo revolt of 1680 is never reversed, and no Russian or Spanish post reaches the Pacific (canon). Smallpox arrives in the 1720s and meets variolation that the Confederacy spreads (canon), so the interior grows instead of collapsing; horses still spread north from the Pueblo country, and the Plains nations still form, as in our world. The English hold one coastal strip from the Kennebec to the Chesapeake (New England, canon) and a second on the Carolina coastal plain (the Tuscarora War of 1711-13 is canon, so Carolina exists); the Spanish keep Florida. There is no United States and no Canada, so there is no 49th parallel, no Alaska-Yukon line and no state grid: interior borders follow rivers, divides and the tree line. Nation names are attested English names or self-names in common use; capitals are attested town names where one is safe, otherwise English production names ("council ground", "council town"), never a coined Indigenous form.""",
'Mexico, the Caribbean and South America': """Spanish and Portuguese America was conquered and settled before 1633, so its colonial units and its independence in the 1810s-20s follow ours. The changes come from the missing United States and a weaker Britain: Panama never secedes from Colombia (1903 was American-backed) and a French company finishes the canal under Colombian sovereignty in 1923; Cuba wins its 1895-98 war alone; Puerto Rico stays an autonomous Spanish province under the 1897 charter (the canon's "Spanish residue"); the British Caribbean federation of 1958 holds, since Jamaica's exit turned on the American market; Britain never creates Uruguay as a buffer (1828) or seizes the Falklands (1833), so both stay in the River Plate union; Belize goes to Guatemala. Mexico is New Spain's successor with its northern edge where Spanish settlement stopped (the Río Bravo and the Sonoran desert), a reason-backed match with our line, not a copy of the 1848 treaty. European emigrants of the 1800s, with no North American frontier open to them, went to the River Plate, Brazil, Chile and Australia instead, so those states are larger than ours.""",
'Europe': """The divergence reaches Europe through the Atlantic. England's American empire is a coastal strip that breaks away in the later 1700s, the fur trade runs through Confederacy doors and the ginseng trade to Canton is the Confederacy's; with no war in the Ohio country in 1754 there is no British windfall in 1763, Québec stays French, and Britain stays a sea and finance power without India. The 1700s-1800s European state system keeps its own engines (revolution in France, the unifications of Germany and Italy), and the canon keeps a great war around 1916 and a second one in 1939-45 (the Confederacy built bridges and rivets for both sides). What differs is the outcome: with no American army in 1917-18 the Great War ends in a negotiated peace. Germany keeps Alsace-Moselle, Silesia, Pomerania and East Prussia; the Habsburg monarchy survives by federating (the Danubian Federation, on the October 1918 federal manifesto and the 1906 Greater Austria plan); Poland is rebuilt from Russian Poland with a corridor; Russia's 1917 collapse leaves Finland, the Baltic states, Belarus, Ukraine (with Crimea), the Caucasus and Turkestan independent; Bulgaria keeps Vardar Macedonia and Romania keeps Bessarabia; there is no Yugoslavia or Czechoslovakia. The 1939-45 war is fought in the east and ends on the 1918 lines. Ireland gets Home Rule whole in the 1880s from a Britain stretched without Indian revenue. Long-lived states (Switzerland, Portugal, the Nordic kingdoms, the microstates) keep our borders because their history is older than the divergence. Europe is now the Atlantic Concord, a loose union with New England and Québec as associates (canon).""",
'West Asia and the Gulf': """The negotiated peace of 1918 leaves the Ottoman state standing; it federates and lets its Arab provinces go in the 1940s along provincial lines, so there is no Sykes-Picot map and no mandates: Greater Syria becomes one federal state (with Mount Lebanon and Jerusalem as self-governing districts for their faiths), Iraq keeps the three provinces, and Turkey keeps Istanbul as capital. Britain's Gulf and Red Sea footholds (Aden 1839, the trucial treaties, Cyprus 1878) existed to guard British India, which never forms, so Oman never splits from Zanzibar and keeps the Trucial and Swahili coasts, Yemen is never divided, the pearl-coast emirates stay small autonomous states between Najd, Persia and Oman, and Cyprus is never partitioned. Persia is long-lived and keeps its old name. The Gulf belongs to the Indian Ocean League (canon).""",
'South and Central Asia': """No British Raj: the East India Company's conquest of Bengal followed the Anglo-French world war that began in the Ohio country, and here that war never starts outside Europe. The Company stays in coastal factories and the Maratha confederacy and the Mughal successor courts keep the interior, federating in the 1900s as India, the anchor of the Indian Ocean League (canon "India"). Without British wars the Sikh state of Ranjit Singh keeps the Punjab and Kashmir, the Durrani kingdom keeps the Pashtun and Baloch hills (no Durand Line), the Gorkha kingdom keeps Kumaon, Garhwal and Sikkim, and Burma keeps Assam and Manipur; there is no 1947 partition. In Central Asia, Russia's 1917 collapse frees the steppe and the oases as two attested autonomies of 1917, Alash and Turkestan, instead of five Soviet republics.""",
'East and South-East Asia': """With no British India there is no opium trade at scale, so no Opium Wars and none of the treaties that came with them: no Hong Kong cession, no loss of the Amur and Ussuri lands to Russia (1858-60). American ginseng, the Confederacy's export since the 1700s, and tea make Canton rich; the Qing give way in the 1910s to a republic proclaimed there, the Southern Sea Republic of canon (about 1.3 billion, largest economy and fleet), which keeps Taiwan and Manchuria but not Tibet (independent since 1913), East Turkestan (whose 1930s-40s republics held) or Mongolia (with Tuva). With no American squadron in 1853 Japan is opened later by others and modernises without an empire, so Korea is never annexed or divided and Ryukyu stays a kingdom. In the south-east the French (stronger here) hold Indochina and the Dutch the Indies, but Britain's India-driven holdings never appear: no Straits Settlements (Singapore is Johor's harbour inside Malaya), no Brooke Raj (Brunei keeps Sarawak), and the Sulu sultanate keeps north Borneo. The Philippines win their 1896-98 revolution without an American war, and Dutch New Guinea becomes West Papua instead of passing to Indonesia.""",
'Africa': """The Atlantic slave trade still happens, but the British share is smaller: the English American plantations are a tidewater and lowcountry strip with no cotton South, so far fewer captives are carried to North America. The Scramble of the 1880s is still a European affair, but with a different cast: France, not Britain, takes the Suez route (Egypt, 1882) and the upper Nile, and the whole Hausaland round Sokoto; Germany, undefeated in 1918, keeps its colonies whole until independence and, with no Uganda railway to guard the Nile for India, gets Kenya and Uganda in 1890; Britain keeps the Cape for its China and factory trade but never fights the 1899 war that united South Africa. So decolonisation produces different units: Egypt and Sudan as one Nile state; the Mali Federation of 1959 (attested) holding; Sokoto and the Niger Coast instead of Nigeria; Togo with the Volta lands; Kamerun whole; the East African Federation; the Central African Federation; the Cape, Natal, the Transvaal and the Free State; one Somalia. Ethiopia, Morocco, Lesotho and the Swazi kingdom are long-lived states. Names change only where the change was tied to our Cold War or to a rename after a regime in our world (Swaziland, not Eswatini; Congo, never Zaire).""",
'Oceania and Antarctica': """New England's break closes the American outlet for convicts, so Britain settles Australia in 1788 as in our world, and New Zealand by treaty in 1840; both are larger because the emigrants who had no American frontier came here. Germany, undefeated in 1918, keeps German New Guinea, Samoa and Micronesia (which here includes Guam, sold by Spain with the rest in 1899) until independence: so New Guinea and Papua are two states, Samoa is whole, and Micronesia is one federation. The Hawaiian Kingdom is never overthrown. Antarctica is a science reserve.""",
}


def para(s):
    c = s['capital']
    cp = c.get('pop_m') if c else None
    cap = (f"{c['name']} ({cp:g} M)" if cp >= 0.1 else f"{c['name']} ({cp * 1000:g} k)") if c else 'no capital'
    bits = [f"**{s['name']}**" + (f" ({s['name_local']})" if s.get('name_local') else ''),
            f"*{s['kind']}, {s['tag']}*. Capital {cap}; {s['population_m']:g} M; {s['government']}."]
    if s['relation'] != 'neutral' or s.get('trade_share_pct'):
        bits.append(f"To the Confederacy: {s['relation']}" + (f", {s['trade_share_pct']} % of its trade." if s.get('trade_share_pct') else '.'))
    bits.append(s['note'])
    return ' '.join(bits)


out = []
out.append(f"""# The Longhouse Confederacy universe: world gazetteer, 2035

Keeper of the Haudenosaunee world, 31 Oct 2026. Machine version: `canon/haudenosaunee/world_states.json` ({len(S)} states and regions, every inhabited land area assigned; validated by `maps/src/validate_world_states.py`, 0 errors). Capital plan: `canon/haudenosaunee/city_plan.json`. Spec: `docs/16-world-gazetteer-spec.md`. Build scripts: `work/gazetteer_haud/`.

Tags: **A** attested (the state exists in our world in this form, with a reason it was not changed), **AD** adapted (a real people, state or plan in changed form), **I** invented. Canon wins over this file: `docs/canon/haudenosaunee.md`, `canon/haudenosaunee/geopolitics.md`, `factbook.md`, `docs/canon/haudenosaunee-timeline.md`. Other Four Suns worlds do not exist here.

**World population 2035: {d['world_population_m']:,.0f} M** (our world about 8,800 M). Lower mainly because North America north of Mexico holds about {sum(by[i]['population_m'] for i in ids[:ids.index('mexico')]):,.0f} M instead of about 410 M, and the Southern Sea Republic about 1,300 M (canon); higher than ours in the River Plate, Brazil, Chile and Australia, which took the 1800s emigrants. The Confederacy counts {d['groupings']['confederacy_ten_million']['population_m']:g} M (core 7.6 M with Onguiaahra, adopted and allied nations 1.1 M, Tkaronto 1.3 M), canon "about ten million".

## The order of 2035 (canon)
Three poles and no superpower: the **Southern Sea Republic** (China-successor; trade, manufacturing, the largest economy and fleet), the **Atlantic Concord** (a loose union of the European states, with New England and Québec as associates; finance, shipping, standards) and the **Indian Ocean League** (India, the Gulf, East Africa, Indonesia; energy and population). The Confederacy calls it "many canoes, no captain" and signs no pole's pact. New England has the largest army in the Americas, Québec the best navy on the river, the Southern Sea the most ships; the Confederacy has the keys (the Eastern Door, the carrying places, the Niagara).

## The chain from 1633, in one paragraph
The epidemics of the 1600s never come and the colonies stay coastal. So: no Beaver Wars and no dispersal of the Great Lakes nations; a fur trade run through Confederacy doors; ginseng to Canton from the 1700s; no war in the Ohio country in 1754, so no British conquest of Québec and no British windfall in 1763; New England leaves the crown in the later 1700s but there is never a continental United States. Britain stays a trading power and never conquers India; without the Raj there is no opium trade at scale, so no Opium Wars, and Canton's merchants, not Britain's, set the course of the Chinese republic. Without the United States the Great War of 1914-18 ends in a negotiated peace, the Habsburg and Ottoman states federate instead of breaking, Japan is opened late and builds no empire, and decolonisation in Asia and Africa follows different colonial maps. Where a border of ours predates 1633 or grew from causes the divergence never touched, it stays, and the reason is given.
""")
for title, a, b in SECTIONS:
    i0 = ids.index(a)
    i1 = ids.index(b) if b else len(ids)
    out.append(f"\n## {title}\n\n*Butterfly logic.* {BUTTERFLY[title]}\n")
    for s in S[i0:i1]:
        out.append('- ' + para(s))
out.append('\n## Alliances\n')
for a in d['alliances']:
    m = ', '.join(by[x]['name'] for x in a['members'])
    asc = (' Associates: ' + ', '.join(by[x]['name'] for x in a.get('associates', [])) + '.') if a.get('associates') else ''
    out.append(f"- **{a['name']}** ({a['kind']}). {a.get('note', '')} Members: {m}.{asc}")
out.append('\n## Trade routes\n')
for r in d['trade_routes']:
    fr = by[r['from']]['name'] if isinstance(r['from'], str) else f"{r['from']}"
    to = by[r['to']]['name'] if isinstance(r['to'], str) else f"{r['to']}"
    out.append(f"- **{r['name']}**: {fr} to {to}; {', '.join(r['goods'])}; volume {r['volume']}." + (f" {r['note']}" if r.get('note') else ''))
out.append('\n## Flashpoints, 2035\n')
for f in d['flashpoints']:
    out.append(f"- **{f['name']}**: {f['note']}")
out.append('\n## Military postures\n')
for m in d['military']:
    out.append(f"- **{by[m['state']]['name']}**: {m['posture']} Bases: {', '.join(b['name'] for b in m['bases'])}.")
inv = [s['name'] for s in S if s['tag'] == 'I']
out.append(f"""
## Keeper rulings made for this gazetteer (31 Oct 2026; logged in docs/02-decisions-log.md)
1. **Every land area is named.** The 25 Oct line "other Indigenous powers are not on the map by name" is superseded by Laurent's full-world map: the interior nations are named with attested English names; the Confederacy still treats them as "relatives from far away" (relation neutral, no treaties) except where canon gives a treaty.
2. **Adopted and allied nations** are mapped as their own hatched territory, widened to the factbook's ~84,000 km2 (north shore to the Ottawa River, upper Susquehanna to the West Branch, upper Ohio to the Monongahela); they keep their own councils and are counted in the ten million. The upper-Susquehanna strip is taken from the Susquehannock map polygon.
3. **Onguiaahra** (0.5 M) stands on the Neutral bank of the Niagara as a Confederacy treaty-port enclave (about 170 km2 of the gorge from above the falls to the escarpment, with the intakes, the data halls, the carrying-place fort and the marine railway), held by the carrying-place treaty and counted with the Confederacy; the Neutral keep the bank round it (ruling 1 Nov 2026; before, the city sat on Neutral land in the data). **Tkaronto** (1.3 M) is its own joint entry, counted in the ten million.
4. **The "Council fire house"** of the geopolitics protocol and the **Grand Council hall** are one building, on the council ground outside the grove. **"Onondaga station"** in the geopolitics prose is the corridor platforms at Lake End.
5. **Carolina** is a separate English-speaking coastal republic (the 1711-13 Tuscarora War is canon, so Carolina existed); the Tuscarora claim to the Neuse and Roanoke lowlands is a live grievance.
6. **The Hudson Bay posts** (York, Moose) are Québec's, held under Cree and Anishinaabe law, as points, not territory. Cushnoc, Esopus and Susquehanna Flats are New England's trading posts at the contact line. In the data every post is listed where it stands, under the nation whose land it is, with `held_by` naming the state that keeps it (York and Moose under the Cree, Cushnoc under the Abenaki, Esopus under the Mahican, Susquehanna Flats under the Susquehannock; ruling 1 Nov 2026). Bases on another state's land name their `host` (the Tkaronto carrying-place fort, the Allegheny joint post, Simon's Town).
7. **Southern Sea Republic**: capital Canton; it keeps Taiwan, Hong Kong, Manchuria and the Amur lands; Tibet, East Turkestan and Mongolia are separate. Canon "~1.3 billion" kept.
8. **Atlantic Concord** members: the European states except Russia, Switzerland and the microstates; New England and Québec associates (canon). **Indian Ocean League** members as listed above (canon core: India, Gulf, East Africa, Indonesia).
9. New England's and Québec's independence dates stay open (timeline ruling 8).
10. **Seats for the five entries that had none** (ruling 1 Nov 2026): the adopted and allied nations' joint council sits at Logstown on the upper Ohio (the attested multi-nation town of the 1740s under a Confederacy speaker); the Whittlesey council town at the Cuyahoga mouth (English production name; the people's own name stays with consultants); the Yup'ik and Unangan joint council at Mamterilleq on the Kuskokwim; the California league's seasonal council at the Delta council ground; the Northwest Coast league house at the Fraser mouth. Every capital now carries a 2035 population (work/gazetteer_haud/capital_pops.py); council towns and council grounds are small seats, not metropolises.
11. **Trade shares**: the factbook's "others 9 %" is split Anishinaabe 2, Neutral, Susquehannock, Lenape, Mahican, India (tea), Germany (machines) and Brazil (coffee) 1 each, so the shares in world_states.json sum to 100 (ruling 1 Nov 2026).

## Everything invented here
- Invented states and regions (tag I): {', '.join(inv)}.
- Every 2035 Indigenous state in North America as a polity, its borders, population, capital choice and government line (the peoples are attested; the states are adapted).
- The Old World outcomes listed in the butterfly sections: the negotiated peace of 1918 and its borders; the Danubian Federation; the Ottoman federation and its 1940s separations; Greater Syria; Oman and Zanzibar's Kenya coast; Najd and Hejaz, Punjab, the Durrani borders, Greater Nepal, Burma with Assam; Alash and Turkestan; the Southern Sea Republic's borders and the Canton republic; Tibet, East Turkestan, Mongolia with Tuva; united Korea; Ryukyu; Malaya with Singapore, Brunei with Sarawak, Sulu with north Borneo; West Papua; Egypt and Sudan; the Mali Federation; Sokoto; Niger Coast; Togo with Volta; Kamerun; the East African and Central African Federations; Cape, Natal, Transvaal, Free State; one Somalia; the River Plate union with Uruguay and the Falklands; the West Indies Federation; Belize in Guatemala; Panama in Colombia and the 1923 French canal; Puerto Rico in Spain; the Danish West Indies; German New Guinea, Samoa and Micronesia with Guam; New Guinea and Papua as two states; the Hawaiian Kingdom; Ireland whole.
- All 2035 populations outside canon (canon fixes the Confederacy, its cities, New England, Québec, the Wendat, the Anishinaabe and the Southern Sea Republic), all capitals marked as production names, all government lines outside canon.
- The alliances Southern Sea partners, Pacific Rim compact, Mississippi river compact; the Wabanaki Confederacy's survival (the alliance itself is attested).
- All trade routes except the Atlantic and China routes already on the canon map, all flashpoints after the eight canon crises, all military postures except the Confederacy's, New England's and Québec's canon lines.
- In the city plan: district rings, the 14 corridor station names other than Lake End and Western Rows, tram stop names, the lookout's site, the grove's site, the north line's city stops (listed in city_plan.json "invented").
""")
p = os.path.join(ROOT, 'canon/haudenosaunee/world_gazetteer.md')
open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('wrote', p, sum(len(x) for x in out), 'chars')
