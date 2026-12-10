Reviewed commit: 7af1172b67a3149eb5c2991b4bda520526f376d0
Deliverable: gates/gate-17_shotguns_mgs_snipers.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T06:49Z
Started: 2026-12-10T06:49Z
Finished: 2026-12-10T07:17Z
Tool calls: 114
Verdict: PASS

Attempt 1's R-1 is fixed on every point of its option (a) list. Version 2's other changes hold when checked against the rows: fire modes, follow-up times, the one fixed-fact list, the seven-shell slug pump, four mlpr values and the band edges. They break nothing I could find in the merged safari slot, the street ladder or across the arms catalogue. I found no Required finding. There are four Minor findings: one stale cross-thread record, two log details, a silver-source clash recorded with no conflict-register entry, and two row notes that the numbers do not bear out.

### Criterion (1)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L82: "Every Gate 10 field, in Gate 10's order (B2, B3, then WPN's `ext`), and where each row's value comes from"
> E: gates/gate-10_item_database.md L238: "the gear fields (B3) are present on every Item and Service row"
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."

My own script read Gate 10's schema at the commit: 28 B2 core fields, 17 B3 gear fields and 11 WPN `ext` keys. C's field map names all 56 for each of the three classes (ST, SF, KY), with none missing, none extra and no empty cell. Every one of the 45 D rows has its 17 cells, and no cell holds both a value and a token. PENDING appears only in fields other gates own: `maker` (G23), `store` on street rows (G23), `web_markup` (G92) and the `more=` key of `combat_stats` (G27). No row Gate 17 owns has a PENDING token in a field Gate 17 owns.

Version 2's edits all resolve:
- the `modes` values are now Gate 15's set (ED-368);
- 0091's carry is "Heavy; carriage";
- four mlpr values moved (ED-369);
- 0005 to 0007 hold seven shells.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L156: "Pump, break, semi and drum shotguns; light, medium and heavy machine guns"
> E: gates/gate-17_shotguns_mgs_snipers.md L31: "0121 Tier I double rifle; 0122 Tier II double rifle; 0123 Tier III four-bore; each the key of one boss kind"
> E: gates/gate-17_shotguns_mgs_snipers.md L33: "No row is that gun, takes its name or look, or can be taken from, dropped by, won from or traded with the troop."

A's table maps every item of the roadmap entry to rows:
- pump (PU 0001 to 0008), break (BK 0021 to 0026), semi (SE 0041 to 0043) and drum or box-fed (DR 0051 to 0053) shotguns;
- light (LM 0071 to 0074), medium (MM 0081 to 0083) and heavy (HM 0091 to 0093) machine guns;
- bolt (SN 0101 to 0105) and anti-materiel (AM 0111 to 0116) rifles;
- elephant guns (EL 0121 to 0123).

SB-001's named types are present, including the sawn-off (0023), the punt gun (0061), the water-cooled gun (0081), the GPMG (0083) and the rotary (0093). The cookie-table gun is not offered, as the roadmap requires (L33; ED-350). L35 names the types that have no row, with reasons where one is needed: lever-action and bolt-action shotguns, the combination gun, the shotgun revolver, the semi-automatic sniper rifle, the volley gun, the trench-pattern pump and others. It also reserves 0124 to 0129 for further per-kind keys (ED-367). Each of the 11 sub-families has a handling row in B, as the Phase 2 preamble asks. Version 2 adds and removes no row.

One small gap is new: dropping the bullpup layout from 0008 (a1 M-6) leaves no bullpup shotgun, and L35 does not name the layout (O-4).

### Criterion (3)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L193: "G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k; G4 $1.125M to $1.5M; G5 $3.75M to $5M."
> E: gates/gate-06_stats_kit_rating.md L402: "| Safari rifles, scopes and haul rigs | $25k | $100k | $400k | $1.5M | $5M | C.6 tiers; F080 |"
> E: gates/gate-17_shotguns_mgs_snipers.md L226: "The slug pump's tube holds seven (0005 to 0007, all three grades alike, ED-368)"
> E: gates/gate-17_shotguns_mgs_snipers.md L236: "No row is equal or better on every key than a row at the same or a higher price."

