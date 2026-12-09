# T-007 brief: take over the Fortuna Bay Era 2 sandbox program, exactly as it runs

*Paths are relative to `projects/fortuna-bay/` unless they start with `projects/`. This is not a one-session task. It is a standing program: claim it, work it session after session, and keep it claimed until Gate 100 or until Rachel says stop.*

## Why this task exists (read this twice)

Rachel moved her Era 2 sandbox program to this board on 9 December 2026. Before that, work done on this board raced through "gates" with no real review: the `racing-design` branch marks 100 gates "PASSED by self-critic" in one commit, and Rachel's words about earlier Era 2 work here were that it "breezed through the gates". **That is the failure this task exists to stop.** In the real program, Gate 1 took 6 reviews, Gate 3 took 13, Gate 6 took 7 and a research team. Eight gates took two days of fresh critics. A gate that passes on its first self-review is almost certainly not passed.

Rachel's instruction for the carry-over: "make sure its a complete carry over, exact methods everything". You follow `era2-sandbox/00_program.md` **exactly as written**. Nothing in this brief changes the program; where this brief and the program differ, the program wins, except for the repo paths and the checker below, which only add to it.

## What you are taking over

`era2-sandbox/` is the whole program, byte-identical to the original (268 files): the program (`00_program.md`, version 5), the roadmap with the **handoff note at the top of `01_roadmap.md`**, the findings ledger, the audit log, the decisions log, every gate (Markdown and xlsx), every critic brief and findings file, the research-team briefs and reports, the idea ledger, the conflict register and the `working/` archives. Shared canon it depends on is in `sources/` (see `era2-sandbox/PATHS_IN_THIS_REPO.md` for where every path in the program now lives).

**True state at handoff: 8 of 100.** Gates 1 to 8 passed. Gate 9 failed three reviews and its research team (XE-03) is due. Gate 10 version 2 awaits its attempt 2 critic. Gate 11 version 1 awaits its attempt 1 critic. Next free IDs: ED-200, XF-574, XQ-47, XC-10, XE-04.

## Phase 0: before any gate work (one session)

1. Read, in full and in this order: `sources/briefing/fortuna_bay_passdown.md` (Part A, then Part B); `era2-sandbox/00_program.md`; the handoff note and Gates 1 to 12 of `era2-sandbox/01_roadmap.md`; `era2-sandbox/PATHS_IN_THIS_REPO.md`; this brief; `projects/fortuna-bay/RULES.md`.
2. Read how the program actually ran, so you copy the method, not a summary of it: the audit log in full; for Gate 8, every brief and findings file (`reviews/gate-08/`) and the research folder; `reviews/gate-06/research/` (the first research team, XE-01); the Gate 9 research briefs waiting in `reviews/gate-09/research/`; the last 60 rows of the findings ledger and of the decisions log.
3. **Audit what was rushed.** If you, or any agent on this board, wrote Era 2 gates anywhere before this task (another branch, another repo, a local folder, a chat), push them unchanged to branch `archive/era2-rushed` under `projects/fortuna-bay/era2-rushed/`. Also treat the `racing-design` branch as rushed work (it designs racing systems that Era 2 owns: Nerve SB-022, the Night Ring SB-023, the racing table of Gate 6). Write `era2-sandbox/working/rushed_work_audit.md`: for each rushed "gate", which real gate it overlaps, every name, number and rule in it that **contradicts** a passed real gate, the decisions log or canon (quote both sides with file and line), and what in it is worth keeping. **Rushed work counts zero and is never canon.** Anything worth keeping enters only as idea-man input: put it through an idea session and the three-critic blind vote (program section 4), with its own `SB-` IDs from the next free number, and it lands only through the gate it names.
4. Write `era2-sandbox/working/takeover_check.md`: in your own words, the eight steps of program section 3, the research-team rule, the agent counts (XD-12), the idea-man rule, the finding-sorting rule (XD-06), and the order of the next window from the handoff note. Then list three things the program does that you would have skipped. This is your proof you read it; Rachel will spot-check it.
5. Create branch `era2-program` from `main`. All program work goes there. Commit, run the checker, push.

## Phase 1 onward: run the program

Resume from the real state, in the handoff note's order: the Gate 9 research team (four fresh agents together, using the briefs already written), the Gate 10 attempt 2 critic (brief `reviews/gate-10/brief_a2.md`), the Gate 11 attempt 1 critic (brief `reviews/gate-11/brief_a1.md`), then Gate 9 version 4 and its critic. Then Gate 12 and onward, one gate at a time, exactly by program section 3.

**Use the existing files as templates.** New critic briefs copy the structure of the latest brief of the same kind (`reviews/gate-08/brief_a5.md` style for critics; `reviews/gate-09/research/brief_*.md` and `_context.md` for research teams). New findings files follow the format below. Log rows copy the existing rows' columns exactly.

