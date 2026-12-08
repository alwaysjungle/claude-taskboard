# Fortuna Bay Street Racing: Road to 100
## Gate 94: Multiplayer racing

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Racing on top of Era 2's multiplayer framework (Gate 1: owned by Era 2 Phase 1; A-08: other players can appear on the Night Ring). This gate says how two players race each other with the same rules as the single-player night, how stakes and slips stay honest between players, how player crews fit SC-13, and how trading (L-75) and livery sharing (L-88) work.

**Read before writing:** Gate 1 (A-08, SC-13, RP-4, RP-6, RP-7, the boundary table), Gate 4.4 (matching, the bully tax), Gate 5 (Nerve, Ram), Gate 9 (stakes, anti-farming), Gate 21 and 41 (markets, D-R70 flood cap, L-75), Gate 52 (liveries, L-88), Gate 57 (the player's crew isn't a faction), Gate 60 (flashing), Gate 63 (RI-006), Gate 68 (team battles), Gate 69 and 70 (slips, welching), Gate 72 (heat), Gate 74.2 (the player isn't seeded), Gate 89 (parties), Gate 92 (leaderboards).

**Pass criteria.**
1. A duel between players uses Gate 5's rules unchanged, decided by the server.
2. No player can be robbed of a stake or a slip, and no player can farm another.
3. Player crews don't become invented factions (SC-13).
4. L-75 and L-88 get rules.

### 94.1 Players on the night

- **Same world, same rules.** Other players appear on the Night Ring, the mountain and at parties and meets. You find them as you find rivals: headlights in the mirror, a car on the promoter's board, a look you recognise (87.4). No menu matchmaking, no markers (RP-6).
- **Flashing** works exactly as Gate 60.1. Gate 4.4's matching and the bully tax apply between players as between player and rival, using each car's rated SI.
- **The server decides.** Nerve, drains, Pressure, cracks and the finish are computed on the server from both cars' positions; neither client decides who won.
- **AI rivals** share the night with players. They flash and call out players by the same rules (87.3), and a rival's notebook memory of each player is that player's own.

### 94.2 Stakes and slips between players

- **The Club holds everything.** Between players, the stake and any slip go into escrow with the Peninsula Club's runner before the start, as at the G-Mafia's count (81.2). The winner is paid at the finish. **Players can't welch on players**, so the Blacklist never involves two players.
- **Slips** follow Gate 69's rules (±50 SI, slip plus to 100, no sacred, liened or loaner cars). A player's slip needs both players to confirm on the stake wheel **twice**, the second time after the line-up.
- **Disconnects.** A disconnect before the finish ends the duel with **no result** and the escrow returned. Three disconnects in a game week while losing make the next one count as a loss.
- **Anti-farming between players** (Gate 9.6): the same two players' second win in a night pays 50%, the third pays nothing, and full pay returns after 3 game nights. A player can't win the same car from the same player twice in a season.

### 94.3 Player crews

- Players can form a **crew** of up to six. A crew is a group of friends, not a faction (Gate 57 C-2, SC-13): it has no turf, no standing, no welch rate and no seat in the Club's teams' table.
- **Crew battles.** Two player crews can race Gate 68's team battles against each other, with the same orders and the same Nerve rules, at any party or on the Ring. A player crew can also take a faction's ringer seats (68.1) as individuals.
- **The drivers' table** (74.2) is the same for everyone: each player scores as an independent, as in single player.

### 94.4 Shared boards

- **Times under the overpass** (RI-006) and **the records** (92.1) include other players on your server: you can find another player's name sprayed under a section, cross it out and spray yours.
- **The Wall** (92.2) shows the server's players with street names alongside the rivals.
- There's still **no menu leaderboard**: every board is found in the world.

### 94.5 Trading (closes L-75)

- Players trade cars and parts **face to face at a meet** (89.5), through a trade window both players confirm.
- Trades are paid in **clean cash** only, and both cars must be titled. A ghost car can't be traded between players.
- **The flood cap** (D-R70) counts a trade as a sale. A car bought or won can't be traded again for **one game week**, which stops gifting rings and money-for-cash trades.
- Parts trade as Gate 41's used parts, with their grades and brands shown.

### 94.6 Shared liveries (closes L-88)

- Players share livery designs (Gate 52) through Pull-Off's **readers' rides** pages, read in the garage (91.1).
- **Moderation rules:** no real brands, logos or names (briefing 8.3, D-R37); no real-world hate symbols or extremist marks of any kind; no sexual content; nothing that targets a real person. Text and shapes are filtered on upload, every shared design can be reported, and reports are reviewed by people before a design comes back. The Era 2 program builds the tools (L-129).
- A shared livery can be used by others; the designer's name stays on it.

### 94.7 Griefing

- **Ramming** another player costs Gate 5.3's Ram drain as usual. A player who Rams other players three times in a game week is marked **"rammer"** to other players: their flashes show a red tell, and other players can refuse them with no Rep cost.
- **Police** treat each player's heat separately (Gate 72). Dragging police into another player's duel stops your car, not theirs (D-R260 applies to whoever is stopped).
- **Parties** belong to their hosts: a player can't start races in the lane or block the flag-dropper; the Club's runners remove a player who does for the night.

### 94.8 Decisions

| ID | Decision |
| --- | --- |
| D-R354 | Players race each other by the single-player rules, found in the world, decided on the server; AI rivals flash and remember each player separately |
| D-R355 | Between players, stakes and slips are held in escrow by the Club (no welching between players); slips confirmed twice; a disconnect is no result, but the fourth while losing in a game week counts as a loss; anti-farming as Gate 9.6, and no car won from the same player twice in a season |
| D-R356 | Player crews of up to six are friends, not factions: crew battles by Gate 68's rules, ringer seats as individuals, no turf, standing or teams' table seat |
| D-R357 | Shared boards (overpass times, records, the Wall) include the server's players; no menu leaderboard |
| D-R358 | Trading face to face at meets, clean cash, titled cars only, counted by the flood cap, a one-week hold on bought or won cars (closes L-75). Livery sharing through Pull-Off's readers' rides with the moderation rules in 94.6 (closes L-88); ramming players three times a week marks you as a rammer |

### 94.9 Idea man

No new pitch. RI-065 waits for the critic session at the end of the phase.

### 94.10 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Two players settling a slip with no enforcement would invite welching and scams. | **Large** | Fixed: Club escrow, confirmed twice (94.2) |
| C-2 | Rage-quitting a losing duel would dodge the stake. | **Medium** | Fixed: no result at first, but repeated disconnects while losing count as losses (94.2) |
| C-3 | Player crews could become the invented racing crews SC-13 removed. | **Medium** | Fixed: friends, not factions, with no turf or seat (94.3) |
| C-4 | Trades could launder dirty cash or feed real-money sellers. | **Medium** | Fixed: clean cash only, titled cars, flood cap, a one-week hold (94.5) |
| C-5 | Shared liveries could carry hate symbols or real brands. | **Medium** | Fixed: the moderation rules in 94.6, with filters, reports and human review |
| C-6 | The moderation tools and the server need the Era 2 program. | Small | Ledger L-129 |

**Verdict:** PASS after fixes C-1 to C-5.

Progress: 94 of 100 | Ledger: 128 small issues (34 closed) | Next: Gate 95 Item database.
