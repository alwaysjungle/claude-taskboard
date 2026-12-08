# Fortuna Bay Street Racing: Road to 100
## Gate 37: Rims

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Twelve rim makers and about 140 designs. Rims are the part where looks and performance pull hardest against each other: light forged wheels for the duel, heavy chrome and gold for the party.

**Pass criteria.**
1. Construction, diameter and width change real inputs (mass, yaw, handling, maximum tyre width, off-road), using the Gate 26 model.
2. Twelve original rim makers with distinct identities. About 140 designs are counted here; the full list goes in the item database (Gate 95).
3. The show car against go car choice is real, with a payoff on each side.

### 37.1 Construction

| Construction | Set weight vs stock | Strength (bent-wheel chance in a kerb strike, Gate 7) | Price per set (Gate 9.4: $600 to $40,000) |
| --- | --- | --- | --- |
| Steel (steelies) | +6 kg | Lowest bend chance; bends back | $600 to $1,200 |
| Cast | +0 to +4 kg | Normal | $800 to $3,000 |
| Chrome or gold-plated cast | +6 to +10 kg | Normal | $2,000 to $12,000 |
| Flow-formed | −4 kg | Normal | $1,500 to $5,000 |
| Forged | −8 kg | Lower bend chance | $4,000 to $15,000 |
| Magnesium | −11 kg | Higher bend chance; can crack | $8,000 to $25,000 |
| Carbon | −14 kg | Cracks on a hard strike (no bend, it breaks) | $15,000 to $40,000 |

Rim weight is unsprung, rotating mass. In `build.py` it counts as mass plus a small yaw change (×0.995 per 5 kg saved). The full simulation (Gate 96) weighs it 1.5× like real rotating mass (with L-66).

### 37.2 Diameter, width and fitment

| Choice | Effect |
| --- | --- |
| **Diameter** (+1 inch over stock) | +2 kg per set per inch; handling +0.05 per inch, up to +0.2 (stiffer sidewalls); off-road −1 per 2 inches; bottoming threshold worse |
| **Width** | Sets the maximum tyre width: stock width allows +20 mm of tyre, +1 inch of rim allows +40 mm, +2 inches allows +60 mm. More needs a widebody (Gate 53). |
| **Offset** | **Flush**: track width +2 cm, a small grip gain (the Gate 3 load-transfer term). **Poke**: +4 cm, more grip, but the tyre rubs the arch at full lock and adds a Scuffed tick to that corner zone each night. **Tuck**: no gain; looks the part. |

### 37.3 The twelve makers

All names are original, in the register's style, and are flagged for the web screen with the other names (L-25, L-05).

| Maker | Origin | Signature | Designs | Price range |
| --- | --- | --- | --- | --- |
| **Hanabi Wheel Works** | Japan | Forged mesh and six-spoke; the tuner standard | 14 | $4,000 to $15,000 |
| **Kazamidori** | Japan | Flow-formed spokes, light and cheap | 12 | $1,500 to $5,000 |
| **Tsurugi Racing** | Japan | Magnesium race wheels, centre-lock at Pro | 10 | $8,000 to $25,000 |
| **Holloway Mag Co.** | USA | Drag magnesium and five-spoke muscle classics | 12 | $2,000 to $18,000 |
| **Starline Custom** | USA | Chrome wire and lowrider spokes (the Sovereign Crown's favourite, SC-13) | 14 | $2,000 to $12,000 |
| **Desert Rose Offroad** | USA | Beadlocks and steelies for trucks (+1 off-road) | 10 | $800 to $6,000 |
| **Lucerna** | Italy | Classic five-hole and phone-dial for European GTs | 12 | $3,000 to $14,000 |
| **Kreisel Felgen** | Germany | Multi-spoke and turbofan | 12 | $2,500 to $12,000 |
| **Aurelle** | France | Light hot-hatch alloys and rally gravel wheels | 10 | $1,200 to $6,000 |
| **Brightwater Wheel** | UK | Wire wheels and centre-lock knock-offs for classics | 10 | $3,000 to $16,000 |
| **Nordkapp Carbon** | Nordic | Carbon hypercar wheels | 8 | $15,000 to $40,000 |
| **GRK Crown** | Gold Rim Kings' house brand (store, Gate 40) | Gold-plated everything, the heaviest and loudest | 16 | $3,000 to $12,000 |
| **Total** | | | **140** | |

### 37.4 Show car or go car

| | Bling (chrome, gold, big diameter) | Go (forged, magnesium, carbon) |
| --- | --- | --- |
| Performance | Heavier (+6 to +10 kg plus diameter); worse handling on bad roads | Lightest; best response |
| At a party (SC-12) | Crowd hype +10% (chrome) or +15% (gold), stacking with exhaust noise (27.5) | No bonus |
| At the concours (RI-020) | Judged on originality: non-original rims −5% | Same |
| On the street | Rims are read in your headlights (RI-001's plate read extends to wheels), and gold draws attention | Quiet |

A player with two sets of wheels (one swap takes 1 game minute in the garage) can have both. That's the authentic answer, and it costs money.

### 37.5 The idea man

No pitch this gate; RI-034 (read the build) and the party crowd hype already carry the rim decision.

### 37.6 Decisions

| ID | Decision |
| --- | --- |
| D-R123 | Rim construction table (37.1) and the diameter, width and offset rules (37.2) |
| D-R124 | Twelve rim makers and 140 designs (37.3); names flagged for screening |
| D-R125 | Chrome and gold rims add party crowd hype (+10%, +15%) and weight |

---

### 37.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Poke fitment's nightly Scuffed tick is a chore. | **Medium** | Fixed: Scuffed has no physics effect (Gate 7) and costs $75 at Class D rates to fix, or nothing if left. It's a look with a visible cost, not upkeep. |
| C-2 | "GRK Crown" ties a store to a rim brand. | Small | Accepted: Gold Rim Kings is a canon store with a gold identity. Ledger L-69 confirms with the store gate (Gate 40). |
| C-3 | Rim maker names need the web screen. | Small | Ledger L-70 (with L-25, Gate 95) |

**Verdict:** PASS after fix C-1.

Progress: 37 of 100 | Ledger: 70 small issues (11 closed) | Next: Gate 38 Sponsor stickers.
