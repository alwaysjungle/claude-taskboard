import sys; sys.path.insert(0,'/mnt/project-files/era2-sandbox/working/gate-04-model')
from data import *
from prices import P
import openpyxl
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

def m(x):
    if x is None or x=="": return "—"
    if isinstance(x,str): return x
    if 0<abs(x)<1: return f"{x*100:.0f}%"
    if abs(x)>=B: return f"${x/B:g}B"
    if abs(x)>=M: return f"${x/M:g}M"
    if abs(x)>=K: return f"${x/K:g}k"
    return f"${x:,.0f}"
def band(lo,hi):
    if lo in ("",None) and hi in ("",None): return "—"
    if lo==hi: return m(lo)
    return f"{m(lo)} to {m(hi)}"
def h(x): return "not within 3,000 h" if x is None else str(int(round(x,2)+0.5))  # half up, from the workbook's 2-decimal value

CASH={"PC":"Pays clean","PK":"Pays its colour (I8)","C":"Clean only","D":"Any cash","E":"Any cash","-":"Not cash","PD":"Pays dirty","CE":"Clean for certified vehicles, else any cash"}
PAYS={"C":"Pays clean","D":"Pays dirty"}
def pays(c): return PAYS[c] if isinstance(c,str) else "Pays dirty at S1 (street tier); clean after (sanctioned tier)"
SC=[s[0] for s in STAGES]
HD={x[0]:x for x in HOLDINGS}
SIM={s:simulate(s)[1] for s in STYLES}
HRS={(s,n):(simulate(s,p,c)[0],simulate(s,p,c,0.5)[0]) for s in STYLES for n,p,c in BIG}
L=[]; w=L.append

w("# Gate 4: The Era 2 economy model (version 4)")
w("")
w("This is the deliverable of roadmap Gate 4 (`../01_roadmap.md` version 7). It needs Gates 1 and 2, which have both passed. It builds on Appendix C.6 (\"Gearing Up Costs Money\"), C.13 and C.14 (anti-farming), session 1 (Appendix D, SB-001 to SB-048), Rachel's XD-04 and XD-05, Gate 1's XC-01, XQ-01, XQ-18, XQ-20 to XQ-22 and XQ-26 to XQ-29, the eight map ideas that land here (section L), and Gate 2's pillars P4 (money has a purpose), P6 (permanent stakes), P9 (no chores) and P13 (no forgiveness).")
w("")
w("**Version 2 (7 December 2026)** fixes attempt 1's six required findings: the hours now come from a simulation that launders dirty cash through the fronts the player actually buys, and pays upkeep only on holdings owned (R-1); the start cash, the first laundering route and every payout's cash type are set (R-2); the Bolt Club stays zero-cash and robot-fight income comes from the Smelter Pit (R-3); the sponsor challenge never pays cash (R-4); one resale rule per family of goods (R-5); and the eight map ideas that land here are carried (R-6, section L).")
w("")
w("**Version 4 (7 December 2026)** fixes attempt 3's three required findings. **Spend keeps its colour** (B, I8): wherever a payout gives back what the player paid in (a buy-in pooled in a purse, a taxidermy fee in a mount's appraisal, a label run in its sales, works in a claim sale), that spend must be clean for the payout to be clean; so sanctioned buy-ins take clean cash only, Concrete Jam and the Smelter Pit pay dirty at their Stage 1 street tier, and D is rerun (R-1). **The resale floor is the one stated exception** to the 70% store-new cap, with its bounds; the sources it supersedes are marked (R-2). **The Gavel carries MI-091's certified trophies and MI-116's cars, trophies and deeds** within I1's colour and earned-lot rules, and the narrowing is in the conflict register as XC-05 and XC-06 for the map thread (R-3). The islands follow the map's two private islands (GEO-19) and Lazaret Key.")
w("")
w("**Version 3 (7 December 2026)** fixes attempt 2's two required findings. **Money keeps its colour** (B): goods, claims and bets pay out in the colour of the cash that bought them, so laundering routes are the only way dirty cash becomes clean (R-2). **The Gavel takes only earned lots** (I1): a piece ever sold new by a store or dealer fetches at most 70% anywhere; the Gavel runs one themed sale per theme per in-game month, five lots a player, with a capped whale budget and an expected hammer of 100% of appraisal; no-cash prizes cannot be sold; cars have one rule; self-bets are priced per bettor and capped (R-1). Stage 3 is renamed High roller; washed cash waits in each front's safe; the islands get fronts; the simulation now opens the Alibi laundry after the first hour and launders through the cheapest route first. Every working assumption in J stands as a decision under Rachel's no-blockers rule (7 December 2026) until she vetoes it; they are logged in `../04_decisions_log.md`.")
w("")
w("**Every number in this model is a tuning placeholder (program R-10).** The numbers still add up: one item has one price, and the workbook `gate-04_economy_model.xlsx` holds the same numbers as this text. Both are written from one data file (`../working/gate-04-model/`), whose simulation produces section D. Gate 92 re-checks every later gate's prices against this model.")
w("")
w("It holds:")
for x in ["**A.** What money is: physical cash, and what is not cash (XC-01).","**B.** Clean and dirty money, laundering, and the cash type of every payout.","**C.** Stages, income by activity, and three play styles.","**D.** The simulation, and hours of play to each big purchase.","**E.** The three ladders no source prices: plots up to the island, body sculpting, the sponsor challenge.","**F.** The price register.","**G.** Upkeep.","**H.** Sinks, and the purpose test.","**I.** Resale and anti-farming rules.","**J.** Open questions, and costs handed to later gates.","**K.** Record (author's self-check).","**L.** The map ideas that land here."]:
    w("- "+x)
