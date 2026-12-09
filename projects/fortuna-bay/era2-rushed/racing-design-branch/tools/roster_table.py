"""Gate 23: build the roster table from roster_cars.csv. Run: python3 -I roster_table.py > ../gate_23_roster_table_body.md"""
import csv, os, collections, re
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, "..", "roster_cars.csv"))))
# maker names from data files
names = {}
for f in sorted(os.listdir(os.path.join(here, "data"))):
    if f.endswith(".py"):
        for m in re.finditer(r'\("(M-\d\d)","([^"]+)","([^"]+)","(\w+)"', open(os.path.join(here, "data", f)).read()):
            names.setdefault(m.group(1), (m.group(3), m.group(4)))
names["M-00"] = ("One-off", "--")
FAM = {"11": "Japanese", "12": "Japanese", "13": "American", "14": "American", "15": "European",
       "16": "Kei and hatch", "17": "Vans and trucks", "18": "Legends and one-offs", "19": "Rare and hidden", "20": "Kits"}
def acq(c):
    p = int(c["price"]); g = c["source_gate"]
    if g == "20": return "Kit"
    if g == "19": return "Found"
    if p == 0: return "Slip only" if g == "18" else "Found"
    if int(c["year"]) >= 2018: return "Showroom"
    return "Used market"
def money(p):
    p = int(p)
    return "—" if p == 0 else f"${p/1e6:.1f}M" if p >= 1e6 else f"${p/1e3:.0f}k" if p >= 1e4 else f"${p:,}"
out = []
P = out.append
classes = "DCBAS XL".replace(" ", "")
P("### 23.1 The roster at a glance\n")
P("| | " + " | ".join(classes) + " | Total |")
P("| --- |" + " --- |" * (len(classes) + 1))
for fam in dict.fromkeys(FAM.values()):
    cnt = collections.Counter(c["class"] for c in R if FAM[c["source_gate"]] == fam)
    P(f"| {fam} | " + " | ".join(str(cnt.get(k, 0)) for k in classes) + f" | {sum(cnt.values())} |")
cnt = collections.Counter(c["class"] for c in R)
P("| **All** | " + " | ".join(f"**{cnt.get(k,0)}**" for k in classes) + f" | **{len(R)}** |\n")
P("**By decade.** " + ", ".join(f"{d}s: {n}" for d, n in sorted(collections.Counter((int(c['year'])//10)*10 for c in R).items())) + ".\n")
a = collections.Counter(acq(c) for c in R)
P("**How you get them.** " + ", ".join(f"{k}: {v}" for k, v in a.most_common()) + ". Every car can also turn up used, at auction or in a pink slip once someone owns it, except the one-offs.\n")
lay = collections.Counter(c["layout"] for c in R)
P("**Layouts.** " + ", ".join(f"{k} {v}" for k, v in lay.most_common()) + ".\n")
bod = collections.Counter(c["body"] for c in R)
P("**Bodies.** " + ", ".join(f"{k} {v}" for k, v in bod.most_common()) + ".\n")
P("### 23.2 Every car\n")
P("Sorted by SI within each class. Full stats, design references and notes are in [`roster_cars.csv`](roster_cars.csv) and Gates 11 to 20.\n")
for k in reversed(classes):
    cs = sorted([c for c in R if c["class"] == k], key=lambda c: -int(c["si"]))
    P(f"#### Class {k} ({len(cs)} cars)\n")
    P("| ID | Car | Year | Family | Layout | hp | kg | SI | Price | Get it |")
    P("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for c in cs:
        mk = names.get(c["maker"], (c["maker"],))[0]
        nm = f"{c['model']} (one-off)" if c["maker"] == "M-00" else c["model"] if c["model"].startswith(mk) else f"{mk} {c['model']}"
        P(f"| {c['id']} | {nm} | {c['year']} | {FAM[c['source_gate']]} | {c['layout']} | {c['hp']} | {c['kg']} | {c['si']} | {money(c['price'])} | {acq(c)} |")
    P("")
print("\n".join(out))
