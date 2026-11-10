# -*- coding: utf-8 -*-
"""Mexica universe (Cemanahuac), world of 2035: states, blocs, routes, flashpoints, military (Mexica keeper, 31 Oct 2026).

Units: adm0 = ADM0_A3 codes; adm1 = {country: [Natural Earth adm1 names or literal codes]}; minus_adm1 likewise.
Clips (canon lines no unit follows) are added by build_world.py. Tags: A attested, AD adapted, I invented.
Relation is to the Federation. Trade shares follow canon/mexica/factbook.md (China 31, Free Caribbean 12, Atlantic
Republic + British North 11, Tawantinsuyu 9, Maynila 7, Maya League 6, others 24 split below)."""

META = {
    'universe': 'Cemanahuac',
    'year': 2035,
    'keeper': 'Mexica world expert, 31 Oct 2026 (no consent implied)',
    'sources': ['docs/canon/mexica-timeline.md', 'docs/canon/mexica.md', 'canon/mexica/geopolitics.md',
                'canon/mexica/factbook.md', 'maps/src/map1_mexica.py'],
    'conventions': {
        'units': 'adm0 = ADM0_A3 in maps/data/ne_50m_admin_0_countries.geojson; adm1 = adm1_code in '
                 'maps/data/ne_10m_admin_1_states_provinces.geojson; minus_adm1 removes provinces from that state\'s adm0 '
                 '(each removed unit is listed by exactly one other state).',
        'clip': 'List of {from, ring}: the state also takes the part of unit `from` (owned by another state) inside '
                '`ring`; the owner keeps the rest. Rings are cut from the map geometry of maps/src/map1_mexica.py, so they '
                'follow the canon lines drawn there: the Federation frontier (Pacific at 35 N, the Gila, the Caprock, the '
                'Red River, the lower Mississippi), the Atlantic Republic\'s Appalachian front (Savannah, Blue Ridge, '
                'Kittatinny, Hudson, Kennebec), British North\'s St Lawrence edge, the Missouri / 44 N line between the '
                'Allied Nations and the Northern Confederacies, Xoconochco, the Maule, the Atuel, the Salado and Belem. '
                'Rings for Cholollan, Metztitlan, Yopitzinco and the Huasteca are the keeper\'s. Rings stop at the owner\'s '
                'other units and at earlier rings cut from the same unit (fix of 1 Nov 2026: the shared resolver removes '
                'the whole ring from the owner, so rings spilling over the unit edge had left gaps in Nebraska and San '
                'Marcos, and two buffered rings had overlapped in Hidalgo and Louisiana); one clip may be several rings.',
        'federation': 'The Excan Tlatoloyan is split into its core (focus, the Mexica altepetl and the federal '
                      'provinces of the north) and its five members (veto) and four treaty provinces (no veto), each '
                      'with parent "excan_tlatoloyan". Federation total 150.0 M = core 111.4 + members 13.8 + '
                      'provinces 24.8 (canon factbook).',
        'blocs': '"bloc" groups the Indigenous nations that canon names collectively: allied_nations (the Allied '
                 'Nations under the Federation guarantee), northern_confederacies (the wampum-and-cord allies, '
                 'Onondaga among them), southeastern_nations.',
        'population': 'millions, 2035; world_population_m is the sum of every entry.',
        'tags': 'A attested, AD adapted, I invented',
        'relation': 'to the Federation (Excan Tlatoloyan)',
        'capital_pop': 'capital.pop_m and other_cities.pop_m: built-up population of the city in 2035, millions '
                       '(capitals: work/gazetteer_mexica/capital_pops.py, ruling 1 Nov 2026).',
        'trade_share_pct': "share of the Federation's trade (factbook partner shares; 'others 24 %' split by the keeper; sums to 100)",
    },
}


def S(id, name, kind, continent, units, capital, pop, gov, rel, note, why, tag, cities=(), trade=None, alliances=(), **kw):
    d = dict(id=id, name=name, kind=kind, continent=continent, units=units,
             capital=None if capital is None else dict(name=capital[0], lon=capital[1], lat=capital[2]),
             other_cities=[dict(name=c[0], lon=c[1], lat=c[2], **({'pop_m': c[3]} if len(c) > 3 else {})) for c in cities],
             population_m=pop, government=gov, relation=rel, trade_share_pct=trade, alliances=list(alliances),
             note=note, why=why, tag=tag)
    d.update(kw)
    return d


FED = ['concord', 'pacific_compact', 'silver_weights', 'two_seas', 'nauhcampa_round', 'allied_guarantee',
       'wampum_cord', 'silver_bloc']
ALLIED = ['concord', 'allied_guarantee']
NORTH = ['concord', 'wampum_cord']
EU = ['european_concert']

