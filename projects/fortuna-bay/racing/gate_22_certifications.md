# Fortuna Bay Street Racing: Road to 100
## Gate 22: Certifications, papers and laundered cash

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The legal layer around every car: who owns it (title), whether its build is legal (cert), what happens when neither is true, and how racing's dirty money meets the clean-cash rule.

**Pass criteria.**
1. SC-10: unregistered mods and missing certifications draw attention. Being caught can cost the car, cash or Rep.
2. Every legal choice is a trade-off the player makes on purpose. Paperwork is never a chore (RP-9).
3. Every no-papers source (finds, kits, imports, stolen cars, pink slips from welchers) has a route to legal, with a cost and a risk.
4. The clean-cash rule (A-02) has a defined interface to Era 2 laundering, and it closes L-45.

### 22.1 Two papers: title and cert

| Paper | Says | Without it |
| --- | --- | --- |
| **Title** | Who owns the car. The plate is registered to that name. | The car can't be sold to a dealer, insured, or entered in sanctioned events. Any stop that runs the plate means impound. |
| **Cert** | The car's **certified spec**: the engine, induction, exhaust, suspension, tyres, lights and tint that were inspected and passed | The car is road-legal only in the stock spec on its title |

The garage menu (SC-5) shows a **cert gap** next to the before-and-after stats: the parts installed that the cert doesn't cover. Players see the legal cost of a part before they buy it.

### 22.2 What can be certified

| Part tier (Gate 26) | Road cert | Competition endorsement |
| --- | --- | --- |
| Street, Sport | Yes | Yes |
| Race | No | Yes. It allows the part at sanctioned events and on the drive to and from them. On the street it counts at half weight in the cert gap. |
| Pro, Prototype | No | No. These parts are never legal on the street. |
| Nitrous, straight pipes, slicks, delete kits (cat, airbag) | No | Track only |
| Cosmetics: dark tint, underglow, light colours outside white and amber | Fines only (cert gap 0.25 each) | — |

**Competition endorsement.** It needs a sanctioned-event licence (Gate 90) and costs $2,000 per car. It's the legal racer's route: sanctioned racing pays clean money and keeps the car legal enough.

**Costs.** A road cert costs $300 plus $100 per modified part. The inspection takes 1 game day at the Vehicle Certification Office *(working name)*, and the office takes clean cash. A re-cert after changes costs the same. The garage's Certify button books it for the next morning, so it takes one trip, not a form.

### 22.3 The cert gap on the street

Cert gap = (uncertified Race parts × 1) + (Pro or Prototype parts × 2) + (track-only parts × 1.5) + (cosmetic violations × 0.25).

| Gap | Traffic stop chance (on top of heat, Gate 72) | At a stop |
| --- | --- | --- |
| 0 | Base | Papers checked, you drive on |
| 0.25 to 2 | ×1.2 | Fine $200 to $2,000 per point, clean or bribed dirty (×1.5) |
| 2.5 to 5 | ×1.5 | Fine plus a **defect order**: re-cert within 7 game days or the car's plate is flagged |
| Over 5 | ×2 | **Impound** (Gate 72) |

**The decision.** A fully legal car is slow (Sport tier at best, or Race tier only with an endorsement). A fully built car is fast and gets stopped. Most racers live in between, with a 2-point build that pays fines. This is the core legal decision for the player's build.

### 22.4 Traceable or ghost

A titled car is registered to **you**. When police log its plate at a race (a speed camera, a patrol, a raid on a party), the heat lands on **your name** and follows you into every car you own.

A car with **no papers or fake plates** (a ghost) takes the heat itself. Swap cars and you shed it. But any stop that runs a ghost's plate means instant impound, and a ghost can't be sold legally, insured or entered in sanctioned events.

| | Titled car | Ghost car |
| --- | --- | --- |
| Heat lands on | You (personal heat) | The car (car heat) |
| Shed heat by | Lying low (Gate 72) | Parking the car for a few nights or dumping it |
| A stop means | A fine, by cert gap | Impound |
| Sell, insure, enter events | Yes | Crews and the crook network only |

Fake plates are a black-market part ($1,500, dirty). They turn a titled car into a ghost for the night. A plate check (a stop, a raid, an automatic camera in the Financial District) sees through them 30% of the time; when it does, the car is impounded and the player gets a fraud record (D-R72).

**The decision.** Race in your real car and carry the heat yourself, or keep a ghost for dirty nights and risk losing it. This is the street racer's double life (SC-8).

### 22.5 Making a no-papers car legal

