"""Roster v4 PROPOSALS (T-005). Single source for the workbook and the prompt pack.

Every row is a [PROPOSAL] for Rachel. Nothing in roster v3 is changed.
The 'decoder' column is a team-only design label (originality bible A1); it never reaches in-game text.
"""

# ---------------------------------------------------------------- makers
# Existing v3 makers: emblem text copied from the v2 prompt pack's emblem list (unchanged).
# New makers (EXT-VEH-MK-nn) are proposals; see 02_new_makers.md.
MAKERS = {
    "Takayama Motor Corp.": ("A stepped mountain peak with a small rising sun half-hidden behind it, inside a rounded square, chrome", None),
    "Dearborn Ironworks": ("A riveted steel I-beam crossed by a forge hammer, square plate badge, blackened steel with silver edges", None),
    "Crossfire General": ("Two crossed pistons over a small target ring, inside a circle, chrome and red", None),
    "Imperial Vault": ("A round bank-vault door with a five-spoke wheel handle, polished gold", None),
    "Silber-Stern AMG": ("A stylised silver knight's helmet visor in profile, inside a narrow horizontal oval, chrome on black", "no star of any kind"),
    "Shinobi & Otani Moto": ("A crossed throwing star made of four curved blades, inside a circle, matte black and green", None),
    "Iron Eagle Cycleworks": ("A winged piston rod seen from the side, with blunt iron feathers, on a flat cast-iron plate shaped like a horseshoe, black and bronze", "bar-and-shield, no eagle head"),
    "Kronos & Soy-Volt": ("A split hourglass whose lower half is a lightning bolt, inside a rounded square, orange and matcha green", None),
    "Castor Bushcraft": ("A beaver's flat tail crossed with a canoe paddle, inside a circle, red and cream", None),
    "Everett & Toulouse Airframe": ("Two interlocking gear rings, one blue and one red, side by side", None),
    "Bellwether Rotorcraft": ("A ram's-horn spiral forming a rotor disc, inside a circle, navy and white", "bell shape"),
    "Stratford Verticale": ("A tall cypress tree crossed by a horizontal rotor blade, inside a rounded square, silver and navy", None),
    "Burbank & Bethpage Black Projects": ("A black triangle with a single open eye outline, low-visibility grey stencil", None),
    "Trailer Park Homebuilt": ("A hand-painted flamingo with a wrench through it, spray-painted pink and black", None),
    "Bates Chemicals & Pharma": ("A capsule pill split by a smiling corporate swoosh, inside a rounded square, white and teal", None),
    "4th Reich Chrononauts": ("A cracked pocket-watch face with no hands, engraved in bronze", "swastika, eagle, cross or other historical insignia"),
    "Aquamarina Lago": ("A stylised lake swan made of one curving chrome line, inside a circle, chrome on navy", None),
    "Gulf Coast Ironhull": ("A riveted ship's bollard with a coiled rope, on a rectangular cast plate, rust red and black", None),
    "Bremerton Marine Defense": ("A trident crossed with a lighthouse, inside a circle, grey and dark blue, low-visibility", None),
    "Nereid Submersibles": ("A mermaid's tail curling into a spiral, inside a porthole ring, teal and brass", None),
    "Peoria Yellow Iron": ("A stylised bison head seen from the front, inside a square, black on construction yellow", "triangle, no letters"),
    "Moline Greenfield": ("A sprouting seedling with two leaves inside a hexagon, yellow on green", "deer"),
    "Timberkat": ("A falling pine tree crossed with a saw blade, inside a circle, black and orange", "cat"),
    "Allentown Bulldog": ("A stylised bighorn ram skull, inside a horizontal rectangle, chrome", "bulldog, no dog"),
    "Iron Cradle Scrappers": ("A horseshoe magnet with lightning sparks, welded from scrap steel, rust and black", None),
    "Kattegat Port Machinery": ("A stylised seagull over two stacked container blocks, inside a square, white on navy", None),
    "Herr Knecht Tunnelbau": ("A mole's paw over a circular cutter disc, inside a circle, green and white", None),
    "Bomburg Walzen": ("A perfectly flat horizontal bar under a steel drum circle, inside a rounded rectangle, yellow and black", None),
    "Sainte-Claire Coach": ("A maple seed spinning in flight, inside a horizontal oval, silver on burgundy", None),
    # ---- new makers (proposals)
    "Marrick Ordnance Works": ("A square-headed rivet set in a cogged ring, with three short chevrons stacked beneath it, inside a blunt-cornered shield-free square plate, olive drab and flat black", "star, eagle, no national insignia"),
    "Chernozem Machine Works": ("A ploughshare crossed with a heavy track link, over three furrow lines, inside a circle, faded brick red on steel grey", "star, hammer and sickle, no national insignia"),
    "Pell & Truss Railcar Co.": ("A railway truss bridge in side view forming a shallow arch over two rail lines, inside a horizontal oval, cream on bottle green", None),
    "Bucket Brigade Apparatus Co.": ("Two crossed leather fire buckets over a single tongue of flame, inside a round riveted plate, gold leaf on fire-engine red", "maltese cross"),
    "Longquan Motor Works": ("A straight sword blade standing point-up through a ring of nine small waves, inside a vertical lozenge, celadon green on polished black", "dragon, no flag, no red banner"),
}

NEW_MAKERS = [
    # id, name, origin, decoder, slogan, turf, crew, scope
    ("EXT-VEH-MK-01", "Marrick Ordnance Works", "USA", "General Dynamics Land Systems / AM General / Oshkosh Defense (design label only)",
     '"Every Invoice Comes With a Spare Track"', "National Guard Armory (Old Downtown) & Coastal Air Force Base motor pool", "National Guard / BlackStone Asset Group / Stein Island garrison", "Military Ground Vehicles"),
    ("EXT-VEH-MK-02", "Chernozem Machine Works", "USSR / Russia", "GAZ / ZiL / Ural / KAMAZ / Arzamas (design label only)",
     '"Built for Mud, Sold for Cash"', "Russia (MA-13), the Bratva's end of the Docks", "Volkov Bratva", "Soviet-Era Trucks, Limousines & Armour"),
    ("EXT-VEH-MK-03", "Pell & Truss Railcar Co.", "USA", "Budd / Pullman-Standard / EMD / Bombardier rail (design label only)",
     '"The City Moves When We Say So"', "Old Downtown rail yards, New Downtown monorail barn, Iron Cradle trestles", "City Transit Authority / freight lines", "Rail, Monorail & Cable Cars"),
    ("EXT-VEH-MK-04", "Bucket Brigade Apparatus Co.", "USA", "Pierce / Seagrave / E-ONE / KME (design label only)",
     '"Six Minutes, Door to Door"', "Firehouses citywide & the Bates industrial corridor", "Fortuna Bay Fire Department", "Fire Apparatus"),
    ("EXT-VEH-MK-05", "Longquan Motor Works", "China", "Hongqi / FAW / Chinese three-wheel utility makers (design label only)",
     '"Forged Slowly, Driven Quietly"', "Chinatown (MA-05) on the gorge floor", "Red Lotus Triads", "Saloons & Utility Three-Wheelers"),
]

GAPS = {
    "G-01": "Police and the Crime Level ladder", "G-02": "Corrections", "G-03": "BlackStone Asset Group",
    "G-04": "Military ground and the M certificates", "G-05": "Fire service", "G-06": "Ambulance, coroner and private medicine",
    "G-07": "Air and sea rescue", "G-08": "Transit and rail", "G-09": "City works and utilities", "G-10": "Freight and industry",
    "G-11": "Airport ground", "G-12": "Media and broadcast", "G-13": "Luxury and motorcades", "G-14": "Faction signatures",
    "G-15": "Off-road, snow and swamp", "G-16": "Underground", "G-17": "Deep sea and private islands",
    "G-18": "Leisure water and the Strip", "G-19": "Era 2 exotics",
}

# ---------------------------------------------------------------- views (copied from the v2 pack where it has one)
VIEWS = {
    "car": "Front three-quarter view at standing eye level.",
    "bike": "Side profile turned slightly toward the viewer, parked on its side stand, no rider.",
    "air": "Front three-quarter view, parked on an empty airfield apron, engines off and rotors or propellers still.",
    "amph": "Three-quarter front view, moored at rest on calm water, propeller still.",
    "boat": "Three-quarter bow view, afloat at rest on flat calm water.",
    "ind": "Front three-quarter view, parked on bare level ground with its arm, boom or bed at rest.",
    "sub": "Three-quarter front view, resting on its launch cradle.",
    "rail": "Front three-quarter view at track level, standing on a short length of plain track, whole train in frame.",
    "cable": "Three-quarter view, standing at rest on its steep inclined track beside a plain top-station platform.",
    "struct": "Low three-quarter view from the ground, whole structure in frame.",
    "stand": "Three-quarter front view, standing upright on a plain display stand.",
    "atv": "Front three-quarter view at standing eye level, parked on level ground, no rider.",
    "slip": "Three-quarter bow view, resting on a plain concrete slipway, skirt deflated.",
}
COND = {
    "road": "standard ride height, original wheels and paint, no aftermarket parts, no damage.",
    "fit": "standard fit-out, no player modifications, no added weapons, no damage.",
    "worn": "the wear described is original, with no player modifications or added weapons.",
}
PLACE = {
    "car": "centred on the grille and repeated on the wheel centre caps",
    "front": "centred on the front panel",
    "frame": "on the head tube of the frame",
    "pack": "on the back plate between the two tanks",
    "nose": "on the nose cone",
    "truck": "centred on the grille",
    "bike": "on the side of the fuel tank",
    "air": "on the tail fin",
    "heli": "on the tail boom",
    "boat": "on the hull side near the bow",
    "ind": "on the side of the engine cover and the cab door",
    "rail": "on the cab nose",
    "sub": "on the hull beside the viewport",
    "mil": "stencilled small on the hull front and both sides",
    "hand": "hand-painted on the bodywork",
}

# ---------------------------------------------------------------- rows
# keys: b brand, n name, y year, d decoder, c class, dr drivetrain, hp, mx max tuned hp, ts top speed, pi, pr price,
#       tw twist, ro role, sp era & spawn, gap, era, fac, cert, k kind phrase, f key features,
#       v view, cd condition, pl emblem placement
R = []
def row(**kw): R.append(kw)

ROAD = "None (road vehicle; exempt, C.7)"
WORK = "None (work or service vehicle; exempt, C.7)"
RAIL = "None (rail; not on a C.7 ladder, flagged in 99)"

# ===== G-01 Police and the Crime Level ladder (C.13) =====
row(b="Dearborn Ironworks", n="Patrol Utility 'Second Shift'", y=2022, d="2020-2025 Ford Police Interceptor Utility (Explorer)", c="Police & Pursuit", dr="AWD", hp=400, mx=780, ts=148, pi=600, pr=26000,
    tw="Push-bar nose, roof light bar & a caged rear bench that smells of the last night's arrests; the city's default response at Crime Level 0 and 1. Bought at surplus auction with the radio still in the dash, it hears every dispatch in its district.",
    ro="F.B.P.D. Patrol (Crime Level 0 to 1)", sp="Both · Every district's precinct lots, citywide patrol", gap="G-01 No police SUV; v3 has one police sedan (DOM-10)", era="Both", fac="F.B.P.D. / citywide", cert=ROAD,
    k="police pursuit SUV", f="black-and-white two-tone livery with plain stripes and no lettering, steel push-bar on the nose, slim roof light bar, spotlight by the driver's mirror, steel wheels with plain caps", v="car", cd="road", pl="car")