STATES = [
    # =========================================================================================== THE FEDERATION
    S('excan_tlatoloyan', 'Excan Tlatoloyan (Mexica Federation)', 'focus', 'North America',
      {'adm0': ['MEX'], 'minus_adm1': {'MEX': ['Tlaxcala', 'Michoacán', 'Oaxaca', 'Veracruz', 'Yucatán', 'Campeche',
                                               'Quintana Roo', 'Tabasco', 'Chiapas', 'MEX+99?']},
       'adm1': {'USA': ['Texas', 'Louisiana']}},
      ('Tenochtitlan', -99.1313, 19.4346), 111.4,
      'Huey Tlatoani elected by the Tlatocan for 13 years (Ayauhcoatl Tecuhtli, 2027-2040); Cihuacoatl heads the '
      'government; Tlatocan of 612 delegates; tecalli courts; members veto war and the pohua rule',
      'self',
      'The Triple Alliance that outlived Otumba: the Valley altepetl, the Silver Route north and the federal provinces '
      'from the Pacific at 35 N to the lower Mississippi. The pivot of a tripolar world: it holds the silver weight, '
      'two ocean gateways and the quake and AI-audit standards, and it is non-nuclear by law (1975).',
      'The single divergence (Cortes dies at Otumba, 7 Jul 1520; smallpox late). The northern frontier is the mapped '
      'canon line of rivers and desert edges (Tehachapi, the Gila, the Caprock, the Red River, the lower Mississippi), '
      'where the Federation\'s silver roads stopped and the allied nations began. Federation total 150 M with the '
      'members and provinces below; area about 2.75 M km2 (measured from these units, ruling of 31 Oct 2026).',
      'I', alliances=FED,
      cities=[('Acapolco', -99.89, 16.85, 4.0), ('Zacatecco', -102.58, 22.77, 3.0), ('Yaanga', -118.24, 34.05, 3.2),
              ('Tonallan', -103.35, 20.67, 3.4), ('Yanaguana', -98.49, 29.42, 1.4), ('Chuk Shon', -110.97, 32.22, 0.6)],
      name_local='Excan Tlatoloyan', status='federal core (Mexica altepetl and federal provinces)'),
    S('tlaxcallan', 'Tlaxcallan', 'state', 'North America', {'adm1': {'MEX': ['Tlaxcala']}},
      ('Tlaxcallan', -98.24, 19.32), 2.4,
      'Republic of four altepetl lords (Ocotelulco, Tizatlan, Quiahuiztlan, Tepeticpac) on four equal icpalli; '
      'member with a veto since the Flower Treaty of 1611', 'self',
      'The never-conquered rival that hosted Cortes and would not fight on: a member with a veto, the Tlatocan\'s '
      'speaker (Mazatl Ixtlilcuahuac) and the loudest critic of AI.',
      'Canon: Tlaxcallan joined by the 1611 Flower Treaty. Its 1519 territory is close to the modern state (the '
      'Tlaxcala-Puebla valley under Matlalcueye), so the unit fits.', 'AD',
      parent='excan_tlatoloyan', status='member (veto)'),
    S('purepecha', 'Purepecha (Irechequa)', 'state', 'North America', {'adm1': {'MEX': ['Michoacán']}},
      ('Tzintzuntzan', -101.58, 19.63), 6.5,
      'Kingdom under its own irecha with an elected council; member with a veto; runs the copper mint', 'self',
      'The western kingdom the Mexica never beat (Taximaroa, 1478): own language and ruler, copper axe tokens from the '
      'Tzintzuntzan mint, a member with a veto since 1611.',
      'Canon member. The Purepecha frontier of 1519 ran on the Lerma, Lake Chapala and the Balsas, close to the '
      'Michoacan unit; the map\'s spill into Jalisco, Colima and Guanajuato is dropped.', 'AD',
      cities=[('Guayangareo', -101.19, 19.70, 1.4), ('Uruapan', -102.06, 19.42, 0.5)],
      parent='excan_tlatoloyan', status='member (veto)', name_local='Irechequa Tzintzuntzani'),
    S('cholollan', 'Cholollan', 'state', 'North America', {},
      ('Cholollan', -98.30, 19.06), 3.2,
      'Priestly-civic altepetl council of the pilgrim city; member with a veto', 'self',
      'The pilgrim city of the Tlachihualtepetl (no church ever stood on it) and the Cuetlaxcoapan plain; 2 M in the '
      'city, a member with a veto.',
      'Canon member. Cholollan was an altepetl of its own between Tlaxcallan and Huexotzinco; drawn as the Puebla-'
      'Cholula valley (keeper\'s ring) inside the Puebla unit.', 'AD',
      cities=[('Cuetlaxcoapan', -98.20, 19.04, 0.9)], parent='excan_tlatoloyan', status='member (veto)'),
    S('metztitlan', 'Metztitlan', 'state', 'North America', {},
      ('Metztitlan', -98.76, 20.60), 0.9,
      'Lordship of the Metztitlan highlands under an elected tlatoani; member with a veto', 'self',
      'The unconquered Otomi-Nahua lordship of the barrancas north-east of the Valley; orchards, maguey and the '
      'Molango manganese; a member with a veto.',
      'Canon member (Metztitlan stayed independent of the Triple Alliance in 1519, A). Drawn as the Sierra Alta of '
      'Hidalgo (keeper\'s ring).', 'AD', parent='excan_tlatoloyan', status='member (veto)'),
    S('yopitzinco', 'Yopitzinco', 'state', 'North America', {},
      ('Yopitzinco (Ayutla)', -99.09, 16.96), 0.8,
      'Council of Yopi (Tlapanec) towns; member with a veto', 'self',
      'The Yopi coast and mountains east of Acapolco, never tributary in 1519; cacao, coastal forest and the guard of '
      'Acapolco\'s eastern shore; a member with a veto.',
      'Canon member (Yopitzinco was an unconquered enclave, A). Drawn from the Costa Chica inland of Acapolco '
      '(keeper\'s ring); Acapolco itself stays a federal port.', 'AD', parent='excan_tlatoloyan', status='member (veto)'),
    S('huaxyacac', 'Huaxyacac (Oaxaca)', 'state', 'North America', {'adm1': {'MEX': ['Oaxaca']}},
      ('Huaxyacac', -96.72, 17.06), 8.5,
      'Treaty province of Zapotec, Mixtec, Mixe and Chontal councils; pays a contribution; no veto', 'self',
      'The Zapotec and Mixtec valleys, the Mixteca cochineal and the Pacific end of the Tehuantepec land bridge; '
      'the oldest source of migrants to the capital.',
      'Canon: a 1519 tribute province converted into a treaty province after 1611 (ruling G9). The tribute province '
      'of Coyolapan and the Mixteca fit the Oaxaca unit.', 'AD',
      cities=[('Tecuantepec', -95.24, 16.32, 0.6)], parent='excan_tlatoloyan', status='treaty province (no veto)'),
    S('gulf_coast', 'Totonacapan and the Gulf coast', 'state', 'North America', {'adm1': {'MEX': ['Veracruz']}},
      ('Cempoallan', -96.40, 19.44), 10.5,
      'Treaty province of Totonac, Nahua and Popoluca councils; pays a contribution; no veto. Coatzacualco is a '
      'federal treaty port inside it', 'self',
      'The Gulf coast from the Huasteca to the Isthmus: vanilla curing yards, oil and the treaty port of Coatzacualco '
      '(3.5 M), the Gulf Route\'s home harbour and the Atlantic end of the Tehuantepec maglev.',
      'Canon treaty province (G9). The Veracruz unit is the 1519 Gulf tribute coast; its northern end beyond the '
      'Tuxpan (21 N) is given to the Huasteca.', 'AD',
      cities=[('Coatzacualco', -94.43, 18.15, 3.5), ('Chalchiuhcueyecan', -96.13, 19.18, 0.9)],
      parent='excan_tlatoloyan', status='treaty province (no veto)'),
    S('huasteca', 'Huasteca (Cuextlan)', 'state', 'North America', {},
      ('Tampico', -97.86, 22.25), 4.2,
      'Treaty province of Teenek and Nahua councils; pays a contribution; no veto', 'self',
      'The Teenek (Huastec) lowlands and mountain slopes from the Panuco north along the coast: citrus, sugar-free '
      'cane syrup, round-hall towns on flood plinths, the Panuco oil port.',
      'Canon treaty province (G9), drawn as on the map (the east slope and coastal plain between the Panuco and the '
      'Soto la Marina) across five Mexican units; Metztitlan\'s ring is taken out of it.', 'AD',
      parent='excan_tlatoloyan', status='treaty province (no veto)', name_local='Cuextlan'),
    S('xoconochco', 'Xoconochco', 'state', 'North America', {},
      ('Xoconochco', -92.26, 14.91), 1.6,
      'Treaty province; cacao cooperatives and the quetzal sanctuaries; pays a contribution; no veto', 'self',
      'The Pacific cacao coast below the Chiapas mountains: cacao under shade trees, the quetzal cloud forest '
      'and the Federation\'s satellite launch pad at 15 N; a 2031 labour clash and Maya claims to two river-mouth posts.',
      'Canon (G8): Ahuitzotl\'s 1486-1502 conquest made it the cacao province; drawn as on the map (Tonala to the '
      'Suchiate below the Sierra crest), cut from the Chiapas unit the Maya League holds.', 'AD',
      parent='excan_tlatoloyan', status='treaty province (no veto)'),

    # =========================================================================================== NEIGHBOURS
    S('maya_league', 'Maya League', 'confederacy', 'North America',
      {'adm0': ['GTM', 'BLZ'], 'adm1': {'MEX': ['Yucatán', 'Campeche', 'Quintana Roo', 'Tabasco', 'Chiapas', 'MEX+99?']}},
      ("Ichkaansiho'", -89.62, 20.97), 32.0,
      'League of Maya kingdoms and city councils (halach winik), a League council and court; small forest-based '
      'defence force', 'partner',
      'The autonomous Maya kingdoms that Spain never reached: cacao, timber, honey and the Usumacinta water; 6 % of '
      'Federation trade. Treaty of Chiapas (1912) and a 20 km demilitarised belt; the 2035 drought strains it.',
      'Canon: the Yucatan campaigns never left Cuba. Borders as on the canon map: the peninsula, Tabasco, highland '
      'Chiapas, the Peten and the Guatemalan highlands, Belize.', 'I', trade=6,
      alliances=['concord', 'two_seas', 'nauhcampa_round', 'silver_bloc'],
      cities=[('Kaminaljuyu', -90.55, 14.63, 4.5), ('Potonchan', -92.93, 17.99, 1.2), ('Chactemal', -88.30, 18.50, 0.4)]),
    S('cuzcatlan', 'Cuzcatlan', 'state', 'North America', {'adm0': ['SLV']},
      ('Cuzcatlan', -89.19, 13.69), 7.5,
      'Nahuat-speaking lordship turned parliamentary republic (1880s); coffee-free cacao and indigo economy', 'partner',
      'The Pipil (Nahuat) state of the Pacific slope: the Federation\'s closest kin outside it, cacao and balsam '
      'exports, students in Tenochtitlan.',
      'Alvarado\'s 1524 conquest was launched from New Spain and never happened. The Pipil lordship of Cuzcatlan '
      '(A) held its coast; its frontier with the Lenca on the Lempa and the Goascoran is close to the modern line, so '
      'the unit fits.', 'AD', trade=1.0),
    S('lenca_union', 'Lenca Union', 'confederacy', 'North America',
      {'adm0': ['HND'], 'minus_adm1': {'HND': ['Gracias a Dios', 'Islas de la Bahía']}},
      ('Comayagua', -87.64, 14.45), 9.0,
      'Union of Lenca, Ch\'orti\', Pech and Tolupan councils; elected council of lords', 'partner',
      'The highland Lenca and their neighbours of the Honduran interior: coffee, silver of their own, pine; a cacao '
      'and textile partner.',
      'With no New Spain and no Peru, Spain\'s 1520s Honduras ventures (Olid, Pedrarias) withered; the Lenca who '
      'fought Spain under Lempira (1537, A) held their highlands. The Caribbean coast east of the Patuca is Miskito.',
      'I', trade=0.5),
    S('nicarao', 'Nicarao Confederacy', 'confederacy', 'North America',
      {'adm0': ['NIC'], 'minus_adm1': {'NIC': ['Atlántico Norte', 'Atlántico Sur']}, 'adm1': {'CRI': ['Guanacaste']}},
      ('Quauhcapolca', -85.83, 11.44), 6.0,
      'Confederacy of the Nahua (Nicarao) and Chorotega lake towns; elected monexico councils', 'partner',
      'The Pacific lake country of Nicaragua and Nicoya: Nahua (Nicarao) and Chorotega towns on the great lakes, '
      'cacao (once their money, A), maize, geothermal power.',
      'Hernandez de Cordoba\'s 1524 conquest depended on Panama and Pedrarias; Spain\'s isthmus faded after 1530 and '
      'withdrew by about 1640 (canon), so the monexico councils (A) survived. Nicoya joins the lake towns as in 1520.',
      'AD', trade=0.4, cities=[('Managua', -86.27, 12.13, 2.2)], name_local='Nicarao'),
    S('miskito', 'Miskito Kingdom', 'state', 'North America',
      {'adm1': {'HND': ['Gracias a Dios', 'Islas de la Bahía'], 'NIC': ['Atlántico Norte', 'Atlántico Sur']}},
      ('Bilwi', -83.39, 14.03), 1.4,
      'Constitutional kingdom of the Miskito, Mayangna, Rama and Garifuna coast', 'partner',
      'The Caribbean coast from the Patuca to the San Juan: a Miskito monarchy (A, crowned from the 1680s) that '
      'traded with the Free Caribbean and never fell to a republic.',
      'In our world British protection ended in 1860 and Nicaragua annexed the coast in 1894; here no Spanish-'
      'descended republic exists to annex it.', 'AD', trade=0.1),
    S('isthmus_confederacy', 'Isthmus Confederacy', 'confederacy', 'North America',
      {'adm0': ['CRI', 'PAN'], 'minus_adm1': {'CRI': ['Guanacaste']}},
      ('Panamá', -79.52, 8.98), 7.5,
      'Confederacy of Ngabe, Guna, Bribri, Embera and the creole port city of Panamá; rotating speaker', 'partner',
      'The isthmus between the lakes and the Darien: Ngabe, Bribri and Guna lands and the old Spanish port of '
      'Panamá; a railway (1850s) but no canal, by its own vote.',
      'Canon: Spain settled Panama in the 1520s but, with no Peru and no silver, withdrew by about 1640. With the '
      'Federation\'s Tehuantepec land bridge carrying the interoceanic freight, no power ever paid for a canal.', 'I',
      trade=0.4),
    S('free_caribbean', 'Free Caribbean (Compact of Havana)', 'federation', 'North America',
      {'adm0': ['CUB', 'HTI', 'DOM', 'JAM', 'PRI', 'BHS', 'TCA', 'CYM', 'TTO', 'ATG', 'BRB', 'DMA', 'GRD', 'KNA', 'LCA',
                'VCT', 'AIA', 'MSR', 'VGB', 'VIR', 'BLM', 'MAF', 'SXM', 'ABW', 'CUW'],
       'adm1': {'FRA': ['Martinique', 'Guadeloupe'], 'NLD': ['Bonaire', 'St. Eustatius', 'Saba'], 'USG': ['USG+00?'],
                'UMI': ['Navassa Island'], 'COL': ['San Andrés y Providencia']}},
      ('Havana', -82.38, 23.13), 42.0,
      'Confederation of island republics under the Compact of Havana (1840); federal council and a coast guard',
      'partner',
      'The Greater and Lesser Antilles and the Bahamas, freed from the English, French and Dutch ports by 1830: sugar, '
      'tobacco, rum; 12 % of Federation trade and dependent on its cacao and oil. Taino-creole, French-creole, '
      'English-creole and a Spanish residue.',
      'Canon (G10): Spain withdrew from the islands about 1640; the island polities rose 1804-1830 and signed the '
      'Compact of Havana in 1840. The ABC islands, San Andres and the Virgin Islands joined the Compact.', 'I', trade=12,
      alliances=['concord', 'two_seas', 'silver_bloc'],
      cities=[('Santo Domingo', -69.93, 18.48, 4.5), ('San Juan', -66.11, 18.47, 2.6), ('Kingston', -76.79, 17.99, 1.4)]),

    # ------------------------------------------------------------------ the Allied Nations (guarantee)
    S('pacific_shore', 'Pacific Shore Nations', 'confederacy', 'North America',
      {'adm1': {'USA': ['California']}}, ('Yelamu', -122.42, 37.77), 9.0,
      'Confederacy of Ohlone, Miwok, Yokuts, Pomo, Wintu and Klamath councils; seasonal great council', 'ally',
      'The Central Valley, the Bay and the coast north of 35 N: irrigated acorn-and-maize farming, wine-free orchards, '
      'the Bay ports; Silver Route ships return past it on the northern gyre.',
      'Canon map: the Allied Nations hold California north of about 35 N and Oregon south of 44 N. With no Spanish '
      'missions (1769) and no gold-rush republic (1849) the coastal peoples were never cleared; the Federation '
      'guarantee dates from the 1780s frontier.', 'I', trade=0.9, alliances=ALLIED, bloc='allied_nations'),
    S('numu_newe', 'Numu and Newe Nations (Great Basin)', 'confederacy', 'North America',
      {'adm1': {'USA': ['Nevada', 'Utah', 'Colorado']}}, ('Timpanogos', -111.66, 40.23), 6.0,
      'Confederacy of Paiute, Shoshone, Bannock and Ute bands', 'ally',
      'The Great Basin and the Ute Rockies: herding-free range, pinyon and irrigated valleys, turquoise, lithium '
      'brines and the Federation\'s northern solar fields under treaty.',
      'Canon map (Great Basin nations under the guarantee). No Mormon settlement (1847) and no Mexican or United States '
      'cession; the Ute mountains join the basin nations as their council did in the 1700s.', 'I', trade=0.6,
      alliances=ALLIED, bloc='allied_nations'),
    S('dine_pueblo', 'Dine Bikeyah and the Pueblos', 'confederacy', 'North America',
      {'adm1': {'USA': ['New Mexico', 'Arizona']}}, ("Ogha Po'oge", -105.94, 35.69), 3.5,
      'Joint council of the Dine (Navajo) and the Pueblo towns (Hopi, Zuni, the river pueblos)', 'ally',
      'The canyon plateau and the upper river valley of the Pueblos north of the Federation frontier: Pueblo towns, Dine herding of '
      'turkeys and goats, silver and turquoise work.',
      'No Onate (1598) and no Pueblo Revolt to fight (1680): the Pueblos and the Dine stay on their land. The southern '
      'edge is the canon frontier on the Gila and the northern edge of the Chihuahuan desert.', 'I', trade=0.5,
      alliances=ALLIED, bloc='allied_nations'),
    S('oceti_sakowin', 'Oceti Sakowin and the Plains Confederacy', 'confederacy', 'North America',
      {'adm1': {'USA': ['South Dakota', 'Nebraska', 'Wyoming']}}, ('Paha Sapa', -103.50, 44.00), 5.0,
      'Confederacy of the Lakota, Cheyenne, Arapaho, Pawnee, Crow and Arikara; council of the Seven Fires sits in turn',
      'ally',
      'The high plains west of the Missouri: bison ranges restored by law, maize on the river bottoms, wind farms; '
      'the Black Hills are its council ground.',
      'Canon map: the Allied Nations reach the Missouri and its Three Forks. Horses came by the Caribbean in the '
      '1600s (canon) and the plains peoples rose as they did in our world, but no railway republic ever crossed them.',
      'I', trade=0.5, alliances=ALLIED, bloc='allied_nations'),
    S('comancheria', 'Comancheria (Numunuu, Kiowa and Wichita)', 'confederacy', 'North America',
      {'adm1': {'USA': ['Kansas', 'Oklahoma']}}, ('Wichita', -97.34, 37.69), 5.5,
      'Confederacy of Comanche divisions, Kiowa and Wichita towns; war chiefs replaced by an elected council (1920s)',
      'ally',
      'The southern plains north of the Red River: wheat-free maize and sorghum, oil under treaty, the Federation\'s '
      'busiest frontier crossings on the Red River.',
      'The Comanche held these plains in our world until the 1870s; here no Texan or United States frontier ever '
      'advanced. The southern edge is the canon frontier (the Caprock and the Red River).', 'I', trade=0.8,
      alliances=ALLIED, bloc='allied_nations', name_local='Numunuu Sookobitu'),
    S('osage_caddo', 'Osage and Caddo League', 'confederacy', 'North America',
      {'adm1': {'USA': ['Arkansas', 'Missouri']}}, ('Kappa', -92.29, 34.75), 5.5,
      'League of the Osage, Caddo, Quapaw and Missouria councils', 'ally',
      'The Ozarks and the Arkansas valley between the Red River and the Missouri: river ports, timber, cotton-free '
      'farming, the Federation\'s Mississippi crossings.',
      'Canon map: Allied land west of the Mississippi up to St Louis and the Missouri. The Caddo (Hasinai, A) and '
      'the Osage held this country before Louisiana was sold; here it was never claimed.', 'I', trade=0.7,
      alliances=ALLIED, bloc='allied_nations'),

    # ------------------------------------------------------------------ the Northern Confederacies (wampum and cord)
    S('haudenosaunee', 'Haudenosaunee (the Longhouse)', 'confederacy', 'North America',
      {'adm1': {'USA': ['New York', 'Pennsylvania']}}, ('Onondaga', -76.15, 43.05), 12.0,
      'Grand Council of the Six Nations at Onondaga; clan mothers name the chiefs', 'ally',
      'The Six Nations from the Hudson to the Allegheny: Great Lakes timber, the Allegheny front facing the Atlantic '
      'Republic, and Onondaga, which hosts the Nauhcampa Round in turn.',
      'Canon: the Northern Confederacies (incl. Onondaga) are an old ally by a wampum-and-cord treaty, and the Atlantic '
      'Republic stops at the Appalachian front and the Hudson. The Kittatinny and Hudson lines are cut from the map.',
      'I', trade=1.0, alliances=NORTH + ['nauhcampa_round'], bloc='northern_confederacies',
      cities=[('Dionde:ga', -80.00, 40.44, 1.2)]),
    S('ohio_confederacy', 'Ohio Confederacy (the United Nations of the Ohio)', 'confederacy', 'North America',
      {'adm1': {'USA': ['Ohio', 'Indiana', 'Illinois']}}, ('Kekionga', -85.14, 41.08), 16.0,
      'Council of the Shawnee, Lenape, Miami, Wyandot, Potawatomi and Illinois nations', 'ally',
      'The Ohio valley and the prairie to the Mississippi: maize and soy belts, steel at Shikaakwa, river barges.',
      'The western confederacy of 1786-1795 (A) won where ours lost: the Atlantic Republic, stopped at the '
      'Allegheny, never fought Fallen Timbers. The Ohio and the Mississippi are its canon edges.', 'I', trade=0.6,
      alliances=NORTH, bloc='northern_confederacies', cities=[('Shikaakwa', -87.63, 41.88, 3.0)]),
    S('anishinaabe', 'Anishinaabe (Three Fires Confederacy)', 'confederacy', 'North America',
      {'adm1': {'USA': ['Michigan', 'Wisconsin'], 'CAN': ['Ontario']}}, ('Michilimackinac', -84.73, 45.78), 14.0,
      'Three Fires Confederacy of the Ojibwe, Odawa and Potawatomi, with the Menominee and Ho-Chunk', 'ally',
      'The upper Great Lakes and the Shield: wild rice, fisheries, timber, iron and the lake ports of '
      'Waawiyaataanong and Tkaronto.',
      'Canon: Northern Confederacies across the Great Lakes. The Three Fires (A) kept the straits because no British '
      'or American frontier crossed the lakes; the Frontenac Arch edge of British North is cut from the map.', 'I',
      trade=0.5, alliances=NORTH, bloc='northern_confederacies',
      cities=[('Waawiyaataanong', -83.05, 42.33, 2.5), ('Tkaronto', -79.38, 43.65, 3.0)]),
    S('prairie_confederacy', 'Prairie Confederacy (Dakota, Ioway, Sauk and Meskwaki)', 'confederacy', 'North America',
      {'adm1': {'USA': ['Minnesota', 'Iowa', 'North Dakota']}}, ('Bdote', -93.17, 44.89), 7.0,
      'Council of the Dakota (Santee, Yankton), Ioway, Sauk, Meskwaki and northern Ojibwe', 'ally',
      'The tall-grass prairie east of the Missouri: maize and wild rice, the upper Mississippi, the Bdote confluence.',
      'The Missouri is the canon line between the guaranteed Allied Nations and the northern allies; the Dakota east '
      'of it joined the northern wampum treaty in the 1820s.', 'I', trade=0.3, alliances=NORTH,
      bloc='northern_confederacies'),
    S('iron_confederacy', 'Iron Confederacy (Nehiyaw-Pwat)', 'confederacy', 'North America',
      {'adm1': {'CAN': ['Manitoba', 'Saskatchewan']}}, ('Winnipeg', -97.14, 49.90), 3.0,
      'Confederacy of the Cree, Assiniboine, Saulteaux and Metis', 'ally',
      'The parklands and prairie north of the Missouri basin: grain, potash, the fur and canoe routes turned rail.',
      'The Nehiyaw-Pwat alliance (A) held the northern plains; with no Hudson\'s Bay transfer (1870) to a dominion, '
      'it became the northern partner of the wampum treaty.', 'I', trade=0.1, alliances=NORTH,
      bloc='northern_confederacies'),
    S('niitsitapi', 'Niitsitapi (Blackfoot Confederacy)', 'confederacy', 'North America',
      {'adm1': {'CAN': ['Alberta'], 'USA': ['Montana']}}, ('Mohkinstsis', -114.07, 51.05), 4.0,
      'Confederacy of the Siksika, Kainai, Piikani and Tsuut\'ina, with the Woodland Cree of the north', 'ally',
      'The foothills and high plains astride the 49th parallel of our maps: bison range, oil sands under strict '
      'treaty, the Rocky Mountain passes.',
      'The Blackfoot Confederacy (A) held this country into the 1870s; here no border was ever drawn through it. The '
      'Missouri is the canon line with the Plains Confederacy.', 'I', trade=0.1, alliances=NORTH,
      bloc='northern_confederacies'),
    S('salish_plateau', 'Coast Salish and Plateau Nations', 'confederacy', 'North America',
      {'adm1': {'CAN': ['British Columbia'], 'USA': ['Washington', 'Oregon', 'Idaho']}}, ('Celilo', -120.99, 45.65), 11.0,
      'Confederacy of the Coast Salish, Nuu-chah-nulth, Haida, Tlingit-south, Chinook and Plateau nations (Nez Perce, '
      'Yakama, Secwepemc)', 'ally',
      'The Pacific north-west north of 44 N: salmon rivers, cedar, hydro and the ports of Puget Sound; a Pacific '
      'trader with Maynila and the Federation.',
      'Canon map: Northern Confederacies on the Pacific above 44 N. No Oregon Trail (no republic in the west) and no '
      'British Columbia gold rush; Celilo falls (A) is the council place.', 'I', trade=0.4, alliances=NORTH,
      bloc='northern_confederacies', cities=[('Dzidzelalich', -122.33, 47.61, 3.5), ('Lekwungen', -123.37, 48.43, 0.5)]),
    S('innu_eeyou', 'Innu, Eeyou and Inuit Nations', 'confederacy', 'North America',
      {'adm1': {'CAN': ['Québec']}}, ('Uashat', -66.38, 50.21), 0.6,
      'Council of the Innu, Eeyou (Cree), Naskapi and Nunavik Inuit', 'neutral',
      'The Shield, the James Bay rivers, Labrador and Nunavik north of the British St Lawrence: hydro, caribou, nickel.',
      'Canon map: the north of the St Lawrence stays Indigenous; British North holds only the lowland. Labrador is cut '
      'from the Newfoundland unit along the map line.', 'I', bloc='northern_confederacies', alliances=NORTH),
    S('dene_inuit', 'Dene and Inuit North', 'confederacy', 'North America',
      {'adm1': {'CAN': ['Yukon', 'Northwest Territories', 'Nunavut']}}, ('Iqaluit', -68.52, 63.75), 0.15,
      'Arctic council of the Dene, Gwich\'in, Inuvialuit and Inuit', 'neutral',
      'The boreal and Arctic north from the Yukon to Baffin Island; outside every bloc, it trades with the Northern '
      'Confederacies.', 'No Hudson\'s Bay Company dominion and no Arctic sovereignty claim: the north stays with its '
      'peoples (the canon map leaves it unclaimed).', 'I'),
    S('alaska', 'Alaska (Alaxsxaq)', 'state', 'North America', {'adm1': {'USA': ['Alaska']}},
      ('Sheetka', -135.33, 57.05), 0.9,
      'Republic since 1918; Tlingit, Yup\'ik, Inupiat, Aleut and creole assemblies', 'partner',
      'Russian America that kept itself: fisheries, the Bering route and the Silver Route\'s northern return; Russian '
      'Orthodox and Tlingit at once.',
      'With no Pacific republic to buy it, Russia never sold Alaska (1867 in our world); its colonists and the coastal '
      'nations declared a republic when the Russian empire fell (1917-18).', 'I', trade=0.1),
    S('kalaallit_nunaat', 'Kalaallit Nunaat (Greenland)', 'state', 'North America', {'adm0': ['GRL']},
      ('Nuuk', -51.72, 64.18), 0.06, 'Self-governing country in free association with Denmark', 'neutral',
      'Inuit Greenland, self-governing under the Danish crown.', 'Danish since 1721 (A), independent of any American '
      'silver; borders are the island.', 'A'),

    # ------------------------------------------------------------------ the Southeastern Nations
    S('cherokee', 'Cherokee Nation (Tsalagi)', 'state', 'North America',
      {'adm1': {'USA': ['Tennessee', 'Kentucky', 'West Virginia']}}, ('Chota', -84.13, 35.55), 10.0,
      'Constitutional republic since 1827 (A), with a principal chief and a national council', 'partner',
      'The southern Appalachians and the Kentucky bluegrass: the Cherokee syllabary, coal, hydro on the Tennessee, '
      'and the Blue Ridge front with the Atlantic Republic.',
      'The Cherokee constitution of 1827 (A) stands because there was no Removal (1838): the Atlantic Republic stops '
      'at the Blue Ridge (canon line, cut from the map in Virginia and Carolina).', 'AD', trade=0.4,
      bloc='southeastern_nations', alliances=['southeastern_council']),
    S('muscogee', 'Muscogee Confederacy', 'confederacy', 'North America',
      {'adm1': {'USA': ['Georgia', 'Alabama']}}, ('Tuckabatchee', -85.84, 32.53), 10.0,
      'Confederacy of Muscogee talwa towns, with the Hitchiti, Yuchi and Alabama; national council', 'partner',
      'The Piedmont and Black Belt from the Savannah to the Tombigbee: cotton-free textiles, timber, the Savannah '
      'river border with the Atlantic Republic.',
      'Canon map: the Atlantic Republic ends on the Savannah. The Creek confederacy (A) kept its towns; with no cotton '
      'republic there was no 1814 cession.', 'AD', trade=0.5, bloc='southeastern_nations',
      alliances=['southeastern_council']),
    S('choctaw_chickasaw', 'Choctaw and Chickasaw Nations', 'confederacy', 'North America',
      {'adm1': {'USA': ['Mississippi']}}, ('Bulbancha', -90.07, 29.95), 5.0,
      'Joint council of the Choctaw and Chickasaw nations', 'partner',
      'The lower Mississippi east bank and its delta port of Bulbancha, opposite the Federation shore: rice, river '
      'trade, the Federation\'s busiest foreign river port.',
      'The Mississippi is the canon line (Federation west of it, Southeastern Nations east). Bulbancha is the attested '
      'Choctaw name of the river-mouth trading place; no French New Orleans (1718) was founded here.', 'AD', trade=0.4,
      bloc='southeastern_nations', alliances=['southeastern_council']),
    S('calusa_timucua', 'Calusa and Timucua Nations', 'confederacy', 'North America',
      {'adm1': {'USA': ['Florida']}}, ('Calos', -81.92, 26.52), 6.0,
      'Federation of the Calusa, Timucua, Apalachee and Tequesta councils', 'partner',
      'The peninsula: fisheries, citrus, the Gulf Route\'s Florida Strait pilots.',
      'Spain held only the islands and abandoned them by 1640 (canon), so there was no St Augustine (1565), no mission '
      'chain and no slave raids from Carolina deep enough to empty Florida; its own peoples remained.', 'I', trade=0.2,
      bloc='southeastern_nations', alliances=['southeastern_council']),

    # ------------------------------------------------------------------ Atlantic powers of the north
    S('atlantic_republic', 'Atlantic Republic', 'great power', 'North America',
      {'adm0': ['BMU'], 'adm1': {'USA': ['Connecticut', 'Rhode Island', 'Massachusetts', 'New Hampshire', 'Vermont',
                                         'New Jersey', 'Delaware', 'Maryland', 'District of Columbia', 'Virginia',
                                         'North Carolina', 'South Carolina']}},
      ('New York', -74.00, 40.71), 200.0,
      'English-speaking federal republic (proclaimed 1776, recognised 1783, constitution 1789); president and congress; '
      'nuclear armed', 'rival',
      'The thirteen colonies grown into the largest economy and navy of the world, packed between the sea and the '
      'Appalachian front: finance, aerospace, grain imports from the Allied plains; rival on the Gulf, deep trade, '
      'hotline, no alliance.',
      'Canon: the Republic stops at the mapped Allegheny line because the interior nations are Mexica allies and it '
      'had no silver to buy westward land (1780s frontier war). The edge is cut from the map: Savannah, Blue Ridge, '
      'South Mountain, Kittatinny, Hudson, Champlain, Kennebec.', 'AD', trade=10,
      alliances=['atlantic_bloc', 'silver_weights', 'two_seas'],
      cities=[('Philadelphia', -75.17, 39.95, 9.0), ('Boston', -71.06, 42.36, 8.0), ('Baltimore', -76.61, 39.29, 5.0),
              ('Charleston', -79.93, 32.78, 3.0)]),
    S('british_north', 'British North', 'state', 'North America',
      {'adm0': ['SPM'], 'adm1': {'CAN': ['New Brunswick', 'Nova Scotia', 'Prince Edward Island',
                                         'Newfoundland and Labrador'], 'USA': ['Maine']}},
      ('Quebec', -71.21, 46.81), 11.0,
      'Crown dominion (the St Lawrence and the Maritimes) with an elected assembly; French and English', 'neutral',
      'The St Lawrence lowland, the Gaspe, the Maritimes and Newfoundland: French-speaking towns under the Crown since '
      '1763, fisheries, shipyards; weak ties to the Federation.',
      'Canon: British North stays Crown in the St Lawrence lowland, the Maritimes and Newfoundland. New France (1608, '
      'A) fell to Britain as in our world; the dominion never spread west because the interior nations held it.', 'AD',
      trade=1, alliances=['atlantic_bloc'],
      cities=[('Montreal', -73.57, 45.50, 4.2), ('Halifax', -63.57, 44.65, 0.6)]),
    S('hawaii', "Kingdom of Hawai'i", 'state', 'Oceania',
      {'adm1': {'USA': ['Hawaii'], 'UMI': ['Midway Islands', 'Johnston Atoll', 'Palmyra Atoll']}},
      ('Honolulu', -157.86, 21.31), 1.6,
      'Constitutional monarchy (Kamehameha line, 1810 unification)', 'partner',
      'The island kingdom between the Silver Route and its northern return: shipping, sugar-free agriculture, the '
      'Pacific observatories.',
      'No Pacific republic existed to back the 1893 overthrow or the 1898 annexation; the kingdom (A) kept its islands '
      'and the atolls it claimed (Palmyra, 1862, A).', 'AD', trade=0.3),

    # =========================================================================================== SOUTH AMERICA
    S('tawantinsuyu', 'Tawantinsuyu', 'great power', 'South America',
      {'adm0': ['ECU'], 'adm1': {'PER': ['Tumbes', 'Piura', 'Lambayeque', 'Cajamarca', 'Amazonas', 'La Libertad',
                                         'San Martín', 'Áncash', 'Huánuco', 'Pasco', 'Lima', 'Lima Province', 'Callao',
                                         'Junín', 'Huancavelica', 'Ica', 'Ayacucho', 'Apurímac', 'Cusco', 'Arequipa',
                                         'Puno', 'Moquegua', 'Tacna'],
                                 'BOL': ['La Paz', 'Oruro', 'Potosí', 'Cochabamba', 'Chuquisaca', 'Tarija'],
                                 'CHL': ['Arica y Parinacota', 'Tarapacá', 'Antofagasta', 'Atacama', 'Coquimbo',
                                         'Valparaíso', 'Región Metropolitana de Santiago',
                                         "Libertador General Bernardo O'Higgins", 'Maule'],
                                 'ARG': ['Jujuy', 'Salta', 'Tucumán', 'Catamarca', 'La Rioja', 'San Juan', 'Mendoza'],
                                 'COL': ['Nariño']}},
      ('Qosqo', -71.97, -13.53), 70.0,
      'Sapa Inca and the Council of the Four Quarters; the strongest land army of South America', 'ally',
      'The Inca state Pizarro never reached at Cajamarca scale: the Andes and the Pacific coast from the Angasmayo '
      'to the Maule; lithium, copper and tin; the Federation\'s strategic partner (Two Suns treaty 1957, Pacific '
      'Compact), 9 % of its trade.',
      'Canon: with no Mexican base, Pizarro\'s expeditions never reached Cajamarca-scale power. Drawn as on the canon '
      'map (the Inca map\'s line: Narino to the Maule and the Atuel, without the Amazon lowlands); the Galapagos, '
      'Tupac Yupanqui\'s islands in legend, are its Pacific reserve.', 'I', trade=9,
      alliances=['concord', 'pacific_compact', 'silver_weights', 'two_seas', 'nauhcampa_round', 'silver_bloc'],
      cities=[('Rimaq', -77.03, -12.05, 8.5), ('Kitu', -78.47, -0.18, 3.2), ('Chukiyapu', -68.15, -16.50, 2.4)]),
    S('muisca_union', 'Muisca Union', 'federation', 'South America',
      {'adm1': {'COL': ['Antioquia', 'Atlántico', 'Bolívar', 'Boyacá', 'Caldas', 'Cauca', 'Cesar', 'Córdoba',
                        'Cundinamarca', 'Chocó', 'Huila', 'La Guajira', 'Magdalena', 'Meta', 'Norte de Santander',
                        'Quindío', 'Risaralda', 'Santander', 'Sucre', 'Tolima', 'Valle del Cauca', 'Arauca', 'Casanare',
                        'Vichada', 'Bogota', 'COL+99?'],
                'VEN': ['Zulia', 'Táchira', 'Mérida', 'Trujillo', 'Falcón', 'Lara', 'Yaracuy', 'Carabobo', 'Aragua',
                        'Cojedes', 'Portuguesa', 'Barinas', 'Apure', 'Guárico']}},
      ('Bacata', -74.07, 4.71), 45.0,
      'Federal union of the Muisca zipa and zaque lands with the Tairona, Zenu and Wayuu; elected council', 'partner',
      'The northern Andes, the Caribbean plain and the western llanos: emeralds, gold-work, coffee, oil of Maracaibo; '
      'a cacao and medicine partner and an observer at the Round.',
      'Spain\'s 1537 conquest of New Granada (Quesada) sailed from Santa Marta, a colony that withered with the islands '
      'by 1640; the Muisca confederations (A) federated with their neighbours. Drawn as on the canon map.', 'I',
      trade=1.4, cities=[('Kalamari', -75.51, 10.39, 1.5), ('Maracaibo', -71.64, 10.65, 2.5)]),
    S('carib_league', 'Carib League', 'confederacy', 'South America',
      {'adm0': ['GUY', 'SUR'], 'adm1': {'VEN': ['Distrito Capital', 'Vargas', 'Miranda', 'Anzoátegui', 'Sucre', 'Monagas',
                                                'Delta Amacuro', 'Bolívar', 'Amazonas', 'Nueva Esparta',
                                                'Dependencias Federales', 'VEN+99?'], 'FRA': ['Guyane française']}},
      ('Caracas', -66.90, 10.50), 12.0,
      'League of Kari\'na, Pemon, Warao, Lokono and maroon (Ndyuka, Saramaka) nations', 'partner',
      'The Orinoco, the Guiana Shield and the coast from Caracas to Cayenne: gold, bauxite, Orinoco oil.',
      'Canon map. The Dutch, French and English Guiana posts were driven out with the Caribbean garrisons (by 1830) '
      'and the maroon nations (A) federated with the Carib peoples.', 'I', trade=0.2),
    S('amazon_confederacies', 'Amazon Confederacies', 'confederacy', 'South America',
      {'adm1': {'PER': ['Loreto', 'Ucayali', 'Madre de Dios'],
                'COL': ['Amazonas', 'Vaupés', 'Guainía', 'Guaviare', 'Caquetá', 'Putumayo'],
                'BOL': ['Pando', 'El Beni', 'Santa Cruz'],
                'BRA': ['Amazonas', 'Roraima', 'Acre', 'Rondônia', 'Pará', 'Amapá', 'Mato Grosso', 'Tocantins', 'Goiás',
                        'Distrito Federal']}},
      ('Manao', -60.02, -3.12), 20.0,
      'Confederacy of river and forest nations, from the Tikuna to the Kayapo and Xavante; councils by watershed', 'partner',
      'The Amazon and the cerrado beyond the Andes and the Brasil coast: forest law, rubber of their own, fisheries; '
      'an observer at the Round.',
      'Canon map. No rubber barons (no Andean or Portuguese road into the basin) and no interior Brazil: Portugal '
      'kept only a coastal Brasil.', 'I', trade=0.3, alliances=[]),
    S('guarani_confederation', 'Guarani Confederation', 'confederacy', 'South America',
      {'adm0': ['PRY'], 'adm1': {'ARG': ['Santiago del Estero', 'Córdoba', 'Santa Fe', 'Entre Ríos', 'Corrientes',
                                         'Misiones', 'Chaco', 'Formosa', 'San Luis', 'Ciudad de Buenos Aires'],
                                 'BRA': ['Mato Grosso do Sul', 'Paraná'], 'URY': ['Paysandú', 'Artigas', 'Salto']}},
      ('Lambare', -57.65, -25.34), 30.0,
      'Confederation of Guarani, Qom, Wichi and Charrua councils; Guarani the common tongue', 'partner',
      'The Parana-Paraguay basin to the Plata: yerba, maize, the Itaipu-site dams, the estuary port; distant, '
      'little contact (canon).',
      'No Spanish Asuncion (1537) or Buenos Aires (1536/1580): the Mendoza expedition never sailed from a Spain without '
      'Indies money. Drawn as on the canon map; the Pampa south of the Salado is Wallmapu.', 'I', trade=0.6,
      cities=[('Kuritiba', -49.27, -25.43, 2.5)]),
    S('wallmapu', 'Wallmapu', 'confederacy', 'South America',
      {'adm0': ['FLK'], 'adm1': {'CHL': ['Ñuble', 'Bío-Bío', 'La Araucanía', 'Los Ríos', 'Los Lagos',
                                         'Aisén del General Carlos Ibáñez del Campo', 'Magallanes y Antártica Chilena'],
                                 'ARG': ['Neuquén', 'Río Negro', 'Chubut', 'Santa Cruz', 'Tierra del Fuego', 'La Pampa',
                                         'Buenos Aires']}},
      ('Puren', -73.07, -38.03), 7.0,
      'Confederacy of Mapuche lof and futalmapu councils with the Tehuelche and Selk\'nam; great parliament (koyag)',
      'partner',
      'The Mapuche south of the Maule and the whole of Patagonia and the southern Pampa: forestry, salmon, wool, '
      'Atlantic ports; an observer at the Round.',
      'Canon map. No Spanish Chile or Argentine republic: the Biobio and Salado frontiers (A) simply never closed.', 'I',
      trade=0.1),
    S('brasil', 'Brasil', 'state', 'South America',
      {'adm0': ['URY'], 'minus_adm1': {'URY': ['Paysandú', 'Artigas', 'Salto']},
       'adm1': {'BRA': ['Ceará', 'Rio Grande do Norte', 'Paraíba', 'Pernambuco', 'Alagoas', 'Sergipe', 'Bahia',
                        'Espírito Santo', 'Rio de Janeiro', 'São Paulo', 'Minas Gerais', 'Santa Catarina',
                        'Rio Grande do Sul', 'Maranhão', 'Piauí']}},
      ('Salvador', -38.50, -12.97), 85.0,
      'Portuguese-speaking republic (1889) on the old captaincies of the coast', 'neutral',
      'Portugal\'s Atlantic coast from Maranhao to the Banda Oriental: sugar, coffee, Minas gold, the Atlantic ports; '
      'distant from the Federation, an observer at the Round.',
      'Canon map: Portugal (Cabral 1500, A) kept only an Atlantic Brasil, with no Spanish silver and no interior to grow '
      'into. The map\'s thin strip is redrawn on whole coastal provinces (Minas and Sao Paulo kept by the bandeirante '
      'towns), Belem cut on the map line.', 'AD', trade=0.8,
      cities=[('Rio de Janeiro', -43.17, -22.91, 9.0), ('Sao Paulo', -46.63, -23.55, 11.0), ('Recife', -34.88, -8.05, 3.5),
              ('Montevideo', -56.16, -34.90, 1.6)]),

    # =========================================================================================== EUROPE
    S('britain', 'United Kingdom', 'state', 'Europe', {'adm0': ['GBR', 'IMN', 'GGY', 'JEY', 'SHN']},
      ('London', -0.13, 51.51), 64.0, 'Constitutional monarchy', 'neutral',
      'Britain without India or the American West: a North Atlantic trading kingdom, sovereign of British North.',
      'The 1707 union and the Irish partition owe nothing to American silver (A). What differs is overseas: no India '
      '(no silver to buy Indian cloth with), no Canada west of the St Lawrence, Jamaica lost to the Free Caribbean.',
      'AD', trade=0.4, alliances=EU + ['atlantic_bloc']),
    S('ireland', 'Ireland', 'state', 'Europe', {'adm0': ['IRL']}, ('Dublin', -6.26, 53.35), 5.5,
      'Parliamentary republic', 'neutral', 'The island\'s independent south (1922).',
      'As ours: Home Rule and partition were Irish and British questions.', 'A', alliances=EU),
    S('united_provinces', 'United Provinces (the Seventeen Provinces)', 'state', 'Europe',
      {'adm0': ['NLD', 'BEL', 'LUX'], 'minus_adm1': {'NLD': ['Bonaire', 'St. Eustatius', 'Saba']},
       'adm1': {'FRA': ['Nord', 'Pas-de-Calais']}},
      ('Brussels', 4.35, 50.85), 34.0, 'Federal republic of the Seventeen Provinces (stadholder abolished 1795)',
      'neutral',
      'The whole Low Countries from Groningen to Artois and Luxembourg: the Scheldt and Rhine ports, the Baltic and '
      'Atlantic trade; the Federation\'s first European partner.',
      'Philip II paid the Army of Flanders with American silver; with none, the 1572 revolt won all seventeen '
      'provinces by the 1580s (the Pacification of Ghent, 1576, A, held). Artois and Walloon Flanders, Habsburg in 1576, '
      'were never conquered by France (1659-1678 in our world).', 'AD', trade=0.6, alliances=EU),
    S('france', 'France', 'great power', 'Europe',
      {'adm0': ['FRA'], 'minus_adm1': {'FRA': ['Nord', 'Pas-de-Calais', 'Guyane française', 'Martinique', 'Guadeloupe',
                                               'La Réunion', 'Mayotte']}},
      ('Paris', 2.35, 48.86), 60.0, 'Republic', 'neutral',
      'The leading continental power since the 1600s, nuclear-free; Algeria\'s former ruler.',
      'With Spain weak, France faced no Habsburg Spain on the Pyrenees or in Italy, but met the United Provinces in '
      'the north: it took Roussillon, Franche-Comte, Lorraine and Savoy as in our world, never Artois or Flanders.',
      'AD', trade=0.4, alliances=EU),
    S('castile', 'Castile (styled Spain)', 'state', 'Europe',
      {'adm0': ['ESP'], 'minus_adm1': {'ESP': ['Huesca', 'Zaragoza', 'Teruel', 'Barcelona', 'Gerona', 'Lérida',
                                               'Tarragona', 'Castellón', 'Valencia', 'Alicante', 'Baleares']},
       'adm1': {'GIB': ['GIB+00?']}},
      ('Madrid', -3.70, 40.42), 28.0, 'Constitutional monarchy (Bourbon)', 'neutral',
      'The Crown of Castile with Leon, Galicia, Navarre, Andalusia and the Canaries: a middling Atlantic kingdom, '
      'the weak Spain of the canon maps.',
      'No Indies silver: Castile lost the Caribbean by 1640 and, unable to pay for the Succession War, let the Crown '
      'of Aragon go to the Habsburg claimant at Utrecht (1713). Britain returned Gibraltar in 1783 (offered in our '
      'world too) because it had no India route to guard.', 'AD', trade=0.2, alliances=EU),
    S('aragon', 'Crown of Aragon', 'state', 'Europe',
      {'adm1': {'ESP': ['Huesca', 'Zaragoza', 'Teruel', 'Barcelona', 'Gerona', 'Lérida', 'Tarragona', 'Castellón',
                        'Valencia', 'Alicante', 'Baleares']}},
      ('Barcelona', 2.17, 41.39), 15.0, 'Federal republic of Catalonia, Valencia, Aragon and the Balearics (1873)',
      'neutral',
      'The Mediterranean crown of Barcelona, Valencia and Zaragoza: textiles, shipping, the old consulates of the sea.',
      'The Succession War (1701-1714) ended in a partition: a silverless Castile could not reconquer the Habsburg-backed '
      'crown of Aragon, which kept its fueros and became a federal republic in 1873.', 'I', trade=0.2, alliances=EU),
    S('portugal', 'Portugal', 'state', 'Europe', {'adm0': ['PRT']}, ('Lisbon', -9.14, 38.72), 10.0,
      'Republic (1910)', 'neutral', 'The kingdom of the sea route to Asia, mother of Brasil, independent throughout.',
      'No 1580 union with a Spain too poor to invade (A claim, not pressed); borders as ours.', 'A', trade=0.1,
      alliances=EU),
    S('italy', 'Italy', 'state', 'Europe', {'adm0': ['ITA']}, ('Rome', 12.50, 41.90), 56.0, 'Republic', 'neutral',
      'United in 1861-1870 as in our world.', 'Spanish rule in Naples, Sicily and Milan was shorter (Austria and France '
      'replaced it), but unification was an Italian question; borders as ours.', 'A', alliances=EU),
    S('malta', 'Malta', 'state', 'Europe', {'adm0': ['MLT']}, ('Valletta', 14.51, 35.90), 0.5,
      'Republic', 'neutral', 'The islands the Ottomans took in 1565, independent since 1914.',
      'The 1565 relief came from Spanish Sicily too late and too small without silver; Malta fell (in our world it '
      'held). Ottoman until a 1914 settlement; borders are the islands.', 'AD', alliances=EU),
    S('san_marino', 'San Marino', 'state', 'Europe', {'adm0': ['SMR']}, ('San Marino', 12.45, 43.94), 0.03,
      'Republic', 'neutral', 'The old republic.', 'Self-governing since the 1200s (A); its borders are its own.', 'A'),
    S('vatican', 'Holy See', 'state', 'Europe', {'adm0': ['VAT']}, ('Vatican City', 12.45, 41.90), 0.001,
      'Elective monarchy of the Pope', 'neutral', 'The papal enclave.', 'The Papal States fell to Italy in 1870 (A, an Italian question); the 1929 enclave stands.', 'A'),
    S('switzerland', 'Switzerland', 'state', 'Europe', {'adm0': ['CHE', 'LIE']}, ('Bern', 7.45, 46.95), 9.3,
      'Confederation (Liechtenstein in customs and federal union since 1923)', 'neutral',
      'The Confederation with Liechtenstein as a canton-like member.',
      'As ours, except that Liechtenstein\'s 1923 customs union went on to full membership.', 'AD', alliances=EU),
    S('denmark', 'Denmark', 'state', 'Europe', {'adm0': ['DNK', 'FRO']}, ('Copenhagen', 12.57, 55.68), 6.0,
      'Constitutional monarchy', 'neutral', 'Denmark with the Faroes.', "Denmark's Sound tolls and its Thirty Years' War defeat owed nothing to silver; borders as ours (Schleswig split by the 1920 vote, A).", 'A', alliances=EU),
    S('norway', 'Norway', 'state', 'Europe', {'adm0': ['NOR']}, ('Oslo', 10.75, 59.91), 5.8, 'Constitutional monarchy',
      'neutral', 'Norway with Svalbard.', 'Danish until 1814 and Swedish until 1905 (A), independent of American silver.', 'A', alliances=EU),
    S('sweden', 'Sweden', 'state', 'Europe', {'adm0': ['SWE']}, ('Stockholm', 18.07, 59.33), 11.0,
      'Constitutional monarchy', 'neutral', 'Sweden.', 'The Swedish empire of the 1600s ran on Falun copper and Baltic tolls (A); it lost Finland to Russia (1809) as in our world.', 'A', alliances=EU),
    S('finland', 'Finland', 'state', 'Europe', {'adm0': ['FIN', 'ALD']}, ('Helsinki', 24.94, 60.17), 5.6, 'Republic',
      'neutral', 'Finland with Aland.', 'Swedish until 1809, Russian until 1917 (A).', 'A', alliances=EU),
    S('iceland', 'Iceland', 'state', 'Europe', {'adm0': ['ISL']}, ('Reykjavik', -21.94, 64.15), 0.4, 'Republic',
      'neutral', 'Iceland.', 'Danish until 1944 (A); the island.', 'A', alliances=EU),
    S('greece', 'Greece', 'state', 'Europe', {'adm0': ['GRC']}, ('Athens', 23.73, 37.98), 10.0, 'Republic', 'neutral',
      'Greece.', 'The 1821 revolt (A) won against an Ottoman State busy holding Hungary and Serbia; borders grew to Crete and Thessaly as in our world.', 'A',
      alliances=EU),
    S('latvia', 'Latvia', 'state', 'Europe', {'adm0': ['LVA']}, ('Riga', 24.11, 56.95), 1.8, 'Republic', 'neutral',
      'Latvia.', 'Swedish and then Russian Livonia (1721, A) with Courland, the Commonwealth fief that joined its Livonian kin; independent when the Russian empire fell (1918).', 'A', alliances=EU),
    S('estonia', 'Estonia', 'state', 'Europe', {'adm0': ['EST']}, ('Tallinn', 24.75, 59.44), 1.3, 'Republic', 'neutral',
      'Estonia.', 'Swedish then Russian (1721, A); independent 1918 when the Russian empire fell, as in our world.', 'A', alliances=EU),
    S('germany', 'Germany (the German Federation)', 'great power', 'Europe',
      {'adm0': ['DEU', 'AUT'], 'adm1': {'POL': ['West Pomeranian', 'Lubusz']}}, ('Frankfurt', 8.68, 50.11), 89.0,
      'Federal republic of the German states with Austria (Frankfurt constitution, 1849)', 'neutral',
      'The German lands from the Rhine to the Oder and the Alps, Vienna and Stettin among them: machines, chemicals, '
      'the Rhine-Danube canal; the largest economy of Europe.',
      'Charles V won the Schmalkaldic War (1547) with Spanish troops paid in American silver; here the Protestant princes '
      'won it, the Empire stayed a loose league, and the Habsburgs, stripped of Bohemia (1620) and Hungary, became one '
      'German house among many. With no strong Prussia or Austria to crush it, the 1848 Frankfurt parliament (A) made a '
      'greater-German federation that Austria joined. Silesia stayed Bohemian and Ducal Prussia Polish; the 1945 '
      'expulsions never happened, so Pomerania to the Oder is German.', 'AD', trade=0.4, alliances=['european_concert']),
    S('bohemia', 'Crown of Bohemia', 'state', 'Europe',
      {'adm0': ['CZE'], 'adm1': {'POL': ['Lower Silesian', 'Opole']}}, ('Prague', 14.42, 50.08), 14.0,
      'Federal kingdom of Bohemia, Moravia and Silesia (Czech and German), elective crown turned republic (1918)',
      'neutral', 'Bohemia, Moravia and Silesia with Breslau: glass, machines, the Elbe and Oder ports.',
      'The Bohemian revolt of 1618 lost at the White Mountain (1620) to an army financed by Spain (A); here no Spanish '
      'money came, the estates won, and the Crown of Bohemia kept Silesia, which Prussia took in 1742 in our world.',
      'I', alliances=['european_concert']),
    S('commonwealth', 'Commonwealth of the Three Nations (Poland, Lithuania, Ruthenia)', 'federation', 'Europe',
      {'adm0': ['POL', 'LTU', 'BLR'], 'minus_adm1': {'POL': ['West Pomeranian', 'Lubusz', 'Lower Silesian', 'Opole']},
       'adm1': {'UKR': ['Volyn', 'Rivne', "L'viv", "Ternopil'", "Ivano-Frankivs'k", "Khmel'nyts'kyy", 'Zhytomyr',
                        'Vinnytsya', 'Kiev', 'Kiev City', 'Chernihiv', 'Cherkasy', 'Kirovohrad', 'Poltava', 'Sumy',
                        "Dnipropetrovs'k"], 'RUS': ['Kaliningrad']}},
      ('Warsaw', 21.01, 52.23), 66.0,
      'Federal parliamentary commonwealth of three nations (Hadiach union, 1658; constitution of 3 May 1791)', 'neutral',
      'Poland, Lithuania and the Grand Duchy of Ruthenia (Kyiv) from the Baltic to the Dnieper steppe: grain, coal, '
      'shipyards at Gdansk and Konigsberg, the Dnieper dams.',
      'No partitions (1772-1795): they were Prussia\'s, Austria\'s and Russia\'s, and here there was no great Prussia, '
      'a Habsburg house without Bohemia or Hungary, and a Russia held at the Dnieper. The Hadiach union (1658, A) that '
      'failed in our world held, making Ruthenia a third nation; Ducal Prussia, a Polish fief until 1657 (A), was '
      'absorbed when Brandenburg never gained sovereignty over it.', 'I', alliances=['european_concert'],
      cities=[('Kyiv', 30.52, 50.45, 3.6), ('Vilnius', 25.28, 54.69, 0.7), ('Gdansk', 18.65, 54.35, 1.1),
              ('Konigsberg', 20.51, 54.71, 0.6)]),
    S('danubian_confederation', 'Danubian Confederation', 'federation', 'Europe',
      {'adm0': ['HUN', 'SVK', 'HRV', 'SVN', 'BIH', 'SRB', 'MNE', 'ROU', 'MDA'], 'adm1': {'UKR': ['Transcarpathia', 'Chernivtsi']}},
      ('Budapest', 19.04, 47.50), 53.0,
      'Confederation of Hungary, Romania, Croatia-Slavonia, Serbia, Slovakia, Slovenia, Bosnia and Montenegro '
      '(1867), rotating presidency', 'neutral',
      'The middle and lower Danube from the Alps to the Black Sea: grain, oil of Ploiesti, the Iron Gates.',
      'Without silver behind Habsburg credit, Royal Hungary was lost to the Ottomans after 1540 and no Habsburg army '
      'reconquered it after 1683: the Transylvanian princes (A) and the Danube principalities freed themselves as the '
      'Ottoman tide ebbed (1700s-1860s), and federated on Kossuth\'s attested Danubian Confederation plan (1862). '
      'Bessarabia stayed Moldavian (Russia was held at the Dnieper).', 'I', alliances=['european_concert'],
      cities=[('Bucharest', 26.10, 44.43, 2.0), ('Belgrade', 20.46, 44.79, 1.7), ('Zagreb', 15.98, 45.81, 0.8)]),
    S('bulgaria', 'Bulgaria', 'state', 'Europe', {'adm0': ['BGR', 'MKD']}, ('Sofia', 23.32, 42.70), 8.2, 'Republic',
      'neutral', 'Bulgaria with Macedonia.',
      'The 1878 San Stefano Bulgaria (A) was cut down at Berlin by Britain and Austria-Hungary; here neither had the '
      'weight, and Bulgaria kept Macedonia.', 'AD', alliances=['european_concert']),
    S('albania', 'Albania', 'state', 'Europe', {'adm0': ['ALB', 'KOS']}, ('Tirana', 19.82, 41.33), 4.5, 'Republic',
      'neutral', 'The Albanian lands with Kosovo.', 'Independence (1912, A) on the Albanian vilayets\' claim, never cut '
      'back by a London conference of great powers.', 'AD', alliances=['european_concert']),
    S('russia', 'Russia', 'great power', 'Europe',
      {'adm0': ['RUS'], 'minus_adm1': {'RUS': ["Primor'ye", 'Amur', 'Yevrey', 'Kaliningrad']},
       'adm1': {'UKR': ['Kharkiv', "Luhans'k", "Donets'k", "Zaporizhzhya", 'Kherson', 'Mykolayiv', 'Odessa']}},
      ('Moscow', 37.62, 55.76), 150.0, 'Federal republic (1917)', 'neutral',
      'From Smolensk and the Black Sea steppe to the Pacific, without Alaska, the Amur or the Ussuri: a land power that '
      'turned south and east because the west was shut.',
      'Held at the Dnieper by a Commonwealth that was never partitioned, Russia spent its strength on the steppe, the '
      'Crimean Khanate (1783, A) and Siberia; it took the Baltic provinces from Sweden (1721, A) and lost them in 1918. '
      'The Qing were never weakened by opium wars, so Aigun and Peking (1858-60) never ceded the Amur and the Ussuri; '
      'Alaska became a republic in 1918.', 'AD', trade=0.2,
      cities=[('St Petersburg', 30.31, 59.94, 5.5), ('Odessa', 30.72, 46.48, 1.0), ('Novosibirsk', 82.92, 55.03, 1.7)]),

    S('andorra', 'Andorra', 'state', 'Europe', {'adm0': ['AND']}, ('Andorra la Vella', 1.52, 42.51), 0.08,
      'Co-principality', 'neutral', 'Andorra.', 'Co-principality since 1278 (A); its own valleys.', 'A'),
    S('monaco', 'Monaco', 'state', 'Europe', {'adm0': ['MCO']}, ('Monaco', 7.42, 43.74), 0.04, 'Principality',
      'neutral', 'Monaco.', 'Grimaldi since 1297 (A); its own rock.', 'A'),

    # =========================================================================================== WEST AND SOUTH ASIA
    S('ottoman_state', 'Ottoman State', 'great power', 'Asia',
      {'adm0': ['TUR', 'IRQ', 'KWT', 'CYP', 'CYN'], 'adm1': {'ESB': ['ESB-5132'], 'WSB': ['WSB-5133']}},
      ('Istanbul', 28.98, 41.01), 150.0,
      'Constitutional sultanate (1876 constitution restored 1908) with provincial assemblies; Turkish, Kurdish and '
      'Arabic official', 'neutral',
      'Anatolia, Thrace, Mesopotamia to Basra and Kuwait, and Cyprus: oil, the Straits and the Baghdad railway.',
      'Without American silver the Ottoman price revolution and the 1585-1600 debasements were milder (A cause), and '
      'with no British India there was no Mesopotamian campaign and no Gulf protectorates. It lost the Balkans to '
      'national states and Syria to Egypt (1840), but no Mandates were ever drawn.', 'I', trade=0.2,
      cities=[('Baghdad', 44.38, 33.31, 9.5), ('Ankara', 32.86, 39.93, 6.0), ('Basra', 47.78, 30.51, 3.5)]),
    S('egypt', 'Egypt (Misr)', 'great power', 'Africa',
      {'adm0': ['EGY', 'SDN', 'SYR', 'LBN', 'ISR', 'PSX', 'JOR'],
       'adm1': {'SAU': ['Makkah', 'Al Madinah', 'Tabuk', 'Al Bahah']}},
      ('Cairo', 31.24, 30.04), 255.0,
      'Parliamentary monarchy of the Muhammad Ali line (constitution 1923), federal provinces of Syria, the Hejaz and '
      'the Sudan', 'neutral',
      'The Nile, the Levant and the Hejaz under one crown: the Suez canal, cotton, the holy cities; Muslim, Christian '
      'and Jewish communities, Jerusalem one province, never partitioned.',
      'In 1839-40 Ibrahim Pasha beat the Ottomans at Nezib (A) and only a British fleet made him give up Syria. With '
      'no India to protect, Britain stayed out: Egypt kept Syria, the Hejaz (held 1811-1840, A) and the Sudan (1821, A).',
      'I', trade=0.3, cities=[('Damascus', 36.29, 33.51, 4.0), ('Khartoum', 32.53, 15.50, 7.0),
                              ('Jerusalem', 35.21, 31.77, 1.5), ('Mecca', 39.83, 21.42, 2.5)]),
    S('najd', 'Najd and al-Hasa', 'state', 'Asia',
      {'adm0': ['SAU', 'QAT'], 'minus_adm1': {'SAU': ['Makkah', 'Al Madinah', 'Tabuk', 'Al Bahah', '`Asir', 'Jizan',
                                                      'Najran']}},
      ('Riyadh', 46.72, 24.69), 24.0, 'Emirate (Al Saud) with a consultative council', 'neutral',
      'Central and eastern Arabia with Qatar: oil of al-Hasa, the desert emirates under one house.',
      'Muhammad Ali destroyed the first Saudi state (1818, A) but Egypt kept only the Hejaz; the third Saudi state '
      'rose in Najd and al-Hasa without British treaties, so it absorbed Qatar.', 'AD'),
    S('yemen', 'Yemen', 'state', 'Asia', {'adm0': ['YEM'], 'adm1': {'SAU': ['`Asir', 'Jizan', 'Najran']}},
      ("Sana'a", 44.21, 15.35), 48.0, 'Republic since 1962', 'neutral',
      'All Yemen with Aden, the Hadramawt, Asir and Jizan.',
      'No British Aden (1839, taken for the India route) and no Saudi conquest of Asir (1920s): Yemen kept its '
      'historic north.', 'AD', alliances=['arabian_sea_league']),
    S('oman_zanzibar', 'Sultanate of Oman and Zanzibar', 'state', 'Asia',
      {'adm0': ['OMN', 'ARE'],
       'adm1': {'TZA': ['Zanzibar South and Central', 'Kaskazini-Unguja', 'Zanzibar West', 'Kusini-Pemba',
                        'Kaskazini-Pemba', 'Dar-Es-Salaam', 'Pwani', 'Tanga', 'Lindi', 'Mtwara'], 'KEN': ['Coast']}},
      ('Muscat', 58.41, 23.59), 32.0,
      'Constitutional sultanate with two capitals (Muscat and Zanzibar) and an elected majlis', 'neutral',
      'A sea state from the Gulf to the Swahili coast: Muscat, the Trucial ports, Zanzibar, Mombasa and Dar es Salaam; '
      'cloves, oil, dhows turned container ships.',
      'The Omani empire of Said bin Sultan (A) was split in 1861 by British arbitration (the Canning award) and its '
      'mainland coast taken by Britain and Germany; here no one split it.', 'AD', trade=0.2,
      alliances=['arabian_sea_league'],
      cities=[('Zanzibar', 39.19, -6.16, 1.2), ('Mombasa', 39.67, -4.04, 2.5), ('Dar es Salaam', 39.28, -6.79, 9.0)]),
    S('persia', 'Persia', 'state', 'Asia', {'adm0': ['IRN', 'BHR'], 'adm1': {'AFG': ['Hirat', 'Farah']}},
      ('Tehran', 51.39, 35.69), 100.0, 'Constitutional monarchy (1906 constitution)', 'neutral',
      'Iran with Bahrain and Herat: oil, the Gulf shore, the Silk Road cities.',
      'Persia besieged Herat in 1838 and took it in 1856 (A); British India forced it out both times. With no British '
      'India, Herat stayed Persian, and Persia\'s claim to Bahrain was never blocked by a British protectorate.', 'AD',
      trade=0.1, alliances=['arabian_sea_league']),
    S('afghanistan', 'Afghanistan', 'state', 'Asia',
      {'adm0': ['AFG'], 'minus_adm1': {'AFG': ['Hirat', 'Farah']}, 'adm1': {'PAK': ['K.P.', 'F.A.T.A.']}},
      ('Kabul', 69.17, 34.53), 80.0, 'Constitutional monarchy (Durrani line)', 'neutral',
      'The Pashtun and Tajik highlands from the Hindu Kush to the Indus at Attock, with Peshawar.',
      'No Durand line (1893, British) cut the Pashtun lands; the Sikh hold on Peshawar ended in the 1840s and the Indus '
      'became the border.', 'AD'),
    S('punjab', 'Punjab (Sarkar-i Khalsa)', 'state', 'Asia',
      {'adm1': {'PAK': ['Punjab', 'F.C.T.', 'Azad Kashmir', 'Northern Areas'],
                'IND': ['Punjab', 'Himachal Pradesh', 'Chandigarh', 'Jammu and Kashmir', 'Ladakh'], 'KAS': []},
       'adm0': ['KAS']},
      ('Lahore', 74.34, 31.55), 215.0, 'Federal republic (1930s) succeeding the Sikh Empire', 'neutral',
      'The five rivers, Kashmir and Ladakh: wheat, the Indus dams, textiles; Sikh, Muslim and Hindu.',
      'Ranjit Singh\'s empire (1799-1849, A) fell to the British East India Company; here there was no Company army, '
      'so the Khalsa state kept Kashmir (1819) and Ladakh (1834) and became a republic.', 'I', alliances=['delhi_council']),
    S('sindh', 'Sindh', 'state', 'Asia', {'adm1': {'PAK': ['Sind']}}, ('Kolachi', 67.00, 24.86), 65.0,
      'Republic succeeding the Talpur amirs', 'neutral', 'The lower Indus and the port of Kolachi.',
      'Conquered by Britain in 1843 (A); here the Talpur state survived and Kolachi grew as the Indus port.', 'I',
      alliances=['arabian_sea_league', 'delhi_council']),
    S('kalat', 'Kalat (Balochistan)', 'state', 'Asia', {'adm1': {'PAK': ['Baluchistan']}}, ('Kalat', 66.59, 29.03), 17.0,
      'Khanate with a tribal assembly', 'neutral', 'The Baloch and Brahui uplands and the Makran coast.',
      'The Khanate of Kalat (A) was a British protectorate from 1876; here it stayed sovereign.', 'AD',
      alliances=['arabian_sea_league']),
    S('hindustan', 'Hindustan', 'state', 'Asia', {'adm1': {'IND': ['Uttar Pradesh', 'Delhi', 'Haryana']}},
      ('Delhi', 77.21, 28.61), 307.0,
      'Parliamentary republic (1948) succeeding the Mughal crown lands and Awadh; the Mughal title is ceremonial',
      'neutral', 'The Ganges-Yamuna heartland: Delhi, Agra, Lucknow, Benares; the most populous state of the subcontinent.',
      'The Mughal empire fragmented in the 1700s as in our world (A), but with no American silver behind the East India '
      'Company (it paid for Indian cloth in bullion) the Company never grew an army; the successor states became '
      'nations instead of provinces.', 'I', alliances=['delhi_council'],
      cities=[('Lucknow', 80.95, 26.85, 5.0), ('Agra', 78.01, 27.18, 2.6)]),
    S('maratha_union', 'Maratha Union', 'federation', 'Asia',
      {'adm1': {'IND': ['Maharashtra', 'Gujarat', 'Goa', 'Madhya Pradesh', 'Chhattisgarh', 'Odisha',
                        'Dadra and Nagar Haveli and Daman and Diu']}},
      ('Pune', 73.86, 18.52), 391.0, 'Federal republic succeeding the Maratha confederacy (Peshwa abolished 1880s)',
      'neutral',
      'The Deccan, Gujarat, Malwa and Odisha: Mumbai and Surat ports, cotton, machine tools; the subcontinent\'s '
      'largest economy and a Federation partner on the Arabian Sea.',
      'The Maratha confederacy held these lands in 1760 (A, Odisha from 1751); with no British wars (1775-1818) it '
      'survived Panipat and federated.', 'I', trade=0.3, alliances=['arabian_sea_league', 'delhi_council'],
      cities=[('Mumbai', 72.88, 19.08, 28.0), ('Surat', 72.83, 21.17, 9.0)]),
    S('rajputana', 'Rajputana', 'federation', 'Asia', {'adm1': {'IND': ['Rajasthan']}}, ('Jaipur', 75.79, 26.91), 88.0,
      'Federation of Rajput states with an elected assembly', 'neutral', 'The Thar and the Aravallis.',
      'The Rajput kingdoms (A) federated in 1920s instead of joining a British-made India.', 'I',
      alliances=['delhi_council']),
    S('bengal', 'Bengal', 'state', 'Asia',
      {'adm0': ['BGD'], 'adm1': {'IND': ['West Bengal', 'Bihar', 'Jharkhand', 'Tripura', 'Meghalaya']}},
      ('Dhaka', 90.41, 23.81), 478.0, 'Parliamentary republic succeeding the Nawabs of Bengal (1940s)', 'neutral',
      'The Ganges-Brahmaputra delta and Bihar: rice, jute, cloth, the port of Kalikata; the world\'s most populous '
      'state after China.',
      'Plassey (1757, A) was a Company victory paid for by trade the Company could not finance here; the Bengal subah '
      'of the Nawabs stayed whole (no 1905 or 1947 partition).', 'I', trade=0.3, alliances=['delhi_council'],
      cities=[('Kalikata', 88.36, 22.57, 18.0), ('Patna', 85.14, 25.59, 3.5)]),
    S('hyderabad', 'Hyderabad (the Deccan)', 'state', 'Asia', {'adm1': {'IND': ['Telangana', 'Andhra Pradesh']}},
      ('Hyderabad', 78.49, 17.39), 93.0, 'Constitutional monarchy (Asaf Jahi line)', 'neutral',
      'The Telugu Deccan and the Northern Circars: Golconda diamonds, rice deltas, software.',
      'The Nizam\'s state (A) kept the coast it lost to the British in 1766-1800.', 'I', alliances=['delhi_council']),
    S('mysore', 'Mysore', 'state', 'Asia', {'adm1': {'IND': ['Karnataka', 'Tamil Nadu', 'Puducherry']}},
      ('Mysuru', 76.64, 12.30), 150.0, 'Republic (1930s) succeeding Tipu Sultan\'s state', 'neutral',
      'The southern plateau and the Coromandel coast: silk, sandalwood, the port of Chennapattanam.',
      'Hyder Ali and Tipu (A) fought the Carnatic wars against a British-backed Nawab; with no Company army, Mysore won '
      'the Carnatic.', 'I', trade=0.2, alliances=['delhi_council', 'arabian_sea_league'],
      cities=[('Chennapattanam', 80.27, 13.08, 13.0), ('Bengaluru', 77.59, 12.97, 15.0)]),
    S('travancore', 'Travancore (Kerala)', 'state', 'Asia', {'adm1': {'IND': ['Kerala', 'Lakshadweep']}},
      ('Thiruvananthapuram', 76.94, 8.52), 36.0, 'Constitutional monarchy', 'neutral',
      'The Malabar coast and the Laccadives: spices, literacy, the old ports.',
      'Travancore (A) defeated the Dutch at Colachel (1741) and held; the Laccadives came from the Arakkal house.', 'AD',
      alliances=['delhi_council', 'arabian_sea_league']),
    S('nepal', 'Nepal', 'state', 'Asia', {'adm0': ['NPL'], 'adm1': {'IND': ['Uttarakhand', 'Sikkim']}},
      ('Kathmandu', 85.32, 27.72), 46.0, 'Federal republic', 'neutral', 'The Gorkha state with Kumaon, Garhwal and Sikkim.',
      'The Gorkha kingdom held Kumaon, Garhwal and Sikkim until the British treaty of Sugauli (1816, A); here no such '
      'treaty.', 'AD', alliances=['delhi_council']),
    S('bhutan', 'Bhutan', 'state', 'Asia', {'adm0': ['BTN']}, ('Thimphu', 89.64, 27.47), 0.8, 'Constitutional monarchy',
      'neutral', 'Bhutan.', 'As ours.', 'A'),
    S('burma', 'Burma', 'state', 'Asia',
      {'adm0': ['MMR'], 'adm1': {'IND': ['Assam', 'Manipur', 'Arunachal Pradesh', 'Nagaland', 'Mizoram']}},
      ('Mandalay', 96.08, 21.97), 106.0, 'Federal republic succeeding the Konbaung kingdom', 'neutral',
      'The Irrawaddy and the Brahmaputra hills: rice, teak, jade, Assam tea.',
      'Konbaung Burma held Assam and Manipur in 1817-1824 (A) until the first Anglo-Burmese war; with no British India '
      'it kept them.', 'I'),
    S('lanka', 'Lanka', 'state', 'Asia', {'adm0': ['LKA']}, ('Kandy', 80.63, 7.29), 22.0,
      'Constitutional monarchy succeeding the Kandyan kingdom', 'neutral', 'The whole island under the Kandy line.',
      'The Kandyan kingdom (A) outlasted the Dutch coastal posts; no British conquest (1815).', 'AD',
      alliances=['arabian_sea_league']),
    S('maldives', 'Maldives', 'state', 'Asia', {'adm0': ['MDV']}, ('Male', 73.51, 4.18), 0.6, 'Sultanate turned republic',
      'neutral', 'The atolls.', 'As ours.', 'A', alliances=['arabian_sea_league']),
    S('andaman_nicobar', 'Andaman and Nicobar Islands (protected)', 'stateless region', 'Asia',
      {'adm1': {'IND': ['Andaman and Nicobar']}}, None, 0.05, 'No state; a protected reserve of the islands\' peoples',
      'neutral', 'The Andaman and Nicobar peoples, left alone by treaty of the Bay of Bengal states.',
      'No British penal colony (1858): the islands were never settled from outside.', 'I'),
    S('georgia', 'Georgia', 'state', 'Asia', {'adm0': ['GEO']}, ('Tbilisi', 44.79, 41.72), 3.6, 'Republic', 'neutral',
      'Georgia.', 'Russian from 1801 (A, the turn south); independent since the 1991 federal treaty, as in our world.', 'A'),
    S('armenia', 'Armenia', 'state', 'Asia', {'adm0': ['ARM']}, ('Yerevan', 44.51, 40.18), 2.9, 'Republic', 'neutral',
      'Armenia.', 'Russian from 1828 (A); independent since 1991.', 'A'),
    S('azerbaijan', 'Azerbaijan', 'state', 'Asia', {'adm0': ['AZE']}, ('Baku', 49.87, 40.41), 11.0, 'Republic', 'neutral',
      'Azerbaijan.', 'Russian from 1813-28 (A); independent since 1991.', 'A'),
    S('kazakhstan', 'Kazakhstan', 'state', 'Asia', {'adm0': ['KAZ'], 'adm1': {'KAB': ['KAB+00?']}},
      ('Astana', 71.45, 51.17), 22.0, 'Republic', 'neutral', 'The steppe.', 'Russian steppe protectorate from the 1730s (A); independent since 1991.', 'A'),
    S('uzbekistan', 'Uzbekistan', 'state', 'Asia', {'adm0': ['UZB']}, ('Tashkent', 69.24, 41.30), 40.0, 'Republic',
      'neutral', 'Uzbekistan.', 'Russian conquest of the 1860s-80s (A), the turn south; independent since 1991.', 'A'),
    S('turkmenistan', 'Turkmenistan', 'state', 'Asia', {'adm0': ['TKM']}, ('Ashgabat', 58.38, 37.95), 7.0, 'Republic',
      'neutral', 'Turkmenistan.', 'Russian from the 1880s (A); independent since 1991.', 'A'),
    S('kyrgyzstan', 'Kyrgyzstan', 'state', 'Asia', {'adm0': ['KGZ']}, ('Bishkek', 74.59, 42.87), 7.5, 'Republic',
      'neutral', 'Kyrgyzstan.', 'Russian from the 1870s (A); independent since 1991.', 'A'),
    S('tajikistan', 'Tajikistan', 'state', 'Asia', {'adm0': ['TJK']}, ('Dushanbe', 68.79, 38.56), 11.0, 'Republic',
      'neutral', 'Tajikistan.', 'Russian from the 1870s (A); independent since 1991.', 'A'),

    # =========================================================================================== EAST AND SOUTH-EAST ASIA
    S('china', 'China', 'great power', 'Asia',
      {'adm0': ['CHN', 'HKG', 'MAC', 'TWN'], 'adm1': {'RUS': ["Primor'ye", 'Amur', 'Yevrey']}},
      ('Beijing', 116.40, 39.90), 1470.0,
      'Unitary republic (1912) succeeding the Qing; nuclear armed; non-aligned', 'partner',
      'The largest population and workshop of the world and the Silver Route\'s buyer since the 1570s: 31 % of '
      'Federation trade, its largest creditor, and its Pacific rival. Taiwan, Hong Kong and Macao were never lost, and '
      'the Amur and Ussuri lands were never ceded.',
      'Canon: China depends on American silver, bought by weight from the Federation. With no British India there was '
      'no opium trade to reverse the silver flow, no Opium Wars and no treaty ports; with no Japanese empire there was '
      'no invasion. Mongolia left with Russian help in 1911 (A).', 'AD', trade=31,
      alliances=['silver_weights', 'two_seas'],
      cities=[('Canton', 113.26, 23.13, 20.0), ('Shanghai', 121.47, 31.23, 31.0), ('Haishenwai', 131.89, 43.12, 1.4)]),
    S('mongolia', 'Mongolia', 'state', 'Asia', {'adm0': ['MNG']}, ('Urga', 106.92, 47.92), 3.8, 'Republic', 'neutral',
      'Outer Mongolia.', 'Independent with Russian backing since 1911 (A).', 'A'),
    S('korea', 'Korea', 'state', 'Asia', {'adm0': ['PRK', 'KOR']}, ('Hanseong', 126.98, 37.57), 78.0,
      'Constitutional republic (1919) succeeding the Joseon kingdom', 'partner',
      'The whole peninsula: ships, steel, chips; a Silver Route customer.',
      'No Japanese annexation (1910) and no Cold War division: Japan never built an empire here.', 'AD', trade=1.0),
    S('japan', 'Japan', 'state', 'Asia', {'adm0': ['JPN']}, ('Edo', 139.69, 35.69), 112.0,
      'Parliamentary monarchy (shogunate reformed 1880s)', 'neutral',
      'The islands with Ryukyu and Ezo: precision industry, the Kuroshio ports the Silver Route\'s return passes.',
      'No Perry (the Atlantic Republic has no Pacific coast): Japan opened slowly in the 1850s-80s to Chinese, '
      'Mexica and Dutch trade and never built an empire. Ryukyu (Satsuma since 1609, A) and Ezo stayed Japanese.', 'AD',
      trade=1.8),
    S('vietnam', 'Vietnam (Dai Nam)', 'state', 'Asia', {'adm0': ['VNM']}, ('Thang Long', 105.85, 21.03), 105.0,
      'Republic succeeding the Nguyen kingdom', 'neutral', 'From the Red River to the Mekong delta.',
      'No French conquest (1858-1885, begun with Spanish Manila\'s help, which did not exist here); the Nguyen state '
      'became a republic. Borders as the Nguyen held them.', 'AD', trade=0.4, alliances=['straits_council']),
    S('siam', 'Siam', 'state', 'Asia',
      {'adm0': ['THA', 'LAO'],
       'adm1': {'KHM': ['Batdâmbâng', 'Krong Pailin', 'Bântéay Méanchey', 'Siemréab', 'Otdar Mean Chey'],
                'MYS': ['Perlis', 'Kedah', 'Kelantan', 'Terengganu']}},
      ('Krung Thep', 100.50, 13.75), 90.0, 'Constitutional monarchy (1932)', 'neutral',
      'The Chao Phraya, the Lao Mekong, Angkor and the northern Malay sultanates: rice, rubber, cars.',
      'Siam lost Laos (1893), western Cambodia (1907) and the northern Malay states (1909) to France and Britain (A); '
      'here none of those cessions happened.', 'AD', trade=0.4, alliances=['straits_council']),
    S('cambodia', 'Cambodia', 'state', 'Asia',
      {'adm0': ['KHM'], 'minus_adm1': {'KHM': ['Batdâmbâng', 'Krong Pailin', 'Bântéay Méanchey', 'Siemréab',
                                               'Otdar Mean Chey']}},
      ('Phnom Penh', 104.92, 11.56), 15.0, 'Constitutional monarchy', 'neutral',
      'The Khmer heartland on the Mekong and the Tonle Sap, without the north-west Siam held.',
      'The Khmer kingdom survived between Siam and Vietnam (A) without a French protectorate (1863).', 'AD',
      alliances=['straits_council']),
    S('johor_riau', 'Johor-Riau', 'state', 'Asia',
      {'adm0': ['SGP'], 'adm1': {'MYS': ['Perak', 'Pulau Pinang', 'Selangor', 'Negeri Sembilan', 'Melaka', 'Johor',
                                         'Pahang', 'Kuala Lumpur', 'Putrajaya'], 'IDN': ['Kepulauan Riau']}},
      ('Singapura', 103.82, 1.35), 30.0, 'Federal sultanate with an elected assembly', 'partner',
      'Both shores of the Strait of Malacca: the port of Singapura, tin, rubber, shipping; a Silver Route transhipment '
      'partner.',
      'The Johor-Riau sultanate (A) spanned the strait until the Anglo-Dutch treaty of 1824 split it; with no British '
      'India and a VOC too poor in silver to rule the islands, it was never split.', 'AD', trade=0.5,
      alliances=['straits_council']),
    S('brunei', 'Brunei', 'state', 'Asia', {'adm0': ['BRN'], 'adm1': {'MYS': ['Sarawak', 'Labuan']}},
      ('Bandar Brunei', 114.94, 4.89), 3.6, 'Sultanate', 'neutral', 'North-west Borneo with Sarawak: oil, timber.',
      'No White Rajahs (Brooke, 1841): the sultanate kept Sarawak.', 'AD', alliances=['straits_council']),
    S('maynila', 'Sultanate of Maynila', 'state', 'Asia', {'adm0': ['PHL'], 'adm1': {'MYS': ['Sabah']}},
      ('Maynila', 120.98, 14.60), 118.0,
      'Constitutional sultanate uniting the Maynila rajahnate and the Sulu sultanate; elected assembly', 'partner',
      'The Pacific end of the Silver Route: Luzon to Sulu and North Borneo; chips and electronics, rice and spices; '
      'Pacific Compact partner, 7 % of Federation trade.',
      'Canon: no Legazpi (he sailed from New Spain), so no Spanish Philippines; the Maynila rajahnate and the Sulu '
      'sultanate grew into one Islamic maritime state. Sabah is the Sulu sultanate\'s attested domain.', 'I', trade=7,
      alliances=['pacific_compact', 'silver_weights', 'two_seas', 'silver_bloc', 'straits_council'],
      cities=[('Sugbu', 123.89, 10.32, 3.5), ('Jolo', 121.00, 6.05, 0.4)]),
    S('mataram', 'Mataram (Java)', 'state', 'Asia',
      {'adm1': {'IDN': ['Jawa Timur', 'Jawa Tengah', 'Jawa Barat', 'Jakarta Raya', 'Banten', 'Yogyakarta']}},
      ('Yogyakarta', 110.37, -7.80), 160.0, 'Constitutional sultanate, federal parliament (1940s)', 'partner',
      'Java: the most populous island, rice, sugar, textiles, the port of Jayakarta.',
      'The VOC conquered Java through the 1700s with silver-funded trade (A); here it held only Batavia and the spice '
      'islands and lost them by 1800, so Mataram reunited the island.', 'I', trade=0.6,
      alliances=['straits_council'], cities=[('Jayakarta', 106.85, -6.21, 33.0), ('Surabaya', 112.75, -7.25, 10.0)]),
    S('aceh', 'Aceh', 'state', 'Asia', {'adm1': {'IDN': ['Aceh', 'Sumatera Utara']}}, ('Kutaraja', 95.32, 5.55), 22.0,
      'Sultanate turned republic', 'neutral', 'North Sumatra: pepper, oil palm, the Malacca approaches.',
      'Aceh resisted the Dutch from 1873 to 1904 (A); here no war came.', 'AD', alliances=['straits_council'],
      cities=[('Medan', 98.67, 3.59, 4.0)]),
    S('sriwijaya', 'Sriwijaya Union (Sumatra)', 'federation', 'Asia',
      {'adm1': {'IDN': ['Sumatera Barat', 'Riau', 'Jambi', 'Sumatera Selatan', 'Bengkulu', 'Lampung', 'Bangka-Belitung']}},
      ('Palembang', 104.76, -2.99), 41.0, 'Federation of Minangkabau, Jambi and Palembang states', 'neutral',
      'Central and south Sumatra: coal, oil, rubber, tin of Bangka.',
      'The Sumatran sultanates (A) federated in the 1930s under the name of the old Palembang empire.', 'I',
      alliances=['straits_council']),
    S('bali_sunda', 'Bali and the Sunda Isles', 'federation', 'Asia',
      {'adm1': {'IDN': ['Bali', 'Nusa Tenggara Barat', 'Nusa Tenggara Timur']}}, ('Denpasar', 115.22, -8.65), 16.0,
      'Federation of Balinese and Sasak kingdoms and the eastern islands', 'neutral',
      'Bali, Lombok, Sumbawa, Flores, Sumba and west Timor.',
      'The Dutch conquered Bali only in 1906-08 (A); here they never came.', 'I', alliances=['straits_council']),
    S('gowa', 'Gowa (Sulawesi)', 'state', 'Asia',
      {'adm1': {'IDN': ['Sulawesi Selatan', 'Sulawesi Barat', 'Sulawesi Tengah', 'Sulawesi Tenggara', 'Sulawesi Utara',
                        'Gorontalo']}},
      ('Makassar', 119.43, -5.15), 21.0, 'Sultanate-led federation of Sulawesi', 'neutral',
      'Sulawesi: nickel, shipping, the Bugis sea trade.',
      'The VOC broke Gowa-Tallo in 1667-69 (A); here a VOC without silver could not, and Gowa united the island.', 'I',
      alliances=['straits_council']),
    S('maluku', 'Maluku (Ternate and Tidore)', 'state', 'Asia', {'adm1': {'IDN': ['Maluku', 'Maluku Utara']}},
      ('Ternate', 127.38, 0.79), 3.3, 'Federation of the Ternate and Tidore sultanates and Ambon', 'neutral',
      'The spice islands: cloves, nutmeg, nickel.', 'Dutch posts at Ambon and Banda until about 1800, then the '
      'sultanates.', 'I', alliances=['straits_council']),
    S('banjar', 'Banjar (Borneo)', 'federation', 'Asia',
      {'adm1': {'IDN': ['Kalimantan Barat', 'Kalimantan Tengah', 'Kalimantan Selatan', 'Kalimantan Timur']}},
      ('Banjarmasin', 114.59, -3.32), 18.0, 'Federation of Bornean sultanates and Dayak councils', 'neutral',
      'Southern and eastern Borneo: timber, coal, rivers.', 'The Banjarmasin war (1859-1905, A) never happened.', 'I',
      alliances=['straits_council']),
    S('papua', 'Papua', 'federation', 'Oceania', {'adm0': ['PNG'], 'adm1': {'IDN': ['Papua', 'Papua Barat']}},
      ('Hanuabada', 147.15, -9.47), 16.0, 'Federation of New Guinea\'s provinces and island groups', 'neutral',
      'The whole of New Guinea with the Bismarck islands and Bougainville.',
      'No Dutch, German or British partition at 141 E: the island was contacted late and federated as one.', 'I'),
    S('timor', 'Timor', 'state', 'Asia', {'adm0': ['TLS']}, ('Dili', 125.57, -8.56), 1.6, 'Republic', 'neutral',
      'Portuguese Timor\'s successor.', 'Portugal held Timor for sandalwood from 1702 (A), independent of silver; '
      'border as ours.', 'A', alliances=['straits_council']),

    # =========================================================================================== OCEANIA
    S('australia', 'Australia', 'federation', 'Oceania',
      {'adm0': ['AUS', 'NFK'], 'minus_adm1': {'AUS': ['Western Australia']}, 'adm1': {'CSI': ['CSI+00?']}},
      ('Sydney', 151.21, -33.87), 18.0, 'Federal parliamentary monarchy', 'neutral',
      'The eastern and southern colonies of Britain, federated 1901: wool, coal, wheat.',
      'The 1788 penal colony still followed the loss of the American colonies (A). Smaller than ours: no Pacific war '
      'and less migration.', 'AD', trade=0.3),
    S('western_australia', 'Western Australia', 'state', 'Oceania',
      {'adm1': {'AUS': ['Western Australia']}, 'adm0': ['ATC', 'IOA']}, ('Boorloo', 115.86, -31.95), 2.0,
      'Parliamentary monarchy (seceded 1934)', 'neutral', 'The west, its iron and gold, Christmas and Cocos islands.',
      'The 1933 secession referendum carried (A, 68 % yes); here London accepted it, with no Pacific threat to keep '
      'the federation whole.', 'AD'),
    S('new_zealand', 'Aotearoa New Zealand', 'state', 'Oceania', {'adm0': ['NZL']}, ('Wellington', 174.78, -41.29),
      5.0, 'Parliamentary monarchy with a Maori chamber (1867 seats, kept)', 'neutral',
      'The islands under the Treaty of Waitangi.', 'Settlement after 1840 (A) did not depend on silver.', 'A'),
    S('tonga', 'Tonga', 'state', 'Oceania', {'adm0': ['TON', 'NIU', 'WLF']}, ("Nuku'alofa", -175.20, -21.14), 0.12,
      'Constitutional monarchy', 'neutral', 'Tonga with Niue and Uvea-Futuna.',
      'Never colonised (A); Niue and Uvea, in its old sphere, joined it.', 'AD'),
    S('samoa', 'Samoa', 'state', 'Oceania', {'adm0': ['WSM', 'ASM']}, ('Apia', -171.76, -13.83), 0.3,
      'Parliamentary state of the matai', 'neutral', 'All the Samoan islands.',
      'No 1899 partition: neither Germany nor an American republic held a Pacific base here.', 'AD'),
    S('tahiti', 'Kingdom of Tahiti', 'state', 'Oceania', {'adm0': ['PYF', 'PCN', 'COK']},
      ('Papeete', -149.57, -17.54), 0.35, 'Constitutional monarchy (Pomare line)', 'neutral',
      'The Society Islands, the Tuamotu, the Marquesas, the Cooks and Pitcairn.',
      'No French protectorate (1842) for a France without Pacific bases; the Pomare kingdom (A) gathered the eastern '
      'islands.', 'AD'),
    S('fiji', 'Fiji', 'state', 'Oceania', {'adm0': ['FJI']}, ('Suva', 178.44, -18.14), 1.0, 'Republic', 'neutral',
      'Fiji.', 'Cakobau\'s kingdom (A) became a republic without the 1874 cession.', 'AD'),
    S('kanaky', 'Kanaky', 'state', 'Oceania', {'adm0': ['NCL']}, ('Noumea', 166.46, -22.27), 0.3, 'Republic', 'neutral',
      'New Caledonia and the Loyalty Islands: nickel.', 'No French penal colony (1853).', 'AD'),
    S('vanuatu', 'Vanuatu', 'state', 'Oceania', {'adm0': ['VUT']}, ('Port Vila', 168.32, -17.73), 0.4, 'Republic',
      'neutral', 'Vanuatu.', 'As ours.', 'A'),
    S('solomon_islands', 'Solomon Islands', 'state', 'Oceania', {'adm0': ['SLB']}, ('Honiara', 159.95, -9.43), 0.9,
      'Republic', 'neutral', 'The Solomons.', 'As ours; Bougainville is with Papua.', 'A'),
    S('chamorro_islands', "Guahan and the Marianas", 'state', 'Oceania', {'adm0': ['GUM', 'MNP']},
      ('Hagatna', 144.75, 13.47), 0.25, 'Republic of the Chamorro', 'partner',
      'The Silver Route waystation at 13 N: water, repairs, a pilot school.',
      'No Spanish missions (1668, sent from New Spain): the islands met the Silver Route as traders, not colonists.',
      'I', trade=None),
    S('carolines', 'Carolines and Palau', 'federation', 'Oceania', {'adm0': ['FSM', 'PLW']}, ('Palikir', 158.16, 6.92),
      0.13, 'Federation', 'neutral', 'The Carolines and Palau.', 'No Spanish, German or Japanese rule.', 'AD'),
    S('marshall_islands', 'Marshall Islands', 'state', 'Oceania', {'adm0': ['MHL'], 'adm1': {'UMI': ['Wake Atoll']}},
      ('Majuro', 171.38, 7.09), 0.06, 'Republic', 'neutral', 'The Marshalls with Enen-kio (Wake).',
      'Wake is the Marshallese Enen-kio (A claim); no nuclear tests were ever held here.', 'AD'),
    S('kiribati', 'Kiribati', 'state', 'Oceania',
      {'adm0': ['KIR'], 'adm1': {'UMI': ['Baker Island', 'Howland Island', 'Jarvis Island']}},
      ('Tarawa', 173.00, 1.33), 0.14, 'Republic', 'neutral', 'The Gilberts, Phoenix and Line islands.', 'As ours, with '
      'the equatorial islands no republic claimed.', 'AD'),
    S('nauru', 'Nauru', 'state', 'Oceania', {'adm0': ['NRU']}, ('Yaren', 166.92, -0.55), 0.01, 'Republic', 'neutral',
      'Nauru.', 'As ours.', 'A'),
    S('tuvalu', 'Tuvalu', 'state', 'Oceania', {'adm0': ['TUV']}, ('Funafuti', 179.19, -8.52), 0.01, 'Republic',
      'neutral', 'Tuvalu.', 'As ours.', 'A'),

    # =========================================================================================== AFRICA
    S('morocco', 'Morocco', 'state', 'Africa', {'adm0': ['MAR', 'SAH']}, ('Fez', -5.00, 34.03), 41.0,
      'Constitutional monarchy (Alaouite)', 'neutral', 'Morocco with the Saguia el-Hamra and the Rio de Oro.',
      'A Castile without silver took no Spanish protectorate (1912) and no Spanish Sahara (1884); France never got '
      'a protectorate either, so the sultanate kept its southern marches. Ceuta and Melilla stay Castilian.', 'AD'),
    S('algeria', 'Algeria', 'state', 'Africa', {'adm0': ['DZA']}, ('Algiers', 3.06, 36.75), 52.0, 'Republic', 'neutral',
      'Algeria with its Sahara.', 'France still conquered Algiers (1830) for its own reasons; independent 1962; the '
      'Saharan border is the French one.', 'A'),
    S('tunisia', 'Tunisia', 'state', 'Africa', {'adm0': ['TUN']}, ('Tunis', 10.18, 36.81), 13.0, 'Republic', 'neutral',
      'Tunisia.', 'The beylik (A) stayed independent (no 1881 protectorate); old borders.', 'AD'),
    S('libya', 'Libya', 'state', 'Africa', {'adm0': ['LBY']}, ('Tripoli', 13.19, 32.89), 8.0, 'Republic', 'neutral',
      'Tripolitania, Cyrenaica and Fezzan.', 'Ottoman until 1912, then independent under the Senussi; borders as the '
      'Ottoman vilayet.', 'AD'),
    S('upper_nile', 'Upper Nile', 'state', 'Africa', {'adm0': ['SDS']}, ('Juba', 31.58, 4.85), 15.0, 'Republic',
      'neutral', 'The Nilotic south: Dinka, Nuer, Shilluk, Azande.',
      'Egypt\'s Equatoria (1870s, A) was never held; the south kept its own councils and federated in 1956.', 'I'),
    S('ethiopia', 'Ethiopia', 'federation', 'Africa', {'adm0': ['ETH', 'ERI']}, ('Addis Ababa', 38.75, 9.03), 167.0,
      'Federal republic (1974) succeeding the Solomonic empire', 'neutral',
      'The highlands with the Red Sea coast of Massawa and Assab.',
      'Egypt withdrew from Massawa in 1885 and Ethiopia took it (promised by the 1884 Hewett treaty, A); Italy never '
      'founded Eritrea.', 'AD', alliances=['african_council']),
    S('somalia', 'Somalia', 'state', 'Africa', {'adm0': ['SOM', 'SOL', 'DJI'], 'adm1': {'KEN': ['North-Eastern']}},
      ('Mogadishu', 45.34, 2.05), 32.0, 'Federal republic of the Somali sultanates', 'neutral',
      'The Somali coast from Djibouti to the Juba, with the Northern Frontier.',
      'No British, Italian or French Somalilands: the Somali sultanates united in 1960 without colonial borders; '
      'the Ogaden stayed Ethiopian (Menelik, 1887-1890s, A).', 'AD', alliances=['african_council']),
    S('buganda', 'Buganda (Uganda)', 'state', 'Africa', {'adm0': ['UGA']}, ('Mengo', 32.58, 0.32), 65.0,
      'Federal kingdom of Buganda, Bunyoro, Toro, Ankole and Busoga (kabaka as head)', 'neutral',
      'The northern shore of Lake Victoria and the upper Nile.',
      'Buganda (A) led its neighbours into a federation without a British protectorate (1894).', 'AD',
      alliances=['african_council']),
    S('rwanda', 'Rwanda', 'state', 'Africa', {'adm0': ['RWA']}, ('Nyanza', 29.75, -2.35), 17.0,
      'Constitutional monarchy', 'neutral', 'Rwanda.', 'The kingdom (A) had these borders before any European came.',
      'A', alliances=['african_council']),
    S('burundi', 'Burundi', 'state', 'Africa', {'adm0': ['BDI']}, ('Gitega', 29.92, -3.43), 18.0,
      'Constitutional monarchy', 'neutral', 'Burundi.', 'The kingdom (A), borders its own.', 'A',
      alliances=['african_council']),
    S('kirinyaga', 'Kirinyaga (Kenya highlands)', 'federation', 'Africa',
      {'adm0': ['KEN'], 'minus_adm1': {'KEN': ['Coast', 'North-Eastern']}}, ('Nairobi', 36.82, -1.29), 57.0,
      'Federation of the Kikuyu, Maasai, Luo, Luhya and Kalenjin councils', 'neutral',
      'The highlands and the Rift between the Swahili coast and Lake Victoria: tea, flowers, the caravan railway.',
      'The interior had no single kingdom; with the coast Omani and no British East Africa (1895), its councils '
      'federated in the 1950s under the name of the mountain (Kirinyaga, A).', 'I', alliances=['african_council']),
    S('unyamwezi', 'Unyamwezi (Tanganyika interior)', 'federation', 'Africa',
      {'adm0': ['TZA'], 'minus_adm1': {'TZA': ['Zanzibar South and Central', 'Kaskazini-Unguja', 'Zanzibar West',
                                               'Kusini-Pemba', 'Kaskazini-Pemba', 'Dar-Es-Salaam', 'Pwani', 'Tanga',
                                               'Lindi', 'Mtwara']}},
      ('Tabora', 32.80, -5.02), 73.0, 'Federation of the Nyamwezi, Hehe, Chagga, Sukuma and Haya states', 'neutral',
      'The plateau between the lakes and the coast: Kilimanjaro coffee, the caravan roads, gold of Geita.',
      'Mirambo\'s Nyamwezi state (1870s, A) and the Hehe of Mkwawa were never broken by German East Africa; they '
      'federated round Tabora.', 'I', alliances=['african_council']),
    S('mozambique', 'Mozambique', 'state', 'Africa', {'adm0': ['MOZ']}, ('Maputo', 32.57, -25.97), 45.0, 'Republic',
      'neutral', 'Portugal\'s east coast colony, independent 1975.',
      'Portuguese since the 1500s (A); borders as ours because the Gaza and Zambezi frontiers were Portuguese-African, '
      'not Anglo-Portuguese, lines in this world as well.', 'AD', alliances=['african_council']),
    S('maravi', 'Maravi (Malawi)', 'state', 'Africa', {'adm0': ['MWI'], 'adm1': {'ZMB': ['Eastern']}},
      ('Lilongwe', 33.79, -13.97), 31.0, 'Republic', 'neutral', 'The Chewa and Ngoni lands round Lake Malawi.',
      'The Maravi states (A) federated without British Nyasaland; the Chewa east of the Luangwa joined them.', 'AD',
      alliances=['african_council']),
    S('madagascar', 'Madagascar', 'state', 'Africa', {'adm0': ['MDG'], 'adm1': {'ATF': ['ATF-5919']}}, ('Antananarivo', 47.52, -18.88), 40.0,
      'Republic succeeding the Merina kingdom', 'neutral', 'The island.', 'The Merina kingdom (A) kept the island; no '
      'French conquest (1895).', 'AD', alliances=['african_council']),
    S('comoros', 'Comoros', 'state', 'Africa', {'adm0': ['COM'], 'adm1': {'FRA': ['Mayotte']}},
      ('Moroni', 43.26, -11.70), 1.3, 'Federal republic', 'neutral', 'All four islands with Maore (Mayotte).',
      'No French Mayotte (1841).', 'AD', alliances=['african_council']),
    S('mascarene', 'Mascarene Republic', 'state', 'Africa', {'adm0': ['MUS', 'IOT'], 'adm1': {'FRA': ['La Réunion']}},
      ('Port Louis', 57.50, -20.16), 2.2, 'Republic', 'neutral', 'Mauritius, Reunion, Rodrigues and the Chagos.',
      'French plantation islands (A) that federated at independence; the Chagos were never separated.', 'AD',
      alliances=['african_council']),
    S('seychelles', 'Seychelles', 'state', 'Africa', {'adm0': ['SYC']}, ('Victoria', 55.45, -4.62), 0.1, 'Republic',
      'neutral', 'Seychelles.', 'As ours.', 'A'),
    S('zimbabwe', 'Zimbabwe (Mthwakazi-Rozvi)', 'state', 'Africa', {'adm0': ['ZWE']}, ('Bulawayo', 28.58, -20.15), 21.0,
      'Federal republic of the Ndebele and Shona lands', 'neutral', 'Between the Zambezi and the Limpopo.',
      'No Rhodes and no British South Africa Company (1890): Lobengula\'s kingdom (A) and the Shona chiefdoms '
      'federated. The two rivers and the Portuguese escarpment are natural edges.', 'AD', alliances=['african_council']),
    S('lunda', 'Lunda-Luba Union', 'federation', 'Africa',
      {'adm1': {'COD': ['Katanga', 'Kasaï-Occidental', 'Kasaï-Oriental'], 'AGO': ['Lunda Norte', 'Lunda Sul'],
                'ZMB': ['North-Western', 'Copperbelt', 'Luapula', 'Northern', 'Muchinga']}},
      ('Musumba', 22.58, -8.33), 52.0, 'Federation of the Lunda, Luba, Bemba and Chokwe kingdoms', 'neutral',
      'The copper and cobalt plateau of Katanga and the Copperbelt, the Kasai diamonds.',
      'The Lunda empire of the Mwata Yamvo and the Luba kingdom (A) were broken by Leopold\'s Congo Free State; with '
      'no Belgium there was no Leopold and no Berlin Conference (1884-85) to share the basin out.', 'I',
      alliances=['african_council'], cities=[('Lubumbashi', 27.48, -11.66, 3.5)]),
    S('barotseland', 'Barotseland (Bulozi)', 'state', 'Africa',
      {'adm0': ['ZMB'], 'minus_adm1': {'ZMB': ['North-Western', 'Copperbelt', 'Luapula', 'Northern', 'Muchinga',
                                               'Eastern']}},
      ('Lealui', 23.03, -15.22), 10.0, 'Constitutional kingdom of the Litunga with the Tonga and Lenje lands', 'neutral',
      'The upper Zambezi floodplain and the Kafue: cattle-free fishing, maize, Victoria Falls.',
      'The Lozi kingdom (A) kept its protectorate-free status; Lusaka grew as its rail town.', 'AD',
      alliances=['african_council']),
    S('kongo', 'Kongo', 'state', 'Africa',
      {'adm1': {'AGO': ['Cabinda', 'Zaire', 'Uíge'], 'COD': ['Bas-Congo', 'Kinshasa City'],
                'COG': ['Pool', 'Brazzaville', 'Bouenza', 'Niari', 'Kouilou', 'Pointe Noire', 'Lékoumou']}},
      ('Mbanza Kongo', 14.24, -6.27), 40.0, 'Constitutional kingdom (manikongo) with an elected assembly', 'neutral',
      'The lower Congo on both banks: the Nshasa megacity, the Matadi rapids, oil of Cabinda.',
      'The Christian kingdom of Kongo (since 1491, A) was split by Portugal, France and Leopold in 1884-85; here only '
      'Portugal pressed it, and it recovered its old provinces on both banks.', 'AD', alliances=['african_council'],
      cities=[('Nshasa', 15.31, -4.32, 22.0)]),
    S('angola', 'Angola (Ndongo)', 'state', 'Africa',
      {'adm0': ['AGO'], 'minus_adm1': {'AGO': ['Cabinda', 'Zaire', 'Uíge', 'Lunda Norte', 'Lunda Sul']}},
      ('Luanda', 13.23, -8.84), 42.0, 'Republic (1975) succeeding Portuguese Luanda and the Ndongo-Matamba kingdoms',
      'neutral', 'The Kwanza, the Ovimbundu plateau and the south: oil, diamonds-free coast, coffee.',
      'Portuguese Luanda (1576, A) held the coast; the interior kingdoms of Ndongo-Matamba (Njinga, A) and the '
      'Ovimbundu came in as allies; Lunda and Kongo stayed outside it.', 'AD', alliances=['african_council']),
    S('nzadi', 'Nzadi Federation (the river basin)', 'federation', 'Africa',
      {'adm1': {'COD': ['Équateur', 'Bandundu', 'Orientale'],
                'COG': ['Likouala', 'Cuvette', 'Cuvette-Ouest', 'Plateaux', 'Sangha']}},
      ('Mbandaka', 18.26, 0.05), 40.0, 'Federation of river chiefdoms and the Kuba, Mangbetu and Zande kingdoms',
      'neutral', 'The equatorial forest and the middle Congo: river trade in Lingala, timber, forest law.',
      'No Congo Free State: the river towns federated in the 1950s; named for the river (nzadi, the Kongo word our '
      '"Zaire" comes from, A).', 'I', alliances=['african_council']),
    S('manyema', 'Manyema', 'state', 'Africa', {'adm1': {'COD': ['Maniema', 'Sud-Kivu', 'Nord-Kivu']}},
      ('Nyangwe', 26.19, -4.22), 22.0, 'Republic succeeding the Swahili-Arab trading state of Tippu Tip', 'neutral',
      'The eastern Congo and the Kivu lakes: tin, gold, coltan, Swahili towns.',
      'Tippu Tip\'s state (1870s-1890s, A) was destroyed by Leopold\'s Congo; here it became a Swahili republic.', 'I',
      alliances=['african_council']),
    S('dar_al_kuti', 'Dar al-Kuti (Ubangi)', 'state', 'Africa', {'adm0': ['CAF']}, ('Ndele', 20.65, 8.41), 7.0,
      'Republic succeeding the Dar al-Kuti sultanate and the Zande states', 'neutral',
      'The savanna and forest between the Chad basin and the Ubangi.',
      'The Dar al-Kuti sultanate (A) was destroyed by France in 1911; here it lived; its border is the watershed, '
      'close to ours.', 'AD', alliances=['african_council']),
    S('wadai', 'Wadai', 'state', 'Africa', {'adm0': ['TCD'], 'minus_adm1': {'TCD': ['Lac', 'Kanem']}},
      ('Abeche', 20.83, 13.83), 24.0, 'Sultanate turned republic, with Bagirmi', 'neutral',
      'The Sahel from the Shari to Darfur and the Tibesti.',
      'Wadai and Bagirmi (A) were conquered by France in 1909-12; here they federated. Lake Chad\'s shore stays Bornu.',
      'AD', alliances=['african_council']),
    S('bornu', 'Bornu', 'state', 'Africa',
      {'adm1': {'NGA': ['Borno', 'Yobe'], 'NER': ['Diffa'], 'TCD': ['Lac', 'Kanem'], 'CMR': ['Extrême-Nord']}},
      ('Kukawa', 13.56, 12.92), 19.0, 'Sultanate (the mai and shehu line) with an elected council', 'neutral',
      'The thousand-year kingdom round Lake Chad.',
      'Kanem-Bornu (A) was split three ways by Britain, France and Germany in 1893-1902; here it kept the lake.', 'AD',
      alliances=['african_council']),
    S('sokoto', 'Sokoto Caliphate', 'federation', 'Africa',
      {'adm1': {'NGA': ['Sokoto', 'Kebbi', 'Zamfara', 'Katsina', 'Kano', 'Jigawa', 'Kaduna', 'Bauchi', 'Gombe',
                        'Niger', 'Adamawa', 'Taraba', 'Federal Capital Territory'],
                'NER': ['Maradi', 'Zinder', 'Tahoua'], 'CMR': ['Adamaoua', 'Nord']}},
      ('Sokoto', 5.24, 13.06), 130.0, 'Federal caliphate of the Hausa-Fulani emirates with an elected assembly (1950s)',
      'neutral', 'The Hausa emirates from Sokoto to Adamawa: Kano\'s cloth and leather, cotton, groundnuts.',
      'The caliphate (1804, A) fell to Britain in 1903; here it stayed whole, including its Adamawa emirate (now in '
      'Cameroon) and the Hausa towns of the Niger borderland.', 'AD', alliances=['african_council'],
      cities=[('Kano', 8.52, 12.00, 6.0)]),
    S('yoruba', 'Oyo (the Yoruba states)', 'federation', 'Africa',
      {'adm1': {'NGA': ['Oyo', 'Ogun', 'Lagos', 'Osun', 'Ondo', 'Ekiti', 'Kwara']}}, ('Oyo', 3.93, 7.85), 67.0,
      'Federation of the Yoruba kingdoms under the Alaafin', 'neutral',
      'The Yoruba forest and savanna with the megacity port of Eko.',
      'The Yoruba wars ended in an 1886 peace (A) brokered by Britain; here by the Oyo council itself, which federated '
      'the kingdoms without a Lagos colony.', 'I', alliances=['african_council'], cities=[('Eko', 3.39, 6.45, 30.0)]),
    S('edo_aro', 'Edo-Aro Federation', 'federation', 'Africa',
      {'adm1': {'NGA': ['Edo', 'Delta', 'Bayelsa', 'Rivers', 'Akwa Ibom', 'Cross River', 'Abia', 'Imo', 'Anambra', 'Enugu',
                        'Ebonyi', 'Benue', 'Kogi', 'Plateau', 'Nassarawa']}},
      ('Edo (Benin City)', 5.63, 6.34), 94.0, 'Federation of the Benin kingdom, the Aro-led Igbo towns, the delta states '
      'and the Benue peoples', 'neutral',
      'The lower Niger, the delta and the Benue: oil, palm, the Benin bronzes still in Benin.',
      'The 1897 sack of Benin and the 1901 Aro expedition (A) were British; here neither happened.', 'I',
      alliances=['african_council']),
    S('dahomey', 'Dahomey', 'state', 'Africa', {'adm0': ['BEN']}, ('Abomey', 1.99, 7.18), 18.0, 'Republic', 'neutral',
      'The Fon kingdom and its coast.', 'Dahomey (A) was conquered by France in 1894; here it reformed itself. '
      'Borders close to ours: the Yoruba and Borgu edges.', 'AD', alliances=['african_council']),
    S('asante', 'Asante', 'federation', 'Africa', {'adm0': ['GHA', 'TGO']}, ('Kumasi', -1.62, 6.69), 53.0,
      'Federal kingdom (Asantehene) with the Fante, Ewe and northern states', 'neutral',
      'The forest kingdom with the Gold Coast and the Ewe lands: gold, cocoa, the Volta dam.',
      'Asante (A) was conquered by Britain in 1900; here the Gold Coast forts were bought out by Asante in the 1870s '
      'and the Ewe joined it, not a German Togo.', 'AD', alliances=['african_council']),
    S('kong', 'Kong (Ivory Coast)', 'federation', 'Africa', {'adm0': ['CIV']}, ('Abidjan', -4.01, 5.36), 37.0,
      'Federation of the Kong, Baule, Agni and Senufo states', 'neutral', 'The coast and savanna west of Asante: cocoa.',
      'Kong (A) was burned by Samori in 1897 and its land became French; here it survived. Borders: the Cavally, the '
      'Volta watershed and the Asante edge.', 'AD', alliances=['african_council']),
    S('mossi', 'Moogo (Mossi kingdoms)', 'state', 'Africa', {'adm0': ['BFA']}, ('Wogodogo', -1.52, 12.37), 30.0,
      'Constitutional monarchy of the Mogho Naba', 'neutral', 'The Volta plateau.',
      'The Mossi kingdoms (A, since the 1400s) were French from 1896; here independent.', 'AD',
      alliances=['african_council']),
    S('mali', 'Mali (Segou and Masina)', 'state', 'Africa',
      {'adm0': ['MLI'], 'minus_adm1': {'MLI': ['Gao', 'Kidal', 'Timbuktu']}}, ('Segou', -6.26, 13.43), 30.0,
      'Republic succeeding the Bambara and Masina states', 'neutral', 'The inner Niger delta and the Bambara lands.',
      'The French conquest (1880s-90s) never came; the states federated in 1960 under the old name.', 'AD',
      alliances=['african_council']),
    S('songhai', 'Songhai', 'state', 'Africa',
      {'adm1': {'NER': ['Tillabéri', 'Niamey', 'Dosso'], 'MLI': ['Gao']}}, ('Gao', -0.04, 16.27), 10.5,
      'Republic of the Songhai and Zarma', 'neutral', 'The middle Niger from Gao to Niamey.',
      'The Songhai and Zarma (A) were never split between French colonies.', 'I', alliances=['african_council']),
    S('kel_tamasheq', 'Kel Tamasheq Confederacy (Azawagh and Air)', 'confederacy', 'Africa',
      {'adm1': {'MLI': ['Kidal', 'Timbuktu'], 'NER': ['Agadez']}}, ('Agadez', 7.99, 16.97), 2.0,
      'Confederacy of Tuareg drum-groups and the Timbuktu council', 'neutral',
      'The Sahara of the Tuareg: Timbuktu, the Air, uranium, salt caravans.',
      'The Tuareg confederations (A) were never subdued by France (1890s-1916).', 'I', alliances=['african_council']),
    S('senegambia', 'Senegambia', 'state', 'Africa', {'adm0': ['SEN', 'GMB', 'GNB']}, ('Ndar', -16.49, 16.03), 28.0,
      'Republic (1960) of the Wolof, Serer, Mandinka and Kaabu lands', 'neutral',
      'From the Senegal to the Geba: groundnuts, fish, the port of Dakar.',
      'French Saint-Louis (1659, A) was the one colony here; the Gambia was never a British strip and Portuguese '
      'Guinea joined the Kaabu lands at independence.', 'AD', alliances=['african_council'],
      cities=[('Dakar', -17.44, 14.69, 6.0)]),
    S('futa_jallon', 'Futa Jallon (Guinea)', 'state', 'Africa', {'adm0': ['GIN']}, ('Timbo', -11.84, 10.63), 18.0,
      'Republic succeeding the Futa Jallon imamate', 'neutral', 'The Futa Jallon highlands and the Guinea coast: '
      'bauxite.', 'The imamate (A) was French from 1896; here independent; borders close to the imamate\'s.', 'AD',
      alliances=['african_council']),
    S('sierra_leone', 'Sierra Leone', 'state', 'Africa', {'adm0': ['SLE']}, ('Freetown', -13.23, 8.48), 11.0,
      'Republic', 'neutral', 'The freed-people colony of 1787 and its hinterland.',
      'Founded by abolitionists (A), independent of silver.', 'A', alliances=['african_council']),
    S('liberia', 'Liberia', 'state', 'Africa', {'adm0': ['LBR']}, ('Monrovia', -10.80, 6.30), 7.0, 'Republic', 'neutral',
      'The freed-people republic of 1847.', 'Founded from the Atlantic Republic\'s freedmen societies as in our world '
      '(A).', 'A', alliances=['african_council']),
    S('mauritania', 'Bidan Emirates (Mauritania)', 'federation', 'Africa', {'adm0': ['MRT']}, ('Atar', -13.05, 20.52),
      6.0, 'Federation of the Trarza, Brakna, Adrar and Tagant emirates', 'neutral', 'The western Sahara\'s emirates.',
      'The emirates (A) were French from 1903-1934; here they federated.', 'AD', alliances=['african_council']),
    S('cape_verde', 'Cape Verde', 'state', 'Africa', {'adm0': ['CPV']}, ('Praia', -23.51, 14.93), 0.6, 'Republic',
      'neutral', 'The islands.', 'Portuguese since 1462 (A).', 'A'),
    S('bamum', 'Bamum Federation (Cameroon)', 'federation', 'Africa',
      {'adm0': ['CMR'], 'minus_adm1': {'CMR': ['Extrême-Nord', 'Adamaoua', 'Nord']}}, ('Foumban', 10.90, 5.73), 25.0,
      'Federation of the Bamum, Bamileke, Duala and Beti states', 'neutral',
      'The grassfields and the Cameroon coast: cocoa, the port of Douala; Njoya\'s Bamum script (A) is taught.',
      'No German Kamerun (1884): King Njoya\'s Bamum (A) led the grassfield kingdoms; the north is Sokoto and Bornu.',
      'I', alliances=['african_council']),
    S('ogooue', 'Ogooue Union (Gabon and Rio Muni)', 'federation', 'Africa', {'adm0': ['GAB', 'GNQ']},
      ('Lambarene', 10.24, -0.70), 5.0, 'Union of the Fang, Myene and Bubi councils', 'neutral',
      'The Ogooue basin, the Gabon estuary and Bioko: oil, manganese, forest.',
      'No French Gabon or Spanish Guinea: the Fang and coastal towns federated.', 'I', alliances=['african_council']),
    S('sao_tome', 'Sao Tome and Principe', 'state', 'Africa', {'adm0': ['STP']}, ('Sao Tome', 6.73, 0.34), 0.25,
      'Republic', 'neutral', 'The islands.', 'Portuguese since 1470s (A).', 'A'),
    S('cape', 'Cape Republic', 'state', 'Africa',
      {'adm1': {'ZAF': ['Western Cape', 'Northern Cape', 'Eastern Cape']}}, ('Kaapstad', 18.42, -33.92), 16.0,
      'Republic of the Cape (Afrikaans, Xhosa, Khoekhoe); the United Provinces\' former colony', 'neutral',
      'The Cape and the Xhosa lands: wine, fruit, the sea route\'s harbour.',
      'The Dutch Cape (1652, A) was never taken by Britain (1795/1806 was to guard the India route); it became a '
      'republic in 1910 with the Xhosa lands after the frontier wars.', 'AD', alliances=['african_council']),
    S('transvaal', 'South African Republic (Transvaal)', 'state', 'Africa',
      {'adm1': {'ZAF': ['Gauteng', 'North West', 'Limpopo', 'Mpumalanga', 'Free State']}}, ('Tshwane', 28.19, -25.75),
      36.0, 'Republic (Sotho, Tswana, Afrikaans, Pedi, Venda)', 'partner',
      'The highveld and the Witwatersrand gold: in a silver-poor Europe the world\'s gold mine; a buyer of Federation '
      'seismic and mining engineering.',
      'The Boer republics (A) were annexed by Britain in 1900; here the Free State and Transvaal united (1890s) and, '
      'after the 1950s franchise, became majority-ruled.', 'AD', trade=0.2, alliances=['african_council']),
    S('kwazulu', 'KwaZulu', 'state', 'Africa', {'adm1': {'ZAF': ['KwaZulu-Natal']}}, ('oNdini', 31.42, -28.33), 12.0,
      'Constitutional kingdom', 'neutral', 'The Zulu kingdom with the Natal coast and Durban.',
      'No British invasion (1879): the kingdom (A) kept Natal as well.', 'AD', alliances=['african_council']),
    S('lesotho', 'Lesotho', 'state', 'Africa', {'adm0': ['LSO']}, ('Maseru', 27.48, -29.31), 2.4,
      'Constitutional monarchy', 'neutral', 'Moshoeshoe\'s mountain kingdom.', 'As ours (A).', 'A',
      alliances=['african_council']),
    S('eswatini', 'Eswatini', 'state', 'Africa', {'adm0': ['SWZ']}, ('Lobamba', 31.20, -26.45), 1.3, 'Monarchy',
      'neutral', 'The Swazi kingdom.', 'As ours (A).', 'A', alliances=['african_council']),
    S('botswana', 'Botswana', 'state', 'Africa', {'adm0': ['BWA']}, ('Serowe', 26.71, -22.39), 2.8,
      'Republic of the Tswana kingdoms', 'neutral', 'The Kalahari and the Okavango.',
      'Khama III (A) united the Tswana; the borders follow the Kalahari edges as ours roughly do.', 'AD',
      alliances=['african_council']),
    S('namib', 'Namib Federation', 'federation', 'Africa', {'adm0': ['NAM']}, ('Otjomuise', 17.08, -22.56), 3.2,
      'Federation of the Ovambo kingdoms and the Herero and Nama councils', 'neutral',
      'The Namib and the Ovambo floodplain: uranium, fish, diamonds of the coast.',
      'No German South West Africa (1884) and so no 1904 genocide: the Herero and Nama councils survived.', 'I',
      alliances=['african_council']),

    # =========================================================================================== STATELESS
    S('antarctica', 'Antarctic Treaty Zone', 'stateless region', 'Antarctica', {'adm0': ['ATA']}, None, 0.004,
      'No state; research stations under a treaty', 'neutral', 'Stations only.', 'As ours (a 1959-style treaty).', 'A'),
    S('southern_ocean_islands', 'Southern Ocean Islands (treaty reserve)', 'stateless region', 'Antarctica',
      {'adm0': ['SGS', 'HMD', 'ATF'], 'minus_adm1': {'ATF': ['ATF-5919']}}, None, 0.0003, 'No state; weather stations', 'neutral',
      'South Georgia, Kerguelen, Heard and the sub-Antarctic islands.',
      'No British or French claim was pressed for islands without an empire behind them; they joined the Antarctic '
      'reserve.', 'I'),
    S('spratly_shoals', 'Spratly Shoals (contested reserve)', 'stateless region', 'Asia', {'adm1': {'PGA': ['PGA+00?']}},
      None, 0.0, 'No state; claimed by China and Maynila, held as a fishing reserve', 'neutral',
      'Reefs of the South China Sea.', 'Claims overlap since the 1930s.', 'I'),
    S('clipperton', 'Clipperton (Federation reserve)', 'stateless region', 'North America', {'adm1': {'CLP': ['CLP+00?']}},
      None, 0.0, 'Uninhabited bird reserve under the Federation\'s Pacific watch', 'self',
      'An atoll off the Silver Route.', 'No French claim (1858) for a France without Pacific bases.', 'I'),
]

