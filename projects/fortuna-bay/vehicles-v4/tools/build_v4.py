"""Builds the v4 proposals workbook and 01_prompts.md from data_v4.py.
Run from the repo root:  python3 -I projects/fortuna-bay/vehicles-v4/tools/build_v4.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_v4 as D
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = os.path.dirname(HERE)
ROWS = []
for i, r in enumerate(sorted(D.R, key=lambda x: x["gap"][:4]), 1):
    r = dict(r); r["id"] = f"EXT-VEH-{i:03d}"; ROWS.append(r)

STYLE = ("Style: professional video-game vehicle concept art, clean digital painting with crisp linework, realistic materials "
         "and reflections, soft even studio lighting, plain pale-grey backdrop with a soft ground shadow, whole vehicle in frame, "
         "16:9. No people, no lettering, no watermark, no real-world logos; the only badge is the fictional maker emblem described.")

def prompt(r):
    emb, avoid = D.MAKERS[r["b"]]
    p = (f"Concept art of the {r['n']}, a fictional {r['y']} {r['k']} from the parody marque {r['b']}. "
         f"Proportions and silhouette inspired by {re.sub(r'\s*\((design label|genre)[^)]*\)', '', r['d'])}, redrawn as an original design. Key features: {r['f']}. "
         f"Maker emblem: {emb}, {D.PLACE[r['pl']]}; an original flat graphic with no lettering, nothing like any real manufacturer's badge. ")
    if avoid: p += f"Avoid: {avoid}. "
    p += f"{D.VIEWS[r['v']]} Stock condition as it first appears in the game: {D.COND[r['cd']]} {STYLE}"
    return p

# ---------------- workbook
V3COLS = ["ID", "Fortuna Bay Brand", "In-Game Model Name", "Year", "Real-World Inspiration (Decoder)", "Class / Sub-Genre",
          "Drivetrain / Propulsion", "Stock HP", "Max Tuned HP", "Top Speed (MPH)", "Perf Index (PI)", "Street Price ($)",
          "Visual Design Twist & Sandbox Quirk", "Gang / Sub-Game Role", "Era & Spawn Location"]
EXTRA = ["gap_filled", "era", "faction_or_turf", "certification_needed", "status"]
KEYS = ["id", "b", "n", "y", "d", "c", "dr", "hp", "mx", "ts", "pi", "pr", "tw", "ro", "sp", "gap", "era", "fac", "cert"]
WIDTH = [14, 24, 34, 7, 36, 20, 20, 10, 12, 12, 11, 14, 60, 32, 40, 40, 9, 28, 30, 11]

wb = Workbook()
hdr_fill = PatternFill("solid", fgColor="1E293B"); band = PatternFill("solid", fgColor="F8FAFC")
title_font = Font(name="Calibri", size=16, bold=True, color="1E293B")
thin = Side(style="thin", color="CBD5E1")
ws = wb.active; ws.title = "v4 Proposals"
ws["A1"] = f"FORTUNA BAY — VEHICLE ROSTER v4 PROPOSALS ({len(ROWS)} MODELS) — [PROPOSAL] FOR DIRECTOR REVIEW"
ws["A1"].font = title_font
ws["A2"] = ("Same columns as roster v3's 'All Vehicles Master', plus five review columns. Nothing in v3 is changed. "
            "IDs are placeholders (EXT-VEH-###); the roster owner assigns class IDs if accepted. The Decoder column is a team-only "
            "design label and never reaches in-game text. PI for AIR, SEA, rail and industrial rows is rated within its own category.")
ws["A2"].alignment = Alignment(wrap_text=True, vertical="top"); ws.merge_cells("A2:T2"); ws.row_dimensions[2].height = 32
for j, h in enumerate(V3COLS + EXTRA, 1):
    c = ws.cell(row=4, column=j, value=h)
    c.font = Font(name="Calibri", size=10, bold=True, color="FFFFFF"); c.fill = hdr_fill
    c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = Border(bottom=thin)
for i, r in enumerate(ROWS):
    vals = [r[k] for k in KEYS] + ["PROPOSAL"]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=5 + i, column=j, value=v)
        c.font = Font(name="Calibri", size=10)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if i % 2: c.fill = band
        if j in (8, 9, 10, 11): c.number_format = "#,##0"
        if j == 12: c.number_format = '"$"#,##0'
for j, w in enumerate(WIDTH, 1):
    ws.column_dimensions[get_column_letter(j)].width = w
ws.freeze_panes = "D5"; ws.auto_filter.ref = f"A4:T{4+len(ROWS)}"
n = 4 + len(ROWS)
ws.cell(row=n + 2, column=1, value="SUMMARY").font = Font(bold=True)
ws.cell(row=n + 2, column=3, value=f'=COUNTA(A5:A{n}) & " Proposals"')

# makers sheet (Brand Decoder entries for new makers)
wm = wb.create_sheet("New Makers (Codex)")
wm["A1"] = "BRAND DECODER CODEX ENTRIES FOR NEW MAKERS — [PROPOSAL]"; wm["A1"].font = title_font
mh = ["Brand ID", "Fortuna Bay Marque", "Origin", "Real-World Brand Inspiration (Decoder)", "In-Game Satire Slogan",
      "Primary Dealership / Spawn Turf", "Associated Syndicate / Crew", "Division Scope", "Emblem"]
for j, h in enumerate(mh, 1):
    c = wm.cell(row=4, column=j, value=h); c.font = Font(bold=True, color="FFFFFF"); c.fill = hdr_fill
    c.alignment = Alignment(wrap_text=True)
for i, m in enumerate(D.NEW_MAKERS):
    for j, v in enumerate(list(m) + [D.MAKERS[m[1]][0] + "."], 1):
        c = wm.cell(row=5 + i, column=j, value=v); c.alignment = Alignment(wrap_text=True, vertical="top")
for j, w in enumerate([15, 26, 14, 40, 34, 40, 34, 28, 60], 1):
    wm.column_dimensions[get_column_letter(j)].width = w

# gap summary sheet
wg = wb.create_sheet("By Gap")
wg["A1"] = "PROPOSALS BY GAP GROUP (see 00_gap_audit.md)"; wg["A1"].font = title_font
for j, h in enumerate(["Gap group", "Count", "IDs"], 1):
    c = wg.cell(row=3, column=j, value=h); c.font = Font(bold=True, color="FFFFFF"); c.fill = hdr_fill
groups = {}
for r in ROWS: groups.setdefault(r["gap"][:4], []).append(r["id"])
for i, (g, ids) in enumerate(sorted(groups.items())):
    wg.cell(row=4 + i, column=1, value=g); wg.cell(row=4 + i, column=2, value=len(ids))
    wg.cell(row=4 + i, column=3, value=", ".join(ids)).alignment = Alignment(wrap_text=True)
wg.column_dimensions["A"].width = 10; wg.column_dimensions["C"].width = 110
wb.save(os.path.join(OUT, "fortuna_bay_vehicle_roster_v4_proposals.xlsx"))

# ---------------- prompt pack
L = ["# Fortuna Bay: stock vehicle concept art prompts, roster v4 proposals", "",
     f"*Task T-005. {len(ROWS)} prompts, one per proposal in `fortuna_bay_vehicle_roster_v4_proposals.xlsx`. Every vehicle here is a **[PROPOSAL]** for Rachel; none is canon until she accepts it.*", "",
     "## How to use this", "",
     "Same format and style block as the v2 pack (`sources/concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf`). Each prompt is complete on its own: copy the quoted text into an image generator as written. \"Stock\" means the vehicle as it first appears in the game, before any player tuning; faction conversions, Era 2 weapons and Death Race armour are left out. Service liveries are drawn with plain stripes and colours only, with no lettering, so the style block's no-lettering rule holds.", "",
     "The real-world inspiration is named only to steer proportions. Vehicles from an existing maker reuse its emblem exactly as the v2 pack's emblem list gives it; the five new makers' emblems are in `02_new_makers.md` and at the end of this file.", "",
     "## Shared style block", "", f"> {STYLE}", ""]
cur = None
for r in ROWS:
    g = r["gap"][:4]
    if g != cur:
        cur = g; L += [f"## {g} · {D.GAPS[g]}", ""]
    L += [f"### {r['id']} · {r['n']}", f"{r['b']} · {r['y']} · {r['c']} · {r['era']}", "", f"> {prompt(r)}", ""]
L += ["## Maker emblems used in this pack", ""]
used = {}
for r in ROWS: used.setdefault(r["b"], []).append(r["id"])
newnames = {m[1] for m in D.NEW_MAKERS}
for b, ids in used.items():
    emb, av = D.MAKERS[b]
    tag = " **[NEW MAKER, PROPOSAL]**" if b in newnames else ""
    L += [f"**{b}**{tag} ({', '.join(ids)}): {emb}" + (f" (avoid: {av})." if av else "."), ""]
open(os.path.join(OUT, "01_prompts.md"), "w").write("\n".join(L))
print("rows", len(ROWS), "makers used", len(used))
