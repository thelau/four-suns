# ================================================================== OLD WORLD (drift from 1546; see world_gazetteer.md s.1)
# Spliced into build_world_states.py. Every entry carries its reason: changed borders follow one of the League-world
# chains (Kusamil and the Dutch Atlantic; Darien; no Belgium; a stronger Dutch Asia; an Atlantic-only Columbia in the
# Pacific war) or a named contingency; unchanged borders say why they held.
GROWTH = {'Eastern Africa': 1.47, 'Middle Africa': 1.52, 'Western Africa': 1.47, 'Southern Africa': 1.17,
          'Northern Africa': 1.24, 'Western Asia': 1.20, 'Central Asia': 1.20, 'Southern Asia': 1.13,
          'South-Eastern Asia': 1.09, 'Eastern Asia': 0.97, 'Northern Europe': 1.03, 'Western Europe': 1.01,
          'Southern Europe': 0.97, 'Eastern Europe': 0.93, 'Australia and New Zealand': 1.15, 'Melanesia': 1.30,
          'Micronesia': 1.10, 'Polynesia': 1.08, 'Seven seas (open ocean)': 1.05, 'Caribbean': 1.03,
          'Northern America': 1.0, 'Central America': 1.0, 'South America': 1.08, 'Antarctica': 1.0}
POP_OVERRIDE = {'china': 1380.0, 'india': 1450.0, 'bengal': 291.0, 'pakistan': 270.0, 'nigeria': 290.0, 'korea': 77.0,
                'japan': 117.0, 'russia': 147.0, 'philippines': 128.0, 'indonesia': 325.0, 'north_borneo': 7.6,
                'new_guinea': 17.6, 'ethiopia': 155.0, 'egypt': 125.0, 'england': 64.5, 'scotland': 5.6,
                'netherlands': 26.5, 'france': 73.0, 'kanaky': 0.3, 'germany': 83.0, 'persia': 93.0}

GBR_SCOT = [f['properties']['adm1_code'] for f in json.load(open(os.path.join(D, 'ne_10m_admin_1_states_provinces.geojson')))
            ['features'] if f['properties']['adm0_a3'] == 'GBR' and f['properties']['geonunit'] == 'Scotland']
WALLONIA = ['BEL-2', 'BEL-3476', 'BEL-3477', 'BEL-3481', 'BEL-3482']
NBORNEO = ['MYS-1186', 'MYS-1187', 'MYS-4833']
PAPUA = ['IDN-558', 'IDN-1933']
WBENGAL = 'IND-3257'

OW = []


def ow(codes, id, name, cap, lon, lat, gov, note, rel='neutral', trade=None, tag='A', kind='state', cities=(),
       adm1=(), minus=()):
    OW.append(dict(codes=codes if isinstance(codes, list) else [codes], id=id, name=name, cap=(cap, lon, lat), gov=gov,
                   note=note, rel=rel, trade=trade, tag=tag, kind=kind, cities=list(cities), adm1=list(adm1),
                   minus=list(minus)))


# reasons for borders that held (no blanket rule: each region says why)
EU_OLD = 'An old kingdom or nation on its own language line, which the Atlantic drift did not move'
EAST = ('Eastern Europe\'s 20th century ran close to ours (the empires fell in a great war fought, as ours, over '
        'Europe, with Columbia on the Atlantic side), so its national states stand on their language lines')
BALK = 'The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state'
MIDE = ('The Ottoman empire fell after the great war as in ours and its Arab provinces became mandates; this one kept '
        'our mandate-era frame')
CENT = 'Russian Central Asia, then a Soviet republic; independent in 1991 as ours'
AFR = ('African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch '
       'Cape, a French Gambia); this one kept its colonial-era frame')
CACAO = ' Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League\'s Atlantic rival.'
SISAL = ' Its sisal competes with League henequen cordage.'

# --- Europe: Atlantic changes (Dutch, Darien), the rest close to ours with reasons
ow(['GBR', 'JEY', 'GGY', 'IMN', 'BMU', 'FLK', 'SGS', 'SHN', 'IOT', 'PCN'], 'england', 'England', 'London', -0.12, 51.51,
   'Parliamentary monarchy (England, Wales and Northern Ireland)',
   'No Act of Union in 1707: Scotland stayed a separate kingdom (see Scotland), so the state is England, with Wales, '
   'Ulster and the Atlantic islands. London is half of the League\'s "Atlantic Europe" (shipping insurance, wing-sail '
   'finance, the Atlantic route\'s end) and still inside that bloc. Never held British Honduras or the Cape; holds '
   'Bermuda, the Falklands and the South Atlantic islands.', 'partner', 3.0, 'AD', minus=GBR_SCOT)
ow([], 'scotland', 'Scotland', 'Edinburgh', -3.19, 55.95, 'Parliamentary monarchy',
   'The Company of Scotland\'s Darien colony (1698) survived on supplies bought at the Kusamil free port, so Scotland '
   'was never bankrupted into the 1707 union; it kept its own crown after 1714 and its own state. North Sea oil, '
   'Atlantic shipping, a member of Atlantic Europe.', 'neutral', None, 'I', adm1=GBR_SCOT)
