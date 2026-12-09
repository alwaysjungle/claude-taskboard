Started: 2026-12-09T06:19Z
Finished: 2026-12-09T06:37Z
Tool calls: 54 (all Bash, both date calls included; this hand-back is not counted)
Commit read: 30b0f21e2f287d3b5b492a36b108528917e43937. Nothing written or committed. No memory tools used.

# Criteria challenger's report (XE-04, Gate 11)

**Bottom line.**
- The three criteria and C0 are right and should stay.
- The reading of criterion 2 drifted. It started as *a guide cannot find this save's picks* (the GDD; a1). By a2 to a4 it had become *no legitimately held knowledge may move a lead's odds*. The gate's own promises drove the drift, each stronger than the last.
- That strict reading cannot be met. It also clashes with C0 (g), with Gate 2's P7 and P13, and with the gate's own agreement rule.
- a4 R-1 was sorted too high. a4 R-2 is right.
- Four logged readings (section 6) would end the habit of patching one channel per round.

## 1. What anti-guide requires

**The source.** GDD p13 (Section 7) says roaming skins are "Bound to a per-save randomized seed and live migration clock so online guides never work". The roadmap says "(2) The engine is anti-guide (Section 7's per-save seed)." Both are about where the seed puts things. Neither mentions truth rates.

**How the reading grew.**
- a1 required seeded picks, words that never give P4, and money that cannot skip the last step.
- a2 found that geography sorts truth, that a sale is a presence check, and that a candidate list plus the arrow pins a site.
- a3 said "so online guides never work" "fails for the truth layer".
- a4 found that free tells sort leads.

Each critic tested the gate's newest promise:
- v1: "cannot be told from a true one by its wording";
- v3: "where a lead points never tells whether it is true";
- v4: "true with chance t ... whatever the player knows of the list or the lore", for a guide that holds "every free tell" (A6).

Brief task 3 asked whether the engine is "exploitable only in intended ways". That left "intended" to be defined by F: "judgement about truth, not a list". Program section 3 says critics should judge "against the roadmap entry".