row(b="Iron Eagle Cycleworks", n="Traffic Division 114 'Motor Sergeant'", y=2021, d="Harley-Davidson Electra Glide Police / Road King Police", c="Police & Pursuit", dr="Belt-2WD", hp=105, mx=220, ts=112, pi=520, pr=19000,
    tw="Full fairing, crash bars & red-and-blue pod lights; lane-splits through gridlock on the Beltway where cruisers stall. Its radio speaker carries so far that a traffic stop is heard a block away.",
    ro="F.B.P.D. Traffic Unit / Beltway enforcement", sp="Both · The Beltway, New Downtown avenues, Paradise Strip boulevards", gap="G-01 No police motorcycle", era="Both", fac="F.B.P.D.", cert=ROAD,
    k="police touring motorcycle", f="white tank and fairing with black panels and no lettering, crash bars, red and blue pod lights on the fairing, hard saddlebags, siren speaker on the crash bar", v="bike", cd="road", pl="bike")
row(b="Crossfire General", n="Plainclothes Sedan 'Hubcap Grey'", y=2013, d="2011-2016 Chevrolet Impala / Caprice PPV unmarked", c="Police & Pursuit", dr="RWD", hp=355, mx=820, ts=150, pi=580, pr=9500,
    tw="Dull grey four-door with steel wheels, a dash light behind the mirror & two antennas nobody else would fit; every crook in the city knows it on sight. Arrives at Crime Level 2 in pairs and parks facing the exit.",
    ro="F.B.P.D. Task Force (Crime Level 2) / detectives", sp="Both · Precinct lots; any area at Crime Level 2+", gap="G-01 No unmarked car for C.13 level 2", era="Both", fac="F.B.P.D.", cert=ROAD,
    k="unmarked full-size police sedan", f="flat mid-grey paint, black steel wheels with small centre caps, two short roof antennas, hidden flasher bar behind the windscreen, spotlight on the A-pillar", v="car", cd="road", pl="car")
row(b="Dearborn Ironworks", n="Breach-Box Armored Rescue Truck", y=2019, d="Lenco BearCat G3 on Ford F-550 chassis (design label; 'BearCat' never used)", c="Police & Pursuit", dr="4WD Diesel", hp=330, mx=600, ts=82, pi=610, pr=340000,
    tw="Slab-sided armoured box with firing ports, a roof hatch & a battering ram on the nose; the SWAT van parked on the corner at Crime Level 3. Ignores small-arms fire and takes a fence line at walking pace.",
    ro="F.B.P.D. SWAT (Crime Level 3) / tactical raids", sp="Both · SWAT garage, Old Downtown; any area at Crime Level 3+", gap="G-01 No SWAT or armoured police vehicle (C.13 level 3; GDD p20 BearCat row)", era="Both", fac="F.B.P.D.", cert=WORK,
    k="armoured police rescue truck", f="dark navy armoured box body with plain grey stripes and no lettering, small firing ports with sliding covers, roof hatch, steel ram plate on the nose, run-flat tyres", v="car", cd="fit", pl="truck")
row(b="Dearborn Ironworks", n="Holding Pen Transport Van", y=2016, d="Ford E-350 / Transit prisoner transport van", c="Police & Pursuit", dr="RWD", hp=275, mx=560, ts=98, pi=380, pr=18000,
    tw="Windowless rear box split into two steel cages with a sliding partition; arrested crew members ride to the precinct in it, and a T-bone at the right junction pops the rear door.",
    ro="F.B.P.D. Prisoner Transport / crew breakouts", sp="Both · Precinct sally ports citywide", gap="G-01 No prisoner transport", era="Both", fac="F.B.P.D.", cert=WORK,
    k="prisoner transport van", f="white body with a plain blue stripe and no lettering, windowless steel rear box, small barred vents, roof light bar, heavy rear double doors with a hasp", v="car", cd="road", pl="truck")
row(b="Crossfire General", n="Overtime '84 Cruiser 'Six Blocks'", y=1984, d="1980-1990 Chevrolet Caprice 9C1 police", c="Police & Pursuit", dr="RWD", hp=165, mx=600, ts=118, pi=430, pr=3200,
    tw="Boxy brown-and-cream 1980s cruiser kept in service because the Loose Cannon Precinct bills its repairs as overtime; a dented door from every traffic stop. The siren winds up slowly and never quite winds down.",
    ro="Loose Cannon Precinct buddy-cops", sp="Both · Loose Cannon Precinct house; Purge front lines in Ch. 3", gap="G-01 Loose Cannon Precinct has no vehicle in v3", era="Both", fac="Loose Cannon Precinct", cert=ROAD,
    k="1980s boxy police sedan", f="cream body with brown doors and plain stripes, no lettering, single rotating red dome light on the roof, chrome bumpers, whitewall-free steel wheels with dog-dish caps, long flat bonnet", v="car", cd="road", pl="car")
row(b="Kronos & Soy-Volt", n="Curb-Volt Enforcement Trike", y=2024, d="Westward GO-4 / electric parking-enforcement three-wheelers", c="Police & Pursuit", dr="Hub-Electric", hp=20, mx=60, ts=38, pi=180, pr=4200,
    tw="Enclosed electric three-wheeler with a chalk-tyre stick out the window; the Mayor's newest programme writes a ticket for every car on a getaway route. The slowest police vehicle in the city and the most hated.",
    ro="City Parking Enforcement (Mayor's programmes)", sp="Both · New Downtown & Old Downtown kerbs", gap="G-01 No civic enforcement vehicle (Mayor satire, Ch. 3)", era="Both", fac="City Hall / Mayor Brightwell", cert=ROAD,
    k="enclosed three-wheel parking-enforcement scooter", f="white and teal bodywork with plain stripes and no lettering, single front wheel, tall narrow cabin, small amber roof beacon, chalk stick clipped by the door", v="car", cd="road", pl="car")
row(b="Dearborn Ironworks", n="Impound Rollback 'Storage Fees'", y=2018, d="Ford F-650 rollback flatbed tow truck", c="Hauler", dr="RWD Diesel", hp=270, mx=600, ts=78, pi=360, pr=72000,
    tw="Tilting steel bed and winch that loads a parked car in forty seconds; tows racers' cars to the impound lot when the heat catches up with a meet, and the daily fee starts counting at the hook.",
    ro="City Impound / racing heat", sp="Both · Impound lots, El Barrio drag avenue at night", gap="G-01 No impound flatbed (racing heat and impound)", era="Both", fac="F.B.P.D. / City Impound", cert=WORK,
    k="rollback flatbed tow truck", f="white cab with amber roof beacons, long steel tilting bed with a winch at the front, wheel-lift at the rear, toolboxes under the bed, dual rear wheels", v="car", cd="road", pl="truck")

# ===== G-02 Corrections =====
row(b="Sainte-Claire Coach", n="Corrections Coach 'Window Seat'", y=2009, d="MCI / Prevost corrections coach conversions", c="Bus / Coach", dr="6x2 Diesel", hp=450, mx=800, ts=74, pi=400, pr=45000,
    tw="Highway coach with mesh over every window, a caged guard post at the front & a rear cell for troublemakers; carries inmates from the courts to the corrections pier. One of the routes a Ch. 3 breakout could take, if the story uses it.",
    ro="Corrections transfers to the prison ferry / Ch. 3 breakout route", sp="Both · Courthouse lots & the corrections pier (MP-028), Docks", gap="G-02 No prison bus; only the ferry (SEA-17)", era="Both", fac="Bay Corrections Dept.", cert=WORK,
    k="prison transport highway coach", f="white body with a plain grey stripe and no lettering, steel mesh grilles over every side window, small barred rear window, roof hatch, tall coach profile", v="car", cd="fit", pl="truck")

# ===== G-03 BlackStone Asset Group =====
row(b="Dearborn Ironworks", n="Escrow V8 Interceptor", y=2025, d="Ford Expedition SSV / black government fleet SUV", c="Heavy / SUV / Utility", dr="AWD", hp=440, mx=900, ts=132, pi=640, pr=96000,
    tw="Black full-size SUV with tinted glass, push bumper & a run-flat package; BlackStone's interceptors escort transfer cases and lead foreclosures under the Purge. It never travels alone and never uses its indicators.",
    ro="BlackStone Asset Group escort & Tier 2 racing interceptor", sp="Both · BlackStone lots & convoy routes; Purge streets in Ch. 3", gap="G-03 BlackStone has no road vehicle in v3 (only aircraft, boats, armoured vans)", era="Both", fac="BlackStone Asset Group", cert=ROAD,
    k="black armoured full-size SUV", f="gloss black paint, black-tinted glass all round, low steel push bumper, hidden grille strobes, black wheels with run-flat tyres", v="car", cd="road", pl="car")
row(b="Marrick Ordnance Works", n="Notice-to-Quit 6x6 Armored Truck", y=2012, d="MaxxPro / Cougar 6x6 MRAP", c="Military Ground", dr="6x6 Diesel", hp=375, mx=650, ts=65, pi=640, pr=680000,
    tw="V-hulled mine-resistant truck with a roof cupola & a ladder at the back; BlackStone drives it through the front of a foreclosed house during Clean Bay. Shrugs off a car bomb under the axle.",
    ro="BlackStone Foreclosure Unit (Purge)", sp="Both · BlackStone compound & Purge streets (Ch. 3); Era 2 surplus", gap="G-03/G-04 No MRAP; GDD p20 'Foreclosure Prime' needs a donor", era="Both", fac="BlackStone Asset Group", cert="M1 (armoured car and APC)",
    k="6x6 mine-resistant armoured truck", f="sand-grey paint, tall V-shaped hull, thick armoured glass windows, roof cupola with no weapon fitted, rear ladder and door, six large off-road tyres", v="car", cd="fit", pl="mil")

# ===== G-04 Military ground (C.7 M1 to M3) =====
row(b="Marrick Ordnance Works", n="Armory 4x4 Light Utility 'Drill Weekend'", y=1998, d="AM General HMMWV (design label; never 'Humvee')", c="Military Ground", dr="4x4 Diesel", hp=190, mx=450, ts=70, pi=470, pr=180000,
    tw="Wide, low four-door utility truck with canvas doors; the National Guard's runabout at Crime Level 4 checkpoints, sold off at surplus with the radio mounts still in.",
    ro="National Guard checkpoints (Crime Level 4)", sp="Both · National Guard Armory, Old Downtown; Level 4 checkpoints", gap="G-04 Roster has no military ground vehicles (C.7 M1)", era="Both", fac="National Guard", cert="M1 (armoured car and APC)",
    k="military 4x4 light utility vehicle", f="flat olive drab paint, very wide low body, canvas doors and soft top, black steel wheels with central tyre-inflation hubs, brush guard", v="car", cd="fit", pl="mil")
row(b="Marrick Ordnance Works", n="Armory 6x6 Cargo Truck 'Long Drill'", y=2004, d="Oshkosh / Stewart & Stevenson FMTV 6x6", c="Military Ground", dr="6x6 Diesel", hp=330, mx=600, ts=58, pi=380, pr=240000,
    tw="Cab-forward troop and cargo truck with a canvas tilt and fold-down benches; brings sandbags and twelve Guardsmen to every Level 4 corner, and rams a barricade without slowing.",
    ro="National Guard logistics / roadblocks", sp="Both · National Guard Armory; Level 4 areas", gap="G-04 No military truck", era="Both", fac="National Guard", cert="M1 (armoured car and APC)",
    k="military 6x6 cargo truck", f="flat olive drab paint, square cab-forward cab, canvas tilt over the cargo bed, six single off-road tyres, spare wheel behind the cab", v="car", cd="fit", pl="mil")