w("")
w("**Units.** Earn rates and upkeep are per hour of play. Where a source prices something per in-game day, week or year, this model reads one in-game day as one hour of play, a week as 7 hours and a year as 365 hours (a placeholder until the world clock is set; J2). A front's laundering capacity per in-game day is therefore its capacity per hour of play.")
w("")
# A
w("## A. What money is (XC-01)")
w("")
w("**Working assumption (XQ-01, pending the story thread):** in Era 2 the player's own money is physical cash. DOC-04 19.3 rules that \"No Funny Money\" is not a rule of the world and leaves \"whether the player's own money must be carried and stored\" to the economy (19.3 point 3: \"No line promises it either way\"). C.6 makes it Rachel's call for Era 2 (\"every big purchase is also a haul\"). This model takes C.6's reading for the player's own money only: the world keeps its banks, cards and wires, but the player's empire runs on cash, because it is dirty, watched and fought over. XC-01 stays pending in the conflict register until the story thread confirms (J1).")
w("")
w("| Form | Physical? | How it moves | Notes |")
w("| --- | --- | --- | --- |")
w("| Cash, dirty and clean | Yes | Carried, driven, flown or shipped; stored in safes | $1M in hundreds weighs about 10 kg (C.6). Raiders take at most 25% of a safe per raid (C.3) |")
w("| Goods that hold value (watches, chains, art, cards, sneakers, trophies, pedigreed guns) | Yes | Carried, displayed, stolen | Turn back into cash only by the routes in I1 |")
w("| Vehicles and pink slips | Yes | The title paper travels with the car | A pink slip is the stake in C.11 and SB-022 |")
w("| Deeds and mining claims | Yes | Hauled to the seller with the cash (C.3); filed at the county recorder (MI-174) | |")
w("| Bates bills (bandwidth, Premium Tier, SmartShot subscriptions) and wages | Paid in cash, automatically | Drawn from the base safe with the rest of the upkeep (G); no trip, no kiosk (P9) | An unpaid bill throttles the service; unpaid henchmen walk out |")
w("| Store reputation, Presence discounts | No | A price effect, not money | Capped (I6) |")
w("| Bank accounts, cards, wires | Not for the player | The world has them (19.3); the player's empire does not use them | If the story thread rules otherwise, A and B change, and the hauls go (J1) |")
w("")
w("**Carrying cash.** Pockets $20k; a backpack $500k (5 kg); a duffel $1M; a car boot $20M; a van $60M; an armoured truck $150M; a cargo plane or a ship beyond that. The Strip island at "+m(PLOTS[6][3])+" is about "+f"{PLOTS[6][3]/M*10/1000:g}"+" tonnes of cash: a convoy or a ship, and the biggest haul in the game (MI-111).")
w("")
# B
w("## B. Clean and dirty money")
w("")
w("**Start cash (J3).** The survivor walks into Era 2 with "+m(START_DIRTY)+" in dirty cash and no clean cash: everything the story's crew carried out is crime money. They start at the Alibi Hotels at E rank, as C.12 starts every member; the D-rank promotion job, which opens the laundry, takes the first hour of play (Gate 46 writes it), so the simulation opens the Alibi laundry at hour "+f"{ALIBI_OPEN:g}"+".")
w("")
w("**Who wants clean cash:** dealers of certified vehicles, flight schools and marinas (C.6, MI-105); deed sellers for Medium plots and up (a Small plot, a house, a trailer or a corner unit, takes any cash); the fashion houses (SB-034), the high-end stores and tuners (XQ-18, working assumption yes) and the licensed chrome clinics (SB-010); The Gavel and the art trade; Bates for body sculpting and sponsor challenges, which are public and on the record; every sanctioned buy-in (Concrete Jam's tour, the Smelter Pit's contender bouts and championship, the Apex, the Death Race, Citizen Strike) and the sanctioned extras sold at those venues (Citizen Strike rigs, the overclock, the revive, the drops); the Alibi's reinstatement fee; the county recorder (claim filing, MI-174) and the Lost Lode's works and diggers, who are on the county's books; leases (the flagship store, SB-044); and Bates's own goods (the SmartShot). Everyone else takes any cash: street labels and the resale floor, arms counters, back-alley chrome, robot-bot sellers, street buy-ins and pink-slip nights (street Concrete Jam games and scrap-bot bouts included), a con's own set-up costs (the Big Store), fences, the Eclipse's narco-sub, and Bates's automatic bills. F marks each price.")
w("")
w("**Laundering.** Dirty cash becomes clean cash only through a laundering route, each with a capacity per in-game day and a cut. Capacity is **per front**, and C.3 sets how many fronts each base has.")
w("")
w("| Route | Fronts | Capacity per front per in-game day | Cut |")
w("| --- | --- | --- | --- |")
w(f"| The Alibi laundry (C.12, D rank: \"launders small amounts\"), open from the first hour | 1 | {m(ALIBI_LAUNDRY[0])} | {ALIBI_LAUNDRY[1]*100:.0f}% |")
for hid in ["H2","H3","H4","H5"]:
    x=HD[hid]; fr=x[8]
    w(f"| {x[1]} | {len(fr)} | {m(fr[0][0])} | {fr[0][1]*100:.0f}% |")
for pid,(n,cap,cut) in ISLAND_FRONTS.items():
    w(f"| {[r for r in PLOTS if r[0]==pid][0][1].split(' (')[0]} ({pid}) | {n} | {m(cap)} | {cut*100:.0f}% |")
w("| Your street label (SB-044), once it trades | 1 | $500k | 12% |")
w("")
w("The simulation launders through the cheapest route first, so the Alibi laundry (the dearest) takes only what the fronts cannot. It does not model the islands' fronts (the islands are bought after the last holding) or the street label's front (worth under an hour of play to any milestone); both only make D faster.")
w("")
w("A Small base has no front (C.3), so in Stage 1 the Alibi laundry is the only route; it washes enough for a Medium base within about "+f"{max(SIM[s]['H2'] for s in STYLES):.0f}"+" hours of play (D). **The Clean Money Road (MI-111):** washed cash waits as clean cash in each front's own safe (the Alibi's in the player's Alibi vault). Once an in-game day, the day's batches go by the fronts' own convoy to the counting bank in New Downtown, where they are counted and held; this run is automatic (no chore, P9) and can be robbed at its choke points, and a robbed batch is lost to the player and becomes the robber's dirty cash. The player hauls cash from the bank only to make a purchase: the haul to the dealer is theirs to drive or guard (A). There is no cashier's draft (its critics' Fix). The simulation counts a batch as spendable as soon as it is washed, which is the same as a player who never loses a run.")
w("")
w("**Money keeps its colour (rule I8).** Anything bought with cash keeps the colour of that cash, and so does any claim on it: when it is sold, insured, bet or auctioned, it pays out in that colour. A car, watch, bot or deed bought dirty sells for dirty cash, wherever it is sold; a hull claim on a dirty-bought rig pays dirty; a cage bet pays in the colour of its stake. A thing won or taken takes the colour of how it was won: a pink slip won at a street night is dirty, a sanctioned title's car is clean, anything taken by force (a raid, a robbery, a deed taken under C.3) is dirty. The record of colour is the receipt, the title or the hull policy; a piece with no receipt is dirty. Clean-paying buyers (dealers, The Gavel, the assay office) pay clean only for goods bought clean or earned clean; they pay dirty for the rest, and The Gavel refuses them. Mixed cash counts as dirty: a thing bought partly with dirty cash is dirty.")
w("")
w("**Spend keeps its colour too.** Where a payout gives back what the player paid in, that spend must be clean for the payout to be clean. A buy-in is pooled into the purse, so every event whose purse pays clean takes clean buy-ins only, and events that take any cash pay dirty. A taxidermy fee is inside a mount's appraisal, so only a clean-paid mount goes to The Gavel. A label run is inside its sales, so a run bought dirty sells dirty (I8). The Lost Lode's works are inside its claim sale, so they take clean cash only. Income from a clean activity's running costs (ammo, repairs, wages inside a net rate) is not spend given back, and stays as C sets it. So the laundering routes above are the only way dirty cash becomes clean.")
w("")
w("**What every payout pays.**")
w("")
w("| Channel | Pays |")
w("| --- | --- |")
for a,b_ in [("Crime takes: robberies, heists, hijacks, contracts, cons (SB-015's \"clean\" means a con that ends without heat, not clean money)","Dirty"),
             ("Street racing purses and pink-slip nights; the cage at a street venue (MI-112)","Dirty"),
             ("Raid loot, invasion loot, a robbed convoy, tribute and protection money (C.2 to C.4)","Dirty: anything taken by force, or paid to make force go away, is crime money, whatever colour it was"),
             ("Bets on yourself at the cage (MI-112, I12)","The colour of the stake"),
             ("Sanctioned purses: the Apex tiers, the death matches, Citizen Strike, Concrete Jam's tour, the Smelter Pit's contender bouts and championship (their buy-ins take clean cash only)","Clean"),
             ("Concrete Jam street games and the Smelter Pit's scrap bouts (any-cash buy-ins)","Dirty"),
             ("The Bolt Club","No cash: the prize is the loser's bot head (C.5, MI-114)"),
             ("Boss bounties and live capture (C.14)","Clean"),
             ("Fences, the pawnshop and Frostline (SB-040)","Dirty"),
             ("The Gavel (MI-116)","Clean: it takes only earned lots that are clean under I8 (I1)"),
             ("The resale floor (SB-037)","Dirty"),
             ("Chop shops for stolen cars and parts","Dirty"),
             ("Dealers buying a car (I1)","The car's colour (I8): clean if bought clean or won at a sanctioned event; dirty if bought dirty or won at a street night"),
             ("BlackStone buying a deed taken by force (C.3)","Dirty, at 50% of the plot's price (I1)"),
             ("Rackets, the pimp empire, fakes","Dirty"),
             ("The street label and Fashion Week sales","The run's colour (I8): clean if the run was bought clean"),
             ("The Lost Lode's ore at the assay office, and the claim's sale (MI-174; works and wages clean only)","Clean"),
             ("Hull-cover claims (MI-113)","The colour of the cash that bought the insured thing (I8, I10)")]: w(f"| {a} | {b_} |")
