# Builds 06_index.csv from the radio markdown files. Run: python3 tools/build_index.py <radio dir>
import re, csv, sys, glob, os
D = sys.argv[1]
CANON = ["Dulce","C-Note","Ryo","Thayer","Krane","Brightwell","Vance","Gill Bates","Bates","Ambrose","Paloma","Kilo","Felix Lambert","Whitcomb","Petrak","Vera Strand","El Reloj","Hector Morales","Mani","Dre ","Shep","Lil Glitch","Romeo","Josie","Roz","Yesi","Smooth","Cardinal","Cobalt","Pops","Nana","Benny","Lev","Anatoly","Pakhan","Ebisawa","Kanzaki","the Emperor","Settimo","Castellano","Grazia","Fong","Notary","Teague","Ostrander","Mak Ching-lun","Harlan Mercer","Haverly","Gorski","Rourke","Odessa Crane","Fenwick","Brandi Kline","Bernie","Lo Pike","Lorraine","Artie","Corbin Rook","Dark Stalker","Tilly","Troop 66","Volkov","Red Lotus","Kuro-Kai","Sovereign Crown","Eclipse","G-Mafia","BlackStone","Peninsula Club","Loose Cannon","Antifun","Boomers","Deadstock"]
def named(t):
    out=[]
    for n in CANON:
        if re.search(r'(?<![A-Za-z])'+re.escape(n.strip())+r'(?![a-z])', t):
            out.append(n.strip())
    return "; ".join(dict.fromkeys(out))
def era(t):
    m=re.search(r'\[(E1/2|E1|E2)\]',t); return m.group(1) if m else ""
def flags(t):
    f=[]
    if "⚑" in t: f.append("FLAG")
    if "[STORY" in t: f.append("STORY")
    return "|".join(f)
def words_secs(t):
    q=" ".join(re.findall(r'"([^"]*)"',t)) or t
    w=len(q.split()); return f"~{max(1,round(w/2.5))} s"
rows=[]
def add(i,typ,src,e,length,title,body):
    rows.append(dict(id=i,type=typ,file=src,era=e,length=length,title=title,characters_named=named(body),flags=flags(body)))
for path in sorted(p for p in glob.glob(os.path.join(D,"*.md")) if not os.path.basename(p).startswith("99_")):
    fn=os.path.basename(path); txt=open(path,encoding="utf-8").read()
    # split into blocks at headings / list items / table rows
    lines=txt.split("\n")
    # songs
    for l in lines:
        m=re.match(r'\| (EXT-SONG-\d+) \| "?([^|]*?)"? \| ([^|]*) \| (\d+:\d\d|`[^`]*`) \| ([^|]*) \|(.*)\|',l)
        if m: add(m.group(1),"song",fn,m.group(5).strip(),m.group(4),f'{m.group(2)} / {m.group(3).strip()}',l)
    # block-level items: headings with IDs and bold IDs; gather text until next ID
    idre=re.compile(r'^(#+ |- \*\*|\*\*)(EXT-(?:RAD|AD)-[\d]+(?:-[LCI]\d+)?)\*{0,2}\s*(.*)')
    cur=None; buf=[]
    def flush():
        if not cur: return
        i,head,lvl=cur; body="\n".join(buf)
        e=era(head) or era(body[:300])
        if i.startswith("EXT-AD"):
            m=re.search(r'(\d+)\s*s\b',body[:400]); typ="ad"; ln=(m.group(1)+" s") if m else ""
        elif re.search(r'-L\d+$',i): typ="dj_link"; ln=words_secs(body)
        elif re.search(r'-C\d+$',i): typ="call_in"; m=re.search(r'\((\d+(?:\.\d+)?) ?min',body); ln=(m.group(1)+" min") if m else "~2 min"
        elif re.search(r'-I\d+$',i): typ="ident"; ln=words_secs(body)
        else:
            n=int(i.split("-")[2])
            if n<=13:
                if fn.startswith("00_"): return
                typ="station"; ln=""; e=e or "E1/2"
            elif n==200: typ="news_format"; ln=""
            elif n<300: typ="news_bulletin"; ln=words_secs(body)
            elif n in (301,302,303): typ="talk_show"; ln=""
            elif 311<=n<=313: typ="talk_segment"; ln="10 min"
            elif 321<=n<=323: typ="talk_segment"; ln="1 min"
            elif n<500: typ="reactive_line"; ln=words_secs(body)
            else: typ="other"; ln=""
        title=re.sub(r'\[(E1/2|E1|E2)\]','',head).strip(" ·*")[:80]
        add(i,typ,fn,e,ln,title,body)
    for l in lines:
        m=idre.match(l)
        if m and not l.startswith("| "):
            flush(); cur=(m.group(2),m.group(3),m.group(1)); buf=[l]
        elif cur:
            if re.match(r'^#{1,2} ',l) and not idre.match(l): flush(); cur=None; buf=[]
            else: buf.append(l)
    flush()
seen={}
for r in rows: seen[r["id"]]=seen.get(r["id"],0)+1
dups=[k for k,v in seen.items() if v>1]
rows.sort(key=lambda x:(x["id"].split("-")[1],x["id"]))
w=csv.DictWriter(open(os.path.join(D,"06_index.csv"),"w",newline="",encoding="utf-8"),fieldnames=list(rows[0].keys()))
w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r["type"] for r in rows)); print("dups",dups[:20]); print("no era",[r["id"] for r in rows if not r["era"]][:30])
