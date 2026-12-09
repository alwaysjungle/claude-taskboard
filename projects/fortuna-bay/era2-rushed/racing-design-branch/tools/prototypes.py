"""Gate 95: the 30 prototype parts (Gate 42.2, D-R141). Writes tools/data/prototypes.csv."""
import csv, os, sys
OUT = os.path.join(sys.argv[1], "prototypes.csv")
# id, name, category (Gates 27-37), source, starts with / holder, quirk
P = [
 # Makers' test programmes (10). Four start on Lab Coat Cabal cars (Gate 80): the Cabal borrowed them first.
 ("PP-01", 'Kagerou "Kagerou-0" twin-turbo kit', "Forced induction", "Test programme: Kagerou Motors", "Kagerou's test bay", "Spools in 0.6 s; the second turbo fails 1 night in 40 instead of 1 in 100"),
 ("PP-02", "Brandvold carbon-ceramic brakes, test set 3", "Brakes", "Test programme: Brandvold", "Brandvold's test bay", "Fade ×0.6 and −6 kg; useless when cold for the first 30 s"),
 ("PP-03", "Hartwig dry-sump V8 bottom end", "Engine internals", "Test programme: Hartwig Motorenwerke", "Lab Coat Cabal (Dr. Vossberg's car)", "Redline +800 rpm; the oil must be changed every 300 km or the engine goes to Rental band"),
 ("PP-04", "Vauclair hybrid boost unit", "Ignition and ECU", "Test programme: Vauclair", "Lab Coat Cabal (a Tier 4 car)", "+120 hp for 8 s, recharged by braking; empty after three long straights in a row"),
 ("PP-05", "Orsolini magnesium wheels, set 0", "Rims", "Test programme: Orsolini", "Lab Coat Cabal (a Tier 3 car)", "−11 kg unsprung; a kerb strike cracks one (a Broken corner) one time in five"),
 ("PP-06", "Sakaki active anti-roll bars", "Suspension", "Test programme: Sakaki Heavy Industries", "Lab Coat Cabal (a Tier 3 car)", "Body roll near zero in sweepers; a hydraulic leak shows as a puddle under the car the night before it fails"),
 ("PP-07", "Mizuchi titanium exhaust, unbaffled", "Exhaust", "Test programme: Mizuchi Works", "Mizuchi's test bay", "+4% power and +16 dB; every patrol within 300 m hears it (Gate 72 notice ×1.5)"),
 ("PP-08", "Varenna paddle gearbox, development unit", "Gearbox", "Test programme: Varenna", "Varenna's test bay", "Shift time ×0.6; refuses a downshift above 7,500 rpm, so late braking costs a gear"),
 ("PP-09", "Union Forge billet crank and rods", "Engine internals", "Test programme: Union Forge", "Union Forge's test bay", "Knock margin +15; adds 9 kg to the nose"),
 ("PP-10", "Tsubame ultralight seat and harness", "Weight", "Test programme: Tsubame Auto", "Tsubame's test bay", "−28 kg; the car fails a road cert while it's fitted (cert gap +1)"),
 # Ishigami works crates (6, Gate 20)
 ("PP-11", 'Ishigami "Kumo" rally gearbox', "Gearbox", "Ishigami crate", "In the crate drops", "Shift time ×0.70; fits only cars with a longitudinal engine"),
 ("PP-12", 'Ishigami "Yuki" gravel dampers', "Suspension", "Ishigami crate", "In the crate drops", "Off-road rating +2 (Gate 32); on smooth tarmac, grip −2%"),
 ("PP-13", 'Ishigami "Raiu" anti-lag kit', "Forced induction", "Ishigami crate", "In the crate drops", "Zero lag on throttle; burns the turbo's life at 3× the normal rate and bangs audibly (+6 dB)"),
 ("PP-14", 'Ishigami "Hayate" centre differential', "Drivetrain", "Ishigami crate", "In the crate drops", "Adjustable split from the cockpit layer (Gate 35); a wrong split for the surface spins the car on exit"),
 ("PP-15", 'Ishigami "Tsurara" water injection', "Cooling and fuel", "Ishigami crate", "In the crate drops", "Knock margin +12; the tank lasts one night and an empty tank is Rental band"),
 ("PP-16", 'Ishigami "Kaminari" ignition', "Ignition and ECU", "Ishigami crate", "In the crate drops", "+6% power above 6,000 rpm; misfires in rain (Gate 62) at −8%"),
 # Bosses' cars (8, Gate 86)
 ("PP-17", 'The "Ferryman\'s" ECU', "Ignition and ECU", "Boss's car", "Enzo Ruggiero, C-252 (named for the old Castellano wheelman who built it)", "+12% power, knock margin +10; locks the boost controller (RI-037) to its own map"),
 ("PP-18", "Plant-pattern armour glass", "Weight", "Boss's car", "Grigori Pasternak, C-460 (the Pakhan's car)", "Contact fear ×0.7 for the driver (the scene knows it); +40 kg"),
 ("PP-19", "Gorge-spec sequential box", "Gearbox", "Boss's car", "Leung Ka-wai, C-459", "Shift time ×0.65; first gear is too tall for a standing drag start"),
 ("PP-20", "The tower's telemetry loom", "Ignition and ECU", "Boss's car", "Rentaro Ishida, C-457", "Shows your own section times live on the dash; the tower reads them too, so your file (83.3) is always current"),
 ("PP-21", "The Undertaker's blower", "Forced induction", "Boss's car", "Andre Whitlock, C-456", "+180 hp; the belt squeals at idle, so every hood read sees it"),
 ("PP-22", "Contract-grade carbon tub", "Weight", "Boss's car", "Valentina Arce, C-216", "−60 kg and toughness +1; a Broken zone on it can only be repaired at the Eclipse's dealer"),
 ("PP-23", "The mountain master's diff", "Drivetrain", "Boss's car", "Masaru Kanzaki, C-442", "Exit traction +6% on the mountain; locks unpredictably above 250 km/h"),
 ("PP-24", "The count's fuel cell", "Cooling and fuel", "Boss's car", "Salvatore Benedetti, C-454", "No fuel starvation in any corner; a sealed unit only the count's mechanic will open"),
 # The Lantern Rooms (3, Gate 21)
 ("PP-25", "Vauclair active-aero wing", "Aero", "Lantern Rooms", "Quarterly major sale", "Downforce in corners with no drag on the straights; needs a second prototype from the Ignition and ECU category (PP-04, PP-16, PP-17 or PP-20) to work"),
 ("PP-26", "1958 works racing drum brakes, restored", "Brakes", "Lantern Rooms", "Quarterly major sale", "Only for cars from before 1966; on those, fade ×0.7 and +10% concours points"),
 ("PP-27", "Dellacqua ground-effect floor", "Aero", "Lantern Rooms", "Quarterly major sale", "Downforce +0.4 ClA with no wing; bottoms out on the far side and the broken roads (Gate 32.2)"),
 # Stolen (3, Gate 42.1): hot permanently; the maker's test driver wants it back
 ("PP-28", "Halvorsen supercharged V8, pre-production", "Engine swap", "Black market (stolen)", "A Quartermaster rumour", "+25% power over the car's best swap; Halvorsen's test driver calls you out for it"),
 ("PP-29", "Komaru rotary apex seals, works spec", "Engine internals", "Black market (stolen)", "A Quartermaster rumour", "Rotary engines only; redline +1,000 rpm and the engine's life halved"),
 ("PP-30", "Hakuba qualifying tyres, unreleased compound", "Tyres", "Black market (stolen)", "A Quartermaster rumour", "Grip +6% for 20 km, then falls below Street tier; Hakuba's rep follows the car"),
]
with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["id", "name", "category", "source", "starts_with", "quirk"]); w.writerows(P)
print(len(P), "prototypes;", {s: sum(p[3].startswith(s) for p in P) for s in ("Test", "Ishigami", "Boss", "Lantern", "Black")})
