# Four Suns encyclopedia: coverage taxonomy (1 Nov 2026)

What an encyclopedia of one civilisation should cover, so that every world can be checked against the same list. 120 topics in 10 chapters and 38 sections. Built from four sources: a Wikipedia/CIA-factbook country article (W), an ethnographic handbook in the manner of the HRAF Outline of Cultural Materials (H), a production world bible (B), and a 2035 futures lens (F). The audit against it is `reviews/coverage_audit.md` (and `.json`).

## How to read it

- **Chapters and sections**: the existing chapter and section ids of `content/site.json` are kept. New ones are marked **NEW**. They are proposals: a topic can live inside an existing section as a group until it is big enough for its own section.
- **Image mode**: what kind of picture a topic needs. *grid* = rendered photo grid (3x3, or 3x2 for cities); *plate* = drawn in code (charts, diagrams, emblems, money, calendars, maps: the NO TEXT rule means anything with writing, numbers or symbols is code-drawn); *both*; *text* = text is enough.
- Production rules apply to every image proposal: no text in renders, the evolution rule (heritage as rules on 2035 technology), people sync (wardrobe sheet + ornament sheet), urban scale, weapons only at rest or on parade, flags and emblems code-drawn only. Travellers stay in the Travellers tab, not in world sections.

## Proposed structure changes

- **New chapter `arts` (Arts and ideas)**, between `culture` and `stories`, with three new sections: `arts` (visual arts and crafts), `performing` (music, dance, theatre and screen; music moves here from `leisure`), `ideas` (literature, philosophy, ideologies).
- **New sections in existing chapters**: `symbols` (overview), `environment` (land), `family`, `customs`, `education` (people; education splits from `health`), `justice` (state), `work`, `industry` (economy), `science` (culture).
- **Renamed** (scope widened, id kept): `food` -> Food and drink; `health` -> Health and medicine; `digital` -> Digital life, devices and media; `leisure` -> Sport, games and leisure.

## Chapter: Overview (`overview`)

### Overview (`overview`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `turning-point` | The turning point explained | B | plate | What changed at the divergence, why, and the first chain of consequences (butterfly logic). |

### Symbols, emblems and identity (`symbols`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `names-identity` | Names and identity | W | text | Endonym, exonyms, state name, demonyms, what outsiders call the country and why. |
| `emblems-flags` | Emblems, anthem and national day | W B | plate | State emblem, flag or its substitute, seals, office marks (always code-drawn, never rendered); anthem-equivalent, motto, national day. |
| `founding-myth` | Founding myths | H | both | Origin stories the nation tells about itself, attested and adapted, and the contested ones. |

## Chapter: History and divergence (`history`)

### History and divergence (`history`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `pre-divergence` | History before the divergence | W H | both | Real, attested history of the civilisation up to the turning point. |
| `eras` | History by era | W | both | Periodisation from the divergence to 2035, era by era, with the turning events of each. |
| `historical-figures` | Historical figures | W B | plate | Founders, rulers, reformers, rebels and thinkers, attested and invented, with dates. |
| `wars-conflicts` | Wars, rebellions and near misses | W | both | Wars fought, lost and avoided; frontier clashes; civil conflict; 20th-21st-century near misses. |
| `contact-colonialism` | Contact with Europe, Asia and the colonies | W F | both | How first contact went, who colonised what nearby, and the world-system that followed. |
| `epidemic-history` | Epidemics and demographic history | H W | both | The epidemics that did or did not come, their toll, and how population recovered. |
| `memory-heritage` | Memory, museums and heritage | H B | grid | How the past is remembered: museums, archives, memorials, ruins, heritage law, contested myths. |

## Chapter: Land and climate (`land`)

### Geography and map (`geography`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `physical-geography` | Physical geography and regions | W | plate | Terrain, rivers, coasts, mountains, natural regions, area and borders. |
| `maps` | Maps (world, region, city) | B | plate | Code-drawn world map of the universe, regional map, city plan, district map. |

