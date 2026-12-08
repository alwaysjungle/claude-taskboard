"""Gate 76: faction ride pools and the rival allocation check.
Run: python3 -I rivals.py        (prints pools by class and the feasibility check)
The ref column is a team-only design reference; it never reaches the game."""
import csv, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ceilings import ceiling, cls
base = os.path.join(HERE, "..")
R = list(csv.DictReader(open(os.path.join(base, "roster_cars.csv"))))
IT = "Ferrari Lamborghini Maserati Alfa Pagani Lancia Fiat De Abarth".split()
DE = "Porsche Mercedes-Benz Mercedes-AMG BMW Audi Volkswagen Opel".split()
JP = "Toyota Nissan Honda Mazda Mitsubishi Subaru Suzuki Daihatsu Lexus Datsun Isuzu Infiniti Mitsuoka Mazdaspeed3 Mazda6 Spoon RE Mine's Acura Autozam".split()
US = "Ford Chevrolet Dodge Cadillac Pontiac Plymouth AMC Shelby Jeep Buick GMC Chrysler Lincoln Oldsmobile Mercury Hennessey Studebaker Tesla Lucid RAM Hummer Saleen SSC Vector Mosler Panoz Rossion Hudson Hurst/Olds".split()
UK = "Aston McLaren Lotus Mini Jaguar Land Range Ariel Morgan Radical Bentley Rolls-Royce TVR Caterham Noble".split()
def country(r):
    w = re.split(r"[ (]", r["ref"])[0]
    for k, L in (("IT", IT), ("DE", DE), ("JP", JP), ("US", US), ("UK", UK)):
        if w in L: return k
    return "OTHER"
TOP = lambda r: r["body"] in ("truck", "van", "kei_truck")
OPEN = re.compile(r"Spider|Spyder|Roadster|Cabrio|Convertible|MX-5|Miata|Boxster|SLK|Z4|S2000|Barchetta|Elise|Exige|Atom|Seven|Speedster|Targa", re.I)
EV = re.compile(r"electric|hybrid|EV", re.I)
# faction: (filter, tiers it races at)
F = {
 "Castellano":   (lambda r: country(r) == "IT" or (r["body"] == "gt" and country(r) in ("IT", "UK")), (3, 4, 5)),
 "Volkov":       (lambda r: country(r) == "DE" and r["body"] in ("sedan", "wagon", "gt", "truck", "coupe"), (3, 4, 5)),
 "Red Lotus":    (lambda r: (country(r) in ("JP", "OTHER") and r["body"] in ("sedan", "gt", "coupe")) or r["maker"] == "M-49", (3, 4, 5)),
 "Kuro-Kai":     (lambda r: country(r) == "JP" and r["body"] in ("coupe", "hatch", "kei", "exotic", "hyper"), (3, 4, 5)),
 "Sovereign":    (lambda r: country(r) == "US" and r["body"] in ("muscle", "sedan", "coupe", "gt", "exotic"), (3, 4, 5)),
 "Eclipse":      (lambda r: r["body"] in ("hyper", "exotic") or (r["body"] == "truck" and int(r["price"] or 0) >= 60000), (3, 4, 5)),
 "G-Mafia":      (lambda r: country(r) in ("IT", "DE", "UK", "OTHER") and int(r["year"]) < 1995 and r["body"] in ("gt", "coupe", "exotic", "sedan"), (3, 4)),
 "Deadstock":    (lambda r: r["source_gate"] in ("18", "19", "20") or "limited" in r["note"].lower(), (3, 4)),
 "Chosen Ones":  (lambda r: r["body"] in ("sedan", "gt") and int(r["price"] or 0) >= 40000, (3, 4)),
 "Lab Coat":     (lambda r: bool(EV.search(r["engine"])) or r["maker"] in ("M-31", "M-55", "M-59"), (3, 4)),
 "Black Cats":   (lambda r: country(r) == "US" and 1965 <= int(r["year"]) <= 1979, (3, 4)),
 "Men In Suits": (lambda r: r["body"] == "sedan" and country(r) in ("US", "DE"), (3, 4)),
 "Chrononauts":  (lambda r: int(r["year"]) < 1966 and country(r) != "US", (3, 4)),
 "White Hoods":  (lambda r: TOP(r) and country(r) == "US", (3, 4)),
 "Cave Emirate": (lambda r: TOP(r) or r["body"] == "wagon", (3, 4)),
 "2F2F":         (lambda r: country(r) == "JP" and r["body"] in ("coupe", "hatch", "sedan") and 1985 <= int(r["year"]) <= 2012, (1, 2, 3)),
 "Blown-V8":     (lambda r: r["body"] == "muscle" or (country(r) == "US" and r["body"] == "coupe"), (1, 2, 3)),
 "Drift Kings":  (lambda r: r["layout"] in ("FR", "RR", "MR") and r["body"] in ("coupe", "sedan", "hatch"), (1, 2, 3)),
 "Baja":         (lambda r: TOP(r) and r["body"] != "van", (1, 2, 3)),
 "Purse-Head":   (lambda r: r["body"] in ("van", "wagon"), (1, 2)),
 "Las Toxicas":  (lambda r: bool(OPEN.search(r["ref"])) or bool(OPEN.search(r["model"])), (1, 2)),
 "Rugpull":      (lambda r: r["body"] in ("gt", "exotic", "coupe") and int(r["year"]) >= 2005 and country(r) != "JP", (1, 2)),
 "Alpha Swole":  (lambda r: TOP(r) and r["body"] != "van", (1, 2)),
 "Iron Hogs":    (lambda r: r["body"] in ("truck", "kei_truck"), (1, 2)),
 "Trailer Park": (lambda r: r["body"] in ("truck", "kei_truck", "van") and int(r["year"]) < 2005, (1, 2)),
 "Iron Cradle":  (lambda r: int(r["year"]) < 1975, (1, 2)),
 "Copper Tweak": (lambda r: r["body"] in ("hatch", "kei", "sedan") and r["class"] in ("D", "C"), (1, 2)),
 "LARPers":      (lambda r: r["body"] in ("wagon", "van", "sedan") and int(r["year"]) < 1995, (1, 2)),
}
TIER_CLASSES = {1: "DC", 2: "CB", 3: "BA", 4: "AS", 5: "SX"}
ORDER = "DCBASXL"
def fits(r, t):
    """A car can be a rival's ride at tier t if it isn't too fast stock and can be built up into the tier's classes (Gate 44 ceiling)."""
    lo, hi = ORDER.index(TIER_CLASSES[t][0]), ORDER.index(TIER_CLASSES[t][1])
    return ORDER.index(r["class"]) <= hi and ORDER.index(cls(ceiling(r))) >= lo
def pools():
    out = {}
    for f, (fn, tiers) in F.items():
        P = [r for r in R if fn(r)]
        out[f] = {t: [r for r in P if fits(r, t)] for t in tiers}
    return out
if __name__ == "__main__":
    P = pools(); thin = []
    print("faction | cars per tier (classes: T1 DC, T2 CB, T3 BA, T4 AS, T5 SX)")
    for f, d in P.items():
        row = ", ".join(f"T{t}:{len(v)}" for t, v in d.items())
        print(f"{f:13} | {row}")
        thin += [(f, t, len(v)) for t, v in d.items() if len(v) < 4]
    print("thin pools (<4 cars):", thin or "none")