### Agents: what "fresh" means here

- **Every critic, research agent and idea-vote critic is a new subagent** launched with the Agent tool, on **Opus 5.5 at maximum effort, never Fable** (Rachel, 6 Dec). Set `model: "opus"` and `effort: "max"` on every launch. A critic is never you, never a fork of you, never reused, never shown the author's opinion or told to approve.
- The critic returns its report; **you save it verbatim** as `reviews/gate-NN/findings_aN.md` (the old files say "saved by the author in short form": from now on, save the whole report). You may not edit a critic's findings. If a report is unusable (cut off, missing sections), log the run as such and launch a new critic; never fill in what it left out.
- If you cannot launch a fresh subagent (tool unavailable, usage gone), **stop the gate**. Log "not independently verified", leave it unpassed, and note it on the board. Never self-review in its place.
- Agent counts follow XD-12 in program section 3 ("at most 8 launches per 24 hours from 2 PM Central" for this program). Rachel set those counts when three programs shared one account; keep them unless she changes them, and record her words in section 7 if she does.

### Findings format (required for every critic run from now on)

Put this in every new critic brief, word for word, as the required shape of the report. The two briefs written before the handoff and not yet run (`reviews/gate-10/brief_a2.md`, `reviews/gate-11/brief_a1.md`) get it appended as a final section, in a commit of its own, before their critics launch:

```
Reviewed commit: <full git sha the critic read>
Deliverable: gates/gate-NN_<name>.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: 2026-12-09T15:04Z
Finished: 2026-12-09T15:41Z
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-NN_<name>.md L123: "exact text copied from that line, at least 20 characters"
<reasoning>
... one section per acceptance criterion (1)..(n) of the gate's roadmap entry ...
### C0 (a)
... one section for each C0 letter a b c d e f g h i j k l (Met: n/a with a reason where it does not apply) ...
### Required corrections
### Minor findings
### Optional
### Earlier passed gates still stand
### What I read
```

The critic must commit nothing; it reads the repo at the reviewed commit (`git show <sha>:<path>` or a checkout of it). You commit the deliverable first, give the critic that sha, then commit the findings after it returns.

### The checker (makes skimming fail)

`era2-sandbox/tools/check_gates.py` (run from the repo root) fails when the record does not prove a real review: missing header fields, a reviewed commit that does not exist, findings committed before the work they review, a critic run under 15 minutes or 50 tool calls, a missing criterion or C0 section, **an evidence quote that is not actually in the deliverable at that line**, a missing brief or audit-log row, a gate passed before its Needs, a fourth attempt without the four research reports, or a progress figure that does not match the PASS record. Its docstring lists every check.

- Run it before every push. **A gate the checker fails does not count**, whatever the findings say.
- Never edit the checker to make it pass, never add files to `tools/handoff_findings.txt`, and never back-date a commit. If a check is wrong, write the case under **Questions** in `tasks/T-007.md` and keep obeying it until Rachel answers.
- The checker is a floor. The standard is the program.

### Logging, every gate, the same hour (program section 3 step 6)

Audit log row, findings ledger rows for every finding (required and minor), decisions log rows for every decision, the gate's record at the end of its deliverable, program section 6 progress row. Old deliverables are archived in `working/` before a new version is written, never overwritten.

### Cross-thread questions

The story and map threads stay in Rachel's other project and cannot see this repo. Every question, conflict or site request for them goes in `era2-sandbox/CROSS_THREAD_QUESTIONS.md` (seeded with the open ones from the handoff), with its working assumption under the no-blockers rule. Never wait on an answer; never decide a story fact or place a site yourself (R-1, R-2). When Rachel pastes an answer in, apply it and log it.

### Rachel's rulings

Any new ruling from Rachel goes into `00_program.md` section 7 verbatim (typos included), with the date and how it reached you, before it is applied. Her hard limits (R-8) are never decided under no-blockers.

## The board

- Claim T-007 per `CLAUDE.md`, and keep it in **In progress** while the program runs. It is never "done" at the end of a session.
- At the end of every session, add a Notes line to `tasks/T-007.md` on `main`: date, verified gates (the checker's count), what ran (gate, attempt, verdict, critic minutes and tool calls), what is next, and the checker's last output line. Append the same in one line to `LOG.md`.
- If usage runs out mid-gate, leave the work committed and pushed, write exactly where you stopped in the Notes, and stop. The next session resumes from the Notes and the handoff-style note you keep at the top of `01_roadmap.md`.
- Do not merge `era2-program` into `main`. Rachel decides when.

## Done means (per session)

- `python3 projects/fortuna-bay/era2-sandbox/tools/check_gates.py` prints `OK` on the pushed `era2-program` branch.
- Every critic run this session has a verbatim findings file, an audit-log row and ledger rows.
- The board's Notes line is pushed.
- Progress is stated as the checker's count, never more.