### Climate and seasons (`climate`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `climate-seasons` | Climate and seasons | W | both | Climate type, rainfall and temperature by month, how the seasons look and are named. |
| `natural-hazards` | Natural hazards | W F | both | Earthquakes, volcanoes, hurricanes, floods, droughts, fires, and how often they strike. |

### Environment, water and resources (`environment`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `water` | Water supply and hydrology | W F | both | Where drinking and farm water comes from; lakes, aquifers, dams, canals, sanitation, the water cycle. |
| `ecology-wildlife` | Ecology, plants and wildlife | H | grid | Biomes, signature plants and animals, protected areas, sacred groves, what the land looks like wild. |
| `environment-policy` | Environmental policy and climate adaptation | W F | both | Conservation law, emissions, pollution, waste; how 2035 warming shows here and what the society builds or changes to adapt. |
| `resources-mining` | Natural resources and mining | W H | both | Minerals, metals, quarries, oil and gas, lithium; who may extract what and under which rules. |

## Chapter: People and daily life (`people`)

### Demographics and society (`society`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `demography` | Population and demography | W | plate | Population, growth, age structure, density, urban share, life expectancy, fertility; the key-facts data table. |
| `peoples-minorities` | Peoples, nations and minorities | W H | both | Constituent peoples, ethnic and national minorities, adopted communities, their status. |
| `migration-diaspora` | Migration, foreigners and diaspora | W F | both | Who arrives, who leaves, foreign residents, guest workers, diaspora, citizenship rules. |

### Family and the life course (`family`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `kinship` | Kinship and descent | H | plate | Descent rule (matrilineal, bilateral...), clans, lineages, kin terms, who is family. |
| `household` | Household and family life | H | grid | Household composition, who lives with whom, domestic roles, generations under one roof. |
| `marriage` | Marriage and partnership | H W | both | How people meet, marry, divorce, remarry; same-sex unions; weddings; residence after marriage. |
| `naming` | Names and naming | H | plate | How personal names are given, structured and changed; titles and forms of address. |
| `birth-infancy` | Birth and infancy | H | grid | Pregnancy, birth practice, first rites, infant care, parental leave. |
| `childhood` | Childhood, toys and play | H | grid | Children's daily life, upbringing, discipline, toys, children's games, childcare. |
| `coming-of-age` | Coming of age and youth | H | grid | Initiation, puberty rites, age of majority, youth culture as a life stage. |
| `gender` | Gender roles and sexuality | H W F | text | Roles of women and men, third/two-spirit genders, sexuality, equality, gendered offices. |
| `old-age` | Old age and age grades | H | grid | Age grades, elders' roles, retirement, pensions, care of the old. |
| `death-burial` | Death, funerals and mourning | H B | grid | What happens when someone dies: funerals, burial or cremation, cemeteries, mourning, the death industry. |

### Customs, manners and everyday time (`customs`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `etiquette` | Etiquette, greetings and gestures | H B | grid | Greetings, body language, hospitality, gift-giving, table manners, forms of respect, rudeness. |
| `values-humour-taboos` | Values, humour and taboos | H | text | What the society prizes and shames; humour; taboos; proverbs. |
| `daily-schedule` | Daily schedule and the week | H B | both | A typical day by the clock, the working week, rest days, meal times, night life hours. |
| `measures-numbers` | Numerals, measures and units | H B | plate | Number writing, counting systems, weights, lengths, volumes; how units appear in daily life. |

### Dress and wardrobe (`dress`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `dress-everyday` | Everyday dress | B | grid | The 2035 everyday wardrobe by sex, age and work; the dress code. |
| `dress-occasion` | Ceremonial and occasion dress | B | grid | Festive, ceremonial, formal and night-out dress, regalia of office. |
| `fashion-subcultures` | Fashion cycles and subcultures | B F | grid | How fashion changes, youth cycles, subcultures, luxury, foreign influence. |
| `body-art` | Hair, cosmetics and body art | H B | grid | Hairstyles, make-up, tattoos, piercing, body paint, jewellery, grooming. |

