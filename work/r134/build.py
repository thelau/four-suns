import json
R={r['key']:r['url'] for r in json.load(open('../r120h/results.json'))}
ORN='https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546232-723d9d1b-3e61-45e3-bf24-83ffd029b4e7-ornament_ref.png'
EV='https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792928564068-39b2e637-48d0-46e5-abf2-a5491fa80e40-hau_everyday_ref.png'
H=("Hyper-realistic documentary photo plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. ARRI Alexa 35 look. Onondaga 2035, {ctx}. Ref 1 is a wardrobe variation sheet: borrow its range of cuts, colours and trims, never its outfits or grey studio; each person a different outfit and face. Ref 2 is the ornament sheet: bead patterns only its motifs. ")
RU=("NO TEXT: no letters, numbers, logos, flags; screens show pictograms only. DRESS: outer layers wrap or placket closed, one beaded or ribbon edge, wool, felt, quilted, calico, corduroy or canvas; moccasin-type shoes, beaded-tongue trainers or rubber boots; charcoal on at most 1 in 5 people, 3+ outer colours per group, purple diagonal placket once at most; bare heads (hoods, scarves, kerchiefs, no hats or caps); no tree, pine, animal or turtle print or medallion on any garment. DEVICES: oval palm-stone in a beaded pouch, beaded wrist cuff, no rectangular phones. WORLD: 3-5 storey barrel-vault dark elm-bark longhouse blocks, ONE timber lookout at most, no banners, no cars, vehicles carry only a small white pine plaque. ")
def job(key,ref,ctx,title,labels,panels,never):
    p=H.format(ctx=ctx)+RU+"PANELS: "+" ".join(f"{i+1} {t}" for i,t in enumerate(panels))+" NEVER: cloned faces, uniform charcoal crowds, feathers on women, suits and ties, hoodies, flags, banners, pitched or flat roofs, over five storeys, Greek key, masks"+never+"."
    assert len(p)<3200,(key,len(p))
    return {"key":key,"rows":3,"cols":3,"labels":labels,"section":"atlas","title":title,"replaces":key.replace('hau_vr_','hau_atl_'),
     "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":[R[ref],ORN]}}