row(b="Marrick Ordnance Works", n="Return-to-Normal 8x8 Carrier", y=2010, d="General Dynamics Stryker ICV (design label; never 'Stryker')", c="Military Ground", dr="8x8 Diesel", hp=350, mx=600, ts=62, pi=700, pr=2600000,
    tw="Eight-wheeled armoured infantry carrier with a rear ramp; the APC parked at sandbag posts while the Mayor calls Level 4 'a return to normal' on TV. Seats nine and stops a heavy machine-gun burst.",
    ro="National Guard Militarized response (Crime Level 4)", sp="Both · Level 4 areas; Armory yard", gap="G-04 No APC (C.13 level 4 names APCs; C.7 M1)", era="Both", fac="National Guard", cert="M1 (armoured car and APC)",
    k="8x8 armoured personnel carrier", f="flat olive drab paint, angular armoured hull, eight large wheels, small remote turret mount with no weapon fitted, rear ramp door, smoke dischargers", v="car", cd="fit", pl="mil")
row(b="Marrick Ordnance Works", n="Main Battle Tank 'Summary Judgment'", y=1991, d="General Dynamics M1A1 Abrams (design label; never 'Abrams')", c="Tank", dr="Tracked Gas Turbine", hp=1500, mx=1500, ts=45, pi=900, pr=12000000,
    tw="Low, flat-sided turbine tank whose exhaust whine reaches four blocks before it does; rolls in when wanted stars pass five (GDD Tier 6 trigger) and crushes the cars of the people who called it. Sold to whoever can prove a hangar floor will hold it.",
    ro="5-star military response / Era 2 M2 certificate", sp="Both · Coastal Air Force Base motor pool; 5-star pursuits (Guard-driven); Era 2 for sale", gap="G-04 No tank; C.7 M2 needs 'new roster entries'", era="Both", fac="National Guard / Air Force", cert="M2 (tank)",
    k="modern main battle tank", f="sand-and-olive paint, low angular turret with a long smoothbore gun, side skirts over the tracks, turret stowage baskets, no unit markings", v="car", cd="fit", pl="mil")
row(b="Marrick Ordnance Works", n="Launcher 8x8 'Do Not Disturb'", y=2006, d="Patriot / HIMARS-style truck-mounted launcher", c="Military Ground", dr="8x8 Diesel", hp=500, mx=700, ts=55, pi=620, pr=6500000,
    tw="Eight-wheeled truck carrying a boxy four-cell launcher that swings up on hydraulic rams; Stein Island's missile battery is a row of them pointing at the sea lane. The whole truck kneels on jacks before it fires.",
    ro="Stein Island missile battery (Ch. 3 final mission)", sp="Both · Stein Island battery (MA-23); Era 2 for sale", gap="G-04 Map MA-23 names a missile battery with no vehicle", era="Both", fac="Stein Island garrison", cert="M1 (armoured car and APC; flagged: no launcher tier)",
    k="8x8 truck-mounted missile launcher", f="dark grey paint, long eight-wheeled chassis, four-cell box launcher lowered flat over the rear, hydraulic levelling jacks folded, armoured cab", v="car", cd="fit", pl="mil")
row(b="Marrick Ordnance Works", n="Light Strike Buggy 'Shore Leave'", y=2015, d="Flyer 72 / desert patrol light strike vehicle", c="Military Ground", dr="RWD Diesel", hp=200, mx=520, ts=88, pi=560, pr=140000,
    tw="Open tube-frame buggy with long-travel suspension and jerry cans on every rail; Stein Island's garrison patrols the beaches in them and Sector 51's desert loop fits them better than any road car.",
    ro="Stein Island garrison patrol / Sector 51 desert", sp="Both · Stein Island beaches; Era 2 Sector 51 Outskirts", gap="G-04 No light military vehicle; cheapest M1 entry", era="Both", fac="Stein Island garrison", cert="M1 (armoured car and APC)",
    k="military light strike buggy", f="tan paint, open tubular roll cage, long-travel suspension, jerry cans and stowage racks on the sides, empty pintle mount, four big desert tyres", v="car", cd="fit", pl="mil")
row(b="Chernozem Machine Works", n="Myasnik 8x8 Carrier", y=1986, d="BTR-80 (design label; never 'BTR')", c="Military Ground", dr="8x8 Diesel", hp=260, mx=520, ts=56, pi=650, pr=1900000,
    tw="Boat-nosed Soviet eight-wheeler with side doors between the axles; part of the war stock the Bratva surrendered under the Bond, held behind a lead seal until the seals open (which seal is the story's call). Swims a canal at walking pace.",
    ro="Volkov Bratva war stock (sealed in Era 1) / GDD 'Red Butcher' donor", sp="Era 2 · Bratva sealed site, Russia (MA-13), opened when the seals open", gap="G-04 No APC for the Bratva's heavy arms", era="Era 2", fac="Volkov Bratva", cert="M1 (armoured car and APC)",
    k="Soviet-era 8x8 amphibious armoured carrier", f="faded green paint, wedge-shaped boat nose, eight wheels, small conical turret with no weapon fitted, side hatches between the axles, water-jet door at the rear", v="car", cd="worn", pl="mil")
row(b="Chernozem Machine Works", n="Permafrost 6x6 Truck", y=1979, d="Ural-375 / Ural-4320 6x6", c="Hauler", dr="6x6 Diesel", hp=210, mx=480, ts=53, pi=340, pr=65000,
    tw="Tall bonneted six-wheel-drive truck with a canvas tilt that hauls crates from the Bratva's freighter to the meat plant; climbs a loading-dock wall and runs on any fuel the Docks will sell it.",
    ro="Volkov Bratva arms haulage (Pier 04 to the plant)", sp="Both · Russia (MA-13) & Pier 04, Docks", gap="G-04/G-14 Bratva has no ground transport", era="Both", fac="Volkov Bratva", cert=WORK,
    k="Soviet-era 6x6 bonneted cargo truck", f="faded olive paint, long bonnet, high ground clearance, canvas tilt over the bed, six single tyres, spare wheel behind the cab", v="car", cd="worn", pl="truck")
row(b="Chernozem Machine Works", n="Plenum Limousine", y=1977, d="GAZ-14 Chaika / ZiL-115 (design label; never 'Chaika' or 'ZiL')", c="Classic Muscle", dr="RWD", hp=220, mx=700, ts=108, pi=470, pr=240000,
    tw="Black Soviet state limousine, six metres long, with curtains on the rear windows & a jump seat for the Pakhan's bodyguard; it waits outside the wedding and outside the plant with the same driver.",
    ro="Volkov Bratva Pakhan's car", sp="Both · Russia (MA-13), the harbour office", gap="G-14 Bratva leadership has no car of its own (Real Deal played straight)", era="Both", fac="Volkov Bratva", cert=ROAD,
    k="1970s Soviet-era state limousine", f="gloss black paint, long formal three-box body, upright chrome grille, chrome side trim, curtains drawn in the rear windows, wide whitewall-free tyres", v="car", cd="road", pl="car")
row(b="Marrick Ordnance Works", n="Super-Heavy Prototype '57 'Grand Jury'", y=1957, d="T28 / T29 heavy tank prototypes", c="Tank", dr="Tracked Petrol", hp=770, mx=900, ts=12, pi=880, pr=28000000,
    tw="A 1950s super-heavy tank with doubled tracks and armour a metre thick, surrendered as war stock under the Bond and held behind a lead seal; it moves at a jogger's pace and nothing in the city can stop it. The only buyable road to an M3 certificate.",
    ro="Era 2 sealed-site prize / M3 certificate", sp="Era 2 · A sealed site (placement for the map program)", gap="G-04 C.7 M3 'heavy armour' has no vehicle", era="Era 2", fac="Sealed war stock", cert="M3 (heavy armour and mech)",
    k="1950s super-heavy prototype tank", f="faded olive paint, low casemate hull with no turret, a long thick gun set in the front plate, doubled tracks on each side, riveted stowage boxes", v="car", cd="worn", pl="mil")
row(b="Burbank & Bethpage Black Projects", n="Thrust Harness 'Thirty Seconds'", y=1968, d="Bell Rocket Belt / 1960s jet belt programmes (design label only)", c="Airship / Oddity", dr="Hydrogen-Peroxide Rocket", hp=280, mx=280, ts=60, pi=700, pr=900000,
    tw="Twin-nozzle backpack with handlebar controls and a 30-second burn; the military jetpacks the Sky Playground hijacks. Fuel costs more per minute than anything else in the city.",
    ro="Sky Playground (Era 2)", sp="Era 2 · Coastal Air Force Base test hangar", gap="G-19 GDD Sky Playground's 'military jetpacks' have no roster row", era="Era 2", fac="Air Force / Sky Playground", cert="None proposed (flagged: no C.7 ladder fits a jetpack)",
    k="1960s rocket backpack", f="polished steel twin fuel tanks, two downward bell nozzles, padded shoulder frame, tubular hand-control bars with twist grips, no wearer", v="stand", cd="fit", pl="pack")
row(b="Iron Cradle Scrappers", n="Dredged '58 Walker Hull", y=1958, d="1950s atomic-age walking-mech concept art (genre; A5 tested)", c="Mech", dr="Diesel-Hydraulic Walker", hp=2400, mx=6000, ts=9, pi=850, pr=0,
    tw="A 1958 two-legged walker hull dragged out of the harbour mud by the Scrappers, every joint seized and its cockpit full of silt; the starting hull for the giant-mech build. Not for sale: it is raised, rebuilt and paid for part by part.",
    ro="Project TOMORROW starting hull (Era 2)", sp="Era 2 · Iron Cradle scrapyards & harbour dredge site", gap="G-04/G-19 C.7 M3 lists 'mech' with no roster row", era="Era 2", fac="Iron Cradle Scrappers", cert="M3 needed to operate; not sold, so it grants no cert (flagged against C.7)",
    k="1950s two-legged walking machine hull", f="rust-streaked riveted steel, rounded cockpit dome with small round windows, two thick piston-jointed legs, stub arms with no weapons, barnacles and dried harbour mud", v="struct", cd="worn", pl="hand")

# ===== G-05 Fire =====
row(b="Bucket Brigade Apparatus Co.", n="Pumper 1500 'Hydrant Hog'", y=2017, d="Pierce Enforcer / Seagrave Marauder pumper (design label only)", c="Fire & Rescue", dr="6x4 Diesel", hp=500, mx=800, ts=72, pi=420, pr=380000,
    tw="Custom-cab pumper with a 1,500-gallon pump & hose beds; first to every burning stash house and the reason a getaway route needs a second exit. Its deck gun can knock a man off a fire escape.",
    ro="Fortuna Bay Fire Department", sp="Both · Firehouses citywide", gap="G-05 No fire apparatus in v3", era="Both", fac="Fire Department", cert=WORK,
    k="custom-cab fire engine pumper", f="fire-engine red with a white cab roof and plain reflective stripes, no lettering, chrome front bumper, side pump panel with gauges, hose bed at the rear, roof light bar", v="car", cd="fit", pl="truck")
row(b="Bucket Brigade Apparatus Co.", n="Tiller Ladder 105 'Long Story'", y=2014, d="Pierce / Seagrave tractor-drawn aerial (tiller)", c="Fire & Rescue", dr="6x4 Diesel + Rear Steer", hp=500, mx=750, ts=64, pi=400, pr=520000,
    tw="Tractor-drawn aerial ladder with a second driver steering the rear wheels; threads Old Downtown's narrow canyons and reaches the eighth floor. A rooftop escape hands its 30-metre ladder to whoever is willing to climb it.",
    ro="Fire Department / rooftop rescues & escapes", sp="Both · Old Downtown & New Downtown firehouses", gap="G-05 No ladder truck", era="Both", fac="Fire Department", cert=WORK,
    k="tractor-drawn aerial ladder fire truck", f="fire-engine red with plain reflective stripes and no lettering, long trailer carrying a stowed aerial ladder, a rear tiller cab, chrome compartments, roof light bars", v="car", cd="fit", pl="truck")
