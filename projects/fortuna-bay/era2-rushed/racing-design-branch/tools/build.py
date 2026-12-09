"""Gate 26 parts model: apply parts to a stock car and recompute physics (SC-1).
Usage: python3 -I build.py   (prints the reference build self-test)
A part is a dict: id, cat, tier, w (price weight), kg, fx = list of (key, op, value).
Keys are carcalc inputs: hp, nm, redline, kg, front, tw, mu, q, cda, cla, cog, yaw, shift,
brakef, flat, loss, zone, limit, gears, hadj. ops: mul, add, set, del.
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carcalc import derived, BODY

TIERS = ["Street", "Sport", "Race", "Pro", "Prototype"]
P_TIER = {"Street": 1000, "Sport": 6000, "Race": 20000, "Pro": 70000, "Prototype": 280000}
K_CLASS = {"D": 0.7, "C": 0.9, "B": 1.1, "A": 1.4, "S": 1.8, "X": 2.4, "L": 3.2}
INSTALL = 0.15   # store bay labour, share of part price (self-install: 0)
CERT = {"Street": "road", "Sport": "road", "Race": "endorsement", "Pro": "never", "Prototype": "never"}
TOOLS = {"Street": "Basic", "Sport": "Basic", "Race": "Full", "Pro": "Pro", "Prototype": "Pro"}
RISK = {"Street": 1.0, "Sport": 1.0, "Race": 1.2, "Pro": 1.5, "Prototype": 2.5}   # Gate 43 failure multiplier
COND = {"Mint": 1.0, "Good": 1.0, "Worn": 0.97, "Tired": 0.92, "Scrap": 0.85}     # share of the part's effect kept

def body_base(car, key):
    b = dict(BODY[car["body"]])
    if car.get("year", 2000) < 1975: b["cda"] *= 1.18
    return b[key]

def apply(car, parts, cond="Mint"):
    c = dict(car); notes = []
    for p in parts:
        keep = COND[p.get("cond", cond)]
        c["kg"] = c["kg"] + p.get("kg", 0)
        for key, op, val in p["fx"]:
            cur = c.get(key)
            if cur is None and key in ("cda", "cla", "cog", "yaw", "shift", "track"): cur = body_base(c, key)
            if cur is None and key == "zone": cur = BODY[c["body"]]["zhp"]
            if cur is None: cur = {"brakef": 1.0, "flat": 0.80, "hadj": 0.0, "q": 5, "tracf": 1.0}.get(key, 0)
            if op == "mul": c[key] = cur * (1 + (val - 1) * keep)
            elif op == "add": c[key] = cur + val * keep
            elif op == "set": c[key] = val
            elif op == "del": c.pop(key, None)
        notes.append(f'{p["tier"]} {p["name"]}')
    c["hp"] = round(c["hp"]); c["kg"] = round(c["kg"])
    return c, notes

def price(part, stock_class):
    if part.get("compound"): return tyre_price(part["compound"], stock_class)
    return round(P_TIER[part["tier"]] * part["w"] * K_CLASS[stock_class], -1)

# Reference SKUs used by the Gate 26 worked build (full SKU tables: Gates 27 to 38)
REF = [
    dict(id="FI-T2-I4NA", name="turbo kit (0.8 bar, NA four)", cat="Forced induction", tier="Sport", w=1.6, kg=30,
         fx=[("hp", "mul", 1.66), ("nm", "mul", 1.85), ("flat", "set", 0.72)]),
    dict(id="FU-T2", name="fuel system (pump, injectors)", cat="Fuel", tier="Sport", w=0.6, kg=2, fx=[]),
    dict(id="SU-T2", name="coilovers", cat="Springs and dampers", tier="Sport", w=1.0, kg=-4,
         fx=[("cog", "add", -0.02), ("yaw", "mul", 0.97)]),
    dict(id="DF-T2", name="2-way LSD", cat="Differential", tier="Sport", w=0.6, kg=1, fx=[("tracf", "mul", 1.05), ("hadj", "add", 0.2)]),   # Gate 45: Gate 31 values (L-63)
    dict(id="TY-T3", name="semi-slick tyres 225/45", cat="Tyres", tier="Race", w=0.3, kg=4,
         fx=[("tw", "set", 225), ("mu", "set", 1.18)], compound="Semi-slick"),   # Gate 45: priced by Gate 36 (L-68)
    dict(id="RM-T2", name="light rims 16 in", cat="Rims", tier="Sport", w=0.5, kg=-12, fx=[]),
    dict(id="AE-T2", name="lip and rear wing", cat="Aero", tier="Sport", w=0.8, kg=8,
         fx=[("cla", "add", -0.50), ("cda", "add", 0.02)]),
]

def ref_table():
    here = os.path.dirname(os.path.abspath(__file__))
    R = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    r = R["C-019"]
    car = dict(body=r["body"], layout=r["layout"], year=int(r["year"]), hp=int(r["hp"]), nm=int(r["nm"]),
               kg=int(r["kg"]), front=int(r["front"]), tw=int(r["tyre_mm"]), mu=float(r["mu"]), q=int(r["q"]))
    s = derived(car)
    print("| Step | hp | kg | Top km/h | 0-100 s | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Part price (C car) |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    fmt = lambda name, c, d, pr: print(f'| {name} | {c["hp"]} | {c["kg"]} | {d["top"]} | {d["t100"]} | {d["latg"]} | {d["brake"]:.0f} | {"/".join(map(str, d["bars"]))} | {d["si"]} | {d["cls"]} | {pr} |')
    fmt("Stock Kaname", car, s, "—")
    total = 0; fitted = []
    for p in REF:
        fitted.append(p); c, _ = apply(car, fitted); d = derived(c)
        pr = price(p, s["cls"]); total += pr
        fmt(f'+ {p["tier"]} {p["name"]}', c, d, f"${pr:,.0f}")
    print(f"\nParts ${total:,.0f}; with store-bay fitting (+15%) ${total*(1+INSTALL):,.0f}.")
    c, _ = apply(car, fitted, cond="Worn"); d = derived(c)
    print(f"Same build with every part Worn (used market): SI {d['si']} {d['cls']}, hp {c['hp']}.")

# ---------------- Gate 27: internals, intake, exhaust, cooling ----------------
def family(engine):
    e = engine.lower()
    if "electric" in e: return "electric"
    if "diesel" in e: return "diesel"
    if "drum" in e: return "rotary"
    if "boxer" in e and ("6" in e.split("boxer")[0][-4:] or "flat-six" in e): return "flat-six"
    if "flat-six" in e or "flat-6" in e: return "flat-six"
    forced = "turbo" in e or "supercharged" in e
    if "v12" in e or "v10" in e: return "v10-v12-" + ("forced" if forced else "na")
    if "v8" in e: return "v8-" + ("forced" if forced else "na")
    return ("forced" if forced else "na") + "-small"

# family multipliers on the part's gain: (intake, exhaust)
FAM_GAIN = {"na-small": (1.0, 1.0), "forced-small": (0.8, 1.5), "rotary": (1.2, 1.2), "flat-six": (1.0, 1.0),
            "v8-na": (0.9, 0.9), "v8-forced": (0.8, 1.3), "v10-v12-na": (1.0, 1.0), "v10-v12-forced": (0.8, 1.3),
            "diesel": (0.6, 0.6), "electric": (0.0, 0.0)}
INTAKE = [1.02, 1.04, 1.06, 1.08, 1.10]
EXHAUST = [1.02, 1.04, 1.06, 1.08, 1.10]; EXH_KG = [-2, -5, -8, -12, -15]; EXH_DB = [3, 6, 10, 14, 18]
INT_HP = [1.00, 1.02, 1.04, 1.06, 1.08]; INT_RPM = [0, 300, 600, 1000, 1500]; INT_STR = [1.15, 1.35, 1.70, 2.20, 3.00]
INT_FLAT = [0, 0, -0.02, -0.04, -0.06]
COOL = [1.10, 1.25, 1.45, 1.70, 2.00]

def gate27_parts(engine, tier_idx):
    fam = family(engine); gi, ge = FAM_GAIN[fam]; t = TIERS[tier_idx]
    g = lambda m, k: 1 + (m - 1) * k
    return [
        dict(id=f"IN-T{tier_idx+1}", name="intake", cat="Intake", tier=t, w=0.3, kg=0, fx=[("hp", "mul", g(INTAKE[tier_idx], gi))]),
        dict(id=f"EX-T{tier_idx+1}", name="exhaust", cat="Exhaust", tier=t, w=0.5, kg=EXH_KG[tier_idx],
             fx=[("hp", "mul", g(EXHAUST[tier_idx], ge))], db=EXH_DB[tier_idx]),
        dict(id=f"EN-T{tier_idx+1}", name="internals", cat="Engine internals", tier=t, w=1.2, kg=0,
             fx=[("hp", "mul", INT_HP[tier_idx]), ("redline", "add", INT_RPM[tier_idx]), ("flat", "add", INT_FLAT[tier_idx])],
             strength=INT_STR[tier_idx]),
        dict(id=f"CO-T{tier_idx+1}", name="cooling", cat="Cooling", tier=t, w=0.4, kg=3 + tier_idx, fx=[], cool=COOL[tier_idx]),
    ]

_EXTRAS = None
def _extras():
    global _EXTRAS
    if _EXTRAS is None:
        import importlib.util, glob
        _EXTRAS = {}
        here = os.path.dirname(os.path.abspath(__file__))
        for f in sorted(glob.glob(os.path.join(here, "data", "g*.py"))):
            spec = importlib.util.spec_from_file_location("d", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            for raw in m.CARS:
                ex = raw[18] if len(raw) > 18 else {}
                _EXTRAS[raw[0]] = {k: v for k, v in ex.items() if k not in ("collect", "found")}
    return _EXTRAS

def car_from_row(r):
    c = _car_from_row(r); c.update(_extras().get(r["id"], {})); return c

def _car_from_row(r):
    return dict(body=r["body"], layout=r["layout"], year=int(r["year"]), hp=int(r["hp"]), nm=int(r["nm"]),
                redline=int(r["redline"]), kg=int(r["kg"]), front=int(r["front"]), tw=int(r["tyre_mm"]),
                mu=float(r["mu"]), q=int(r["q"]), engine=r["engine"])

def gate27_table(ids=("C-019", "C-013", "C-141", "C-036")):
    here = os.path.dirname(os.path.abspath(__file__))
    R = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    print("| Car | Family | Tier (intake + exhaust + internals) | hp | Top km/h | 0-100 s | SI | Parts cost (store fitted) |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for cid in ids:
        r = R[cid]; car = car_from_row(r); s = derived(car)
        print(f'| {cid} {r["model"]} | {family(r["engine"])} | Stock | {car["hp"]} | {s["top"]} | {s["t100"]} | {s["si"]} | — |')
        for ti in (0, 1, 2):
            ps = gate27_parts(r["engine"], ti)[:3]
            c, _ = apply(car, ps); d = derived(c)
            cost = sum(price(p, s["cls"]) for p in ps) * (1 + INSTALL)
            print(f'| | | {TIERS[ti]} | {c["hp"]} | {d["top"]} | {d["t100"]} | {d["si"]} | ${cost:,.0f} |')

# ---------------- Gate 28: forced induction and intercooling ----------------
KIT_BAR = [0.4, 0.8, 1.2, 1.6, 2.0]
KIT_HP = [1.30, 1.66, 2.00, 2.40, 2.90]           # NA engine + turbo kit
KIT_NM = [1.45, 1.85, 2.25, 2.70, 3.20]
UPG_HP = [1.10, 1.20, 1.35, 1.55, 1.80]           # factory-forced engine, bigger turbo/blower
SPOOL = [0.45, 0.60, 0.75, 0.95, 1.10]             # s; Lag trait above 0.7 s
IC_KEEP = [0.94, 0.96, 0.98, 0.99, 1.00]           # share of boosted power kept after 10 s of heat soak (none fitted: 0.92)

def gate28_parts(engine, tier_idx, kind="turbo"):
    fam = family(engine); t = TIERS[tier_idx]; na = "na" in fam or fam in ("rotary", "flat-six") and "turbo" not in engine.lower()
    if fam == "electric": return []
    if na:
        hp, nm = KIT_HP[tier_idx], KIT_NM[tier_idx]
        if kind == "super": hp, nm = 1 + (hp - 1) * 0.9, 1 + (nm - 1) * 0.95
        if fam == "diesel": hp, nm = 1 + (hp - 1) * 1.3, 1 + (nm - 1) * 1.3
        if fam == "v8-na": hp, nm = 1 + (hp - 1) * 0.8, 1 + (nm - 1) * 0.6   # big displacement: less from boost, torque already high
        fx = [("hp", "mul", hp), ("nm", "mul", nm), ("flat", "set", 0.86 if kind == "super" else 0.74 - 0.02 * tier_idx)]
        name = f"{'supercharger' if kind == 'super' else 'turbo'} kit ({KIT_BAR[tier_idx]} bar)"
        w, kg = (1.8 if kind == "super" else 1.6), (25 if kind == "super" else 22) + 4 * tier_idx
    else:
        u = UPG_HP[tier_idx]
        fx = [("hp", "mul", u), ("nm", "mul", 1 + (u - 1) * 1.05), ("flat", "add", -0.01 * tier_idx)]
        name, w, kg = "turbo upgrade", 1.2, 3 + 2 * tier_idx
    return [dict(id=f"FI-T{tier_idx+1}", name=name, cat="Forced induction", tier=t, w=w, kg=kg, fx=fx,
                 spool=None if kind == "super" else SPOOL[tier_idx]),
            dict(id=f"IC-T{tier_idx+1}", name="front-mount intercooler", cat="Intercooling", tier=t, w=0.4, kg=6 + tier_idx,
                 fx=[], keep=IC_KEEP[tier_idx])]

def gate28_table():
    here = os.path.dirname(os.path.abspath(__file__))
    R = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    print("| Car | Build | hp | Nm | Top km/h | 0-100 s | Lat g | SI | Class | Cost (store fitted) |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    rows = [("C-019", "turbo", (0, 1, 2)), ("C-019", "super", (1,)), ("C-013", "turbo", (0, 1, 2, 3)), ("C-141", "super", (1, 2))]
    seen = set()
    for cid, kind, tiers in rows:
        r = R[cid]; car = car_from_row(r); s = derived(car)
        if cid not in seen:
            print(f'| {cid} {r["model"]} | Stock | {car["hp"]} | {car["nm"]} | {s["top"]} | {s["t100"]} | {s["latg"]} | {s["si"]} | {s["cls"]} | — |'); seen.add(cid)
        for ti in tiers:
            ps = gate28_parts(r["engine"], ti, kind)
            c, _ = apply(car, ps); d = derived(c)
            cost = sum(price(p, s["cls"]) for p in ps) * (1 + INSTALL)
            print(f'| | {TIERS[ti]} {ps[0]["name"]} + intercooler | {c["hp"]} | {round(c["nm"])} | {d["top"]} | {d["t100"]} | {d["latg"]} | {d["si"]} | {d["cls"]} | ${cost:,.0f} |')

# ---------------- Gate 29: knock margin, fuel, nitrous ----------------
KM_STOCK = {"na-small": 71, "forced-small": 50, "rotary": 55, "flat-six": 70, "v8-na": 72, "v8-forced": 52,
            "v10-v12-na": 70, "v10-v12-forced": 50, "diesel": 85, "electric": 100}
FUEL_SYS_KM = [8, 15, 22, 28, 35]; FUEL_SYS_FLOW = [0.6, 1.0, 1.5, 2.0, 2.6]   # bar it can feed
FUEL_KM = {"91": 0, "98": 10, "102": 20, "E-blend": 30, "Methanol": 40}
IC_KM = [3, 5, 8, 10, 12]

def knock_margin(engine, added_bar, fuel_sys=None, ic=None, fuel="91", timing=0):
    fam = family(engine); km = KM_STOCK[fam] - 60 * added_bar - timing + FUEL_KM[fuel]
    if added_bar > 0 and ic is None: km -= 5
    if ic is not None: km += IC_KM[ic]
    if fuel_sys is not None:
        km += FUEL_SYS_KM[fuel_sys]
        if added_bar > FUEL_SYS_FLOW[fuel_sys]: km -= 30
    elif added_bar > 0.3: km -= 0     # stock pump: already counted in the margin drop
    return round(km)

# ---------------- Gate 30: swaps ----------------
ENGINE_KG = {"kei": 70, "na-small": 140, "forced-small": 155, "rotary": 100, "flat-six": 180, "v8-na": 250,
             "v8-forced": 275, "v10-v12-na": 270, "v10-v12-forced": 300, "diesel": 220, "electric": 90}
def engine_kg(engine, hp):
    fam = family(engine)
    if "0.66" in engine or "660" in engine or hp <= 70: return ENGINE_KG["kei"]
    if fam in ("na-small", "forced-small") and ("i6" in engine.lower() or "v6" in engine.lower()):
        return ENGINE_KG[fam] + 50
    return ENGINE_KG[fam]

def swap(car, donor):
    """Donor is a roster row; its engine goes into car. Engine-forward layouts shift balance."""
    c = dict(car)
    dk = engine_kg(donor["engine"], int(donor["hp"])) - engine_kg(car["engine"], car["hp"])
    c.update(hp=int(donor["hp"]), nm=int(donor["nm"]), redline=int(donor["redline"]), engine=donor["engine"])
    c["kg"] = car["kg"] + dk + 15      # + mounts, wiring, cooling
    if car["layout"] in ("FR", "FF", "AWD"):
        c["front"] = round((car["kg"] * car["front"] / 100 + dk * 0.95) / c["kg"] * 100)
    elif car["layout"] in ("MR", "RR"):
        c["front"] = round((car["kg"] * car["front"] / 100 + dk * 0.05) / c["kg"] * 100)
    return c

# ---------------- Gate 31: drivetrain ----------------
CL_CAP = [1.3, 1.6, 2.0, 2.6, 3.2]; CL_SHIFT = [1.0, 0.95, 0.9, 0.85, 0.8]
GB_SHIFT = [0.9, 0.85, 0.5, 0.35, 0.2]; GB_FLAT = [0.0, 0.03, 0.04, 0.045, 0.05]; GB_CAP = [1.2, 1.5, 2.0, 2.6, 3.2]
DF_TRAC = [1.03, 1.05, 1.07, 1.08, 1.10]; DF_H = [0.1, 0.2, 0.3, 0.35, 0.5]
DF_NAME = ["1-way LSD", "2-way LSD", "adjustable 1.5-way LSD", "clutch-pack and Torsen LSD", "active differential"]
GB_NAME = ["short shifter", "close-ratio gearbox", "sequential gearbox", "dog-box sequential", "paddle dual-clutch"]

def gate31_parts(car, ti):
    t = TIERS[ti]; base_shift = BODY[car["body"]]["shift"]
    return [
        dict(id=f"CL-T{ti+1}", name="clutch and flywheel", cat="Clutch and flywheel", tier=t, w=0.5, kg=-1 - ti,
             fx=[("shift", "set", base_shift * CL_SHIFT[ti])], cap=CL_CAP[ti]),
        dict(id=f"GB-T{ti+1}", name=GB_NAME[ti], cat="Gearbox", tier=t, w=0.4 if ti == 0 else 1.0, kg=0 if ti < 2 else 4,
             fx=[("shift", "mul", GB_SHIFT[ti]), ("flat", "add", GB_FLAT[ti])], cap=GB_CAP[ti]),
        dict(id=f"DF-T{ti+1}", name=DF_NAME[ti], cat="Differential", tier=t, w=0.6, kg=1,
             fx=[("tracf", "mul", DF_TRAC[ti]), ("hadj", "add", DF_H[ti])]),
    ]

def awd_conversion(car):
    return dict(id="DC-AWD", name="AWD conversion", cat="Drivetrain conversion", tier="Pro", w=1.2, kg=70,
                fx=[("layout", "set", "AWD"), ("front", "add", 2)])

# ---------------- Gate 32: suspension; Gate 33: brakes ----------------
SP_COG = [-0.01, -0.02, -0.03, -0.04, -0.05]; SP_YAW = [0.99, 0.97, 0.95, 0.93, 0.91]
AR_H = [0.1, 0.2, 0.3, 0.35, 0.4]; AR_YAW = [1.0, 0.99, 0.98, 0.97, 0.96]
BR_F = [0.97, 0.94, 0.91, 0.88, 0.85]; BR_KG = [0, -2, -4, -6, -8]; BR_FADE = [1.3, 2.0, 3.0, 4.5, 6.0]
OFFROAD = {"truck": 7, "van": 4, "kei_truck": 5, "wagon": 3, "sedan": 2, "hatch": 2, "kei": 2, "coupe": 1,
           "muscle": 2, "gt": 1, "exotic": 0, "hyper": 0}

def gate32_parts(car, ti, lift=False):
    t = TIERS[ti]
    if lift:   # truck and van lift kits: off-road up, on-road handling down
        return [dict(id=f"SU-L{ti+1}", name="long-travel lift kit", cat="Springs and dampers", tier=t, w=1.0, kg=20 + 5 * ti,
                     fx=[("cog", "add", 0.02 + 0.01 * ti)], offroad=2 + ti)]
    return [dict(id=f"SU-T{ti+1}", name="coilovers", cat="Springs and dampers", tier=t, w=1.0, kg=-2 - ti,
                 fx=[("cog", "add", SP_COG[ti]), ("yaw", "mul", SP_YAW[ti])], offroad=-(1 + ti // 2)),
            dict(id=f"AR-T{ti+1}", name="anti-roll bars and bushings", cat="Anti-roll bars and bushings", tier=t, w=0.4, kg=2,
                 fx=[("hadj", "add", AR_H[ti]), ("yaw", "mul", AR_YAW[ti])])]

def gate33_parts(car, ti):
    return [dict(id=f"BR-T{ti+1}", name="brakes", cat="Brakes", tier=TIERS[ti], w=0.7, kg=BR_KG[ti],
                 fx=[("brakef", "mul", BR_F[ti])], fade=BR_FADE[ti])]


# ---------------- Gate 34: weight, chassis, aero ----------------
WR_PCT = [-0.02, -0.04, -0.07, -0.10, -0.14]; WR_ZONE = [1.0, 0.95, 0.90, 0.85, 0.80]
WR_W = [0.2, 0.3, 0.5, 0.8, 1.2]; WR_YAW = [0.99, 0.98, 0.96, 0.94, 0.92]
CG_ZONE = [1.05, 1.10, 1.20, 1.30, 1.40]; CG_YAW = [0.99, 0.98, 0.97, 0.96, 0.95]; CG_KG = [5, 10, 25, 35, 40]
AE_CLA = [-0.15, -0.30, -0.50, -0.80, -1.20]; AE_CDA = [0.01, 0.02, 0.03, 0.05, 0.08]; AE_KG = [3, 6, 8, 10, 12]

def gate34_parts(car, ti):
    t = TIERS[ti]
    return [
        dict(id=f"WR-T{ti+1}", name="weight reduction", cat="Weight reduction", tier=t, w=WR_W[ti],
             kg=round(car["kg"] * WR_PCT[ti]), fx=[("zone", "mul", WR_ZONE[ti]), ("yaw", "mul", WR_YAW[ti])]),
        dict(id=f"CG-T{ti+1}", name="bracing" if ti < 2 else "roll cage", cat="Chassis bracing and cage", tier=t, w=0.5,
             kg=CG_KG[ti], fx=[("zone", "mul", CG_ZONE[ti]), ("yaw", "mul", CG_YAW[ti])]),
        dict(id=f"AE-T{ti+1}", name="aero package", cat="Aero", tier=t, w=0.8, kg=AE_KG[ti],
             fx=[("cla", "add", AE_CLA[ti]), ("cda", "add", AE_CDA[ti])]),
    ]

# ---------------- Gate 35: electronics ----------------
ECU_HP = [1.02, 1.04, 1.06, 1.08, 1.10]; ECU_TIMING = [2, 4, 6, 8, 10]
KEI_DERESTRICT = [1.25, 1.40, 1.55, 1.70, 1.85]   # kei turbos sold at the 64 hp agreement
def gate35_parts(car, ti):
    fam = family(car["engine"]); t = TIERS[ti]
    if car["hp"] <= 64 and "turbo" in car["engine"].lower():
        gain = KEI_DERESTRICT[ti]
    elif fam == "electric":
        gain = [1.05, 1.10, 1.15, 1.20, 1.25][ti]
    else:
        gain = 1 + (ECU_HP[ti] - 1) * (1.5 if "forced" in fam else 1.0)
    fx = [("hp", "mul", gain), ("limit", "del", None)]
    if ti >= 2: fx.append(("shift", "mul", 0.85))
    return [dict(id=f"EC-T{ti+1}", name="ECU", cat="Ignition and ECU", tier=t, w=0.5, kg=0, fx=fx,
                 timing=ECU_TIMING[ti] if fam != "electric" else 0)]

# ---------------- Gate 36: tyres ----------------
# compound: (mu dry, wet factor, nights per set, price multiplier, off-road bonus, cert)
COMPOUNDS = {
    "Economy":     (0.85, 0.70, 12, 0.6, 0, "road"),
    "Sport":       (1.00, 0.72, 8, 1.0, 0, "road"),
    "Performance": (1.08, 0.68, 6, 1.4, 0, "road"),
    "Semi-slick":  (1.18, 0.55, 3, 2.0, -1, "endorsement"),
    "Slick":       (1.30, 0.35, 1, 2.6, -2, "track only"),
    "Rain":        (0.98, 0.92, 6, 1.1, 0, "road"),
    "All-terrain": (0.86, 0.78, 10, 1.0, 2, "road"),
    "Drag radial": (0.95, 0.40, 4, 1.8, -1, "endorsement"),
}
TYRE_BASE = {"D": 400, "C": 1200, "B": 2000, "A": 3500, "S": 6000, "X": 10000, "L": 14000}
def tyre_part(compound, width=None):
    mu, wet, nights, pm, off, cert = COMPOUNDS[compound]
    fx = [("mu", "set", mu)]
    if width: fx.append(("tw", "set", width))
    if compound == "Drag radial": fx = [("mu", "set", 0.95), ("tracf", "mul", 1.25)] + ([("tw", "set", width)] if width else [])
    return dict(id="TY-" + compound[:3].upper(), name=f"{compound} tyres", cat="Tyres", tier="Sport", w=0, kg=0, fx=fx,
                wet=wet, nights=nights, pm=pm, offroad=off, cert=cert)
def tyre_price(compound, stock_class):
    return TYRE_BASE[stock_class] * COMPOUNDS[compound][3]

# ---------------- Gate 39: parts brands ----------------
# A brand never moves a part across a tier: its main-number tweak is at most 0.4 of the step to the next tier.
# brand: (origin, categories, price x, failure x, main step share, side effects dict, sponsors?)
# side keys: kg (x), spool (s add), flat (add), db (add), fade (x), nights (x), wet (add)
BRANDS = {
 "Hibana Turbo Works":    ("JP", ["Forced induction", "Intercooling"], 1.05, 0.95, 0.0, {"spool": -0.10, "flat": +0.02}, True),
 "Shiokaze":              ("JP", ["Intake", "Exhaust"], 0.95, 1.0, 0.0, {"kg": 0.8, "db": -2}, True),
 "Tamagawa Clutch":       ("JP", ["Clutch and flywheel"], 1.00, 0.85, 0.0, {}, True),
 "Mukade Suspension":     ("JP", ["Springs and dampers", "Anti-roll bars and bushings"], 1.10, 1.0, +0.3, {"ride": -1}, True),
 "Nanairo Exhaust":       ("JP", ["Exhaust"], 1.10, 1.0, +0.2, {"db": +3}, True),
 "Kiriko Fuel":           ("JP", ["Fuel system"], 0.95, 0.85, 0.0, {}, False),
 "Shinku Brakes":         ("JP", ["Brakes"], 1.05, 1.0, 0.0, {"fade": 0.85}, True),
 "Oni-Gawara Aero":       ("JP", ["Aero"], 1.00, 1.0, +0.3, {"cda": +0.01}, True),
 "Sakuradai Gear":        ("JP", ["Gearbox"], 1.10, 1.0, 0.0, {"shift": 0.92}, True),
 "Kobushi Diff":          ("JP", ["Differential", "Drivetrain conversion (AWD, RWD)"], 1.00, 0.9, 0.0, {}, True),
 "Raijin Electronics":    ("JP", ["Ignition and ECU", "Hybrid and electric"], 1.05, 1.0, +0.2, {"timing": +1}, True),
 "Yamabiko Intake":       ("JP", ["Intake"], 0.85, 1.1, -0.2, {"db": +2}, False),
 "Kumotori Cages":        ("JP", ["Chassis bracing and cage"], 0.95, 1.0, 0.0, {"kg": 0.85}, False),
 "Big Sky Blowers":       ("US", ["Forced induction"], 1.00, 1.0, +0.2, {"kg": 1.15, "db": +2}, True),
 "Jackrabbit Nitrous":    ("US", ["Nitrous"], 0.90, 1.2, +0.3, {}, True),
 "Rust Belt Cams":        ("US", ["Engine internals"], 0.85, 1.15, 0.0, {}, False),
 "Tailgate Headers":      ("US", ["Exhaust"], 0.85, 1.1, 0.0, {"kg": 1.2, "db": +4}, False),
 "Mesa Brake Co.":        ("US", ["Brakes"], 0.95, 1.0, +0.3, {"kg": 1.25}, True),
 "Longhorn Gear":         ("US", ["Gearbox", "Differential", "Drivetrain conversion (AWD, RWD)"], 1.05, 0.85, 0.0, {"cap": 1.15, "kg": 1.2}, True),
 "Gasline Fuel Systems":  ("US", ["Fuel system", "Nitrous"], 1.00, 0.9, 0.0, {}, True),
 "Prairie Dog Suspension":("US", ["Springs and dampers"], 0.90, 0.9, -0.2, {"offroad": +1}, False),
 "Junction City Clutch":  ("US", ["Clutch and flywheel"], 0.95, 0.9, 0.0, {"cap": 1.2, "kg": 1.1}, True),
 "Dry Lake Speed Shop":   ("US", ["Forced induction", "Engine internals"], 0.95, 1.1, +0.4, {"spool": +0.15, "flat": -0.03}, True),
 "Crosstown Cooling":     ("US", ["Cooling (radiator, oil)", "Intercooling"], 0.85, 1.0, 0.0, {"kg": 1.15}, False),
 "Steel Rodeo Cages":     ("US", ["Chassis bracing and cage"], 0.85, 1.0, +0.2, {"kg": 1.3}, False),
 "Copperline Electronics":("US", ["Ignition and ECU", "Hybrid and electric"], 0.90, 1.1, 0.0, {}, True),
 "Feinwerk Ostermann":    ("DE", ["Engine internals"], 1.25, 0.8, 0.0, {"cap": 1.1}, True),
 "Corsa Lunga":           ("IT", ["Exhaust", "Intake"], 1.15, 1.0, +0.1, {"db": +1, "tone": "high"}, True),
 "Vetta Aero":            ("IT", ["Aero"], 1.20, 1.0, -0.1, {"cda": -0.01}, True),
 "Rennzeit Fahrwerk":     ("DE", ["Springs and dampers", "Anti-roll bars and bushings"], 1.20, 0.9, +0.2, {"ride": +1}, True),
 "Klangbild":             ("DE", ["Exhaust"], 1.25, 1.0, 0.0, {"valve": True, "db": 0}, True),
 "Libeccio Turbo":        ("IT", ["Forced induction"], 1.15, 1.05, 0.0, {"variants": "twin, sequential"}, True),
 "Velodrome Brakes":      ("FR", ["Brakes"], 1.25, 1.0, +0.2, {"fade": 0.8, "kg": 0.9}, True),
 "Skerry Composites":     ("NO", ["Weight reduction", "Aero"], 1.20, 1.1, +0.3, {}, True),
 "Wexcombe Gearworks":    ("UK", ["Gearbox"], 1.20, 1.05, 0.0, {"shift": 0.85}, True),
 "Ashfield Cooling":      ("UK", ["Cooling (radiator, oil)", "Intercooling"], 1.05, 0.9, 0.0, {"kg": 0.9}, False),
 "Cinque Valvole":        ("IT", ["Engine internals"], 1.10, 1.05, 0.0, {"redline": +300}, False),
 "Hakuba Rubber":         ("JP", ["Tyres"], 1.00, 1.0, 0.0, {"wet": +0.04}, True),
 "Graniteville Tire":     ("US", ["Tyres"], 0.85, 1.0, 0.0, {"nights": 1.3, "mu": -0.02}, True),
 "Ostrand Reifen":        ("DE", ["Tyres"], 1.20, 1.0, 0.0, {"mu": +0.02, "nights": 0.8}, True),
}

# turbo layouts (L-58): spool add, flat add, kg add, price x, failure x, who can fit
TURBO_LAYOUT = {
 "single":       (0.00, 0.00, 0, 1.00, 1.00, "any"),
 "twin-scroll":  (-0.10, +0.01, 1, 1.10, 1.00, "any (Sport and up)"),
 "twin":         (-0.05, +0.03, 8, 1.25, 1.05, "V, flat and straight-six engines"),
 "sequential":   (-0.20, +0.04, 12, 1.40, 1.20, "six cylinders and up, rotary; Pro and up"),
}

def brand_part(part, brand, step):
    """step = the next tier's main multiplier minus this tier's (e.g. 0.36 for a Sport->Race turbo kit hp)."""
    o, cats, px, fx_fail, share, side, _ = BRANDS[brand]
    assert part["cat"] in cats, f"{brand} doesn't make {part['cat']}"
    p = dict(part); p["brand"] = brand; p["w"] = part["w"] * px; p["fail"] = part.get("fail", 1.0) * fx_fail
    fx = []
    for key, op, val in part["fx"]:
        if key == p.get("main", "hp") and op == "mul": val = val + share * step
        fx.append((key, op, val))
    if "flat" in side: fx.append(("flat", "add", side["flat"]))
    if "shift" in side: fx.append(("shift", "mul", side["shift"]))
    if "cda" in side: fx.append(("cda", "add", side["cda"]))
    if "mu" in side: fx.append(("mu", "add", side["mu"]))
    p["fx"] = fx
    if "kg" in side: p["kg"] = round(part.get("kg", 0) * side["kg"]) if part.get("kg", 0) > 0 else part.get("kg", 0)
    if "spool" in side and p.get("spool"): p["spool"] = round(p["spool"] + side["spool"], 2)
    return p

def turbo_layout(part, layout):
    s, f, kg, px, fl, _ = TURBO_LAYOUT[layout]
    p = dict(part); p["fx"] = list(part["fx"]) + ([("flat", "add", f)] if f else [])
    p["spool"] = round(part["spool"] + s, 2); p["kg"] = part["kg"] + kg; p["w"] = part["w"] * px
    p["fail"] = part.get("fail", 1.0) * fl; p["name"] = f'{layout} {part["name"]}'
    return p

def gate39_table():
    here = os.path.dirname(os.path.abspath(__file__))
    R = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    print("| Car | Sport turbo kit, brand and layout | hp | Spool s | 0-100 s | SI | Price (fitted) | Failure x |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for cid in ("C-019",):
        r = R[cid]; car = car_from_row(r); cls = derived(car)["cls"]
        base = gate28_parts(r["engine"], 1)[0]; step = KIT_HP[2] - KIT_HP[1]
        race = gate28_parts(r["engine"], 2)[0]
        rows = [("(no brand)", base), ("Hibana Turbo Works", brand_part(base, "Hibana Turbo Works", step)),
                ("Dry Lake Speed Shop", brand_part(base, "Dry Lake Speed Shop", step)),
                ("Libeccio Turbo, twin-scroll", turbo_layout(brand_part(base, "Libeccio Turbo", step), "twin-scroll")),
                ("Race tier (no brand), for the ceiling check", race)]
        for label, p in rows:
            c, _ = apply(car, [p]); s = derived(c)
            print(f'| {cid} {r["model"]} | {p["tier"]} {label} | {c["hp"]} | {p["spool"]} | {s["t100"]} | {s["si"]} | ${round(price(p, cls)*1.15):,} | {p.get("fail",1.0):.2f} |')

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "g39":
    gate39_table()

if __name__ == "__main__" and len(sys.argv) == 1:
    ref_table()
