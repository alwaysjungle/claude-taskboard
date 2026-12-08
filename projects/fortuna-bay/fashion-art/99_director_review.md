# T-003 director review sheet (for Rachel)

*Fashion and wearables concept art prompt pack · branch `task/T-003-fashion-art` · claude-b · 8 Dec 2026*

## What is in the pack

| File | Prompts | What |
| --- | --- | --- |
| `00_style_guide.md` | – | 12 shared style blocks, universal negative block, trade-dress trap list, colour and material language per house, label and maker, grade vocabulary |
| `01_luxury_houses.md` | 72 | 6 houses × (emblem and repeat sheet, 9 pieces, 2 lookbooks) |
| `02_street_labels.md` | 86 | 7 labels × (emblem, 8 to 9 pieces, 2 lookbooks, text-free drop poster) |
| `03_shoes.md` | 131 | 6 maker emblems; all 16 canon Updraft models; every canon Kazekiri, Halberton, Deadweight, Tallow & Hide and Nightjar model plus proposals to reach 8 each; 6 power grails plus the Rookwood private emblem. Every shoe in side profile and three-quarter view |
| `04_watches_jewellery.md` | 31 | 5 watchmaker emblem and dial sheets, every named watch, a full set, the Frostline emblem, chains, pendants, rings, grill, raw and cut stones, the Drip fur tiers, and the cane and goblet |
| `05_grades.md` | 38 | 4 canon items × 5 wear grades + 4 counterfeit grades, the fence's kit, a provenance tag |
| `06_faction_wardrobes.md` | 37 | One sheet per great house and faction, dressed only in this pack's brands |
| `07_storefronts_and_events.md` | 54 | Flagships, label shops, specialist stores, Release Day, Cobbler's Bench, Mirror Trade, Fashion Week, player label, Ink and Fade |
| `08_index.csv` | 449 rows | One row per prompt |

That makes 449 prompts: 217 depict canon-named items and 232 are proposals. Every look, emblem and colourway is new and is therefore a proposal, even where the item's name is canon. `tools/` holds the generator that writes every file from one data set, so a rename made there changes every prompt at once.

## Top picks

1. **EXT-FSH-039, the 0-62 fade record (Nagare-Ya).** It shows the canon mechanic (fades record how you play) in a single image.
2. **EXT-FSH-051, the Thousand-Pocket Jacket cutaway** (Golden Needle Hall). It makes the frisk trait legible.
3. **EXT-FSH-063, the Guayabera Blanca "the cut"** sheet. It shows why the shirt doesn't print, using cloth and no magic.
4. **EXT-FSH-286 and 287, the Harbor Pour Mids.** Chalk-stripe suiting on a literal cast-concrete sole keeps the mob joke and loses the real colourway.
5. **05_grades.md as a set.** Each counterfeit grade has a distinct, drawable tell: Batch glows under blacklight, Mirror has a single tell, and Ghost can only be caught from the box or the papers.
6. **EXT-FSH-367, the Deadstock Cartel wardrobe.** It has the authentication-tag ski masks, grocery bags over the grails, and the stiff-legged runner.

## Decisions I made without asking (reverse any)