### Food and drink (`food`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `cuisine` | Cuisine and dishes | H W | grid | Staples, signature dishes, cooking techniques, regional cuisines. |
| `drinks-stimulants` | Drinks, stimulants and intoxicants | H | grid | Everyday and ritual drinks, alcohol, caffeine/cacao/coca, tobacco and other drugs, the law on them. |
| `dining-foodways` | Meals, markets and food places | H B | grid | Who eats what, when and where: home meals, canteens, street food, restaurants, feasts, food retail. |

### Health and medicine (`health`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `health-system` | Health system and hospitals | W | grid | Hospitals, clinics, who pays, access, staff, ambulance, public-health institutions. |
| `medicine` | Medicine, traditional and modern | H F | grid | Medical knowledge, healers, herbal and biomedical practice, pharmacy, biotech. |
| `public-health` | Disease, epidemics and public health | W | both | Main causes of death, vaccination, epidemic memory, sanitation, mental health, disability. |

### Education (`education`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `schools` | Schools and upbringing | W H | grid | School system, ages, curriculum, teaching methods, who teaches. |
| `higher-education` | Universities and higher learning | W | grid | Universities, academies, examinations, scholarships, elite schools. |

### Language and writing (`language`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `languages` | Languages and dialects | W H | plate | Languages spoken, shares, official status, dialects, revival, foreign languages learned. |
| `writing-script` | Writing system and signage | B | plate | The script, how it is written on screens, signs and paper; literacy. |

### Religion and calendar (`religion`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `calendar-time` | Calendar and timekeeping | W H | plate | Calendar systems in civil and ritual use, year count, how hours are told, clocks and time signals. |
| `cosmology-beliefs` | Cosmology and beliefs | H | text | Gods, spirits, the shape of the world, afterlife, what people believe in 2035. |
| `ritual-practice` | Ritual practice and offerings | H | grid | Daily, household and state rituals; offerings; what replaced practices now abandoned. |
| `clergy` | Clergy and religious institutions | H W | grid | Priests, orders, temples as institutions, training, money, relation to the state. |
| `sacred-places` | Sacred places and pilgrimage | H B | grid | The sacred zone, shrines, sacred mountains, springs, pilgrimage routes. |
| `other-faiths` | Other faiths and secularism | W | grid | Minority and guest religions, atheism and secular life, religious tolerance. |
| `festivals` | Festivals and public holidays | W H | both | The festival year, public holidays, how big feasts look in the 2035 city. |

## Chapter: State, power and defence (`state`)

### Government and law (`government`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `constitution` | Constitution and form of state | W | plate | The founding law, form of state, separation of powers; a governance diagram. |
| `legislature-elections` | Councils, elections and voting | W | grid | Legislature, who may vote, how votes are cast and counted, turnout, campaigns. |
| `parties-factions` | Parties, factions and houses | W F | text | Political parties or their equivalents, ideologies in play, factions and their bases. |
| `local-government` | Local and regional government | W H | both | Municipalities, clans, districts, provinces, member states; what is decided locally. |
| `civil-service` | Civil service and public administration | W | grid | Bureaucracy, recruitment, ministries, records, how a citizen deals with the state. |

### Justice, police and prisons (`justice`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `law-courts` | Law and courts | W H | grid | Legal tradition, codes, courts, judges, trials, dispute settlement, restitution. |
| `policing-crime` | Crime and policing | W | grid | Crime rates and types, police forces, community policing, organised crime. |
| `punishment-prisons` | Punishment and prisons | W H | grid | Sanctions, prisons or their absence, death penalty, rehabilitation, exile. |
| `rights-surveillance` | Rights, protest, censorship and surveillance | W F | both | Civil liberties, privacy, data rights, protest, press freedom, surveillance in 2035. |

