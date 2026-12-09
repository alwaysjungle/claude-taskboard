# Fortuna Bay Street Racing: Road to 100
## Gate 38: Sponsor stickers

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The fixed rule from the director's prompt: **stickers give +1 hp each, capped at +15.** This gate also covers the 45 sponsors whose stickers they are, and the sponsor deals that pay clean money (Gate 9.1) and tie the player to the city's factions.

**Pass criteria.**
1. The fixed rule is implemented exactly: +1 hp per counted sticker, at most +15. It is a real physics input (`hp add 1`), so the dyno shows it, and it is never cosmetic-only.
2. There are 45 sponsors, and getting stickers is easy while getting deals is earned.
3. Sponsor deals are a loop decision with conditions and consequences, not passive income.

### 38.1 The rule

- Every sponsor sticker on the car adds **+1 hp**, up to **+15**. More stickers can go on for the look, but they don't add power past 15.
- Only stickers from the 45 sponsors count. Custom livery decals (Gate 52) don't.
- It's the street's oldest joke, and the dyno honours it: the sticker line shows on the dyno sheet as "+1 hp (sponsor)", each one.

### 38.2 Getting stickers

| Source | Sticker |
| --- | --- |
| Buying any part from a brand (Gate 39) | That brand's sticker, free in the box |
| Shopping at one of the six stores | That store's sticker |
| A sponsor deal (38.3) | The sponsor's sticker plus its paint placement, which is required |
| Winning a sanctioned event (Gate 90) | The event's partner stickers |

A new player reaches +5 hp in a week without trying. The cap of +15 is reached by anyone who builds a car properly. That keeps the rule as fun and honest as it was meant to be: everyone gets their stickers.

### 38.3 Sponsor deals

| Deal level | Needs | Pays (clean, weekly) | Condition | Breaking it |
| --- | --- | --- | --- | --- |
| Local | Regular | $300 | The sticker visible on your main car; win 3 duels a week | The deal ends; that sponsor won't deal again for 2 game weeks |
| Regional | Known | $2,000 | Bonnet or door placement; one crowd win a week (party or crowd present) | As above, and other regional sponsors hear |
| Name | Feared | $10,000 | Livery placement; a placing at a competition round (SC-13) each fortnight | As above, plus −Rep |
| Headline | Name on the Wall | $40,000 | Full livery; win your competition round each month | As above, and a magazine story about it (Gate 91) |

- **Exclusivity.** One sponsor per category (two turbo brands can't both be on the car, two energy drinks can't share a door).
- **Up to three deals at once.** Juggling conditions is the decision. Taking a Name deal means turning up to the competition when you'd rather be hunting a rival.
- **Clean money.** Deals are the sponsor side of Gate 9.1's clean income.

*Note added at Gate 91 (D-R345): a Name or Headline sponsor reads the Bay Herald's police blotter. One impound or arrest line a month is forgiven; a second breaks the deal as above.*

### 38.4 The 45 sponsors

| Group | Count | Who |
| --- | --- | --- |
| Parts brands | 30 | Thirty of Gate 39's forty brands run sponsorships (the rest only put a sticker in the box) |
| The six stores | 6 | Redline Supply, Gold Rim Kings, Atelier Veloce, Pull-A-Part Cathedral, Neon Two-Stroke, Mud Pope Outfitters |
| City businesses | 9 | Fifth Street Tyre & Lube · the Night Owl Diner · KBAY 99.7 "The Night Shift" (radio) · Thundercan Energy · Harbourside Towing · Lucky Lot Motors · the Deadstock Exchange (Hype Row) · Kobe-ya Pachinko · the Palazzo |

**Faction fronts.** Three of the city sponsors are fronts for the factions of SC-13: **Kobe-ya Pachinko** (Kuro-Kai, whose parlours wash money in the story canon), the **Deadstock Exchange** (the Sneakerheads) and the **Palazzo** (the G-Mafia's count). Their deals pay 50% more than their level. Wearing their sticker counts as being **associated**: that faction's racers treat you as friendly, its rivals call you out on sight (like house colours, RI-032), and dropping the deal is an insult that costs standing (Gate 79). Standing effects need the Era 2 gang system's sign-off (as RI-032).

### 38.5 The idea man (Gate 38 pitch; vote in session 7)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-044 | **Sponsor-poaching.** When you beat a rival who carries a sponsor deal in front of a crowd, their sponsor approaches you with their deal (same level), and the rival loses it if you accept. They'll want it back, and they'll call you out for it. | Sponsor deals become something you win from named rivals in public, and every deal you hold is a target |

**Session 7 result: RI-044 adopted** with conditions (racing_ideas.md, session 7). A rival's deals can be read from stickers or livery. The offer only comes after a class-matched public win, once per rival per deal, and respects 38.3's rules. Turning it down costs nothing.

### 38.6 Decisions

| ID | Decision |
| --- | --- |
| D-R126 | Fixed rule implemented: +1 hp per sponsor sticker, cap +15, applied as hp in the physics and shown on the dyno |
| D-R127 | Stickers come free with parts and store purchases; deals at four levels with conditions, exclusivity, at most three at once |
| D-R128 | 45 sponsors: 30 parts brands, the 6 stores, 9 city businesses including three faction fronts |

---

### 38.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Free stickers make the +15 hp universal, so the rule does nothing. | **Medium** | Kept on purpose and stated. The rule is a fixed joke with a real number, and everyone gets their stickers. The gameplay is in the **deals** (38.3), which are earned and conditional. |
| C-2 | Faction-front sponsors tie racing into the gang system, which racing doesn't own. | **Medium** | Fixed: racing defines only the racing effects (call-outs, friendliness at parties). Standing changes go to Gate 79 and the Era 2 gang system, flagged for sign-off. |
| C-3 | City sponsor names need the screen. | Small | Ledger L-71 (with L-25) |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 38 of 100 | Ledger: 71 small issues (11 closed) | Next: Gate 39 Parts brands.