w("")
# C
w("## C. Stages, income and play styles")
w("")
w("**Stages** are set by net worth: cash, plus holdings at their purchase price.")
w("")
w("| Stage | Name | Net worth | Holding its rates need |")
w("| --- | --- | --- | --- |")
for c,n,d,_,_ in STAGES: w(f"| {c} | {n} | {d} | {STAGE_HOLD[c]} and those before it (G) |")
w("")
w("A stage's rates assume its holding: crews come from bases, rackets need operation slots, and the bigger jobs need the garages and henchmen a bigger base holds. A player whose net worth passes a threshold without owning that stage's holding earns at the highest stage whose holding they own. **Gate 12 note (ED-222):** an island base has no rung on G's ladder yet; until Gate 89 places it, Gate 9 counts an island as H3 (S2) for its caps (Gate 9 A3; ED-209; XF-578).")
w("")
w("**Income by activity**, net per hour of play after that activity's own running costs (buy-ins, ammo, repairs, crew cuts). \"—\" means not open at that stage. The rates assume the player moves between districts, as C.13 intends; staying put cuts a crime rate by I2's 20% per repeat, which the model does not charge because its players move on.")
w("")
w("| ID | Activity | Source | Cash | "+" | ".join(SC)+" |")
w("| --- | --- | --- | --- | --- | --- | --- | --- |")
for a in ACTS: w(f"| {a[0]} | {a[1]} | {a[2]} | {pays(a[3])} | "+" | ".join(m(x) for x in a[4])+" |")
w("")
w("**The Bolt Club pays no cash** (C.5's zero-cash rule; GDD p10; MI-114). Its prize is the loser's bot head for the reliquary; robot-fight income is the Smelter Pit's (A08), the big-stage league C.5 keeps. A10's Stage 1 rate is low on purpose: the $100K Granny tier loses to whale rigs (C.8), so a fresh player earns there only with stolen kit or the oddball weapons. A17 is an optional holding (MI-174) and is in no style's mix. A07 and A08 pay dirty at Stage 1: a fresh player has only dirty cash, so their Stage 1 rates are the street tier (street Concrete Jam games, scrap-bot bouts) with any-cash buy-ins; the sanctioned tiers, with clean buy-ins and clean purses, open at Stage 2. A05 pays dirty in full: a pink-slip car won at a street night sells for dirty cash under I8, so nothing in it is clean.")
w("")
w("**Play styles.** Each style is a mix of activities by stage. The table gives the gross rate and how much of it is dirty.")
w("")
for sname,(desc,mix) in STYLES.items():
    w(f"**{sname}** ({desc}).")
    w("")
    w("| Stage | Mix | Gross per hour | Of which dirty |")
    w("| --- | --- | --- | --- |")
    for st in SC:
        d,c=style_split(sname,st); mx=", ".join(f"{a} {f*100:.0f}%" for a,f in mix[st].items())
        w(f"| {st} | {mx} | {m(d+c)} | {m(d)} ({d/(d+c)*100:.0f}%) |")
    w("")
# D
w("## D. The simulation, and hours of play to each big purchase")
w("")
w(f"Section D comes from a step-by-step simulation in steps of {DT} hours of play (`../working/gate-04-model/data.py`, function `simulate`). Each step:")
w("1. The style earns its rate for the stage its net worth and holdings allow (C), split into dirty and clean cash.")
w("2. Upkeep for the holdings owned is drawn, dirty cash first (G).")
w("3. Every laundering route owned washes dirty cash up to its capacity, less its cut, cheapest cut first; the Alibi laundry opens after the first hour (B).")
w("4. The player buys the next holding (H1 to H5, G) as soon as the right cash covers it; H1 is bought at once with the start cash.")
w("5. A big purchase is reached when the right cash on hand covers its price (clean cash for clean-only goods).")
w("")
w("\"Save all\" charges no starting kit bought before income (a scrap bot, a first war-rig); \"save half\" brackets it. \"Save half\" spends half of every hour's income (on gear, fun and show) before anything else; upkeep and holdings are paid in full. Spent money is not counted toward net worth, a simplification that makes \"save half\" slower than a player who keeps goods at fence value.")
w("")
w("**When each holding is bought** (hours from the start of Era 2, saving everything):")
w("")
w("| Holding | Price | "+" | ".join(STYLES)+" |")
w("| --- | --- | --- | --- | --- |")
for hid in MILESTONES:
    w(f"| {hid}: {HD[hid][1]} | {m(HD[hid][2])} | "+" | ".join(h(SIM[s].get(hid)) for s in STYLES)+" |")
w("")
w("**Hours to each big purchase**, saving everything and, in brackets, saving half. The player keeps buying holdings along the way.")
w("")
w("| Purchase | Price | Cash | "+" | ".join(STYLES)+" |")
w("| --- | --- | --- | --- | --- | --- |")
for n,p,c in BIG:
    w(f"| {n} | {m(p)} | {'Clean only' if c=='clean' else 'Any cash'} | "+" | ".join(f"{h(HRS[(s,n)][0])} ({h(HRS[(s,n)][1])})" for s in STYLES)+" |")
w("")
w("**What the numbers show.** The Hustler gets its first toy fastest and is held back by laundering: its clean purchases wait on the fronts. The Competitor earns clean money and reaches the island first. The Mogul is slowest throughout: most of its income is dirty and waits on the fronts, which is why the Mogul builds them first. Every style has a first big buy inside about "+f"{-(-max(HRS[(s,BIG[0][0])][0] for s in STYLES)//10)*10:.0f}"+" hours of saved play (the champion bot: "+", ".join(f"the {s}'s at {HRS[(s,BIG[0][0])][0]:.0f}" for s in STYLES)+"); the per-activity table below shows that every activity also has a big thing of its own to save for (P4).")
w("")
PA=[("A01, A02","Robbery and heists","A heist crew's armoured truck or a tier 4 gear slot","$1.5M"),("A03","Cons","The Big Store set-up (SB-015)","$500k"),
    ("A04","Alibi contracts","S-rank standing, and the reinstatement fee if blacklisted (C.12)","$2M to $10M"),("A05","Street racing","A pink-slip-night stake car and the full tune (C.9)","$100k to $500k"),
    ("A06","The Apex tiers","The Apex buy-in and an Apex car","$1M plus the car"),("A07","Concrete Jam","A glass court (SB-021)","$2M"),
    ("A08","The Smelter Pit","A champion bot","$3M"),("A09","Cradle Carnage","The Death Race buy-in and the war-rig build (J8)","$1M plus the rig"),
    ("A10","Citizen Strike","A whale rig","$1M to $15M"),("A11","Boss hunts","A full Megalodon mount","$5M"),
    ("A12","The pimp empire","The throne room and a skyscraper's club floors (J8)","$1.5M a floor and up"),("A13","Base rackets","A tower","$25M to $60M"),
    ("A14","Street label","Your own Fashion Week show (SB-044)","$2M"),("A15","Fakes","A Ghost-grade run (SB-046)","$500k"),
    ("A16","Resale floor","A one-of-one sample (SB-036)","$100k to $2M"),("A17","The Lost Lode","The claim and its diggers","$25k plus wages")]
w("| Activity | | Its own big buy | Price |")
w("| --- | --- | --- | --- |")
for a in PA: w("| "+" | ".join(a)+" |")
w("")
# E
w("## E. The three ladders")
w("")
w("### E1. The plot ladder (C.3, XD-05)")
w("")
w("| Rung | Plot | Source | Price | Cash |")
w("| --- | --- | --- | --- | --- |")
for r in PLOTS: w(f"| {r[0]} | {r[1]} | {r[2]} | {band(r[3],r[4])} | {r[5]} |")
w("")
w("The island rungs sit above every tower, fully built, as the map roadmap's Gate 76 requires (acceptance 5: \"priced above every tower\"). The Strip island and the Unlisted Isle share the top band: both are the peak of wealth. MI-131 priced the Unlisted Isle \"at the island tier\" with a $90M placeholder; the tier is now set here, so its price follows the tier, paid as back taxes at City Hall in clean cash. How many islands there are is XQ-21, now set by the map (below). Stein Island and the Supermax island are never for sale (R-8). Island upkeep and contents are in G and E1.")
w("")
w("**Which island is which (map R-9 record).** Map Gate 5 decided OQ-115 under its MD-12 (Rachel's no-blockers rule): two private islands for sale, 0.2 to 0.3 km² each; map Gate 6's draft places them as GEO-19, 0.30 km² each, one off the Strip and one off the bluff. L6 is the bluff island, sold as it stands; L7 is the Strip island, sold built out with its airstrip; L8 is the Unlisted Isle, Lazaret Key (14 ha, MI-131). So J5 (XQ-21) now reads three islands for sale in all, each sold once in each player's game. The \"islet\" of version 3 is the bluff island.")
w("")
w("### E2. The body-sculpting ladder (XD-04: \"it wont be cheap million easy to do it\")")
w("")
w("| Rung | What changes | Price |")
w("| --- | --- | --- |")
for r in SCULPT:
    pr="The price of the rung it reverses" if r[2] is None else band(r[2],r[3])
    w(f"| {r[0]} | {r[1]} | {pr} |")
