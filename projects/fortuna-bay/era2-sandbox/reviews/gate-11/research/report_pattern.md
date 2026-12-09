# XE-04 pattern researcher: report

Started: 2026-12-09T06:19Z
Finished: 2026-12-09T06:34Z
Tool calls: 33. One opening `date`, 29 read-only reads and searches of the checkout (one was a failed regex, run again), two word counts (the second also ran the closing `date`), and this hand-back. Nothing was written, and no memory tools were used.

Line numbers are v4's (`gates/gate-11_information_rule.md`) unless marked otherwise.

## 1. Every required finding, traced

| Finding | What broke | Root cause |
| --- | --- | --- |
| a1 R-1, R-3, R-4, R-6, R-7 | Pylon Line, refills, chain seeding, trademark, MI-127's era | One-off omissions; the fixes held |
| a1 R-2 | The seed overwrote subjects that ideas fix | Fixed by A10, but its "public lore" (L184) became a3 R-1's channel |
| a1 R-5 | Henchmen gave P4; paid leads had no cap | First case of the class. v2's cap made a sale reveal presence (a2 R-1) |
| a2 R-1 | Geography sorted leads; a sale or "none" proved presence | The false-lead set differed from what the player knows (by hearing); a sale depended on the true place |
| a2 R-2 | Arrow plus list pinned a store | No floor on free information |
| a3 R-1 | List or lore sorted leads | The false-lead set differed (by candidates), though v3's own A6 (v3 L132) assumed the list |
| a4 R-1 | Free tells sort leads | Same (by free tells), though A6 (L138) assumes every free tell |
| a4 R-2 | A raid holds a legend | A different class: v3's answer to a2 M-10 (L147) crossed Gate 9 |
| a4 R-3 | Team not run | Process |

Outside the truth layer the fixes held, though one of them opened a4 R-2. The truth layer is the only thing that recurs, and always in A3, A6, B1 and B12: the places where an output depends on the subject's true place.

## 2. The pattern

**The suspected pattern holds in every round.** The false-lead set moved one axis at a time through candidates, hearing and free tells. Each critic caught the most visible leftover, while the next one was already latent:
- **v1:** candidates citywide (v1 A3), while sources heard locally (v1 B1, "by the bar's district"). Geography leaked, and no critic flagged it.
- **v2**, answering a1 M-8 and O-2 (do not expose the candidates): every place of the kind citywide, never the true district. Both geography and the list leaked; a2 caught geography.
- **v3:** inside the hearing, "not from the subject's own candidates". The list leaked (a3), and free tells already leaked too.
- **v4:** candidates inside the hearing. Free tells leak (a4).

