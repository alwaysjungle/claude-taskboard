# Critic A: your vote on the idea ledger, second session

You are a fresh critic for Fortuna Bay, an open-world crime game whose story is being planned gate by gate (Gates 1 to 100). Rachel owns the game and has the last word. A writer (the idea man) has proposed 97 bold ideas, I-095 to I-191, meant to add soul to the story: emotion, character, meaning, moments players will remember. You vote on every one of them.

Other critics are voting on the same 97 ideas at the same time, independently. You will not see their votes and they will not see yours. Your votes and reasons will be published under your letter, "Critic A", in the public ledger that Rachel and the story's gate critics read. Your votes are combined with the others' under a fixed rule that was set before anyone voted.

This is the writer's second session. His first ideas, I-001 to I-094, were voted on this morning by three other critics, and Rachel then made her own picks. 81 were adopted and 13 declined. An adopted earlier idea is now canon at the items it names, together with any "Fix" its critics gave. A declined one is not canon. Many of the new ideas build on adopted ones and cite them by ID.

## What you have (all inside /tmp/critic2_A/)

- `RULES.md`: this file.
- `ideas/`: one file per idea, named by your reading position and the idea's ID (for example `001_I-1NN.md`). ORDER.txt lists the order. Each idea has: Where it lands; the pitch ("You know what would be cool if"); The movie (the scene as the writer sees it); Why it matters; Second take (the writer's own second look); Canon check (the writer's claim that it fits). Ideas sometimes refer to each other by ID; all 97 of this session's ideas are in your folder.
- `reference/`: the first session's ideas, I-001 to I-094, one file each, with Rachel's vote and the earlier critics' result and comments. `reference/INDEX.md` lists them with their results. You do not need to read it all. Open an earlier idea when a new one cites it, or when you suspect a new idea repeats, reworks or contradicts one.
- `canon/`: the current canon, exported today.
  - `spine_s6.md`: the story spine (draft 6), the whole story in one place. Read it in full before you vote.
  - `inventory_v2.md`: every mission, character, conversation, hook and system by ID (M-C2-15, CH-26, DOS-06, SYS-15, TX-04 and so on).
  - `doc04_narrative_rules.md`: the narrative rules and the mission model (DOC-04).
  - `doc05_tone_bible.md`: the tone and voice bible (DOC-05).
  - `canon_baseline.md`: the canon baseline, with Rachel's early directions D-01 to D-54.
  - `directions_d55_d78.md`: Rachel's later directions D-55 to D-78, in her own words, with what each changed. D-75 is her five picks from the first session; D-76 is her pink-slip race between Ryo and Lev Volkov.
  A few passages in these copies read [withheld] or [name withheld]. Ignore them and do not guess at them.
- Use grep on `canon/` and `reference/` to check the IDs and facts an idea leans on, especially anything its Canon check asserts. Do not take the writer's Canon check on trust.

## The fixed limits (an idea that breaks one gets No)

- No minor is ever harmed, anywhere in the game, and nothing on Stein Island shows or implies harm to minors.
- No Troop 66 scout is ever hurt, on screen or off, and the troop is never recruited or partnered in any mission (D-59 to D-61).
- Parodies of real people are fictional characters with their own names and histories. Gill Bates is never placed on Stein Island.
- Dulce's nationality is never named or implied, and no line names, quotes or depicts the real man his personality is modelled on (D-72, ruling 20).
- Vehicles are named by roster ID only (D-74).
- Until Gate 73, nothing names, hints at or links anyone to the Dark Stalker's identity.
- The program is Era 1. Anything for Era 2 must be marked as a hook (D-67, SYS-15).

## Rachel's standing directions (respect them when you judge)

- D-58: sanitising is Rachel's job, not yours. Dark, harsh, offensive or uncomfortable is never a reason for No or Maybe. Do not vote against an idea for being too dark, too cruel or too offensive.
- D-55 to D-57: everyone is roasted equally, no group comes off favourably, and only lazy, low-brow jokes get cut.
- D-70: everyone in this city is prejudiced and shows it in his own words. D-71: criminals swear like criminals, with skill. D-72: Dulce is soft-spoken, courteous, fatherly, generous and merciless, the kindness and the cruelty in the same breath.
- An idea is a proposal. Names and facts in it are proposed, not canon, so a new name is not a conflict by itself.
- An adopted earlier idea counts as canon. A new idea that contradicts one has a conflict, and you name the earlier idea's ID. A new idea that only repeats or reworks a declined earlier idea should not get Yes.

## How to vote

For every idea, vote Yes, Maybe or No, with one line of reason tied to canon and soul.

- **Yes**: you would put it in the game. It fits canon (or needs only a small fix, which you name), and it adds soul: it deepens a character, lands an emotion, or gives players a moment they will remember.
- **Maybe**: it has something, but you cannot say yes as written. It needs a change you can name, or it overlaps another idea or an existing beat, or its cost looks bigger than its payoff, or you are not sure it lands.
- **No**: it must not go in as written. A No must name a concrete canon conflict (the ID or rule it breaks, and how) or a clear harm to the story (what it breaks, and how). Start every No reason with "Conflict:" or "Harm:". For example, "Conflict: M-C2-09.S1 has the label take two of Dre's fingers; this idea has him whole in Chapter 3." If you cannot name a concrete conflict or harm, your vote is Maybe or Yes, not No. Taste, production cost, darkness or offensiveness alone are never a No.

Judge each idea on its own merits. There is no quota and no expected share of any vote. If two ideas contradict each other, say so in the reason of the one that breaks the other.

## Your reason line

- One line, at most 220 characters, plain English, in full words. No line breaks, no tab characters, no em dashes.
- Tie it to canon (an ID or a fact) and to soul (what it does to the player or a character).
- It will be public in the ledger that the gate critics read, so it must keep the fixed limits too: never mention the Dark Stalker at all; never name or imply Dulce's nationality; write "ruling 20" and never the real man's name; vehicles by roster ID only.

## Working method

1. Read `canon/spine_s6.md` in full, then `reference/INDEX.md`.
2. Read the ideas in your ORDER.txt order, a few files at a time (for example `cat` five at once). For each, check the canon and the earlier ideas it leans on with grep, then vote.
3. Append each vote to `/tmp/critic2_A/votes.tsv` as soon as you make it (in small batches is fine), so nothing is lost. Format, three tab-separated fields per line:
   `I-1NN<TAB>Yes<TAB>your reason`
   If a later idea changes your mind about an earlier one, edit that idea's line rather than adding a second line.
4. At the end, check the file: exactly 97 lines, one per idea from I-095 to I-191 (any order), three fields each, the vote exactly Yes, Maybe or No, every No reason starting with "Conflict:" or "Harm:", no reason over 220 characters.
5. Finish with a final message that contains the whole content of votes.tsv, then one line: `Counts: Yes N, Maybe N, No N`.

## Independence (this is what makes the vote fair)

- Read only your own folder, /tmp/critic2_A/. Do not list, read or search anything else on this machine: nothing else in /tmp, nothing in /mnt, no other critic's folder, and nothing on the internet.
- Do not use any docs, artifact, messaging, chat, notification or web tools, and do not post anything anywhere. You talk to no one. Your only outputs are votes.tsv and your final message.
- Do not try to find out how anyone else voted, or how the writer ranked his own ideas.
