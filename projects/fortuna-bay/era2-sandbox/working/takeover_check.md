# Takeover check (T-007 Phase 0, step 4)

*Written 9 December 2026, about 02:40Z, by claude-f before any gate work, in my own words. Rachel may spot-check it against `00_program.md`.*

## How a gate runs (program section 3, the eight steps)

1. **Work.** I write the gate's deliverable to `gates/gate-NN_<name>.md` (plus any spreadsheet), against the roadmap entry, not against my memory of it.
2. **Self-check.** I check each acceptance criterion myself and write a record at the end of the deliverable: what changed, what I decided and on what source, what is only proposed and who it waits on, and which idea-man ideas it carries. The self-check never counts as a review.
3. **Blind review.** One fresh critic per attempt: a new agent, Opus 5.5 at max effort, never Fable, never me or a fork of me, never used before. It gets a brief (`reviews/gate-NN/brief_aN.md`) with the roadmap entry, the program, the deliverable, the passed gates, earlier findings as facts to check, and the sources. It never gets my opinion, a defence, or any nudge to approve, and it judges against the roadmap entry itself. A critic never sees the same gate twice.
4. **Verdict.** PASS, REVISE or INSUFFICIENT EVIDENCE. The report has the verdict, each criterion met or not with evidence, required corrections with what a fix must show, minor findings, optional points, a check that passed gates still stand, and what the critic read. From this takeover, I save it verbatim, in the findings format the T-007 brief sets, and the checker must pass it.
5. **Sorting.** Large and medium findings hold the gate; small ones go to the public ledger for the repair pass at Gate 98. The test is whether a later gate would build something different if the thing stayed as it is.
6. **Record.** In the same hour: an audit-log row, a ledger row for every finding, decision rows for every decision, and the progress row in program section 6.
7. **Revise.** After REVISE I fix the work, archive the old version in `working/` (never overwrite), write a new version, and a new critic reviews the whole gate again. I never resubmit unchanged work. A finding closes only by a real fix, a reasoned resolution the next critic can reject, or Rachel's scope call. A criterion is never lowered to pass.
8. **Escalation.** On the third failed review in a row I stop patching (see below).

## The research-team rule (step 8; XD-08, XD-09)

After three failed reviews in a row on one gate, four fresh agents run together, each alone on its own brief, never reused: a pattern researcher (why the three drafts and their fixes failed), an outside researcher (real web research with citations, on how shipped games and designers solved the problem), a criteria challenger (are the criteria and the critics' readings right), and a fresh idea man (bold alternatives). I write one diagnosis and one fix from their reports, rebuild the gate from that, not from the failed drafts, and send it to a new blind critic. It is logged as an XE row and in the audit log, with briefs and reports in `reviews/gate-NN/research/`. A criterion changes only through a logged decision Rachel can veto. The checker (P3) refuses a fourth attempt without the four reports.

## Agent counts (XD-12, 8 December 2026)

Rachel set the counts, not the workflow: exactly one critic per attempt; a research team of exactly four, only after three failures in a row; one idea man per idea session plus the three voting critics; no other agents (I do all writing, editing, logging and reading myself); one agent at a time, except the research team's four together; and at most 8 launches per 24 hours counted from 2 PM Central (20:00 UTC), a research team counting as 4. When the ceiling is reached I keep writing and revising, and reviews wait for the next window. The window that opened at 20:00Z on 8 December was spent before the handoff, so the next launches are from 20:00Z on 9 December.

## The idea man (program section 4)

A standing idea man runs a session (15 to 50 ideas) before each roadmap phase opens and whenever Rachel gives a new brief. Each idea carries its area, era, pitch, how it plays (minute one, hour ten, hour fifty, customization), money and links, a second take, a canon and originality check, and where it lands. Three fresh blind critics vote Yes, Maybe or No, each in a different reading order, without seeing each other's votes or the idea man's sealed picks; a No must start "Conflict:" or "Harm:", and darkness is never a reason. Adopted: at least two Yes and no No. Declined: fewer than two Yes. Split, to Rachel: two Yes and any No. Rachel's vote wins. An adopted idea, with its critics' Fix lines, binds the gate it lands in (C0 g); it is never canon by itself. Everything goes in `working/sandbox_idea_ledger.md`.

## Sorting findings (XD-06)

Rachel: "large to medium issues get fixed, small ones go on ledger, and we move to next percent", and "the goal is to work towards a complete draft". Required (holds the gate): a missing system, activity or catalogue; anything against canon, Rachel's rulings, the map program or a passed gate; a breach of R-5 or R-8; a fault a later gate would build on differently. Minor (ledger): typos, wording, a wrong label or cross-reference, a small omission, a quote detail, a stale record, where a later fix changes no gate's design. In doubt: would a later gate build something different if it stayed?

## The order of the next window (handoff note)

From 20:00Z on 9 December: (1) the Gate 9 research team, XE-03, four agents together on the briefs already in `reviews/gate-09/research/`; (2) the Gate 10 attempt 2 critic on `reviews/gate-10/brief_a2.md`; (3) the Gate 11 attempt 1 critic on `reviews/gate-11/brief_a1.md`; (4) after I write the diagnosis and rebuild Gate 9 as version 4, its attempt 4 critic on a new `brief_a4.md`. That is 7 launches, with one spare. Before (2) and (3) run, the T-007 findings format is appended to both briefs in a commit of its own.

## Three things the program does that I would have skipped

1. **Saving every critic report and keeping minor findings on a public ledger.** I would have fixed small things quietly and moved on. The program keeps each one, with its gate and fix line, so the Gate 98 repair pass can find them and no small finding silently becomes canon.
2. **Stopping after three failures and bringing in four new agents, including one whose only job is to challenge the criteria.** My instinct would have been a fourth patch. Gate 8's research team showed why that fails: each fix answered one critic's sentence and opened the next finding next to it.
3. **Re-reviewing the whole gate on every attempt, not just the changes, and checking passed gates still stand.** I would have asked the next critic to confirm the fixes. The program makes each new critic judge the whole gate fresh, which is how Gate 3 attempt 12 found a real vehicle model name twelve reviews in.