ow('IRL', 'ireland', 'Ireland', 'Dublin', -6.26, 53.35, 'Republic',
   'Free in 1922 as ours, partitioned as ours (Ulster stayed with the English crown); member of Atlantic Europe.', tag='A')
ow(['NLD', 'BEL', 'ABW', 'CUW', 'SXM'], 'netherlands', 'Netherlands', 'Amsterdam', 4.90, 52.37, 'Parliamentary monarchy',
   'The Dutch revolt took all the Dutch-speaking provinces: Spain\'s treasure fleets were bled at the Yucatán Channel by '
   'Sea Beggars watering at Kusamil, and Parma\'s reconquest of the 1580s stalled, so Flanders, Brabant and Antwerp '
   'stayed with the Republic (no Belgium was ever made). Amsterdam and Antwerp, the first friends of Kusamil, are the '
   'other half of Atlantic Europe; keeps Aruba, Curaçao and Sint Maarten.', 'partner', 4.0, 'I', minus=WALLONIA)
ow(['FRA', 'LUX', 'MCO', 'MAF', 'BLM', 'PYF', 'WLF', 'ATF'], 'france', 'France', 'Paris', 2.35, 48.86, 'Republic',
   'The Walloon south and Luxembourg, left to Spain when the Dutch took Flanders, fell to Louis XIV\'s wars (1667-84) and '
   'stayed French. Keeps Guiana, Guadeloupe, Martinique and Polynesia; Monaco absorbed in 1861; tied to Quebec by '
   'language; nuclear-armed; member of Atlantic Europe.', 'neutral', 1.5, 'I', adm1=WALLONIA)
ow('DEU', 'germany', 'Germany', 'Berlin', 13.40, 52.52, 'Federal republic',
   'Unified in 1871 and reunified in 1990 as ours: the German question was settled in Europe\'s wars, which ran close '
   'to ours. Machinery for the League\'s solar works and desalination plant; member of Atlantic Europe.', 'neutral', 1.0)
ow('DNK', 'denmark', 'Denmark', 'Copenhagen', 12.57, 55.68, 'Parliamentary monarchy',
   'Kept the Danish West Indies until the 1960s and never sold them to Columbia (they joined the Eastern Caribbean '
   'Federation). Member of Atlantic Europe.', tag='AD')
ow('GRL', 'kalaallit', 'Greenland', 'Nuuk', -51.72, 64.18, 'Self-governing republic in free association with Denmark',
   'Home rule as ours (1979), then full self-government in 2021 under the Arctic treaty that recognised its neighbours '
   'the Indigenous Nations of the North.', tag='AD')
ow('FRO', 'faroes', 'Faroe Islands', 'Tórshavn', -6.77, 62.01, 'Self-governing (Danish crown)', EU_OLD + '.', tag='A')
ow('ESP', 'spain', 'Spain', 'Madrid', -3.70, 40.42, 'Parliamentary monarchy',
   'Lost the Yucatán war (1527-47) and, with it, the southern Netherlands; kept New Spain, Peru and the Caribbean into '
   'the 1800s. Its home borders are the old Castilian-Aragonese ones. The League\'s old enemy, now a modest partner in '
   'Atlantic Europe; the Roman arch it brought in the 1540s is the one form the League never adopted.', 'neutral', 1.0, 'AD')
ow('PRT', 'portugal', 'Portugal', 'Lisbon', -9.14, 38.72, 'Republic',
   'Restored in 1640 as ours; Brazil\'s mother country; member of Atlantic Europe.', 'neutral', 0.5)
ow(['ITA', 'SMR', 'VAT'], 'italy', 'Italy', 'Rome', 12.50, 41.90, 'Republic',
   'Unified in 1861-70 as ours; San Marino joined the kingdom in 1861 and the Pope kept no state after 1870 (no 1929 '
   'treaty), a contingency of a different Roman settlement. Member of Atlantic Europe.', tag='AD')
ow('AND', 'andorra', 'Andorra', 'Andorra la Vella', 1.52, 42.51, 'Co-principality', EU_OLD + ' (since 1278).')
ow(['CHE', 'LIE'], 'switzerland', 'Switzerland', 'Bern', 7.45, 46.95, 'Federal republic',
   'The confederation as ours; Liechtenstein joined it as a canton when the German Confederation dissolved (1866). '
   'Associated with Atlantic Europe.', tag='AD')
ow('AUT', 'austria', 'Austria', 'Vienna', 16.37, 48.21, 'Federal republic', EAST + '.')
ow('NOR', 'norway', 'Norway', 'Oslo', 10.75, 59.91, 'Parliamentary monarchy',
   'Free of Sweden in 1905 as ours; wing-sail and hull yards that trade designs with the League\'s composite-hull works; '
   'holds Svalbard.')
