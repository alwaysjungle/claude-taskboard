# Brief: the pattern researcher (XE-03)

Read `_context.md` in this folder first.

Your job is to study the three failed drafts and the three critics' findings side by side, and name the pattern:
- why each round's fixes did not hold;
- what kind of fault keeps appearing, where, and why there;
- what a rebuild must do differently so that a fourth critic does not find a new fault of the same kind.

Trace every required finding (each R-item in a1, a2 and a3) to its root cause in the model's structure, not in its wording. Pay special attention to two suspected patterns:
- **(a) Value between worlds is listed row by row** (X1 to X15, A7's tests), so each new mechanic adds a leak. Is there one invariant that would close the class? For example: no value enters a world except through one metered door.
- **(b) Fixes that trade one source rule against another.** Examples: MD-03's "whenever they want" against griefing limits, and Gate 4 C's stages against a simpler key.

Say which parts of v3 are sound and should be kept as they are, and which should be rebuilt rather than patched. Be concrete: cite sections and line numbers.

Write your report, under 1,500 words, to `/mnt/project-files/era2-sandbox/reviews/gate-09/research/report_pattern.md`. Then return the same report as your final message. End with the diagnosis in three sentences, and the one change you would make first.