**The strict reading cannot be met, for four reasons.**
1. **The player's own search moves the odds.** After two empty sites of four, a fixer's 65% lead on a third site is 85% true. A6 itself lets "going there" change the odds.
2. **The gate's own agreement rule produces a4's sort at P1.** A2 and A3 make agreement across families proof. B5 makes the player's photo of "a chalk mark" an Image-family lead. A3 then bars false leads from naming that place.
3. **Free tells force silence.** A free tell makes every lead at its rung either redundant or visibly false. Strict invariance would mean silencing those rungs (for example B3's classifieds). Yet C0 (g) binds the ideas that create the free tells, and P13 calls "chalk codes or paint" P7's finds.
4. **Little is at stake in A6's own unit, visits.** Take a4's case: 12 places, the arrow leaves 4, t = 75%. A player who reads the arrow needs about 1.41 visits on average. With pools bounded by the free tells, it is 1.50.

**Proposed line: the fixed-fact test.**
- **A guide works (a fault)** when knowledge that is the same in every save does work that this save's evidence alone would not. Such knowledge is a candidate list, the lore, the map or a rule. The work is any of these:
  - it leaves fewer than 4 candidates;
  - it sorts leads at their own rung;
  - it tells presence for certain at P1 or finer.
- **Skill (intended):** evidence from this save may move the odds as far as it reaches alone. That means free tells the player has read, leads, agreement, the trust record, the player's own searches and trails. This is the skill F and P7 promise.
- **Two separate rules still apply:**
  - Words never give P4.
  - No sale, question or silence that the player can repeat across places may tell presence for certain at P1 or finer. B13's watch is tied to a source's lead, so it is not a sweep.

## 2. Sorting

**Sorted correctly:**
- a1 R-1 to R-7;
- a2 R-1 and R-2;
- a3 R-1 (fixed facts sorted false leads, which is both a guide fault and an incoherent rule);
- a4 R-2 (see section 5).

**Sorted too high: a4 R-1.**
- Its sort comes from this save's arrow. The candidate list adds nothing.
- What remains are two record faults:
  - A3 defines the pool "as far as anything public tells", but its lists leave out free tells.
  - A6 claims rate t for a player holding "every free tell".
- Stating that free tells sharpen leads changes nothing an owning gate writes. Bounding pools by free tells is the author's option. Minor.

**Sorted too low (all fixed since):**
- a3 M-1: a second sale worked as a sweepable presence check. That is a2 R-1's class.
- a2 M-8 and a3 M-11: a source singled out a plate, a door or a carrier. That is a1 R-5's class.

**a4's minors stay minor.** Two notes for the rebuild:
- Gate 7 hands its billboard man to Gate 11 "under the information rule". He sells "one named person or vehicle's last place", which goes against B1's "never a subject".
- Sources where the player names the kind need B12's decoy rule.

**Why the fixes kept swinging.**
- a1's optional O-2 said "Make candidate sets hard to enumerate from false leads". Versions 2 and 3 followed it and moved false leads off the candidates. That opened a2 R-1 and then a3 R-1.
- Version 4 is back at version 1's rule.
- An optional point that prescribes a core mechanism should say so.

## 3. Work that belongs to later gates

**Legends' sale, loss and holding.** These belong to Gate 22's acceptance (5), its "no-farming rule". a2 M-10 pulled them into A6, and that produced a4 R-2. Proposed deferral:
- A6 keeps only the engine side:
  - the chain is live while nobody in that world holds the legend;
  - it names places in that world only (ED-218);
  - it reopens, reseeded, when the season turns.
- Gate 22 writes sale and loss. It is bound by Gate 9 A3's closed catalogue, Gate 10's "Once-per-world", ED-215 and Gate 4 I14.

**Per-subject pools and floors after free tells.** This covers a4's moved-store P1 and P2, sites per area, XQ-23 and XQ-47.
- Each owning gate writes them under field 19: Gates 22, 25, 36, 47 to 50, and the gates of the landed ideas.
- The map thread places the sites, and Gate 12 checks them.
- Gate 11 keeps the rule itself and the rungs of its own sources (B3).

**Also deferrable:**
- whether A10's list is complete: A10's own rule plus Gate 12 (XF-599);
- what paid leads are worth to a buyer who holds the free tells: Gate 92 (ED-198).

**Not deferrable:**
- the truth, pool, hearing, floor, P4 and presence rules;
- sections B and D;
- A10's rule;
- the ideas landed here, with the numbers station, MI-180's menu card and the spiral listed as exceptions.

## 4. Inconsistent or impossible

1. **A6's worst-case guide holds "every free tell".** No guide can know this save's arrow. Folding this save's evidence into "the guide" made a4's sort look like a guide failure. A3's definition of the pool likewise claims more than its lists contain.
2. **B12's claim is false with decoys.** It says "it can be sold at P3 at most once a week".
3. **Brief a3 was out of date.** It said "Gate 9 is not passed", but Gate 9 passed at 04:58Z and a3 launched at 05:06Z. So the raid line in version 3 was first caught at a4.

## 5. a4 R-2

Right in substance.

**Strongest grounds:**
- Gate 9 A3 says "Every way value moves because of another player is one of these rows". It names Gates 31, 46, 59 to 67, 87 and 89 as the gates that may extend that list.
- E2 and E4 let a raid take cash, one wall item and one captive, never a weapon.
- B2 lets a spec gate narrow a mode but "never widen" it without a record.
- ED-218 also bars a chain from pointing into another world.

**Weaker grounds:**
- "Solo; goods" is the generic mode of every item row.
- Gate 9's "legends" (A2, E4) are MI-153's retired people, not WPN.LEG weapons.

**A counter-reading, and why it fails.** One could read a displayed legend as an X5 "no-cash prize". That fails for two reasons:
- Gate 4 I14 covers trophies the sources say pay no cash.
- X5 moves the item to the raider's world, which breaks once-per-world.

**Sorting:** Required under step 5. One sentence plus the deferral in section 3 fixes it.

## 6. Recommended readings

Each must be logged as a section 5 entry in the decisions log (program step 8), and Rachel can veto each.

**CC-1, criterion 2.**
- The fixed-fact test and the two separate rules in section 1.
- For a player holding every fixed fact and every free tell, each seeded choice still costs up to 4 visits, except gifts an adopted idea gives that A10 lists.
- Another save's answer is right at most 1 time in 4.
- Why: these are the GDD's words.
- What it drops: one test, invariance against this save's evidence. The roadmap does not contain that test, and no search game can meet it.

**CC-2, criterion 3.**
- A source's rate is its base rate, before the player's own evidence.
- An exploit holds the gate only if it fails CC-1, lets money or crew skip the last step, or is a rule that cannot work as written. Step 5 sorts everything else.
- Why: the roadmap asks only for "rules and numbers".

**CC-3, the lane.** The deferrals in section 3, each explicit, owned, bound and logged.

**CC-4, briefs.**
- Quote the roadmap.
- Define "intended" by CC-1 and CC-2.
- Keep the status of passed gates current.

If Rachel vetoes CC-1, the strict reading must name the channels it allows. As worded, it cannot be met.

## For the next critic

**Hold the gate on:**
- CC-1: the 4-visit floor, the fixed-fact test, presence sweeps and P4;
- pools that fixed facts cannot sort, with at least 3 places per spoken rung;
- money and crew never reaching the spot;
- A6's count being true as the proof of CC-1;
- no legend lost to another player, and no chain that crosses worlds;
- canon, the passed gates, the adopted ideas' fixes and R-8;
- criteria 1 and 3, checked again.

**Do not hold it on:**
- odds moved by this save's evidence;
- presence coarser than P1, such as a source's hearing;
- money buying speed inside B12's caps;
- per-subject counts owed under field 19, once the deferral binds them;
- whether A10's list is complete, where A10's rule governs;
- A10's guide-able subjects that have stated reasons;
- placeholder numbers (R-10);
- over-claims beyond CC-1 (minor).