ow('SWE', 'sweden', 'Sweden', 'Stockholm', 18.07, 59.33, 'Parliamentary monarchy', EU_OLD + '; member of Atlantic Europe.')
ow(['FIN', 'ALD'], 'finland', 'Finland', 'Helsinki', 24.94, 60.17, 'Republic', EAST + '; member of Atlantic Europe.')
ow('ISL', 'iceland', 'Iceland', 'Reykjavík', -21.94, 64.15, 'Republic', 'Free of Denmark in 1944 as ours.')
for c, i, n, cap, lo, la in [('EST', 'estonia', 'Estonia', 'Tallinn', 24.75, 59.44),
                             ('LVA', 'latvia', 'Latvia', 'Riga', 24.11, 56.95),
                             ('LTU', 'lithuania', 'Lithuania', 'Vilnius', 25.28, 54.69),
                             ('POL', 'poland', 'Poland', 'Warsaw', 21.01, 52.23),
                             ('SVK', 'slovakia', 'Slovakia', 'Bratislava', 17.11, 48.15),
                             ('HUN', 'hungary', 'Hungary', 'Budapest', 19.04, 47.50)]:
    ow(c, i, n, cap, lo, la, 'Republic', EAST + '; member of Atlantic Europe.')
ow('CZE', 'czech_republic', 'Czech Republic', 'Prague', 14.42, 50.08, 'Republic', EAST + '; member of Atlantic Europe.',
   tag='AD')
for c, i, n, cap, lo, la, g in [('SVN', 'slovenia', 'Slovenia', 'Ljubljana', 14.51, 46.06, 'Republic'),
                                ('HRV', 'croatia', 'Croatia', 'Zagreb', 15.98, 45.81, 'Republic'),
                                ('BIH', 'bosnia', 'Bosnia and Herzegovina', 'Sarajevo', 18.41, 43.86, 'Federal republic'),
                                ('SRB', 'serbia', 'Serbia', 'Belgrade', 20.46, 44.82, 'Republic'),
                                ('MNE', 'montenegro', 'Montenegro', 'Podgorica', 19.26, 42.44, 'Republic'),
                                ('KOS', 'kosovo', 'Kosovo', 'Pristina', 21.17, 42.66, 'Republic'),
                                ('ALB', 'albania', 'Albania', 'Tirana', 19.82, 41.33, 'Republic'),
                                ('GRC', 'greece', 'Greece', 'Athens', 23.73, 37.98, 'Republic'),
                                ('BGR', 'bulgaria', 'Bulgaria', 'Sofia', 23.32, 42.70, 'Republic'),
                                ('ROU', 'romania', 'Romania', 'Bucharest', 26.10, 44.43, 'Republic'),
                                ('MDA', 'moldova', 'Moldova', 'Chișinău', 28.86, 47.01, 'Republic')]:
    ow(c, i, n, cap, lo, la, g, BALK + ('; member of Atlantic Europe.' if c in ('SVN', 'HRV', 'GRC', 'BGR', 'ROU') else '.'))
ow('MKD', 'macedonia', 'Macedonia', 'Skopje', 21.43, 42.00, 'Republic',
   BALK + '; never renamed (our 2019 Prespa compromise had no cause here).', tag='AD')
ow('UKR', 'ukraine', 'Ukraine', 'Kyiv', 30.52, 50.45, 'Republic', 'Free in 1991 as ours. ' + EAST + '.')
ow(['RUS', 'BLR'], 'russia', 'Russia', 'Moscow', 37.62, 55.75, 'Federal republic',
   'Left Russian America in 1867 (part of the Northern Nations). The 1999 union with Belarus was completed in 2008, a '
   'contingency of a less Atlantic-facing Minsk. Nuclear-armed, not one of the three poles; no presence in the '
   'Gulf-Caribbean basin.', 'neutral', 0.2, 'I')
ow('MLT', 'malta', 'Malta', 'Valletta', 14.51, 35.90, 'Republic', 'Free in 1964 as ours; member of Atlantic Europe.')
ow(['CYP', 'CYN'], 'cyprus', 'Cyprus', 'Nicosia', 33.36, 35.17, 'Federal republic',
   'One island state: the 1974 partition was a Cold War contingency that did not recur. Member of Atlantic Europe.', tag='I')
# --- Middle East and Central Asia
ow('TUR', 'turkey', 'Turkey', 'Ankara', 32.85, 39.93, 'Republic', 'The Anatolian core of the Ottoman state, as ours (1923).')
ow('GEO', 'georgia', 'Georgia', 'Tbilisi', 44.79, 41.72, 'Republic', 'An old kingdom on its own language line; free in 1991.')
ow('ARM', 'armenia', 'Armenia', 'Yerevan', 44.51, 40.18, 'Republic', 'An old nation; free in 1991.')
ow('AZE', 'azerbaijan', 'Azerbaijan', 'Baku', 49.87, 40.41, 'Republic', CENT.replace('Russian Central Asia', 'Russian '
   'Transcaucasia') + '.')
ow(['SYR', 'LBN'], 'syria', 'Syria', 'Damascus', 36.29, 33.51, 'Republic',
   'The 1920 Arab Kingdom of Syria\'s frame kept Mount Lebanon: France, holding the Walloon south and stretched in '
   'Europe, took a smaller Levant mandate and never carved out a Lebanese state.', tag='I')
