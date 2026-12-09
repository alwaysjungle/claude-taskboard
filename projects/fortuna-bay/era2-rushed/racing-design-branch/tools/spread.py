import csv,sys
gate=sys.argv[2]; rows=[r for r in csv.DictReader(open(sys.argv[1])) if r["source_gate"]==gate]
order="DCBASXL"; print("| Class | Cars | Examples |\n| --- | --- | --- |")
for k in order:
    rs=[r for r in rows if r["class"]==k]
    if rs: print(f'| {k} | {len(rs)} | {", ".join(r["model"] for r in sorted(rs,key=lambda r:-int(r["si"]))[:5])} |')
print(f"\nTotal: {len(rows)} cars. Roster so far: {len(list(csv.DictReader(open(sys.argv[1]))))}.")