ALLIANCES = [
    dict(id='concord', name='Concord of the Continent', kind='treaty', founded=1921, seat='Tenochtitlan',
         note='Non-aggression, shared quake and drought relief, no foreign bases; each answers "in its own manner" '
              '(canon). Members: the Federation, Tawantinsuyu, the Maya League, the Allied Nations, the Northern '
              'Confederacies, the Free Caribbean.', tag='I'),
    dict(id='pacific_compact', name='Pacific Compact', kind='defence', founded=1957, seat='Acapolco',
         note='Federation, Tawantinsuyu, Maynila: sea lanes, escort and mutual rescue (canon); grew from the Two Suns '
              'treaty of 1957.', tag='I'),
    dict(id='silver_weights', name='Silver Weights Convention', kind='trade', founded=1871, seat='Tlacopan',
         note='The Federation chairs; China and the Atlantic Republic hold seats; Maynila and Tawantinsuyu attend the '
              'yearly Silver Weighing; 2035 revision due (China wants a silver-gold basket).', tag='I'),
    dict(id='two_seas', name='Council of the Two Seas', kind='trade', seat='Acapolco and Coatzacualco in turn',
         note='Pacific and Gulf shipping and anti-piracy; Maynila and the Free Caribbean seated (canon).', tag='I'),
    dict(id='nauhcampa_round', name='Nauhcampa Round (the four directions)', kind='treaty',
         seat='rotating: Tenochtitlan, Qosqo, Ichkaansiho\', Onondaga',
         note='Summit every 260 days on 1 Ollin, round hall, no head table (canon); observers: Muisca Union, Amazon '
              'Confederacies, Brasil, Wallmapu (canon).',
         observers=['muisca_union', 'amazon_confederacies', 'brasil', 'wallmapu'], tag='I'),
    dict(id='allied_guarantee', name='Allied Nations guarantee', kind='defence', seat='Tenochtitlan',
         note='Federation defence consultation for the interior nations, a buffer against the Atlantic Republic '
              '(canon); its members are the Allied Nations.', tag='I'),
    dict(id='wampum_cord', name='Wampum-and-cord treaty (the Northern Confederacies)', kind='treaty', seat='Onondaga',
         note='The old alliance of the Federation with the Northern Confederacies, renewed by an exchange of a wampum '
              'belt and a knotted cord; Great Lakes timber (canon).', tag='I'),
    dict(id='silver_bloc', name='Silver bloc', kind='trade',
         note='Federation, Tawantinsuyu, Maynila, the Free Caribbean and, loosely, the Maya League (canon).', tag='I'),
    dict(id='atlantic_bloc', name='Atlantic bloc', kind='trade',
         note='Atlantic Republic, British North and Britain, with the Gulf commercial houses (canon names the first '
              'two).', tag='I'),
    dict(id='southeastern_council', name='Council of the Southeastern Nations', kind='treaty', seat='Chota',
         note='Trade and border consultation among the Cherokee, Muscogee, Choctaw-Chickasaw and Calusa-Timucua; '
              'consults the Federation on the Mississippi (canon: "trade, border consultation").', tag='I'),
    dict(id='european_concert', name='European Concert', kind='trade', seat='Brussels',
         note='The 1815 concert of powers grown into a customs and consultation council; no common army.', tag='I'),
    dict(id='arabian_sea_league', name='Arabian Sea League', kind='trade', seat='Muscat',
         note='The monsoon ports from Zanzibar to Ceylon: shipping, fisheries, the dhow-to-container trade.', tag='I'),
    dict(id='delhi_council', name='Delhi Council', kind='trade', seat='Delhi',
         note='Customs and rivers council of the Mughal successor states (founded 1950s); the Indus and Ganges waters.',
         tag='I'),
    dict(id='straits_council', name='Straits Council', kind='trade', seat='Singapura',
         note='South-East Asian states of the straits and the Mekong: navigation, fisheries, tariffs.', tag='I'),
    dict(id='african_council', name='Council of African States', kind='treaty', seat='Addis Ababa',
         note='All African states but the Maghreb and Egypt; consultation, river basins.', tag='I'),
]