ow('ISR', 'israel', 'Israel', 'Jerusalem', 35.21, 31.77, 'Parliamentary republic',
   MIDE + ' (the 1947-49 partition of the Palestine mandate); contested.')
ow('PSX', 'palestine', 'Palestine', 'Ramallah (seat of administration)', 35.20, 31.90, 'Republic',
   MIDE + '; the West Bank and Gaza as one entry; contested.')
ow('JOR', 'jordan', 'Jordan', 'Amman', 35.93, 31.95, 'Constitutional monarchy', MIDE + '.')
ow('IRQ', 'iraq', 'Iraq', 'Baghdad', 44.36, 33.31, 'Federal republic', MIDE + '.')
ow('IRN', 'persia', 'Persia', 'Tehran', 51.39, 35.69, 'Republic',
   'One of the great old states that persist; the 1935 request that foreigners say "Iran" was never made, so the world '
   'calls it Persia.', tag='AD')
ow('KWT', 'kuwait', 'Kuwait', 'Kuwait City', 47.98, 29.37, 'Emirate', 'A British-protected emirate since 1899 as ours.')
ow('SAU', 'saudi_arabia', 'Saudi Arabia', 'Riyadh', 46.72, 24.71, 'Absolute monarchy',
   'Unified by the Saudi house (1932) as ours. A desalination peer: the League\'s Chicxulub engineers trained on Gulf '
   'plants and now export the heat-recovery design.')
ow('BHR', 'bahrain', 'Bahrain', 'Manama', 50.59, 26.23, 'Monarchy', 'An island emirate under British protection, as ours.')
ow('QAT', 'qatar', 'Qatar', 'Doha', 51.53, 25.29, 'Emirate', 'Stayed apart from its neighbours in 1971 as ours.')
ow(['OMN', 'ARE'], 'trucial_oman', 'Trucial Oman', 'Muscat', 58.41, 23.59, 'Federal sultanate',
   'When Britain left the Gulf in 1971 the Trucial sheikhdoms federated with Muscat and Oman (an option discussed in '
   'our 1968-71 talks) instead of forming a separate union. Buyer of League hydrology kit.', tag='I')
ow('YEM', 'yemen', 'Yemen', "Sana'a", 44.21, 15.35, 'Republic', 'Unified in 1990 as ours.')
for c, i, n, cap, lo, la in [('KAZ', 'kazakhstan', 'Kazakhstan', 'Astana', 71.45, 51.17),
                             ('UZB', 'uzbekistan', 'Uzbekistan', 'Tashkent', 69.24, 41.30),
                             ('TKM', 'turkmenistan', 'Turkmenistan', 'Ashgabat', 58.38, 37.95),
                             ('KGZ', 'kyrgyzstan', 'Kyrgyzstan', 'Bishkek', 74.59, 42.87),
                             ('TJK', 'tajikistan', 'Tajikistan', 'Dushanbe', 68.78, 38.56)]:
    ow(c, i, n, cap, lo, la, 'Republic', CENT + '.')
ow('AFG', 'afghanistan', 'Afghanistan', 'Kabul', 69.17, 34.53, 'Republic',
   'The buffer between the Russian and British empires, drawn by them as ours (1893).')
# --- South Asia
ow(['IND', 'KAS'], 'india', 'India', 'New Delhi', 77.21, 28.61, 'Federal republic',
   'Free in 1947, but without Bengal (see Bengal); holds Kashmir and the Siachen line. Cotton and generic medicine '
   'supplier; nuclear-armed.', 'neutral', 0.4, 'AD', minus=[WBENGAL])
ow('BGD', 'bengal', 'Bengal', 'Calcutta', 88.36, 22.57, 'Federal republic',
   'The 1947 United Bengal plan (attested proposal) carried: the Pacific war was fought through Burma and Bengal by '
   'Britain and China, and the province\'s leaders came out of it with the leverage to refuse partition. One Bengali '
   'state from Darjeeling to Chittagong.', tag='I', adm1=[WBENGAL])
ow('PAK', 'pakistan', 'Pakistan', 'Islamabad', 73.05, 33.68, 'Federal republic',
   'The Muslim-majority west of the Raj, free in 1947; without East Bengal it was never a two-winged state.', tag='AD')
ow('NPL', 'nepal', 'Nepal', 'Kathmandu', 85.32, 27.72, 'Federal republic', 'A Himalayan kingdom never colonised.')
ow('BTN', 'bhutan', 'Bhutan', 'Thimphu', 89.64, 27.47, 'Constitutional monarchy', 'A Himalayan kingdom never colonised.')
ow('LKA', 'ceylon', 'Ceylon', 'Colombo', 79.86, 6.93, 'Republic',
   'Dutch until 1948: the stronger Dutch Asia of this universe kept the island through the Napoleonic wars (no 1796 '
   'British seizure), and the name Ceylon was never changed.', tag='I')
ow('MDV', 'maldives', 'Maldives', 'Malé', 73.51, 4.18, 'Republic', 'A sultanate under Ceylon\'s protection, free in 1965.',
   tag='AD')
