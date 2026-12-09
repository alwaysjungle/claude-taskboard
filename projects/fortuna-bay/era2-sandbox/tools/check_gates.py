#!/usr/bin/env python3
"""Era 2 gate checker. Run from the repo root:  python3 projects/fortuna-bay/era2-sandbox/tools/check_gates.py

It fails (exit 1) when the program's records do not prove that a gate was really reviewed.
It is a floor, not the standard: passing it does not make a gate good, failing it means the gate does not count.

Checks every findings file written after the handoff (files listed in tools/handoff_findings.txt are the
pre-handoff record and are exempt from the format checks, not from the counting checks):

 F1  Header fields present: Reviewed commit, Deliverable, Critic, Started, Finished, Tool calls, Verdict.
 F2  Reviewed commit exists in git, and the deliverable file exists at that commit.
 F3  The findings file was first committed AFTER the reviewed commit (the critic saw a frozen version).
 F4  Critic ran at least 15 minutes and made at least 50 tool calls (as logged; lying here is a rule breach).
 F5  Every acceptance criterion of the gate, (1)..(n) from 01_roadmap.md, has a "### Criterion (k)" section,
     and every C0 letter (a b c d e f g h i j k l) has a "### C0 (x)" section, each with "Met: yes|no|n/a".
 F6  Every criterion section has at least one evidence line of the form
        > E: <path> L<line>: "<exact text, at least 20 characters>"
     and the quoted text really appears in <path> at the reviewed commit within 5 lines of L<line>.
     <path> is relative to projects/fortuna-bay/era2-sandbox/ (or to projects/fortuna-bay/ when it starts with sources/).
 F7  The brief brief_aN.md exists and was committed before the findings file.
 F8  The audit log has a row for this gate and attempt naming this findings file.

Counting checks (all gates):
 P1  A gate counts as passed only if its latest findings file says PASS.
 P2  A passed gate's Needs (from 01_roadmap.md) are all passed.
 P3  After three REVISE verdicts in a row on one gate, the next attempt needs the four research reports
     (report_pattern.md, report_outside.md, report_criteria.md, report_ideaman.md) committed before it.
 P4  The "Verified gates" figure in the last row of 00_program.md section 6 equals the number of passed gates.
"""
import re, subprocess, sys, pathlib, datetime

ROOT = pathlib.Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
E2 = ROOT / "projects/fortuna-bay/era2-sandbox"
REL = "projects/fortuna-bay/era2-sandbox/"
errors, notes = [], []

def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)

def first_commit_time(relpath):
    r = git("log", "--diff-filter=A", "--format=%ct", "--", relpath)
    ts = [int(x) for x in r.stdout.split()]
    return min(ts) if ts else None

def commit_time(sha):
    r = git("show", "-s", "--format=%ct", sha)
    return int(r.stdout.strip()) if r.returncode == 0 else None

def show(sha, relpath):
    r = git("show", f"{sha}:{relpath}")
    return r.stdout if r.returncode == 0 else None

roadmap = (E2 / "01_roadmap.md").read_text()
gates = {}
for m in re.finditer(r"^### (\d+)\. .*?(?=^### \d+\. |\Z)", roadmap, re.S | re.M):
    n = int(m.group(1)); body = m.group(0)
    needs = re.search(r"\*\*Needs\.\*\*(.*)", body)
    nd = set()
    if needs:
        t = needs.group(1)
        for a, b in re.findall(r"(\d+) to (\d+)", t):
            nd |= set(range(int(a), int(b) + 1))
        nd |= {int(x) for x in re.findall(r"\d+", re.sub(r"\d+ to \d+", "", t))}
    acc = re.search(r"\*\*Acceptance\.\*\*(.*)", body)
    k = max([int(x) for x in re.findall(r"\((\d+)\)", acc.group(1))] or [0]) if acc else 0
    gates[n] = {"needs": nd - {n}, "acc": k}

exempt = set((E2 / "tools/handoff_findings.txt").read_text().split())
audit = (E2 / "03_audit_log.md").read_text()
verdicts = {}

def parse_dt(s):
    s = s.strip().replace("Z", "+00:00")
    return datetime.datetime.fromisoformat(s)

