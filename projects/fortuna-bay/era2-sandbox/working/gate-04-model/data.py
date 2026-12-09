# Gate 4 economy model (version 4): single data source for the text and the workbook.
K=1_000; M=1_000_000; B=1_000_000_000
DT=0.05  # simulation step, hours of play

STAGES=[("S1","Fresh out","Era 2 opens, to $5M net worth",0,5*M),
        ("S2","Operator","$5M to $50M",5*M,50*M),
        ("S3","High roller","$50M to $500M",50*M,500*M),
        ("S4","Magnate","$500M and up",500*M,None)]
START_DIRTY=1*M; START_CLEAN=0   # J3: the survivor walks into Era 2 with $1M of dirty cash

# Activities: net per hour of play after the activity's own running costs (buy-ins, ammo, repairs, crew cuts).
# The rates assume the player moves between districts, as C.13 intends; staying in one area cuts a rate by I2's 20% per repeat.
# cash: D pays dirty, C pays clean.
ACTS=[
 ("A01","Robbery: stores, banks, armoured cars","C.13; GDD s4, s5","D",(150*K,400*K,900*K,1.5*M)),
 ("A02","Heists and truck hijacks","GDD s8; SB-037 (trucks $200k to $3M in stock)","D",(300*K,1.2*M,5*M,12*M)),
 ("A03","Cons and the Big Store","SB-015 (set-up $500k, take up to $5M)","D",(100*K,800*K,3*M,6*M)),
 ("A04","Alibi Hotel contracts","C.12","D",(200*K,1*M,4*M,9*M)),
 ("A05","Street racing and pink slips","C.11; SB-022 to SB-026","D",(150*K,900*K,3*M,7*M)),
 ("A06","Sanctioned racing (the Apex tiers)","GDD s8; C.6 buy-ins","C",(None,1*M,5*M,12*M)),
 ("A07","Concrete Jam (street basketball): street games at S1, the sanctioned tour after","SB-017 to SB-021",("D","C","C","C"),(120*K,500*K,2*M,5*M)),
 ("A08","Smelter Pit robot league: scrap bouts at S1, contender bouts and up after","C.5 (the big-stage league); GDD s5, s8",("D","C","C","C"),(150*K,900*K,4*M,10*M)),
 ("A09","Cradle Carnage and the death matches","GDD s8; C.6","C",(None,1.5*M,6*M,14*M)),
 ("A10","Citizen Strike","C.8; GDD s8","C",(60*K,1.2*M,5*M,15*M)),
 ("A11","World boss hunts (bounties, live capture)","C.14; SB-012","C",(200*K,1*M,4*M,10*M)),
 ("A12","Pimp empire collections","C.1","D",(100*K,700*K,2.5*M,5*M)),
 ("A13","Base rackets (labs, presses, chop shops)","C.3 operation slots","D",(150*K,1.2*M,6*M,16*M)),
 ("A14","Street label and Fashion Week","SB-044, SB-045","C",(None,600*K,4*M,12*M)),
 ("A15","Fakes (Street, Batch, Ghost grades)","SB-046","D",(120*K,700*K,3*M,6*M)),
 ("A16","Resale floor flipping (limited releases only)","SB-037","D",(50*K,300*K,1*M,2*M)),
 ("A17","The Lost Lode mine (hired diggers; ore sold at the assay office)","map MI-174","C",(None,300*K,800*K,1.5*M)),
]
STYLES={
 "Hustler":("Crime first: robberies, heists, contracts, cons, street races",
   {"S1":{"A01":.35,"A02":.2,"A04":.25,"A05":.2},
    "S2":{"A01":.1,"A02":.35,"A04":.3,"A05":.15,"A03":.1},
    "S3":{"A02":.4,"A04":.3,"A03":.2,"A05":.1},
    "S4":{"A02":.45,"A04":.3,"A03":.25}}),
 "Competitor":("Competitions first: racing, Concrete Jam, the Smelter Pit, Citizen Strike, hunts",
   {"S1":{"A05":.3,"A07":.25,"A08":.25,"A11":.2},
    "S2":{"A06":.25,"A08":.2,"A09":.2,"A10":.2,"A11":.15},
    "S3":{"A06":.25,"A08":.2,"A09":.25,"A10":.15,"A11":.15},
    "S4":{"A06":.2,"A08":.15,"A09":.3,"A10":.25,"A11":.1}}),
 "Mogul":("Empire first: bases, rackets, the pimp empire, labels, fakes, cons",
   {"S1":{"A13":.3,"A12":.2,"A15":.2,"A16":.2,"A03":.1},
    "S2":{"A13":.3,"A12":.1,"A15":.1,"A14":.25,"A03":.25},
    "S3":{"A13":.3,"A12":.1,"A14":.2,"A03":.3,"A15":.1},
    "S4":{"A13":.35,"A14":.25,"A03":.3,"A15":.1}}),
}
WAGE={"grunt":1*K,"soldier":3*K,"specialist":10*K}; SLOT=500
HOLDINGS=[
 ("H1","A Small base (a Small plot, $250k)",250*K,"any","S1",{"grunt":2},5,0,[]),
 ("H2","A Medium base (a Medium plot, $1.25M; 1 front)",1.25*M,"clean","S2",{"grunt":4,"soldier":2},20,5*K,[(400*K,.15)]),
 ("H3","A Large base (a Large plot, $5M; 2 fronts)",5*M,"clean","S3",{"grunt":12,"soldier":6,"specialist":2},75,10*K,[(500*K,.12),(500*K,.12)]),
 ("H4","A tower (a Skyscraper plot, $40M, and 10 module floors at $1.5M: 3 barracks, 2 club floors; 4 fronts plus the 2 club floors)",55*M,"clean","S3",{"grunt":18,"soldier":9,"specialist":3},150,50*K,[(1*M,.10)]*6),
 ("H5","The tower completed (30 more floors at $1.5M: 10 barracks, 4 club floors; a $10M penthouse fit-out)",55*M,"clean","S4",{"grunt":60,"soldier":30,"specialist":10},200,100*K,[(1*M,.10)]*4),
]
ALIBI_LAUNDRY=(100*K,.20); ALIBI_OPEN=1.0  # the D-rank promotion job takes the first hour (M-1)
ISLAND_FRONTS={"L6":(1,2*M,.10),"L7":(3,3*M,.08),"L8":(3,3*M,.08)}  # text only: islands are not in the simulated path
STAGE_HOLD={"S1":"H1","S2":"H2","S3":"H4","S4":"H5"}