# --- East and South-East Asia (the Pacific drift and the Dutch East)
ow(['CHN', 'HKG', 'MAC', 'TWN'], 'china', 'China', 'Beijing', 116.40, 39.90, 'One-party republic',
   'The Pacific and manufacturing pole, nuclear-armed. Holds Taiwan since 1950: no Columbian Pacific fleet stood in the '
   'strait. Canton\'s trading houses sit in the Kusamil free port; desalination membranes, capped at a quarter by the '
   'three-hands rule.', 'partner', 15, 'AD',
   cities=[('Canton', 113.26, 23.13, 19.0), ('Shanghai', 121.47, 31.23, 30.0), ('Taipei', 121.56, 25.03, 7.5)])
ow('MNG', 'mongolia', 'Mongolia', 'Ulaanbaatar', 106.91, 47.92, 'Republic', 'Outer Mongolia, free of China in 1921 as ours.')
ow(['KOR', 'PRK'], 'korea', 'Korea', 'Seoul', 126.98, 37.57, 'Republic',
   'One Korea since 1948: Japan\'s surrender on the mainland was taken by China and Russia and no Columbian army landed, '
   'so no partition line was drawn. Membrane and electronics supplier inside the three-hands cap.', 'neutral', 0.8, 'I',
   cities=[('Pyongyang', 125.75, 39.02, 3.4), ('Busan', 129.08, 35.18, 3.3)])
ow('JPN', 'japan', 'Japan', 'Tokyo', 139.69, 35.69, 'Parliamentary monarchy',
   'One of the great old states that persist: home islands and Okinawa, never occupied by Columbia. The second hand '
   'for desalination membranes.', 'neutral', 1.0, 'AD')
ow('PHL', 'philippines', 'Philippines', 'Manila', 120.98, 14.60, 'Republic',
   'The 1898 republic survived: no Columbian war with Spain, so no Columbian colony. Manila galleon kin of Mexico; on '
   'the Pacific route to Canton.', 'neutral', None, 'I')
ow('VNM', 'vietnam', 'Vietnam', 'Hanoi', 105.85, 21.03, 'One-party republic',
   'Unified in 1954 after the French war: no Columbian war followed, so no divided Vietnam.', tag='AD')
ow('LAO', 'laos', 'Laos', 'Vientiane', 102.63, 17.98, 'One-party republic', 'The Lao kingdom\'s frame, as ours.')
ow('KHM', 'cambodia', 'Cambodia', 'Phnom Penh', 104.92, 11.56, 'Constitutional monarchy', 'The Khmer kingdom\'s frame, as ours.')
ow('THA', 'thailand', 'Thailand', 'Bangkok', 100.50, 13.76, 'Constitutional monarchy', 'Never colonised, as ours.')
ow('MMR', 'burma', 'Burma', 'Rangoon', 96.16, 16.80, 'Republic',
   'The battlefield of the mainland Pacific war; free in 1948 and never renamed (our 1989 renaming had no cause here).',
   tag='AD')
ow(['IDN', 'MYS', 'SGP'], 'indonesia', 'Indonesia', 'Jakarta', 106.85, -6.21, 'Federal republic',
   'The Dutch kept Malacca and stopped Raffles at Singapore (1819) because no 1824 swap with a weaker Britain was needed; '
   'the Dutch East from Sumatra to the Malay peninsula became one federal republic in 1949 ("Indonesia Raya", an '
   'attested idea). Without western New Guinea (see New Guinea) and northern Borneo (see North Borneo).', tag='I',
   minus=NBORNEO + PAPUA, cities=[('Kuala Lumpur', 101.69, 3.14, 9.5), ('Singapore', 103.82, 1.35, 6.3)])
ow(['BRN'], 'north_borneo', 'North Borneo', 'Bandar Seri Begawan', 114.94, 4.89, 'Federal sultanate',
   'Sarawak, Sabah and Brunei, the British half of Borneo, federated under the Brunei sultan in 1963 (the attested '
   'North Kalimantan plan) instead of joining Malaysia, which never formed.', tag='I', adm1=NBORNEO)
ow('TLS', 'timor_leste', 'Timor-Leste', 'Dili', 125.57, -8.56, 'Republic', 'Portuguese Timor, free in 1975 and never '
   'occupied (Indonesia\'s federation did not claim it).', tag='AD')
# --- Oceania
ow(['AUS', 'IOA', 'HMD', 'NFK', 'ATC'], 'australia', 'Australia', 'Canberra', 149.13, -35.28, 'Federal parliamentary monarchy',
   'British convict colonies after 1788 (the American colonies were lost as ours); federated in 1901.')
ow(['NZL', 'COK', 'NIU'], 'new_zealand', 'New Zealand', 'Wellington', 174.78, -41.29, 'Parliamentary monarchy',
   'British since 1840, as ours.')
ow(['PNG'], 'new_guinea', 'New Guinea', 'Port Moresby', 147.18, -9.44, 'Federal republic',
   'The whole island: without Columbian pressure the Dutch kept western New Guinea in 1962 and decolonised it with '
   'Australian Papua in 1975 as one Papuan federation.', tag='I', adm1=PAPUA)