row(b="Bucket Brigade Apparatus Co.", n="Heavy Rescue 'Spill Kit'", y=2020, d="Heavy rescue / hazmat squad body", c="Fire & Rescue", dr="6x4 Diesel", hp=505, mx=760, ts=70, pi=390, pr=420000,
    tw="Walk-in rescue body with a light tower and a decontamination tent; it lives in the Bates industrial corridor, where it is called twice a week and never told what spilled.",
    ro="Fire Department hazmat / Bates corridor", sp="Both · Industrial corridor firehouse (MA-21)", gap="G-05 No hazmat or rescue unit for the Bates plants", era="Both", fac="Fire Department", cert=WORK,
    k="heavy rescue and hazmat fire truck", f="red lower body with a white upper body and plain stripes, no lettering, tall walk-in box body with roll-up compartment doors, telescoping light tower on the roof, front winch", v="car", cd="fit", pl="truck")
row(b="Bucket Brigade Apparatus Co.", n="Brush Engine 4x4 'Fog Line'", y=2018, d="Type 3 / Type 6 wildland brush engine", c="Fire & Rescue", dr="4x4 Diesel", hp=330, mx=650, ts=80, pi=430, pr=160000,
    tw="Short four-wheel-drive fire truck with a skid tank and a hose reel; the only fire service that goes into the Reserve's fog, and the one vehicle the rangers lend out when the GPS dies.",
    ro="Fire Department wildland / Overgrown Reserve & mountains", sp="Both · Reserve ranger station & mountain road", gap="G-05 No wildland unit for 80 km² of forest and high country", era="Both", fac="Fire Department", cert=WORK,
    k="4x4 wildland brush fire truck", f="red and white paint with plain stripes and no lettering, short crew cab, flatbed with a water tank and hose reel, steel brush guard, off-road tyres, roof light bar", v="car", cd="fit", pl="truck")

# ===== G-06 EMS and coroner =====
row(b="Dearborn Ironworks", n="Box Ambulance 'Meter Running'", y=2021, d="Ford E-450 Type III ambulance", c="Ambulance & Medical", dr="RWD", hp=350, mx=640, ts=98, pi=400, pr=48000,
    tw="Square box ambulance with a stretcher, drugs locker & a card reader by the back door; the bill starts before the doors close. Gangs steal them for the clean route through a police cordon.",
    ro="Hospital EMS / cordon-running getaway", sp="Both · Hospitals and clinics citywide (siting to the map program)", gap="G-06 No ambulance", era="Both", fac="City EMS", cert=WORK,
    k="box ambulance", f="white body with red and yellow reflective chevrons and no lettering, square modular box at the rear, light bars on the box corners, rear double doors, cab-chassis front", v="car", cd="road", pl="truck")
row(b="Crossfire General", n="Coroner's Panel Van 'Toe Tag'", y=2012, d="Chevrolet Express medical-examiner van", c="Ambulance & Medical", dr="RWD", hp=285, mx=600, ts=96, pi=330, pr=21000,
    tw="Windowless navy van with two steel body trays and a fridge unit on the roof; no officer ever checks what is under the second sheet.",
    ro="Medical Examiner / body disposal cover", sp="Both · City morgue & crime scenes citywide", gap="G-06 No coroner vehicle", era="Both", fac="Medical Examiner", cert=WORK,
    k="windowless medical examiner panel van", f="dark navy paint with no markings, windowless rear, small roof-mounted refrigeration unit, plain steel wheels, rear double doors", v="car", cd="road", pl="truck")
row(b="Silber-Stern AMG", n="Concierge Clinic Van 'House Call'", y=2025, d="Mercedes-Benz Sprinter VIP mobile clinic conversions", c="Ambulance & Medical", dr="RWD Diesel", hp=210, mx=520, ts=100, pi=420, pr=210000,
    tw="Black high-roof van fitted out like a private clinic, leather recliner, IV hooks and a locked cold cabinet; the white-glove service visits the Cliffs and New Downtown with no house's name on the door.",
    ro="White-glove concierge medicine (story-dependent)", sp="Both · Billionaire Cliffs & New Downtown (neutral ground)", gap="G-06 No private or concierge medical vehicle for the neutral ground", era="Both", fac="Neutral ground clientele (story owns the business)", cert=ROAD,
    k="luxury high-roof mobile clinic van", f="gloss black paint, high roof, privacy glass, a discreet green cross-shaped lamp on the roof only, chrome side step, polished black alloy wheels", v="car", cd="road", pl="car")

# ===== G-07 Air and sea rescue =====
row(b="Bellwether Rotorcraft", n="Medevac Twin 'Golden Hour'", y=2017, d="Bell 429 / Airbus H135 air ambulance", c="Light Helicopter", dr="Twin Turboshaft", hp=1300, mx=1500, ts=172, pi=560, pr=3400000,
    tw="Twin-engine air ambulance with a rear clamshell for the stretcher; lands on hospital roofs and on the Beltway after a pile-up, and bills from the moment the skids leave the pad. Crews have paid for a flight out of a cordon.",
    ro="Air ambulance / hospital rooftops", sp="Both · Hospital rooftop pads (siting to the map program)", gap="G-07 No air ambulance", era="Both", fac="City EMS", cert="R1 (light helicopter)",
    k="twin-engine air ambulance helicopter", f="white with red and yellow reflective stripes and no lettering, rear clamshell doors, searchlight under the nose, skid landing gear, four-blade main rotor", v="air", cd="fit", pl="heli")
row(b="Stratford Verticale", n="Coastwatch Rescue 'Long Tether'", y=2008, d="Sikorsky MH-60T / S-92 search-and-rescue", c="Heavy Helicopter", dr="Twin Turboshaft", hp=3600, mx=4200, ts=190, pi=700, pr=8800000,
    tw="Orange-and-white search-and-rescue helicopter with a rescue hoist and a nose radar; it hovers over the Maelstrom in weather nothing else flies in, and will not lower the hoist until the radio confirms which agency is paying.",
    ro="Coast Guard search and rescue", sp="Both · Naval piers air station, Docks", gap="G-07 No Coast Guard aircraft beside SEA-19", era="Both", fac="Coast Guard", cert="R2 (heavy helicopter)",
    k="search-and-rescue helicopter", f="bright orange and white paint with no lettering, rescue hoist above the side door, nose radar, searchlights, wheeled landing gear, four-blade main rotor", v="air", cd="fit", pl="heli")
row(b="Castor Bushcraft", n="Scooper Amphibian 'Lake Drinker'", y=1994, d="Canadair CL-215 / CL-415 water bomber", c="Bush / Floatplane", dr="Twin Turboprop", hp=4800, mx=5400, ts=225, pi=620, pr=5200000,
    tw="High-wing flying boat that skims the reservoir at speed, fills its tanks in twelve seconds and drops them on the Reserve; the biggest aircraft that lands on water in the bay.",
    ro="Aerial firefighting / Reserve & mountains", sp="Both · River seaplane reach & the Reserve lake", gap="G-05/G-07 No aerial firefighting", era="Both", fac="Fire Department", cert="F2 (bush and floatplane, twin prop)",
    k="twin-engine amphibious water bomber", f="yellow and red paint with no lettering, boat-shaped hull, high straight wing with wingtip floats, two turboprop engines, water scoop doors under the hull", v="amph", cd="fit", pl="air")
row(b="Gulf Coast Ironhull", n="Fireboat 'Wet Blanket'", y=1988, d="Harbour fireboats (municipal)", c="Workboat", dr="Twin Diesel", hp=2200, mx=2800, ts=20, pi=430, pr=680000,
    tw="Red harbour fireboat with three water cannons that throw a jet over a container ship; the city's welcome salute and the fastest way to sink a burning go-fast.",
    ro="Harbour fire service / salutes", sp="Both · Docks fireboat berth", gap="G-05 No fireboat for 12 km² of harbour", era="Both", fac="Fire Department", cert="S3 (workboats)",
    k="harbour fireboat", f="red hull and white superstructure with no lettering, three brass water cannons on raised platforms, short mast with floodlights, tyre fenders", v="boat", cd="fit", pl="boat")
row(b="Bremerton Marine Defense", n="Patrol Hovercraft 'Sandbar'", y=2012, d="Griffon 2000TD / Coast Guard hovercraft", c="Patrol / Military", dr="Twin Diesel Lift & Thrust", hp=700, mx=900, ts=50, pi=600, pr=1300000,
    tw="Grey hovercraft that runs from the bay onto the offshore sandbar and up the bayou without slowing; it is the only patrol boat that follows a fan-boat onto mud.",
    ro="Coast Guard shallows & bayou patrol", sp="Both · Naval piers; offshore sandbar & Harbor Bayou", gap="G-07 Nothing patrols the sandbar, bayou and mud flats", era="Both", fac="Coast Guard", cert="S5 (patrol and military)",
    k="patrol hovercraft", f="grey hull with a black rubber skirt, enclosed cabin with wraparound windows, two large ducted rear propellers with rudders, searchlight on the cabin roof, no lettering", v="slip", cd="fit", pl="boat")

# ===== G-08 Transit and rail =====
row(b="Sainte-Claire Coach", n="Crosstown 40 'Exact Change'", y=2015, d="New Flyer Xcelsior / Nova LFS city bus", c="Bus / Coach", dr="RWD Diesel-Hybrid", hp=280, mx=600, ts=62, pi=300, pr=95000,
    tw="Forty-foot low-floor city bus with a kneeling front & a bike rack; drivers weld plough blades on in Era 2. Two hundred of them run the city, and every one stops at the corner the crew is fleeing.",
    ro="City Transit / ambient traffic & getaway cover", sp="Both · Every district's arterials", gap="G-08 No city bus", era="Both", fac="City Transit Authority", cert=WORK,
    k="low-floor city transit bus", f="white and teal livery with plain stripes and no lettering, flat front with a large windscreen, folding bike rack on the nose, low floor, roof-mounted hybrid battery pod", v="car", cd="fit", pl="truck")
row(b="Crossfire General", n="Retired School Bus 'Recess Over'", y=1996, d="Thomas / Blue Bird conventional school bus", c="Bus / Coach", dr="RWD Diesel", hp=210, mx=700, ts=64, pi=280, pr=8000,
    tw="A decommissioned conventional bus sold at city auction, half its yellow rollered over in grey primer and the seats stripped for cargo; it carries no passengers in the game and is the Death Race's favourite donor chassis.",
    ro="Iron Cradle scrap auction / Death Race donor", sp="Both · Iron Cradle scrap auction yard", gap="G-08 GDD p5, p20 name school buses as Death Race chassis", era="Both", fac="Iron Cradle", cert=WORK,
    k="decommissioned conventional school bus", f="long conventional bonnet, school-bus yellow half covered in rolled-on grey primer, stripped interior visible through the windows, flat black bumpers, no lettering", v="car", cd="worn", pl="truck")
row(b="Pell & Truss Railcar Co.", n="Overpass Monorail 'Glass Aisle'", y=2011, d="Bombardier Innovia / Alweg-style straddle monorail", c="Rail & Transit", dr="Electric Rubber-Tyred", hp=1600, mx=1600, ts=50, pi=420, pr=0,
    tw="Four-car straddle monorail gliding between New Downtown's marble supertowers; its roof is the most watched rooftop chase in the city and its doors stay shut until the next station.",
    ro="New Downtown monorail (rooftop chases)", sp="Both · New Downtown elevated line (route for map Gate 15)", gap="G-08 GDD 'elevated monorails' in New Downtown; no rolling stock", era="Both", fac="City Transit Authority", cert=RAIL,
    k="four-car straddle-beam monorail train", f="white and silver bodywork with a dark glass band, rounded nose, sitting astride a concrete beam, sliding doors, no lettering", v="rail", cd="fit", pl="rail")
