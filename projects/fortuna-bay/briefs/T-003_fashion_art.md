# T-003 brief: Fortuna Bay fashion and wearables concept art prompt pack

*Paths are relative to `projects/fortuna-bay/`. Budget: a full session of about 4 to 5 hours. Read `RULES.md` first; it binds this task.*

## Goal

The game's fashion canon is written (six luxury houses, seven street labels, six shoe companies, five watchmakers, a jeweller, grails, wear grades, counterfeit grades, the fence ladder) but has no art at all. Make a complete, copy-paste-ready image prompt pack for it, in the format of `sources/concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf`: each prompt a self-contained paragraph ending with a shared style block, and a maker's original emblem described the way the vehicle pack describes maker emblems.

## Sources

- `sources/fashion/fortuna_bay_fashion_road_to_100_prompt.md`: **the fashion canon** (sections on the houses, labels, shoe makers, watchmakers, jewellery, grails, wear and counterfeit grades). This is your main source.
- `sources/gdd/appendix_d_era2_sandbox_content_v1.md`: SB-033 The Read, SB-034 The Six Houses, SB-035 The Street Labels, SB-036 The Shoe Companies, SB-037 Release Day, SB-038 The Cobbler's Bench, SB-039 Renaming the Grails, SB-040 Ice and Time, SB-043 Ink and Fade, SB-044 Your Name on the Tag, SB-045 Fashion Week, SB-046 The Mirror Trade.
- `sources/era2-sandbox/gate-03_originality_bible.md`: renames that apply to fashion items (for example the watch renamed "Lantern Hand"). Every name in a prompt must be the current one.
- Passdown Part B (sections 3, 6 and 10) for who wears what: the great houses, the Sneakerheads / Deadstock Cartel, the G-Mafia ("dressed everyone on the yacht").

## Deliverables (branch `task/T-003-fashion-art`, folder `fashion-art/`)

ID prefix: `EXT-FSH-###`. Header per prompt: `### EXT-FSH-### · <Maker> · <Item> · <sheet type>`, then `Source: … · Era: … · Status: [CANON item] | [PROPOSAL]`, then the prompt in a blockquote.

0. `00_style_guide.md`: style blocks for product shots (flat lay, ghost mannequin, sneaker three-quarter, watch macro, jewellery on black velvet), lookbook shots on an original model, and storefront key art. A colour and material language per house and label. A universal negative block (no real logos, monograms, swooshes, stripes, trade dress or text).
1. `01_luxury_houses.md`: per house, an emblem and monogram sheet, its signature pieces (at least eight per house) and two lookbook looks.
2. `02_street_labels.md`: per label, emblem sheet, at least eight pieces, two lookbook looks, and a drop poster with no text.
3. `03_shoes.md`: per shoe company, emblem sheet and every named model or grail in the canon, plus enough new **[PROPOSAL]** silhouettes to give each maker at least eight. Each sneaker in side profile and three-quarter.
4. `04_watches_jewellery.md`: every named watch and piece of jewellery, plus each maker's emblem and dial language.
5. `05_grades.md`: one item shown at each wear grade (Mint, Light, Carried, Worked, Relic) and at each counterfeit grade (Street, Batch, Mirror, Ghost), with the tells a sharp-eyed fence would spot.
6. `06_faction_wardrobes.md`: what each great house and major faction wears, dressed only in the fictional brands above (one wardrobe sheet each).
7. `07_storefronts_and_events.md`: key art for each house's flagship, Release Day queues, the Cobbler's Bench, the Mirror Trade's counterfeit workshop, and Fashion Week (SB-045) runway. Do not site anything on the map; describe the interior, not the street address.
8. `08_index.csv`: `id,file,maker,item,sheet_type,source_ids,era,status,flags`, one row per prompt.
9. `99_director_review.md`: per `RULES.md` rule 12.

Target: about 350 to 450 prompts. If time runs short, finish parts 0 to 5 before thinning 6 and 7.