GALLEON = [[-99.89, 16.85], [-105.0, 15.5], [-125.0, 13.3], [-150.0, 13.0], [-175.0, 13.3], [160.0, 13.6],
           [144.8, 13.4], [140.0, 13.0], [126.0, 12.6], [124.25, 12.55], [123.6, 12.45], [122.7, 12.6], [121.9, 12.95],
           [121.1, 13.55], [120.65, 13.8], [120.55, 14.3], [120.8, 14.5], [120.95, 14.58]]
ROUTES = [
    dict(id='silver_route', name='Silver Route', from_='excan_tlatoloyan', to='maynila', via=GALLEON[1:-1],
         from_point=[-99.89, 16.85], to_point=[120.95, 14.58],
         goods=['silver by weight', 'cacao', 'cochineal', 'composites', 'vaccines', 'chips', 'silk', 'porcelain', 'rice'],
         volume='high', note='Acapolco to Maynila, about three weeks (canon); the Fujian junk crossing of ~1537, regular '
                              'by the 1570s. Wing-sail freighters.'),
    dict(id='silver_route_canton', name='Silver Route: Maynila to Canton', from_='maynila', to='china',
         via=[[120.5, 14.35], [120.0, 14.6], [119.3, 16.0], [116.8, 19.5], [114.2, 21.6], [113.75, 22.3], [113.6, 22.75]],
         from_point=[120.95, 14.58], to_point=[113.26, 23.13], goods=['silver by weight', 'chips', 'machines', 'silk'],
         volume='high', note='The China leg; Canton houses settle by silver weight.'),
    dict(id='northern_gyre', name='Northern return (the Kuroshio)', from_='china', to='excan_tlatoloyan',
         via=[[125.0, 30.0], [142.0, 36.0], [160.0, 40.0], [-175.0, 41.0], [-150.0, 40.0], [-128.0, 36.0], [-120.5, 34.0],
              [-110.0, 22.0]],
         from_point=[121.47, 31.23], to_point=[-99.89, 16.85], goods=['machines', 'chips', 'silk', 'tea'], volume='high',
         note='The return leg Mexica pilots learned from the Fujian junks: the Kuroshio and the westerlies, landfall '
              'off the Pacific Shore, down the coast past Yaanga to Acapolco.'),
    dict(id='gulf_route', name='Gulf Route', from_='gulf_coast', to='free_caribbean',
         via=[[-94.2, 18.6], [-93.0, 19.6], [-90.4, 21.9], [-88.0, 22.45], [-86.2, 22.3], [-84.6, 22.6]],
         from_point=[-94.43, 18.15], to_point=[-82.38, 23.13],
         goods=['cacao', 'cochineal', 'cloth', 'oil', 'sugar', 'tobacco', 'rum'], volume='high',
         note='Coatzacualco to Havana and Santo Domingo since the 1580s (canon); shadowed by an Atlantic squadron since '
              'the 2029 convoy incident.'),
    dict(id='tehuantepec_bridge', name='Tehuantepec land bridge (freight maglev)', from_='gulf_coast', to='huaxyacac',
         via=[[-94.75, 17.6], [-94.95, 17.0], [-95.1, 16.55]], from_point=[-94.43, 18.15], to_point=[-95.20, 16.17],
         goods=['containers', 'oil', 'grain'], volume='high',
         note='The interoceanic link: Coatzacualco to the Pacific harbour at Tecuantepec; the reason no Panama canal '
              'was ever paid for.'),
    dict(id='two_suns_route', name='Two Suns route', from_='excan_tlatoloyan', to='tawantinsuyu',
         via=[[-95.0, 14.8], [-90.0, 12.0], [-85.0, 8.0], [-80.5, 3.5], [-81.3, -1.0], [-81.5, -6.0]],
         from_point=[-99.89, 16.85], to_point=[-77.15, -12.05],
         goods=['lithium', 'copper', 'tin', 'potatoes', 'cacao', 'vaccines', 'seismic isolators'], volume='medium',
         note='Acapolco to Rimaq (Callao): copper-for-cacao since the 1957 Two Suns treaty; Ecuador-West Mexico sea '
              'trade is attested from about 600 CE.'),
    dict(id='atlantic_lane', name='Gulf-Atlantic lane', from_='gulf_coast', to='atlantic_republic',
         via=[[-92.0, 21.0], [-86.0, 24.0], [-81.0, 24.2], [-79.6, 26.5], [-77.5, 31.5], [-74.5, 36.5], [-73.7, 40.2]],
         from_point=[-94.43, 18.15], to_point=[-74.00, 40.71], goods=['grain', 'finance', 'aerospace parts', 'oil',
                                                                       'chocolate', 'textiles'],
         volume='medium', note='Coatzacualco to New York through the Florida Strait; the first Republic embassy came '
                               'this way in 1796 (canon).'),
    dict(id='maya_coast', name='Xicalanco coast road', from_='gulf_coast', to='maya_league',
         via=[[-93.5, 18.6], [-91.8, 18.7], [-90.8, 19.6]], from_point=[-94.43, 18.15], to_point=[-89.62, 21.28],
         goods=['cacao', 'honey', 'timber', 'water'], volume='medium',
         note='The pochteca coast route to the Maya ports (Xicalanco trade is attested) and the Usumacinta water deal.'),
    dict(id='northern_rail', name='Silver line and the northern rail', from_='excan_tlatoloyan', to='comancheria',
         via=[[-99.35, 19.85], [-100.45, 20.75], [-101.75, 21.95], [-102.58, 22.77], [-104.4, 25.2], [-106.1, 28.0],
              [-103.0, 31.0], [-98.49, 29.42], [-97.4, 32.7]],
         from_point=[-99.13, 19.43], to_point=[-97.34, 37.69], goods=['silver', 'grain', 'maize', 'cattle-free meat',
                                                                       'oil'],
         volume='medium', note='Tenochtitlan to Zacatecco and the Red River crossings into the Allied Nations.'),
    dict(id='hawaii_lane', name="Hawai'i lane", from_='excan_tlatoloyan', to='hawaii',
         via=[[-110.0, 19.0], [-130.0, 20.0], [-150.0, 21.0]], from_point=[-99.89, 16.85], to_point=[-157.86, 21.31],
         goods=['cacao', 'composites', 'fruit'], volume='low', note='Acapolco to Honolulu.'),
]
for r in ROUTES:
    r['from'] = r.pop('from_')