w("")
w("Clean cash only, paid to Bates Pharmaceuticals. Sculpting changes looks only and no stat (XQ-20's working assumption); it opens only after the postgame ends, so story-owned content never meets a sculpted survivor (XQ-26's working assumption). Procedure, recovery and limits are Gate 33's, including R-8: no sculpt ever produces a childlike body. The ladder starts at "+m(SCULPT[0][2])+", as program section 7 records.")
w("")
w("### E3. The sponsor challenge (XD-05; XQ-22, XQ-27 to XQ-29)")
w("")
w("Pay the event's sponsor, Bates Pharmaceuticals, to challenge a competitor mid-event. Clean cash only. The fee is a sink: Bates keeps it, win or lose.")
w("")
w("| Rung | Event tier | Against a player | Against an NPC champion (XQ-22) |")
w("| --- | --- | --- | --- |")
for r in SPONSOR: w(f"| {r[0]} | {r[1]} | {m(r[2])} | {m(r[3])} |")
w("")
w("**What a win pays: never cash.** The winner gets the broadcast moment (the announcer's call, the replay, the flashes; P8), a Presence boost in that district under SB-033's own rules, inside I6's cap (not a timed week, which was declined SB-047's mechanic), and a challenge trophy for the base, which can never be sold (I14). The loser loses what the event itself stakes, and nothing more goes to the winner. **Limits:** one sponsor challenge per player per event; the same rival, player or NPC champion, can be challenged once per real-time day. The challenge runs in the challenged player's world, the challenged player is the host the challenger trolls, and the host's revenge is a one-off invasion (XQ-27 to XQ-29's working assumptions; Gate 9 sets it). An NPC champion who is challenged takes the same revenge: their crew invades the challenger's world once (XQ-22). Troop 66's champions, the Citizen Strike clan and the Canoe Shredder (ED-045; the GDD's \"Samoa Shredder\" stays until the GDD thread records it), follow XQ-11: no scout is ever hurt (D-59).")
w("")
# F
w("## F. The price register")
w("")
w("Every price in Appendix C v2.12 and session 1 (Appendix D v1), the GDD prices those sections cite, and the prices of the map ideas that land here. \"Adopted\" keeps the source's price. \"Set here\" gives a number where the source names a cost but no figure. \"Mapped\" turns a symbol into C.6's bands. Prices from declined session 1 ideas (SB-002, SB-012, SB-047) are kept as placeholders for the gates that reconsider them. Superseded (ED-079, rule I1), each marked in its row: SB-040's Gavel rung (90% to 300%) now applies only to earned lots, and its \"full set worth 2x\" now lifts a piece to 70%; and the Gavel layers of session 1 that rest on store-new or forged goods, SB-040's \"auction a grail reference at The Gavel\" and SB-015's \"forge provenance good enough for the auction houses\", are handed to Gates 82 and 39 to replace with layers I1 allows. One placeholder is replaced: MI-131's $90M for the Unlisted Isle (E1). Roster names marked † await Gate 3's renames XO-11 and XO-20; the roster is canon, so the old names stand until the story thread records the new ones (Gate 3, A3). Income lines are marked \"Pays dirty\". F numbers moved from version 2, because version 3 adds lines.")
w("")
w("| # | Source | Item | Price | Unit | Cash | Status |")
w("| --- | --- | --- | --- | --- | --- | --- |")
for i,(src,item,lo,hi,unit,cash,st) in enumerate(P,1):
    w(f"| F{i:03d} | {src} | {item} | {band(lo,hi)} | {unit} | {CASH.get(cash,cash)} | {st} |")
w("")
w("**Consistency checks.** (1) SB-001's weapons, SB-009's chrome and SB-033's armour-weave linings all price inside C.6's tiers ($25k to $5M a slot), and SB-002's $ to $$$$$ marks map onto the same five tiers. (2) The robot bots match C.5 and C.6. (3) The GDD's $50k ad skip and SB-009's $50k match; the GDD's $500 Shoe-Shine Thrones and SB-038's match. (4) SB-044's own Fashion Week show ($2M) is the top of SB-045's slot band. (5) SB-011's harvested parts (30% to 60% of new) sit inside the fence ladder. (6) Resale above the fence ladder exists only on the resale floor, at The Gavel (earned lots only) and for sealed pulls, each under its own rule in I1; no store-new piece ever fetches more than 70%. (7) The GDD's $15k grails sit inside SB-036's limited resale band, and its $10M+ rosters inside C.8's whale-rig band.")
w("")
# G
w("## G. Upkeep")
w("")
w(f"Upkeep is built from F's prices: wages per henchman per in-game day (grunt {m(WAGE['grunt'])}, soldier {m(WAGE['soldier'])}, specialist {m(WAGE['specialist'])}), Bates bandwidth at {m(SLOT)} per slot per in-game day, and each holding's fixed running cost. It is drawn from the base safe without a chore (P9): the count drops and the henchmen are paid. Unpaid henchmen walk out, and some sell your floor plan to a feud rival (C.6). The model's player buys these holdings in order (D):")
w("")
w("| Holding | Price | Staffing the model assumes | Bandwidth slots | Fixed | Upkeep per hour |")
w("| --- | --- | --- | --- | --- | --- |")
for x in HOLDINGS:
    st=", ".join(f"{n} {k}s" for k,n in x[5].items())
    w(f"| {x[0]}: {x[1]} | {m(x[2])} | {st} | {x[6]} | {m(x[7])} | {m(hold_upkeep(x))} |")
