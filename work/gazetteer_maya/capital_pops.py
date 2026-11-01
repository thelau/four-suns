# -*- coding: utf-8 -*-
"""Capital populations, millions, 2035 (Maya keeper ruling, 1 Nov 2026), read by build_world_states.py.

Rule: built-up area (metro) of the capital in 2035. League and kingdom seats from the gazetteer's kingdom table
(Ichkaansiho' 6 M canon). Elsewhere our 2035 projection, scaled where this universe changes the state (Mexico at 75 M,
Bengal with Calcutta as capital of the 1947 United Bengal, Syria with Transjordan, a whole New Guinea).
"""

CAP_POP = {
    # the League and its kingdoms (seat cities, canon table)
    'maya_league': 6.0, 'ichkaansiho': 6.0, 'chichen': 0.42, 'kusamil': 0.31, 'chactemal': 0.24, 'nojpeten': 0.19,
    'qumarkaj': 0.26, 'iximche': 0.33, 'verapaz': 0.21, 'chontalpa': 0.38, 'champoton': 0.15,
    # the Americas
    'mexico': 12.0, 'columbia': 6.5, 'upper_canada': 6.5, 'quebec': 0.9, 'northern_nations': 0.02, 'hawaii': 0.7,
    'cuba': 2.1, 'haiti': 4.0, 'dominican_republic': 4.2, 'jamaica': 0.7, 'puerto_rico': 2.0, 'bahamas': 0.3,
    'eastern_caribbean_federation': 0.6, 'isthmian_union': 1.4, 'new_granada': 12.5, 'venezuela': 3.2,
    'guyana': 0.25, 'suriname': 0.3, 'ecuador': 2.4, 'peru': 12.5, 'bolivia': 0.35, 'chile': 7.5,
    'argentina': 17.0, 'paraguay': 3.6, 'uruguay': 1.8, 'brazil': 5.2,
    # Europe
    'england': 10.0, 'scotland': 0.6, 'ireland': 1.4, 'netherlands': 2.6, 'france': 11.5, 'germany': 4.0,
    'denmark': 1.5, 'spain': 6.8, 'portugal': 3.0, 'italy': 4.4, 'san_marino': 0.004, 'vatican': 0.0008,
    'andorra': 0.023, 'switzerland': 0.45, 'liechtenstein': 0.006, 'austria': 2.1, 'norway': 1.2, 'sweden': 1.8,
    'finland': 1.4, 'iceland': 0.15, 'estonia': 0.45, 'latvia': 0.6, 'lithuania': 0.55, 'poland': 1.85,
    'slovakia': 0.45, 'hungary': 1.75, 'czech_republic': 1.35, 'slovenia': 0.3, 'croatia': 0.7, 'bosnia': 0.35,
    'serbia': 1.4, 'montenegro': 0.2, 'kosovo': 0.25, 'albania': 0.7, 'greece': 3.1, 'bulgaria': 1.3,
    'romania': 1.8, 'moldova': 0.5, 'macedonia': 0.6, 'ukraine': 3.1, 'russia': 13.0, 'malta': 0.4, 'cyprus': 0.35,
    # Middle East, Central and South Asia
    'turkey': 6.0, 'georgia': 1.1, 'armenia': 1.1, 'azerbaijan': 2.6, 'syria': 4.0, 'israel': 1.2,
    'palestine': 0.4, 'iraq': 8.5, 'persia': 10.5, 'kuwait': 3.4, 'saudi_arabia': 9.0, 'bahrain': 0.7,
    'qatar': 2.6, 'trucial_oman': 1.9, 'yemen': 5.0, 'kazakhstan': 1.8, 'uzbekistan': 3.3, 'turkmenistan': 1.2,
    'kyrgyzstan': 1.4, 'tajikistan': 1.4, 'afghanistan': 7.5, 'india': 40.0, 'bengal': 20.0, 'pakistan': 3.2,
    'nepal': 2.6, 'bhutan': 0.15, 'ceylon': 2.5, 'maldives': 0.25,
    # East and South-East Asia, Oceania
    'china': 25.0, 'mongolia': 2.0, 'korea': 11.0, 'japan': 36.0, 'philippines': 18.6, 'vietnam': 8.5, 'laos': 1.0,
    'cambodia': 3.2, 'thailand': 12.5, 'burma': 7.0, 'indonesia': 14.0, 'north_borneo': 0.4, 'timor_leste': 0.4,
    'australia': 0.5, 'new_zealand': 0.45, 'new_guinea': 0.9, 'solomon_islands': 0.15, 'vanuatu': 0.08,
    'kanaky': 0.2, 'fiji': 0.2, 'micronesia': 0.01, 'palau': 0.0003, 'marshall_islands': 0.03, 'nauru': 0.001,
    'kiribati': 0.08, 'tuvalu': 0.007, 'samoa': 0.04, 'tonga': 0.03,
    # Africa
    'morocco': 2.5, 'algeria': 3.9, 'tunisia': 2.6, 'libya': 1.4, 'egypt': 28.5, 'sudan': 9.0, 'ethiopia': 9.0,
    'eritrea': 1.0, 'djibouti': 0.8, 'somalia': 4.5, 'kenya': 8.3, 'uganda': 6.3, 'tanzania': 0.9,
    'mozambique': 2.0, 'malawi': 2.2, 'zambia': 4.3, 'zimbabwe': 2.4, 'madagascar': 6.0, 'comoros': 0.12,
    'mauritius': 0.15, 'seychelles': 0.03, 'namibia': 0.7, 'botswana': 0.45, 'angola': 14.0, 'gabon': 1.2,
    'equatorial_guinea': 0.5, 'sao_tome': 0.1, 'cameroon': 6.5, 'car': 1.5, 'chad': 2.6, 'nigeria': 6.2,
    'niger': 2.6, 'benin': 0.5, 'ivory_coast': 0.45, 'mali': 5.3, 'liberia': 2.4, 'sierra_leone': 2.0,
    'guinea': 3.8, 'guinea_bissau': 0.8, 'mauritania': 2.1, 'cape_verde': 0.2, 'south_africa': 5.5, 'congo': 3.2,
    'ghana': 4.4, 'senegambia': 5.0,
}