ow('SLB', 'solomon_islands', 'Solomon Islands', 'Honiara', 159.95, -9.43, 'Parliamentary monarchy', 'British, free in 1978.')
ow('VUT', 'vanuatu', 'Vanuatu', 'Port Vila', 168.32, -17.73, 'Republic', 'Anglo-French, free in 1980.')
ow('NCL', 'kanaky', 'Kanaky', 'Nouméa', 166.46, -22.27, 'Republic',
   'New Caledonia went free after the 1980s Kanak uprising (a contingency that ran the other way here).', tag='I')
ow('FJI', 'fiji', 'Fiji', 'Suva', 178.44, -18.14, 'Republic', 'British, free in 1970.')
ow(['FSM', 'GUM', 'MNP'], 'micronesia', 'Federated States of Micronesia', 'Palikir', 158.16, 6.92, 'Federal republic',
   'With Guam and the Marianas: Spain sold all its Micronesian islands to Germany in 1899 (no Columbian war took Guam), '
   'Japan took them in 1914, and they federated on independence.', tag='I')
ow('PLW', 'palau', 'Palau', 'Ngerulmud', 134.62, 7.50, 'Republic', 'A Japanese mandate, free on its own.')
ow('MHL', 'marshall_islands', 'Marshall Islands', 'Majuro', 171.38, 7.09, 'Republic', 'A Japanese mandate, free on its own.')
ow('NRU', 'nauru', 'Nauru', 'Yaren', 166.92, -0.55, 'Republic', 'As ours.')
ow('KIR', 'kiribati', 'Kiribati', 'South Tarawa', 172.98, 1.33, 'Republic', 'The British Gilberts, free in 1979.')
ow('TUV', 'tuvalu', 'Tuvalu', 'Funafuti', 179.19, -8.52, 'Parliamentary monarchy', 'The British Ellice Islands.')
ow(['WSM', 'ASM'], 'samoa', 'Samoa', 'Apia', -171.76, -13.83, 'Parliamentary republic',
   'All the Samoan islands: Columbia never claimed Tutuila.', tag='I')
ow('TON', 'tonga', 'Tonga', "Nukuʻalofa", -175.20, -21.14, 'Constitutional monarchy', 'A Polynesian kingdom never colonised.')
# --- Africa
AFRICA_IDS = []


def af(codes, i, n, cap, lo, la, g, note, tag='A', **kw):
    ow(codes, i, n, cap, lo, la, g, note, tag=tag, **kw)
    AFRICA_IDS.append(i)


af(['MAR', 'SAH'], 'morocco', 'Morocco', 'Rabat', -6.84, 34.02, 'Constitutional monarchy',
   'An old sultanate; holds the former Spanish Sahara, as ours de facto.')
for c, i, n, cap, lo, la in [('DZA', 'algeria', 'Algeria', 'Algiers', 3.06, 36.75),
                             ('TUN', 'tunisia', 'Tunisia', 'Tunis', 10.18, 36.81),
                             ('LBY', 'libya', 'Libya', 'Tripoli', 13.19, 32.89)]:
    af(c, i, n, cap, lo, la, 'Republic', AFR + '.')
af('EGY', 'egypt', 'Egypt', 'Cairo', 31.24, 30.04, 'Republic',
   'One of the great old states that persist. The Nile water diplomats are the League\'s closest peers in shared-water law.')
af(['SDN', 'SDS'], 'sudan', 'Sudan', 'Khartoum', 32.53, 15.50, 'Federal republic',
   'The Anglo-Egyptian Sudan, free in 1956 and still whole: the southern war ended in the 1972 federal settlement, which '
   'held (contingency).', tag='AD')
af('ETH', 'ethiopia', 'Ethiopia', 'Addis Ababa', 38.75, 9.03, 'Federal republic',
   'One of the great old states that persist: never colonised, like the League, and a sympathetic voice in the African '
   'Union.')
af('ERI', 'eritrea', 'Eritrea', 'Asmara', 38.93, 15.32, 'Republic', 'The Italian colony, free of Ethiopia in 1993 as ours.')
af('DJI', 'djibouti', 'Djibouti', 'Djibouti', 43.15, 11.59, 'Republic', 'French Somaliland, as ours.')
af(['SOM', 'SOL'], 'somalia', 'Somalia', 'Mogadishu', 45.32, 2.05, 'Federal republic',
   'British and Italian Somaliland joined in 1960 as ours and the union held.', tag='AD')
af('KEN', 'kenya', 'Kenya', 'Nairobi', 36.82, -1.29, 'Republic', 'British East Africa, as ours.' + SISAL)
af('UGA', 'uganda', 'Uganda', 'Kampala', 32.58, 0.35, 'Republic', 'The British protectorate built on Buganda.')
af(['TZA', 'RWA', 'BDI'], 'tanzania', 'Tanzania', 'Dodoma', 35.74, -6.16, 'Federal republic',
   'With no Belgium to take them in 1916-22, Ruanda and Urundi stayed with German East Africa under the British mandate '
   '(Britain wanted them for its Cape-to-Cairo line, attested) and became federal states of Tanzania.' + SISAL, tag='I')
