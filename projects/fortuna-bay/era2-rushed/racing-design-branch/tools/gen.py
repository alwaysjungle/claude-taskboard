"""Build a roster gate's car tables from a data module. Usage: python3 -I gen.py <data_module.py> <out.md_fragment> <csv_out>"""
import sys, importlib.util, csv, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carcalc import derived
BAND = {"D":(5000,18000),"C":(15000,40000),"B":(35000,80000),"A":(70000,180000),"S":(160000,450000),"X":(400000,1600000),"L":(1500000,8000000)}
FIELDS = "id maker model year body layout engine hp nm redline kg front tw mu q price ref note".split()

def traits(c, d):
    t=[]; L=c["layout"]; eng=c["engine"].lower()
    if d["latg"]>=1.15: t.append("Planted")
    if L in("MR","RR") or (c["body"] in("kei","coupe") and c["kg"]<1100): t.append("Lively")
    if L in("MR","RR") and c["hp"]/c["kg"]>0.33: t.append("Snap")
    if L=="FR" and "turbo" in eng and c["hp"]/c["kg"]>0.25: t.append("Snap")
    if L=="FF": t.append("Plough")
    if L=="FF" and c["hp"]>=260: t.append("Torque steer")
    mm=re.search(r"(\d+\.\d+) l", eng)
    if "turbo" in eng and "twin-turbo" not in eng and mm and c["hp"]/float(mm.group(1))>105: t.append("Lag")
    if c["nm"]/c["hp"]>1.45 or "supercharged" in eng: t.append("Wall of torque")
    if "electric" in eng: t.append("Instant torque")
    if c["redline"]>=8500 and "electric" not in eng: t.append("Screamer")
    if c["body"] in("van","truck") or (c["body"]=="muscle" and c["year"]<1980): t.append("Floaty")
    if c["body"] in("kei","kei_truck") and d["top"]>150: t.append("Nervous at speed")
    if c["kg"]>1700: t.append("Heavy")
    if c["q"]<=3: t.append("Fragile")
    if c["body"] in("van","truck") or (c["body"]=="muscle" and c["year"]<1985): t.append("Tank")
    return ", ".join(dict.fromkeys(t)) or "Balanced"

def run(mod_path, md_out, csv_out):
    spec=importlib.util.spec_from_file_location("data", mod_path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    rows=[]; warn=[]
    for raw in m.CARS:
        c=dict(zip(FIELDS, raw[:len(FIELDS)])); extra = raw[len(FIELDS)] if len(raw)>len(FIELDS) else {}
        c.update(extra); d=derived(c)
        lo,hi=BAND[d["cls"]]
        flag = "" if c["price"]==0 or c["year"]<2018 or lo*0.6<=c["price"]<=hi*1.2 or c.get("collect") else " (price outside band)"
        if flag: warn.append(f'{c["id"]} {c["model"]} {d["cls"]} ${c["price"]:,}')
        rows.append((c,d,traits(c,d)))
    out=[]
    for mk in m.MAKERS:
        code,name,short,fam,heritage=mk
        out.append(f"#### {code} {name}\n\n{heritage}\n\n| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for c,d,t in rows:
            if c["maker"]!=code: continue
            b="/".join(str(x) for x in d["bars"])
            out.append(f'| {c["id"]} | **{short} {c["model"]}** | {c["year"]} | {c["ref"]} | {c["body"].replace("_"," ")} / {c["layout"]} | {c["engine"]} | {c["hp"]} / {c["nm"]} / {c["redline"]:,} | {c["kg"]:,} ({c["front"]}) | {c["tw"]}, {c["mu"]} | {d["t100"] if d["t100"] else "—"} | {d["top"]} | {d["latg"]} | {d["brake"]:.0f} | {b} | {d["si"]} | {d["cls"]} | {(("Found only" if c.get("found") else "Not for sale (pink slip only)") if c["price"]==0 else "$"+format(c["price"],",")+(" (collectible)" if c.get("collect") else ""))} | {t} | {c["note"]} |')
        out.append("")
    open(md_out,"w").write("\n".join(out))
    new = not os.path.exists(csv_out)
    with open(csv_out,"a",newline="") as f:
        w=csv.writer(f)
        if new: w.writerow(["id","maker","model","year","ref","body","layout","engine","hp","nm","redline","kg","front","tyre_mm","mu","q","price","t0_100","top","latg","brake","speed","accel","grip","brake_bar","handling","tough","si","class","traits","note","source_gate"])
        for c,d,t in rows:
            w.writerow([c["id"],c["maker"],c["model"],c["year"],c["ref"],c["body"],c["layout"],c["engine"],c["hp"],c["nm"],c["redline"],c["kg"],c["front"],c["tw"],c["mu"],c["q"],c["price"],d["t100"],d["top"],d["latg"],d["brake"],*d["bars"],d["si"],d["cls"],t,c["note"],getattr(m,"GATE","")])
    from collections import Counter
    print("cars:",len(rows),"classes:",dict(Counter(d["cls"] for _,d,_ in rows)))
    for x in warn: print("WARN",x)
if __name__=="__main__": run(*sys.argv[1:4])