I re-ran every check with my own scripts on the commit's rows rather than relying on E's statements.

**Graded rows.** I checked the merged safari slot: 52 rows, being Gate 14's 20, Gate 15's 8, Gate 16's 18 and Gate 17's 6.
- Every Gate 17 graded row sits in its grade's band.
- Points total the grade's share of the slot (Stopping power 100, Reach 50), and each lean stays within half of one rating's share.
- mlpr is 1 to 5, and wear is 0.6% (PU) and 0.75% (AM) per hunt, inside D.7's 0.5% ±50%.
- No price is shared and no lean repeats.
- No dearer row of a grade loses more condition per repair than a cheaper one.
- The trick-free G4 maximum ($1.44M) is under the $1.45M curio floor.
- Sample: 0114 ($1.33M, mlpr 2) sits after $1.3M at 3 and before $1.38M at 2; 0115 ($4.5M, mlpr 2) after $4.4M at 2 and before $4.6M at 1; 0116 ($4.95M, mlpr 1) is the dearest G5 row. All three match L198.

**Fixed facts (ED-368, on Gate 16's list).** I checked every pair in E1's table against the row data.
- With five shells, the slug pump won no fact against Gate 15's hunting revolver. The revolver wins follow-up (0.15 s against 0.5 s), range and carry (holster), and noise and hit class tie. With seven shells the pump wins magazine (7 against 6), so the pair is two-sided.
- At G4, AM wins range and Gate 16's BR wins follow-up.
- Every other pair has a win and a loss on each side.

**Street and key rows (39).**
- No row at the same or a lower price equals or beats another on all eight keys.
- After ED-369's four moves, mlpr never runs against price inside a sub-family.
- Bands, tiers and `price_ref` labels agree: 0081 ($27.5k), 0092 ($58k), 0112 ($33k) and 0113 ($61k) are H1, tier 1; 0093 ($240k) is H2, tier 2; the keys are tiers 1, 2 and 3.

**Across catalogues.** Against the street rows of Gates 14 to 16, only 0002, 0021 and 0022 beat another gate's row, Gate 14's hand cannon, as L248 says and XF-659 logs.

**Choice.** Each street row has a job that E2's "wins at" column and the row notes name, for example the fastest-raised pump (0004) and the only automatic shotgun (0053). Two notes are not true of the numbers (M-4).

### Criterion (4)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L369: "Every name is a kind, a period and a kind, or a historic generic term (coach gun, sawn-off, punt gun, anti-tank rifle, four-bore)."
> E: gates/gate-17_shotguns_mgs_snipers.md L146: "Compact pump gun with a conventional folding stock, two tubes side by side under the barrel"

I read all 45 names and art briefs. Every name is a kind, a period or a historic generic term. None names a maker, a model, a service designation or a nickname that I believe is real.

Version 2 made these changes:
- dropped "bullpup" from 0008 and "magnum" from 0104;
- redrew the art briefs of 0008, 0052, 0082 and 0113 (a1 M-6), so none now draws one product line's signature look.

XO-06's string is not a row name (L274). "The Quarry Lodge" and the SB-073 steward's name stay working names on Gate 3's screen list (ED-370 (4)).

### C0 (a)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L60: "Pick up a $260 single-barrel or a $780 riot pump and it fires with no tuition"
> E: gates/gate-17_shotguns_mgs_snipers.md L71: "The elephant guns are Era 2 keys (XG-042: Era 1 Nothing)."
> E: 01_roadmap.md L132: "each weapon family has its handling model (how it feels, what skill it rewards), its place in the economy and its era"

L59 to L71 hold all eight R-4 layers in order. Each layer is concrete:
- **Minute one:** the $260 and $780 guns.
- **Hour ten:** pump rhythm, the 6 m sawn-off, barrel heat after 150 rounds, lens flash, and the Known and Regular doors.
- **Hour fifty:** G4 or G5 behind Friend of the House, and one key per boss kind met and signed for.
- **Customization:** SB-003 parts and SB-004 finishes.
- **Stakes:** failure below 30%, heat, flash, noise, and a key as lost money.
- **Money:** $260 to $61k street, $240k rotary, $50k to $750k keys, $18.8k to $4.95M graded.
- **Links and Era 1:** both present.

B gives each of the 11 sub-families its feel, skill, failure tell and economy line, as the Phase 2 preamble requires. Version 2's hour-fifty and stakes lines now match ED-367.

### C0 (b)
Met: yes (M-3 is a missing register entry on a line this gate only passes on)
> E: gates/gate-17_shotguns_mgs_snipers.md L297: "Silver shot stays Lodge-only for handloaders too (SB-073 critic C), at Gate 26"
> E: gates/gate-11_information_rule.md L197: "the hunt is the supply chain (steal, melt, return before the moon sets)"
> E: sources/map/map_idea_ledger.md L937: "the only silver in the city fit for buckshot was the members' own trophies and cutlery"
> E: gates/gate-17_shotguns_mgs_snipers.md L291: "is kept by making the Poacher's meat-locker back room the Lodge's first door"

The gate handles these canon points correctly:
- The GDD's Poacher's stock and SB-073's Lodge are reconciled: the Poacher's back room is a Lodge door at Friend of the House, Gate 5 T5's back room (ED-348, ED-370). This is put to Rachel and the map thread as XQ-80.
- C.14's "won from smaller hunts" is read as Signs, leads or cash, never a key (ED-370 (3)).
- The cookie-table gun stays the troop's (DOC-04 19.4 row 77).
- Nothing contradicts a passed gate's rule (see C0 (i)).

One clash is recorded without a conflict-register entry. ED-354's last sentence passes SB-073 critic C's Fix ("silver shot stays Lodge-only for handloaders too") to Gate 26 as written. But adopted map idea MI-052 makes the clubhouse silver the only silver fit for buckshot, melted at an Iron Cradle foundry (GDD p11: "requires melted Boomer silverware buckshot"). Passed Gate 11 A10 calls that run the supply chain. The conflict register at the commit has no entry on silver.

I sort it Minor (M-3). Gate 17 writes no silver row and chooses no source. Gate 26 (AMO.SPL) and Gate 48 (MI-052's landing gate) are bound by both sources whatever this sentence says, so no later gate builds differently because of it.

### C0 (c)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L97: "100 (the monster safari, where the GDD's elephant rifles sit)"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L754: "| 100 | The monster safari:"
> E: gates/gate-17_shotguns_mgs_snipers.md L71: "The story's grounded guns only (XG-092), as ordinary weapons with no Codex (SB-001)."

- The keys carry DOC-04 19.4 row 100 (the monster safari, era 2) and `era_1` Nothing (XG-042).
- The cookie-table gun is row 77 and has no row here.
- The other rows are grounded kinds that 19.4 does not list (L97).
- Era 1 sees only the story's grounded guns, as ordinary weapons with no Codex.
- No row is above the Era 1 line.

### C0 (d)
Met: yes (M-2 includes a quote detail with no price effect)
> E: gates/gate-04_economy_model.md L343: "| F080 | SB-001 | Weapons, rocks to anti-materiel and heavy | $0 to $5M |"
> E: gates/gate-17_shotguns_mgs_snipers.md L69: "$260 to $61k street, $240k for the rotary, $50k to $750k for keys, $18.8k to $4.95M graded, all under F080."
> E: gates/gate-17_shotguns_mgs_snipers.md L234: "H1 $25,001 to $74,999, H2 $100,001 to $299,999 and H3 $400,001 to $1,124,999"
> E: 04_decisions_log.md L398: "Tier II keys sit in K2 ($180,000 to $199,999) and Tier III in K3 ($675,000 to $749,999)"

I checked the prices myself against Gate 4 and Gate 6 G:
- **Graded rows** sit at 75% to 100% of F001 to F005: $18.8k, $75.5k, $305k, $1.33M, $4.5M and $4.95M.
- **Keys** are half of F002, F003 and F004 ($50k, $200k, $750k), as ED-347 says, which fits Gate 6 G's "No points" for keys.
- **Street rows** sit on Gate 14's S1 to S4 and on H1 to H3 with ED-372's edges, which match Gate 18's ED-360. Tier follows price (Gate 10 B3).
- Every price is under F080's $5M, and no Gate 17 price equals a priced row of Gates 13 to 18.
- Resale is Gate 4's Store-new 70%, and L69's ranges are true of the rows.

One quote detail: ED-367 says its K2 and K3 bands ($180,000 to $200,000; $675,000 to $750,000) are "as Gate 18's ED-362 reads them", but ED-362 reads $199,999 and $749,999. No price can change, because ED-367's own no-shared-price rule already bars $200k and $750k (M-2).

### C0 (e)
Met: yes
> E: 00_program.md L34: "No real trademark or model name (gun, car, tuner, sneaker, clothing, watch, card, toy makers)."
> E: gates/gate-17_shotguns_mgs_snipers.md L301: "it echoes the title and werewolf-hunting premise of a 2022 horror game"

As for Criterion (4), I found no name or art brief that I believe is a real trademark, model name, catchphrase or franchise look. The two echoes attempt 1 raised are working names on Gate 3's screen list (ED-370 (4)). Nothing here rises to Required.

### C0 (f)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L376: "R-8: no row describes harm to a minor; no Troop 66 row; the troop's gun is never offered (ED-350)"
> E: gates/gate-17_shotguns_mgs_snipers.md L271: "a Gate 17 gun used against the troop in a competition scores points only, never a scout's injury (ED-011)"

- No row describes harm to a minor.
- Troop 66's arsenal has no row and cannot be taken from, dropped by, won from or traded with the troop (L33; Gate 10 E4). A gun used against the troop in a competition scores points only.
- Nothing nears Stein Island, and nothing science-fictional is in Era 1.

### C0 (g)
Met: yes
> E: reviews/gate-17/findings_a1.md L200: "the notes of 0121 to 0123, ED-347, ED-348 and XQ-81 all say a key gun is a finishing hit only on the one boss kind whose key_kit lists it"
> E: gates/gate-17_shotguns_mgs_snipers.md L257: "Rows 0121 to 0123, each a finishing hit on exactly one boss kind and sold only against that kind's Sign"
> E: gates/gate-17_shotguns_mgs_snipers.md L298: "Every further kind that needs an elephant gun gets its own KY row from serial 0124 onward"
> E: gates/gate-17_shotguns_mgs_snipers.md L279: "Gate 1 E and the Gate 2 addendum land no MI idea in sandbox Gate 17."
> E: working/sandbox_idea_ledger.md L475: "Fix: SB-007 keeps silver loads, so silver shot stays Lodge-only for handloaders too."

**a1 R-1, point by point against its option (a) list (a1 L199 to L203):**
1. *"L53, the notes of 0121 to 0123, ED-347, ED-348 and XQ-81 all say one boss kind":* met. B's EL row (now L57), the notes at L181 to L183, ED-347 (L290), ED-348 (L291) and XQ-81 (L313) each say the one boss kind whose `key_kit` lists the row. By design (ED-373), the decisions log keeps ED-347's and ED-348's v1 texts, and ED-367 supersedes them by quoting them. CROSS_THREAD_QUESTIONS still has XQ-81's v1 wording (M-1).
2. *"Gate 48 lists each KY row on one boss kind":* met. ED-367 binds Gate 48 (0121, 0122) and Gate 49 (0123) to one kind per row, and no row is listed on two kinds. Naming Gate 49 for Tier III is right: roadmap entry 49 holds the Tier III bosses.
3. *"Each further kind gets its own KY row (0124 onward), priced on ED-347's ladder by its tier":* met. ED-367 and L35 reserve 0124 to 0129, then the next free WPN.HVY serial. Each such row is priced inside its tier's key band with no shared price.
4. *"L62 and L64 match":* met. Hour fifty (L66) says one gun per kind met and signed for. Stakes (L68) says three Tier I kinds take three Tier I guns.

F's SB-073 line (L257) is now true as Carried. **R-1 is fixed.**

**The other ideas:**
- SB-001 is carried: handling per family, prices to $5M, and Codex pages 9 and 10 plus the shared family 8 page (ED-368 (5)).
- SB-073 critic A's and critic B's Fix lines are carried. Critic C's is sent to Gate 26 (see M-3 on how it is recorded).
- Declined SB-063, SB-064 and SB-075 are considered, with their Fix lines honoured where they touch this gate. Split SB-074 is pending XQ-65.
- No MI idea lands here. Gate 1 E lands MI-052 at sandbox Gate 48. The map ledger's "Gate 17" rows are the map program's Gate 17, and no session 5 or later MI idea names sandbox Gate 17.

### C0 (h)
Met: yes (M-1 is a stale register row, still marked Open)
> E: gates/gate-17_shotguns_mgs_snipers.md L378: "XQ-79 to XQ-81 are working assumptions, not decided"
> E: CROSS_THREAD_QUESTIONS.md L48: "Each of rows 0121 to 0123 serves at least one boss of its tier, or Gate 28 marks it Not used"
> E: gates/gate-17_shotguns_mgs_snipers.md L313: "each of rows 0121 to 0123 is listed on exactly one boss kind of its tier"

Everything waiting on Rachel or the map thread is marked as waiting, not decided:
- XQ-79 to XQ-81 are working assumptions.
- SB-074's tells wait on XQ-65.
- The Lodge's names wait on Gate 3.
- The Lodge's other doors and sites wait on the map thread (XQ-80).

The cross-thread register is out of date. Commit 7af1172 did not touch CROSS_THREAD_QUESTIONS.md (its last change is 604af7f), although the brief says it was edited. So XQ-81 there still states the v1 assumption ("serves at least one boss of its tier") and asks Gate 48 only. The gate's H and ED-367 say one kind per row, for Gates 48 and 49. The row is still Open, so nothing is presented as decided; it is a record out of date (M-1).

### C0 (i)
Met: yes (M-2 is a record gap in the log)
> E: 04_decisions_log.md L409: "the log keeps their v1 texts, and ED-367 to ED-372 are the record of each change"
> E: 04_decisions_log.md L388: "Known for the tactical and high-capacity shotguns, the punt gun, the early LMGs and the police rifle"
> E: gates/gate-17_shotguns_mgs_snipers.md L295: "Known for the tactical and high-capacity shotguns, the engraved over-under (0025), the punt gun"
> E: gates/gate-16_smgs_carbines_rifles.md L33: "completing family 8's pages (rifles: LV, BL, BR, AR, CB, DM) cuts it by 5% for every rifle and carbine"
> E: gates/gate-06_stats_kit_rating.md L385: "| Keys (C.14) | No points; required for one boss |"

Outside the gate file, commit 7af1172 touches only:
- the decisions log (ED-367 to ED-373 added, no older entry changed);
- the findings ledger (XF-659, the hand-cannon line for Gate 28);
- the roadmap's next-free-IDs line;
- the v1 archive and the fix brief.

None of these, and none of the new decisions, changes a passed gate's rule:
- **ED-367** fits Gate 6 G ("required for one boss"), Gate 10's `key_kit` (ED-213) and Gate 10 E1.
- **ED-368** uses Gate 15's `modes` values and Gate 16's fixed-fact list (ED-336, ED-340, ED-341). It puts SN, AM and EL on family 8's Codex page, as SB-001 names them and as Gate 16 a2 M-5 asked. Gate 16 B's own list still names its six sub-families only; a2 M-5 sends that line to Gate 16's next revision, so Gate 16's rule is unchanged.
- **ED-370** reads Gate 5 T5 as written.
- **ED-371** withdraws v1's wrong Gate 7 D2 towing citation and applies D1's bigger-haul rule.
- **ED-369 and ED-372** are internal; ED-372 matches Gate 18's ED-360.

One record gap: ED-373 says ED-367 to ED-372 record each change made to ED-346 to ED-353. But the gate's ED-352 adds the engraved over-under (0025) to the Known door, the log's ED-352 lacks it, and no new entry records the change (M-2).

### C0 (j)
Met: n/a
> E: gates/gate-17_shotguns_mgs_snipers.md L380: "No competition added. The safari's broadcast moments are Gate 47's; Citizen Strike's are Gate 71's"
> E: 00_program.md L34: "Mechanics and feel may echo the games, films and events Rachel has named"

Neither part applies:
- R-5's list names no reference for gun handling.
- Gate 17 adds no competition; the safari's and Citizen Strike's broadcast moments belong to Gates 47 and 71.

The Phase 2 handling-model rule is judged under C0 (a).

### C0 (k)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L381: "Troop 66: XQ-11's working assumption held (F, ED-350)"
> E: gates/gate-10_item_database.md L548: "Troop 66's arsenal has no row in any catalogue (XG-036; Gate 17's rule)."

The troop appears only as:
- the owner of the gun that is not offered (L33, ED-350);
- the subject of declined SB-075, which is not written;
- GP-15's line (points only, never a scout's injury).

No troop gun is a row, and nothing a player buys here bars the troop. XQ-11's working assumption holds.

### C0 (l)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L382: "No chore: no cleaning or upkeep loop. Reloads, barrel swaps and tripod set-up are timed inputs inside a fight"

- There is no cleaning or upkeep loop.
- Reloads, barrel swaps and tripod set-up are fight inputs.
- Repair is a store or bay visit (Gate 6 E).
- The Lodge's Sign is a hunt's payoff, not busywork. Handloading silver, if Gate 26 allows it, is Gate 26's to justify.

### Required corrections
None. Attempt 1's R-1 is fixed (C0 (g)).

### Minor findings
**M-1 (stale register row; C0 h).** CROSS_THREAD_QUESTIONS.md L48 still holds XQ-81's v1 working assumption, "Each of rows 0121 to 0123 serves at least one boss of its tier", asked of Gate 48 only. The gate's H (L313) and ED-367 now say each row is listed on exactly one boss kind, by Gate 48 (0121, 0122) or Gate 49 (0123), and that further kinds get their own rows from 0124. Commit 7af1172 did not edit that file. A fix shows XQ-81's row in CROSS_THREAD_QUESTIONS.md carrying the version 2 answer and naming Gates 48 and 49.

**M-2 (log details; C0 d, i).** There are two:
1. The gate's ED-352 (L295) adds the engraved over-under (0025) to the Known door. The log's ED-352 (L388) lacks it, and none of ED-367 to ED-372 records the change, although ED-373 says they record each change.
2. ED-367 quotes Gate 18's ED-362 bands as K2 $180,000 to $200,000 and K3 $675,000 to $750,000, but ED-362 reads $199,999 and $749,999. No price moves either way.

A fix shows a log line that records 0025's door, and ED-367's K2 and K3 bands either matching ED-362's or no longer attributed to it.

**M-3 (silver source recorded with no conflict entry; C0 b, g).** ED-354's last sentence (L297) and F's critic C line (L260) pass SB-073 critic C's Fix, "silver shot stays Lodge-only for handloaders too", to Gate 26 unqualified. Three sources say otherwise:
- adopted map idea MI-052 makes the members' silver "the only silver in the city fit for buckshot", stolen and melted into buckshot at an Iron Cradle foundry;
- the GDD's p11 says the Wolfman "requires melted Boomer silverware buckshot";
- passed Gate 11 A10 (L197) calls that run the supply chain the den never bypasses.

The conflict register at the commit has no silver entry. This is Minor because Gate 17 writes no silver row and decides no source; Gate 26 (AMO.SPL) and Gate 48 (MI-052) face both sources either way. Gate 18 a1 R-2 is the same clash on Gate 18's own rows. A fix shows a conflict-register entry naming SB-073 critic C's Fix, MI-052 and Gate 11 A10 for Gates 26 and 48, with ED-354's last sentence marked pending it.

**M-4 (two notes untrue of the numbers; L3).** L3 says every claim in the gate is true of the numbers as written, but two row notes are not:
- 0051 (L156) is called "the fastest full reload of any shotgun" at 2.4 s, yet 0021 reloads in 2 s (L147) and 0026 ties at 2.4 s (L152).
- 0003 (L141) claims "the longest tube reload of the pumps" at 6.4 s, yet 0008's two tubes take 8 s (L146).

A fix narrows each note to the rows it is true of (for example, the fastest of the magazine-fed shotguns, or the longest single-tube reload), or changes the numbers.

### Optional
- **O-1 (Codex, for Gate 28).** SB-001 fills a Codex page when a weapon is held, and the +5% comes with a completed family. ED-368 (5) puts EL on family 8's page, and ED-367 adds one KY row per boss kind, each sold only against a Sign. Gate 16's rifle bonus could then wait on keys for kinds a player never hunts. Gate 28 could say whether KY rows count toward completing family 8.
- **O-2 (who writes further keys).** ED-367 says further kinds get KY rows from 0124 but not who writes them. Gate 10 E1 answers it: Gate 17's next revision, with a findings-ledger row, on Gate 48's or 49's list. Saying so in ED-367 would spare Gates 48 and 49 the search.
- **O-3 (Lodge owner).** ED-370 gives the Lodge to Gate 47, but roadmap entry 47 and the cross-system table (XL-072 is the nearest row) do not mention it. Gate 28 could add the link.
- **O-4 (bullpup layout).** Version 2 removed the only bullpup shotgun layout (0008, a1 M-6), and L35's gap list does not name the layout. Name it there, or give a later row a generic bullpup look.
- **O-5 (key resale).** KY rows resell on the Fence ladder (L104). Gate 23 or 28 could state that a resold key never returns to any stock, so the Sign rule cannot be bypassed second-hand.

### Earlier passed gates still stand
- **Gate 3:** not reread. Every name is a kind, and ED-370 (4) puts the Lodge's two working names on its screen list.
- **Gate 4:** F001 to F005, F080 ($0 to $5M) and resale at Store-new 70% are used as written.
- **Gate 5:** T5 stands: doors by rank, the Friend back room, the robbery and ban losses that close the Poacher's Lodge door, and buying never raising rep.
- **Gate 6:** D.7's brackets and slot, and G's bands, points, spreads, mlpr, wear, curio floor and keys with no points, all hold.
- **Gate 7:** D1's bigger-haul rule is applied (ED-371 (3)), and D2 is trunks only; v1's towing citation is withdrawn.
- **Gate 8:** not reread. XG-042 (read through Gate 12 C) stands, and ED-370 keeps the Poacher's back-room door at Friend.
- **Gate 9:** A2 and A3 are untouched. Keys and guns are carried items under A2.
- **Gate 10:** the schema, the token rule, tier by price, E1's owner-writes-its-rows rule, `key_kit` (ED-213) and E4 all stand.
- **Gate 11:** the Lodge is found by rumour, not marked. A10's Wolfman supply chain stands, with M-3 for the record.
- **Gate 12:** XG-036, XG-042, XG-087, XG-092 and XG-122, and GP-10, GP-12 and GP-15, stand.
- **Gate 13 (parked at version 4):** ED-316's same-price reading is followed.
- **Gate 14:** rows and E stand. XF-659 logs the hand-cannon line for Gate 28 (a1 M-8).
- **Gate 15:** ED-322's `modes` values, the 0.15 s double-action pull and the hunting revolver's six shots (five at G4) are read as written.
- **Gate 16 (passed):** ED-336 and ED-340's list and ED-341's modes are used. Family 8's shared page follows SB-001. Gate 16 B's own page list is for its next revision (a2 M-5).
- **Gate 18 (version 1, in review; noted, not judged):**
  - Its keys are still per tier; its a1 R-1 asks for Gate 17's per-kind rule.
  - Its ED-362 bands are the ones ED-367 misquotes (M-2).
  - Its L442 says its 0001 beats Gate 17's punt gun (WPN.HVY.0061), a cross-catalogue line for Gate 28.
  - Its Lodge-only loads (its a1 R-2) are the same family as M-3.
  - ED-371's list of mounted guns matches its A.

### What I read
I read only the reviewed commit, through git show or copies extracted to /tmp, and edited and committed nothing. My own `python3 -I` scripts ran outside the repository. They:
- parsed all 45 rows, the field map and B's spans;
- checked bands, tiers, prices, points, spreads, wear and mlpr;
- checked the 52-row merged slot and its fixed-fact pairs;
- checked street dominance inside Gate 17 and against Gates 14 to 16;
- checked all 48 evidence quotes in this report against the commit, with the checker's own rules (all found).

The tool-call count includes this hand-back call. No memory was used.

**Brief and deliverable**
- reviews/gate-17/brief_a2.md (working tree; it is not in the reviewed commit).
- gates/gate-17_shotguns_mgs_snipers.md, version 2, in full.
- working/gate-17_shotguns_mgs_snipers_v1_archive.md, diffed row by row.
- working/fix_brief_g17_v2.md.
- reviews/gate-17/findings_a1.md.

**Program files**
- 00_program.md: R-1 to R-10, section 3 step 5, section 7.
- 01_roadmap.md: C0, K1 to K4, the Phase 2 preamble, entries 17 and 47 to 50.
- 04_decisions_log.md: ED-345 to ED-373, with ED-362.
- 02_findings_ledger.md: XF-659.
- CROSS_THREAD_QUESTIONS.md: XQ-79 to XQ-81, and its git history.
- working/conflict_register.md.
- gates/cross_system_table.md: XL-072.
- tools/check_gates.py.

**Gates**
- Gate 1: E (MI-052's landing). Gate 2: the addendum's MI landings. Gate 4: F001 to F005, F080. Gate 5: T5. Gate 6: D.7 and G.
- Gate 7: D1 and D2. Gate 9: A2 and A3. Gate 10: B1 to B4, E1, E2 and E4.
- Gate 11: A10 and ED-216. Gate 12: C (XG-042).
- Gate 14: rows, carry, 0072 and 0095. Gate 15: B and the hunting revolver. Gate 16: B, E1, rows and carry.
- Gate 18: A, ED-360, ED-362, L93, L334, L338 and L442.
- reviews/gate-16/findings_a2.md: M-5. reviews/gate-18/findings_a1.md: R-1 and R-2.

**Working files**
- working/ideas_session2.md: SB-073.
- working/sandbox_idea_ledger.md: SB-001, SB-007, SB-063, SB-064, SB-073 and SB-075, with votes and Fix lines.

**Sources**
- sources/gdd/appendix_c_rough_concepts_v2_12.md: C.14.
- sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-001.
- The GDD PDF, through pdftotext: the Poacher's stock, the Wolfman line on p11, and the cookie table.
- sources/map/map_idea_ledger.md: MI-052, MI-053 and the map "Gate 17" rows.
- sources/story/story_plan_doc/doc04_narrative_rules.md: 19.4 rows 77 and 100.

Verdict: PASS
No R-n.
M-1: CROSS_THREAD_QUESTIONS.md L48 still holds XQ-81's v1 assumption (Gate 48 only, "at least one boss of its tier"); update it to ED-367's one-kind wording for Gates 48 and 49.
M-2: The log's ED-352 lacks the gate's 0025 Known door with no new entry recording it, and ED-367 misquotes ED-362's K2 and K3 band tops ($200,000 and $750,000 for $199,999 and $749,999).
M-3: ED-354 and F L260 pass SB-073 critic C's "silver shot stays Lodge-only" to Gate 26 with no conflict-register entry against adopted MI-052's steal-and-melt silver and passed Gate 11 A10.
M-4: Two row notes are untrue of the numbers: 0051 is not the fastest shotgun reload (0021 2 s; 0026 ties), and 0003 is not the longest tube reload of the pumps (0008 8 s).