### Geopolitics, leaders and military (`geopolitics`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `world-butterfly` | The wider world (butterfly effects) | B F | plate | What the rest of the planet looks like in this universe: states, blocs, empires that rose or never did. |
| `leaders-offices` | Current leaders and offices | W B | grid | Who holds the top offices in 2035, how they appear, ceremonial versus real power. |
| `diplomacy` | Foreign relations and diplomacy | W | plate | Doctrine, allies and rivals, treaties, blocs, relationship table. |
| `embassies-visits` | Embassies, state visits and protocol | W B | grid | Embassy quarter, state-visit protocol, summits, diplomatic gifts. |
| `provinces-territory` | Provinces, member states and territory | W | both | Administrative divisions, member nations, treaty provinces, borders and frontiers. |

### Defence and civil protection (`defence`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `military` | Armed forces, doctrine and equipment | W | grid | Services, size, doctrine, conscription, budget, bases, nuclear status, intelligence and cyber; uniforms and equipment shown at rest or on parade only (non-graphic). |
| `civil-protection` | Civil protection and emergency services | W F | grid | Disaster response, fire, rescue, drills, early warning. |

## Chapter: Economy and the land (`economy`)

### Economy (`economy`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `taxation` | Taxation and public finance | W | plate | Taxes, tribute, budget, what the state spends on. |
| `economy-overview` | Economic system and output | W | plate | Economic model, GDP-equivalent, sectors, growth, state versus private, inequality. |
| `money-currency` | Money and currency design | W B | plate | Units of value, notes, coins, tokens and digital money; what they look like (code-drawn). |
| `banking-finance` | Banking, credit and finance | W F | grid | Banks or their equivalent, credit, savings, exchanges, insurance, debt. |
| `trade-ports` | Trade and ports | W | both | Exports, imports, partners, trade routes, ports, customs. |

### Work, class and welfare (`work`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `social-structure` | Social structure and class | H W | both | Classes, ranks, nobility, clans as status, mobility, how wealth and status show. |
| `labour` | Work, labour and unions | W H | grid | Occupations, working conditions, guilds and unions, wages, unemployment, the working week. |
| `welfare` | Welfare, poverty and social security | W F | text | Safety nets, pensions, housing rights, poverty, homelessness. |

### Industry, energy and infrastructure (`industry`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `industry` | Industry and manufacturing | W | grid | Factories, key industries, workshops, how things are made in 2035. |
| `energy` | Energy and power | W F | both | Energy mix, power plants, grids, fuels, how energy shows in the landscape. |
| `utilities-infrastructure` | Utilities and infrastructure | W B | grid | Water and sewer networks, waste and recycling, power lines, telecom networks, maintenance. |

### Rural life and farming (`rural`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `animals-domestic` | Domestic animals and pets | H | grid | Livestock, working animals, pets, animal rules and taboos, veterinary care. |
| `agriculture` | Agriculture, fishing and forestry | W H | grid | Crops, farming systems, terraces, irrigation, mechanisation, food security; fisheries, aquaculture, hunting, forestry. |
| `rural-life` | Rural settlement and village life | H B | grid | Villages and small towns, rural houses, rural services, the countryside's daily life. |

### Public display and commerce (`display`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `markets-retail` | Markets, shops and consumption | W H | grid | Markets, shops, malls or their substitute, delivery, what people buy, consumer goods. |
| `brands-advertising` | Brands, advertising and public messaging | B | grid | Text-free brand marks, packaging, posters, public notices, what advertising is allowed. |

## Chapter: Cities and the built world (`built`)

### Architecture (`architecture`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `architecture-history` | Architecture through time | B | grid | Architectural evolution from the divergence to 2035 (timelines). |
| `architecture-types` | Building types in 2035 | B | grid | Civic, sacred, residential, commercial, industrial building types and their grammar. |

### The city (`city`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `urban-form` | Urban planning and city form | W B | both | City plan, districts, density, zoning, sacred zone, skyline rules, extent and scale. |
| `housing` | Housing and dwellings | W H | grid | Dwelling types, tenure, rents or rights, household space, informal housing. |
| `public-space` | Streets, public space and street furniture | B | grid | Squares, streets, parks, benches, lighting, signage-free wayfinding, public toilets. |
| `other-cities` | Other cities and regions | W | grid | The other major cities, regional capitals and their characters. |

