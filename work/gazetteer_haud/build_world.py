"""Build canon/haudenosaunee/world_states.json (Haudenosaunee universe, 2035). Keeper build script, 31 Oct 2026.

North America north of Mexico comes from na_partition.py (clip geometry); everything else is Natural Earth units.
Run from maps/src:  python ../../work/gazetteer_haud/build_world.py
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
import shapely
from shapely.geometry import mapping
from shapely.ops import unary_union
import na_partition as P
from shapely.geometry import Polygon
from capital_pops import CAP_POP

# Onguiaahra treaty-port enclave (ruling 1 Nov 2026): the Niagara gorge from above the falls to the escarpment, both
# banks, with the intakes, the data halls, the carrying-place fort and the marine railway; Confederacy land by the
# carrying-place treaty inside the Neutral bank. About 170 km2 of land.
ONGUIAAHRA = Polygon([(-79.14, 43.05), (-79.10, 43.035), (-79.00, 43.045), (-78.98, 43.09), (-78.99, 43.17),
                      (-79.05, 43.19), (-79.12, 43.17), (-79.15, 43.11), (-79.14, 43.05)])

# the Confederacy's 'others 9 %' (factbook partner row) split by the keeper, 1 Nov 2026
TRADE_OTHERS = {'anishinaabe': 2, 'neutral': 1, 'susquehannock': 1, 'lenape': 1, 'mahican': 1, 'india': 1,
                'germany': 1, 'brazil': 1}

ADM1 = json.load(open(os.path.join(ROOT, 'maps/data/ne_10m_admin_1_states_provinces.geojson')))['features']
NI = sorted(f['properties']['adm1_code'] for f in ADM1
            if f['properties']['adm0_a3'] == 'GBR' and f['properties'].get('region') == 'Northern Ireland')

STATES = []


def st(id, name, kind, cap, pop, gov, rel, tag, note, adm0=(), adm1=(), minus=(), cities=(), alli=(), trade=None,
       name_local=None, clip=None):
    STATES.append(dict(
        id=id, name=name, name_local=name_local, kind=kind,
        units=dict(adm0=list(adm0), adm1=list(adm1), minus_adm1=list(minus)),
        clip=clip,
        capital=(dict(name=cap[0], lon=cap[1], lat=cap[2]) if cap else None),
        other_cities=[dict(name=c[0], lon=c[1], lat=c[2], pop_m=c[3],
                           **({'post': True, 'held_by': c[4]} if len(c) > 4 and c[4] else {}))
                      for c in cities],
        population_m=pop, government=gov, relation=rel, trade_share_pct=trade, alliances=list(alli), note=note, tag=tag))


CONF = ['covenant_chain', 'montreal_peace', 'consultation_covenant', 'dish_with_one_spoon', 'brightened_path',
        'treaty_zone_council', 'march_renewals', 'ginseng_contract']

# =================================================================== NORTH AMERICA (clip states; geometry from na_partition)
NAm = [
 ('haudenosaunee', 'Haudenosaunee Confederacy', 'focus', ('Onondaga', -76.15, 43.05), 7.6,
  'Grand Council of fifty titles under the Great Law: consensus across the fire, clan mothers choose and remove the chiefs; no head of state, no tax on persons',
  'self', 'AD',
  'The six nations (Mohawk, Oneida, Onondaga, Cayuga, Seneca; Tuscarora provisional since 1722) on the Mohawk-to-Niagara core. The 1600s epidemics never came, so the Confederacy kept the inland trade and holds the doors: the Eastern Door, the two carrying places and the Niagara. Onguiaahra, the treaty city on the Niagara, is a Confederacy enclave on the Neutral bank, held by the carrying-place treaty, and is counted here; with the adopted nations and Tkaronto the Confederacy counts 10.0 M.',
  [('Skahnéhtati (Eastern Door)', -73.94, 42.81, 0.7), ('Onguiaahra (treaty port)', -79.07, 43.08, 0.5),
   ('Ganondagan (Western Door)', -77.413, 42.961, 0.45)], CONF, None, 'Haudenosaunee'),
 ('haud_adopted', 'Adopted and allied nations', 'confederacy', ('Logstown (Ohio council town)', -80.2, 40.6), 1.1,
  'own nation councils; joined to the Confederacy by adoption and treaty and heard at the fire through their sponsoring nations; their joint council meets at Logstown, the multi-nation town of the upper Ohio (attested 1740s)',
  'self', 'I',
  'Towns joined by adoption and treaty on the north shore of Lake Ontario, the upper Susquehanna and the upper Ohio; they keep their own names and councils and are counted in the ten million. Their joint council sits at Logstown on the Ohio, the town where Seneca, Shawnee and Lenape lived under a Confederacy speaker in the 1740s. Hatched on the maps; widened on 31 Oct 2026 to the factbook\'s ~84,000 km2.',
  [], ['dish_with_one_spoon'], None, None),
 ('tkaronto', 'Tkaronto (shared treaty port)', 'confederacy', ('Tkaronto', -79.38, 43.65), 1.3,
  'joint port council: the Mohawk treaty-port warden (named by Mohawk clan mothers, seven-year term) with Wendat and Anishinaabe benches',
  'self', 'I',
  'The Carrying Place on the north shore of Lake Ontario, held jointly by the Confederacy, the Wendat and the Anishinaabe; one of the two places where foreigners may trade and reside, and the scene of the July Two Row renewal. Counted in the Confederacy\'s ten million.',
  [], ['dish_with_one_spoon', 'brightened_path'], None, None),
 ('treaty_zone', 'Treaty Zone (upper Allegheny)', 'stateless region', ('Allegheny joint post', -79.05, 41.85), 0.25,
  'joint council of four benches round one fire: the Confederacy, the Erie, the Susquehannock and the people archaeologists call Whittlesey',
  'partner', 'I',
  'The 2035 joint territory on the upper Allegheny; its people stay citizens of their own nations. The 2034 pipeline clash was mediated here and the joint post has no gate.',
  [], ['treaty_zone_council'], None, None),
 ('shared_hunting_ground', 'Shared hunting ground', 'stateless region', None, 0.02,
  'Dish-with-One-Spoon commons of the Seneca, Wenro, Neutral and Erie; no resident government',
  'partner', 'I',
  'Forest between the Genesee and the Niagara kept unsettled under the Dish with One Spoon: hunting, sugar and fishing camps only.',
  [], [], None, None),
 ('neutral', 'Neutral Confederacy', 'confederacy', ('Grand River council town', -80.1, 43.2), 3.2,
  'confederacy of town councils', 'partner', 'I',
  'The Neutral (Wendat exonym Attawandaron), broken in 1651 in our world, hold the land from the Niagara to the Detroit River and the east bank of the Niagara round Onguiaahra, the treaty-port enclave the Confederacy governs by the carrying-place treaty (its 0.5 M are counted with the Confederacy).',
  [], [], None, None),
 ('wenro', 'Wenro', 'state', ('Wenro council town', -78.4, 43.12), 0.45, 'nation council', 'partner', 'I',
  'The Wenro, who fled to the Wendat in 1639 in our world, stay between the Seneca and the Niagara; close kin of both neighbours.',
  [], [], None, None),
 ('erie', 'Erie', 'state', ('Erie lakeshore town', -79.75, 42.2), 0.9, 'nation council', 'partner', 'I',
  'The south-shore nation destroyed in 1654 in our world keeps a lakeshore band from the Buffalo mouth to Presque Isle and a bench in the Treaty Zone.',
  [], ['treaty_zone_council'], None, None),
 ('whittlesey', 'Whittlesey peoples (uncertain)', 'state', ('Cuyahoga River council town', -81.68, 41.45), 0.7,
  'own councils (self-name, dress and language deliberately not invented; left to consultants)', 'partner', 'I',
  'The south-shore peoples archaeologists call Whittlesey; that name is a production label and is never on screen. A bench in the Treaty Zone joint council. Their council town at the Cuyahoga mouth carries an English production name; its own name is left to consultants.',
  [], ['treaty_zone_council'], None, None),
 ('susquehannock', 'Susquehannock', 'state', ('Conestoga', -76.37, 39.97), 2.2, 'nation council', 'partner', 'I',
  'Broken in the 1670s in our world, they hold the lower Susquehanna from the Chesapeake head to the adopted towns of the upper valley, with a bench in the Treaty Zone. Susquehanna Flats at the river mouth is New England\'s trading post in their country.',
  [('Susquehanna Flats (trading post)', -76.07, 39.55, 0.05, 'new_england')], ['treaty_zone_council'], None, None),
 ('lenape', 'Lenape', 'state', ('Shackamaxon', -75.13, 39.97), 3.4, 'nation council of the three phratries', 'partner', 'I',
  'The Delaware valley; the ocean coast went to the English strip, and the 2035 land-return talks with New England are witnessed by the Confederacy.',
  [], [], None, None),
 ('mahican', 'Mahican', 'state', ('Schodack', -73.73, 42.53), 1.3, 'nation council', 'partner', 'I',
  'The Hudson valley from the Mohawk mouth to the Highlands. Fort Orange was given up in 1661 and its trade moved to the Eastern Door, so there is no Albany; Esopus is a coastal-state post in their country. Renewals with the Confederacy each March.',
  [('Esopus (trading post)', -74.02, 41.93, 0.02, 'new_england')], ['march_renewals'], None, None),
 ('abenaki', 'Abenaki', 'state', ('Missisquoi', -73.1, 44.92), 1.6, 'nation council', 'partner', 'I',
  'The northern Appalachians from Lake Champlain to the Kennebec, with the coast north of the English strip; renewals with the Confederacy each March at the sap run, and a member of the Wabanaki Confederacy. Cushnoc on the Kennebec is New England\'s trading post in its country.',
  [('Cushnoc (trading post)', -69.78, 44.31, 0.05, 'new_england')], ['march_renewals', 'wabanaki_confederacy'], None, None),
 ('wabanaki', 'Wabanaki nations (Penobscot, Passamaquoddy, Wolastoqiyik)', 'confederacy',
  ('Penobscot River council town', -68.66, 44.94), 0.9, 'council of three nations', 'neutral', 'AD',
  'From the Kennebec to the Saint John valley. With the Abenaki and the Mi\'kmaq they keep the Wabanaki Confederacy (attested from the 1680s), which here outlived the colonial wars.',
  [], ['wabanaki_confederacy'], None, None),
 ('mikmaq', "Mi'kma'ki (Mi'kmaq)", 'state', ('Mniku', -60.79, 45.67), 1.3, 'Mi\'kmaq Grand Council', 'neutral', 'AD',
  'Nova Scotia, Prince Edward Island and eastern New Brunswick; the Acadian French fishing towns of the 1600s survive as coastal treaty towns inside it.',
  [], ['wabanaki_confederacy'], None, None),
 ('newfoundland', 'Newfoundland', 'state', ("St. John's", -52.71, 47.56), 0.55,
  'parliamentary republic (English-speaking fishery state)', 'neutral', 'AD',
  'The English and French fishing coasts of the 1600s became a small fishery state; the Beothuk, never pushed off the coast by a settler frontier, govern the interior.',
  [], [], None, None),
 ('innu', 'Innu (Nitassinan)', 'state', ('Moisie River council town', -66.2, 50.25), 0.3, 'nation council', 'neutral', 'AD',
  'Innu country from the Saguenay to Labrador; Tadoussac, the old Innu trading place, is a Québec post at its edge.',
  [], [], None, None),
 ('inuit_nunangat', 'Inuit Nunangat', 'stateless region', None, 0.25,
  'Inuit regional councils from the Alaskan north slope to Nunatsiavut; no central government', 'neutral', 'AD',
  'The Arctic coasts and islands; Inuit trade with the Québec posts and with whalers, but no colony ever reached them.',
  [], [], None, None),
 ('cree', 'Cree nations', 'confederacy', ('Waskaganish', -78.75, 51.48), 2.2,
  'confederacy of Eeyou, Mushkegowuk, Woodland Cree and Atikamekw councils', 'partner', 'AD',
  'The boreal country round James Bay and Hudson Bay to the Rockies. Cree law governs Québec\'s two fur doors (York and Moose posts, listed here where they stand and held by Québec), and with the Anishinaabe the Cree vetoed the 2035 deep-port plan.',
  [('York Post', -92.43, 57.0, 0.005, 'quebec'), ('Moose Post', -80.6, 51.27, 0.005, 'quebec')], [], None, None),
 ('dene', 'Dene nations (Denendeh)', 'confederacy', ('Great Slave Lake council ground', -117.0, 61.2), 0.9,
  'confederacy of Athabaskan nations', 'neutral', 'AD',
  'Interior Alaska, the Yukon, the Mackenzie and the northern Rockies. No Russian or British post was built (canon: none on the Pacific coast), so there is no Alaska-Yukon line.',
  [], [], None, None),
 ('yupik_unangan', "Yup'ik and Unangan nations", 'confederacy', ('Kuskokwim council ground (Mamterilleq)', -161.76, 60.79), 0.35,
  'regional councils; the joint council meets at Mamterilleq on the Kuskokwim', 'neutral', 'AD',
  'South-western Alaska, Kodiak and the Aleutians; with no Russian America the Unangan were never forced into the sea-otter hunt. Mamterilleq, the Yup\'ik fish-camp town where our Bethel stands, hosts the joint council.',
  [], [], None, None),
 ('iron_confederacy', 'Iron Confederacy (Nehiyaw-Pwat)', 'confederacy', ('The Forks', -97.13, 49.89), 3.0,
  'alliance council of Plains Cree, Assiniboine and Saulteaux', 'neutral', 'AD',
  'The attested 1700s alliance holds the parkland and northern plains from the Red River to the Rockies foothills; there is no 49th parallel.',
  [], [], None, None),
 ('blackfoot', 'Blackfoot Confederacy (Niitsitapi)', 'confederacy', ('Bow River council ground', -114.07, 51.05), 1.4,
  'council of Siksika, Kainai and Piikani', 'neutral', 'AD',
  'The plains under the Rockies from the Bow to the Missouri.', [], [], None, None),
 ('crow', 'Apsáalooke (Crow)', 'state', ('Bighorn valley council ground', -107.9, 45.3), 0.9, 'nation council', 'neutral', 'AD',
  'The Yellowstone and Bighorn basins.', [], [], None, None),
 ('oceti_sakowin', 'Oceti Sakowin (Seven Council Fires)', 'confederacy', ('Bdote', -93.2, 44.87), 4.5,
  'the Seven Council Fires of the Dakota, Nakota and Lakota', 'neutral', 'AD',
  'From the Minnesota River to the Powder. With no Ojibwe push west in the 1700s the Dakota keep their Minnesota homeland; the Mandan, Hidatsa and Arikara towns of the Missouri sit inside as allied nations.',
  [], [], None, None),
 ('ho_chunk', 'Ho-Chunk and allied nations', 'confederacy', ('Teejop', -89.4, 43.07), 4.5,
  'council of the Ho-Chunk with Menominee, Ioway, Meskwaki and Sauk towns', 'neutral', 'AD',
  'Between Lake Michigan and the Missouri.', [], [], None, None),
 ('illinois', 'Illinois Confederacy', 'confederacy', ('Cahokia', -90.06, 38.65), 6.5, 'confederacy of Inoka towns', 'neutral', 'AD',
  'The Illinois towns from the Illinois River to the Ohio, round the old Mississippian city of Cahokia; never broken by the Iroquois wars of the 1680s, which here did not happen.',
  [], ['mississippi_compact'], None, None),
 ('miami', 'Miami', 'state', ('Kekionga', -85.14, 41.08), 5.5, 'nation council of Miami and Wea towns', 'neutral', 'AD',
  'Between the Wabash and the Erie lakeshore.', [], [], None, None),
 ('shawnee', 'Shawnee', 'state', ('Chillicothe', -82.98, 39.33), 6.8, 'council of the five Shawnee divisions', 'neutral', 'AD',
  'The Ohio valley below the adopted towns, the old Fort Ancient country, and Kentucky, which here is farmland, not a war road.',
  [], [], None, None),
 ('cherokee', 'Cherokee', 'state', ('Chota', -84.13, 35.53), 7.0, 'nation council of the mother towns', 'neutral', 'AD',
  'The southern Appalachians and the Tennessee valley; no removal, no Trail of Tears. Chota is the old mother town.',
  [], [], None, None),
 ('catawba', 'Catawba and Piedmont nations', 'confederacy', ('Catawba River towns', -80.9, 34.93), 5.5,
  'council of the Catawba with the Monacan, Saponi and Tutelo', 'neutral', 'AD',
  'The piedmont between the fall line and the Blue Ridge, from the Potomac to the Savannah.', [], [], None, None),
 ('carolina', 'Carolina', 'state', ('Charleston', -79.93, 32.78), 9.0,
  'republic (English-speaking coastal state)', 'neutral', 'AD',
  'The English Carolina colony (1663) stayed on the coastal plain below the fall line and left the crown with New England but stayed a separate state. The Tuscarora were driven out in 1713, and their claim to the Neuse and Roanoke lowlands is the Confederacy\'s one open grievance with a coastal state.',
  [('New Bern', -77.04, 35.11, 0.4)], [], None, None),
 ('florida', 'Florida', 'state', ('San Agustín', -81.31, 29.9), 11.0, 'republic (Spanish-speaking)', 'neutral', 'AD',
  'Spanish Florida (1565) with its Apalachee and Timucua mission towns, which here were not emptied by 1600s epidemics or English slave raids; independent in the 1820s with Spanish America.',
  [('Pensacola', -87.22, 30.42, 0.6)], [], None, None),
 ('muscogee', 'Muscogee Confederacy', 'confederacy', ('Tuckabatchee', -85.77, 32.53), 8.5,
  'confederacy of the Upper and Lower towns', 'neutral', 'AD',
  'From the Savannah to the Tombigbee, with the Georgia coast.', [], [], None, None),
 ('choctaw', 'Choctaw', 'state', ('Nanih Waiya', -89.05, 32.96), 3.6, 'council of the three districts', 'neutral', 'AD',
  'Between the Tombigbee and the Pearl; the council ground stands beside the mother mound.', [], [], None, None),
 ('chickasaw', 'Chickasaw', 'state', ('Long Town', -88.75, 34.25), 1.6, 'nation council', 'neutral', 'AD',
  'Small and famously independent, from the Tennessee River to the Mississippi bluffs at the Memphis site.',
  [], ['mississippi_compact'], None, None),
 ('natchez', 'Natchez and the lower river nations', 'confederacy', ('Grand Village of the Natchez', -91.38, 31.54), 3.0,
  'paramount chiefdom of the Great Sun with Tunica, Houma and Chitimacha towns', 'neutral', 'AD',
  'The last Mississippian paramount chiefdom, destroyed by the French in 1729-31 in our world, survives because no French Louisiana was founded; it holds the river mouth and its tolls.',
  [], ['mississippi_compact'], None, None),
 ('caddo', 'Caddo Confederacy', 'confederacy', ('Nacogdoches', -94.65, 31.6), 6.0,
  'confederacy of Hasinai and Kadohadacho towns', 'neutral', 'AD',
  'From the Red River to the Trinity and the Gulf; no Spanish Texas was founded because no French Louisiana provoked it.',
  [], [], None, None),
 ('osage', 'Osage', 'state', ('Osage River council town', -93.8, 38.0), 4.8, 'nation council', 'neutral', 'AD',
  'The Ozarks and the lower Missouri, the strongest river power of the 1700s as in our world, with Quapaw towns at the Arkansas mouth.',
  [], ['mississippi_compact'], None, None),
 ('wichita', 'Wichita Confederacy', 'confederacy', ('Etzanoa', -97.04, 37.06), 2.2, 'confederacy of grass-house towns', 'neutral', 'AD',
  'From the Great Bend of the Arkansas (Coronado\'s Quivira, 1541) to the Red River.', [], [], None, None),
 ('pawnee', 'Pawnee Confederacy', 'confederacy', ('Loup River towns', -98.4, 41.25), 3.2,
  'council of the four Pawnee bands with Omaha and Ponca towns', 'neutral', 'AD',
  'Earth-lodge towns on the Platte and the Loup and the high plains to the Front Range.', [], [], None, None),
 ('comancheria', 'Comanchería', 'confederacy', ('Yellow House council ground', -101.85, 33.58), 4.5,
  'council of Comanche divisions with the Kiowa', 'neutral', 'AD',
  'Horses loosed by the permanent Pueblo revolt carried the Comanche onto the southern plains as in our world; here no Texas or United States ever pushed back.',
  [], [], None, None),
 ('apache', 'Ndé (Apache) nations', 'confederacy', ('Gila headwaters council ground', -108.2, 33.2), 1.4,
  'council of Western, Chiricahua and Mescalero Apache', 'neutral', 'AD', 'Between the Pecos and the Salt River.',
  [], [], None, None),
 ('oodham', "O'odham and the Colorado River nations", 'confederacy', ('Gila River villages', -111.8, 33.07), 2.0,
  'council of Akimel and Tohono O\'odham with the Yuman nations', 'neutral', 'AD',
  'Canal farming on the Gila and the Salt, and the lower Colorado.', [], [], None, None),
 ('pueblo_league', 'Pueblo League', 'confederacy', ('Ohkay Owingeh', -106.07, 36.05), 2.4,
  'league of self-governing towns', 'neutral', 'AD',
  'The 1680 revolt that expelled Spain was never reversed: the 1692 reconquest failed against Pueblos never thinned by the epidemics of the 1630s, and the revolt\'s alliance became a league of towns with Hopi and Zuni.',
  [], [], None, None),
 ('dine', 'Diné (Navajo)', 'state', ('Window Rock council chamber', -109.05, 35.68), 1.6, 'nation council', 'neutral', 'AD',
  'Dinétah between the four sacred mountains, never marched to Bosque Redondo.', [], [], None, None),
 ('great_basin', 'Great Basin nations (Shoshone, Paiute, Ute)', 'confederacy', ('Pyramid Lake', -119.55, 40.0), 2.2,
  'council of Shoshone, Paiute, Bannock, Goshute and Ute bands', 'neutral', 'AD',
  'From the Sierra Nevada to the Rockies, with the Utes on the Colorado plateau.', [], [], None, None),
 ('california', 'California nations', 'confederacy', ('Delta council ground', -121.7, 38.1), 11.0,
  'some eighty small nations with a seasonal league council, which meets at the Delta council ground', 'neutral', 'AD',
  'With no 1769 missions (canon: no Spanish outpost on the Pacific coast) and no gold rush, California\'s many small nations remain; acorn and salmon economies became orchard and fishery cooperatives. The league council meets each autumn at the Delta council ground, where the Miwok, Yokuts, Patwin and Ohlone lands meet at the Sacramento-San Joaquin delta.',
  [], ['pacific_rim'], None, None),
 ('plateau', 'Plateau nations', 'confederacy', ('Celilo Falls', -120.97, 45.65), 2.8,
  'council of Nimiipuu, Yakama, Syilx, Secwépemc, Ktunaxa and Salish nations', 'neutral', 'AD',
  'From the Cascades to the Rockies; Celilo Falls, the great salmon market of the Columbia, was never drowned by a dam.',
  [], [], None, None),
 ('northwest_coast', 'Northwest Coast nations', 'confederacy', ('Fraser mouth league house', -123.2, 49.23), 6.5,
  'league of house-group nations (Tlingit, Haida, Tsimshian, Kwakwaka\'wakw, Nuu-chah-nulth, Coast Salish, Chinook); the league house stands at the Fraser mouth',
  'neutral', 'AD',
  'Cedar towns from Yakutat to the Klamath; trans-Pacific trade with the Southern Sea Republic runs through the Salish Sea, and the league house and the Pacific port stand together at the Fraser mouth (Musqueam country).',
  [], ['pacific_rim'], None, None),
 ('new_england', 'New England', 'state', ('Boston', -71.06, 42.36), 30.0,
  'federal republic of the coastal states (independent from the English crown in the later 1700s; date open)', 'partner', 'I',
  'The English coast from the Merrimack mouth to the Chesapeake, including former New Netherland (1664); no frontier beyond the colonial contact line, where it keeps three trading posts in its neighbours\' country (Cushnoc on the Kennebec, Esopus on the Hudson, Susquehanna Flats; listed under those nations). Largest army in the Americas; 40 % of its grid imports cross Confederacy doors; Chain renewal due September 2035.',
  [('New York', -74.0, 40.71, 9.0), ('Chesapeake', -76.3, 36.9, 2.5)],
  ['covenant_chain', 'consultation_covenant', 'atlantic_concord'], 41, None),
 ('quebec', 'Québec', 'state', ('Québec', -71.21, 46.81), 9.0,
  'republic (French-speaking river state, independent from France; date open)', 'partner', 'AD',
  'The French St Lawrence strip from Montréal to the Gaspé, never conquered in 1759 because the Ohio war never began; best navy on the river, and the two Hudson Bay fur doors (York and Moose posts) held under Cree and Anishinaabe law: points, not territory, listed under the Cree nations where they stand.',
  [('Montréal', -73.57, 45.5, 3.4), ('Trois-Rivières', -72.54, 46.34, 0.4), ('Tadoussac (post)', -69.72, 48.15, 0.02, 'quebec')],
  ['montreal_peace', 'consultation_covenant', 'atlantic_concord'], 28, None),
 ('wendat', 'Wendat Confederacy', 'confederacy', ('Ossossané', -79.95, 44.6), 2.5, 'confederacy of four Wendat nations', 'partner', 'I',
  'Huronia between Georgian Bay and Lake Simcoe, never dispersed in 1649; a close relative and a rival on the northern fur line, sharing Tkaronto. Trade share given is for the Wendat and allied nations together.',
  [], ['dish_with_one_spoon', 'brightened_path'], 12, None),
 ('petun', 'Petun (Tionontati)', 'state', ('Blue Mountains council town', -80.35, 44.35), 0.35, 'nation council', 'partner', 'I',
  'The tobacco nation of the Blue Mountains, the Wendat\'s western neighbours.', [], [], None, None),
 ('anishinaabe', 'Anishinaabe Nations', 'confederacy', ('Bawating', -84.35, 46.5), 4.0,
  'Council of Three Fires (Ojibwe, Odawa, Potawatomi) with the Algonquin and Nipissing', 'partner', 'AD',
  'From the Ottawa valley to Lake of the Woods and lower Michigan; partners under the Dish with One Spoon (renewed each Harvest at Onondaga) and joint keepers of the Sault carrying place.',
  [], ['dish_with_one_spoon'], None, None),
]

for (i, nm, kind, cap, pop, gov, rel, tag, note, cities, alli, trade, nl) in NAm:
    st(i, nm, kind, cap, pop, gov, rel, tag, note, cities=cities, alli=alli, trade=trade, name_local=nl, clip='NA')

st('hawaii', 'Hawaii (Hawaiian Kingdom)', 'state', ('Honolulu', -157.86, 21.31), 1.6, 'constitutional monarchy', 'neutral', 'AD',
   'The kingdom united in 1810 was never overthrown (1893 in our world): there was no United States. A Pacific port between the Southern Sea Republic and the American coast.',
   adm1=['USA-3517'], alli=['pacific_rim'])
st('mexico', 'Mexico', 'state', ('Mexico City', -99.13, 19.43), 140, 'federal republic', 'neutral', 'AD',
   'New Spain\'s successor. Its northern edge is where Spanish settlement stopped against the Comanche and Apache (the Río Bravo and the Sonoran desert); it never held Texas or California, so it never lost them.',
   adm0=['MEX'], cities=[('Monterrey', -100.31, 25.67, 6.5), ('Guadalajara', -103.35, 20.67, 6.0)], alli=['pacific_rim'])

# =================================================================== LATIN AMERICA AND CARIBBEAN
LA = 'Spanish and Portuguese America was settled before 1633 and became independent along its colonial lines in the 1810s-20s'
st('guatemala', 'Guatemala', 'state', ('Guatemala City', -90.51, 14.63), 23, 'republic', 'neutral', 'AD',
   'Holds the old logwood coast of Belize: a Britain without Indian revenue gave up the Bay of Honduras settlements in the 1850s, as Guatemala claimed.', adm0=['GTM', 'BLZ'])
for i, nm, a, cap, pop in [('honduras', 'Honduras', 'HND', ('Tegucigalpa', -87.2, 14.07), 12),
                           ('el_salvador', 'El Salvador', 'SLV', ('San Salvador', -89.19, 13.69), 6.6),
                           ('nicaragua', 'Nicaragua', 'NIC', ('Managua', -86.25, 12.13), 7.6),
                           ('costa_rica', 'Costa Rica', 'CRI', ('San José', -84.09, 9.93), 5.4)]:
    st(i, nm, 'state', cap, pop, 'republic', 'neutral', 'A',
       'The Central American federation of 1823 broke up in 1838-41 on local quarrels, as in our world.', adm0=[a])
st('colombia', 'Colombia', 'state', ('Bogotá', -74.07, 4.71), 61, 'republic', 'neutral', 'AD',
   'Panama never seceded (the 1903 secession was American-backed); the isthmus canal, finished in 1923 by a French company with new mosquito control, is Colombian.',
   adm0=['COL', 'PAN'], cities=[('Panamá', -79.52, 8.98, 2.2)], alli=['pacific_rim'])
for i, nm, a, cap, pop in [('venezuela', 'Venezuela', ['VEN'], ('Caracas', -66.9, 10.48), 33),
                           ('ecuador', 'Ecuador', ['ECU'], ('Quito', -78.47, -0.18), 20),
                           ('peru', 'Peru', ['PER'], ('Lima', -77.04, -12.05), 37),
                           ('bolivia', 'Bolivia', ['BOL'], ('La Paz', -68.15, -16.5), 14),
                           ('paraguay', 'Paraguay', ['PRY'], ('Asunción', -57.58, -25.26), 8)]:
    st(i, nm, 'state', cap, pop, 'republic', 'neutral', 'A', LA + '.', adm0=a)
st('chile', 'Chile', 'state', ('Santiago', -70.65, -33.45), 23, 'republic', 'neutral', 'AD',
   LA + '; larger than ours because the 1800s European emigration that had no North American frontier went south.', adm0=['CHL'])
st('river_plate', 'United Provinces of the River Plate', 'federation', ('Buenos Aires', -58.38, -34.6), 62, 'federal republic', 'neutral', 'AD',
   'Uruguay was created in 1828 as a British-mediated buffer, and the Falklands were seized by Britain in 1833; a Britain without India did neither, so the Banda Oriental and the islands stayed in the River Plate union under its 1810s name. Larger than our Argentina: the emigrants who had no American frontier came here.',
   adm0=['ARG', 'URY', 'FLK'], cities=[('Montevideo', -56.16, -34.9, 2.0)])
st('brazil', 'Brazil', 'great power', ('Brasília', -47.88, -15.79), 240, 'federal republic', 'neutral', 'AD',
   'Portuguese America, as ours in its borders (settled before 1633); larger, because European emigration of the 1800s had no North American frontier to go to.',
   adm0=['BRA'], cities=[('São Paulo', -46.63, -23.55, 24), ('Rio de Janeiro', -43.2, -22.9, 14)])
st('guyana', 'Guyana', 'state', ('Georgetown', -58.16, 6.8), 0.85, 'republic', 'neutral', 'A',
   'The Dutch Essequibo colonies passed to Britain in 1814 as in our world.', adm0=['GUY'])
st('suriname', 'Suriname', 'state', ('Paramaribo', -55.2, 5.85), 0.7, 'republic', 'neutral', 'A',
   'Kept by the Dutch at Breda (1667) in exchange for New Netherland, which the canon keeps.', adm0=['SUR'])
st('cuba', 'Cuba', 'state', ('Havana', -82.37, 23.11), 10.7, 'republic', 'neutral', 'AD',
   'Won its 1895-98 war alone; no American occupation or base.', adm0=['CUB'])
st('haiti', 'Haiti', 'state', ('Port-au-Prince', -72.34, 18.54), 13.5, 'republic', 'neutral', 'A',
   'Saint-Domingue\'s 1791-1804 revolution, as in our world.', adm0=['HTI'])
st('dominican_rep', 'Dominican Republic', 'state', ('Santo Domingo', -69.93, 18.47), 12.3, 'republic', 'neutral', 'A',
   'Independent from Haiti in 1844, as ours.', adm0=['DOM'])
st('west_indies', 'West Indies Federation', 'federation', ('Port of Spain', -61.52, 10.65), 7.3, 'federal parliamentary state', 'neutral', 'AD',
   'The 1958 federation held: Jamaica\'s 1961 exit turned on the pull of the American market, and there was none.',
   adm0=['JAM', 'TTO', 'BRB', 'ATG', 'DMA', 'GRD', 'KNA', 'LCA', 'VCT', 'MSR'], cities=[('Kingston', -76.79, 17.97, 1.2)])
st('bahamas', 'Bahamas', 'state', ('Nassau', -77.35, 25.05), 0.45, 'parliamentary state', 'neutral', 'A',
   'English from 1648, independent outside the federation as in our world.', adm0=['BHS'])

# =================================================================== EUROPE
CON = ['atlantic_concord']
st('britain', 'Britain', 'great power', ('London', -0.13, 51.51), 69, 'constitutional monarchy', 'partner', 'AD',
   'England\'s America stayed a coastal strip that broke away in the later 1700s, and with no war in the Ohio country there was no 1763 windfall: Britain stayed a sea and finance power with island colonies and Asian factories, never the ruler of India. Without Indian revenue it lost Ireland whole in the 1880s.',
   adm0=['GBR', 'IMN', 'GGY', 'JEY', 'BMU', 'SGS', 'SHN', 'PCN', 'IOT', 'AIA', 'VGB', 'CYM', 'TCA'], minus=NI,
   cities=[('Manchester', -2.24, 53.48, 2.9), ('Glasgow', -4.25, 55.86, 1.7)], alli=CON)
st('ireland', 'Ireland', 'state', ('Dublin', -6.26, 53.35), 7.4, 'parliamentary republic', 'neutral', 'AD',
   'Home Rule came in the 1880s from a Britain stretched without Indian revenue, before Ulster resistance hardened, so the island stayed whole; a republic since 1921.',
   adm0=['IRL'], adm1=NI, cities=[('Belfast', -5.93, 54.6, 0.7)], alli=CON)
st('france', 'France', 'great power', ('Paris', 2.35, 48.86), 64, 'republic', 'partner', 'AD',
   'Kept Québec until it became independent, lost no American war in 1763, and took Egypt and the Sahel instead of Britain; the strongest Concord state on the Mediterranean. Alsace and Moselle stayed German after the negotiated peace of 1918.',
   adm0=['FRA', 'SPM', 'BLM', 'MAF', 'NCL', 'PYF', 'WLF', 'ATF'], minus=['FRA-5273', 'FRA-5296', 'FRA-5328'],
   cities=[('Marseille', 5.37, 43.3, 1.9), ('Lyon', 4.84, 45.76, 2.4)], alli=CON)
st('dutch_league', 'Dutch League', 'confederacy', ('Amsterdam', 4.9, 52.37), 18, 'league of provinces under the States General', 'partner', 'AD',
   'Lost New Netherland in 1664 (canon) but kept Suriname, the Cape trade and the Indies into the 1940s; the provinces remain a league with a weak centre (canon "Dutch league").',
   adm0=['NLD', 'ABW', 'CUW', 'SXM'], cities=[('Rotterdam', 4.48, 51.92, 1.2)], alli=CON)
st('belgium', 'Belgium', 'state', ('Brussels', 4.35, 50.85), 12, 'constitutional monarchy', 'neutral', 'A',
   'The Southern Netherlands\' European path (Habsburg, French, Dutch, independent 1830) was untouched by the divergence.', adm0=['BEL'], alli=CON)
st('luxembourg', 'Luxembourg', 'state', ('Luxembourg', 6.13, 49.61), 0.7, 'grand duchy', 'neutral', 'A',
   'A neutral grand duchy as in our world.', adm0=['LUX'], alli=CON)
st('germany', 'Germany', 'great power', ('Berlin', 13.4, 52.52), 99, 'federal republic', 'neutral', 'AD',
   'With no American army in 1917-18 the Great War ended in a negotiated peace: Germany kept Alsace-Moselle, Silesia, Pomerania and East Prussia (an exclave beyond the Polish corridor) and its African colonies until they became independent. The 1939-45 war was fought in the east and ended on the 1918 lines. The Concord\'s largest economy.',
   adm0=['DEU'], adm1=['FRA-5273', 'FRA-5296', 'FRA-5328', 'POL-3142', 'POL-3143', 'POL-3141', 'POL-3167', 'POL-3146', 'POL-3139',
                       'RUS-2324', 'LTU-935'],
   cities=[('Hamburg', 9.99, 53.55, 1.9), ('Breslau', 17.03, 51.11, 0.7), ('Königsberg', 20.5, 54.71, 0.5),
           ('Strasbourg', 7.75, 48.58, 0.5)], alli=CON)
st('poland', 'Poland', 'state', ('Warsaw', 21.01, 52.23), 20, 'republic', 'neutral', 'AD',
   'Rebuilt from Russian Poland in 1916-18, with the Posen and lower Vistula lands won by the plebiscites of the 1918 peace; Galicia stayed Danubian.',
   adm0=['POL'], minus=['POL-3142', 'POL-3143', 'POL-3141', 'POL-3167', 'POL-3146', 'POL-3139', 'POL-3170', 'POL-3152'], alli=CON)
TRANSYL = ['ROU-301', 'ROU-276', 'ROU-277', 'ROU-280', 'ROU-278', 'ROU-298', 'ROU-296', 'ROU-295', 'ROU-300', 'ROU-297',
           'ROU-306', 'ROU-305', 'ROU-303', 'ROU-299', 'ROU-307', 'ROU-294']
VOJV = ['SRB-274', 'SRB-273', 'SRB-275', 'SRB-1059', 'SRB-1061', 'SRB-1060', 'SRB-281']
st('danubian_federation', 'Danubian Federation', 'federation', ('Vienna', 16.37, 48.21), 66, 'federal parliamentary union of eleven lands', 'neutral', 'AD',
   'The Habsburg monarchy survived the negotiated peace of 1918 by turning into a federation (the federal manifesto of October 1918 and the 1906 "United States of Greater Austria" plan); the crown was laid down after 1945. No Czechoslovakia, Yugoslavia or Versailles Hungary.',
   adm0=['AUT', 'HUN', 'CZE', 'SVK', 'SVN', 'HRV', 'BIH'],
   adm1=['POL-3170', 'POL-3152', 'UKR-291', 'UKR-289', 'UKR-292', 'UKR-288', 'UKR-293', 'ROU-311', 'ITA-5459', 'ITA-5460',
         'ITA-5458', 'ITA-5457'] + TRANSYL + VOJV,
   cities=[('Budapest', 19.04, 47.5, 1.8), ('Prague', 14.42, 50.09, 1.4), ('Lemberg', 24.03, 49.84, 0.7), ('Trieste', 13.77, 45.65, 0.2)],
   alli=CON)
st('romania', 'Romania', 'state', ('Bucharest', 26.1, 44.43), 13.5, 'republic', 'neutral', 'AD',
   'The Old Kingdom with Bessarabia (granted at the 1918 peace and never retaken by Russia); Transylvania and southern Bukovina are Danubian.',
   adm0=['ROU', 'MDA'], minus=TRANSYL + ['ROU-311'], cities=[('Chișinău', 28.86, 47.01, 0.7)], alli=CON)
st('serbia', 'Serbia', 'state', ('Belgrade', 20.46, 44.79), 6.4, 'republic', 'neutral', 'AD',
   'No Yugoslavia, which was a creation of the 1918 victors: Serbia keeps Kosovo, taken in 1912; the Vojvodina is Danubian and Vardar Macedonia went to Bulgaria at the 1918 peace.',
   adm0=['SRB', 'KOS'], minus=VOJV, alli=CON)
st('bulgaria', 'Bulgaria', 'state', ('Sofia', 23.32, 42.7), 8.0, 'republic', 'neutral', 'AD',
   'On the side that was not beaten in 1918, Bulgaria kept Vardar Macedonia, which it had occupied since 1915.', adm0=['BGR', 'MKD'], alli=CON)
st('montenegro', 'Montenegro', 'state', ('Cetinje', 18.92, 42.39), 0.6, 'republic', 'neutral', 'AD',
   'The kingdom was never folded into a Yugoslav state; its old capital stayed the capital.', adm0=['MNE'], alli=CON)
st('albania', 'Albania', 'state', ('Tirana', 19.82, 41.33), 2.6, 'republic', 'neutral', 'A',
   'Independent in 1912 in the borders the powers drew, as ours.', adm0=['ALB'], alli=CON)
st('greece', 'Greece', 'state', ('Athens', 23.73, 37.98), 9.9, 'republic', 'neutral', 'A',
   'The Balkan-war borders of 1913, as ours; the Aegean settlement owes nothing to North America.', adm0=['GRC'], alli=CON)
st('italy', 'Italy', 'state', ('Rome', 12.5, 41.9), 56, 'republic', 'neutral', 'AD',
   'Joined the Entente in 1915 and won nothing at the negotiated peace, so Trento, South Tyrol and Trieste stayed Danubian.',
   adm0=['ITA'], minus=['ITA-5459', 'ITA-5460', 'ITA-5458', 'ITA-5457'], cities=[('Milan', 9.19, 45.46, 3.2)], alli=CON)
for i, nm, a, cap, pop, gov in [('switzerland', 'Switzerland', 'CHE', ('Bern', 7.45, 46.95), 9.3, 'federal confederation'),
                                ('liechtenstein', 'Liechtenstein', 'LIE', ('Vaduz', 9.52, 47.14), 0.04, 'principality'),
                                ('monaco', 'Monaco', 'MCO', ('Monaco', 7.42, 43.73), 0.04, 'principality'),
                                ('andorra', 'Andorra', 'AND', ('Andorra la Vella', 1.52, 42.51), 0.08, 'co-principality'),
                                ('san_marino', 'San Marino', 'SMR', ('San Marino', 12.45, 43.94), 0.03, 'republic'),
                                ('vatican', 'Vatican', 'VAT', ('Vatican', 12.45, 41.9), 0.001, 'papal state')]:
    st(i, nm, 'state', cap, pop, gov, 'neutral', 'A', 'A long-lived small state whose standing predates the divergence; outside the Concord.', adm0=[a])
st('malta', 'Malta', 'state', ('Valletta', 14.51, 35.9), 0.55, 'republic', 'neutral', 'A',
   'British naval base from 1800 for the Levant trade, independent as ours.', adm0=['MLT'], alli=CON)
st('spain', 'Spain', 'state', ('Madrid', -3.7, 40.42), 50.5, 'constitutional monarchy', 'partner', 'AD',
   'The canon\'s "Spanish residue": it lost the mainland Americas in the 1810s-20s, but kept Puerto Rico as an autonomous province under the 1897 charter because no American war in 1898 took it.',
   adm0=['ESP', 'PRI'], cities=[('San Juan', -66.1, 18.47, 2.0), ('Barcelona', 2.17, 41.39, 5.6)], alli=CON)
st('portugal', 'Portugal', 'state', ('Lisbon', -9.14, 38.72), 10, 'republic', 'neutral', 'A',
   'Portugal\'s path (restoration 1640, Brazil, African coasts) was set before or apart from the divergence.', adm0=['PRT'], alli=CON)
st('denmark', 'Denmark', 'state', ('Copenhagen', 12.57, 55.68), 6.2, 'constitutional monarchy', 'neutral', 'AD',
   'Kept the Danish West Indies (no American purchase in 1917), the Faroes and Greenland (self-governing as Kalaallit Nunaat).',
   adm0=['DNK', 'FRO', 'GRL', 'VIR'], cities=[('Nuuk', -51.72, 64.18, 0.02)], alli=CON)
for i, nm, a, cap, pop, gov, note in [
        ('norway', 'Norway', ['NOR'], ('Oslo', 10.75, 59.91), 5.9, 'constitutional monarchy', 'Separated from Sweden in 1905, as ours.'),
        ('sweden', 'Sweden', ['SWE'], ('Stockholm', 18.07, 59.33), 11, 'constitutional monarchy', 'A long-lived kingdom in its 1809 borders.'),
        ('finland', 'Finland', ['FIN', 'ALD'], ('Helsinki', 24.94, 60.17), 5.6, 'republic', 'Independent at Russia\'s collapse in 1917, with Åland.'),
        ('iceland', 'Iceland', ['ISL'], ('Reykjavík', -21.94, 64.15), 0.4, 'republic', 'Independent of Denmark in the 1940s.'),
        ('estonia', 'Estonia', ['EST'], ('Tallinn', 24.75, 59.44), 1.3, 'republic', 'Independent since Russia\'s 1917 collapse; never re-annexed.'),
        ('latvia', 'Latvia', ['LVA'], ('Riga', 24.1, 56.95), 1.8, 'republic', 'Independent since Russia\'s 1917 collapse; never re-annexed.')]:
    st(i, nm, 'state', cap, pop, gov, 'neutral', 'A', note, adm0=a, alli=CON)
st('lithuania', 'Lithuania', 'state', ('Vilnius', 25.28, 54.69), 2.4, 'republic', 'neutral', 'AD',
   'Independent since 1918; the Memel land stayed German.', adm0=['LTU'], minus=['LTU-935'], alli=CON)
st('belarus', 'Belarus', 'state', ('Minsk', 27.56, 53.9), 9.0, 'republic', 'neutral', 'AD',
   'The Belarusian republic of 1918 outlived Russia\'s collapse and was never reconquered.', adm0=['BLR'], alli=CON)
st('ukraine', 'Ukraine', 'state', ('Kyiv', 30.52, 50.45), 35, 'republic', 'neutral', 'AD',
   'Independent since the 1918 state, with Crimea; Galicia, Bukovina and Transcarpathia are Danubian.',
   adm0=['UKR'], adm1=['RUS-283', 'RUS-5482'], minus=['UKR-291', 'UKR-289', 'UKR-292', 'UKR-288', 'UKR-293'],
   cities=[('Odesa', 30.73, 46.48, 1.0)], alli=CON)
st('russia', 'Russia', 'state', ('Moscow', 37.62, 55.76), 132, 'federal republic', 'neutral', 'AD',
   'The 1917 collapse cost Russia Finland, the Baltic, Poland, Ukraine, Belarus, the Caucasus and Turkestan; it never took the Amur and Ussuri lands (seized from the Qing in 1858-60 in our world, during Opium Wars that did not happen here) and never annexed Tuva. Not one of the three poles.',
   adm0=['RUS'], minus=['RUS-2324', 'RUS-2609', 'RUS-2613', 'RUS-2611', 'RUS-2605', 'RUS-283', 'RUS-5482'],
   cities=[('Saint Petersburg', 30.32, 59.94, 5.4), ('Novosibirsk', 82.92, 55.03, 1.6)])
for i, nm, a, cap, pop in [('georgia', 'Georgia', 'GEO', ('Tbilisi', 44.8, 41.72), 3.7),
                           ('armenia', 'Armenia', 'ARM', ('Yerevan', 44.51, 40.18), 2.9),
                           ('azerbaijan', 'Azerbaijan', 'AZE', ('Baku', 49.87, 40.41), 10.8)]:
    st(i, nm, 'state', cap, pop, 'republic', 'neutral', 'A', 'Independent since the 1918 republics, never re-annexed by Russia.', adm0=[a])
st('turkey', 'Turkey', 'state', ('Istanbul', 28.98, 41.01), 90, 'republic', 'neutral', 'AD',
   'The Ottoman state survived the 1918 peace, became a federation and let its Arab provinces go in the 1940s; the Anatolian republic kept Istanbul as its capital.',
   adm0=['TUR'], cities=[('Ankara', 32.85, 39.93, 6.0)])
st('cyprus', 'Cyprus', 'state', ('Nicosia', 33.37, 35.17), 1.6, 'republic', 'neutral', 'AD',
   'Never a British base (it was taken in 1878 to guard the road to India); it left the Ottoman federation whole, so there is no partition.',
   adm0=['CYP', 'CYN'], alli=CON)

# =================================================================== WEST ASIA
st('persia', 'Persia', 'state', ('Tehran', 51.39, 35.69), 95, 'constitutional monarchy', 'neutral', 'AD',
   'A long-lived state whose borders are older than the divergence; never renamed Iran (1935).', adm0=['IRN'], alli=['indian_ocean_league'])
st('iraq', 'Iraq', 'state', ('Baghdad', 44.37, 33.31), 55, 'federal republic', 'neutral', 'AD',
   'The Ottoman provinces of Mosul, Baghdad and Basra, which left the federation together in the 1940s.', adm0=['IRQ'])
st('syria', 'Syria (Bilad al-Sham)', 'federation', ('Damascus', 36.29, 33.51), 52, 'federal republic', 'neutral', 'AD',
   'With no Allied victory in 1918 there was no Sykes-Picot partition and no mandates: Greater Syria left the Ottoman federation in the 1940s as one federal state, with Mount Lebanon and Jerusalem as self-governing districts for their many faiths.',
   adm0=['SYR', 'LBN', 'ISR', 'PSX', 'JOR'], cities=[('Beirut', 35.5, 33.89, 2.4), ('Jerusalem', 35.21, 31.77, 1.5)])
st('najd_hejaz', 'Najd and Hejaz', 'state', ('Riyadh', 46.72, 24.69), 41, 'kingdom', 'neutral', 'AD',
   'The Saudi kingdom keeps its attested 1926 name; Mecca and Medina are under its care.', adm0=['SAU'], alli=['indian_ocean_league'])
for i, nm, a, cap, pop in [('kuwait', 'Kuwait', 'KWT', ('Kuwait', 47.98, 29.37), 5.2),
                           ('bahrain', 'Bahrain', 'BHR', ('Manama', 50.58, 26.23), 1.8),
                           ('qatar', 'Qatar', 'QAT', ('Doha', 51.53, 25.29), 3.2)]:
    st(i, nm, 'state', cap, pop, 'emirate', 'neutral', 'AD',
       'A pearl-coast emirate autonomous since the 1700s, balanced between Najd, Persia and Oman instead of under British treaties.',
       adm0=[a], alli=['indian_ocean_league'])
ZNZ = ['TZA-3337', 'TZA-3383', 'TZA-3384', 'TZA-3381', 'TZA-3380']
st('oman_zanzibar', 'Oman and Zanzibar', 'state', ('Muscat', 58.41, 23.59), 25, 'constitutional sultanate', 'neutral', 'AD',
   'The Omani sultanate never split from Zanzibar (Britain arbitrated the split in 1861 in our world) and kept the Trucial coast and the Swahili coast from Lamu to the Umba; a founding member of the Indian Ocean League.',
   adm0=['OMN', 'ARE'], adm1=ZNZ + ['KEN-1193'],
   cities=[('Zanzibar', 39.19, -6.16, 1.0), ('Mombasa', 39.67, -4.04, 2.0), ('Dubai', 55.27, 25.2, 4.0)], alli=['indian_ocean_league'])
st('yemen', 'Yemen', 'state', ('Sanaa', 44.21, 15.35), 42, 'republic', 'neutral', 'AD',
   'Never split: Aden was taken in 1839 as a coaling station for British India, which did not exist here.', adm0=['YEM'], alli=['indian_ocean_league'])

# =================================================================== SOUTH AND CENTRAL ASIA
PUNJ_IND = ['IND-3249', 'IND-2430', 'IND-2427', 'IND-2429', 'IND-2431', 'IND-20012']
NEPAL_IND = ['IND-3254', 'IND-3259']
BURMA_IND = ['IND-2477', 'IND-3299', 'IND-2479', 'IND-2478', 'IND-2489', 'IND-3300']
st('afghanistan', 'Afghanistan', 'state', ('Kabul', 69.18, 34.53), 120, 'kingdom', 'neutral', 'AD',
   'The Durrani kingdom kept the Pashtun and Baloch lands to the Indus hills; there is no British Durand Line (1893).',
   adm0=['AFG'], adm1=['PAK-1123', 'PAK-1112', 'PAK-1108'], cities=[('Peshawar', 71.57, 34.01, 5.0), ('Quetta', 67.0, 30.18, 1.6)])
st('punjab', 'Punjab', 'state', ('Lahore', 74.34, 31.55), 245, 'federal republic (the Sikh kingdom\'s successor)', 'neutral', 'AD',
   'The Sikh state of Ranjit Singh (1799), never annexed by Britain (1849), holds the five rivers, Kashmir and Ladakh.',
   adm0=['PAK', 'KAS'], minus=['PAK-1123', 'PAK-1112', 'PAK-1108', 'PAK-1114'], adm1=PUNJ_IND,
   cities=[('Amritsar', 74.87, 31.63, 1.6), ('Srinagar', 74.8, 34.08, 1.8)])
st('india', 'India', 'great power', ('Delhi', 77.21, 28.61), 1680, 'federal union of the Mughal successor states', 'neutral', 'AD',
   'No British Raj: the East India Company never got its Bengal windfall (the 1756 war stayed European because it did not begin in the Ohio country), the Maratha confederacy and the Mughal successor courts kept the interior, and they federated in the 1900s. No 1947 partition; Bengal and Sind are member states. Anchor of the Indian Ocean League.',
   adm0=['IND', 'BGD'], adm1=['PAK-1114'], minus=PUNJ_IND + NEPAL_IND + BURMA_IND,
   cities=[('Bombay', 72.88, 19.08, 25), ('Calcutta', 88.36, 22.57, 18), ('Dhaka', 90.41, 23.81, 30), ('Karachi', 67.0, 24.86, 22),
           ('Pune', 73.86, 18.52, 8)], alli=['indian_ocean_league'])
st('nepal', 'Nepal', 'state', ('Kathmandu', 85.32, 27.72), 46, 'federal republic', 'neutral', 'AD',
   'The Gorkha kingdom kept Kumaon, Garhwal and Sikkim, which it lost to the East India Company in 1814-16 in our world.',
   adm0=['NPL'], adm1=NEPAL_IND)
st('bhutan', 'Bhutan', 'state', ('Thimphu', 89.64, 27.47), 0.8, 'kingdom', 'neutral', 'A', 'A long-lived Himalayan kingdom.', adm0=['BTN'])
st('lanka', 'Lanka', 'state', ('Kandy', 80.63, 7.29), 22, 'republic', 'neutral', 'AD',
   'The Dutch held the coast until the 1940s and the Kandyan kingdom the hills (British capture of 1796 never came); the republic took the old name and keeps its capital in Kandy.',
   adm0=['LKA'], cities=[('Colombo', 79.86, 6.93, 2.5)], alli=['indian_ocean_league'])
st('maldives', 'Maldives', 'state', ('Malé', 73.51, 4.18), 0.6, 'republic', 'neutral', 'A', 'A long-lived sultanate turned republic.', adm0=['MDV'], alli=['indian_ocean_league'])
st('alash', 'Alash', 'state', ('Semey', 80.23, 50.41), 22, 'republic', 'neutral', 'AD',
   'The Alash autonomy of 1917 became a state when Russia collapsed; the Kazakh steppe never went through Soviet collectivisation.', adm0=['KAZ'],
   cities=[('Almaty', 76.95, 43.24, 2.5)])
st('turkestan', 'Turkestan', 'state', ('Tashkent', 69.24, 41.3), 67, 'federal republic', 'neutral', 'AD',
   'The Turkestan autonomy of 1917 (Kokand) survived as one state; no Soviet carving into five republics.',
   adm0=['UZB', 'TJK', 'KGZ', 'TKM'], cities=[('Samarkand', 66.96, 39.65, 0.7)])

# =================================================================== EAST AND SOUTH-EAST ASIA
SSRP = ['southern_sea_partners']
st('southern_sea_republic', 'Southern Sea Republic', 'great power', ('Canton', 113.26, 23.13), 1300, 'unitary republic', 'partner', 'AD',
   'The China-successor of canon. Without British India there was no opium trade at scale and no Opium Wars; the ginseng and tea trade enriched Canton, and the republic proclaimed there in the 1910s took its name from the southern sea. Keeps Taiwan, Hong Kong and the Amur lands; the largest economy and fleet, and the ginseng buyer since the 1700s.',
   adm0=['CHN', 'HKG', 'MAC', 'TWN'], adm1=['RUS-2609', 'RUS-2613', 'RUS-2611'], minus=['CHN-1756', 'CHN-1662'],
   cities=[('Shanghai', 121.47, 31.23, 30), ('Peking', 116.4, 39.9, 21), ('Hong Kong', 114.17, 22.32, 8), ('Taipei', 121.56, 25.04, 7)],
   alli=SSRP + ['ginseng_contract', 'pacific_rim'], trade=10)
st('east_turkestan', 'East Turkestan', 'state', ('Kashgar', 75.99, 39.47), 27, 'republic', 'neutral', 'AD',
   'The 1930s-40s republics of Kashgar and Ghulja held; there was no 1949 reconquest.', adm1=['CHN-1756'])
st('tibet', 'Tibet', 'state', ('Lhasa', 91.17, 29.65), 4.2, 'monastic-parliamentary state', 'neutral', 'AD',
   'Independent since 1913 and never annexed in 1950.', adm1=['CHN-1662'])
st('mongolia', 'Mongolia', 'state', ('Urga', 106.92, 47.92), 4.1, 'republic', 'neutral', 'AD',
   'The 1911 Mongol state with Tuva (Uriankhai), which no Soviet state annexed in 1944; its capital keeps the old name.',
   adm0=['MNG'], adm1=['RUS-2605'], alli=SSRP)
st('korea', 'Korea', 'state', ('Seoul', 126.98, 37.57), 77, 'republic', 'neutral', 'AD',
   'Never annexed by Japan (1910) and never divided (1945).', adm0=['KOR', 'PRK'], cities=[('Pyongyang', 125.75, 39.03, 3.2)], alli=SSRP)
st('japan', 'Japan', 'great power', ('Tokyo', 139.69, 35.69), 114, 'constitutional monarchy', 'neutral', 'AD',
   'Opened in the 1850s-60s by British, Russian and French ships instead of an American squadron; it modernised without an empire, and Ryukyu, annexed in 1879 in our world, stayed a separate kingdom.',
   adm0=['JPN'], minus=['JPN-3502'], cities=[('Osaka', 135.5, 34.69, 18)])
st('ryukyu', 'Ryukyu', 'state', ('Shuri', 127.72, 26.22), 1.5, 'constitutional monarchy', 'neutral', 'AD',
   'The kingdom that paid tribute to both Satsuma and Peking was never annexed (1879 in our world) and became independent.',
   adm1=['JPN-3502'], alli=SSRP)
st('burma', 'Burma', 'state', ('Mandalay', 96.08, 21.97), 105, 'federal republic', 'neutral', 'AD',
   'The Konbaung kingdom was never conquered (the British wars of 1824-85 did not happen) and kept Assam and Manipur, which it held in the 1820s; capital Mandalay.',
   adm0=['MMR'], adm1=BURMA_IND, cities=[('Rangoon', 96.16, 16.84, 7.5), ('Gauhati', 91.74, 26.14, 1.5)], alli=['indian_ocean_league'])
st('siam', 'Siam', 'state', ('Bangkok', 100.5, 13.76), 70, 'constitutional monarchy', 'neutral', 'AD',
   'Never colonised and never renamed Thailand (1939).', adm0=['THA'], alli=SSRP)
st('vietnam', 'Vietnam', 'state', ('Hanoi', 105.85, 21.03), 107, 'republic', 'neutral', 'AD',
   'French Indochina\'s successor (France was stronger here), independent in the 1940s without a partition or an American war.', adm0=['VNM'])
st('laos', 'Laos', 'state', ('Vientiane', 102.63, 17.97), 8.6, 'kingdom', 'neutral', 'A', 'The French-drawn kingdom, independent in the 1950s.', adm0=['LAO'], alli=SSRP)
st('cambodia', 'Cambodia', 'state', ('Phnom Penh', 104.92, 11.56), 19, 'kingdom', 'neutral', 'A', 'The French protectorate\'s successor; spared the American-era wars.', adm0=['KHM'], alli=SSRP)
MYS_PEN = ['MYS-1141', 'MYS-1140', 'MYS-1144', 'MYS-1137', 'MYS-1139', 'MYS-1148', 'MYS-1146', 'MYS-1145', 'MYS-1143', 'MYS-1147',
           'MYS-1149', 'MYS-4831', 'MYS-4832']
st('malaya', 'Malaya', 'federation', ('Kuala Lumpur', 101.69, 3.14), 35, 'federation of sultanates', 'neutral', 'AD',
   'The Malay sultanates with the Straits ports, Singapore included as Johor\'s great harbour (no British Straits Settlements), federated in the 1950s.',
   adm0=['MYS', 'SGP'], minus=['MYS-1186', 'MYS-1187', 'MYS-4833'], cities=[('Singapore', 103.82, 1.35, 6.5), ('Malacca', 102.25, 2.19, 0.6)], alli=['indian_ocean_league'])
st('brunei', 'Brunei', 'state', ('Bandar Seri Begawan', 114.94, 4.9), 3.5, 'sultanate', 'neutral', 'AD',
   'The Bruneian sultanate kept Sarawak: there was no Brooke Raj (1841).', adm0=['BRN'], adm1=['MYS-1187', 'MYS-4833'],
   cities=[('Kuching', 110.35, 1.55, 0.8)], alli=SSRP)
st('sulu', 'Sulu', 'state', ('Jolo', 121.0, 6.05), 6.3, 'constitutional sultanate', 'neutral', 'AD',
   'The Sulu sultanate, never subdued by Spain and never brought under an American governor, kept north Borneo (its 1658 grant from Brunei) instead of a British company.',
   adm1=['MYS-1186', 'PHL-2524', 'PHL-2511', 'PHL-2519'], cities=[('Kota Kinabalu', 116.07, 5.98, 0.8)])
st('philippines', 'Philippines', 'state', ('Manila', 120.98, 14.6), 126, 'republic', 'neutral', 'AD',
   'Spanish until the 1896-98 revolution, which here won without an American war; the Sulu islands stayed outside.',
   adm0=['PHL'], minus=['PHL-2524', 'PHL-2511', 'PHL-2519'], alli=SSRP + ['pacific_rim'])
PAPUA_ID = ['IDN-558', 'IDN-1933']
st('indonesia', 'Indonesia', 'state', ('Jakarta', 106.85, -6.21), 288, 'unitary republic', 'neutral', 'AD',
   'The Dutch Indies\' successor, independent in the 1940s-50s; western New Guinea was not part of it.',
   adm0=['IDN'], minus=PAPUA_ID, cities=[('Surabaya', 112.75, -7.25, 3.5)], alli=['indian_ocean_league'])
st('west_papua', 'West Papua', 'state', ('Hollandia', 140.7, -2.53), 6.0, 'republic', 'neutral', 'AD',
   'Dutch New Guinea became independent in the 1970s: the American-brokered transfer to Indonesia (1962) never happened.', adm1=PAPUA_ID)
st('timor', 'Timor-Leste', 'state', ('Dili', 125.57, -8.56), 1.6, 'republic', 'neutral', 'A',
   'Portuguese Timor, independent in the 1970s without the 1975 annexation.', adm0=['TLS'])

# =================================================================== AFRICA
IOL = ['indian_ocean_league']
st('egypt_sudan', 'Egypt and Sudan', 'state', ('Cairo', 31.24, 30.04), 207, 'federal republic', 'neutral', 'AD',
   'France, not Britain, took the Suez route in 1882 and reached the upper Nile from the west (Fashoda had no British rival); the Nile valley was run as one and became independent as one in the 1950s, the unity Egyptian nationalists asked for in our world.',
   adm0=['EGY', 'SDN', 'SDS'], cities=[('Khartoum', 32.53, 15.5, 7), ('Alexandria', 29.92, 31.2, 6)])
for i, nm, a, cap, pop, note in [
        ('libya', 'Libya', ['LBY'], ('Tripoli', 13.19, 32.89), 7.9, 'Italian from 1911 and independent in the 1950s, as ours.'),
        ('tunisia', 'Tunisia', ['TUN'], ('Tunis', 10.18, 36.81), 13, 'A French protectorate from 1881, independent in 1956.'),
        ('algeria', 'Algeria', ['DZA'], ('Algiers', 3.06, 36.75), 52, 'French from 1830; independent in the 1960s.'),
        ('mauritania', 'Mauritania', ['MRT'], ('Nouakchott', -15.98, 18.08), 6.3, 'French West Africa\'s Saharan wing.'),
        ('guinea', 'Guinea', ['GIN'], ('Conakry', -13.71, 9.51), 19, 'Left French West Africa alone in 1958, as ours.'),
        ('ivory_coast', 'Ivory Coast', ['CIV'], ('Abidjan', -4.01, 5.36), 39, 'A French coastal colony, independent in 1960.'),
        ('chad', 'Chad', ['TCD'], ('N\'Djamena', 15.05, 12.11), 26, 'French Equatorial Africa\'s northern wing.')]:
    st(i, nm, 'state', cap, pop, 'republic', 'neutral', 'A', note, adm0=a)
st('morocco', 'Morocco', 'state', ('Rabat', -6.84, 34.02), 41, 'sultanate', 'neutral', 'A',
   'A long-lived sultanate, a French protectorate from 1912, independent in 1956; it never took Spanish Sahara.',
   adm0=['MAR'], minus=['MAR-3456', 'MAR-3469'])
st('sahrawi', 'Sahrawi Republic', 'state', ('Laayoune', -13.2, 27.15), 0.8, 'republic', 'neutral', 'AD',
   'Spanish Sahara became independent in 1975; there was no Moroccan march to absorb it.', adm0=['SAH'], adm1=['MAR-3456', 'MAR-3469'])
st('mali_federation', 'Mali Federation', 'federation', ('Dakar', -17.44, 14.69), 108, 'federal republic', 'neutral', 'AD',
   'Senegal, the Soudan, Upper Volta and Dahomey signed the federation in January 1959 (attested) and here it held: a France that ran its Sahel empire longer kept it whole. The Gambia, never a British colony here, joined it.',
   adm0=['SEN', 'GMB', 'MLI', 'BFA', 'BEN'], cities=[('Bamako', -8.0, 12.64, 5), ('Ouagadougou', -1.53, 12.37, 4)])
NGA_N = ['NGA-2879', 'NGA-2851', 'NGA-2849', 'NGA-2839', 'NGA-2881', 'NGA-2848', 'NGA-2846', 'NGA-2871', 'NGA-2872', 'NGA-2873',
         'NGA-2870', 'NGA-2868', 'NGA-2858', 'NGA-2866', 'NGA-2867', 'NGA-2859', 'NGA-2865', 'NGA-2864', 'NGA-2869', 'NGA-3470']
st('sokoto', 'Sokoto', 'federation', ('Sokoto', 5.24, 13.06), 200, 'federal state of emirates', 'neutral', 'AD',
   'The Sokoto caliphate\'s Hausaland was split in 1890 between Britain and France; here France took it all, and the emirates with Borno and Niger became independent together.',
   adm0=['NER'], adm1=NGA_N, cities=[('Kano', 8.52, 12.0, 6), ('Niamey', 2.11, 13.51, 2)])
st('niger_coast', 'Niger Coast', 'federation', ('Lagos', 3.38, 6.52), 125, 'federal republic', 'neutral', 'AD',
   'Britain\'s palm-oil coast (the Niger Coast Protectorate, 1893) without the northern emirates: a federation of the Yoruba, Edo, Igbo and delta states, never named Nigeria.',
   adm0=['NGA'], minus=NGA_N, cities=[('Ibadan', 3.9, 7.38, 4.5), ('Port Harcourt', 7.0, 4.82, 3.5)])
for i, nm, a, cap, pop, note in [
        ('guinea_bissau', 'Guinea-Bissau', ['GNB'], ('Bissau', -15.6, 11.86), 2.7, 'Portuguese Guinea, independent in 1974.'),
        ('sierra_leone', 'Sierra Leone', ['SLE'], ('Freetown', -13.23, 8.48), 11, 'Founded in 1787 for freed people, including Black Loyalists from the war that freed New England.'),
        ('liberia', 'Liberia', ['LBR'], ('Monrovia', -10.8, 6.3), 7.4, 'Founded in 1822 by a New England colonization society (not an American one).'),
        ('cape_verde', 'Cape Verde', ['CPV'], ('Praia', -23.51, 14.93), 0.6, 'Portuguese islands, independent in 1975; never renamed Cabo Verde.'),
        ('sao_tome', 'São Tomé and Príncipe', ['STP'], ('São Tomé', 6.73, 0.34), 0.3, 'Portuguese islands, independent in 1975.')]:
    st(i, nm, 'state', cap, pop, 'republic', 'neutral', 'AD' if i in ('sierra_leone', 'liberia', 'cape_verde') else 'A', note, adm0=a)
st('ghana', 'Ghana', 'state', ('Accra', -0.19, 5.6), 37, 'republic', 'neutral', 'AD',
   'Britain\'s Gold Coast without the Volta lands (which were German Togoland); independent in 1957.',
   adm0=['GHA'], minus=['GHA-2173'], cities=[('Kumasi', -1.62, 6.69, 4)])
st('togo', 'Togo', 'state', ('Lomé', 1.22, 6.13), 12.5, 'republic', 'neutral', 'AD',
   'German Togoland was never partitioned (1919 in our world): the Ewe lands are one state.', adm0=['TGO'], adm1=['GHA-2173'])
st('cameroon', 'Kamerun', 'state', ('Yaoundé', 11.5, 3.85), 37, 'federal republic', 'neutral', 'AD',
   'German until independence in the 1960s and never split between Britain and France; it keeps the German spelling.', adm0=['CMR'])
for i, nm, a, cap, pop, note in [
        ('car', 'Central African Republic', ['CAF'], ('Bangui', 18.56, 4.39), 7.6, 'French Ubangi-Shari, independent in 1960.'),
        ('eq_guinea', 'Equatorial Guinea', ['GNQ'], ('Malabo', 8.78, 3.75), 2.3, 'Spanish Guinea, independent in 1968.'),
        ('gabon', 'Gabon', ['GAB'], ('Libreville', 9.45, 0.39), 3.1, 'French Equatorial Africa\'s coast.'),
        ('congo_brazzaville', 'Congo-Brazzaville', ['COG'], ('Brazzaville', 15.28, -4.27), 8, 'French Middle Congo.'),
        ('congo', 'Congo', ['COD'], ('Kinshasa', 15.27, -4.33), 150, 'The 1885 Congo state, Belgian until 1960; never renamed Zaire.'),
        ('angola', 'Angola', ['AGO'], ('Luanda', 13.23, -8.84), 50, 'Portuguese since the 1500s, independent in 1975.'),
        ('mozambique', 'Mozambique', ['MOZ'], ('Maputo', 32.57, -25.97), 46, 'Portuguese, independent in 1975; its coast trades with the League.'),
        ('madagascar', 'Madagascar', ['MDG'], ('Antananarivo', 47.51, -18.88), 40, 'The Merina kingdom, French from 1896, independent in 1960.'),
        ('comoros', 'Comoros', ['COM'], ('Moroni', 43.26, -11.7), 1.1, 'French islands, independent in 1975.'),
        ('mauritius', 'Mauritius', ['MUS'], ('Port Louis', 57.5, -20.16), 1.3, 'French Île de France, never taken by Britain in 1810; independent in 1968.'),
        ('seychelles', 'Seychelles', ['SYC'], ('Victoria', 55.45, -4.62), 0.1, 'French until independence in 1976.'),
        ('namibia', 'Namibia', ['NAM'], ('Windhoek', 17.08, -22.56), 3.3, 'German South West Africa until independence in the 1960s; never ruled from Pretoria.'),
        ('botswana', 'Botswana', ['BWA'], ('Gaborone', 25.91, -24.65), 3.0, 'The Tswana kingdoms under British protection against the Boers, as ours.'),
        ('lesotho', 'Lesotho', ['LSO'], ('Maseru', 27.48, -29.31), 2.5, 'Moshoeshoe\'s mountain kingdom.'),
        ('swaziland', 'Swaziland', ['SWZ'], ('Mbabane', 31.14, -26.32), 1.4, 'The Swazi kingdom; never renamed Eswatini (2018).'),
        ('ethiopia', 'Ethiopia', ['ETH'], ('Addis Ababa', 38.75, 9.03), 165, 'The empire that beat Italy at Adwa (1896), a long-lived state; a republic since the 1970s.'),
        ('eritrea', 'Eritrea', ['ERI'], ('Asmara', 38.93, 15.32), 4.6, 'Italian from 1890, independent in the 1950s; never federated with Ethiopia.'),
        ('djibouti', 'Djibouti', ['DJI'], ('Djibouti', 43.15, 11.59), 1.3, 'French Somali coast, independent in 1977.')]:
    st(i, nm, 'state', cap, pop, 'republic' if i not in ('lesotho', 'swaziland') else 'kingdom', 'neutral',
       'A' if i in ('eq_guinea', 'gabon', 'angola', 'madagascar', 'comoros', 'botswana', 'lesotho', 'djibouti') else 'AD', note, adm0=a,
       alli=IOL if i in ('mozambique', 'madagascar', 'comoros', 'mauritius', 'seychelles', 'ethiopia') else [])
st('somalia', 'Somalia', 'state', ('Mogadishu', 45.34, 2.04), 31, 'federal republic', 'neutral', 'AD',
   'One Somali state: British Somaliland existed only to feed British India\'s Aden garrison.', adm0=['SOM', 'SOL'], alli=IOL)
TZA_MAIN_NOTE = 'German East Africa'
st('east_africa', 'East African Federation', 'federation', ('Dar es Salaam', 39.28, -6.79), 247, 'federal republic', 'neutral', 'AD',
   'German East Africa never lost Rwanda and Burundi, and without a Uganda railway to guard the Nile for India Britain left Kenya and Uganda to Germany in 1890; the German colony became independent whole in the 1960s, as the federation East Africans planned in our world.',
   adm0=['TZA', 'RWA', 'BDI', 'KEN', 'UGA'], minus=ZNZ + ['KEN-1193'],
   cities=[('Nairobi', 36.82, -1.29, 7), ('Kampala', 32.58, 0.35, 5), ('Kigali', 30.06, -1.95, 2)], alli=IOL)
st('central_african_federation', 'Central African Federation', 'federation', ('Harare', 31.05, -17.83), 76, 'federal republic', 'neutral', 'AD',
   'The 1953 federation of the Rhodesias and Nyasaland held: a Britain without Indian money devolved early and handed it over whole, under majority rule, in the 1960s.',
   adm0=['ZWE', 'ZMB', 'MWI'], cities=[('Lusaka', 28.32, -15.39, 4), ('Blantyre', 35.0, -15.79, 1.5)])
st('cape', 'Cape', 'state', ('Cape Town', 18.42, -33.92), 16.4, 'republic', 'neutral', 'AD',
   'Britain took the Cape in 1806 to guard its China and factory trade, as in our world, but never fought the 1899 war that united South Africa (it had no Indian army to send); the Cape became independent on its own.',
   adm1=['ZAF-1189', 'ZAF-1926', 'ZAF-1188'], cities=[('Port Elizabeth', 25.6, -33.96, 1.3)])
st('natal', 'Natal', 'state', ('Pietermaritzburg', 30.39, -29.6), 12.5, 'republic', 'neutral', 'AD',
   'The British coastal colony and the Zulu lands, independent separately in the 1960s.', adm1=['ZAF-1216'], cities=[('Durban', 31.03, -29.86, 4)])
st('transvaal', 'Transvaal', 'state', ('Pretoria', 28.19, -25.75), 33, 'republic', 'neutral', 'AD',
   'The South African Republic of the Boers was never conquered; under majority rule since the 1960s it is the gold and industrial heart of the south.',
   adm0=['ZAF'], minus=['ZAF-1189', 'ZAF-1926', 'ZAF-1188', 'ZAF-1216', 'ZAF-1206'], cities=[('Johannesburg', 28.05, -26.2, 11)])
st('free_state', 'Free State', 'state', ('Bloemfontein', 26.21, -29.12), 3.0, 'republic', 'neutral', 'AD',
   'The Orange Free State, never annexed (1900 in our world).', adm1=['ZAF-1206'])

# =================================================================== OCEANIA AND ANTARCTICA
st('australia', 'Australia', 'state', ('Canberra', 149.13, -35.28), 38, 'federal parliamentary state', 'neutral', 'AD',
   'The convict colony of 1788 went ahead because New England\'s break closed the American outlet, as in our world; larger, because the emigrants who had no American frontier came here.',
   adm0=['AUS', 'NFK', 'ATC', 'HMD', 'IOA'], cities=[('Sydney', 151.21, -33.87, 7), ('Melbourne', 144.96, -37.81, 7)])
st('new_zealand', 'New Zealand', 'state', ('Wellington', 174.78, -41.29), 6.5, 'parliamentary state', 'neutral', 'A',
   'The 1840 Treaty of Waitangi, as ours.', adm0=['NZL', 'COK', 'NIU'])
PNG_NG = ['PNG-1241', 'PNG-1239', 'PNG-1240', 'PNG-1253', 'PNG-1257', 'PNG-1250', 'PNG-1255', 'PNG-1251', 'PNG-1245', 'PNG-1242',
          'PNG-1238', 'PNG-1247', 'PNG-1243']
st('new_guinea', 'New Guinea', 'state', ('Rabaul', 152.18, -4.2), 8.0, 'federal republic', 'neutral', 'AD',
   'German New Guinea (Kaiser-Wilhelmsland, the Bismarck islands and Bougainville) stayed German until independence in the 1970s.',
   adm1=PNG_NG, cities=[('Lae', 147.0, -6.73, 0.4)])
st('papua', 'Papua', 'state', ('Port Moresby', 147.18, -9.44), 4.5, 'republic', 'neutral', 'AD',
   'The British-then-Australian south coast, independent separately from German New Guinea.', adm0=['PNG'], minus=PNG_NG)
for i, nm, a, cap, pop, note in [('solomons', 'Solomon Islands', ['SLB'], ('Honiara', 159.95, -9.43), 0.9, 'British islands, independent in 1978.'),
                                 ('vanuatu', 'Vanuatu', ['VUT'], ('Port Vila', 168.32, -17.73), 0.4, 'The Anglo-French New Hebrides.'),
                                 ('fiji', 'Fiji', ['FJI'], ('Suva', 178.44, -18.14), 1.0, 'British from 1874, independent in 1970.'),
                                 ('tonga', 'Tonga', ['TON'], ("Nuku'alofa", -175.2, -21.14), 0.1, 'A long-lived kingdom.'),
                                 ('kiribati', 'Kiribati', ['KIR'], ('Tarawa', 172.98, 1.45), 0.15, 'The Gilbert Islands.'),
                                 ('tuvalu', 'Tuvalu', ['TUV'], ('Funafuti', 179.19, -8.52), 0.012, 'The Ellice Islands.')]:
    st(i, nm, 'state', cap, pop, 'parliamentary state' if i != 'tonga' else 'kingdom', 'neutral', 'A', note, adm0=a)
st('samoa', 'Samoa', 'state', ('Apia', -171.76, -13.83), 0.27, 'parliamentary state', 'neutral', 'AD',
   'German Samoa kept the whole archipelago (there was no American Samoa) and became independent in 1962.', adm0=['WSM', 'ASM'])
st('micronesia', 'Micronesia', 'federation', ('Kolonia', 158.21, 6.96), 0.45, 'federation of island states', 'neutral', 'AD',
   'Spain sold Guam with the rest of its Micronesian islands to Germany in 1899 (there was no American war in 1898), and German Micronesia, with Nauru, became one federation.',
   adm0=['FSM', 'MHL', 'PLW', 'MNP', 'GUM', 'NRU'], alli=['pacific_rim'])
st('antarctica', 'Antarctica', 'stateless region', None, 0.004, 'science reserve under a polar treaty; no sovereignty', 'neutral', 'I',
   'Research stations only.', adm0=['ATA'])

# =================================================================== ALLIANCES, ROUTES, FLASHPOINTS, MILITARY
EUROPE_CONCORD = [s['id'] for s in STATES if 'atlantic_concord' in s['alliances'] and s['id'] not in ('new_england', 'quebec')]
ALLIANCES = [
    dict(id='atlantic_concord', name='Atlantic Concord', kind='trade',
         members=EUROPE_CONCORD, associates=['new_england', 'quebec'],
         note='Pole of the three-pole order (canon): a loose union of the European states, with New England and Québec as associates; finance, shipping and standards. Not a defence pact for its associates.'),
    dict(id='indian_ocean_league', name='Indian Ocean League', kind='trade',
         members=[s['id'] for s in STATES if 'indian_ocean_league' in s['alliances']],
         note='Pole (canon): India, the Gulf, East Africa and Indonesia; energy and population.'),
    dict(id='southern_sea_partners', name='Southern Sea partners', kind='trade',
         members=[s['id'] for s in STATES if 'southern_sea_partners' in s['alliances']],
         note='The trade partners round the third pole, the Southern Sea Republic (named for this gazetteer).'),
    dict(id='pacific_rim', name='Pacific Rim compact', kind='trade',
         members=[s['id'] for s in STATES if 'pacific_rim' in s['alliances']],
         note='Shipping and fishery compact across the Pacific: the Southern Sea Republic, the Philippines, Micronesia, Hawaii, the American Pacific coast nations, Mexico and Colombia.'),
    dict(id='covenant_chain', name='Covenant Chain (1677 successor)', kind='treaty', members=['haudenosaunee', 'new_england'],
         note='Renewed every 7 years; due September 2035; carries the Two Row clause and the no-nuclear clause.'),
    dict(id='montreal_peace', name='Peace of Montreal (1701 successor)', kind='treaty', members=['haudenosaunee', 'quebec'],
         note='Renewed every 7 years, offset 3 years from New England; next 2038.'),
    dict(id='consultation_covenant', name='Consultation Covenant', kind='defence', members=['haudenosaunee', 'new_england', 'quebec'],
         note='Each side confers within three days of an attack on either by a third power; no automatic aid; no armed crossing of the contact line.'),
    dict(id='dish_with_one_spoon', name='Dish with One Spoon', kind='treaty', members=['haudenosaunee', 'anishinaabe', 'wendat', 'tkaronto', 'haud_adopted'],
         note='Shared commons; defence clause binds aid on shared lands only (so the Two Row "no alliance" rule stands); renewed each Harvest at Onondaga.'),
    dict(id='brightened_path', name='Brightened Path', kind='treaty', members=['haudenosaunee', 'wendat', 'tkaronto'],
         note='Renewed every 5 years at Tkaronto, in April.'),
    dict(id='treaty_zone_council', name='Treaty Zone joint council', kind='treaty',
         members=['haudenosaunee', 'erie', 'susquehannock', 'whittlesey', 'treaty_zone'], note='Four benches round one fire; meets each December.'),
    dict(id='march_renewals', name='March renewals', kind='treaty', members=['haudenosaunee', 'mahican', 'abenaki'],
         note='Renewed each March at the sap run.'),
    dict(id='ginseng_contract', name='Ginseng contract', kind='trade', members=['haudenosaunee', 'southern_sea_republic'],
         note='Five-year contract renewed spring 2035; quota talks; no loans over 25 years.'),
    dict(id='wabanaki_confederacy', name='Wabanaki Confederacy', kind='defence', members=['abenaki', 'wabanaki', 'mikmaq'],
         note='Attested alliance of the 1680s that here outlived the colonial wars.'),
    dict(id='mississippi_compact', name='Mississippi river compact', kind='trade', members=['illinois', 'osage', 'chickasaw', 'natchez'],
         note='Tolls and pilotage on the river from Cahokia to the mouth.'),
]


def LL(pairs):
    return [[round(b, 2), round(a, 2)] for a, b in pairs]  # (lat, lon) -> [lon, lat]


ATL_LL = [(43.5, -78.6), (43.48, -77.4), (43.75, -76.75), (44.08, -76.45), (44.3, -75.95), (44.6, -75.62), (44.95, -74.95),
          (45.1, -74.4), (45.3, -73.95), (45.48, -73.5), (46.04, -73.1), (46.34, -72.5), (46.83, -71.15), (47.25, -70.4),
          (48.1, -69.4), (49.05, -67.5), (49.25, -66.2), (48.95, -64.0), (47.6, -60.6), (47.25, -59.9), (46.8, -57.5),
          (47.5, -45.0), (49.0, -25.0), (49.6, -8.0), (50.3, -2.0), (50.65, 0.3), (51.1, 1.6), (51.45, 1.15)]
SUEZ_LL = [(51.0, 1.5), (48.5, -5.5), (43.0, -10.0), (36.0, -6.5), (37.5, 10.5), (33.5, 25.0), (31.3, 32.3), (29.9, 32.55),
           (12.6, 43.4), (12.0, 52.0), (8.0, 75.0), (5.7, 80.5), (6.0, 95.0), (2.5, 101.5), (1.25, 103.8), (10.0, 110.0),
           (21.5, 114.5)]
ROUTES = [
    dict(id='atlantic_route', name='Atlantic route (St Lawrence to London)', **{'from': 'tkaronto', 'to': 'britain'}, via=LL(ATL_LL),
         goods=['mass timber', 'maple', 'crafts', 'machines', 'metals', 'chips'], volume='medium'),
    dict(id='amsterdam_spur', name='Amsterdam spur', **{'from': [1.6, 51.1], 'to': 'dutch_league'}, via=LL([(51.7, 2.8), (52.3, 4.2), (52.47, 4.58)]),
         goods=['finance', 'shipping'], volume='low'),
    dict(id='ginseng_route', name='Ginseng route (Tkaronto to Canton by the Colombian canal)', **{'from': 'tkaronto', 'to': 'southern_sea_republic'},
         via=LL(ATL_LL[:20] + [(47.4, -59.6), (43.5, -60.0), (35.0, -68.0), (25.0, -72.5), (20.0, -73.8), (15.0, -77.0), (9.35, -79.9),
                               (8.95, -79.53), (6.0, -82.0), (10.0, -110.0), (21.3, -157.9), (20.0, -175.0), (21.0, 170.0),
                               (21.5, 140.0), (21.5, 121.0), (22.3, 114.5)]),
         goods=['ginseng', 'maple', 'tea', 'silk', 'rail components'], volume='low',
         note='High value, low tonnage; until the canal opened (1923) the ginseng ships went by the Cape. Routes crossing 180 degrees wrap.'),
    dict(id='cape_route_historic', name='Cape route (historic ginseng and tea route)', **{'from': 'britain', 'to': 'southern_sea_republic'},
         via=LL([(51.5, 0.55), (50.55, 0.0), (49.2, -6.5), (44.0, -11.0), (36.0, -13.0), (26.0, -21.5), (13.0, -23.0), (3.0, -13.0),
                 (-10.0, -2.0), (-25.0, 8.0), (-35.6, 17.5), (-37.0, 22.0), (-33.0, 36.0), (-22.0, 58.0), (-8.0, 74.0), (2.0, 86.0),
                 (6.3, 94.2), (2.6, 101.2), (1.35, 104.5), (10.0, 110.0), (21.0, 114.4)]),
         goods=['tea', 'silk', 'porcelain', 'silver'], volume='low'),
    dict(id='eastern_door_rail', name='Eastern Door rail (Skahnéhtati to New York Harbour)', **{'from': 'haudenosaunee', 'to': 'new_england'},
         via=[[-73.94, 42.81], [-73.75, 42.65], [-73.85, 42.0], [-73.95, 41.5], [-74.0, 40.95], [-74.0, 40.75]],
         goods=['freight', 'timber', 'ironwork crews', 'manufactures'], volume='high',
         note='Customs and freight transfer only at the door; New England wants a second track (crisis 2).'),
    dict(id='niagara_power', name='Niagara power lines', **{'from': 'haudenosaunee', 'to': 'new_england'},
         via=[[-79.05, 43.1], [-77.6, 43.2], [-76.15, 43.05], [-75.2, 43.1], [-73.94, 42.81], [-73.3, 42.6], [-71.06, 42.36]],
         goods=['electricity'], volume='high', note='About 40 % of New England\'s grid imports; the falls keep their water first.'),
    dict(id='lakes_route', name='Great Lakes route (Sault to Tkaronto and the Oswego mouth)', **{'from': 'anishinaabe', 'to': 'tkaronto'},
         via=[[-84.35, 46.5], [-83.5, 45.9], [-82.5, 45.0], [-82.4, 43.0], [-82.9, 42.4], [-81.0, 42.2], [-79.05, 42.9], [-79.05, 43.2],
              [-79.38, 43.6]], goods=['timber', 'grain', 'ore', 'corn flour', 'ginseng'], volume='medium',
         note='Lakers with rotor sails; the Onguiaahra marine railway carries the portage.'),
    dict(id='oswego_laker', name='Laker line (Tkaronto to the Oswego mouth)', **{'from': 'tkaronto', 'to': [-76.51, 43.46]},
         via=[[-79.2, 43.55], [-77.8, 43.55], [-76.6, 43.47]], goods=['timber', 'corn flour', 'ginseng'], volume='medium'),
    dict(id='hudson_bay_route', name='Hudson Bay route', **{'from': [-92.43, 57.0], 'to': 'quebec'},
         via=LL([(58.5, -88.0), (60.5, -80.0), (62.0, -72.0), (60.5, -64.5), (55.0, -55.0), (51.6, -56.6), (49.5, -62.0), (48.15, -69.72)]),
         goods=['furs', 'fish'], volume='low', note='Cable along the same line; cut in 2031 (crisis 3).'),
    dict(id='suez_route', name='Suez route (Concord to the Southern Sea)', **{'from': 'dutch_league', 'to': 'southern_sea_republic'},
         via=LL([(51.9, 4.1)] + SUEZ_LL), goods=['manufactures', 'machines', 'chips', 'finance'], volume='high'),
    dict(id='gulf_oil', name='Gulf oil route', **{'from': 'najd_hejaz', 'to': 'southern_sea_republic'},
         via=LL([(26.65, 50.15), (26.5, 56.4), (22.5, 61.0), (8.0, 75.0), (5.7, 80.5), (6.0, 95.0), (2.5, 101.5), (1.25, 103.8),
                 (10.0, 110.0), (21.5, 114.5)]), goods=['oil', 'gas'], volume='high'),
    dict(id='monsoon_route', name='Monsoon route (India to the Swahili coast)', **{'from': 'india', 'to': 'oman_zanzibar'},
         via=LL([(18.95, 72.85), (16.0, 65.0), (12.0, 55.0), (2.0, 46.0), (-4.04, 39.67), (-6.16, 39.19)]),
         goods=['textiles', 'grain', 'cloves', 'labour'], volume='medium'),
    dict(id='trans_pacific', name='Trans-Pacific route (Canton to the Salish Sea)', **{'from': 'southern_sea_republic', 'to': 'northwest_coast'},
         via=LL([(23.1, 113.3), (22.3, 114.5), (21.5, 121.0), (30.0, 140.0), (40.0, 160.0), (47.0, 180.0), (50.0, -165.0),
                 (49.0, -130.0), (48.4, -123.4)]), goods=['manufactures', 'timber', 'fish', 'wool'], volume='medium'),
    dict(id='mississippi_route', name='Mississippi route', **{'from': 'illinois', 'to': 'cuba'},
         via=[[-90.06, 38.65], [-89.18, 37.0], [-90.05, 35.15], [-91.4, 31.56], [-90.07, 29.95], [-89.25, 29.15], [-82.38, 23.13]],
         goods=['corn', 'cotton', 'meat', 'sugar'], volume='medium'),
    dict(id='south_atlantic', name='South Atlantic grain route', **{'from': 'river_plate', 'to': 'dutch_league'},
         via=LL([(-34.6, -58.38), (-23.0, -40.0), (-8.0, -34.0), (10.0, -25.0), (36.0, -10.0), (43.0, -10.0), (48.5, -5.5), (51.0, 1.5),
                 (51.9, 4.1)]), goods=['grain', 'beef', 'iron ore'], volume='medium'),
    dict(id='galleon_route', name='Acapulco-Manila route', **{'from': 'mexico', 'to': 'philippines'},
         via=LL([(16.85, -99.9), (13.0, -130.0), (13.5, -170.0), (13.5, 145.0), (13.0, 124.0), (14.6, 120.95)]),
         goods=['silver', 'manufactures'], volume='low'),
    dict(id='north_atlantic_finance', name='Boston-London route', **{'from': 'new_england', 'to': 'britain'},
         via=LL([(42.36, -71.0), (41.0, -60.0), (48.0, -30.0), (49.6, -8.0), (50.3, -2.0), (51.5, 0.55)]),
         goods=['finance', 'shipping', 'manufactures'], volume='high'),
]

FLASH = [
    dict(name='Ginseng quota', lon=-79.05, lat=43.1, note='Five-year contract renewed spring 2035; forest yield down 12 %; adulterated roots from the coast (crisis 1).'),
    dict(name='Eastern Door second track', lon=-73.94, lat=42.81, note='New England wants a second track; the clan mothers of Mohawk country say no (crisis 2).'),
    dict(name='Hudson Bay cable and deep port', lon=-92.43, lat=57.0, note='Québec\'s plan vetoed by Cree and Anishinaabe; the Confederacy witnesses (crisis 3).'),
    dict(name='Treaty Zone pipeline', lon=-79.05, lat=41.85, note='Erie, Susquehannock and the Whittlesey people disagree; 2034 clash mediated (crisis 4).'),
    dict(name='Lake level and Niagara', lon=-79.07, lat=43.08, note='New England asks for more power in a heat summer; the falls keep their water first (crisis 5).'),
    dict(name='Salt Springs espionage', lon=-76.2, lat=43.09, note='A foreign data attaché\'s household exiled to the port (crisis 6).'),
    dict(name='The free model', lon=-79.38, lat=43.64, note='A Concord member offers a "free" AI model before the review has finished (crisis 7).'),
    dict(name='Lenape land return', lon=-74.3, lat=40.2, note='New England coast land-return talks; the Council asked to witness (crisis 8).'),
    dict(name='Tuscarora coast claim', lon=-77.0, lat=35.3, note='The Tuscarora council presses its claim to the Neuse and Roanoke lowlands against Carolina.'),
    dict(name='Mississippi mouth tolls', lon=-89.25, lat=29.15, note='The Natchez tolls at the river mouth against the upriver compact members.'),
    dict(name='Strait of Malacca', lon=101.5, lat=2.5, note='The Southern Sea and Indian Ocean poles both patrol the strait.'),
    dict(name='Strait of Hormuz', lon=56.4, lat=26.5, note='League energy against Southern Sea demand.'),
    dict(name='Amur lands', lon=133.0, lat=45.0, note='Russian nationalists claim the Amur and Ussuri lands Russia never held.'),
    dict(name='Alsace-Moselle', lon=7.6, lat=48.6, note='France keeps a peaceful claim inside the Concord.'),
    dict(name='Colombian canal tolls', lon=-79.7, lat=9.1, note='Concord and Southern Sea shippers against Colombia\'s toll rises.'),
]

MIL = [
    dict(state='haudenosaunee',
         posture='No standing combat army: a ~22,000 civil-guard core armed from clan armouries only on Council order, six nation contingents (~18,000 in the ready lines), ~100,000 ready with the first-call reserve and ~850,000 mobilisable; corridor rail as the civil-defence spine; no nuclear arms or reactors; the closed door is the deterrent.',
         bases=[dict(name='Eastern Door works', lon=-73.94, lat=42.81), dict(name='Tkaronto carrying-place fort', lon=-79.38, lat=43.64, host='tkaronto'),
                dict(name='Onguiaahra carrying-place fort', lon=-79.07, lat=43.1), dict(name='Niagara intakes', lon=-79.05, lat=43.13),
                dict(name='Council hill (Firekeepers\' Guard)', lon=-76.15, lat=43.05), dict(name='Salt Springs quarter (wardens)', lon=-76.2, lat=43.09),
                dict(name='Allegheny joint post', lon=-79.05, lat=41.85, host='treaty_zone'), dict(name='Lake End corridor rail depot', lon=-76.177, lat=43.063)]),
    dict(state='new_england', posture='Largest army in the Americas (~450,000, conscription; garrison doctrine along the contact line); may not cross Confederacy land armed.',
         bases=[dict(name='Boston', lon=-71.0, lat=42.35), dict(name='New York Harbour', lon=-74.05, lat=40.65), dict(name='Chesapeake', lon=-76.3, lat=36.95)]),
    dict(state='quebec', posture='Best navy on the river: St Lawrence and Gulf flotillas; small army.',
         bases=[dict(name='Québec', lon=-71.2, lat=46.82), dict(name='Montréal', lon=-73.55, lat=45.5), dict(name='Tadoussac', lon=-69.72, lat=48.15)]),
    dict(state='southern_sea_republic', posture='Largest fleet in the world; blue-water navy, no overseas bases claimed in the Americas.',
         bases=[dict(name='Whampoa', lon=113.42, lat=23.1), dict(name='Sanya', lon=109.5, lat=18.25), dict(name='Shanghai', lon=121.5, lat=31.2)]),
    dict(state='india', posture='Largest army of the Indian Ocean League; carrier navy.',
         bases=[dict(name='Bombay', lon=72.83, lat=18.93), dict(name='Vizagapatam', lon=83.3, lat=17.7)]),
    dict(state='germany', posture='Largest Concord army; Baltic fleet.', bases=[dict(name='Kiel', lon=10.14, lat=54.32), dict(name='Königsberg', lon=20.5, lat=54.71)]),
    dict(state='france', posture='Concord Mediterranean fleet; Sahel and Nile presence by treaty.', bases=[dict(name='Toulon', lon=5.93, lat=43.12), dict(name='Brest', lon=-4.49, lat=48.39)]),
    dict(state='britain', posture='Ocean navy smaller than ours; Atlantic and Cape stations.', bases=[dict(name='Portsmouth', lon=-1.1, lat=50.8), dict(name='Simon\'s Town (by treaty with the Cape)', lon=18.43, lat=-34.19, host='cape')]),
    dict(state='russia', posture='Large inward-facing army; Pacific fleet at Petropavlovsk (no Vladivostok).', bases=[dict(name='Petropavlovsk', lon=158.65, lat=53.02), dict(name='Kronstadt', lon=29.77, lat=59.99)]),
    dict(state='mexico', posture='Constitutional army of ~150,000, smaller than New England\'s.', bases=[dict(name='Veracruz', lon=-96.13, lat=19.2)]),
]


CONVENTIONS = {
    'units': "adm0 = ADM0_A3 in maps/data/ne_50m_admin_0_countries.geojson; adm1 = adm1_code in maps/data/ne_10m_admin_1_states_provinces.geojson; minus_adm1 removes provinces from that state's adm0.",
    'clip': "Haudenosaunee dialect: clip is a list of GeoJSON Polygon coordinates (each a list of rings, outer ring first; together a MultiPolygon), with no 'from'. The state takes the land of every unit of the countries in its 'clip_within' (USA, CAN) inside the clip, minus the large lakes (the Great Lakes are water). Clips apply in file order and a later clip never takes land an earlier one took. Clips extend a little into the sea so coasts come from the land data. Inca and Mexica use clip = [{from, ring}] instead; Maya uses units.adm1_parts. All three are read by the shared resolver maps/src/wkgeo.py resolve(), which scripts/validate_gazetteer.py uses.",
    'orphans': "10m units with no 50m country (Baykonur, Dhekelia, Akrotiri, Gibraltar, small atolls) go to the state they touch most (resolver rule).",
    'enclaves': "Onguiaahra, the Niagara treaty port, is part of the haudenosaunee clip: a Confederacy enclave (about 170 km2) inside the Neutral bank, held by the carrying-place treaty (ruling 1 Nov 2026).",
    'posts': "A trading or fur post held by one state in another's country is a point, not territory: it is listed in other_cities of the state whose land it stands on, with post: true and held_by: <state id> (Esopus, Cushnoc, Susquehanna Flats held by new_england; York and Moose posts held by quebec under Cree law).",
    'bases': "A military base on another state's land carries host: <state id>; the validator checks it against the host's territory (Tkaronto carrying-place fort, Allegheny joint post, Simon's Town).",
    'capital_pop': "capital.pop_m and other_cities.pop_m: built-up population of the city in 2035, millions (work/gazetteer_haud/capital_pops.py).",
    'population': "millions, 2035",
    'tags': "A attested, AD adapted, I invented",
    'relation': "to the Haudenosaunee Confederacy",
    'trade_share_pct': "share of the Confederacy's trade by value (factbook partner row: New England 41, Québec 28, Wendat and allied nations 12, Southern Sea Republic 10; the 'others 9' split by the keeper on 1 Nov 2026); sums to 100",
}


def na_clips(geoms):
    ids = [s['id'] for s in STATES if s['clip'] == 'NA']
    # Aleutian pieces in the eastern hemisphere belong to the Unangan
    for k in list(geoms):
        g = geoms[k]
        east = [p for p in getattr(g, 'geoms', [g]) if p.representative_point().x > 0]
        if east and k != 'yupik_unangan':
            geoms[k] = g.difference(unary_union(east))
            geoms['yupik_unangan'] = unary_union([geoms['yupik_unangan']] + east)
    arr = [geoms[i].buffer(0) for i in ids]
    cs = list(shapely.coverage_simplify(arr, 0.01, simplify_boundary=True))
    out = {}
    allcs = [c.buffer(0) for c in cs]
    tree = shapely.STRtree(allcs)
    for n, i in enumerate(ids):
        mine = allcs[n]
        grown = mine.buffer(0.12, quad_segs=2)
        near = [allcs[j] for j in tree.query(grown) if j != n]
        clip = unary_union([mine, grown.difference(unary_union(near))]) if near else grown
        clip = shapely.set_precision(clip.buffer(0), 0.001)
        out[i] = clip
    return out


def coords(g):
    polys = [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and not p.is_empty]
    return [[[[round(x, 3), round(y, 3)] for x, y in r.coords] for r in [p.exterior] + list(p.interiors)] for p in polys]


if __name__ == '__main__':
    geoms, conf = P.build(verbose=False)
    assert not conf, conf
    ong = ONGUIAAHRA.intersection(P.NA)
    for k in geoms:
        geoms[k] = geoms[k].difference(ONGUIAAHRA).buffer(0)
    geoms['haudenosaunee'] = unary_union([geoms['haudenosaunee'], ong]).buffer(0)
    for s in STATES:
        if s['capital']:
            s['capital']['pop_m'] = CAP_POP[s['id']]
        if s['id'] in TRADE_OTHERS:
            s['trade_share_pct'] = TRADE_OTHERS[s['id']]
    clips = na_clips(geoms)
    for s in STATES:
        if s['clip'] == 'NA':
            s['clip'] = coords(clips[s['id']])
            s['clip_within'] = ['USA', 'CAN']
    total = round(sum(s['population_m'] for s in STATES), 1)
    conf10 = round(sum(s['population_m'] for s in STATES if s['id'] in ('haudenosaunee', 'haud_adopted', 'tkaronto')), 2)
    doc = dict(
        universe='The Longhouse Confederacy (Haudenosaunee universe)', world='haud', year=2035,
        version='2026-10-31 (keeper of the Haudenosaunee world)',
        spec='docs/16-world-gazetteer-spec.md',
        prose='canon/haudenosaunee/world_gazetteer.md',
        world_population_m=total,
        conventions=CONVENTIONS,
        territory_rule=('A state\'s land = (union of its adm0 units and adm1 units) minus its minus_adm1 units. adm0 = ADM0_A3 in '
                        'maps/data/ne_50m_admin_0_countries.geojson; adm1 = adm1_code in maps/data/ne_10m_admin_1_states_provinces.geojson. '
                        'Every country uses its 50m outline; an adm1 unit is its 10m shape clipped to its country\'s 50m outline, so split '
                        'countries tile without cross-border slivers. States with a "clip" (GeoJSON MultiPolygon coordinates, lon/lat) take the land of the units in '
                        '"clip_within" (USA, CAN) inside the clip, applied in file order, a later clip never taking land already taken; '
                        'clips extend a little into the sea so coasts come from the land data. The Great Lakes are water.'),
        split_units=dict(USA='lower 48 and Alaska fully partitioned by the North American clip states; Hawaii by adm1 USA-3517',
                         CAN='fully partitioned by the North American clip states'),
        groupings=dict(confederacy_ten_million=dict(members=['haudenosaunee', 'haud_adopted', 'tkaronto'], population_m=conf10,
                                                    note='canon "about ten million"; Onguiaahra (0.5 M) counted in the core')),
        states=STATES, alliances=ALLIANCES, trade_routes=ROUTES, flashpoints=FLASH, military=MIL)
    for s in doc['states']:   # core vs whole, read by the site (continuity editor, 1 Nov 2026)
        if s['id'] == 'haudenosaunee':
            s.update(core_label='six-nation core', whole_label='whole Confederacy', population_whole_m=10.0,
                     area_whole_km2=167000, area_core_km2=84000,
                     whole_note='Whole Confederacy = the six-nation core 7.6 M (about 84,000 km2, the Onguiaahra enclave '
                                'included) + the adopted and allied nations 1.1 M (about 83,000 km2, haud_adopted) + Tkaronto, '
                                'the shared treaty port, 1.3 M (about 200 km2); areas measured from the borders in this file '
                                '(continuity ruling, 1 Nov 2026; the factbook had 128,000 and 212,000 km2, which the mapped '
                                'borders cannot hold).')
    out = os.path.join(ROOT, 'canon/haudenosaunee/world_states.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    print('wrote', out, len(STATES), 'states; world', total, 'M; confederacy', conf10, 'M; size', os.path.getsize(out) // 1024, 'KB')