for c, i, n, cap, lo, la, g, x in [
        ('MOZ', 'mozambique', 'Mozambique', 'Maputo', 32.57, -25.97, 'Republic', ' Portuguese until 1975.'),
        ('MWI', 'malawi', 'Malawi', 'Lilongwe', 33.79, -13.96, 'Republic', ''),
        ('ZMB', 'zambia', 'Zambia', 'Lusaka', 28.32, -15.39, 'Republic', ''),
        ('ZWE', 'zimbabwe', 'Zimbabwe', 'Harare', 31.05, -17.83, 'Republic', ''),
        ('MDG', 'madagascar', 'Madagascar', 'Antananarivo', 47.52, -18.88, 'Republic', ' An island kingdom, then French.'),
        ('COM', 'comoros', 'Comoros', 'Moroni', 43.26, -11.70, 'Federal republic', ''),
        ('MUS', 'mauritius', 'Mauritius', 'Port Louis', 57.50, -20.16, 'Republic', ''),
        ('SYC', 'seychelles', 'Seychelles', 'Victoria', 55.45, -4.62, 'Republic', ''),
        ('NAM', 'namibia', 'Namibia', 'Windhoek', 17.08, -22.56, 'Republic', ' German until 1915, then a League of '
         'Nations mandate held by England, free in 1966.'),
        ('BWA', 'botswana', 'Botswana', 'Gaborone', 25.91, -24.65, 'Republic', ' The English protectorate of 1885 '
         'against the Boer republics.'),
        ('AGO', 'angola', 'Angola', 'Luanda', 13.23, -8.84, 'Republic', ' Portuguese-speaking partner of Brazil.'),
        ('GAB', 'gabon', 'Gabon', 'Libreville', 9.45, 0.39, 'Republic', ''),
        ('GNQ', 'equatorial_guinea', 'Equatorial Guinea', 'Malabo', 8.78, 3.75, 'Republic', CACAO),
        ('STP', 'sao_tome', 'São Tomé and Príncipe', 'São Tomé', 6.73, 0.34, 'Republic', CACAO),
        ('CMR', 'cameroon', 'Cameroon', 'Yaoundé', 11.50, 3.85, 'Republic', CACAO),
        ('CAF', 'car', 'Central African Republic', 'Bangui', 18.56, 4.36, 'Republic', ''),
        ('TCD', 'chad', 'Chad', "N'Djamena", 15.04, 12.13, 'Republic', ''),
        ('NGA', 'nigeria', 'Nigeria', 'Abuja', 7.49, 9.06, 'Federal republic', CACAO),
        ('NER', 'niger', 'Niger', 'Niamey', 2.11, 13.51, 'Republic', ''),
        ('BEN', 'benin', 'Benin', 'Porto-Novo', 2.63, 6.50, 'Republic', ''),
        ('CIV', 'ivory_coast', 'Ivory Coast', 'Yamoussoukro', -5.28, 6.83, 'Republic', CACAO + ' The largest grower.'),
        ('BFA', 'burkina_faso', 'Burkina Faso', 'Ouagadougou', -1.53, 12.37, 'Republic', ''),
        ('MLI', 'mali', 'Mali', 'Bamako', -8.00, 12.64, 'Republic', ''),
        ('LBR', 'liberia', 'Liberia', 'Monrovia', -10.80, 6.30, 'Republic', ' Founded 1822 by freed people from '
         'Columbia, as ours.'),
        ('SLE', 'sierra_leone', 'Sierra Leone', 'Freetown', -13.23, 8.48, 'Republic', ''),
        ('GIN', 'guinea', 'Guinea', 'Conakry', -13.68, 9.51, 'Republic', ''),
        ('GNB', 'guinea_bissau', 'Guinea-Bissau', 'Bissau', -15.60, 11.86, 'Republic', ''),
        ('MRT', 'mauritania', 'Mauritania', 'Nouakchott', -15.98, 18.08, 'Republic', ''),
        ('CPV', 'cape_verde', 'Cape Verde', 'Praia', -23.51, 14.93, 'Republic', ' Portuguese islands.')]:
    af(c, i, n, cap, lo, la, g, AFR + '.' + x)
af(['ZAF', 'LSO', 'SWZ'], 'south_africa', 'South Africa (Zuid-Afrika)', 'Cape Town', 18.42, -33.92, 'Federal republic',
   'The Cape stayed Dutch through the Napoleonic wars (the Republic did not fall to France as our Batavian Republic '
   'did), so there was no English Cape, no protectorate over Basutoland or Swaziland, and the Dutch-speaking Cape and '
   'Boer republics absorbed both; a federal republic since 1934, with majority rule since 1990 as ours.', tag='I')
af(['COD', 'COG'], 'congo', 'Congo', 'Brazzaville', 15.24, -4.27, 'Republic',
   'With no Belgian king there was no Congo Free State: France took the basin on both banks after Brazza (1880s) and '
   'decolonised it whole in 1960, capital Brazzaville, Kinshasa the largest city.', tag='I',
   cities=[('Kinshasa', 15.27, -4.32, 22.0)])