row(b="Pell & Truss Railcar Co.", n="Old Line Subway Car 'Third Rail'", y=1972, d="1970s stainless subway cars (R44 / R46 era)", c="Rail & Transit", dr="Electric Third-Rail", hp=1400, mx=1400, ts=55, pi=380, pr=0,
    tw="Corrugated stainless subway train covered in years of paint; runs the old line under Old Downtown past stations the city forgot. A train is the fastest way through the underground and the loudest.",
    ro="Old Downtown subway / underground routes", sp="Both · The old subway line under Old Downtown (map Gate 15)", gap="G-08 Subway named in map and GDD with no rolling stock", era="Both", fac="City Transit Authority", cert=RAIL,
    k="1970s stainless-steel subway train", f="corrugated stainless steel sides covered in layered graffiti with no readable words, flat cab front with a single headlight pair, sliding doors, third-rail shoe gear", v="rail", cd="worn", pl="rail")
row(b="Pell & Truss Railcar Co.", n="Road-Switcher & Boxcars 'Rolling Canvas'", y=1978, d="EMD GP38-2 road switcher with 50-ft boxcars", c="Rail & Transit", dr="Diesel-Electric", hp=2000, mx=2000, ts=65, pi=420, pr=0,
    tw="A blunt diesel switcher hauling boxcars across the Iron Cradle's cast-iron trestles; the freight cars carry paint through five districts, so a piece on a boxcar is seen across the city.",
    ro="Freight rail / travelling paint (MI-089)", sp="Both · Iron Cradle trestles, Docks rail spur, industrial corridor", gap="G-08 No freight rail; map MI-089 needs freight cars", era="Both", fac="Freight lines", cert=RAIL,
    k="diesel road-switcher locomotive with boxcars", f="weathered dark blue locomotive with a long hood and short cab, handrails and walkways, three boxcars behind it in rust brown carrying wordless graffiti", v="rail", cd="worn", pl="rail")
row(b="Pell & Truss Railcar Co.", n="Incline Cable Car 'Gorge Bucket'", y=1931, d="Counterbalanced funicular / incline railway cars", c="Rail & Transit", dr="Cable-Hauled Electric", hp=150, mx=150, ts=12, pi=150, pr=0,
    tw="A stepped wooden-and-steel car winched up the Chinatown incline by a cable from the top house; if the incline is built, a cut cable sends it down the gorge wall faster than any car can drive it.",
    ro="Incline Road cable house (if the map adopts it)", sp="Both · Incline Road, Chinatown to New Downtown (MP-012 to MP-013, MI-069)", gap="G-08 Map MP-013 names a cable house with no car", era="Both", fac="City Transit Authority", cert=RAIL,
    k="1930s stepped funicular cable car", f="varnished wood body stepped down its length on a steel frame, brass trim, rounded end windows, cable sheave below the frame, cream and maroon paint", v="cable", cd="worn", pl="rail")
row(b="Gulf Coast Ironhull", n="Bay Commuter Ferry 'Rush Hour Tide'", y=2003, d="Passenger catamaran commuter ferry", c="Workboat", dr="Twin Diesel Waterjet", hp=4000, mx=4000, ts=35, pi=420, pr=2200000,
    tw="Aluminium catamaran carrying 300 commuters across the bay from Paradise Strip to the Docks; the morning run is the only time every house's men ride the same boat.",
    ro="Bay ferry route / ambient water traffic", sp="Both · Bay ferry terminals (routes for map Gate 17)", gap="G-08 No public ferry; only the prison ferry (SEA-17)", era="Both", fac="City Transit Authority", cert="S3 (workboats)",
    k="passenger catamaran ferry", f="white aluminium twin hull, two decks of wraparound windows, open rear sun deck, waterjet transoms, teal stripe with no lettering", v="boat", cd="fit", pl="boat")
row(b="Crossfire General", n="Hack Sedan 'Long Way Round'", y=2008, d="Chevrolet Impala / Ford Crown Victoria taxicabs (design label; never 'Crown Vic')", c="Heavy / SUV / Utility", dr="FWD", hp=211, mx=640, ts=118, pi=440, pr=7500,
    tw="Yellow four-door taxicab with a roof sign and a scratched partition; takes the scenic route to every address. Fares hand over the cash in the back seat.",
    ro="Taxis / ambient traffic & fare jobs", sp="Both · Citywide, ranks at the coastal airfield & Paradise Strip", gap="G-08 No taxi", era="Both", fac="Citywide", cert=ROAD,
    k="taxicab sedan", f="bright yellow paint with a black checker stripe and no lettering, plain roof sign box with no words, steel wheels with hubcaps, clear plastic partition inside", v="car", cd="road", pl="car")
row(b="Bates Chemicals & Pharma", n="Bates Valet Pod 'Five Stars'", y=2026, d="Waymo / Zoox driverless robotaxis", c="Heavy / SUV / Utility", dr="Dual-Motor Electric", hp=300, mx=300, ts=75, pi=420, pr=0,
    tw="Bubble-shaped driverless pod crowned with spinning sensors; it rates the passenger out of five and sells the trip to whoever asks. It stops dead for a traffic cone, so crews use cones to box them in.",
    ro="Bates robotaxi fleet / New Downtown ambient", sp="Both · New Downtown & Billionaire Cliffs", gap="G-08 No Bates civilian vehicle for the tech satire", era="Both", fac="Bates", cert=ROAD,
    k="driverless robotaxi pod", f="pearl white symmetrical bubble body with no driver's seat, spinning sensor dome on the roof, small sensor pods at each corner, sliding side doors, teal accent lights", v="car", cd="road", pl="car")
row(b="Everett & Toulouse Airframe", n="Commuter Turboprop 'Island Hop'", y=2014, d="ATR 72 / Bombardier Q400 regional airliner", c="Airliner / Cargo", dr="Twin Turboprop", hp=5500, mx=5500, ts=345, pi=600, pr=11000000,
    tw="Seventy-seat high-wing commuter airliner on the civil airport's island hops; the only scheduled flight a crew can board with a bag nobody checks.",
    ro="Coastal airfield (civil airport) scheduled flights", sp="Both · Coastal airfield (MA-32)", gap="G-08 The separate civil airport (MD-10) has no passenger airliner", era="Both", fac="Civil airport", cert="F4 (cargo and airliner)",
    k="twin-turboprop regional airliner", f="white fuselage with a teal tail and no lettering, high straight wing with two turboprops, T-tail, retractable gear in fuselage sponsons, rows of small windows", v="air", cd="fit", pl="air")

# ===== G-09 City works and utilities =====
row(b="Bomburg Walzen", n="Broom-Truck '74 'Gutter Saint'", y=1974, d="1970s Elgin Pelican-style three-wheel street sweeper", c="Road & Concrete", dr="3-Wheel Diesel", hp=95, mx=220, ts=22, pi=190, pr=24000,
    tw="Three-wheeled 1970s sweeper with a gutter broom spinning beside the cab and a water spray; it sweeps the Strip after every shooting. The stock base for the Era 2 crew that bolts a bell to the cab.",
    ro="City Public Works / Era 2 conversion base", sp="Both · Road works in every district", gap="G-09 No street sweeper; XO-17's Era 2 crew needs a 1970s sweeper donor", era="Both", fac="City Public Works", cert=WORK,
    k="1970s three-wheel street sweeper", f="faded white and orange paint, single front wheel, offset open cab, large round gutter broom beside the cab, spray bar, hopper body at the rear", v="ind", cd="worn", pl="ind")
row(b="Allentown Bulldog", n="Plow & Spreader 'Salt Debt'", y=2011, d="Mack Granite / International plow-spreader truck", c="Road & Concrete", dr="6x4 Diesel", hp=425, mx=900, ts=66, pi=380, pr=150000,
    tw="Dump truck with a front plough blade, belly scraper and salt spreader; it clears the mountain road after the one snow of the year and leaves the tracks that give hidden routes away.",
    ro="City Public Works / the mountain road in snow", sp="Both · Public works yards; mountain road in snow (MI-164)", gap="G-09 No snow vehicle; map MI-164 recurs snowfall", era="Both", fac="City Public Works", cert=WORK,
    k="snow plough and salt spreader truck", f="orange dump body with a hopper spreader, wide angled plough blade on the front, amber roof beacons, chains on the drive tyres, no lettering", v="car", cd="fit", pl="truck")
row(b="Allentown Bulldog", n="Vacuum Jetter 'Deep Clean'", y=2016, d="Vactor 2100 combination sewer truck (design label; never 'Vactor')", c="Road & Concrete", dr="6x4 Diesel", hp=450, mx=800, ts=65, pi=350, pr=420000,
    tw="Sewer truck with a hose boom that drops into a manhole and a tank that swallows anything that fits; it goes down to the flood tubes and comes back heavier.",
    ro="Sewer works / catacomb and flood-tube access", sp="Both · Old Downtown manholes; catacombs and flood-tube entrances", gap="G-09/G-16 Nothing services the sewers and flood tubes", era="Both", fac="City Public Works", cert=WORK,
    k="combination sewer vacuum truck", f="yellow tank body with a large vacuum boom folded over the cab, hose reel on the front bumper, debris tank at the rear, amber beacons, no lettering", v="car", cd="fit", pl="truck")
row(b="Dearborn Ironworks", n="Hi-Rail Inspection Truck 'Wrong Side of the Tracks'", y=2013, d="Ford F-550 hi-rail track inspection truck", c="Port & Utility", dr="4x4 / Rail Guide Wheels", hp=330, mx=650, ts=78, pi=360, pr=68000,
    tw="Utility truck with steel guide wheels that drop onto rails; drives off the road straight into the subway tunnels and freight lines, and is never questioned at a level crossing.",
    ro="Transit maintenance / subway tunnel access", sp="Both · Rail yards & subway maintenance depots", gap="G-08/G-16 No road vehicle that can use the rail network", era="Both", fac="City Transit Authority", cert=WORK,
    k="hi-rail track inspection pickup truck", f="orange crew-cab utility truck with toolboxes, small steel rail guide wheels raised under the front and rear bumpers, amber roof beacons, no lettering", v="car", cd="fit", pl="truck")

# ===== G-10 Freight and industry =====
row(b="Allentown Bulldog", n="Fuel Tanker Semi 'Last Gas'", y=2015, d="Peterbilt / Mack tractor with aluminium fuel tanker", c="Hauler", dr="6x4 Diesel", hp=505, mx=1400, ts=78, pi=440, pr=240000,
    tw="Polished aluminium tanker that fills every gas station in the city; one stray round makes it the biggest explosion on the Beltway and the best roadblock a crew can buy.",
    ro="Fuel deliveries / ambush set piece", sp="Both · Beltway, gas stations, the Docks tank farm", gap="G-10 No tanker for the city's fuel", era="Both", fac="Citywide", cert=WORK,
    k="semi-truck with an aluminium fuel tanker trailer", f="red long-nose tractor, polished aluminium oval tanker trailer, hazard diamonds with symbols only and no words, chrome stacks", v="car", cd="fit", pl="truck")
row(b="Allentown Bulldog", n="Chemical Tanker Semi 'Proprietary Blend'", y=2019, d="Cab-over tractor with ISO chemical tank container", c="Hauler", dr="6x4 Diesel", hp=455, mx=1200, ts=74, pi=420, pr=260000,
    tw="White tractor pulling a framed steel tank in Bates teal; drives from the transfer yards at night with no placard the fire service recognises. Nobody knows what is in it, including the driver.",
    ro="Bates industrial corridor transfer runs", sp="Both · Bates transfer yards (MA-21) & the Beltway at night", gap="G-10 Bates plants have no road tanker", era="Both", fac="Bates", cert=WORK,
    k="semi-truck with a framed ISO chemical tank", f="white tractor, steel tank inside a rectangular frame on a skeletal trailer, tank painted teal with a white band, hazard diamond with a symbol only", v="car", cd="fit", pl="truck")
