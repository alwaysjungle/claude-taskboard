# Fortuna Bay Street Racing: Road to 100
## Gate 42: Black market and prototype sources

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The last two ways to get parts. The **black market** opens at Tier 4 (Gate 8: "a parts dealer's call") and takes dirty cash only (Gate 9). **Prototype parts** open at Tier 5 (Gate 8). They're one-of-a-kind, $100,000 to $600,000, never legal, Pro tools, failure ×2.5 (Gate 26.3).

**Pass criteria.**
1. The black market has a clear reason to exist next to Redline's back room (Gate 40). Its prices carry a risk, not just a discount.
2. Every black-market item already promised by an earlier gate is here: methanol (Gate 29), fake plates (Gate 22), engine re-stamping (RI-024).
3. Prototype parts are found, not bought off a shelf (RP-6). They're one-of-a-kind and recur, so missing one never locks a player out for good.
4. Nothing in this gate breaks Gate 26's ceilings. A Prototype part is still Prototype tier, and Gate 44 caps the build.

### 42.1 The black market

**Where.** The Quartermaster's tunnels under the Powderkeg Quarter (MA-16, "smuggling tunnels below"). The entrance moves every few weeks, and the dealer phones you with the new one (RP-6). The faction behind the Quartermaster is left to the Era 2 gang system (Ledger L-77).

**Access.** Tier 4 (Feared). The first call comes after your first boss-tier race (Gate 8). Dirty cash only.

| Goods | Price | The catch |
| --- | --- | --- |
| **Stolen parts** (Race and Pro) | ×0.60 of the new branded price. Condition Good or Worn | **Hot for 2 game weeks.** A police inspection (a stop, a raid, an impound) finds a hot part: it's seized, you're fined its new price, and it goes on your fraud record (Gate 22). 1 or 2 pieces a week, never a chosen one |
| **Smuggled parts** (Race and Pro, including the five Atelier-only brands) | ×0.90 | Not hot, but no receipt. Counts as a fraud-record risk if the car is certified (Gate 22.4) |
| **Methanol** (Gate 29) | +$300 a night | Needs a Race fuel system |
| **Fake plates** (Gate 22) | $1,500 | As Gate 22.3 |
| **Engine re-stamping** (RI-024) | $8,000 | Fakes matching numbers. The concours judges catch it 1 time in 3 (Gate 19) |
| **Clean papers for a ghost car** (Gate 22) | 25% of the car's value | As Gate 22's laundering, A-09 |
| **Prototype rumours** | $5,000 a rumour | Where a prototype part is right now (42.2). It's always true, and rivals can buy the same rumour |

**Why come here instead of Redline's back room.** Stolen parts are about 40% cheaper, if you accept being hot for two weeks. Smuggled parts are the only way to get Atelier-only brands for dirty cash. And it's where prototype hunts start.

### 42.2 Prototype parts

**There are 30 prototype parts in the world. Each one is a single named object.** Each has Prototype-tier stats for its category (Gates 27 to 37) and one **quirk**: what makes it unique and unreliable.

| Source | How many | How you get one |
| --- | --- | --- |
| **Makers' test programmes** | 10 | A maker (Gate 2) lends you a prototype if your Rep and car fit. You must race it in public 10 times within 4 game weeks (the maker sends someone to watch). Do it, and it's yours. Miss it, and they take it back. Break it, and you pay for the rebuild |
| **Ishigami works crates** (Gate 20) | 6 | Inside the recurring crate drops. Pro tools to fit |
| **Bosses' cars** (Gate 86) | 8 | Fitted to the great houses' bosses' cars. Won by pink slip (Gate 69) or by taking two parts instead of the car (RI-047, adopted, counting the prototype's value) |
| **The Lantern Rooms** collector house (Gate 21) | 3 | One comes up at each quarterly major sale. Clean cash, papers "for display only" |
| **Black-market rumours** (42.1) | 3 | Stolen prototypes. They're hot permanently, and the maker wants them back (a call-out from its test driver) |

**Recurrence.** A prototype part is never lost from the world. If it's wrecked, the maker rebuilds it in 2 game weeks and it goes back to its source. If a rival gets it first (RI-023), it sits on their car, and you can win it from them. Selling one to the Cathedral is refused: Brother Lou sends you to the Lantern Rooms.

