"""Gate 43: engine risk and failures. Run: python3 -I risk.py
A 'night' is about 100 km at race pace, about 10 minutes at full throttle (Gate 7 wear units)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import INT_STR, COOL, RISK, KIT_HP, KIT_NM, KIT_BAR, knock_margin, family

GRADE = {"Mint": 1.0, "Good": 1.0, "Worn": 1.2, "Tired": 1.5, "Scrap": 3.0}
BASE_LAMBDA = 0.0015         # failures per system per night for a stock part in Good condition
SYSTEMS = 6                  # engine, induction, cooling, clutch, gearbox, electronics

def strength(stock_nm, forced, int_tier=None):
    return stock_nm * (1.15 if forced else 1.30) * (INT_STR[int_tier] if int_tier is not None else 1.0)

def engine_wear(r, margin, over_cool):
    w = 1.0
    if r > 1: w *= 5 * (1 + 5 * (r - 1))          # Gate 7: boost over support x5, worse the further over
    if 10 <= margin < 25: w *= 2                   # Gate 29: knock warning, stress x2
    if over_cool: w *= 1.5
    return w

def night(stock_hp, stock_nm, forced, hp, nm, margin, int_tier=None, cool_tier=None, cond="Good", part_risk=1.0):
    r = nm / strength(stock_nm, forced, int_tier)
    cap = stock_hp * 1.15 * (COOL[cool_tier] if cool_tier is not None else 1.0)
    over_cool = hp > cap
    wear = engine_wear(r, margin, over_cool)
    lam = BASE_LAMBDA * GRADE[cond] * part_risk * (1 + max(0, r - 1) * 10) * (1.5 if over_cool else 1)
    if margin < 10: lam += 1.5 * (10 - max(margin, 0)) / 10      # detonation: per night of ~10 full-throttle minutes
    p_engine = 1 - math.exp(-lam)
    p_any = 1 - math.exp(-(lam + BASE_LAMBDA * (SYSTEMS - 1) * GRADE[cond]))
    to_zero = 100 / wear                                         # condition 0 = certain failure (Gate 7)
    order = ["Safe", "Low", "High", "Rental"]
    b1 = 0 if p_any < 0.01 else 1 if p_any < 0.05 else 2 if p_any < 0.25 else 3
    b2 = 0 if to_zero > 60 else 1 if to_zero > 20 else 2 if to_zero > 3 else 3
    band = order[max(b1, b2)]
    return dict(r=round(r, 2), cap=round(cap), wear=round(wear, 1), nights_to_tired=round(56 / wear), to_zero=max(1, math.floor(to_zero)),
                p_engine=p_engine, p_any=p_any, band=band)

def gate43_table():
    # C-019 Kaname: 160 hp, 162 Nm, NA four (Gate 26 reference car)
    shp, snm = 160, 162
    kit_hp, kit_nm = round(shp * KIT_HP[1]), round(snm * KIT_NM[1])
    rows = [
        ("Stock", shp, snm, knock_margin("1.6 l I4 NA", 0), None, None),
        ("Sport turbo kit only (Gate 26 step 1)", kit_hp, kit_nm, knock_margin("1.6 l I4 NA", KIT_BAR[1]), None, None),
        ("+ Sport fuel system and intercooler", kit_hp, kit_nm, knock_margin("1.6 l I4 NA", KIT_BAR[1], fuel_sys=1, ic=1), None, None),
        ("+ Sport internals and cooling", kit_hp, kit_nm, knock_margin("1.6 l I4 NA", KIT_BAR[1], fuel_sys=1, ic=1), 1, 1),
        ("+ Race internals instead", kit_hp, kit_nm, knock_margin("1.6 l I4 NA", KIT_BAR[1], fuel_sys=1, ic=1), 2, 1),
        ("Race turbo kit on Sport supports, 98 fuel", round(shp * KIT_HP[2]), round(snm * KIT_NM[2]),
         knock_margin("1.6 l I4 NA", KIT_BAR[2], fuel_sys=1, ic=1, fuel="98"), 1, 1),
    ]
    print("| Kaname build | hp | Nm | Strength use | Knock margin | Engine wear per night | Nights from Mint to Tired | Nights to a worn-out failure | Engine failure per night | Any failure per night | Garage band |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for label, hp, nm, m, it, ct in rows:
        n = night(shp, snm, False, hp, nm, m, it, ct)
        print(f"| {label} | {hp} | {nm} | {n['r']:.0%} | {m} | {n['wear']} | {n['nights_to_tired']} | {n['to_zero']} | {n['p_engine']:.1%} | {n['p_any']:.1%} | {n['band']} |")

if __name__ == "__main__":
    gate43_table()