for gdir in sorted((E2 / "reviews").glob("gate-*")):
    g = int(gdir.name.split("-")[1])
    files = sorted(gdir.glob("findings_a*.md"), key=lambda p: int(re.search(r"a(\d+)", p.name).group(1)))
    for f in files:
        a = int(re.search(r"a(\d+)", f.name).group(1))
        rel = str(f.relative_to(E2))
        txt = f.read_text()
        v = re.search(r"\*?\*?Verdict:?\*?\*?:?\s*\*?\*?(PASS|REVISE|INSUFFICIENT EVIDENCE)", txt)
        verdicts.setdefault(g, []).append((a, v.group(1) if v else None, f))
        if rel in exempt:
            continue
        tag = f"gate {g} attempt {a}"
        hdr = {}
        for key in ["Reviewed commit", "Deliverable", "Critic", "Started", "Finished", "Tool calls", "Verdict"]:
            m = re.search(rf"^\**{key}:\**\s*(.+)$", txt, re.M)
            if not m: errors.append(f"F1 {tag}: header '{key}:' missing"); continue
            hdr[key] = m.group(1).strip().strip("*` ")
        if not v: errors.append(f"F1 {tag}: no verdict")
        sha = hdr.get("Reviewed commit", "")
        deliv = hdr.get("Deliverable", "")
        if sha and commit_time(sha) is None: errors.append(f"F2 {tag}: reviewed commit {sha} not in git"); sha = ""
        if sha and deliv and show(sha, REL + deliv) is None: errors.append(f"F2 {tag}: {deliv} not at {sha}")
        ft = first_commit_time(REL + rel)
        if ft is None: errors.append(f"F3 {tag}: findings file not committed")
        elif sha and commit_time(sha) and ft <= commit_time(sha): errors.append(f"F3 {tag}: findings committed before or with the reviewed commit")
        try:
            mins = (parse_dt(hdr["Finished"]) - parse_dt(hdr["Started"])).total_seconds() / 60
            if mins < 15: errors.append(f"F4 {tag}: critic ran {mins:.0f} min (< 15)")
        except Exception:
            errors.append(f"F4 {tag}: Started/Finished must be ISO times like 2026-12-09T15:04Z")
        tc = re.search(r"\d+", hdr.get("Tool calls", ""))
        if not tc or int(tc.group()) < 50: errors.append(f"F4 {tag}: tool calls < 50 or missing")
        need = [f"Criterion ({i})" for i in range(1, gates.get(g, {}).get("acc", 0) + 1)] + [f"C0 ({c})" for c in "abcdefghijkl"]
        sections = dict(re.findall(r"^### ((?:Criterion|C0) \([0-9a-z]+\))(.*?)(?=^### |\Z)", txt, re.S | re.M))
        for s in need:
            if s not in sections: errors.append(f"F5 {tag}: section '### {s}' missing"); continue
            body = sections[s]
            if not re.search(r"Met:\s*(yes|no|n/a)", body, re.I): errors.append(f"F5 {tag}: {s} has no 'Met:' line")
            ev = re.findall(r'^> E: (\S+) L(\d+): "(.{20,}?)"\s*$', body, re.M)
            if not ev: errors.append(f"F6 {tag}: {s} has no evidence quote"); continue
            for path, line, quote in ev:
                full = path if path.startswith("projects/") else ("projects/fortuna-bay/" + path if path.startswith("sources/") else REL + path)
                src = show(sha, full) if sha else None
                if src is None: errors.append(f"F6 {tag}: {s} cites {path}, not found at {sha}"); continue
                lines = src.splitlines(); L = int(line)
                window = "\n".join(lines[max(0, L - 6):L + 5])
                norm = lambda x: re.sub(r"\s+", " ", x)
                if norm(quote) not in norm(window): errors.append(f"F6 {tag}: {s} quote not found near {path} L{line}: \"{quote[:60]}\"")
        b = gdir / f"brief_a{a}.md"
        bt = first_commit_time(REL + str(b.relative_to(E2)))
        if not b.exists() or bt is None: errors.append(f"F7 {tag}: brief_a{a}.md missing or uncommitted")
        elif ft and bt > ft: errors.append(f"F7 {tag}: brief committed after findings")
        if not re.search(rf"^\| {g} \| {a} \|.*{re.escape(rel)}", audit, re.M): errors.append(f"F8 {tag}: no audit log row naming {rel}")

passed = {g for g, vs in verdicts.items() if vs and vs[-1][1] == "PASS"}
for g in sorted(passed):
    missing = gates.get(g, {}).get("needs", set()) - passed
    if missing: errors.append(f"P2 gate {g} passed but its Needs {sorted(missing)} have not")
for g, vs in verdicts.items():
    run = 0
    for i, (a, v, f) in enumerate(vs):
        if run >= 3 and str(f.relative_to(E2)) not in exempt:
            rdir = E2 / "reviews" / f"gate-{g:02d}" / "research"
            ft = first_commit_time(REL + str(f.relative_to(E2)))
            for r in ["report_pattern.md", "report_outside.md", "report_criteria.md", "report_ideaman.md"]:
                rt = first_commit_time(REL + f"reviews/gate-{g:02d}/research/{r}")
                if rt is None or (ft and rt > ft): errors.append(f"P3 gate {g} attempt {a}: research {r} missing or committed after the attempt")
            run = 0
        run = run + 1 if v == "REVISE" else 0

prog = (E2 / "00_program.md").read_text()
sec = prog.split("## 6. Progress", 1)[1].split("\n## ", 1)[0]
rows = re.findall(r"^\| [^|]+ \| \**(\d+) of 100", sec, re.M)
if rows and int(rows[-1]) != len(passed):
    errors.append(f"P4 program section 6 says {rows[-1]} of 100, but {len(passed)} gates have a PASS on record: {sorted(passed)}")

print(f"Passed gates on record: {len(passed)} {sorted(passed)}")
for e in errors: print("FAIL", e)
print("OK" if not errors else f"{len(errors)} failure(s)")
sys.exit(1 if errors else 0)
