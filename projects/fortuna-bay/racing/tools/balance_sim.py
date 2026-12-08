"""Gate 96 balance simulation. Usage: python3 -I balance_sim.py [duel|prog|heat|weight|all]
A design model, not the game: it checks that the numbers in Gates 4, 5, 8, 9 and 72 agree
with each other and states the tuning values the live build starts from (L-09).
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ---------------- A. The Nerve duel (Gate 5) ----------------
V0 = 40.0          # m/s, average duel speed on the Night Ring reference (144 km/h)
REF_T = 125.0      # s, 5 km reference run
def si_seconds(gap):            # Gate 4.3 target curve, s per 5 km
    return 0.08*gap + 0.0002*gap*gap
def si_speed(gap):              # m/s of average pace that the gap is worth
    t = si_seconds(abs(gap)); dv = V0*t/(REF_T - t)
    return dv if gap >= 0 else -dv

LEAD = [(10, 0), (50, 6), (150, 12), (300, 20), (1e9, 32)]
def lead_drain(gap):
    for lim, d in LEAD:
        if gap < lim: return d

# Skill profiles (per second rates). Tuned: GAP_SIGMA and the median row.
SKILL = {
    #            pace m/s, scrape/s, hit/s,  crash/s, nearmiss/s, clean-6s chance, draft use
    "novice":  (-0.9, 1/25,  1/80,  1/500, 1/14, 0.35, 0.3),
    "median":  ( 0.0, 1/40,  1/150, 1/900, 1/9,  0.50, 0.5),
    "good":    ( 0.6, 1/60,  1/240, 1/1600,1/7,  0.62, 0.65),
    "top10":   ( 1.2, 1/90,  1/400, 1/3000,1/5.5,0.75, 0.8),
}
GAP_SIGMA = 2.5    # m/s per-second jitter of relative pace (traffic, lines)

class R:
    def __init__(s, skill, nerve=1000, tn=1.0, lh=1.0, cf=1.0):
        s.sk = SKILL[skill]; s.n = nerve; s.tn = tn; s.lh = lh; s.cf = cf
        s.press = 0.0; s.landed = 0; s.clean_t = 0.0

def duel(a_skill, b_skill, si_gap, b_nerve=1000, tier_long=240, rng=random, b_tn=1.0, b_lh=1.0, b_cf=1.0, sf=1.0, lm=1.0, tgap=True):
    """a has +si_gap SI over b. Returns (winner 'a'/'b', seconds)."""
    A = R(a_skill); B = R(b_skill, b_nerve, b_tn, b_lh, b_cf)
    gap = 0.0                      # metres, + means A ahead
    drift = (si_speed(si_gap) + A.sk[0] - B.sk[0]) * sf
    t = 0
    while True:
        t += 1
        g_prev = gap
        gap += drift + rng.gauss(0, GAP_SIGMA * sf)
        for me, other, sign in ((A, B, 1), (B, A, -1)):
            pace, ps, ph, pc, pn, pcl, pdr = me.sk
            mult = 1.6 if other.landed > 0 else 1.0     # the other's landed Pressure hits me
            if rng.random() < pc:   me.n -= 400; gap -= sign*120
            elif rng.random() < ph: me.n -= (150 + 4*30) * me.cf * mult; gap -= sign*35
            elif rng.random() < ps: me.n -= (40 + 2*8) * me.cf * mult; gap -= sign*6; me.clean_t = 0
            me.clean_t += 1
            if me.clean_t >= 6:
                me.clean_t = 0
                if rng.random() < pcl: other.n -= 15
            if rng.random() < pn: other.n -= 20 * other.tn * (1.0 if abs(gap) < 150 else 0)
        lead = abs(gap)
        lg = lead / sf if tgap else lead     # D-R362: gap bands read as time at the reference speed
        if gap > 0: B.n -= lead_drain(lg) * B.lh * lm
        elif gap < 0: A.n -= lead_drain(lg) * lm
        if (g_prev > 0) != (gap > 0) and g_prev != 0:
            (A if gap < 0 else B).n -= 60
        # Pressure: the trailing car in draft range builds it
        trail, leader = (B, A) if gap > 0 else (A, B)
        if 3 < lead < 30 and rng.random() < trail.sk[6]:
            trail.press += 8; leader.n -= 5
        elif lead < 60: trail.press += 2
        else: trail.press = max(0, trail.press - 10)
        if trail.press >= 100: trail.landed = 8; trail.press = 0
        for x in (A, B):
            if x.landed > 0: x.landed -= 1
        if t > tier_long:
            extra = 4 + (t - tier_long)//30
            A.n -= extra; B.n -= extra
        if A.n <= 0 or B.n <= 0:
            return ("a" if B.n <= A.n else "b"), t

def winrate(a, b, gap, n=4000, seed=1, **kw):
    rng = random.Random(seed); w = 0; ts = []
    for _ in range(n):
        r, t = duel(a, b, gap, rng=rng, **kw); w += r == "a"; ts.append(t)
    ts.sort()
    return w/n, ts[n//2], ts[n//10], ts[9*n//10]

def run_duel():
    print("A1. Win rate by SI gap, equal skill (median vs median), Nerve 1,000 each")
    print("| SI gap | Time worth (s/5 km) | Target win rate | Simulated | Median duel s (10th-90th) | In band |")
    print("| --- | --- | --- | --- | --- | --- |")
    bands = [(5, (0.50, 0.55)), (18, (0.55, 0.65)), (38, (0.65, 0.80)), (75, (0.80, 0.95)), (130, (0.95, 1.0))]
    for gap, (lo, hi) in bands:
        w, med, p10, p90 = winrate("median", "median", gap)
        ok = "yes" if lo - 0.01 <= w <= hi + 0.01 else "NO"
        print(f"| {gap} | {si_seconds(gap):.1f} | {lo:.0%} to {hi:.0%} | {w:.0%} | {med} ({p10}-{p90}) | {ok} |")
    print("\nA2. RP-3 skill test: the better driver gives away 25 SI")
    print("| Better driver | Against | SI given away | Better driver wins | Target |")
    print("| --- | --- | --- | --- | --- |")
    for a, b in (("top10", "median"), ("good", "median"), ("median", "novice"), ("top10", "good")):
        w, *_ = winrate(a, b, -25)
        tgt = "over 80%" if (a, b) == ("top10", "median") else "—"
        print(f"| {a} | {b} | 25 | {w:.0%} | {tgt} |")
    base = SKILL["top10"]
    for pace in (0.0, 0.3, 0.6, 0.9, 1.2):
        SKILL["probe"] = (pace,) + base[1:]
        w, *_ = winrate("probe", "median", -25, n=3000)
        print(f"| top10 mistakes, pace +{pace} m/s | median | 25 | {w:.0%} | threshold probe |")
    print("\nA3. Duel length by tier (EX-1), 10 SI apart, each tier's usual skills and speeds")
    print("| Tier | Player vs rival skill | Rival Nerve | Speed factor | Median s | 10th-90th s | EX-1 target |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    rows = (("1", "novice", "novice", 800, 240, 0.85, "45-120"), ("2", "median", "median", 900, 240, 0.9, "45-120"),
            ("3", "median", "median", 1000, 240, 1.0, "45-120"), ("4", "good", "good", 1150, 360, 1.2, "90-240"),
            ("5", "top10", "top10", 1300, 360, 1.35, "90-240"), ("Boss", "top10", "top10", 1500, 360, 1.35, "up to 540"))
    for label, tg, lmf in (("Gate 5 as written (gap in metres)", False, lambda t: 1.0),
                           ("D-R362 gap as time + D-R363 top-tier lead drain x0.6", True, lambda t: 0.6 if t in ("4", "5", "Boss") else 1.0)):
        print(f"| **{label}** | | | | | | |")
        for tier, a, b, nerve, lh, sf, tgt in rows:
            w, med, p10, p90 = winrate(a, b, 10, b_nerve=nerve, tier_long=lh, sf=sf, n=2000, tgap=tg, lm=lmf(tier))
            print(f"| {tier} | {a} vs {b} | {nerve} | {sf} | {med} | {p10}-{p90} | {tgt} |")
    print("\nA4. Rival profile spread (a median player, equal SI, rival median skill)")
    print("| Rival profile | Player wins |")
    print("| --- | --- |")
    for name, kw in (("Neutral", {}), ("Jumpy in traffic (1.6)", dict(b_tn=1.6)), ("Iron in traffic (0.5)", dict(b_tn=0.5)),
                     ("Lead-hungry (1.5)", dict(b_lh=1.5)), ("Contact-fearful (1.8)", dict(b_cf=1.8))):
        w, *_ = winrate("median", "median", 0, n=3000, **kw)
        print(f"| {name} | {w:.0%} |")
    print("\nA5. A top-decile player against the top of the scene (D-R362 and D-R363 on, Tier 5 speeds)")
    print("| Rival | Rival Nerve | Player SI edge | Player wins |")
    print("| --- | --- | --- | --- |")
    for name, nv in (("Tier 5 regular", 1300), ("Boss", 1500), ("Tourist (Nerve only)", 1700), ("The Last Toll (Nerve only)", 1800)):
        for edge in (0, 25, 50):
            w, *_ = winrate("top10", "top10", edge, b_nerve=nv, tier_long=360, sf=1.35, lm=0.6, n=1500)
            print(f"| {name} | {nv} | {edge:+d} | {w:.0%} |")

# ---------------- B. Progression and money (Gates 8, 9) ----------------
REP = {1: 60, 2: 120, 3: 250, 4: 500, 5: 900, 6: 1500}
NEXT = {1: 1000, 2: 4000, 3: 10000, 4: 25000, 5: 60000}
DPH = {1: 8, 2: 7, 3: 6, 4: 5, 5: 4, 6: 3}
TARGET = {2: (3, 5), 3: (10, 15), 4: (22, 30), 5: (40, 55), 6: (65, 90)}
RACE_SHARE = {1: 0.65, 2: 0.65, 3: 0.55, 4: 0.55, 5: 0.55}   # share of play time in duels and their travel; Tiers 1-2 have one or two cars and few parts (Gate 98)
def rep_per_duel(tier, wr, up=0.2, crowd=0.45, clean=0.30, named=0.06):
    base = REP[tier]
    mult = (1-up) * 1.0 + up * 1.5                       # share of duels raced a tier up
    bonus = 1 + 0.25*crowd + 0.20*clean
    deed = 1 + named * (3 - 1)                             # leaders and lieutenants, ~6% of wins at x3 avg
    win = base * mult * bonus * deed
    return wr*win - (1-wr)*0.30*win
def run_prog():
    print("B1. Hours to each tier (65% of play in duels at Tiers 1-2, 55% after; win rate 60% at Tier 1, 55% after)")
    print("| Reach tier | Rep needed | Rep per duel | Duels | Hours (cumulative) | Gate 8 target | In band |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    h = 0; rep = 0
    for tier in (1, 2, 3, 4, 5):
        wr = 0.60 if tier == 1 else 0.55
        need = NEXT[tier] - rep
        rpd = rep_per_duel(tier, wr)
        duels = need / rpd
        h += duels / DPH[tier] / RACE_SHARE[tier]
        rep = NEXT[tier]
        lo, hi = TARGET[tier+1]
        print(f"| {tier+1 if tier < 5 else 'Legend'} | {NEXT[tier]:,} | {rpd:.0f} | {duels:.0f} | {h:.1f} | {lo} to {hi} | {'yes' if lo - 0.5 <= h <= hi + 0.5 else 'NO'} |")
    print("\nB2. Side bets (Gate 89: 10% of typical stake, paid 1.8x)")
    print("| Bet on | Win chance (from A1) | Expected return per $1 |")
    print("| --- | --- | --- |")
    for label, p in (("Even duel", 0.52), ("10 SI favourite", 0.56), ("25 SI favourite", 0.64), ("50 SI favourite", 0.78), ("100 SI favourite", 0.92)):
        print(f"| {label} | {p:.0%} | {p*1.8-1:+.2f} |")
    print("\nB3. Side bets with D-R364 odds by SI gap (win chances from A1)")
    print("| SI gap | Favourite pays | Underdog pays | Favourite return | Underdog return |")
    print("| --- | --- | --- | --- | --- |")
    for gap, p, fav, dog in ((5, 0.54, 1.8, 1.8), (18, 0.66, 1.4, 2.4), (38, 0.80, 1.15, 3.5)):
        print(f"| {gap} | {fav}x | {dog}x | {p*fav-1:+.2f} | {(1-p)*dog-1:+.2f} |")
    print("| over 50 | no book | no book | — | — |")

# ---------------- C. Heat (Gate 72) ----------------
def night(policy, rng, heat):
    """policy: dict of duels, enc (patrol encounters per duel), spot, notice_lift, notice_blast, esc, cams"""
    g = 0
    for _ in range(policy["duels"]):
        if heat + g >= 80: break
        for _e in range(poisson(rng, policy["enc"])):
            spotted = rng.random() < policy["spot"]
            p = policy["notice_lift"] if spotted else policy["notice_blast"]
            if rng.random() < min(0.95, p * policy.get("loud", 1.0)):
                g += 10
                if rng.random() < policy["esc"]: g += 20
                break
    g += 5 * poisson(rng, policy["cams"])
    return g
def poisson(rng, lam):
    L = math.exp(-lam); k = 0; p = 1.0
    while True:
        p *= rng.random()
        if p < L: return k
        k += 1
PATROL_ENC = 0.30            # patrols met within notice range per Ring duel at medium traffic (tuned)
NOTICE_LIFT, NOTICE_BLAST = 0.04, 0.30
PLAYERS = {
    "careful": dict(duels=6, enc=PATROL_ENC, spot=0.90, notice_lift=NOTICE_LIFT, notice_blast=NOTICE_BLAST, esc=0.8, cams=0.1, loud=0.7, rest_at=40, rest_to=20),
    "typical": dict(duels=8, enc=PATROL_ENC, spot=0.75, notice_lift=NOTICE_LIFT, notice_blast=NOTICE_BLAST, esc=0.6, cams=0.4, loud=1.0, rest_at=60, rest_to=40),
    "loud":    dict(duels=10, enc=PATROL_ENC, spot=0.55, notice_lift=NOTICE_LIFT, notice_blast=NOTICE_BLAST, esc=0.6, cams=1.2, loud=2.0, rest_at=999, rest_to=0),
}
def run_heat(nights=56, n=2000):
    print(f"C1. Heat over {nights} game nights (8 weeks); patrols met per duel {PATROL_ENC}, notice {NOTICE_LIFT:.0%} if you lift past a patrol you spotted, {NOTICE_BLAST:.0%} if you blast past")
    print("| Player | Notice chance per duel | Nights raced | Mean heat | Share of nights Cold/Warm/Hot/Wanted+ | First night at Wanted (median) |")
    print("| --- | --- | --- | --- | --- | --- |")
    for name, pol in PLAYERS.items():
        rng = random.Random(7); raced = 0; tot = 0; lv = [0, 0, 0, 0]; firsts = []
        pn = 1 - math.exp(-pol["enc"] * (pol["spot"]*pol["notice_lift"] + (1-pol["spot"])*min(0.95, pol["notice_blast"]*pol["loud"])))
        for _ in range(n):
            heat = 0; resting = False; first = None
            for d in range(nights):
                if heat >= pol["rest_at"]: resting = True
                if resting and heat <= pol["rest_to"]: resting = False
                if resting: heat = max(0, heat - 10)
                else:
                    heat = min(100, max(0, heat + night(pol, rng, heat) - 2)); raced += 1
                if heat >= 60 and first is None: first = d + 1
                tot += heat; lv[0 if heat < 20 else 1 if heat < 40 else 2 if heat < 60 else 3] += 1
            firsts.append(first or 999)
        firsts.sort(); f = firsts[n//2]
        k = nights*n
        print(f"| {name} | {pn:.1%} | {raced/n:.0f} of {nights} | {tot/k:.0f} | {'/'.join(f'{x/k:.0%}' for x in lv)} | {f if f < 999 else 'never'} |")

# ---------------- D. Weight reduction value (L-66) ----------------
def run_weight():
    import csv
    from build import gate34_parts, gate33_parts, gate32_parts, apply, price, car_from_row
    from carcalc import derived
    here = os.path.dirname(os.path.abspath(__file__))
    rows = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv")))}
    print("D1. SI per $10,000 by part, Race and Pro tiers (C-019 Kaname, C car; C-141 for an S car)")
    print("| Car | Part | Tier | SI gain | Price | SI per $10k |")
    print("| --- | --- | --- | --- | --- | --- |")
    for cid in ("C-019", "C-141"):
        car = car_from_row(rows[cid]); s0 = derived(car)
        for ti in (2, 3):
            parts = gate34_parts(car, ti) + gate33_parts(car, ti) + gate32_parts(car, ti)
            for p in parts:
                c, _ = apply(car, [p]); d = derived(c); pr = price(p, s0["cls"])
                print(f"| {cid} | {p['name']} | {p['tier']} | {d['si']-s0['si']:+d} | ${pr:,.0f} | {10000*(d['si']-s0['si'])/pr:.2f} |")
if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for k, f in (("duel", run_duel), ("prog", run_prog), ("heat", run_heat), ("weight", run_weight)):
        if what in (k, "all"): f(); print()