| Source | Route to a title | Cost | Time | Risk |
| --- | --- | --- | --- | --- |
| Kit (Gate 20) | The Papers crate | — | — | Crates can be found first by rivals (RI-023) |
| Barn find, harbour find, Condemned List (Gate 19) | **Find report**: the office searches for an owner | 2% of market value | 7 game days | 10% chance an heir or the last owner claims the car. You can buy them out (0.5× value) or race them for it, since some heirs are racers. |
| Import with missing papers (Harbour yard) | **Customs registration** | 15% of market value as duty | 3 game days | None |
| Pink slip from a welcher's car (Gate 69) | The slip itself is a bill of sale; the Trophy Lot certifies it | $500 | 1 game day | None |
| Stolen car | None legal. Forged papers only. | — | — | — |
| Anything | **Forged papers** from the black market | 5% of market value, dirty | Overnight | Any papers check (a cert office, the collector house, a stop that runs the plate) finds a forgery 30% of the time. Caught: impound plus a fraud record. |

**Salvage title.** A car rebuilt from Scrap needs a **rebuilt inspection**: every structural zone (Gate 7) at Good or better. Passing lifts the value penalty from −30% to −15%. Failing costs the fee and nothing else.

### 22.6 The fraud record

The fraud record is separate from the Welcher Blacklist (D-R72). The Blacklist is about the street's honour; the fraud record is the state's file on you.

| Entries | Effect |
| --- | --- |
| 1 | Dealers refuse finance. The collector house checks every car you consign. |
| 2 | Every papers check on your cars runs at 2× the chance of finding a forgery. Showroom allocations are closed to you. |
| 3 or more | A fraud investigator (a named Era 2 character) starts watching your garage. Raids are possible (Gate 72). |

Entries clear after 60 game days without a new one.

### 22.7 Clean cash and laundering (closes L-45)

**Rule (A-02).** Showrooms, CPO, the cert office, customs, the collector house and the impound auction take **clean cash only**.

**Racing's clean sources.** Sanctioned events and magazine shoot-outs (Gate 90 to 93), sponsor deals (Gate 38), legal private sales to buyers who pay by cheque (half of private buyers), and trade-in credit (credit only, 70%).

**Interface to Era 2 laundering (A-09, new).** Racing assumes Era 2 laundering turns dirty cash clean at **75 to 90%**, with capacity limits and its own risks. Racing's own routes must always be worse than that:
- Trade-in: 70%, credit only.
- Buying a car for dirty cash and selling it legally: about 60 to 70% after the buy-sell gap and the flood cap.

**L-45 is closed** as long as A-09 holds. If Era 2 sets laundering below 70%, the trade-in rate drops to match (D-R80).

### 22.8 The idea man (Gate 22 pitch; vote in session 3)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-031 | **The bent inspector.** One inspector at the cert office signs Race parts as Sport for a dirty bribe. Every few weeks internal affairs audits a random batch of his certs, and every car he signed goes back to its real cert gap overnight, often while you're out racing in it. | A cheaper, risky road to a legal-looking build, with a delayed consequence the player can see coming through rumours about the audit |

### 22.9 Decisions

| ID | Decision |
| --- | --- |
| D-R77 | Two papers: title (ownership, plate) and cert (certified spec). The garage shows the cert gap before buying (SC-5). |
| D-R78 | Road cert covers Street and Sport tiers; the competition endorsement adds Race tier at half gap on the street; Pro, Prototype and track-only parts are never street-legal. The cert gap sets stop chance and outcome (22.3). |
| D-R79 | Titled cars carry personal heat; ghosts (no papers or fake plates) carry car heat and are impounded at any plate check |
| D-R80 | No-papers routes: Papers crate, find report (10% claim chance), customs duty 15%, slip bill of sale, forged papers (30% detection per check). Fraud record has 3 levels and clears in 60 game days. Racing's dirty-to-clean routes stay below Era 2 laundering (A-09). |

---

### 22.10 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | If uncertified parts only add fines, every player runs a full Pro build on the street and the cert system is a tax, not a decision. | **Large** | Fixed: Pro and Prototype parts count double, a gap over 5 means impound, and a 2.5 to 5 gap gives a defect order. A full Pro build on a titled car is impounded at its first stop. The real choice is the 2-point middle build or a ghost car. |
| C-2 | Ghost cars could make personal heat meaningless: race every night in a ghost, never get traced. | **Medium** | Fixed: ghosts are impounded at any plate check, can't enter sanctioned events (the only clean income), and car heat builds just as fast. Losing ghosts is the running cost. |
| C-3 | The 10% heir claim on finds could feel like the game taking away a treasure. | **Medium** | Fixed: the claimant can always be bought out at half value or raced for the car, and the claim is announced the next game day, before restoration spending. |
| C-4 | Re-certifying after every part change is a chore. | **Medium** | Fixed: one Certify button in the garage books the next morning; the car can be driven in the meantime with its old cert. |
| C-5 | The office's name and the investigator character need screening and the Era 2 team's sign-off. | Small | Ledger L-47 |
| C-6 | The Financial District cameras assume map content. | Small | Ledger L-48: check with the map program |

**Verdict:** PASS after fixes C-1 to C-4. L-45 closed (22.7).

Progress: 22 of 100 | Ledger: 48 small issues (L-20, L-45 closed) | Next: Gate 23 The roster table.