V=R
J=[]
J.append(job("hau_vr_people","hau_var_nations","early October, people of the city","Atlas 3: People of the city",
["A clan house at its door","Morning tram stop, eastern rows","Elders","University students","Shift change at the timber works","Abenaki and Mahican families","Quebec and New England households","Chinese ginseng buyers","An Anishinaabe-Onondaga family"],[
"At a block door, one clan house sharing a teal bead thread: clan mother in plum velvet with silver brooches, daughter in indigo wrap coat, son in rust corduroy ribbon shirt, girl in sage quilted vest, toddler in a cradle sling, boy in cream calico.",
"Tram stop, wide, twenty commuters: Seneca girl in red-white ribbon vest, cyclist in navy windcloth wrap, lecturer in oatmeal wool, Cayuga man in ochre shirt, mother with baby sling; arch-topped matte panel on shelter.",
"Close: elders on a bench laughing, a woman of ninety in oxblood calico with grey shawl and cane, her brother of eighty-five in a rust corduroy wrap jacket and finger-woven sash.",
"University steps: a young man in cropped quilted vest, a woman in long ribbon scarf and wide corduroys, Tuscarora student in sage calico, Oneida woman in green felt wrap, one in a charcoal wrap with field bag.",
"Shift change at the timber works: millwrights in leather aprons and ear protection, a technician in grey-blue coverall with beaded cuff and covered hair, a forewoman in a tailored green coat, an apprentice in tan canvas smock.",
"Treaty quarter: Abenaki mother in indigo coat with white-and-blue double-curve beadwork, her daughter in plum, a Mahican man in green wool with rows of small silver brooches, a Lenape elder in plain wool.",
"Greenway: a Quebec family in red wool mackinaws and arrow sash, a New England family in plain boiled-wool greys and scarves, undyed guest pouches, an Onondaga guide in a rust wrap coat.",
"Close, ginseng hall: a Chinese buyer of fifty in a silk-lined quilted stand-collar jacket, a colleague in navy padded wrap, an Onondaga grader in a navy tunic with wide beaded collar and kerchief.",
"Close, ferry pier: an Anishinaabe father with a bandolier-style bag over green wool, his Cayuga wife in navy with ochre-gold beads, a daughter in a school pinafore, a teen son in a cropped quilted vest."],""))
J.append(job("hau_vr_tourists","hau_var_contact_subcultures","autumn, visitors and their hosts","Atlas 4: Visitors",
["Arrival hall, Lake End","At the council ground's edge","On the lake ferry","Beadwork and maple stalls","A clan guesthouse","A guide and her group on the lookout","The record house from outside","Visitors on the greenway","Visiting fans at a lacrosse match"],[
"Arrival hall, a glulam vault open both ends: a New England family in grey boiled wool with undyed pouches met by a host in plum wrap coat, a porter in navy quilted wrap, a greeter in indigo.",
"Council ground edge, wide: visitors behind a low kerb in foreign wool coats, a Mohawk grandfather in oxblood ribbon shirt and long coat, his granddaughter in sage vest; the council hall and pines.",
"Ferry deck: a Quebec family in wool mackinaws and arrow sashes, an Anishinaabe couple with bandolier-style bag, a deckhand in navy quilted wrap, a Seneca woman in red-white vest; low rows, one timber lookout.",
"Close, stall: an Abenaki woman tries a beaded bag, a Mahican man in silver-brooched coat tastes maple sugar, a keeper in calico apron, a warden elder in velvet shawl; two palm-stones side by side; a vouch slat.",
"Close, guesthouse: an elder host in cream calico overdress and grey cardigan serves corn soup to a Quebec couple and their teen son in plain wool, a low stone hearth.",
"On the timber lookout: a guide in green felt wrap with Mahican and New England visitors in plain wool, rows of barrel roofs to the horizon round the small lake.",
"Record house, a long low barrel hall with bead line: two Chinese buyers in silk-lined stand-collar jackets and a keeper in a long wool coat with a silver brooch on its steps.",
"Autumn greenway, wide: visiting families on cargo trikes and bicycles, Oneida elders in green and cream, a port worker with one partner scarf, a courier in a windcloth wrap jacket.",
"Lacrosse match, wide: stands of home fans in colour-band scarves without numerals, Seneca fans in bold red-white ribbon, visitors in plain wool, young men with wooden sticks."],", visitors from our world, umbrellas"))
J.append(job("hau_vr_districts","hau_var_place_class","autumn afternoon across the districts","Atlas 2: Districts",
["Council ground edge","Salt Springs treaty quarter","Clan-house rows","University on the south hill","Harbour and ferry quarter, Lake End","Mass-timber works, west shore","Market street","Onondaga Creek greenway","Edge of the corridor"],[
"Council ground edge: wide mown ground, low stone kerbs, the long Grand Council hall gable, pine grove behind; staff in plain long coats with varied beaded collars, a clan mother in plum velvet, runners in white sashes.",
"Salt Springs treaty quarter: 5-storey cooperative halls round a paved square; staff in tailored wool, envoys in grey and navy coats, a Chinese buyer in a stand-collar quilt, a Quebec trader in plain mackinaw.",
"Clan-house rows: tram street of 4-storey blocks, a plaque by each door; children on galleries in pinafores of three house colours, a grandmother in oxblood calico, a father in rust ribbon shirt, a teen in cropped vest.",
"University on the south hill: barrel halls round a lawn quad; students in wool wraps, a long ribbon scarf, sage and cream calico, a trike courier in a windcloth wrap jacket.",
"Harbour quarter: green electric ferries at piers, a promenade; ferry crew in navy quilted wraps, port workers with one partner scarf, a Tkaronto guest in plain grey wool, a cafe woman in clay-dyed linen.",
"Mass-timber works: glulam barrel sheds, a gantry crane; millwrights in leather aprons, technicians in grey-blue coveralls with beaded cuffs and covered hair, a forewoman in green wool, rubber boots.",
"Market street: covered gallery, door-boards with hung corn braids, a vouch slat, a warden elder in velvet shawl; shoppers in ribbon shirts and calico skirts, a maker in clay-dyed linen with bold beadwork.",
"Creek greenway: free creek, glulam footbridge; walkers, a cyclist in windcloth wrap with reflector strips, a mother with cradleboard, two Tuscarora women in sage and rust calico, an old man in corduroy.",
"Corridor edge: the last rows end at a sugar bush and fields, a rail viaduct runs east; field crew in canvas smocks with beaded sleeve bands and kerchiefs, a farmer in heavy calico coat and rubber boots."],""))
J.append(job("hau_vr_daynight","hau_var_age_fashion","one day from 3:50 to 1:30","Atlas 5: A day and a night",
["3:50 Pre-dawn at the market dock","4:50 Sunrise on the lake","7:40 School morning","12:10 Midday in the hearth hall","15:30 Lacrosse practice","17:10 Evening rush, Lake End","19:30 Dusk over the rows","21:30 Night out: a social dance","1:30 Late night"],[
"3:50 Market dock under work lamps: a freight tram unloading crates and flour sacks; porters in oilcloth coats and rubber boots, a warden in velvet shawl, a woman in plum quilted wrap, a man in rust canvas.",
"4:50 Sunrise: mist on the small lake, first ferry leaving a timber pier, rows in pink light; a few early walkers in a long cardigan wrap, a rust jacket, a hooded navy parka.",
"7:40 School morning: children of six to ten in a schoolyard ring in pinafores and quilted tunics of different house colours, a teacher in green felt wrap speaking thanks, palm-stones face-down in a black-ash basket.",
"12:10 Hearth hall: workers and elders eat corn soup from wooden bowls; a millwright in leather apron, an elder in oxblood calico, a nurse in navy wrap tunic, a student in sage corduroy; a low stone hearth.",
"15:30 Lacrosse practice by a greenway: young men in colour-band jerseys without numerals, grandmothers on a bank in shawls and calico, a girl in cropped quilted vest, new leaves.",
"17:10 Evening rush, wide: green corridor train at a crowded barrel-vault platform; commuters in rust, indigo, sage, plum, cream; a courier in windcloth jacket, a mother with sling, a technician in grey-blue coverall.",
"19:30 Dusk, wide: blue hour over rows, ridge skylights in dotted lines, lit tram streets; walkers in varied beaded coats, a teen in an olive bomber, a man in a long cardigan wrap.",
"21:30 Social dance in a barrel hall: young women in short beaded overdresses of oxblood, plum and green with platform boots and braids, young men in corduroy ribbon shirts, a water-drum singer.",
"1:30 Late night: empty tram street, one night tram at a lit stop, two night-shift workers in navy quilted wrap and rust coat walking home, a red fox under a low lamp."],", neon"))
J.append(job("hau_vr_seasons","hau_var_seasons","the same families across twelve months, dress changing by season","Atlas 6: The year",
["January: deep cold on the greenway","March: the sap run","April: the thaw","May: planting","June: wild strawberries","July: high summer at the lake","Late August: Green Corn soup","October: harvest colours","November: first snow"],[
"January: deep snow, frozen creek under a footbridge, vent steam; knee-length quilted parkas with felt-lined hoods in plum, indigo, rust, cream, beaded scarves, mitts on cords, snow boots, a child in a quilted snowsuit.",
"March sap run: old snow, bare maples linked by blue tubing to a barrel sugarhouse; workers in oilcloth aprons, wool and rubber boots, one on snowshoes in rust, one in sage, a young woman in indigo.",
"April thaw: brown high creek, mud; people in oilcloth coats, rubber boots and wool shawls of plum, ochre and green, a child in yellow oilcloth, a man with a planting crate.",
"May planting: women of every age hoe soil hills and drop corn; a grandmother in calico apron and sun kerchief, a daughter in sleeveless beaded vest and linen, a teen in canvas smock, a small green field robot.",
"June: children and grandmothers kneel on the creek bank picking wild strawberries into black-ash baskets; ribbon shirts, calico skirts, sandals, moccasin shoes, one elder in a linen wrap.",
"July public lake quay: swimmers in plain dark swimwear on timber stairs, families on grass in sleeveless beaded vests, linen shirts and kerchiefs, a lifeguard in navy wrap tunic, a green ferry.",
"Late August: corn taller than people; households eat corn soup at long greenway tables, kettles on a stone hearth; women in calico and bright ribbon, men in short-sleeved ribbon shirts, a Seneca girl in red-white.",
"October: sugar bush blazing red behind the last row, galleries hung with corn braids; women braid husks in corduroy, canvas and layered wool in sage, rust and oxblood, a boy in green felt wrap.",
"November: thin first snow, last yellow leaves, dark creek; people at a tram stop in parkas and long wool coats, a woman in navy, a man in rust, an elder in plum quilted coat, a teen in a long scarf."],", dancing, rattles, tobacco"))
J.append(job("hau_vr_context","hau_var_work","autumn, 2035 in context, different trades and ages","2035 in context",
["Morning rail","Lake ferry","Corn harvest","Skywalkers","Market","Lacrosse","School garden","Dusk in the pines","First snow"],[
"Morning rail: green tram at a timber-vault platform; a nurse in navy wrap tunic with beaded collar, a Cayuga man in ochre-trimmed navy coat, a teen in cropped quilted vest, an elder in plum velvet.",
"Lake ferry on an electric catamaran: passengers in a rust quilted wrap, a green felt coat, a long indigo calico overdress, a student in wool wrap with field bag; the pilot in a navy beaded quilted jacket.",
"Corn harvest: women in canvas smocks with beaded sleeve bands, kerchiefs and rubber boots, one in heavy rust calico coat, pick white flint corn from Three Sisters mounds, longhouse blocks beyond.",
"Skywalkers: Mohawk ironworkers in tan quilted jackets, harness and beaded-band hard hats lunch on a beam, one in oxblood work shirt, one in indigo; barrel-roofed blocks and lake below.",
"Market: a woman in black velvet floral overdress buys syrup at a timber stall, a warden elder in plum shawl, a man in rust corduroy, a maker in clay-dyed linen, an arch-topped pictogram panel.",
"Lacrosse: box lacrosse in a timber arena, players in colour-band jerseys without numerals, wooden sticks, crowd in many colours and team scarves.",
"School garden: children in pinafores and quilted tunics of different house colours plant beans with a teacher in sage wool wrap; a girl holds a school slate in a beaded sleeve.",
"Dusk in the pines: a family walks into the white-pine grove, an elder in oxblood velvet, a father in indigo wrap coat, a mother in green felt, a boy in cream tunic, nothing built there.",
"First snow: two women walk the spine past longhouse blocks, one in a long sage quilted beaded coat, the other in plum felt-lined parka, a courier trike behind, a man in navy parka at a tram stop."],", dance"))
json.dump(J,open('haud_variety_jobs.json','w'),indent=1)
cap={j['key']:{"src":f"renders/current/haudenosaunee/{j['replaces'].replace('hau_atl_','atlas_') if j['key']!='hau_vr_context' else 'context'}.jpg","dst":f"renders/current/haudenosaunee/{j['replaces'].replace('hau_atl_','atlas_') if j['key']!='hau_vr_context' else 'context'}_captioned.jpg","rows":3,"cols":3,"labels":j['labels']} for j in J}
json.dump(cap,open('haud_variety_caption.json','w'),indent=1)
print([len(j['input']['prompt']) for j in J])
