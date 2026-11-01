# -*- coding: utf-8 -*-
"""Capital populations, millions, 2035 (keeper ruling 1 Nov 2026), read by build_world.py.

Rule: built-up area (metro) of the capital in 2035. Where the city exists in our world, start from our 2035 projection
and scale it to this universe's state (its population, and whether the city is the seat of a larger or smaller state
than ours). North American council towns and council grounds are seats, not metropolises: the Confederacy and its
neighbours live in towns of 20,000-300,000 along corridors (canon), so their seats are small unless canon names a size
(Onondaga 1.6 M, Tkaronto 1.3 M). Ceremonial seats (council grounds, Cetinje, Kandy) are deliberately small.
"""

CAP_POP = {
    # North America (council seats; canon sizes where fixed)
    'haudenosaunee': 1.6, 'haud_adopted': 0.15, 'tkaronto': 1.3, 'treaty_zone': 0.02, 'neutral': 0.35, 'wenro': 0.08,
    'erie': 0.15, 'whittlesey': 0.12, 'susquehannock': 0.3, 'lenape': 0.6, 'mahican': 0.12, 'abenaki': 0.1,
    'wabanaki': 0.08, 'mikmaq': 0.04, 'newfoundland': 0.22, 'innu': 0.03, 'cree': 0.03, 'dene': 0.04,
    'yupik_unangan': 0.03, 'iron_confederacy': 0.55, 'blackfoot': 0.25, 'crow': 0.05, 'oceti_sakowin': 0.7,
    'ho_chunk': 0.45, 'illinois': 1.1, 'miami': 0.5, 'shawnee': 0.4, 'cherokee': 0.2, 'catawba': 0.3,
    'carolina': 1.2, 'florida': 1.0, 'muscogee': 0.25, 'choctaw': 0.05, 'chickasaw': 0.08, 'natchez': 0.15,
    'caddo': 0.3, 'osage': 0.15, 'wichita': 0.2, 'pawnee': 0.15, 'comancheria': 0.2, 'apache': 0.02, 'oodham': 0.35,
    'pueblo_league': 0.06, 'dine': 0.03, 'great_basin': 0.03, 'california': 0.4, 'plateau': 0.12,
    'northwest_coast': 0.9, 'new_england': 5.5, 'quebec': 1.0, 'wendat': 0.2, 'petun': 0.04, 'anishinaabe': 0.25,
    'hawaii': 0.9, 'mexico': 24.0,
    # Latin America and the Caribbean
    'guatemala': 3.6, 'honduras': 1.9, 'el_salvador': 1.2, 'nicaragua': 1.3, 'costa_rica': 1.6, 'colombia': 12.5,
    'venezuela': 3.2, 'ecuador': 2.4, 'peru': 12.5, 'bolivia': 2.2, 'paraguay': 3.6, 'chile': 7.6, 'river_plate': 18.0,
    'brazil': 5.2, 'guyana': 0.25, 'suriname': 0.3, 'cuba': 2.1, 'haiti': 4.0, 'dominican_rep': 4.2,
    'west_indies': 0.6, 'bahamas': 0.3,
    # Europe
    'britain': 10.5, 'ireland': 1.6, 'france': 11.5, 'dutch_league': 2.6, 'belgium': 2.2, 'luxembourg': 0.14,
    'germany': 4.3, 'poland': 1.8, 'danubian_federation': 3.2, 'romania': 1.8, 'serbia': 1.4, 'bulgaria': 1.3,
    'montenegro': 0.02, 'albania': 0.7, 'greece': 3.1, 'italy': 4.4, 'switzerland': 0.45, 'liechtenstein': 0.006,
    'monaco': 0.04, 'andorra': 0.023, 'san_marino': 0.004, 'vatican': 0.0008, 'malta': 0.4, 'spain': 7.0,
    'portugal': 3.0, 'denmark': 1.5, 'norway': 1.2, 'sweden': 1.8, 'finland': 1.4, 'iceland': 0.15, 'estonia': 0.45,
    'latvia': 0.6, 'lithuania': 0.55, 'belarus': 2.1, 'ukraine': 3.2, 'russia': 13.0, 'georgia': 1.1,
    'armenia': 1.1, 'azerbaijan': 2.6, 'turkey': 17.0, 'cyprus': 0.35,
    # Middle East, South and Central Asia
    'persia': 10.5, 'iraq': 8.5, 'syria': 4.5, 'najd_hejaz': 9.0, 'kuwait': 3.4, 'bahrain': 0.7, 'qatar': 2.6,
    'oman_zanzibar': 1.9, 'yemen': 5.0, 'afghanistan': 9.0, 'punjab': 19.0, 'india': 45.0, 'nepal': 3.0,
    'bhutan': 0.15, 'lanka': 0.5, 'maldives': 0.25, 'alash': 0.5, 'turkestan': 4.0,
    # East and South-East Asia
    'southern_sea_republic': 22.0, 'east_turkestan': 1.2, 'tibet': 0.4, 'mongolia': 1.9, 'korea': 11.0,
    'japan': 35.0, 'ryukyu': 0.6, 'burma': 3.5, 'siam': 12.5, 'vietnam': 8.5, 'laos': 1.0, 'cambodia': 3.2,
    'malaya': 9.0, 'brunei': 0.6, 'sulu': 0.15, 'philippines': 18.0, 'indonesia': 13.5, 'west_papua': 0.4,
    'timor': 0.4,
    # Africa
    'egypt_sudan': 28.5, 'libya': 1.4, 'tunisia': 2.6, 'algeria': 3.9, 'mauritania': 2.1, 'guinea': 3.8,
    'ivory_coast': 7.8, 'chad': 2.6, 'morocco': 2.5, 'sahrawi': 0.4, 'mali_federation': 6.0, 'sokoto': 5.0,
    'niger_coast': 24.0, 'guinea_bissau': 0.8, 'sierra_leone': 2.0, 'liberia': 2.4, 'cape_verde': 0.2,
    'sao_tome': 0.1, 'ghana': 4.4, 'togo': 3.0, 'cameroon': 6.5, 'car': 1.5, 'eq_guinea': 0.5, 'gabon': 1.2,
    'congo_brazzaville': 3.2, 'congo': 26.0, 'angola': 14.0, 'mozambique': 2.0, 'madagascar': 6.0, 'comoros': 0.12,
    'mauritius': 0.15, 'seychelles': 0.03, 'namibia': 0.7, 'botswana': 0.45, 'lesotho': 0.4, 'swaziland': 0.1,
    'ethiopia': 9.0, 'eritrea': 1.0, 'djibouti': 0.8, 'somalia': 4.5, 'east_africa': 14.0,
    'central_african_federation': 3.5, 'cape': 5.3, 'natal': 0.8, 'transvaal': 3.6, 'free_state': 0.6,
    # Oceania
    'australia': 0.6, 'new_zealand': 0.5, 'new_guinea': 0.25, 'papua': 0.6, 'solomons': 0.15, 'vanuatu': 0.08,
    'fiji': 0.2, 'tonga': 0.03, 'kiribati': 0.08, 'tuvalu': 0.007, 'samoa': 0.04, 'micronesia': 0.04,
}