**Examples** (working names; stats are Prototype tier for the category):

| Part | Category | Source | Quirk |
| --- | --- | --- | --- |
| Kagerou "Kagerou-0" twin-turbo kit | Forced induction | Test programme (Kagerou Motors) | Sequential layout. Spools in 0.6 s, but the second turbo fails at 1 in 40 nights instead of 1 in 100 |
| Ishigami "Kumo" rally gearbox | Gearbox | Ishigami crate | Shift time ×0.70. Only fits cars with a longitudinal engine |
| Brandvold carbon-ceramic brakes, test set 3 | Brakes | Test programme (Brandvold) | Fade ×0.6 and −6 kg. Useless when cold for the first 30 seconds of a race |
| Vauclair active-aero wing | Aero | Lantern Rooms | Downforce in corners with no drag on the straights. The ECU it needs is a second prototype part |
| "The Ferryman's" ECU | Ignition and ECU | Boss's car (Gate 86) | +12% power, a knock margin of +10. Locks your boost controller (RI-037) to its own map |

The other 25 are listed in Gate 95's item database (tools/data/prototypes.csv). *Note added at Gate 95: four of the test-programme parts start on the Lab Coat Cabal's cars (Gate 80), and the eight bosses' parts are placed in Gate 95.2.*

**The alien tourists (SC-14).** Their cars don't give up parts. The Men in Suits collect everything (Gate 86). No alien technology enters the build model, so Gate 44's ceilings hold.

### 42.3 Decisions

| ID | Decision |
| --- | --- |
| D-R140 | The black market is the Quartermaster's tunnels under the Powderkeg Quarter, from Tier 4, dirty only. Stolen parts are ×0.60 and hot for 2 weeks. Smuggled parts are ×0.90 and have no receipt. Methanol, fake plates, re-stamping, ghost papers and prototype rumours are sold here |
| D-R141 | 30 prototype parts, each one named and unique with one quirk, from five sources (test programmes 10, Ishigami crates 6, bosses' cars 8, the Lantern Rooms 3, stolen 3) |
| D-R142 | Prototype parts are never lost from the world: wrecked ones are rebuilt and return to their source, and the Cathedral won't buy them |
| D-R143 | The alien tourists' cars give no parts, and no alien technology enters the build model (taste call, logged) |

### 42.4 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-048 | **Hot parts have owners.** Every stolen part on the black market was stolen from a named rival. If that rival sees it on your car (RI-034's hood read at a party, or after a duel), they call you out to win it back. Turn them down and you lose Rep. Beat them and the part stops being hot. | The cheap route costs a fight with someone, not just a police risk. A stolen part becomes a target on your car, and the hood read at parties starts to matter. |

**Session 8 result: declined** (Maybe, Maybe, Yes). Beating the owner would clear police heat, which undoes 42.5 C-1. It could return with the heat kept and the owner named before purchase.

### 42.5 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Stolen Pro parts at ×0.60 with no limit made Redline's back room pointless at Tier 4. | **Large** | Fixed: only 1 or 2 stolen pieces a week, and you can't pick which. Each is hot for 2 weeks with seizure, a fine at the new price and the fraud record. The back room is still where you get the part you actually want |
| C-2 | One-of-a-kind prototypes could be lost for good if wrecked or taken by a rival, which would lock a player out of Tier 5 content. | **Medium** | Fixed by the recurrence rule (D-R142) |
| C-3 | A test programme's "10 public races in 4 weeks" could feel like a chore (RP-9). | **Medium** | Fixed: any race counts, including duels and parties you'd run anyway, and you can turn the loan down. It's a deal you choose, like a sponsor deal (Gate 38) |
| C-4 | Who runs the Quartermaster's tunnels is the gang system's call. | Small | Ledger L-77 |
| C-5 | The 25 unlisted prototype parts are deferred to Gate 95. | Small | Ledger L-78 |

**Verdict:** PASS after fixes C-1, C-2 and C-3.

Progress: 42 of 100 | Ledger: 78 small issues (15 closed) | Next: Gate 43 Engine risk and failures.