w("")
w("A player can staff below these figures (C.3's henchman numbers are caps) and pay less, at the cost of raid defence. The bluff island and the Strip island add $400k and $1M an hour (the Unlisted Isle as the Strip island) (a garrison, the harbour, the airstrip, the house staff); they repay it with operation slots and fronts (E1) as well as show. Repairs after raids, races and fights are inside each activity's net rate (C). Protection payments are a choice (C.6).")
w("")
# H
w("## H. Sinks and the purpose test")
w("")
w("C.6's test: a sink passes if it buys something you can feel (a stat, a win, a place you can now go, a vehicle you can now take) or show off.")
w("")
SINKS=[("Gear tiers, chrome, weapon mods, sneakers","Feel: direct stat increases (C.6, C.8)"),
("Crew upgrades and henchman wages","Feel: a stronger crew, bigger hunting and raid parties"),
("Robot bots and repairs","Feel and show: Smelter Pit purses; Bolt Club heads for the reliquary (MI-114)"),
("Plots, floors, the penthouse, the islands","Feel and show: operation slots, fronts, bandwidth, a landmark on other players' skylines"),
("Base upkeep","Feel: the base keeps its slots, guards and fronts working"),
("Buy-ins","Feel: entry to a purse that pays more than the buy-in"),
("Collectables: cards, figures, records, art","Show: the shelf and the walls (Gate 87); sealed buys lose on average (I13), so they are bought to keep, not to farm"),
("Vehicles and their certifications","Feel: new places and vehicles you can now steal and fly"),
("Repairs (cars, bots, gear, clothes)","Feel: the stat comes back; worn gear is weaker (C.8)"),
("Laundering cut","Feel: clean cash opens the dealers, houses, deeds and Bates"),
("Bates bandwidth, Premium Tier, subscriptions","Feel: chipped workers and SmartShots keep working; no ad freezes"),
("Hull cover (MI-113)","Feel: a wrecked rig, bot, sub or tower is paid out instead of cubed"),
("The Gavel's buyer's premium","Show: the room watches you win the lot"),
("Taxidermy","Show: mounts, and a small base bonus (C.14)"),
("Body sculpting","Show: a new body"),
("Sponsor challenges","Feel and show: a duel on air, Presence, a trophy (E3)"),
("Fashion, jewellery, tattoos, cuts, dry cleaning, tailoring","Feel and show: Presence moves prices and opens doors (SB-033)"),
("Bottle service, clubs, DJs","Show: Presence for a week in that district (SB-047)"),
("Tuition, the Codex, the dyno, track rent","Feel: styles, handling bonuses, a better tune"),
("Fence losses","Feel: goods turned back into spendable cash"),
("Reinstatement fee","Feel: the Alibi Hotels open again"),
("Ref bribes, the Reverend's call, fire-colour packs","Feel and show: a crowd and a ref on your side, your colours"),
("Bates's 15% cuts (Brain-Linked earnings, murder pots)","Feel: the price of using Bates's chips and Bates's arenas")]
w("| Sink | What it pays back |")
w("| --- | --- |")
for a,b_ in SINKS: w(f"| {a} | {b_} |")
w("")
w("Two costs buy nothing back on purpose: the GDD's $5k corpse-cleanup fee (s8), a stake of losing in Citizen Strike, and the $500k Iron Cradle blood-tax, the Welcher penalty paid per branding by a player who pulled a gun to keep a lost ride (s8). Both are penalties like a lost pink slip (P6), not sinks. Nothing else only drains: there is no way to buy down an area's Crime Level (C.13), and no tax that buys nothing.")
w("")
# I
w("## I. Resale and anti-farming rules (C.13, C.14)")
w("")
w("### Resale: one rule per family of goods (rule I1)")
w("")
RS=[("Goods sold to the fence ladder (anything, stolen included)","Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)","Dirty"),
    ("Store-new pieces (watches, chains, art from a dealer, fashion, anything a store or dealer ever sold new)","At most 70% of the store price anywhere, the fence ladder and The Gavel included, whatever play has done to it (worn in a win, graded, owned by anyone). **The one exception is the resale floor** (next row but one): limited releases, collabs and customs sell there at market prices, bounded by each release's fixed count, the 3x back door, The Tape's 9%, the customs band (SB-038) and dirty pay. I1a: SB-040's full set (box, papers, receipt, grading) is what lifts a piece from the fence's 50% to Frostline's 70%; it never lifts it higher (it supersedes SB-040's \"worth 2x\"). Forged papers are spotted by Frostline and The Gavel, and the piece is refused","Its colour (I8)"),
    ("The Gavel (MI-116, MI-091)","Lots in three themed sales, cars, trophies and deeds (MI-116), each clean under I8 and I1. **Trophies:** earned trophies the Hall of Exploits certifies (MI-091): boss and record-fish mounts whose taxidermy was paid clean, a sanctioned title's belt or cup; certification triples the appraisal (MI-091's 3x), and the appraisal is the mount's taxidermy price (C.14) or, for a title, its event's top purse. **Cars:** a car won from a named champion at a sanctioned event, appraised at its roster price. **Deeds:** a deed bought clean, appraised at the price paid. Never: store-new pieces (they follow the row above), stolen goods, anything taken by force (gang colours, vault plates, deeds taken under C.3), anything dirty, and no-cash prizes (I14); such trophies can be certified and shown, never sold. One themed sale per theme per in-game month; up to 5 lots per player per sale; NPC whales bid from a budget of $50M per sale, shared; the expected hammer is 100% of appraisal, and SB-040's 90% to 300% is the range of single results; the buyer pays a 20% premium. A certified trophy is hunting income (A11's rate), bounded by I4's boss returns, the lot cap and the whale budget","Clean"),
    ("The resale floor (SB-037: sneakers, streetwear, collabs, customs)","A market: prices follow supply. Each limited release has a fixed count; retail pairs come only through the campout, the raffle (one entry per face) or the back door at 3 times retail; The Tape takes 9%. A general-release item is never scarce, so it sells for at most 70% of retail. This is A16's income, and it ends when a release sells through","Dirty"),
    ("Sealed buys (card packs, rare boxes, blind boxes, the Estate Box)","The expected resale value of the contents is at most 60% of the price (70% for the Estate Box). Rare pulls exist; on average the house wins","Their colour (I8)"),
    ("Vehicles (one rule, every kind of craft)","Every car, aircraft, boat and sub sells to a dealer at 50% of roster price, in its colour (I8), whether bought or won by pink slip. Stolen road vehicles and parts go to chop shops at 30%, dirty; a stolen aircraft, boat or sub has no buyer but theft to order (Gate 40), at no more than 30%, dirty, and Gate 92 checks the big ones (a $45M yacht, a $68M jet). A car won from a named champion at a sanctioned event is clean and sells only at The Gavel; one won at a street night is dirty and sells only to a dealer at 50%, dirty","Its colour; chop shops dirty"),
    ("Deeds","A bought deed sells back to the seller's agent at 50%, in its colour (the Krane's head on a sold base's wall moves by delivery, never with the deed: Gate 8 B4 state 7; Gate 12 note, XF-555). A bought clean deed can instead go to The Gavel. A deed taken by force (C.3) sells only to BlackStone, at 50% of the plot's price, for dirty cash; the plot can hold a base, but no front, because a front needs a deed bought clean","Its colour; taken by force, dirty"),
    ("Car and gun parts you remove","40% of the part's price","Its colour (I8)")]
