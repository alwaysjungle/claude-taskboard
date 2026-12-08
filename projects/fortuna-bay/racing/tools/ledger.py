"""Rebuild racing_ledger_and_decisions.md from the gate files. Run: python3 -I ledger.py <progress-text>"""
import re, glob, os, sys
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + "/"
src = open(base + "racing_ledger_and_decisions.md").read()
head, rest = src.split("## Decisions", 1)
dec_part, led_part = rest.split("## Ledger", 1)
dec_rows = [l for l in dec_part.splitlines() if l.startswith("| D-R")]
led_rows = [l for l in led_part.splitlines() if l.startswith("| L-")]
have_d = {re.match(r"\| (D-R\d+)", l).group(1) for l in dec_rows}
have_l = {re.match(r"\| (L-\d+)", l).group(1) for l in led_rows}
newd, newl = {}, {}
for f in sorted(glob.glob(base + "gate_[0-9]*_*.md")):
    g = int(os.path.basename(f).split("_")[1])
    for l in open(f).read().splitlines():
        m = re.match(r"\| (D-R(\d+)) \| (.*) \|\s*$", l)
        if m and m.group(1) not in have_d:
            newd.setdefault(m.group(1), (int(m.group(2)), m.group(3).strip(), g))
        if l.startswith("| C-"):
            cells = [c.strip() for c in l.strip("|").split("|")]
            for L in re.findall(r"Ledger (L-\d+)", cells[-1]):
                if L not in have_l and L not in newl:
                    newl[L] = (int(L[2:]), g, cells[1])
CLOSE = dict(a.split("=", 1) for a in sys.argv[2:])
out = []
for l in led_rows:
    k = re.match(r"\| (L-\d+)", l).group(1)
    if k in CLOSE: l = re.sub(r"\| [^|]*\|\s*$", "| " + CLOSE[k] + " |", l)
    out.append(l)
for k, (n, g, t) in sorted(newl.items(), key=lambda kv: kv[1][0]):
    out.append(f"| {k} | {g} | {t} | {CLOSE.get(k, 'Open')} |")
for k, (n, t, g) in sorted(newd.items(), key=lambda kv: kv[1][0]):
    dec_rows.append(f"| {k} | {t} | {g} |")
dec_rows.sort(key=lambda l: int(re.match(r"\| D-R(\d+)", l).group(1)))
out.sort(key=lambda l: int(re.match(r"\| L-(\d+)", l).group(1)))
nc = sum(1 for l in out if "Closed" in l.split("|")[-2])
txt = ("# Street Racing Road to 100: running Decisions list and Ledger\n\n*Updated after every gate. " + sys.argv[1] + "*\n\n"
       "## Decisions (the director can veto any)\n\n| ID | Decision | Gate |\n| --- | --- | --- |\n" + "\n".join(dec_rows) +
       f"\n\n## Ledger (small issues, cleared at Gate 99)\n\n{len(out)} items, {nc} closed.\n\n| ID | Gate | Issue | Status |\n| --- | --- | --- | --- |\n" + "\n".join(out) + "\n")
open(base + "racing_ledger_and_decisions.md", "w").write(txt)
print(len(dec_rows), "decisions;", len(out), "ledger items,", nc, "closed; new L:", sorted(newl, key=lambda k: int(k[2:])))
