# Fortuna Bay Street Racing: Road to 100
## Gate 93: Live seasons

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** What keeps the night going after Legend (Gate 8: "70 to 90 hours to Legend, then the live seasons"). Many gates hang rules on "a season": the Club's competition (74.4), the aces' falls and returns (86.2), the tourists' visits (86.3), the Last Toll's return (86.4), the Wall's fading (92.2), the FBMSA championship (90.3). This gate puts them on one calendar, defines what changes from season to season so no season plays the same, writes the **legend circuit** that Gate 8 promised and no gate built, and sets the rules any live-service update must follow.

**Read before writing:** the briefing (MD-09: no one-time events; the world clock), Gate 1 (EX-11, EX-12), Gate 8 (Legend tier and its unlocks: "the Last Toll; the legend circuit; one-off cars"), Gate 9 (Legend stakes), Gate 21 (market drift), Gate 70 (concours), Gate 74.4 (the season), Gate 76 to 88 (rivals), Gate 86 (aces, tourists, the Last Toll), Gate 87 (the rival file), Gate 90 to 92. Declined ideas checked: RI-064 (rivals moving between tiers; its return conditions in session 14).

**Pass criteria.**
1. One calendar holds every weekly, monthly and seasonal rule, with nothing that happens only once.
2. Each new season changes something the player has to read again.
3. The legend circuit exists, with a rule and a reward.
4. Nothing brings back RI-064 as declined.

### 93.1 The calendar

A **season** is 7 game weeks: 6 Club rounds and an off week (D-R273). Racing assumes the Era 2 world clock runs **one game day in 48 real minutes**, so a season is about 39 hours of play. The world clock belongs to the Era 2 program (A-13, L-127).

| Every | What happens | Gate |
| --- | --- | --- |
| **Night** | Pull-offs fill, flashes, call-outs; heat decays; KBAY's rumour | 60, 72, 91.7 |
| **Game week** | One Club round per stage; two open parties and two meets per tier; one hired gun per Hostile faction at most; sanctioned club racing at the weekend; the Long Shed's fee | 74, 89, 85, 90, 46 |
| **Game month** | Pull-Off and Street Value; the concours; sponsor invitationals; the shoot-out; the Wall's touch-up | 91, 70, 90, 92 |
| **Season** | Stage champions and team moves; the FBMSA championship; aces' falls and returns; each tourist's 2-week visit; the Last Toll's return if the Black Toll was won; faded names painted over; the legend circuit (93.3); the season's changes (93.2) | 74, 90, 86, 92 |

### 93.2 What changes each season

At the off week, the world clock makes these changes, each one readable at meets, in Pull-Off and on the Wall:

| Change | Rule | What the player has to do |
| --- | --- | --- |
| **Teams move** | Gate 74's table: the top 4 play-in teams up, the bottom 4 playoff teams down (the houses and wildcards never drop) | Find out who's racing at your stage now |
| **Aces fall and return** | One in five falls off-screen; the ones you dethroned come back with a revenge call-out (86.2) | Read the Wall and the magazine |
| **Rebuilds** | One rival in four rebuilds their car: new parts, or a new car from their faction's pool **at the same tier** (Gate 76.4), built honestly. Their SI is hidden again (D-R14) and their notebook entry is marked "out of date" until you race them | Race them again before you trust the notebook. Tier moves stay out (RI-064 was declined) |
| **The hosts' order** | The Club rotates which faction hosts each round, so the main events (74.3) come in a new order | Plan which car to build for which week |
| **The market** | Each model's demand is re-rolled within 0.85 to 1.25 (21.6), so the season's cheap cars change | Read Street Value |
| **One new rumour chain** | One barn find, one secret race venue and one rare car's whereabouts start a new rumour chain (Gates 19, 73) | Listen at meets and to KBAY |

### 93.3 The legend circuit

Gate 8 promised it at Legend; here it is.

- **Who:** Legend-tier drivers: the player, the six bosses, Kanzaki (or his successor, 83.1) and the three Tier 5 freelancers.
- **What:** one race a game week for the six race weeks of a season, each at a great house's ground in its boss's signature race (86.1), with the boss racing. The final week is the full descent from the summit (Gate 64), run against the top pass crew's leader.
- **Stakes:** the Legend band (Gate 9.2), with a purse of 10× to the circuit's winner at the off week.
- **What it gives:** the circuit's winner is invited to put their car on the cover (91.3) and, on the Wall, their name is touched up in gold for the next season. A player who wins the circuit and the championship's drivers' title in the same season draws the next season's first tourist straight to them, with no rumour chain (86.3).
- **It recurs** every season, so a Legend player always has a calendar to defend.

### 93.4 Rules for live-service updates

If Era 2 runs as a live service (the Era 2 program decides, L-128), racing's rules hold for anything added:

- **New cars** go through carcalc, Gate 4's classes and Gate 44's ceilings like the 500, with no real branding (D-R37). They join faction pools by Gate 76's filters.
- **New rivals** go through `tools/rival_roster.py`'s checks: the faction allocation, the fit rule and name screening (87.2).
- **Nothing is time-limited for good.** A seasonal car, event or trophy comes back in a later season (MD-09). Nothing is sold that changes a car's stats outside the parts system (RP-4's honesty).

### 93.5 Decisions

| ID | Decision |
| --- | --- |
| D-R350 | The calendar in 93.1: a season of 7 game weeks; racing assumes one game day in 48 real minutes (about 39 hours a season), owned by the Era 2 world clock (A-13, L-127) |
| D-R351 | Each season: team moves, aces' falls and returns, one rival in four rebuilt at the same tier with SI hidden again and the notebook marked out of date, the hosts' order rotated, demand re-rolled, one new rumour chain |
| D-R352 | The legend circuit: Legend drivers, six weekly races at the great houses' signature races plus the full descent against the top crew's leader, Legend stakes, 10× to the winner, a cover invitation and a gold name on the Wall; winning it and the drivers' title brings the next tourist directly |
| D-R353 | Live-service updates follow 93.4: new cars and rivals pass the same tools and checks, nothing is time-limited for good, nothing sold changes stats outside the parts system (L-128) |

### 93.6 Idea man

No new pitch. RI-065 waits for the next critic session.

### 93.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Gate 8 promised a legend circuit and no gate built it. | **Large** | Fixed: 93.3 |
| C-2 | Season rebuilds could bring back RI-064. | **Medium** | Fixed: rebuilds stay at the same tier and faction; no tier moves (93.2) |
| C-3 | Seasons that change nothing would make Legend a loop of reruns (EX-12). | **Medium** | Fixed: six changes every season, each one something the player has to read again (93.2) |
| C-4 | A live service could sell power and break RP-4. | **Medium** | Fixed: nothing sold changes stats outside the parts system (93.4) |
| C-5 | The game-clock ratio is the Era 2 world program's call. | Small | Ledger L-127; assumption A-13 added to Gate 1 |
| C-6 | Whether Era 2 is a live service is the Era 2 program's call. | Small | Ledger L-128 |

**Verdict:** PASS after fixes C-1 to C-4.

Progress: 93 of 100 | Ledger: 127 small issues (32 closed) | Next: Gate 94 Multiplayer racing.