**Why the fixes did not hold.**
1. *Listed, not derived.* Each set closed the channel the critic named. None was derived from what the player can know, which grows with every system.
2. *The threat model never drives the generator.* Since v3, A6 names the attacker: a guide with "every subject's candidates ... and every free tell" (L138). A3 (L80–89) is not built from it. A6's proof (L142) runs on a toy model: n even places, no free tells, no exclusions. So each critic's attack was already written into A6.
3. *Fixes stay local.* The presence check was patched three times, for fixers only (a2 R-1, a3 M-1, v4's decoy). The decoy opened a hole: it can sell at P3 in several districts, so L309's "at most once a week" is false. An asked bartender or chop shop (L219, L227, L261) has no rule when nothing of the kind is in its hearing. That is a $220 presence check, and the likeliest fifth finding.
4. *The floors disagree.* A3 allows 3 places in the hearing (L87); A6 demands 4 (L136). By A6's own definition, the bare fact that a source speaks is a free tell (L85), and hearings intersect.
5. *Field 19 carries the internals.* v2, v3 and v4 each changed field 19 (L371). So every slip in the truth layer changes what later gates build, which makes it Required under XD-06 (a3 R-1 says so).

**The class is wider than place.** It covers any output that depends on the true state by a path the design does not declare:
- where a false lead points;
- whether a source speaks, sells or refuses (a2 R-1, a3 M-1, a4's minor findings on hearings and decoys);
- how many independent draws can be bought and averaged (a2 M-6; a4's "voted" P2s).

## 3. One invariant

**The live-set rule.** For each subject the engine keeps a public *live set*: the places (or hours, or sellers) it could be, given its candidates, its lore and every free tell standing in the world now.
1. *One path to the truth.* A lead is built from the live set and an independent truth draw. A true lead names the true place; a false one names another place in the live set, chosen evenly. Whether a source speaks, about which subject, at which rung, and what a fixer sells, charges or refuses all depend on the live set only. The designed ways to beat a source's rate stay as named channels: agreement across families, trust, Insight, the wall, henchmen and going there.
2. *Even odds.* A rung is spoken only where the live set holds at least 3 places at that rung with even odds. The seed picks top-down, as A5 already does for stores (L115).
3. *One floor.* After every free tell and every declared presence channel, at least 4 sites remain. Things that pin a place by design (MI-122's X, the wall) are named in A10.
4. *Bounded evidence.* Later leads from one family on one subject at one stop repeat the first. That makes L73's "within one family it proves nothing" true, and it ends voting.

**Why it closes the class.** A lead that is fair to the player who knows every public fact is fair to every player who knows less, because the less-informed player's odds are an average of the best-informed player's. So the engine never has to model what a player has seen, and a free tell added later is covered as soon as it enters the live set. In a4's worked case, the arrow cuts the live set to 4 sites, and every lead is 75% true wherever it points.

**The brief's wording, tested.** "Exactly the distribution the player should believe" is the right test, with three amendments:
- The belief is the public live set, not one player's history or other leads. Counting a 100% wall photo would leave no false place to name.
- It agrees with "never the true place" only when the odds are even (strictly, when no place holds more than half the odds).
- It covers every output, not just place.

**Alternatives.** Leads that are never false about place, only stale or vague, would also close the class. But they empty trust, set-ups and the family rule (L93–97), make leads on caches and chain links (which never go stale) always true, and conflict with XD-10's rumour-grade boards. Carrying truth by value instead of place is the same rule, and it also settles a4's minor finding on auction-hour and seller leads (D4 L411).

**Cost.**
- *Gate 11* rebuilds the parts listed in section 4. It adds an outputs table (each output and what it depends on) that a critic can audit row by row instead of hunting.
- *Owning gates* write facts only: candidates as a tree (district, area, site) with at least 4 per cell; each free tell as the set it leaves; even seeds. Gate 11 derives the pools, so later fixes to the truth layer stop changing what other gates build.
- *Feel.* Asked and paid leads choose their subject from the live set, not from where it really is, so a true lead may name a place across the city ("it left the Docks Tuesday"). Presence survives only where it is declared (Loyal workers, C.1's "best map"), and under the floor. Trust counts for the first contact asked at each stop.
- *Build:* per subject, a list of candidate IDs intersected as tells appear and go, then even picks. No player model is needed.
- *Check:* the outputs table; a4's case worked through in A6; and Gate 92's simulation, measuring each source's hit rate for a player who knows everything public.
- *Residual risk* moves to the list of free tells. Gate 11 should list its own now: the spiral (L426), the numbers station (L273), MI-180's menu card (missing from A10), the wall (B17) and the X.

## 4. Version 4: keep or rebuild

**Keep as is** (each has stood since attempt 2 or earlier):
- A1 (L38–49);
- the ladder and "words never give P4" (L60–69);
- the trust, set-up, proof and stale rules (L91–99);
- A4 and A7 to A9 (L101–108, L151–180);
- A5 (L110–118);
- A6's visit count (L138–141, L143);
- A10 (L182–209);
- B1's rates (L238–256);
- B2 to B11 and B13 to B18;
- C's coverage table (L351–369);
- D to H, except L411.

**Rebuild, not patch:**
- A3's false-lead rule (L80–89);
- A6's floor and proof (L136, L142);
- B1's hearing, subject choice and widening (L219–236);
- B12's subject rule and worked example (L307–319);
- agreement and echo (L73, L88–89);
- field 19 (L371);
- D4's auction hour (L411).

**Patch only:** L147's raid clauses (a4 R-2).

## 5. Diagnosis

The truth layer is a set of lists: which places a false lead may name, and which outputs may depend on the subject's true place. Each list was cut to close the channel the last critic named, so it always lags what a player can legitimately know. The gate states its own attacker in A6 but never derives A3, B1 or B12 from it, so every version already contained the next critic's attack. Fix the generator, not the channel: every output depends only on one public live set and an independent truth draw, with declared channels as the only exceptions, and being fair to the best-informed player then makes it fair to every player.

**First change:** rewrite A3 L80–89 as the live-set rule, and make B1's subject choice and B12's sales depend on the live set instead of the true place. Then work a4's case through in A6 to show the result: 75% true wherever a lead points, and nothing outside the arrow's district.