w("| Family | Rule | Pays |")
w("| --- | --- | --- |")
for a in RS: w("| "+" | ".join(a)+" |")
w("")
w("### Anti-farming rules (I2 to I14)")
w("")
AF=[("I2","Repeat targets cost more. Each repeat robbery of the same kind of target in the same area adds a permanent security tier and pays the same or less (C.13); each repeat within an in-game week cuts that activity's net rate by 20%. Moving to another district resets it."),
("I3","No payout grows with heat. Takes, purses and bounties never rise with an area's Crime Level or a store's security tier (C.13: \"Only harder, never richer\")."),
("I4","Bosses come back late and somewhere new. A killed boss returns only after a long time (placeholder: one real-time week, as C.13's cooling), at a new site, and must be tracked again (C.14). Its bounty is paid once per spawn; live capture pays three times (C.14)."),
("I5","Competitions pay once. A purse is paid once per event instance, and every entry has a buy-in. The sponsor challenge never pays cash (E3)."),
("I6","Discounts are capped. Store rep (up to 15%) and Presence (up to 15% off, including a sponsor-challenge win's boost) together never take more than 25% off a price, so the cheapest a piece can be bought (75%) stays above the most a store-new piece fetches anywhere (70%, I1)."),
("I7","Contracts pay the same anywhere. Alibi contracts avoid targets you have hit and pay the same whatever the area's Crime Level (C.13)."),
("I8","Money keeps its colour (B). Goods, deeds, claims and bets pay out in the colour of the cash that bought them, or of how they were won; anything taken by force is dirty; mixed cash counts as dirty. Spend keeps its colour too: where a payout gives back what was paid in (a buy-in, a taxidermy fee, a label run, the Lost Lode's works), that spend must be clean for the payout to be clean. Laundering routes, capped per front per in-game day, are the only way dirty cash becomes clean."),
("I9","No catch-up money. No payout, price or opponent changes because the player is ahead or behind (P13). **Gate 12 note (ED-222):** one named exception, asked for by C.4: Gate 9's bully cut (a raid or feud raid on a smaller target pays the stronger side half; Gate 9 E1, F4; XF-567)."),
("I10","Insurance cannot pay a profit. A hull-cover claim (MI-113) pays 80% of insured value, never more than the purchase price, in the colour of the cash that bought the insured thing, after at least one in-game week of premiums; a wreck the policyholder caused in their own world with no opponent is refused. A paid-out wreck belongs to the underwriter, who salvages it. Insure, wreck and claim always loses money. Hull cover is for war-rigs, bots, subs and towers only: planes are not covered."),
("I11","Robbed cages and vaults come back tougher, not richer (MI-112, MI-116; C.13)."),
("I12","Betting on yourself (MI-112): the stake is at most your own buy-in; the odds are priced on your own form in that event (your record), so the expected bet is a loss for each bettor, a champion included; the net win is at most 1 times your buy-in; the bet pays in the colour of its stake; and a bet is void (stake returned) if any opponent is in your crew or party. You cannot bet against yourself, so throwing a match never pays."),
("I13","Sealed buys lose on average (I1), so no pack, box or crate can be bought to farm."),
("I14","No-cash prizes can never be sold, pawned, fenced or auctioned: Bolt Club heads (C.5, MI-114), sponsor-challenge trophies (E3) and the other trophies the sources say pay no cash. They are bound to the base that holds them; stolen in a raid, they go to the raider's reliquary, never to cash. **Gate 12 note (ED-222):** the Krane's head is never taken: a raid can only deface it, and it never goes to a reliquary (Gate 8 B4; XC-08; XF-555).")]
w("| Rule | What it says |")
w("| --- | --- |")
for a,b_ in AF: w(f"| {a} | {b_} |")
w("")
# J
w("## J. Open questions, and costs handed to later gates")
w("")
w("**Under Rachel's no-blockers rule (7 December 2026: \"no blockers, you guys decide ill veto later\"), every working assumption below is now a decision that stands until she vetoes it, logged in `../04_decisions_log.md`.** Where the story or map thread owns the canon, the decision goes to that thread to record; this model does not write into its files.")
w("")
w("| ID | Question | Owner | Decision (stands until vetoed) |")
w("| --- | --- | --- | --- |")
for r in [("J1 (XC-01, XQ-01)","Is the player's Era 2 money physical cash?","Story thread; Rachel","Yes, as A sets out. XC-01 stays pending"),
          ("J2","How long is an in-game day in hours of play?","The world clock's owner; Gate 92","One hour of play"),
          ("J3","How much cash, of which kind, does the player bring into Era 2?","Story thread; Rachel",m(START_DIRTY)+", all dirty"),
          ("J4 (XQ-18)","Do high-end stores want clean money?","Rachel","Yes (B)"),
          ("J5 (XQ-21)","How many islands are for sale?","Decided: map OQ-115 under MD-12","Two private islands (GEO-19) and Lazaret Key, the Unlisted Isle: three in all, each sold once in each player's game (E1)"),
          ("J6 (XQ-22, XQ-27 to XQ-29)","Sponsor challenges against NPC champions; whose world; who is the host; what revenge","Rachel","As Gate 1 assumes (E3)"),
          ("J7","Is roster SEA-11, the MY Sovereign ($600M), for sale?","Rachel; story thread (the roster's owner)","No: it is an Era 2 arena and raid target (XO-35). If it is sold, it prices at the island tier"),
          ("J9 (XQ-20, XQ-26)","Does sculpting change stats; how does story content meet a sculpted survivor?","Rachel; story thread","Looks only; sculpting opens after the postgame (E2)"),
          ("J10 (MI-121)","Is a find the right to something money then builds?","Decided (ED-076); the map thread records it","Yes: finds give rights (a deed, a claim, a key); building on them costs F's prices. The one exception is cash already lying in the world as loot, such as the unspent shares in MI-175's getaway cars: it is dirty, and like every find it recurs on the world clock (map MD-09, no one-time events)")]:
    w("| "+" | ".join(r)+" |")
w("")
w("**J8. Costs the sources name without a figure, handed to their gates.** Each gate sets the figure inside the limit given here, and Gate 92 checks it.")
w("")
w("| Cost | Source | Gate | Limit this model sets |")
w("| --- | --- | --- | --- |")
for r in [("The war-rig build","C.6; GDD s8","66","Tier 3 to tier 5 gear prices ($400k to $5M a part)"),
          ("Pressure-seal refits for subs","C.6","49","10% of the sub's price per refit"),
          ("Chrome's daily meds and servicing","SB-009","31","Drawn with upkeep; under 2% of the chrome's price per in-game week"),
          ("The street label's laundering capacity rising with sales (SB-044)","SB-044","85","From B's $500k a day at 12%, up to a tower front's $1M; the simulation leaves the label out (B)"),
          ("BlackStone's foreclosure fee","C.3","89 (with XQ-30 and XC-04)","More than the plot's price: fast and expensive"),
          ("Turf tax, protection, tribute, Lo Pike's tip, contracted hitmen","C.2, C.4, C.6","36 to 46, 45","No more than 10% of the target's hourly income"),
          ("Open Wire and invaded-mission bonuses; the Most Wanted multiplier","C.2","9","Inside I3: they reward risk, never heat"),
          ("Alibi invoices and the minibar","C.12","46","Small: under $50k an invoice"),
          ("Coats, pimpmobile upgrades, the throne room, severance","C.1","42","Gear and floor-module prices (C.6, C.3)"),
          ("Night Ring tolls and pull-off vending","SB-023","60","Under $1k a toll"),
          ("Murals","SB-026","62","Like the sign-writer: $2k to $50k"),
          ("Body kits, paint and labour","SB-029","65","C.9's part bands")]:
    w("| "+" | ".join(r)+" |")
w("")
w("**Gates that take prices from here:** 6 (gear tiers and Kit Rating), 9 and 74 (sponsor challenges), 13 to 28 (weapons, the arms trade, gunsmithing, ammunition), 29 to 34 (chrome, Bates Juice, sculpting), 35 to 46 (crime payouts), 47 to 54 (bosses, taxidermy, bounties), 55 to 75 (buy-ins and purses), 76 (the games balance check), 77 to 88 (fashion, sneakers, watches, cards, your own label, showing off), 89 (plots, fronts and the island, with XQ-30 and XC-04), and 92 (the re-check). The map program's own Gate 76 (its island and site gate) is a different gate from this roadmap's Gate 76.")
w("")
# L
w("## L. The map ideas that land here (C0 g)")
w("")
w("| Idea | What it sets for the economy | Carried as | Critics' Fix lines |")
w("| --- | --- | --- | --- |")
for r in [("MI-105 The Flight Line","Planes are bought in clean cash on the apron and flown out at once; a crash on take-off is a total loss (hull cover does not cover planes, I10)","B (clean cash); F's C.7 prices","A certification survives a crash; Gate 18 settles the VIP hangar"),
          ("MI-111 The Clean Money Road","Laundering is a convoy from the fronts to a counting bank and on to the dealer, robbable at choke points","B","No cashier's draft: dealers take laundered cash only"),
          ("MI-112 The Cage Desks","Buy-ins are paid in duffels at a visible cage; the purse sits in a glass vault; players can bet on themselves","F (bet cap); B (cage pays as its venue); I11, I12","A robbed cage comes back tougher, not richer"),
          ("MI-113 The Hull Underwriters","Hull cover on war-rigs, bots, subs and towers at a percentage of value per week; a paid claim keeps a wreck out of the crusher","F (1% a week; claims pay 80%); I10","The cubing line is GDD p20; \"acts of Kuthulu\" only on Era 2 policies; the underwriters are not the Reserve's insurer (spine s1, s4)"),
          ("MI-116 The Gavel","Player lots of cars, trophies and deeds; 20% buyer's premium; NPC whales; auctions set city prices; its vault is a heist","I1 (clean lots only: certified earned trophies, champions' cars won at sanctioned events, deeds bought clean); F (premium, lots, whale budget); I11. The narrowing (no stolen, dirty or forced lots) is XC-06, sent to the map thread","Not FG-42 or FG-43. After its vault is robbed, C.13 moves the sales: the next themed sales run in another district's saleroom while the dome's vault is rebuilt tougher (I11)"),
          ("MI-091 (lands at Gates 5 and 53; touched here)","Certified trophies sell for three times as much and can go to The Gavel","I1: the 3x applies to certified earned trophies that are clean; a bot's head (I14), a street pink slip, a taken gang colour and a vault plate can be certified and shown but never sold. The narrowing is XC-05, sent to the map thread","Critic C: \"a money faucet; tune it\": bounded by I4, the lot cap and the whale budget"),
          ("MI-121 The Hiding Grammar","A find is the right to something money then builds","J10 (pending Rachel)","—"),
          ("MI-131 The Unlisted Isle","Sold only to the holder of its burned deed, at the island tier, as back taxes","E1 (L8); J5","The burned deed's trail survives because MI-141 keeps passed lots (MI-141's Fix)"),
          ("MI-174 The Lost Lode","A staked mine worked by hired diggers for a steady, dangerous income, or the claim sold","A17; F (filing, sale)","The digger income is Era 2's (C.3, C.6); claims are mining rights, not base plots, and not the island tier")]:
    w("| "+" | ".join(r)+" |")
