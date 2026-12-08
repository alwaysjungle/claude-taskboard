# Fortuna Bay Street Racing: Road to 100
## Gate 88: Rivals integration check

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Check Phase 6 (Gates 76 to 87) as one system against the passed gates: the 300 rivals, the deeds, standing, welching, the one-offs and the story flags. List every change Phase 6 made to earlier gates, and close the phase.

**Read before writing:** Gates 1 (SC-13, SC-14), 4.4, 5, 8 (deeds), 18, 59 to 75 (the formats), 69, 70, 72, 73.4, 74, and 76 to 87; [`tools/rivals.py`](tools/rivals.py) and [`tools/rival_roster.py`](tools/rival_roster.py) were run for this gate.

**Pass criteria.**
1. Every promise Gates 1 to 75 made to the rival gates is kept or carried forward with a named gate.
2. Every tier deed can be met by the rivals that exist, on the tiers where they race.
3. Every change to a passed gate is noted in that gate and listed here.

### 88.1 Promises kept

| Promise | Where it was made | Kept in |
| --- | --- | --- |
| 300 named rivals from the real factions; freelancers; about 20 aces; 6 tourists; 1 legend | Gate 1 (D-R02, SC-13, SC-14) | 76.2; 86.1 (20 aces); the file (87.1): 300 |
| Every rival has a profile, crack and bark set | Gate 5.5 | rivals.csv; 87.5 |
| Name patterns for the player (about 40) | Gate 8 | 87.2 |
| Gate 10's placeholder bark | L-21 | 87.5 (closed) |
| One-offs: owner and builder for each | Gate 18 (D-R58, RI-019) | 86.5 |
| "If its owner falls" | Gate 18 | 86.2 |
| AI temperament for the save | Gate 43 | 87.3 |
| Bosses stake cars only in title races | Gate 69.6 | 86.2 |
| Sacred cars, about 10, none needed for a deed | Gate 69.4 | rivals.csv (10) |
| Welch rates for every group | Gate 70.2 | 70.2 now covers the mid tier, freelancers, tourists and the Last Toll |
| Recognition (RI-055) | The director's ruling | 87.4 (rivals); Gate 89 (crowd) |
| Weather preferences (RI-060) | Session 12 | rivals.csv; 87.3 |
| AI captains' orders | L-105 | 87.3 (closed) |
| The Peninsula Club, Lev Volkov, Kanzaki | Gate 1's story boundary | 86.6: flagged (L-119, L-120, L-121) |

### 88.2 The deeds, checked against the file

| Deed (Gate 76.7) | Who meets it | Where they are |
| --- | --- | --- |
| 2 to 3: beat a team's lieutenant and race one slip | 27 lieutenants; the circus and highway lieutenants race at Tier 2 | Every circus gang has its lieutenant at Tier 2 |
| 3 to 4: beat a team's leader | The four highway leaders at Tier 3; the Kirisame's Shin Okubo at Tier 3 | The Ring, the avenue, the dirt, the lower climb |
| 4 to 5: beat 3 playoff leaders and one pass crew leader | Nine playoff leaders at Tier 4; Okubo (Tier 3) or the two upper crew leaders (Tier 4) | Their grounds (86.1) |
| 5 to Legend: beat the six house leaders and the top crew's leader, and hold a Name on the Wall | Six bosses and Kanzaki at Tier 5 | Kanzaki needs a car with the Kirisame's mark and an upper crew's (83.2), both earnable on the way up |

No deed needs a weather-locked rival, a sacred car or a story character whose seat is still a flag: if the story rules Kanzaki out, Aoi Nakahara takes the seat (83.1).

### 88.3 Standing, checked

Every quirk that needs a standing level has a way to reach it:

| Needs | Ways up (Gate 79.2) |
| --- | --- |
| Castellano Respected (the stack plan) | Ringer seats, sponsor sticker, tribute |
| Kuro-Kai Respected (buying files) | The lift at the wheels (63.5); the Kuro-Kai take no ringers (83.4) |
| Deadstock Respected and Ally (authentication, forged papers) | Ringer seats, the Deadstock Exchange sticker (Gate 38), tribute |
| Eclipse Ally (the diplomatic plate) | Ringer seats, tribute |
| Crown Respected (racing them off the Hood) | Ringer seats, tribute |
| G-Mafia out of Wary | The dress code: +1 a night up to Neutral (81.2) |

### 88.4 Changes Phase 6 made to passed gates

| Gate | Change | Made at |
| --- | --- | --- |
| 8 | Deeds reworded; "Strays" now "freelance wheelmen" (closes L-95) | 76 |
| 10 | The walkthrough's bark replaced (closes L-21) | 87 |
| 68 | The Kuro-Kai neither hire nor serve as ringers | 83 |
| 70.2 | Welch rates for the mid tier, freelancers, tourists and the Last Toll | 80, 88 |
| 73.4 | Two crowd-hype rows: G-Mafia against the Cartel (+10%), a Crown round (+20%) | 81, 84 |
| 74 | The wildcards never drop to the play-ins | 81 |
| 76 | 76.3's note on bosses and the Kuro-Kai's five leaders; RI-064's result | 87 |
| 79 | The G-Mafia start every player at Wary; two new rows (show condition; beating the Red Lotus in front of a crowd) | 81, 82 |
| 80, 81, 82, 85, 86 | Leaders' cars changed to give every one-off an owner; five names screened | 86, 87 |

### 88.5 Ledger and ideas

- **Phase 6 ledger:** L-116 (extremist factions' presentation, director), L-117 (Trailer Park venue, map), L-118 (G-Mafia collectors, Era 2 gang system), L-119 (Lev Volkov, story), L-120 (Kanzaki, story), L-121 (the Peninsula Club, story), L-122 (bark tone review, director). Closed: L-21, L-95, L-105.
- **Ideas:** one pitch in the phase (RI-064), declined in session 14 with the conditions for its return. 24 adopted ideas stand.

### 88.6 Decisions

| ID | Decision |
| --- | --- |
| D-R329 | Welch rates completed in Gate 70.2: freelancers 5%; the tourists and the Last Toll 0% (the file carries Rugpull 40% and Men In Suits 0%) |
| D-R330 | Phase 6 closes with the checks in 88.1 to 88.3 and the change list in 88.4; the next phase is Culture (Gates 89 to 94), starting with Gate 89 street parties and meets (SC-12, RI-055's crowd side) |

### 88.7 Idea man

No new pitch.

### 88.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Gate 70.2 had no welch rate for the mid tier (Gate 80 said it added one, but the table wasn't changed), the freelancers, the tourists or the Last Toll. | **Medium** | Fixed: four rows added (88.6) |
| C-2 | The file gave the Rugpull Boyz and Men In Suits their group's welch rate, not their own. | **Medium** | Fixed in tools/rival_roster.py and re-run |
| C-3 | The Kuro-Kai's Respected level has only one way up, since they take no ringers. | Small | Accepted: the lift is there every night on the Ring and the mountain (63.5). No ledger item |
| C-4 | Phase 6 assigned 9 of the 20 one-offs to freelancers, who can be hired; a hired wheelman's one-off could become the player's by the back door. | Small | Already closed: a wheelman in your crew never puts their car up (85.1), and quitting takes the car with them. No ledger item |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 88 of 100 | Ledger: 121 small issues (32 closed) | Next: Gate 89 Street parties and meets.