def hold_upkeep(hd):
    _,_,_,_,_,staff,slots,fixed,_=hd
    return sum(WAGE[w]*n for w,n in staff.items())+slots*SLOT+fixed

PLOTS=[("L1","Small plot (house, row house, trailer)","C.3",150*K,400*K,"Any cash"),
       ("L2","Medium plot (shop, flex space; 1 front)","C.3",750*K,2*M,"Clean only"),
       ("L3","Large plot (warehouse, compound, marina; 2 fronts)","C.3",3*M,8*M,"Clean only"),
       ("L4","Skyscraper (the tower; top floor yours; 4 fronts plus club floors)","C.3",25*M,60*M,"Clean only"),
       ("L5","Skyscraper fully built (20 to 40 module floors and the penthouse fit-out)","C.3: floors $500k to $3M each, penthouse $2M to $20M",37*M,200*M,"Clean only"),
       ("L6","The bluff island, sold as it stands (0.30 km²; a dock, a house, a helipad; 2 operation slots, 1 front)","XD-05; map GEO-19 (off the bluff), OQ-115 under MD-12",250*M,350*M,"Clean only"),
       ("L7","The Strip island, built out, the peak of wealth (0.30 km²; an airstrip, a harbour, a garrison; 6 operation slots, 3 fronts)","XD-05: \"most expensive plot\"; map GEO-19 (off the Strip), OQ-115 under MD-12",600*M,900*M,"Clean only"),
       ("L8","The Unlisted Isle, Lazaret Key (14 ha), at the island tier as MI-131 says (sold only to the holder of its burned deed, as back taxes at City Hall)","map MI-131; XQ-21",600*M,900*M,"Clean only")]