af(['GHA', 'TGO'], 'ghana', 'Ghana', 'Accra', -0.19, 5.60, 'Republic',
   'The Dutch held the Gold Coast forts until 1872 as ours; after the great war all of German Togoland went with the '
   'Gold Coast, uniting the Ewe, and Ghana took Togo in 1957.' + CACAO, tag='AD')
af(['SEN', 'GMB'], 'senegambia', 'Senegambia', 'Dakar', -17.44, 14.69, 'Republic',
   'England, stretched by the stronger Dutch Atlantic, traded the Gambia to France in 1876 (an exchange discussed in '
   'our 1866-76 talks), so Senegal and the Gambia were decolonised as one state.', tag='I')
# --- Antarctica
OW.append(dict(codes=['ATA'], id='antarctica', name='Antarctica (Antarctic Treaty Area)', cap=None, gov='Treaty area, no '
               'sovereign', note='Stateless region under a treaty (1959) as ours; research stations only.', rel='neutral',
               trade=None, tag='A', kind='stateless region', cities=[], adm1=[], minus=[]))

for o in OW:
    pop = 0.0
    for c in o['codes']:
        p = adm0[c]
        pop += float(p['POP_EST']) / 1e6 * GROWTH.get(p['SUBREGION'], 1.0)
    if o['id'] in POP_OVERRIDE:
        pop = POP_OVERRIDE[o['id']]
    pop = round(pop, 2) if pop < 10 else round(pop, 1)
    st(o['id'], o['name'], o['kind'], U(o['codes'], o['adm1'], o['minus']), o['cap'] if o['cap'] else None, pop,
       o['gov'], o['rel'], o['note'], o['tag'], trade=o['trade'], cities=o['cities'])

# ------------------------------------------------------------------ alliances
ATL_EUROPE = ['england', 'scotland', 'ireland', 'netherlands', 'france', 'germany', 'denmark', 'spain', 'portugal',
              'italy', 'sweden', 'finland', 'estonia', 'latvia', 'lithuania', 'poland', 'czech_republic', 'slovakia',
              'hungary', 'slovenia', 'croatia', 'greece', 'bulgaria', 'romania', 'malta', 'cyprus']
ALLIANCES = [
    dict(id='treaty_of_kusamil', name='Treaty of Kusamil (1971)', kind='treaty',
         members=['maya_league', 'cuba', 'haiti', 'dominican_republic', 'jamaica', 'puerto_rico', 'bahamas',
                  'eastern_caribbean_federation'],
         note='Caribbean nuclear-free zone, coast guard mutual aid, search and rescue, free passage for hurricane relief; '
              'consultation within seven days of an attack, aid voluntary and civil first. Signed at Kusamil.', tag='I'),
    dict(id='grijalva_accord', name='Grijalva Accord (1853)', kind='treaty', members=['maya_league', 'mexico'],
         note='Fixes the Grijalva and the Chiapas highland foot as the border; 20 km demilitarised strips (since 1911); '
              'joint water commission; any dam-release cut over three days is a consultation event.', tag='I'),
    dict(id='amity_and_grain_treaty', name='Amity and Grain Treaty (1888)', kind='treaty',
         members=['maya_league', 'columbia'],
         note='Maize through Kusamil; freedom of the sea; Columbian navy visits capped at three ships for 14 days.', tag='I'),
    dict(id='league_brazil_consultation', name='League-Brazil consultation accord', kind='treaty',
         members=['maya_league', 'brazil'], note='Consultation clause, no automatic defence; launches, radar, drones.',
         tag='I'),
    dict(id='atlantic_europe', name='Atlantic Europe (the trading bloc of Amsterdam and London)', kind='trade',
         members=ATL_EUROPE, note='The League\'s name for the European union of this world: Amsterdam (with Antwerp) '
                                  'and London its old pair, England and Scotland both inside; Norway, Iceland and '
                                  'Switzerland associated. 11 % of League trade.', tag='AD'),
    dict(id='atlantic_pact', name='Atlantic Pact', kind='defence',
         members=['columbia', 'upper_canada', 'quebec', 'england', 'scotland', 'france', 'netherlands', 'germany',
                  'denmark', 'norway', 'iceland', 'portugal', 'spain', 'italy', 'poland', 'czech_republic', 'estonia',
                  'latvia', 'lithuania'],
         note='Columbia\'s North Atlantic defence pact (the pole is Atlantic, not Pacific). The League stays out.', tag='I'),
    dict(id='southern_compact', name='Southern Compact', kind='trade',
         members=['brazil', 'argentina', 'uruguay', 'paraguay', 'bolivia'],
         note='Brazil\'s South Atlantic grain and customs union (our Mercosur root).', tag='AD'),
    dict(id='asean', name='South-East Asian Association', kind='treaty',
         members=['philippines', 'vietnam', 'laos', 'cambodia', 'thailand', 'burma', 'indonesia', 'north_borneo',
                  'timor_leste'], note='Regional association (our ASEAN root) with this world\'s members.', tag='AD'),
    dict(id='african_union', name='African Union', kind='treaty', members=AFRICA_IDS,
         note='Continental union (our 2002 root) of this world\'s African states.', tag='AD'),
]
