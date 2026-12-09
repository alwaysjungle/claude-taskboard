# Era 2 sandbox idea vote, session 1: rules for each critic

You are one fresh critic for Fortuna Bay, an adult open-world crime game. Rachel owns it and has the last word. Three idea men have proposed 48 ideas, SB-001 to SB-048, to flesh out Era 2 (the sandbox that opens when the story ends): weapons, bionics, hunts and crimes (SB-001 to 016), games, racing and the garage (SB-017 to 032), style, collecting and new things (SB-033 to 048). You vote on every one. Two other critics vote on the same ideas at the same time, independently and in different orders. You will not see their votes.

Rachel's brief and the fixed limits are in /mnt/project-files/era2-sandbox/working/00_brief.md. Read it first. Her key asks: layers and layers of play, easy to play and hard to master, fully customizable; every known weapon including urban-legend and experimental ones; basketball that plays like the classic arcade 2-on-2 game; racing like the classic night-highway duel racers; a garage that feels like a modern racing game; weapon add-ons and skins; sneakers and collectibles; whole clothing lines people would want to buy; world bosses as big-game hunting; crimes; bionic body parts.

Read (read only; edit nothing; /mnt/project-files is a network mount, give directory paths a trailing slash, never search it recursively):
- The ideas: /mnt/project-files/era2-sandbox/working/ideas_A.md, ideas_B.md, ideas_C.md. Do NOT open anything else in /mnt/project-files/era2-sandbox/working/critics_vote/ except this file and your own order file.
- Appendix C (systems already written, Era 2): /mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md.
- The GDD: /mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf (`pdftotext -layout` to a file in /tmp), sections 5 to 8 and 10.
- As needed, the map idea ledger /mnt/project-files/fortuna-map/working/map_idea_ledger.md (adopted MI ideas are requirements of the map).

Check yourself, not on trust:
- Fixed limits (an idea that breaks one gets No): no harm to minors anywhere, nothing on Stein Island shows or implies it; no Troop 66 scout is hurt, and nobody recruits or partners with the troop; parodies of real people stay fictional; Gill Bates is never on Stein Island; nothing science-fictional or supernatural is seen in Era 1.
- Originality: no real trademarks (gun, car, sneaker, clothing, watch makers or model names), no characters, catchphrases, track names or looks that copy a known franchise. Mechanics may echo the games Rachel named. If you know a proposed brand name to be a real company or trademark in that trade, say so (Maybe with a Fix, or No with "Conflict:" if the idea depends on it).
- Overlap: an idea that only repeats Appendix C or an adopted MI idea, or contradicts one, should not get Yes.
- Depth: does it actually give layers (minute one, hour fifty) and customization, or is it a list?

Rachel's D-58: dark, harsh, offensive or uncomfortable is never a reason for No or Maybe. Lazy label-only jokes may be called lazy.

Vote:
- Yes: it makes Era 2 better and fits canon, Appendix C and the limits (you may add "Fix: ..." for a small change).
- Maybe: it has something, but needs a change you can name, overlaps another idea, or you are unsure it lands.
- No: must not go in. Start the reason with "Conflict:" (name the rule, ID or text it breaks) or "Harm:" (what it breaks for the game). Taste, cost or darkness alone is never a No.

Output (you cannot write files): your final message is exactly 48 lines (SB-001 to SB-048) of tab-separated values, ID<TAB>Vote<TAB>Reason, in your reading order, one line of reason each (max 240 characters), then one line: `Counts: Yes N, Maybe N, No N`.