SCULPT=[("BS1","Touch-up: one feature (nose, jaw, eyes, scars)",1*M,2*M),
        ("BS2","Face and voice: the whole face, hair line, voice",3*M,5*M),
        ("BS3","Body recast: height, build, skin tone",8*M,12*M),
        ("BS4","Full remake: anything, sex included (XD-04)",15*M,25*M),
        ("BS5","Reversal of any earlier sculpt",None,None)]
SPONSOR=[("SC1","Street tier event (street races, pull-offs, Concrete Jam street games)",250*K,125*K),
         ("SC2","Mid tier event (pink-slip nights, Smelter Pit contender bouts, Citizen Strike)",1*M,500*K),
         ("SC3","Top tier event (Apex, the Cradle Death Race, the Smelter Pit championship)",5*M,2.5*M)]
BIG=[("Smelter Pit champion bot",3*M,"any"),("Abyss-3 research sub (SEA-23)",3.8*M,"clean"),
     ("Body sculpt, full remake (low)",15*M,"clean"),("Warthog A-10 (F5) †",18*M,"clean"),
     ("G-650 jet † (C.6's top named price)",68*M,"clean"),("The bluff island (low)",250*M,"clean"),
     ("The Strip island (low)",600*M,"clean")]
MILESTONES=["H2","H3","H4","H5"]

def stage_of(nw):
    for c,_,_,lo,hi in STAGES:
        if hi is None or nw<hi: return c
def act_rate(code,stage):
    i=[s[0] for s in STAGES].index(stage); return {a[0]:a for a in ACTS}[code][4][i]
def cash_at(code,stage):
    c={a[0]:a for a in ACTS}[code][3]
    return c if isinstance(c,str) else c[[s[0] for s in STAGES].index(stage)]
def style_split(style,stage):
    w=STYLES[style][1][stage]; assert abs(sum(w.values())-1)<1e-9
    acts={a[0]:a for a in ACTS}; d=c=0
    for a,f in w.items():
        r=act_rate(a,stage); assert r is not None,(style,stage,a)
        if cash_at(a,stage)=="D": d+=f*r
        else: c+=f*r
    return d,c

def simulate(style,target=None,tcash="clean",saving=1.0,horizon=3000):
    D,C=float(START_DIRTY),float(START_CLEAN); owned=[]; t=0.0; mil={}
    order=[h[0] for h in HOLDINGS]; hd={h[0]:h for h in HOLDINGS}; codes=[s[0] for s in STAGES]
    def buy_next():
        nonlocal D,C
        while len(owned)<len(order):
            h=hd[order[len(owned)]]; cost=h[2]
            if h[3]=="any" and D+C>=cost:
                x=min(D,cost); D-=x; C-=cost-x
            elif h[3]=="clean" and C>=cost: C-=cost
            else: break
            owned.append(h[0]); mil[h[0]]=t
    buy_next()
    while t<horizon:
        if target is not None and ((tcash=="any" and D+C>=target) or (tcash=="clean" and C>=target)): return t,mil
        if target is None and len(owned)==len(order): return None,mil
        nw=D+C+sum(hd[o][2] for o in owned); st=stage_of(nw); eff=None
        for s in codes[:codes.index(st)+1]:
            if all(x in owned for x in order[:order.index(STAGE_HOLD[s])+1]): eff=s
        d,c=style_split(style,eff) if eff else (0,0)
        D+=d*saving*DT; C+=c*saving*DT
        u=sum(hold_upkeep(hd[o]) for o in owned)*DT; x=min(D,u); D-=x; C-=u-x
        routes=([ALIBI_LAUNDRY] if t>=ALIBI_OPEN-1e-9 else [])+[f for o in owned for f in hd[o][8]]
        for cap,cut in sorted(routes,key=lambda r:r[1]):  # cheapest cut first (O-3)
            amt=min(D,cap*DT); D-=amt; C+=amt*(1-cut)
        t+=DT; buy_next()
    return None,mil
