# Brief: the pattern researcher (XE-04)

Read `_context.md` in this folder first.

Your job is to study the four drafts and the four critics' findings side by side, and name the pattern:
- why each round's fixes to the truth layer did not hold;
- what kind of fault keeps appearing, where, and why there;
- what a rebuild must do differently so that a fifth critic does not find a new fault of the same kind.

Trace every required finding (each R-item in a1 to a4) to its root cause in the model's structure, not its wording. Test one suspected pattern hard: **the engine decides a lead's truth and then chooses where a false lead points from some set, and every set chosen so far has differed from what the player can know about the true place.** Is there one invariant that closes the class? For example: "a false lead's place is drawn from exactly the distribution the player should believe the subject is in, given everything the player could know without that lead", or a structurally different model (leads that are never false about place, only stale or vague; truth carried by something other than place). Say what such an invariant costs: what the owning gates must write, and whether it can be built and checked.

Also say which parts of v4 are sound and should be kept as they are, and which should be rebuilt rather than patched. Be concrete: cite sections and line numbers.

Keep the report under 1,500 words. End with the diagnosis in three sentences, and the one change you would make first.