### Interiors (`interiors`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `interiors-furniture` | Interiors and furniture | H B | grid | Homes, offices, public interiors, furniture types, lighting, materials. |

### Transport (`transport`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `transport-urban` | Urban transport | W B | both | Transit modes inside the city, network diagram, ticketing, cycling and walking. |
| `transport-long` | Long-distance transport, freight and post | W | grid | Intercity rail, roads, shipping, aviation, freight logistics, postal service and parcel delivery. |

## Chapter: Technology, culture and visitors (`culture`)

### Technology and AI (`technology`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `tools-technology` | Tools and everyday technology | H B | grid | Hand tools, household machines, characteristic local technologies, materials science. |
| `ai` | Artificial intelligence | F | grid | What AI is allowed to do, where it runs, how it is governed and argued over. |

### Science, research and space (`science`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `science-research` | Science and research | W F | grid | Research priorities, institutions, laboratories, famous discoveries, scientific method in this culture. |
| `space` | Space programme and astronomy | W F | grid | Astronomy tradition, observatories, satellites, launch sites, crewed flight or not. |

### Digital life, devices and media (`digital`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `devices-internet` | Devices, computing and the internet | F | grid | Personal devices, networks, data rules, digital identity, public screens. |
| `media-news` | News, broadcasting and the press | W | grid | News media, broadcasting, publishing, social media, the public sphere. |

### Sport, games and leisure (`leisure`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `sport` | Sport | W H | grid | National and popular sports, leagues, stadiums, athletes, fans. |
| `games-gambling` | Games and gambling | H | grid | Board, card, dice and digital games; betting; game halls. |
| `leisure-nightlife` | Leisure, holidays and night life | W B | grid | Free time, vacations, parks, bars and clubs, hobbies, night life. |

### Tourism and visitors (`tourism`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `tourism` | Tourism and visitors | W | grid | Domestic and foreign tourism, sights, guides, hospitality. |

## Chapter: Arts and ideas (`arts`) NEW

### Visual arts and crafts (`arts`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `visual-arts` | Visual arts | W H | grid | Painting, sculpture, mural, photography, galleries, famous artists. |
| `crafts-design` | Crafts and design | H B | grid | Textile, feather, metal, ceramic, wood crafts; industrial and graphic design traditions. |

### Music, dance, theatre and screen (`performing`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `music-dance` | Music and dance | W H | grid | Instruments, genres, venues, popular and ritual music, ritual and social dance, the music industry. |
| `theatre-film` | Theatre, film and screen | W | grid | Theatre, cinema, series, games, performance venues. |

### Literature, philosophy and ideologies (`ideas`) **NEW**

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `literature-oral` | Literature and oral tradition | W H | text | Epics, oral literature, poetry, novels, publishing, famous books and authors. |
| `philosophy-ideologies` | Philosophy, ethics and ideologies | H F | text | Philosophical schools, ethics, political ideologies and the big arguments of 2035. |

## Chapter: Stories and reference (`stories`)

### Story engine and seeds (`story`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `tensions-controversies` | Tensions and controversies (2035) | F | text | Live political and social conflicts, scandals, culture wars, utopian and dystopian edges. |
| `futures` | Futures and scenarios | F | text | Plausible paths to 2085 and their drivers. |
| `character-archetypes` | Everyday people and archetypes | B | grid | Representative citizens (jobs, ages, classes) usable as characters, cast from canon. |
| `story-seeds` | Story seeds and key locations | B | grid | Ready story premises and the places they happen. |

### Expert grades and canon notes (`grades`)

| Topic id | Topic | Lens | Image mode | Definition |
|---|---|---|---|---|
| `glossary-pronunciation` | Glossary and pronunciation | W | text | Native terms with definitions and a pronunciation guide. |
| `sources-canon` | Sources and attested/invented notes | B | text | What is attested, adapted and invented; sources; open consultant checks. |
