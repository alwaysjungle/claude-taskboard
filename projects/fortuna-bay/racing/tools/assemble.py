"""Rebuild roster gate docs: keep each doc's head (up to 'N.1 The makers and their cars') and tail (from the line after the spread table), regenerate tables and spread."""
import sys, subprocess, re, os
R="/mnt/project-files/racing/"; T=R+"tools/"
gates={11:"gate_11_japanese_tuners_1.md",12:"gate_12_japanese_tuners_2.md",13:"gate_13_american_muscle_1.md",14:"gate_14_american_2.md",15:"gate_15_european.md",16:"gate_16_kei_hatch.md",17:"gate_17_vans_trucks.md",18:"gate_18_legends_oneoffs.md",19:"gate_19_rare_hidden.md",20:"gate_20_rare_kits.md"}
if os.path.exists(R+"roster_cars.csv"): os.remove(R+"roster_cars.csv")
for g in sorted(gates):
    data=f"{T}data/g{g}.py"
    if not os.path.exists(data): continue
    subprocess.run(["python3","-I",T+"gen.py",data,f"/tmp/g{g}_tables.md",R+"roster_cars.csv"],check=True)
    spread=subprocess.run(["python3","-I",T+"spread.py",R+"roster_cars.csv",str(g)],capture_output=True,text=True).stdout
    p=R+gates[g]
    if not os.path.exists(p): open(f"/tmp/g{g}_spread.md","w").write(spread); continue
    s=open(p).read()
    mh=re.search(r"### \d+\.\d+ The makers and their cars\n\n",s); ms=re.search(r"### \d+\.\d+ Spread\n\n",s)
    head=s[:mh.end()]; rest=s[ms.end():]; sp=ms.group(0)
    i=rest.index("\n\n"); tail=rest[i:]
    if tail.lstrip("\n").startswith("Total:"):
        t=tail.lstrip("\n"); tail="\n"+t[t.index("\n"):]
    open(p,"w").write(head+open(f"/tmp/g{g}_tables.md").read()+"\n\n"+sp+spread+tail)
    print("rebuilt",gates[g])