- **No real names in prompts at all.** The vehicle pack named real cars to steer proportions. This pack never names a real brand or model, even as a guide. Fashion trade dress is too easy to reproduce, so garment words do the steering instead.
- **Monograms are picture repeats, not letters.** Each house gets a repeat pattern (for example Vellacourt's curtain-swag loops with one red thread every twelfth loop). Lettered monograms risk near-misses of real interlocking-initial marks, and generators misspell them.
- **Emblems are always pictures.** No maker has a wordmark.
- **Story characters are never drawn.** Lookbook and wardrobe figures are invented adults. The protagonists and named dossier characters belong to T-002.
- **Troop 66 is left out of the wardrobes.** Canon bars any collab, merch or wearable sash.
- **Grail powers are never shown as effects.** No glow and no aura, so nothing reads as sci-fi on the sheet.

## Invented details to check against canon

- **Gianna is the elder twin** and Paolo the younger. SB-034 does not say which. The twins' floors are split upper and lower.
- **The Harbor Link** is shown as set and finished by Frostline. Canon names the chain but no maker.
- **Founding dates.** Aubertin & Fils keeps 1846 and Tidecaster keeps 1953 from SB-040, and those dates predate the renames.
- **Mainspring Brothers' Lantern Hand** is drawn as an open-face pocket watch. Canon gives only the name and the river-steamer story.
- **Corvanne in solid gold** (EXT-FSH-293) is a proposal tied to open row XO-05 (the kingpin's gold watch).
- **Grails.** The Grass-Stained Groundskeepers are kept in Halberton's "Weekend" line (from SB-039). The Pour Mids are a Halberton × Sartoria Corvaglia collab (SB-039 with the XO-21 maker rename).
- **Who wears which brand** in 06 is a proposal wherever SB-034 and SB-035 don't already say.

## Source contradictions found

1. **Chosen Ones' register.** Fashion prompt §3 lists them among the Real Deals, played straight. Passdown §6.3 puts them in the mid tier. I drew them straight; satire is the alternative.
2. **Cártel del Eclipse dress.** SB-034 says they wear Casa Solano. Story draft DOS-60 says "navy and plain, no rings". I combined the two: a plain navy Casa Solano guayabera and no jewellery.
3. **The G-Mafia's flamboyant pieces** (draft DOS-69: the peacock coat, a chain of other men's wedding bands). I left them off a sheet that must be played straight. They could go on a separate Era 2 racket sheet if you want them.
4. **NULL SIGNAL's backstory** mentions Brain-Link terms of service, which would be visible in Era 1. The prompts now say only "a tech giant's terms of service", and the Faraday Hood is drawn as a signal-blocking lining. The implant-blocking effect stays in Era 2 text only.
5. **The faction wardrobes cite story Gate 10 drafts** (DOS-60 to 91) for dress details. Those drafts are not passed canon yet. If they change, 06 follows.

## Hesitations kept and flagged (D-58: kept, never cut)

- **White Hoods (06):** bedsheet hoods with crooked eye holes, tripping over the hems. This is the GDD's own gag, aimed at incompetence. No real symbol or flag is drawn.
- **4th Reich Chrononauts (06):** grey field uniforms with every insignia left blank. No real regime's symbols appear.
- **Cave Emirate (06):** dust masks and a black scarf for the camera, with no real flag or script. The joke is the man checking his own camcorder framing.
- **Gunpoint legit check (07):** a man stripped down to bloody socks.
- **Las Tóxicas (06):** gold machine pistols carried openly. The Motel Key Corset (02) is adult club wear.
- **Purse-Head Moms (06):** a handbag worn as a balaclava, with a handgun in a second bag.
- **Rugpull Boyz (06)** wear Batch-grade fake chronographs.

## Originality: near-misses and names to screen

All new names follow the bible's rules: an invented word, a plain-English compound, or a maker code. I web-searched the riskiest shoe names and changed two before shipping:

- **Hibana → Tsumuji** (Kazekiri dance trainer). A "Hibana" shoe is sold at retail.
- **Trapline → Treestand** (Tallow & Hide hunting boot). Trapline is a hip-boot model from a real bootmaker, in the same trade.
- **Ballast, Cinderblock, Shimo and Yudachi** turned up no shoe model.

Every other proposal name is from my own knowledge only and is marked **needs legal search before production**:

- **Shoes:** Kiri Shun, Ikazuchi XC, Halberton 31 Mid, Halberton Chalk, Halberton Lane, Halberton Vestry, Vulc 9 Hi, Sinker, Plumb, Ranger 6-inch, Fireline Logger, Pinewood Chelsea, Ridgeback Chukka (a near-hit: Ridgeback is a bicycle brand, another trade), NJ-3 Approach, NJ-4 Desert Mid, NJ-5 Jungle, Stairwell Mid, Hallway Low.
- **House and label pieces:** the remaining garment names, listed in `08_index.csv` (status PROPOSAL). All are descriptive compounds.

Changes made during self-review to avoid trade dress:

- Updraft 12 lost its radial toe stitching, and Updraft 4 lost its mesh windows and black-and-red colourway (the famous basketball line).
- Halberton's heel tab went from bottle green to tan (the famous green-tab tennis shoe).
- Tidecaster lost its cushion case and bridge crown guard (the famous Italian diver).
- The VELVET ROPE wristlet lost its quilting and gold chain (the famous Parisian bag).
- Rookwood Vanities lost a cape-like heel flap. It leaned on the vigilante parody kept under A4.

The trap list in 00 records each of these.

**Canon names with outside-trade near-hits, not mine to change:**

- **Overwatch Outfitters** shares its distinctive word with a famous video-game mark (A2's famous-mark clause).
- **Hang Time** is a film and TV title.

Both are worth a line in the originality bible.

**Name echoes inside the pack:**

- The Golden Needle "Lantern Trouser" became the **Moon Gate Trouser**, and the Tidecaster minute hand is arrow-tipped. Lantern stays Mainspring Brothers' signature.
- VELVET ROPE's "Rope-Line Bodysuit" became the **Stanchion Bodysuit**, so it no longer clashes with Vellacourt's Rope-Line Opera Gloves.

## Self-review record (RULES.md rule 11)

One fresh subagent had no memory of the work. It got RULES.md, the brief, the fashion canon, the originality bible (A1, A2, A5, E1) and passdown §2, §3 and §6, and reviewed parts 00 to 08 one at a time. **Verdict: REVISE**, with 9 must-fix findings. All were fixed in commit "fix self-review findings":

| Finding | Fix |
| --- | --- |
| M1 "stock boy" could render a minor | Now "an adult stock clerk" |
| M2 robot rig in an Era 1 lookbook | Now a scrap crane; "robot-fight pit crew" is now "foundry crew" |
| M3 Brain-Link premise in Era 1 items | Backstory neutralised (contradiction 4 above) |
| M4 shoe trade dress | Updraft 4 and 12 redesigned; Halberton tab changed to tan |
| M5 watch and bag trade dress | Tidecaster case and crown changed; wristlet changed; Purse-Head bags no longer quilted |
| M6 Chosen Ones drawn as satire | Now straight; conflict recorded (contradiction 1) |
| M7 G-Mafia gags on a straight sheet | Removed (contradiction 3) |
| M8 sensitive factions missing (reads as protected) | Added Loose Cannon Precinct, Bates Corporate Security, White Hoods, Cave Emirate, the Manbun E-Bike Gang and two-wheel crews, Lab Coat Cabal (Era 2) and 4th Reich Chrononauts (Era 2) |
| M9 lookbook and wardrobe prompts not self-contained | Every one now carries inline garment notes and the full text of each emblem it uses |

The small findings were also fixed: the Rope-Line clash, the Lantern spread, Kiri Tempo becoming Kiri Shun, the cape flap, bloody socks restored, "laces done up" removed from laceless shoes, the keyart "seen from behind" clash, a story reference dropped from EXT-FSH-293, and a ninth distinct piece added for COLD SHOULDER and THRIFT KING. One risk remains: a few prompts may still render text, even though every block forbids it. These are the Ghost-grade box serial patterns, the certificates and the ticker board. Expect to regenerate some of them.

**Not re-reviewed by a second critic after the fixes.** I checked the fixes by grep and by reading sample prompts.