row(b="Allentown Bulldog", n="Reefer Truck 'Cold Cuts'", y=2007, d="Medium-duty refrigerated box truck (meat delivery)", c="Box Truck", dr="RWD Diesel", hp=300, mx=650, ts=80, pi=360, pr=52000,
    tw="Refrigerated box truck with meat hooks on rails inside; it leaves the Bratva's plant at four in the morning and is never stopped at a checkpoint. The Bratva pays for that, every quarter.",
    ro="Volkov Bratva meatpacking deliveries", sp="Both · Russia (MA-13) meat plant & Little Italy butchers", gap="G-14 The Bratva's meatpacking front has no vehicle", era="Both", fac="Volkov Bratva", cert=WORK,
    k="refrigerated box truck", f="white box body with a refrigeration unit above the cab, plain red stripe with no lettering, roll-up rear door, chrome bumper, dual rear wheels", v="car", cd="road", pl="truck")
row(b="Allentown Bulldog", n="Log Hauler 'Clear-Cut'", y=2001, d="Western Star / Kenworth logging truck with pole trailer", c="Forestry & Farm", dr="6x4 Diesel", hp=500, mx=1100, ts=66, pi=400, pr=190000,
    tw="Long-nose logging truck with stakes and a pole trailer; it hauls redwood out of the Reserve to the swamp sawmill, and a loose chain on a switchback buries whatever is following it.",
    ro="Reserve logging / swamp sawmill", sp="Both · Overgrown Reserve logging cuts & the swamp sawmill", gap="G-10 Feller-buncher (IND-09) has nothing to carry its logs", era="Both", fac="Reserve loggers / White Hoods' sawmill", cert=WORK,
    k="logging truck with a pole trailer", f="faded green long-nose tractor with a headache rack, steel log bunks and stakes, separate pole trailer, chains slung over the stakes, no load", v="car", cd="worn", pl="truck")
row(b="Allentown Bulldog", n="Car Hauler 9-Car 'Inventory'", y=2017, d="Cottrell / Boydstun nine-car auto transport", c="Hauler", dr="6x4 Diesel", hp=505, mx=1200, ts=74, pi=430, pr=260000,
    tw="Two-deck car carrier that brings new cars from the Docks to the dealerships; stealing one steals nine cars at once, and the top deck tilts down into a ramp.",
    ro="Dealer deliveries / chop-shop bulk theft", sp="Both · Container terminal to dealerships, Beltway", gap="G-10 No car transporter", era="Both", fac="Citywide", cert=WORK,
    k="nine-car transporter truck", f="white cab-over tractor, two-deck open steel car-carrier trailer with hydraulic ramps, empty decks, chrome fuel tanks, no lettering", v="car", cd="fit", pl="truck")
row(b="Allentown Bulldog", n="Grapple Truck 'Finder's Fee'", y=2009, d="Knuckle-boom grapple scrap truck", c="Hauler", dr="6x4 Diesel", hp=400, mx=850, ts=64, pi=380, pr=130000,
    tw="Scrap truck with a knuckle boom and a four-tine grapple; Iron Cradle scrappers lift whole car shells off the street with it, owner or not.",
    ro="Iron Cradle Scrappers / Copper Tweakers", sp="Both · Iron Cradle & Junkyard (MA-33)", gap="G-10 Scrappers have no mobile lifter (IND-20 is fixed)", era="Both", fac="Iron Cradle Scrappers / Copper Tweakers", cert=WORK,
    k="knuckle-boom grapple scrap truck", f="rust-streaked red cab, knuckle boom folded behind the cab with a four-tine grapple, open steel scrap bed, outrigger legs, worn tyres", v="ind", cd="worn", pl="truck")

# ===== G-11 Airport ground =====
row(b="Kattegat Port Machinery", n="Crash Tender 6x6 'Ninety Seconds'", y=2016, d="Rosenbauer Panther / Oshkosh Striker ARFF", c="Port & Utility", dr="6x6 Diesel", hp=700, mx=1000, ts=72, pi=470, pr=900000,
    tw="Huge airport firefighting truck with a roof foam cannon and a piercing nozzle on a boom; it reaches the runway's end in ninety seconds and floods a hangar knee-deep in foam.",
    ro="Airport & Air Force Base fire service", sp="Both · Coastal airfield & Coastal Air Force Base", gap="G-05/G-11 No airport crash tender", era="Both", fac="Civil airport / Air Force", cert=WORK,
    k="6x6 airport crash tender", f="lime-yellow paint with plain reflective stripes and no lettering, wide low cab with a huge windscreen, roof foam turret, folded piercing boom, six large wheels", v="ind", cd="fit", pl="ind")
row(b="Kattegat Port Machinery", n="Hydrant Dispenser 'Topped Off'", y=2012, d="Aviation hydrant dispenser / refueller truck", c="Port & Utility", dr="4x2 Diesel", hp=220, mx=420, ts=40, pi=250, pr=110000,
    tw="Low refuelling truck with a lifting platform and hose reels; it fuels every jet on the apron, and a crew with one can drive up to any aircraft on the field unchallenged.",
    ro="Airfield ground crew / jet theft cover", sp="Both · Coastal airfield & Billionaire Cliffs airstrip aprons", gap="G-11 No aircraft refueller", era="Both", fac="Civil airport", cert=WORK,
    k="aviation refuelling dispenser truck", f="white and yellow paint with no lettering, low cab, rear hydraulic lifting platform with guard rails, hose reels and meters, amber beacon", v="ind", cd="fit", pl="ind")
row(b="Kattegat Port Machinery", n="Baggage Train 'Carousel 9'", y=2010, d="Electric baggage tractor with cart train", c="Port & Utility", dr="Electric", hp=40, mx=90, ts=15, pi=150, pr=28000,
    tw="Small electric tug towing four covered baggage carts; the cart with the bag a courier was told to collect is always the last in the train.",
    ro="Airfield ground crew / luggage switches", sp="Both · Coastal airfield apron", gap="G-11 No baggage handling", era="Both", fac="Civil airport", cert=WORK,
    k="electric baggage tractor towing carts", f="small yellow tug with an open seat and roll bar, towing four covered baggage carts with canvas side curtains, amber beacon", v="ind", cd="fit", pl="front")
row(b="Kattegat Port Machinery", n="Yard Tractor 'Shunt'", y=2018, d="Kalmar Ottawa terminal tractor", c="Port & Utility", dr="4x2 Diesel", hp=250, mx=520, ts=30, pi=260, pr=95000,
    tw="Single-seat terminal tractor with a lifting fifth wheel that moves containers across the quay in seconds; it can couple to any trailer in the yard without anyone climbing down.",
    ro="Container terminal / container theft", sp="Both · Container terminal (MA-12)", gap="G-10 No yard tractor for container moves", era="Both", fac="Castellano Dock Union", cert=WORK,
    k="single-seat terminal tractor", f="yellow paint with no lettering, offset one-seat cab with a rear door onto a deck, lifting fifth-wheel plate, short wheelbase, amber beacon", v="ind", cd="fit", pl="ind")

# ===== G-12 Media and broadcast =====
row(b="Dearborn Ironworks", n="Mast Van 'Top of the Hour'", y=2014, d="Ford E-350 ENG / satellite news van", c="Box Truck", dr="RWD", hp=305, mx=600, ts=92, pi=330, pr=42000,
    tw="TV news van with a telescoping mast and a satellite dish; it reaches every Purge press conference and every crime scene within ten minutes, and its footage raises the heat.",
    ro="TV news / Mayor's press conferences", sp="Both · TV station, New Downtown; any scene", gap="G-12 Only a news helicopter (AIR-14) covers the press", era="Both", fac="TV news", cert=WORK,
    k="TV news van with a telescoping mast", f="white van with a plain blue stripe and no lettering, telescoping mast folded on the roof, satellite dish, side door, equipment racks visible inside", v="car", cd="road", pl="truck")
row(b="Allentown Bulldog", n="Outside Broadcast Semi 'Instant Replay'", y=2020, d="53-ft expanding OB production trailer", c="Hauler", dr="6x4 Diesel", hp=505, mx=1100, ts=72, pi=400, pr=650000,
    tw="Black tractor and an expanding broadcast trailer with a camera crane on top; parked beside every Era 2 competition, it gives the city its commentators, replays and camera flashes.",
    ro="Era 2 competitions broadcast (MD-06)", sp="Both · TV station lot in Era 1; Era 2 arenas, the Gold Cage, Smelter Pit, Night Ring pull-offs", gap="G-12 'Every competition feels like it matters' has no broadcast vehicle", era="Both", fac="Broadcast", cert=WORK,
    k="outside-broadcast production semi-trailer", f="gloss black tractor and trailer with no lettering, trailer sides expanded outward, roof camera crane and satellite dishes, steps and doors along the side", v="car", cd="fit", pl="truck")

# ===== G-13 Luxury and motorcade =====
row(b="Imperial Vault", n="Stretch Limousine 'Red Carpet'", y=2005, d="Lincoln Town Car stretch limousine", c="Heavy / SUV / Utility", dr="RWD", hp=239, mx=680, ts=112, pi=400, pr=88000,
    tw="Ten-metre white stretch with a bar, a mirrored ceiling and a privacy partition; hired by the Rigged Palazzo for whales and by anyone who wants to be seen arriving.",
    ro="Rigged Palazzo whales / hire fleet", sp="Both · Paradise Strip & New Downtown", gap="G-13 No limousine (XO-17 records the roster has none)", era="Both", fac="Paradise Strip / Rigged Palazzo", cert=ROAD,
    k="white stretch limousine", f="pearl white paint, very long stretched middle section with small oval opera windows, chrome grille, polished chrome wheels, black privacy glass", v="car", cd="road", pl="car")
row(b="Imperial Vault", n="Motorcade Limousine 'Press Conference'", y=2023, d="Cadillac presidential state car (design label; its nickname never used)", c="Armored", dr="RWD Diesel", hp=350, mx=520, ts=62, pi=560, pr=1800000,
    tw="Eight-tonne armoured state limousine on a truck chassis, doors as thick as a bank's; Mayor Brightwell steps out of it in front of every camera to rename a programme.",
    ro="Mayor's motorcade (Ch. 3, story-dependent)", sp="Both · City Hall & press events (siting to the map program)", gap="G-13 The Mayor and City Hall have no vehicle", era="Both", fac="City Hall / Mayor Brightwell", cert=ROAD,
    k="armoured state limousine", f="gloss black paint, tall heavy limousine body on a truck chassis, small thick windows, upright chrome grille, run-flat tyres, two small flag holders with no flags", v="car", cd="road", pl="car")
row(b="Imperial Vault", n="Long Lapel '76 Coupe", y=1976, d="1976 Cadillac Eldorado / Coupe de Ville 'pimpmobile' builds", c="Classic Muscle", dr="FWD", hp=190, mx=720, ts=118, pi=470, pr=36000,
    tw="Two-door 1970s land yacht with a landau roof, coach lamps, a continental spare kit and wire wheels; parks on the Hood's strip with the engine running.",
    ro="The Hood strip / pimp-and-street-king enclave", sp="Both · The Hood (MA-02) strip, Old Downtown", gap="G-13/G-14 GDD names a 'pimpmobile strip' in the Hood; no car", era="Both", fac="The Hood enclave", cert=ROAD,
    k="1970s two-door luxury land-yacht coupe", f="deep burgundy metallic with a white vinyl landau roof, opera coach lamps, rear continental spare-wheel hump, wire wheels, long chrome bumpers", v="car", cd="road", pl="car")
row(b="Longquan Motor Works", n="Ninefold State Saloon", y=2019, d="Hongqi L5 state saloon (design label only)", c="Armored", dr="RWD", hp=400, mx=600, ts=130, pi=600, pr=920000,
    tw="Long black state saloon with an upright grille, armoured doors and curtained rear windows; the Red Lotus motorcade that carries the Notary is three of them nose to tail.",
    ro="Red Lotus Triads motorcade / the Notary", sp="Both · Chinatown (MA-05) & the Notary's route", gap="G-14 Red Lotus motorcade (story job 'The Notary') has no car", era="Both", fac="Red Lotus Triads", cert=ROAD,
    k="formal armoured state saloon", f="gloss black paint, long upright three-box body, tall vertical chrome grille bars, round headlamps, chrome window frames, curtains in the rear windows, polished chrome wheels", v="car", cd="road", pl="car")