w("")
# K
w("## K. Record (author's self-check, version 3, 7 December 2026)")
w("")
w("- **(1) Every price in Appendix C and session 1 is in the model, or marked superseded with a reason; the plot, sculpting and sponsor ladders are in it.** F lists "+str(len(P))+" price lines. The session 1 entries not listed carry no price. SB-040's Gavel rung and full-set 2x are superseded in part, with ED-079 as the reason (F's note); MI-131's $90M placeholder is replaced (E1). Costs named without a figure go to their gates with limits (J8). E1 to E3 hold the ladders.")
w("- **(2) Hours to each big purchase at three play styles, and no sink that only drains.** D (from the simulation, with laundering and holdings) and H.")
w("- **(3) XC-01 is resolved, or carried as pending with a working assumption.** Carried (A, J1).")
w("- **(4) The spreadsheet's numbers match the text.** Both are written from one data file. The workbook's Inputs sheet holds the start cash, thresholds, wages, slot price and laundering routes; its Styles sheet computes each gross rate by formula from the Activities sheet; its Upkeep sheet computes each holding's upkeep by formula; its Hours and Milestones sheets hold the simulation's results, which `data.py` reproduces from the inputs.")
w("- **C0.** (b) Canon: no story fact is set; the Bolt Club keeps its zero-cash rule; the island rungs follow map Gate 76 and MI-131; Stein Island and the Supermax island are excluded. (c) Era: everything here is Era 2. (d) Numbers: placeholders, consistent (F's checks; D from the simulation). (e) Originality: the new labels are plain words (the stages Fresh out, Operator, High roller and Magnate; \"Shot-caller\" is dropped because it repeats C.2's rank 7; the styles Hustler, Competitor and Mogul); \"Kingpin\", a GDD title, is no longer used. (f) Limits: R-8 holds (no minors; sculpting limits are Gate 33's; never Stein Island or the Supermax). (g) Ideas: no session 1 idea lands here; the eight map ideas that do are carried in L. (h) Proposals: J, now decisions under Rachel's no-blockers rule, logged in `../04_decisions_log.md`. (i) Gates 1, 2 and 3 stand. (k) Troop 66: E3 follows XQ-11. (l) No chores: upkeep and Bates bills are drawn automatically (A, G).")
w("")
w("### How attempt 1's required findings were fixed (version 2)")
w("")
w("| Finding | Fix |")
w("| --- | --- |")
for r in [("R-1: D ignored laundering and charged upkeep for holdings never bought","D now comes from a simulation that launders through the fronts owned, buys holdings H1 to H5 along the way and charges upkeep only on those owned; C and D's claims restated from its results; I2's repeat cut stated as left out because the model's players move on"),
          ("R-2: the clean and dirty split dead-ended at Stage 1","Start cash $1M dirty; the Alibi laundry open from the first hour; capacity per front with C.3's front counts; a cash type for every payout channel; cons pay dirty (SB-015's \"clean\" means no heat)"),
          ("R-3: Bolt Club cash purses and paid challenges","The Bolt Club pays no cash; robot-fight income and challenge tiers move to the Smelter Pit"),
          ("R-4: the sponsor's bonus could be farmed","A win pays the broadcast moment, Presence and a trophy, never cash; one challenge per event; one per rival per real-time day"),
          ("R-5: resale priced two ways; sealed buys uncapped","I1 sets one rule per family (fence ladder, The Gavel, the resale floor, store-new pieces, sealed buys, vehicles, parts), each consistent with I6"),
          ("R-6: seven map ideas not carried","Section L carries all eight with their Fix lines; I10 to I12 add the insurance, cage and betting checks; K has a C0 (g) line")]:
    w("| "+" | ".join(r)+" |")
w("")
w("### How attempt 3's findings were fixed (version 4)")
w("")
w("| Finding | Fix |")
w("| --- | --- |")
for r in [("R-1: spend given back inside clean payouts (buy-ins, taxidermy, label runs, the Lost Lode's works) still turned dirty cash clean","Spend keeps its colour (B, I8): a payout that gives back spend is clean only if the spend was clean. Sanctioned buy-ins take clean cash only (F splits the mid tier by venue and prices the Smelter Pit's contender and championship buy-ins); Concrete Jam and the Smelter Pit pay dirty at their Stage 1 street tier (A07, A08), and D is rerun; only clean-paid mounts reach The Gavel, appraised at their taxidermy price; label runs sell in their colour; the Lost Lode's works and wages take clean cash only, and its claim sale pays 60% of them. K's claim now holds: no channel pays clean for dirty value"),
          ("R-2: the 70% store-new cap contradicted the resale floor and A16; supersessions unmarked","The resale floor is I1's one stated exception, with its bounds (fixed counts, the 3x back door, The Tape's 9%, the customs band, dirty pay); A16 stands, and version 3's claim that no style uses resale is corrected. SB-040's Gavel rung and full-set 2x are marked superseded in part (ED-079); the Gavel layers of SB-040 and SB-015 go to Gates 82 and 39; F's header and K (1) corrected"),
          ("R-3: I1 and I14 contradicted MI-091 and MI-116, unrecorded","The Gavel takes MI-116's cars, trophies and deeds, and MI-091's certified trophies at 3x, within I8 and I14; L restated and MI-091 added; the narrowing is XC-05 (MI-091) and XC-06 (MI-116) in the conflict register, sent to the map thread through the coordinator")]:
    w("| "+" | ".join(r)+" |")
w("")
w("Minor findings: M-1 (every craft under the vehicle rule; stolen craft to Gates 40, 92), M-2 (the blood-tax is the Welcher penalty), M-3 (J10 recurs; owner), M-4 (OQ-115 and GEO-19; which island is which), M-5 (the Canoe Shredder), M-6 (the workbook's island fronts and upkeep; one rounding for text and workbook), M-7 (F's payout marks), M-8 (a street-night champion's car goes to a dealer), M-9 (mixed cash is dirty), M-10 and M-12 (J8), M-11 (store-new watches and chains clean only) and M-13 (lot count) are fixed. Optional points taken: O-1 (a plot taken by force holds no front), O-2 (appraisals), O-3 (below, in D).")
w("")
w("### How attempt 2's findings were fixed (version 3)")
w("")
w("| Finding | Fix |")
w("| --- | --- |")
for r in [("R-1: The Gavel and resale still farmed money; no-cash prizes could be sold","A store-new piece fetches at most 70% anywhere (I1); The Gavel takes only earned lots, with one themed sale per theme per in-game month, 5 lots a player, a $50M whale budget and an expected hammer of 100% of appraisal; no-cash prizes can never be sold (I14); one car rule, with a named champion's car sold only at The Gavel; SB-040's full set lifts a piece to 70% and no higher, forged papers are spotted (I1a); heist provenance dropped; self-bets priced per bettor, net win capped at 1 times the buy-in, void against your own crew (I12). D did not change in version 3; version 4 states the resale floor (A16, in the Mogul's Stage 1 mix) as I1's one bounded exception, so A16 stands"),
          ("R-2: dirty cash became clean outside the fronts","Money keeps its colour (B, I8): goods, claims and bets pay in the colour of the cash that bought them; dealers pay a car's colour; The Gavel refuses dirty goods; cage bets pay the stake's colour; hull claims pay the insured thing's colour and the wreck goes to the underwriter (I10); deeds taken by force sell only to BlackStone at 50%, dirty; the Big Store take pays dirty. B's Stage 1 and D restated (version 4 completes this: spend keeps its colour, and D is rerun)")]:
    w("| "+" | ".join(r)+" |")
