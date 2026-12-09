"""Gate 21 used-market price model. Run: python3 -I market.py
M = roster price = value in Mint condition with a clean history (D-R66).
"""
import csv, os

COND = {"Mint": 1.00, "Good": 0.90, "Worn": 0.75, "Tired": 0.55, "Scrap": 0.35}
SELLER = {  # ask multiplier, haggle floor as share of ask
    "honest": (1.00, 0.92), "motivated": (0.80, 0.80), "dreamer": (1.30, 0.98),
    "flipper": (1.10, 0.90), "estate": (0.70, 1.00), "crook": (0.50, 0.70),
    "racer": (0.90, 0.85), "lot": (1.20, 0.90), "cpo": (1.10, 0.95),
}
PARTS_SHARE = {"private": 0.30, "trade-in": 0.10, "crew": 0.50, "collector": -0.10}

def mileage_factor(km):
    return 1.0 if km < 100_000 else 0.95 if km < 200_000 else 0.85

def history_factor(repairs=0, engine_failure=False, famous=0.0, salvage=False,
                   no_papers=False, matching_numbers=False):
    h = 1.0 - min(0.20, 0.05 * repairs)
    if engine_failure: h -= 0.15
    h += famous                      # +0.05 to +0.40
    if salvage: h -= 0.30
    if no_papers: h -= 0.40
    if matching_numbers: h += 0.20   # rare cars only (RI-024)
    return max(0.2, h)

def fair_value(M, year, cond, km, demand=1.0, **hist):
    used = 0.85 if year >= 2018 else 1.0        # drive-off loss on new cars
    return M * used * COND[cond] * mileage_factor(km) * hist_f(hist) * demand

def hist_f(h): return history_factor(**h)

def ask(M, year, cond, km, seller, demand=1.0, parts_value=0, channel="private",
        claimed=None, **hist):
    """Ask is built on the condition the seller CLAIMS; fair value on the truth."""
    fv = fair_value(M, year, cond, km, demand, **hist)
    shown = fair_value(M, year, claimed or cond, km, demand, **hist)
    mult, floor = SELLER[seller]
    a = shown * mult + parts_value * max(0, PARTS_SHARE[channel])
    return round(a, -2), round(a * floor, -2), round(fv, -2)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    roster = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    examples = [
        # id, cond, km, seller, demand, parts, hist, label
        ("C-302", "Worn", 160_000, "lot", 1.0, 0, {}, "Lucky Lot starter"),
        ("C-311", "Worn", 120_000, "lot", 1.0, 0, {}, "Lucky Lot starter"),
        ("C-319", "Worn", 210_000, "lot", 1.0, 0, {}, "Lucky Lot starter"),
        ("C-210", "Worn", 150_000, "lot", 1.0, 0, {}, "Lucky Lot starter"),
        ("C-389", "Good", 90_000, "lot", 1.0, 0, {}, "Lucky Lot starter"),
        ("C-034", "Good", 140_000, "lot", 1.0, 0, {"engine_failure": True}, "Lucky Lot starter (bad history)"),
        ("C-013", "Good", 130_000, "honest", 1.10, 6000, {"repairs": 1}, "Classifieds, Sport-tier parts fitted"),
        ("C-009", "Tired", 180_000, "flipper", 1.20, 0, {"repairs": 2, "claimed": "Good"}, "Notice board; fresh paint hides a Bent rear corner"),
        ("C-006", "Mint", 8_000, "cpo", 1.0, 0, {}, "Certified pre-owned at the dealer"),
        ("C-136", "Worn", 240_000, "honest", 1.0, 0, {}, "Impound auction reserve (ex-police)"),
        ("C-003", "Good", 110_000, "racer", 0.95, 14000, {"famous": 0.10}, "Word of mouth: a rival selling after a loss"),
        ("C-474", "Tired", 60_000, "estate", 1.0, 0, {"matching_numbers": True}, "Estate sale, sight unseen"),
    ]
    print("| Car | Listing | True condition, km | Seller | Fair value | Ask | Haggle floor |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for cid, cond, km, seller, dem, parts, hist, label in examples:
        r = roster[cid]
        a, f, fv = ask(int(r["price"]), int(r["year"]), cond, km, seller, dem, parts, **hist)
        print(f"| {cid} {r['model']} ({r['year']}, M ${int(r['price']):,}) | {label} | {cond}, {km:,} | {seller} | ${fv:,.0f} | ${a:,.0f} | ${f:,.0f} |")

# ---------------- Gate 41: used and salvage parts ----------------
P_COND = {"Mint": 1.00, "Good": 0.85, "Worn": 0.65, "Tired": 0.45, "Scrap": 0.20}   # value share by condition
USED_DROP = 0.60          # any part that has left a store box
CHANNEL = {               # buy multiplier on used fair value
    "shelf": 1.00,        # Brother Lou's shelf at the Cathedral: pulled, graded, ready
    "self-pull": 0.70,    # pull it yourself at the Cathedral
    "swap meet": 1.05,
    "crew": 1.10,
    "counterfeit": 0.85,  # sold as Good, really Tired, failure x1.3
}
SELL = {"cathedral": 0.50, "swap meet": 0.90, "crew": 0.80, "redline trade-in": 0.40}

def used_part_value(new_price, cond, demand=1.0):
    return round(new_price * USED_DROP * P_COND[cond] * demand, -1)

def gate41_table(new_price=8210, label="Sport Dry Lake turbo kit, C-class car (new $8,210)"):
    print(f"| {label} | Fair used value | Shelf | Self-pull | Swap meet | Sell to the Cathedral | Sell at a swap meet |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for c in ("Good", "Worn", "Tired", "Scrap"):
        v = used_part_value(new_price, c)
        print(f"| {c} | ${v:,.0f} | ${v*CHANNEL['shelf']:,.0f} | ${v*CHANNEL['self-pull']:,.0f} | ${v*CHANNEL['swap meet']:,.0f} | ${v*SELL['cathedral']:,.0f} | ${v*SELL['swap meet']:,.0f} |")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "g41": gate41_table()