row(b="Sainte-Claire Coach", n="Party Coach 'Bottle Service'", y=2012, d="Prevost H3-45 party bus conversion", c="Bus / Coach", dr="6x2 Diesel", hp=500, mx=800, ts=74, pi=380, pr=260000,
    tw="Black coach with a dance pole, laser lights and a roof hatch; ferries crowds between the Pleasure Pier and the Palazzo, and the sound system drowns a police siren.",
    ro="Paradise Strip nightlife", sp="Both · Paradise Strip (MA-08) & the Pleasure Pier", gap="G-13 No nightlife transport on the Strip", era="Both", fac="Paradise Strip", cert=WORK,
    k="party bus highway coach", f="gloss black coach with mirrored glass and a neon underglow strip, roof hatch, purple interior lights visible through the windows, polished wheels, no lettering", v="car", cd="fit", pl="truck")

# ===== G-14 Faction signatures =====
row(b="Moline Greenfield", n="Fairway Warden 'Bylaw'", y=2023, d="Club Car / E-Z-GO electric golf car with armour package", c="Heavy / SUV / Utility", dr="Electric", hp=8, mx=40, ts=22, pi=200, pr=26000,
    tw="Factory-armoured golf cart sold to gated estates as a 'security edition', with bolted steel panels and a rifle rack; the Boomers patrol their blocks in them as Purge wardens.",
    ro="The Boomers' patrols / Purge block wardens", sp="Both · Boomer HOA blocks & Billionaire Cliffs estates", gap="G-14 GDD names the Boomers' armoured golf carts; none in v3", era="Both", fac="The Boomers", cert=ROAD,
    k="armoured electric golf cart", f="beige steel armour panels bolted over a golf-cart body, slotted armoured windscreen, roof canopy, empty rifle rack on the rear bag well, small whitewall tyres", v="car", cd="road", pl="car")
row(b="Crossfire General", n="Heritage 36 Motorhome 'Quorum'", y=1998, d="1990s Class A motorhome (Fleetwood Bounder type)", c="Heavy / SUV / Utility", dr="RWD", hp=290, mx=700, ts=82, pi=300, pr=42000,
    tw="Thirty-six-foot Class A motorhome with swirl decals and a satellite dish; the Boomers' rolling meeting hall, where warden rotas are voted on under Robert's-style procedure and the stock body for the GDD's armoured RV.",
    ro="The Boomers / Trailer Park / Cradle Carnage donor", sp="Both · Trailer Park & Boomer blocks", gap="G-14 GDD p20's armoured RV has no stock donor", era="Both", fac="The Boomers / Trailer Park", cert=ROAD,
    k="1990s Class A motorhome", f="cream body with brown and gold swirl stripes and no lettering, flat front with a huge windscreen, roof air-conditioners and a satellite dish, awning rolled up on the side", v="car", cd="road", pl="truck")
row(b="Takayama Motor Corp.", n="Pastel Route Van 'Sold Out'", y=1988, d="1980s Toyota cab-over van (TownAce / HiAce)", c="Heavy / SUV / Utility", dr="RWD", hp=100, mx=100, ts=82, pi=380, pr=0,
    tw="Pastel cab-over van with a fold-out serving hatch that sells the troop's cookies to every gang under the truce. The numbers here are the van as anyone can see it; the stolen drivetrain under the floor (GDD Section 8) is the Era 2 program's to stat. Driven only by the troop's adult leader, with no scout aboard when it races; it cannot be wrecked, only spun out (SB-024), and it is never for sale.",
    ro="Troop 66 cookie van (Era 2 Tier 3 racer, never recruitable)", sp="Both · Citywide cookie stands; Era 2 Tier 3 races", gap="G-14 GDD Section 8 names Troop 66's van; none in v3", era="Both", fac="Troop 66", cert=ROAD,
    k="1980s pastel cab-over van with a serving hatch", f="pastel mint and cream two-tone paint, flat cab-over front, fold-up side serving hatch closed, chrome bumpers, small steel wheels with white caps, no lettering", v="car", cd="road", pl="car")
row(b="Longquan Motor Works", n="Market Three-Wheeler 'Morning Catch'", y=2006, d="Chinese three-wheel cargo trucks (Zongshen / Lifan type)", c="Box Truck", dr="Chain-RWD", hp=18, mx=60, ts=40, pi=180, pr=3800,
    tw="Three-wheeled cargo truck with an open cab and a tipping tray of ice and fish; threads the wet market's alleys where a car cannot turn, and Red Lotus runners hide parcels under the catch.",
    ro="Chinatown wet market / Red Lotus runners", sp="Both · Chinatown wet market & the incline foot (MP-012)", gap="G-14 Chinatown's market has no vehicle", era="Both", fac="Red Lotus Triads / market traders", cert=ROAD,
    k="three-wheel cargo truck", f="pale blue open cab with a single headlight and handlebars, small rear cargo tray with low drop sides, three small wheels, canvas sun roof", v="car", cd="worn", pl="truck")
row(b="Bellwether Rotorcraft", n="Longbody 'Dry Season'", y=2011, d="Bell 407 / Airbus H125 (design label only)", c="Light Helicopter", dr="Single Turboshaft", hp=810, mx=1000, ts=162, pi=660, pr=2900000,
    tw="Dark green single-engine helicopter with long-range tanks and no registration on its boom; the Eclipse's courier that flies under the radar band at night and lands on any flat roof in Latin Town.",
    ro="Cártel del Eclipse narco-helicopter", sp="Both · Latin Town rooftops & Outskirts strips", gap="G-14 GDD names an Eclipse narco-helicopter; none in v3", era="Both", fac="Cártel del Eclipse", cert="R1 (light helicopter)",
    k="single-engine light utility helicopter", f="dark green paint, long cabin with large side windows, extended fuel tank under the belly, high skids, four-blade main rotor, no registration or lettering", v="air", cd="fit", pl="heli")
row(b="Kronos & Soy-Volt", n="Longtail Cargo E-Bike 'Silent Partner'", y=2025, d="Tern / Yuba longtail cargo e-bikes", c="Dirt / Street Bike", dr="Mid-Drive Electric", hp=1, mx=4, ts=28, pi=210, pr=5200,
    tw="Long-tail electric cargo bike with panniers big enough for a battery pack; the Manbun E-Bike Gang rides them in silent swarms, two to a bike, the passenger doing the throwing.",
    ro="Manbun E-Bike Gang swarms", sp="Both · New Downtown & Hype Row bike lanes", gap="G-14 Manbun gang has one mount (MOT-19); swarms need a two-up bike", era="Both", fac="Manbun E-Bike Gang", cert=ROAD,
    k="long-tail electric cargo bicycle", f="matte sage green frame, extended rear rack with large canvas panniers, small front basket, battery on the down tube, kickstand down", v="atv", cd="road", pl="frame")

# ===== G-15 Off-road, snow, swamp =====
row(b="Shinobi & Otani Moto", n="Quad 450 'Mud Tax'", y=2022, d="Yamaha Grizzly / Kawasaki Brute Force ATV", c="Off-Road & Snow", dr="4WD", hp=38, mx=95, ts=62, pi=430, pr=9800,
    tw="Four-wheeler with racks front and back and a winch; the Trailer Park's favourite way out through the Reserve when the road is watched, and the hunting lodge rents them by the day.",
    ro="Trailer Park / hunting lodge", sp="Both · Trailer Park, Reserve trails, high-country lodge", gap="G-15 No ATV for 92 km² of wild land", era="Both", fac="Trailer Park / hunting lodge", cert=ROAD,
    k="four-wheel-drive ATV quad bike", f="olive green plastics, steel racks front and rear, front winch, chunky mud tyres, single headlight in the handlebar pod", v="atv", cd="road", pl="bike")
row(b="Moline Greenfield", n="Ranch Side-by-Side 'Fence Line'", y=2021, d="John Deere Gator / Polaris Ranger UTV (design label only)", c="Off-Road & Snow", dr="4WD", hp=60, mx=160, ts=55, pi=420, pr=19500,
    tw="Two-seat utility vehicle with a tipping cargo bed and a roll cage; ranch hands run fence in them, and it is the one vehicle the fog in the Reserve cannot get lost in, they say.",
    ro="Outskirts ranches / Reserve rangers", sp="Both · Outskirts ranches & Reserve", gap="G-15 No side-by-side UTV", era="Both", fac="Ranchers / Southern Growers", cert=ROAD,
    k="two-seat utility side-by-side vehicle", f="green and yellow paint, roll cage with a canvas top, small tipping cargo bed, knobby tyres, no lettering", v="car", cd="road", pl="car")
row(b="Shinobi & Otani Moto", n="Trail Sled 800 'Powder Day'", y=2020, d="Yamaha / Ski-Doo mountain snowmobile", c="Off-Road & Snow", dr="Track Drive", hp=160, mx=240, ts=95, pi=560, pr=15500,
    tw="Long-track mountain snowmobile; on the day the one snow falls it is the fastest thing on the mountain road, and its tracks show where it went.",
    ro="Mountains in snow / hunting lodge", sp="Both · Hunting lodge & summit lookout (in snow)", gap="G-15 No snow vehicle", era="Both", fac="Mountain hunting lodge", cert=ROAD,
    k="long-track mountain snowmobile", f="black and lime green bodywork, tall windscreen, long rubber track at the rear, two front skis, rear rack, no lettering", v="atv", cd="road", pl="bike")
row(b="Trailer Park Homebuilt", n="Swamp Buggy 'High Water Mark'", y=1990, d="Florida swamp buggy on tractor tyres", c="Oddity", dr="4WD V8", hp=300, mx=600, ts=32, pi=380, pr=9000,
    tw="Plywood deck and lawn chairs bolted two metres up on tractor tyres; drives straight through the bayou and the Reserve swamps where the fan-boat runs aground.",
    ro="Trailer Park swamp runs", sp="Both · Trailer Park creek & Harbor Bayou", gap="G-15 Swamp travel has only the fan-boat (SEA-24)", era="Both", fac="Trailer Park", cert=ROAD,
    k="homebuilt swamp buggy on giant tractor tyres", f="welded steel frame two metres up on four huge tractor tyres, plywood deck with lawn chairs, exposed V8 engine, steering wheel on a pole, hand-painted pink and camo", v="car", cd="worn", pl="hand")
row(b="Dearborn Ironworks", n="Park Warden 4x4 'Lost Signal'", y=2016, d="Ford F-150 / Expedition park ranger 4x4", c="Heavy / SUV / Utility", dr="4WD", hp=365, mx=800, ts=110, pi=520, pr=31000,
    tw="Green-and-white ranger pickup with a canopy, a winch and a paper map in the door; the Reserve's rangers patrol where GPS dies, and they know which switchback hides a body.",
    ro="Reserve rangers", sp="Both · Overgrown Reserve ranger station & lake", gap="G-15 No park service vehicle for the Reserve", era="Both", fac="Reserve rangers", cert=ROAD,
    k="park ranger patrol pickup", f="dark green lower body and white upper with plain stripes and no lettering, cab-high canopy over the bed, front winch and brush guard, roof light bar, off-road tyres", v="car", cd="road", pl="car")