w("")
w("Minor findings: M-1 (E rank at the start; the laundry opens after the first hour), M-2 (planes not covered; I10 off MI-105), M-3 (Fix lines for MI-113, MI-116, MI-131), M-4 (B's clean list; the Big Store set-up takes any cash), M-5 (High roller), M-6 (gate pointers), M-7 (I12 cited; I headings), M-8 (the Clean Money Road), M-9 (raid loot and tribute are dirty), M-10 (A05), M-11 (J10 and MI-175), M-12 (Presence under SB-033 and I6), M-13 (an NPC champion's crew invades once), M-14 (pending renames marked †), M-15 (the GDD figures added to F), M-16 (H) and M-18 (the islands' fronts) are fixed. M-17 (DOC-04 19.4 rows) goes to the ledger. Optional points taken: O-3 (cheapest route first) and O-4 (fronts not simulated, stated).")
w("")
w("Small findings fixed early in version 2: M-1, M-2 (J7), M-3, M-4 (J8), M-5, M-6, M-7 (G built from F), M-8, M-9, M-10 (D's per-activity table), M-11 (formulas and inputs), M-12, M-13, M-14 and M-15. Optional points taken: Citizen Strike's Stage 1 rate lowered; the islands' contents stated.")
w("")
w("### Pass")
w("")
w("Gate 4 passed at attempt 4 (fresh critic, 7 December 2026): 0 required, 15 minor, logged as XF-323 to XF-337 (`../reviews/gate-04/findings_a4.md`). The arithmetic was reproduced independently to the step; no route turns dirty cash clean outside the laundering routes, and no buy-and-sell loop profits on the model's numbers.")
open('/mnt/project-files/era2-sandbox/gates/gate-04_economy_model.md','w').write("\n".join(L)+"\n")

# ---- Workbook
wb=openpyxl.Workbook(); ws=wb.active; ws.title="README"
for r in [["Gate 4: The Era 2 economy model (version 4)"],["Every number is a tuning placeholder (program R-10). This workbook and gate-04_economy_model.md are written from one data file (working/gate-04-model/)."],["Styles and Upkeep compute by formula from Activities and Inputs. Hours and Milestones are the simulation's results (data.py, simulate)."]]: ws.append(r)
def sheet(name,head,rows):
    s=wb.create_sheet(name); s.append(head)
    for c in s[1]: c.font=Font(bold=True)
    for r in rows: s.append(list(r))
    return s
inp=sheet("Inputs",["Input","Value","Note"],[("Start dirty cash",START_DIRTY,"J3"),("Start clean cash",START_CLEAN,"J3"),("Step (hours)",DT,"")]+
    [(f"Stage {c} lower bound",lo,n) for c,n,_,lo,_ in STAGES]+[(f"Wage, {k}",v,"per in-game day") for k,v in WAGE.items()]+[("Bandwidth slot",SLOT,"per in-game day"),("Upkeep, the bluff island (L6)",400*K,"per hour, G"),("Upkeep, the Strip island and the Unlisted Isle (L7, L8)",1*M,"per hour, G"),("Alibi laundry capacity",ALIBI_LAUNDRY[0],"per in-game day"),("Alibi laundry cut",ALIBI_LAUNDRY[1],"")])
wrow={k:i+2 for i,k in enumerate(["Start dirty cash","Start clean cash","Step (hours)"]+[f"Stage {c} lower bound" for c in SC]+[f"Wage, {k}" for k in WAGE]+["Bandwidth slot"])}
sheet("Prices",["#","Source","Item","Low","High","Unit","Cash","Status"],[(f"F{i:03d}",src,item,lo if lo!="" else None,hi if hi!="" else None,unit,CASH.get(c,c),st) for i,(src,item,lo,hi,unit,c,st) in enumerate(P,1)])
act=sheet("Activities",["ID","Activity","Source","Cash"]+SC,[(a[0],a[1],a[2],pays(a[3]))+tuple(a[4]) for a in ACTS])
arow={a[0]:i+2 for i,a in enumerate(ACTS)}
sty=wb.create_sheet("Styles"); sty.append(["Style","Stage"]+[a[0] for a in ACTS]+["Gross per hour (formula)","Dirty per hour (formula)"])
for c in sty[1]: c.font=Font(bold=True)
for sname,(desc,mix) in STYLES.items():
    for st in SC:
        col=get_column_letter(5+SC.index(st))
        weights=[mix[st].get(a[0],0) for a in ACTS]
        r=sty.max_row+1
        sty.append([sname,st]+weights)
        terms=[f"{get_column_letter(3+i)}{r}*Activities!{col}{arow[a[0]]}" for i,a in enumerate(ACTS) if mix[st].get(a[0],0)]
        dterms=[f"{get_column_letter(3+i)}{r}*Activities!{col}{arow[a[0]]}" for i,a in enumerate(ACTS) if mix[st].get(a[0],0) and cash_at(a[0],st)=="D"]
        sty.cell(r,3+len(ACTS),"="+"+".join(terms)); sty.cell(r,4+len(ACTS),"="+("+".join(dterms) if dterms else "0"))
up=wb.create_sheet("Upkeep"); up.append(["Holding","Price","Cash","Grunts","Soldiers","Specialists","Slots","Fixed","Upkeep per hour (formula)"])
for c in up[1]: c.font=Font(bold=True)
for x in HOLDINGS:
    r=up.max_row+1; s5=x[5]
    up.append([x[0]+": "+x[1],x[2],x[3],s5.get("grunt",0),s5.get("soldier",0),s5.get("specialist",0),x[6],x[7]])
    up.cell(r,9,f"=D{r}*Inputs!B{wrow['Wage, grunt']}+E{r}*Inputs!B{wrow['Wage, soldier']}+F{r}*Inputs!B{wrow['Wage, specialist']}+G{r}*Inputs!B{wrow['Bandwidth slot']}+H{r}")
sheet("Laundering",["Route","Fronts","Capacity per front per in-game day","Cut"],[("Alibi laundry (C.12, D rank)",1,ALIBI_LAUNDRY[0],ALIBI_LAUNDRY[1])]+[(HD[hid][1],len(HD[hid][8]),HD[hid][8][0][0],HD[hid][8][0][1]) for hid in ["H2","H3","H4","H5"]]+[(r[1],ISLAND_FRONTS[r[0]][0],ISLAND_FRONTS[r[0]][1],ISLAND_FRONTS[r[0]][2]) for r in PLOTS if r[0] in ISLAND_FRONTS]+[("Street label (SB-044)",1,500*K,.12)])
sheet("Milestones",["Holding","Price"]+list(STYLES),[(hid,HD[hid][2])+tuple(round(SIM[s][hid],2) if hid in SIM[s] else None for s in STYLES) for hid in MILESTONES])
sheet("Hours",["Purchase","Price","Cash"]+[f"{s} (save all)" for s in STYLES]+[f"{s} (save half)" for s in STYLES],
      [(n,p,c)+tuple(None if HRS[(s,n)][0] is None else round(HRS[(s,n)][0],2) for s in STYLES)+tuple(None if HRS[(s,n)][1] is None else round(HRS[(s,n)][1],2) for s in STYLES) for n,p,c in BIG])
sheet("Ladders",["Ladder","Rung","Item","Low","High","NPC price"],[("Plot",r[0],r[1],r[3],r[4],None) for r in PLOTS]+[("Sculpt",r[0],r[1],r[2],r[3],None) for r in SCULPT]+[("Sponsor",r[0],r[1],r[2],r[2],r[3]) for r in SPONSOR])
sheet("Resale",["Family","Rule","Pays"],RS)
sheet("Sinks",["Sink","Pays back"],SINKS)
sheet("AntiFarming",["Rule","Text"],AF)
wb.save('/mnt/project-files/era2-sandbox/gates/gate-04_economy_model.xlsx')
print("ok",len(P))