FLASHPOINTS = [
    dict(name='Xoconochco border posts', lon=-92.15, lat=14.70,
         note='The Maya League claims two river-mouth posts; the 2031 cacao-labour clash; the Treaty of Chiapas belt '
              'under review (canon).'),
    dict(name='Gulf lane and the Atlantic squadron', lon=-90.0, lat=23.5,
         note='An Atlantic Republic squadron has shadowed the Gulf Route since the 2029 convoy incident; Two Seas '
              'hotline (canon).'),
    dict(name='Usumacinta water lever', lon=-91.42, lat=17.47,
         note='The 2035 drought hits the Maya League; the Federation\'s water-for-cacao offer is called a lever by the '
              'Maya council (canon).'),
    dict(name='Silver Weights revision', lon=-99.19, lat=19.46,
         note='China wants a silver-gold basket; the Treasurer of Tlacopan refuses (canon).'),
    dict(name='The AI-reading dispute (Texcoco dike halls)', lon=-99.10, lat=19.43,
         note='The day-sign booth scandal and a Chinese early-warning proposal that would read, not only count (canon).'),
    dict(name='Northern frontier at Zacatecco', lon=-102.58, lat=22.77,
         note='The jaguar order\'s northern command; northern river water (our Rio Grande) and the Red River crossings (canon).'),
    dict(name='Allegheny front', lon=-80.0, lat=40.44,
         note='Fear (4) of the canon: the Atlantic Republic pushing west into the interior; Haudenosaunee and Ohio '
              'Confederacy posts face Republic towns across the Kittatinny and the Blue Ridge.'),
    dict(name='Darien canal question', lon=-79.0, lat=8.9,
         note='The Atlantic Republic again proposes a sea-level canal through the Isthmus Confederacy; the Federation '
              'answers with Tehuantepec maglev tariffs.'),
    dict(name='Spratly shoals', lon=114.5, lat=10.0, note='China and Maynila fishing fleets on the same reefs.'),
    dict(name='Haishenwai and the Ussuri', lon=131.9, lat=43.1,
         note='Russia\'s old claim to the Pacific coast it never got; border patrols on the Ussuri.'),
    dict(name='Indus waters', lon=71.5, lat=30.0, note='Punjab\'s dams against Sindh\'s delta; the Delhi Council arbitrates.'),
]

