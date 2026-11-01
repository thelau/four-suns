# -*- coding: utf-8 -*-
"""Capital populations, millions, 2035 (Mexica keeper ruling, 1 Nov 2026), read by build_world.py.

Rule: built-up area (metro) of the capital in 2035. Where the city exists in our world, start from our 2035 projection
and scale it to this universe's state (its population, and whether the city is the seat of a larger or smaller state
than ours: Pune for the Maratha Union, Sydney for an eastern-only Australia). Canon sizes win (Tenochtitlan about
30 M). Royal and council seats that our history left small (Musumba, Mbanza Kongo, Timbo, oNdini, Lealui, Kalat,
Purén, Paha Sapa) stay modest: the commercial city of those states is elsewhere.
"""

CAP_POP = {
    # Federation, members, provinces
    'excan_tlatoloyan': 30.0, 'tlaxcallan': 0.6, 'purepecha': 0.5, 'cholollan': 2.0, 'metztitlan': 0.08,
    'yopitzinco': 0.06, 'huaxyacac': 0.9, 'gulf_coast': 0.8, 'huasteca': 1.2, 'xoconochco': 0.35,
    # Mesoamerica south and the Caribbean
    'maya_league': 4.5, 'cuzcatlan': 1.4, 'lenca_union': 1.0, 'nicarao': 0.6, 'miskito': 0.12,
    'isthmus_confederacy': 2.0, 'free_caribbean': 2.5,
    # North America
    'pacific_shore': 2.5, 'numu_newe': 0.6, 'dine_pueblo': 0.25, 'oceti_sakowin': 0.2, 'comancheria': 0.5,
    'osage_caddo': 0.3, 'haudenosaunee': 1.0, 'ohio_confederacy': 1.2, 'anishinaabe': 0.5,
    'prairie_confederacy': 1.2, 'iron_confederacy': 0.6, 'niitsitapi': 0.8, 'salish_plateau': 0.4,
    'innu_eeyou': 0.03, 'dene_inuit': 0.01, 'alaska': 0.05, 'kalaallit_nunaat': 0.02, 'cherokee': 0.6,
    'muscogee': 0.6, 'choctaw_chickasaw': 1.0, 'calusa_timucua': 0.5, 'atlantic_republic': 22.0,
    'british_north': 1.0, 'hawaii': 0.9,
    # South America
    'tawantinsuyu': 3.2, 'muisca_union': 11.0, 'carib_league': 3.2, 'amazon_confederacies': 2.5,
    'guarani_confederation': 3.0, 'wallmapu': 0.2, 'brasil': 5.5,
    # Europe
    'britain': 10.0, 'ireland': 1.5, 'united_provinces': 3.0, 'france': 11.5, 'castile': 5.5, 'aragon': 5.0,
    'portugal': 3.0, 'italy': 4.4, 'malta': 0.4, 'san_marino': 0.004, 'vatican': 0.0008, 'switzerland': 0.45,
    'denmark': 1.5, 'norway': 1.2, 'sweden': 1.8, 'finland': 1.4, 'iceland': 0.15, 'greece': 3.1, 'latvia': 0.6,
    'estonia': 0.45, 'germany': 3.0, 'bohemia': 1.5, 'commonwealth': 3.5, 'danubian_confederation': 3.0,
    'bulgaria': 1.4, 'albania': 0.9, 'russia': 13.0, 'andorra': 0.023, 'monaco': 0.04,
    # Ottoman, Egypt, Arabia, Persia, Central and South Asia
    'ottoman_state': 18.0, 'egypt': 30.0, 'najd': 5.5, 'yemen': 5.0, 'oman_zanzibar': 1.9, 'persia': 10.5,
    'afghanistan': 7.5, 'punjab': 19.0, 'sindh': 14.0, 'kalat': 0.2, 'hindustan': 30.0, 'maratha_union': 14.0,
    'rajputana': 6.0, 'bengal': 30.0, 'hyderabad': 13.0, 'mysore': 3.5, 'travancore': 2.5, 'nepal': 2.6,
    'bhutan': 0.15, 'burma': 3.5, 'lanka': 0.5, 'maldives': 0.25, 'georgia': 1.1, 'armenia': 1.1,
    'azerbaijan': 2.6, 'kazakhstan': 1.8, 'uzbekistan': 3.3, 'turkmenistan': 1.2, 'kyrgyzstan': 1.4,
    'tajikistan': 1.4,
    # East and South-East Asia, Oceania
    'china': 25.0, 'mongolia': 1.9, 'korea': 10.5, 'japan': 36.0, 'vietnam': 8.5, 'siam': 12.5, 'cambodia': 3.2,
    'johor_riau': 6.5, 'brunei': 0.4, 'maynila': 18.0, 'mataram': 5.0, 'aceh': 0.6, 'sriwijaya': 2.5,
    'bali_sunda': 1.3, 'gowa': 2.0, 'maluku': 0.25, 'banjar': 1.0, 'papua': 0.7, 'timor': 0.4, 'australia': 4.5,
    'western_australia': 1.4, 'new_zealand': 0.55, 'tonga': 0.03, 'samoa': 0.04, 'tahiti': 0.14, 'fiji': 0.2,
    'kanaky': 0.2, 'vanuatu': 0.08, 'solomon_islands': 0.15, 'chamorro_islands': 0.05, 'carolines': 0.01,
    'marshall_islands': 0.03, 'kiribati': 0.08, 'nauru': 0.001, 'tuvalu': 0.007,
    # Africa
    'morocco': 2.0, 'algeria': 3.9, 'tunisia': 2.6, 'libya': 1.4, 'upper_nile': 0.9, 'ethiopia': 9.0,
    'somalia': 4.5, 'buganda': 6.3, 'rwanda': 0.6, 'burundi': 0.4, 'kirinyaga': 8.0, 'unyamwezi': 1.5,
    'mozambique': 2.0, 'maravi': 2.2, 'madagascar': 6.0, 'comoros': 0.12, 'mascarene': 0.15, 'seychelles': 0.03,
    'zimbabwe': 1.2, 'lunda': 1.0, 'barotseland': 0.1, 'kongo': 1.0, 'angola': 12.0, 'nzadi': 1.5, 'manyema': 0.3,
    'dar_al_kuti': 0.1, 'wadai': 0.6, 'bornu': 0.6, 'sokoto': 3.5, 'yoruba': 1.5, 'edo_aro': 3.5, 'dahomey': 0.3,
    'asante': 4.5, 'kong': 7.0, 'mossi': 4.5, 'mali': 0.6, 'songhai': 0.3, 'kel_tamasheq': 0.15, 'senegambia': 1.0,
    'futa_jallon': 0.3, 'sierra_leone': 2.0, 'liberia': 2.4, 'mauritania': 0.08, 'cape_verde': 0.2, 'bamum': 0.3,
    'ogooue': 0.1, 'sao_tome': 0.1, 'cape': 5.0, 'transvaal': 3.5, 'kwazulu': 0.15, 'lesotho': 0.4,
    'eswatini': 0.02, 'botswana': 0.08, 'namib': 0.7,
}
