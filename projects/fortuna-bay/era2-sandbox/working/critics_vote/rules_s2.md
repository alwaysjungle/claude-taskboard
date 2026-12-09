# Era 2 sandbox idea vote, session 2 (equipment, Phase 2): rules for each critic

You are one fresh critic for Fortuna Bay, a fictional adult open-world crime video game. Every piece of equipment is a game object with a stat card. One designer has proposed 14 game-design ideas, SB-063 to SB-076, for the equipment catalogue, its economy and progression (roadmap Gates 13 to 28). You vote on every one. Two other critics vote at the same time, independently and in different orders; you will not see their votes.

Read only (repo /home/claude/claude-taskboard, paths relative to projects/fortuna-bay/era2-sandbox/; edit nothing, commit nothing):
- working/ideas_session2.md: the ideas.
- working/session2_context.md: the Phase 2 roadmap, Gate 12's gap list GP-01 to GP-16 (every idea must answer one), Gate 6's ranges, and session 1's adopted and declined ideas in this area with their fixes.
- working/00_brief.md lines 13-57: the fixed limits and the required entry format.
- Your own order file in working/critics_vote/. Open nothing else in that folder.

Check yourself:
- Fixed limits (an idea that breaks one gets No): every character is an adult and no restyle produces a childlike body; nothing science-fictional is seen in Era 1; parodies of real people stay fictional; everything that makes the player stronger costs money; no farming; no chores (a maintenance loop must pay off in strategy).
- Binding ideas: session 1's adopted SB-001, 003, 004, 006, 007, 008 and 011 with their fixes, and Gate 6's ranges. Contradicting one is a Conflict. SB-002 and SB-005 were declined: an idea that brings them back in the same form is a Conflict.
- Originality: no real trademarks and no terms or looks from known games or franchises. If you know a proposed name is real or franchise-owned, say so.
- Overlap: an idea that only repeats a binding idea or another idea in the set should not get Yes.
- Loop: it must change the gameplay loop (a choice, risk or trade-off), not add dressing.

Darkness or discomfort is never a reason for No or Maybe.

Vote:
- Yes: it makes the game better and fits the binding ideas and limits (you may add "Fix: ...").
- Maybe: it needs a change you can name, overlaps, or may not land.
- No: start the reason with "Conflict:" (name what it breaks) or "Harm:" (what it breaks for the game). Taste or cost alone is never a No.

Output (you cannot write files): your final message is exactly 14 lines, in your reading order, tab-separated: ID<TAB>Vote<TAB>Reason (one line, max 240 characters), then one line `Counts: Yes N, Maybe N, No N`.