row(b="Timberkat", n="Articulated Tracked Carrier 'Deep Woods'", y=1988, d="Hägglunds Bv206 articulated tracked carrier", c="Off-Road & Snow", dr="Twin-Body Tracked", hp=136, mx=260, ts=32, pi=420, pr=88000,
    tw="Two linked boxy cabins on rubber tracks that swim, climb and cross snow; the hunting lodge uses one to haul trophies down from the high country.",
    ro="Hunting lodge trophy haulage / high country", sp="Both · Mountain hunting lodge & high country (MI-087)", gap="G-15 Nothing hauls trophies out of the 60 km² high country", era="Both", fac="Mountain hunting lodge", cert=WORK,
    k="articulated two-cabin tracked carrier", f="bright orange paint, two boxy fibreglass cabins linked by an articulation joint, rubber tracks under each, small windows, roof rack", v="ind", cd="fit", pl="ind")
row(b="Trailer Park Homebuilt", n="Backyard Gyro 'Lawn Landing'", y=2005, d="Homebuilt Bensen-type gyrocopter", c="Light Prop", dr="Single Two-Stroke Pusher Prop", hp=64, mx=120, ts=75, pi=200, pr=6500,
    tw="Open-seat gyrocopter with a free-spinning rotor and a pusher prop off a snowmobile engine; the Trailer Park Air Force's second aircraft, and it lands on any lawn.",
    ro="Trailer Park Air Force", sp="Both · Makeshift Trailer Park mud strip", gap="G-15 Trailer Park aircraft (AIR-23) has no step up", era="Both", fac="Trailer Park", cert="R1 (light helicopter; flagged: a gyro is rotorcraft)",
    k="homebuilt open-seat gyrocopter", f="open welded tube frame, one bucket seat, two-blade free-spinning rotor above, pusher propeller behind the seat, small tail fin, three small wheels, hand-painted pink and black", v="air", cd="worn", pl="hand")

# ===== G-16 Underground =====
row(b="Peoria Yellow Iron", n="Low-Profile Mine Loader 'Salt Lick'", y=2014, d="Cat R1700 / Sandvik underground LHD (design label only)", c="Earthmover", dr="Articulated 4WD Diesel", hp=300, mx=520, ts=15, pi=380, pr=860000,
    tw="Underground loader barely taller than a man, with the driver sitting sideways beside the bucket; works the salt mine below the industrial corridor and clears a collapsed tunnel in one pass.",
    ro="Salt mine below the industrial corridor", sp="Both · Salt mine (MA-21 underground)", gap="G-16 A 6 km² salt mine (map MI-084) has no vehicles", era="Both", fac="Mine operators", cert=WORK,
    k="low-profile underground mining loader", f="construction yellow paint, very low articulated body, side-facing driver's cab with a steel canopy, large front bucket, lights on every corner, solid tyres", v="ind", cd="fit", pl="ind")
row(b="Herr Knecht Tunnelbau", n="Tunnel Locomotive & Man-Cars 'Schichtwechsel'", y=2002, d="Schöma narrow-gauge tunnel locomotive with personnel cars", c="Rail & Transit", dr="Diesel-Hydraulic Narrow Gauge", hp=200, mx=300, ts=15, pi=260, pr=320000,
    tw="Squat narrow-gauge locomotive pulling low man-cars and spoil wagons; it runs the salt mine's galleries and any smuggling tunnel with track laid, carrying men in and contraband out.",
    ro="Salt mine galleries / Powderkeg smuggling tunnels", sp="Both · Salt mine & Powderkeg Quarter tunnels (underground)", gap="G-16 No underground rail for mine and tunnels", era="Both", fac="Mine operators / Powderkeg tunnel warlord", cert=RAIL,
    k="narrow-gauge tunnel locomotive with personnel cars", f="green and white low locomotive with a cab at one end, two low open man-cars with bench seats and roof canopies, one tipping spoil wagon, small spoked wheels on narrow track", v="rail", cd="fit", pl="rail")

# ===== G-17 Deep sea and private islands =====
row(b="Nereid Submersibles", n="Trench Sphere 'Crush Depth'", y=2024, d="Triton full-ocean-depth submersible (design label only)", c="Submersible", dr="Electric Thrusters", hp=80, mx=140, ts=3, pi=520, pr=14500000,
    tw="Titanium crew sphere inside a white syntactic-foam frame, built for the bottom of the Trench; the only way below the Five Depths' last band, and every hour down costs more than a supercar.",
    ro="Trench access (MI-082 deepest band)", sp="Both · Nereid Station moon pool (MI-108); Era 2 for the abyss", gap="G-17 SEA-23 is a shallow bubble sub; the Trench is over 3,000 m deep", era="Both", fac="Trench explorers", cert="U1 (research sub; flagged: depth tier)",
    k="full-ocean-depth research submersible", f="tall white foam frame, small titanium crew sphere with three tiny viewports, external manipulator arm folded, ring of thrusters, floodlights, orange top", v="sub", cd="fit", pl="sub")
row(b="Nereid Submersibles", n="Lock-Out 6 'Wet Porch'", y=1985, d="Perry PC-series / SDL lock-out submersibles", c="Submersible", dr="Electric Thrusters", hp=40, mx=90, ts=4, pi=380, pr=4100000,
    tw="A yellow mini-sub with a rear diving chamber that floods so a diver in a hard-hat suit can step out on the seabed; the way to work band two's wrecks and cut into a hull at depth.",
    ro="Hard-hat diving band / wreck salvage", sp="Both · Docks salvage yard & Nereid Station", gap="G-17 The originality bible's Davey fix names a mini-sub lock-out chamber; none exists", era="Both", fac="Salvage divers", cert="U1 (research sub)",
    k="lock-out diver submersible", f="bright yellow hull with a domed bow viewport, separate rear diving chamber with a hatch underneath, skids, manipulator arm, thrusters, faded paint", v="sub", cd="worn", pl="sub")
row(b="Nereid Submersibles", n="Tender Sub 'Cocktail Hour'", y=2022, d="U-Boat Worx Super Yacht Sub (design label only)", c="Submersible", dr="Electric Thrusters", hp=60, mx=110, ts=3, pi=420, pr=4200000,
    tw="Three-seat clear-dome yacht sub with leather seats, launched from a superyacht's garage; billionaires take guests to see the wrecks, and once a quarter something heavier than guests rides down.",
    ro="Billionaire yachts / private islands", sp="Both · Billionaire Cliffs boathouses & yacht garages offshore", gap="G-17 Superyachts and private islands have no sub", era="Both", fac="Billionaire Apex Club", cert="U1 (research sub)",
    k="luxury yacht submarine with a clear dome", f="white and gold hull, large clear acrylic passenger dome with cream leather seats, compact thruster pods, small landing skids", v="sub", cd="fit", pl="sub")
row(b="Nereid Submersibles", n="Diver Scooter 'Tow Rope'", y=2019, d="Seabob / SUEX diver propulsion vehicles", c="Submersible", dr="Electric Ducted Prop", hp=3, mx=6, ts=8, pi=240, pr=11500,
    tw="Torpedo-shaped diver scooter with handles and a ducted prop; pulls a diver through the shallow bands three times faster than fins and lights a wreck's interior.",
    ro="Shallow-band diving / wreck runs", sp="Both · Dive shops on Paradise Strip & the Docks", gap="G-17 No diver vehicle for the first two depth bands", era="Both", fac="Divers", cert="None proposed (diver gear; flagged)",
    k="handheld diver propulsion scooter", f="short torpedo-shaped body in teal and black, ducted propeller at the rear, twin grip handles, small headlight in the nose", v="stand", cd="fit", pl="nose")
row(b="Aquamarina Lago", n="Sloop 52 'Crosswind Waiver'", y=2010, d="Swan / Wally 50-ft performance cruising sloop", c="Sailing Yacht", dr="Sail + Auxiliary Diesel", hp=110, mx=150, ts=14, pi=480, pr=3100000,
    tw="Fifty-two-foot sloop with a teak deck and a carbon mast; there is no engine noise under sail, so it reaches an island beach at night without a sound.",
    ro="Marina sailing / silent island landings", sp="Both · Little Italy harbour slips & Paradise Strip marina", gap="G-17/G-18 No sailing boat in a game with a sailing certificate", era="Both", fac="Little Italy harbour / Castellano Commission", cert="S4 (yacht and sportfisher)",
    k="50-ft performance sailing sloop", f="dark navy hull with a teak deck, tall carbon mast with furled sails, low cabin top, steering wheel aft, chrome stanchions", v="boat", cd="fit", pl="boat")

# ===== G-18 Leisure water and the Strip =====
row(b="Gulf Coast Ironhull", n="Night Cruise 70 'Open Bar'", y=1999, d="Double-deck party / dinner cruise boat", c="Workboat", dr="Twin Diesel", hp=900, mx=1200, ts=14, pi=300, pr=850000,
    tw="Two-deck party boat with a dance floor and a top-deck bar; leaves the Pleasure Pier every night and anchors in neutral water past midnight.",
    ro="Paradise Strip party cruises", sp="Both · The Pleasure Pier, Paradise Strip", gap="G-18 No passenger leisure boat", era="Both", fac="Paradise Strip", cert="S3 (workboats)",
    k="double-deck party cruise boat", f="white hull with a purple stripe and no lettering, two enclosed decks with big windows, open top deck with a canopy, string lights, swim platform at the stern", v="boat", cd="fit", pl="boat")
row(b="Kronos & Soy-Volt", n="Electric Pedicab 'By the Minute'", y=2024, d="Electric-assist pedicab", c="Dirt / Street Bike", dr="Hub-Electric Assist", hp=1, mx=3, ts=18, pi=150, pr=3600,
    tw="Three-wheeled pedicab with a canopied bench seat and a speaker; tourists pay by the minute on the Strip, and a rider can hide a passenger behind the rain cover.",
    ro="Paradise Strip tourists", sp="Both · Paradise Strip boulevards & Chinatown gate", gap="G-18 No tourist transport on the Strip", era="Both", fac="Paradise Strip", cert=ROAD,
    k="electric-assist tourist pedicab", f="bicycle front half, two-seat bench at the rear under a striped canopy, neon wheel lights, small speaker under the seat", v="atv", cd="road", pl="frame")
row(b="Dearborn Ironworks", n="Soft-Serve Step Van '64 'Jingle Route'", y=1964, d="1960s Ford / Divco ice-cream step van", c="Box Truck", dr="RWD", hp=150, mx=500, ts=70, pi=300, pr=14000,
    tw="Rounded 1960s ice-cream van with a serving window, a cone on the roof and a music box; its chime warps when the battery runs low. The stock base the Death Race's armoured ice-cream truck is welded from.",
    ro="Ice-cream routes / Death Race donor", sp="Both · Paradise Strip, parks & the Iron Cradle", gap="G-14 GDD p5 and p20 name an ice-cream truck; none in v3", era="Both", fac="Iron Cradle / citywide", cert=WORK,
    k="1960s ice-cream step van", f="cream and pastel pink rounded body, sliding serving window on the side, small fibreglass ice-cream cone on the roof, chrome bumpers, no lettering and no faces", v="car", cd="road", pl="truck")

# ===== G-19 Era 2 exotics =====
row(b="4th Reich Chrononauts", n="Streamliner '38 'Borrowed Time'", y=1938, d="1938 record streamliners (design label; never 'silver arrow')", c="Hypercar", dr="RWD Supercharged V12", hp=736, mx=1100, ts=268, pi=920, pr=0,
    tw="An enclosed 1938 record streamliner in bare polished aluminium that arrived out of time with the Chrononauts; it races on the Strip Straight at night, and the only way to own one is to beat its driver for the slip.",
    ro="Era 2 Tier 2 racer (4th Reich Chrononauts)", sp="Era 2 · Sector 51 Outskirts bell crater; Strip Straight at night", gap="G-19 GDD Section 8's Chrononaut 1938 racer has no row", era="Era 2", fac="4th Reich Chrononauts", cert=ROAD,
    k="enclosed record streamliner", f="bare polished aluminium teardrop body with enclosed wheels, tiny bubble canopy, long smooth tail with a small fin, no paint, no insignia of any kind", v="car", cd="road", pl="car")
