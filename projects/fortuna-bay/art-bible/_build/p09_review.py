"""Builds 09_director_review.md from the registry, so every ID here matches the parts."""
from collections import Counter, OrderedDict


def _find(reg, subj, sheet=""):
    for i in reg.items:
        if subj in i['subject'] and sheet in i['sheet']:
            return i['id']
    raise KeyError((subj, sheet))


def _flagged(reg, key):
    out = OrderedDict()
    for i in reg.items:
        for f in i['flags'].split(';'):
            if f.strip().startswith(key):
                out.setdefault(i['subject'], []).append(i['id'])
    return out


def _ids(ids):
    return ids[0] if len(ids) == 1 else "%s to %s (%d)" % (ids[0], ids[-1], len(ids))


def text(reg, mods):
    items = reg.items
    f = lambda s, sh="": _find(reg, s, sh)
    L = ["# Director review sheet", "",
         "For Rachel and the director. Everything here is generated from the same registry as the parts, so the IDs match. "
         "Nothing has been merged to main; the work is on branch `task/T-002-art-bible`.", ""]

    # counts
    L += ["## 1. Counts", "", "| Part | Prompts | First | Last |", "| --- | --- | --- | --- |"]
    for m in mods:
        p = [i for i in items if i['part'] == m.PART]
        L.append("| %s | %d | %s | %s |" % (m.PART, len(p), p[0]['id'], p[-1]['id']))
    L.append("| **Total** | **%d** | | |" % len(items))
    st = Counter(i['status'] for i in items)
    er = Counter(i['era'] for i in items)
    L += ["", "By status: " + ", ".join("%s %d" % kv for kv in st.most_common()) + ".",
          "By era: " + ", ".join("%s %d" % kv for kv in er.most_common()) + ".",
          "Every prompt has a compact version under 350 characters in 08_compact_prompts.md.", ""]

    # look route
    L += ["## 2. Look route and invented details [LOOK PROPOSED]", "",
          "The Gate 8 and Gate 9 dossiers (Claude Doc) could not be opened from this session, so the [LOOK PROPOSED] route "
          "was taken: canon looks come from the GDD, the passdown, the fashion source, the ref sheets in sources/ and the "
          "Gate 10 drafts' Look lines (read but unpublished). Everything else is invented and is listed below by subject so "
          "it can be accepted or struck in one pass.", "",
          "| Subject group | What was invented |", "| --- | --- |",
          "| Leads (part 1) | C-Note's face, tattoo, gold canine cap and jacket; Ryo's scar, ring on a cord and garage-street look; all key-art times and places. Dulce follows his ref sheet. |",
          "| Antagonists (part 2) | Thayer's spectacles and three-piece; Krane's grey kid gloves and count-room glass; the archive machine's armature and amber sonar-ring eyes; Brightwell's bob and coin pin; Vance's black suit; Gill Bates's shaved head, goatee and pastel vests. |",
          "| Supporting cast (part 3) | Every face and outfit not on a ref sheet; the ten expression-sheet choices (reasons in the part intro). |",
          "| Great houses (part 4) | Every emblem, tattoo, hand sign, flag and turf dressing; all colours except Crown purple and gold (canon) and Eclipse navy (DOS-60 draft); liveries. |",
          "| Other factions (part 5) | Every emblem, colour and hand sign; lineup ranks beyond the drafts' named people; scenes; liveries. Leaders' looks follow the Gate 10 drafts where they give one. |",
          "| World bosses (part 6) | Sizes, colours, lairs, fight staging and trophy displays beyond C.14 and SB-013/014; all [PROPOSAL] rebuild looks follow the originality bible's rows. |", ""]

    # near misses
    L += ["## 3. Likeness near-misses and fails", ""]
    rows = [
        ("Dulce (%s)" % _ids([i['id'] for i in items if i['subject'].startswith('Dulce')]),
         "His canon ref sheet sits near a famous film drug lord (suit, chain, cigar, crate entrance). Kept as canon; faces are original."),
        ("Krane, the turn and the R-800 (%s, %s, %s)" % (f("Krane", "Vault-deck"), f("Krane", "Archive"), f("R-800", "Trophy")),
         "Skin burning away to a chrome endoskeleton is a 1984 robot film's calling card. Kept by XO-19; eyes are amber sonar rings, not red; armature is naval-sentry. Trophy skull now matches the turn's cast-steel face-plate."),
        ("Corbin Rook / the Dark Stalker (%s to %s)" % (f("Corbin"), f("Dark Stalker")),
         "Orphan billionaire, manor, smeared eye paint (GDD p13) and finned gauntlets (ref sheet) echo a famous vigilante. Kept as canon; the theme is crow only, no bat imagery. Recommend Rachel decide whether the eye-paint smear stays."),
        ("2 Fast 2 Familia (%s)" % f("2 Fast 2 Familia"),
         "Fails A5 (XO-17). Drawn as canon stands; the Familia Floor It [PROPOSAL] is drawn alongside (%s)." % f("Familia Floor It")),
        ("The Mutant Toads (%s to %s)" % (f("Mutant Toad (purple)"), f("Mutant Toad (red)")),
         "Fail A5: four coloured-bandana shinobi toads. Regeneration prompts kept for the record, marked reference only; the Brood (XO-03) replaces them (%s)." % f("The Gaff")),
        ("Barnacle Davey and the raptor (%s, %s)" % (f("Barnacle Davey", "Regeneration"), f("Escaped Velociraptor", "Regeneration")),
         "Fail A5 (R-1). Rebuild [PROPOSAL] sheets follow: drowned rum-runner (%s), single mimic raptor (%s)." % (f("Barnacle Davey", "Creature"), f("Escaped Velociraptor", "Creature"))),
        ("Men In Suits (%s) and the Quiet Office (%s)" % (f("The Men In Suits"), f("Quiet Office")),
         "Canon name drawn without the film's black suits, sunglasses or memory pen; XO-36's Quiet Office is the [PROPOSAL] alternative."),
        ("Glass-Eyes (%s)" % f("Glass-Eyes"),
         "Rebuilt per XO-15: hide hood and bare face, no mask, no cloaking; lair moved off the heatwave rooftops to the Burning Plaza (MI-027)."),
        ("Kuthulu (%s)" % f("Kuthulu"), "Public-domain Lovecraft echo, kept and flagged."),
        ("Roster names with real model words", "JDM-28, DOM-02 (part 4) and DOM-01, DOM-10, JDM-04, JDM-21, JDM-23, AIR-14, AIR-16, MOT-01, SEA-03 (part 5) are named by ID and kind in the prompts; the roster itself is unchanged."),
    ]
    L += ["| Subject | Note |", "| --- | --- |"] + ["| %s | %s |" % r for r in rows] + [""]

    # hesitations
    L += ["## 4. Hard-limit and tone hesitations, kept and flagged", "",
          "Nothing was sanitised away. Each of these is drawn, with the safeguard written into both the full and the compact prompt.", ""]
    hes = [
        ("Mani, 9 (%s to %s)" % (f("Mani", "Turnaround"), f("Mani", "Expression")), "Age-appropriate clothes and proportions, neutral or confident poses, no weapons, nothing suggestive, no injury."),
        ("Troop 66 (%s to %s)" % (f("Troop 66", "Lineup"), f("Troop 66", "livery")), "Children never hold or stand near a weapon; menace is staging only (adults crossing the street). Uniforms, badges and the Mint Medallions and Coconut Canoes boxes are original. Risk kept: canon's green sash and mint box sit near a real organisation's green and mint; the drawings avoid any trefoil or real badge shape."),
        ("The White Hoods (%s)" % f("White Hoods", "Lineup"), "Hate-group satire. Hoods are plain pillowcases; no robes, crosses, fire or real symbols. The joke is aimed at the newsletter and the BlackStone armband, not at class or looks (changed after review)."),
        ("The Cave Emirate (%s)" % f("Cave Emirate", "Lineup"), "Terror-cell satire aimed at video vanity. No religious symbols, no script, no real flag; the backdrop is now a dust-ochre bedsheet rather than a black banner (changed after review)."),
        ("The 4th Reich Chrononauts (%s)" % f("Chrononauts", "Lineup"), "Invented bell-and-clock emblem only; no swastika, eagle, runes or real insignia. AIR-25 is named as the roster names it."),
        ("The G-Mafia (%s)" % f("G-Mafia", "Lineup"), "Drawn with no stereotype coding: old-money respectability. Their contempt is in the dialogue, not the art. The Era 2 'conversion' racket is not drawn."),
        ("The Chosen Ones (%s)" % f("Chosen Ones", "Lineup"), "A diamond guild: wording that could read as religious or ethnic coding ('congregation') was removed from the prompts; the draft's own term should be checked."),
        ("The Black Cats (%s)" % f("Black Cats", "Lineup"), "Berets and rifles sit near a real political movement's look; the draft keeps the berets. The joke is the invoice book. No colours or flags on the roof."),
        ("The Purse-Head Moms (%s)" % f("Purse-Head", "Lineup"), "Adults only; the Chair's portrait moved from the school car park to her kitchen island (changed after review)."),
        ("Bates Corporate Security (%s)" % f("Bates Corporate", "Lineup"), "Era 1 prompts allow present-day quadruped robots and drones only (DOS-87 tech ceiling); their Era 1 block is reworded to say so."),
        ("Gill Bates", "Never placed on Stein Island: his key art is the Terrarium on the Cliffs (%s); Stein Island prompts carry the flag." % f("Bates", "Key-art")),
        ("Brightwell and Gill Bates", "Real-person parodies: original faces, flagged real-person-parody-check on every prompt."),
    ]
    L += ["| Subject | Hesitation and handling |", "| --- | --- |"] + ["| %s | %s |" % r for r in hes] + [""]

    # contradictions
    L += ["## 5. Contradictions and open questions", "",
          "1. **Dulce's jewellery.** DOS-06 says no rings and no watch; his ref sheet shows a gold watch and rings. The release look is bare; later looks add gold.",
          "2. **DOS-14 and DOS-92.** Bryce Whitcomb (DOS-14) and Owen Petrak (DOS-92) were assigned by inference; no draft confirms the numbers.",
          "3. **The raptor.** C.14 says it hunts as a pack of three; the A5 rebuild is a single mimic. The rebuild sheets draw one.",
          "4. **The R-800 trophy.** C.14 allows the whole burnt endoskeleton in a Medium base; XQ-39's working answer is head only, with the body on Stein Island. Both are drawn (%s, %s); strike one." % (f("R-800", "Trophy-mount view"), f("R-800", "full body")),
          "5. **C-Note's shoes.** The Updraft Inflator Hi is a one-off Era 2 grail in the fashion source, so his Era 1 looks now wear plain Updraft high-tops.",
          "6. **Krane in Era 1.** The identical second Krane was removed from his Era 1 outfit sheet and key art; the doubling is kept for the vault-deck turn only.",
          "7. **Old Wallace's bayou.** C.14 places the anaconda in the Harbor Bayou; XO-15 moves it to the Sawmill Bayou. The prompts follow XO-15.",
          "8. **Men In Suits.** Canon name and look stand until Rachel rules on XO-36; both are drawn.",
          "9. **Manbun E-Bike Gang and Redline** now have their own lineup and emblem sheets as well as places on the combined racing-crews sheet.",
          ""]

    # top ten
    top = [
        (f("Dulce", "Key-art"), "Dulce, Latin Town canal plaza at golden hour: the game's front door."),
        (f("C-Note", "Key-art"), "C-Note in the Gold Cage court at night."),
        (f("Ryo", "Key-art"), "Ryo in Little Okinawa at blue hour."),
        (f("Krane", "Vault-deck"), "The vault-deck turn: the one ungrounded moment of Era 1."),
        (f("Thayer", "Key-art"), "Thayer alone behind the teller window at 8:59 am."),
        (f("Sovereign Crown", "Turf"), "The Crown's turf with its own condo hoardings: the contradiction played straight."),
        (f("G-Mafia", "Scene"), "The widows' list read out in the back room."),
        (f("Troop 66", "Scene"), "The cookie table that adults cross the street to avoid (staging only)."),
        (f("Brood and the Plague Sensei", "Fight"), "The censer smashed and the Brood turning on the Sensei."),
        (f("The Megalodon", "Regeneration"), "The harbour breach, the existing sheet that best sells Era 2."),
    ]
    L += ["## 6. Top ten prompts to generate first", "", "| ID | Why |", "| --- | --- |"] + ["| %s | %s |" % t for t in top] + [""]

    # review results
    L += ["## 7. Review pass", "",
          "One fresh subagent (RULES.md rule 11) was given the brief's section 4, RULES.md and the style guide, then each part in turn, and asked to list every hard-limit, era-line, originality, canon and tone violation with evidence. It found no outright hard-limit breach in the full prompts. Every finding was fixed or is recorded above:",
          "",
          "| Part | Findings | Fixed |", "| --- | --- | --- |",
          "| 1 Leads | C-Note's Era 2 grail shoes in Era 1 art | Plain Updraft high-tops |",
          "| 2 Antagonists | Identical second Krane in Era 1 sheets; 'no breath in the cold' hint; R-800 skull vs face-plate; stray source cite | Doubling kept for the turn only; hint removed; skull matches; cite removed |",
          "| 3 Supporting | Dark Stalker 'both' without the Era 1 block; comic wording in the Crown council; eye paint near-miss | Era 1 block added; reworded; eye paint flagged above for Rachel |",
          "| 4 Great houses | 'semi-submersibles' vs canon submarines; comic goblet sign; 'the The' typo | All fixed |",
          "| 5 Other factions | Real model names in 9 liveries; Gorski, Haverly, the label's masters and memorial bus, 'suburban' Boomers; Men In Suits had no canon-name sheet; Familia Floor It off-proposal; Manbun and Redline had no own sheets; Kanzaki's look; Strickler's build; White Hoods vs Black Cats register; Sloane at a school; Bates Era 1 block; adults not stated for Stein Island and Brain-Link | All fixed; hesitations kept in section 4 |",
          "| 6 World bosses | Glass-Eyes mask and heatwave rooftops; Toad regenerations lacked a reference-only mark; Mister Merriment's painted grin; R-800 source conflict; thin prompts (Old Wallace trophy, Kuthulu, the Slurry, Glass-Eyes trophy) | All fixed or recorded above |",
          "| 8 Compacts | Safeguards dropped for Troop 66, White Hoods, Cave Emirate, Chrononauts, creatures, Mani; no Era 1 cue | Safeguard sentence and an Era 1 cue are now inserted into every affected compact by the generator |",
          ""]
    return "\n".join(L)