MILITARY = [
    dict(state='excan_tlatoloyan',
         posture='The dike doctrine: denial and resilience, never threat; eagle order (civil defence and rescue) 380,000, '
                 'jaguar order 210,000, lake and sea flotilla 25,000, sky and watch 18,000, reserve 4.2 M; 2.3 % of '
                 'GDP; no nuclear weapons, no bases in the capital, no foreign bases (canon).',
         bases=[dict(name='Acapolco naval hall', lon=-99.89, lat=16.85),
                dict(name='Northern frontier command, Zacatecco', lon=-102.58, lat=22.77),
                dict(name='Texcoco dike halls (watch room and cyber unit; not a base)', lon=-99.10, lat=19.43),
                dict(name='Popocatepetl ash zone (drill ground)', lon=-98.70, lat=19.10),
                dict(name='Red River crossing posts', lon=-96.0, lat=33.6)]),
    dict(state='gulf_coast', posture='Federal naval hall in the treaty port (canon).',
         bases=[dict(name='Coatzacualco naval hall', lon=-94.43, lat=18.15)]),
    dict(state='xoconochco', posture='Federal frontier posts and the satellite launch pad (canon).',
         bases=[dict(name='Xoconochco launch pad', lon=-92.75, lat=15.10),
                dict(name='Suchiate frontier posts', lon=-92.20, lat=14.70)]),
    dict(state='huaxyacac', posture='Guard of the Tehuantepec land bridge (canon).',
         bases=[dict(name='Tehuantepec land-bridge guard', lon=-95.20, lat=16.30)]),
    dict(state='atlantic_republic',
         posture='Largest navy and air force of the world; nuclear armed; a Gulf squadron shadows the Gulf Route.',
         bases=[dict(name='Fleet base, Norfolk', lon=-76.30, lat=36.95),
                dict(name='Gulf squadron, Charleston', lon=-79.93, lat=32.78),
                dict(name='Bermuda station', lon=-64.78, lat=32.30)]),
    dict(state='china', posture='Largest army; nuclear armed; a blue-water Pacific fleet; non-aligned.',
         bases=[dict(name='South Sea fleet, Canton', lon=113.26, lat=23.13),
                dict(name='North Pacific fleet, Haishenwai', lon=131.89, lat=43.12)]),
    dict(state='tawantinsuyu', posture='Strongest land army of South America; defensive; Pacific Compact escorts.',
         bases=[dict(name='Rimaq sea guard', lon=-77.15, lat=-12.05), dict(name='Qosqo defence house', lon=-71.96,
                                                                             lat=-13.55)]),
    dict(state='maya_league', posture='Small forest-based defence force; the 20 km demilitarised belt (canon).',
         bases=[dict(name='Usumacinta forest command', lon=-91.40, lat=17.20)]),
    dict(state='maynila', posture='Pacific Compact navy: escort and rescue on the Silver Route.',
         bases=[dict(name='Maynila bay', lon=120.95, lat=14.55), dict(name='Jolo sea guard', lon=121.0, lat=6.05)]),
    dict(state='russia', posture='Land power without a warm Pacific port; nuclear capability renounced in 1991.',
         bases=[dict(name='Sovetskaya Gavan', lon=140.25, lat=48.97)]),
]
