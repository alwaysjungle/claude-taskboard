"""Gate 87: builds the full 300-rival file, tools/data/rivals.csv.
Run: python3 -I rival_roster.py      (writes the file and prints the checks)
Named rivals come from Gates 77 to 86; members are generated from each faction's
name pool and car pool (Gate 76.4) with a fixed seed, so the file is stable."""
import csv, os, random, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import rivals
from ceilings import ceiling, cls
random.seed(87)
CARS = {r["id"]: r for r in rivals.R}
POOLS = rivals.pools()

# faction key (rivals.F) -> (group, counts by tier from Gate 76.2)
ALLOC = {
 "Castellano": ("house", {3: 5, 4: 7, 5: 6}), "Volkov": ("house", {3: 5, 4: 7, 5: 6}),
 "Red Lotus": ("house", {3: 5, 4: 7, 5: 6}), "Kuro-Kai": ("house", {3: 8, 4: 11, 5: 9}),
 "Sovereign": ("house", {3: 6, 4: 7, 5: 7}), "Eclipse": ("house", {3: 1, 4: 6, 5: 11}),
 "G-Mafia": ("wild", {3: 5, 4: 9}), "Deadstock": ("wild", {3: 5, 4: 7}),
 "Chosen Ones": ("mid", {3: 2, 4: 2}), "Lab Coat": ("mid", {3: 2, 4: 2}), "Black Cats": ("mid", {3: 2, 4: 2}),
 "Men In Suits": ("mid", {3: 1, 4: 2}), "Chrononauts": ("mid", {3: 2, 4: 1}), "White Hoods": ("mid", {3: 2, 4: 1}),
 "Cave Emirate": ("mid", {3: 1, 4: 2}),
 "2F2F": ("highway", {1: 6, 2: 6, 3: 4}), "Blown-V8": ("highway", {1: 5, 2: 6, 3: 3}),
 "Drift Kings": ("highway", {1: 4, 2: 6, 3: 4}), "Baja": ("highway", {1: 5, 2: 6, 3: 1}),
 "Purse-Head": ("circus", {1: 5, 2: 3}), "Las Toxicas": ("circus", {1: 5, 2: 3}), "Rugpull": ("circus", {2: 6}),
 "Alpha Swole": ("circus", {1: 3, 2: 3}), "Iron Hogs": ("circus", {1: 4, 2: 2}), "Trailer Park": ("circus", {1: 4, 2: 2}),
 "Iron Cradle": ("circus", {1: 4, 2: 2}), "Copper Tweak": ("circus", {1: 3, 2: 1}), "LARPers": ("circus", {1: 2, 2: 2}),
}
# named rivals: (faction, tier, rank, name, car, team)  rank: boss/leader/lieutenant/member
NAMED = [
 ("Castellano", 5, "boss", "Enzo Ruggiero", "C-252", ""), ("Castellano", 4, "lieutenant", "Carmine Lo Duca", "C-245", ""),
 ("Volkov", 5, "boss", "Arkady Belov", "C-272", ""), ("Volkov", 4, "lieutenant", "Zoya Markelova", "C-277", ""),
 ("Volkov", 3, "member", "Grigori Pasternak", "C-460", ""),
 ("Red Lotus", 5, "boss", 'Leung Ka-wai, "Fuse"', "C-459", ""), ("Red Lotus", 4, "lieutenant", "Chan Mei-ling", "C-115", ""),
 ("Red Lotus", 5, "member", "Ho Wing-sang", "C-008", ""),
 ("Kuro-Kai", 5, "boss", "Rentaro Ishida", "C-457", "Syndicate"), ("Kuro-Kai", 4, "lieutenant", "Kaede Fujimoto", "C-069", "Syndicate"),
 ("Kuro-Kai", 3, "leader", "Shin Okubo", "C-453", "Kirisame"), ("Kuro-Kai", 3, "member", "Goro Taniguchi", "C-390", "Kirisame"),
 ("Kuro-Kai", 4, "leader", "Jun Morikawa", "C-116", "Ishigaki"), ("Kuro-Kai", 4, "leader", "Rei Tamura", "C-089", "Nagare"),
 ("Kuro-Kai", 5, "leader", 'Masaru Kanzaki, "the Emperor"', "C-442", "Yamagami"),
 ("Sovereign", 5, "boss", 'Andre Whitlock, "Alderman"', "C-456", ""), ("Sovereign", 4, "lieutenant", "Tasha Merriweather", "C-166", ""),
 ("Sovereign", 3, "member", "Cornell Booker", "C-176", ""), ("Sovereign", 3, "member", "Lavelle Sims", "C-209", ""),
 ("Eclipse", 5, "boss", "Valentina Arce", "C-216", ""), ("Eclipse", 4, "lieutenant", "Rubén Saldaña", "C-408", ""),
 ("G-Mafia", 4, "leader", 'Salvatore Benedetti, "the Tailor"', "C-454", ""), ("G-Mafia", 4, "lieutenant", "Nico Ferrante", "C-249", ""),
 ("G-Mafia", 4, "member", "Luca Marchetti", "C-241", ""),
 ("Deadstock", 4, "leader", 'Jalen Pike, "Tags"', "C-425", ""), ("Deadstock", 4, "lieutenant", 'Imani Achebe-Quint, "Ice"', "C-487", ""),
 ("Chosen Ones", 4, "leader", "Sol Brenner", "C-183", ""), ("Lab Coat", 4, "leader", "Dr. Ingrid Vossberg", "C-236", ""),
 ("Black Cats", 4, "leader", 'Marcus Holloway, "Free"', "C-142", ""), ("Men In Suits", 4, "leader", "Agent Lyle Ransome", "C-182", ""),
 ("Men In Suits", 4, "member", "Agent Dunmore (shown as Agent ?)", "C-182", ""), ("Men In Suits", 3, "member", "Agent Faulk (shown as Agent ?)", "C-182", ""),
 ("Chrononauts", 4, "leader", "Captain Eckhart Lorenz", "C-422", ""), ("White Hoods", 4, "leader", "Boyd Tolliver", "C-361", ""),
 ("Cave Emirate", 4, "leader", "Commander Idris Qadir", "C-156", ""),
 ("2F2F", 3, "leader", 'Teo Casillas, "Primo"', "C-023", ""), ("2F2F", 3, "lieutenant", "Junie Bautista", "C-013", ""),
 ("Blown-V8", 3, "leader", 'Bobby Ray Kessler, "Blower"', "C-149", ""), ("Blown-V8", 3, "lieutenant", "Cass Driscoll", "C-188", ""),
 ("Drift Kings", 3, "leader", 'Hiro Watanuki, "Sideways"', "C-006", ""), ("Drift Kings", 3, "lieutenant", "Sayaka Mori", "C-027", ""),
 ("Baja", 3, "leader", "Colt Ybarra", "C-446", ""), ("Baja", 2, "lieutenant", "Dee Halloran", "C-367", ""),
 ("Purse-Head", 2, "leader", 'Darla Penhurst, "Carpool"', "C-372", ""), ("Purse-Head", 2, "lieutenant", "Joanne Treadwell", "C-083", ""),
 ("Las Toxicas", 2, "leader", 'Yesenia Valdivia, "La Reina"', "C-072", ""), ("Las Toxicas", 2, "lieutenant", "Marisol Ocampo", "C-040", ""),
 ("Rugpull", 2, "leader", 'Chadwick Pruitt, "Moonshot"', "C-294", ""), ("Rugpull", 2, "lieutenant", "Brandt Ellery", "C-180", ""),
 ("Alpha Swole", 2, "leader", 'Tanner Delaney, "Max Rep"', "C-238", ""), ("Alpha Swole", 2, "lieutenant", "Kyle Voss", "C-138", ""),
 ("Iron Hogs", 2, "leader", 'Dale Mulroney, "Grease Saint"', "C-178", ""), ("Iron Hogs", 2, "lieutenant", "Hank Burrell", "C-155", ""),
 ("Trailer Park", 2, "leader", "Earl Tibbs", "C-369", ""), ("Trailer Park", 2, "lieutenant", "Lurleen Tibbs", "C-368", ""),
 ("Iron Cradle", 2, "leader", 'Wendell Harker, "Torch"', "C-430", ""), ("Iron Cradle", 2, "lieutenant", "Mags Calloway", "C-121", ""),
 ("Copper Tweak", 2, "leader", "Skeet Lomax", "C-045", ""), ("LARPers", 2, "leader", 'Gary Pomeroy, "Sir Gareth of Route Nine"', "C-229", ""),
]
FREE = [  # Gate 85
 (1, "Dot Kowalczyk, \"Night Shift\"", "C-062", "Freeze"), (2, 'Hector Villanueva, "Clutch"', "C-159", "Last Stand"),
 (2, 'Priya Raman, "Tow"', "C-016", "Freeze"), (3, 'Tommy Fairweather, "Delivery"', "C-452", "Last Stand"),
 (3, "Ingrid Solberg", "C-455", "Freeze"), (3, 'Ray Delacroix, "Getaway"', "C-350", "Last Stand"),
 (4, "Lou Brannigan", "C-451", "Last Stand"), (4, 'Yuna Sato, "Kabuki"', "C-449", "Freeze"), (4, "Dieter Falk", "C-448", "Freeze"),
 (4, 'Ruby Okonkwo, "Pony"', "C-447", "Last Stand"), (5, 'Roz Kettering, "Sixpence"', "C-450", "Last Stand"),
 (5, "Nadia Haddad", "C-458", "Freeze"), (5, "Elias Strand", "C-443", "Last Stand"),
]
TOURISTS = [("Gary", "C-283"), ("Linda From Accounts", "C-296"), ("Doctor Steve", "C-288"),
            ("Jean-Claude Normal", "C-499"), ("Big Tony", "C-444"), ("Kevin Kevin", "C-445")]
# name pools (Gate 87.2): first names, surnames, nicknames per faction flavour
P = {
 "it": ("Angelo Bruno Dario Fabio Gino Marco Paolo Renzo Sergio Tullio Vito Aldo Franco Silvio Teresa Gianna Lucia Rosa".split(),
        "Amato Bellini Caruso DeLuca Esposito Gallo Greco Mancini Moretti Palumbo Rizzo Russo Santoro Vitale Zito Lombardi Conti Fiore".split()),
 "ru": ("Alexei Boris Dmitri Fyodor Ilya Kirill Leonid Maxim Oleg Pavel Roman Semyon Timur Vadim Yegor Irina Katya Lena Nadia".split(),
        "Antonov Bykov Chernov Dudin Fedorov Gromov Ivanov Kozlov Lebedev Morozov Orlov Popov Rybakov Sokolov Tarasov Volkov Zaitsev".split()),
 "cn": ("Ka-ming Chi-wai Wing-ho Siu-lung Kwok-keung Man-lok Tak-shing Yiu-fai Mei-yee Wai-ling Suk-fan Hoi-yan".split(),
        "Chan Cheung Fung Ho Kwan Lam Lau Leung Ng Tang Tse Wong Yip Yuen Kwok Mak".split()),
 "jp": ("Akira Daisuke Hayato Itsuki Kazuki Kenji Makoto Naoki Ryota Satoshi Takumi Yusuke Ayumi Chiharu Mika Natsuki Rin Yoko".split(),
        "Abe Endo Fukuda Hayashi Inoue Kato Kimura Kondo Matsuda Nakamura Ogawa Saito Sakamoto Shimizu Takeda Ueda Yamada Yoshida".split()),
 "us_b": ("Andre Calvin Darius Dwayne Jerome Lamar Marcus Reggie Terrence Tyrell Keisha Monique Shanice Tamika Ebony Jasmine".split(),
        "Banks Booker Coleman Dawson Freeman Gaines Hollis Jackson Moss Pryor Tate Underwood Washington Whitfield Rucker".split()),
 "lat": ("Alejandro Beto Carlos Diego Emilio Javier Luis Mateo Nacho Rafa Tomás Ximena Lupe Paloma Rocío Daniela Itzel".split(),
        "Alvarado Bustos Cardenas Duarte Escobedo Fuentes Garza Ibarra Lozano Medina Navarro Ochoa Quintero Rivas Salinas Treviño".split()),
 "us": ("Bobby Brent Chuck Cody Dale Darrell Duane Gus Hank Jody Rusty Wade Wyatt Brandi Crystal Darlene Krystal Tammy Wanda".split(),
        "Barlow Cobb Daggett Fenton Grady Haskell Kemp Lyle Mabry Nash Pickett Rhodes Sprague Toomey Varner Whitley Yancey".split()),
 "posh": ("Blake Chase Grant Hunter Pierce Preston Sterling Tucker Brooke Kendall Madison Paige Reese Sloane".split(),
        "Ashford Bancroft Carrington Davenport Ellsworth Fairbanks Huntington Kingsley Lancaster Prescott Whitmore".split()),
 "mix": ("Alex Dana Jordan Kai Morgan Nico Quinn Remy Sam Sasha Toni Jamie Kofi Ana Yara Omar Leila Bram Ines".split(),
        "Adeyemi Brandt Castillo Dubois Engel Farah Gill Haddad Ito Jansen Kovac Lindqvist Mbeki Novak Okafor Petrov Quist Reyes".split()),
}
FLAV = {"Castellano": "it", "Volkov": "ru", "Red Lotus": "cn", "Kuro-Kai": "jp", "Sovereign": "us_b", "Eclipse": "lat",
        "G-Mafia": "it", "Deadstock": "mix", "Chosen Ones": "mix", "Lab Coat": "mix", "Black Cats": "us_b", "Men In Suits": "us",
        "Chrononauts": "mix", "White Hoods": "us", "Cave Emirate": "mix", "2F2F": "lat", "Blown-V8": "us", "Drift Kings": "jp",
        "Baja": "lat", "Purse-Head": "us", "Las Toxicas": "lat", "Rugpull": "posh", "Alpha Swole": "posh", "Iron Hogs": "us",
        "Trailer Park": "us", "Iron Cradle": "us", "Copper Tweak": "us", "LARPers": "us"}
NICK = {"house": [], "wild": ["Cufflinks", "Velvet", "Sunday", "Laces", "Box Fresh", "Receipt"],
        "mid": ["Paperwork", "Sermon", "Specimen", "Overtime", "Overdue"],
        "highway": ["Nitro", "Spool", "Tailpipe", "Lugnut", "Dusty", "Sidestep", "Boost", "Kickdown", "Redline", "Shifter"],
        "circus": ["Coupon", "Snack Bag", "Bicep", "Hubcap", "Spork", "Mullet", "Bondo", "Copper", "Sir Loin", "Carpool Kid", "Gym Sock"]}
CRACK = {"house": ["Bluff", "Last Stand"], "wild": ["Bluff", "Last Stand", "Spite"], "mid": ["Freeze", "Bolt", "Spite"],
         "highway": ["Fold", "Bolt", "Spite"], "circus": ["Fold", "Ram", "Spite"]}
NERVE = {1: (700, 900), 2: (800, 1000), 3: (900, 1150), 4: (1000, 1300), 5: (1150, 1500)}
SKILL = {1: (2, 4), 2: (3, 5), 3: (4, 6), 4: (6, 8), 5: (7, 9)}
AGG = {"house": (3, 6), "wild": (4, 7), "mid": (4, 8), "highway": (5, 9), "circus": (5, 10), "free": (3, 8)}
WELCH = {"house": "0%", "wild": "2%", "mid": "5%", "highway": "5%", "circus": "15%", "free": "5%"}

used_names, used_cars = set(), collections.Counter()
def newname(fac):
    first, last = P[FLAV[fac]]
    for _ in range(500):
        n = f"{random.choice(first)} {random.choice(last)}"
        if n not in used_names and n.split()[-1] not in {x.split()[-1] for x in used_names if fac == "Kuro-Kai" and False}:
            used_names.add(n); return n
    raise SystemExit("name pool exhausted for " + fac)
def weather(car, tier, rank):
    if rank in ("boss", "leader", "lieutenant"): return "any (deed-safe)"
    if car["layout"] == "AWD": return "likes rain"
    if tier >= 4 and car["layout"] in ("FR", "MR", "RR") and int(car["hp"]) >= 500: return "refuses rain (semi-slicks)"
    if car["body"] in ("truck", "van", "kei_truck"): return "likes rain"
    return "any"
def plate(name):
    w = name.replace('"', "").replace(",", "").split()
    s = (w[-1] if len(w) > 1 else w[0]).upper()[:7]
    return s + str(random.randint(1, 99)) if len(s) < 5 else s
rows = []
def add(fac, group, tier, rank, name, cid, team="", crack=None, nerve=None, skill=None):
    car = CARS[cid]; used_cars[cid] += 1
    lo, hi = NERVE[tier] if tier in NERVE else (0, 0)
    if nerve is None:
        nerve = random.randrange(lo, hi + 1, 10)
        if rank == "boss": nerve = random.randrange(1400, 1601, 10)
        elif rank == "leader": nerve = min(hi + 100, nerve + 150)
    if skill is None:
        a, b = SKILL[tier]; skill = 9 if rank == "boss" else (b if rank == "leader" else random.randint(a, b))
    ag = random.randint(*AGG[group])
    if group == "house" and crack is None: crack = random.choice(CRACK[group])
    if fac == "Kuro-Kai" and team not in ("Syndicate", "") and crack in (None, "Bluff", "Last Stand"):
        crack = random.choice(["Ghost", "Bluff"])
    crack = crack or random.choice(CRACK.get(group, ["Freeze", "Last Stand"]))
    rows.append(dict(rid=f"R-{len(rows)+1:03d}", faction=fac, team=team, group=group, tier=tier, rank=rank, name=name, car=cid,
        model=car["model"], stock_class=car["class"], ceiling_class=cls(ceiling(car)), nerve=nerve, skill=skill,
        traffic=round(random.uniform(0.5, 1.6), 1), draft=round(random.uniform(0.6, 1.6), 1), lead=round(random.uniform(0.6, 1.5), 1),
        contact=round(random.uniform(0.5, 1.8), 1), aggression=ag, crack=crack, weather=weather(car, tier, rank),
        sacred="", welch={"Rugpull": "40%", "Men In Suits": "0%"}.get(fac, WELCH[group]), plate=plate(name)))
for f, t, rank, n, c, team in NAMED:
    used_names.add(n); add(f, ALLOC[f][0], t, rank, n, c, team)
KK_TEAMS = {3: ["Syndicate"] * 3 + ["Kirisame"] * 5, 4: ["Syndicate"] * 3 + ["Ishigaki"] * 4 + ["Nagare"] * 4, 5: ["Syndicate"] * 5 + ["Yamagami"] * 4}
for f, (group, counts) in ALLOC.items():
    for t, n in counts.items():
        have = [r for r in rows if r["faction"] == f and r["tier"] == t]
        need = n - len(have)
        if need < 0: raise SystemExit(f"too many named for {f} T{t}")
        teams = list(KK_TEAMS.get(t, [])) if f == "Kuro-Kai" else []
        for r in have:
            if r["team"] in teams: teams.remove(r["team"])
        pool = sorted([c for c in POOLS[f][t] if c["maker"] != "M-00"], key=lambda c: used_cars[c["id"]])
        for i in range(need):
            fresh = [c for c in pool if used_cars[c["id"]] == 0] or pool
            car = random.choice(fresh[:max(8, len(fresh))])
            nm = newname(f)
            if group in ("wild", "mid", "highway", "circus") and random.random() < 0.3 and NICK[group]:
                nm += f', "{NICK[group].pop(random.randrange(len(NICK[group])))}"'
            lieut = (t == max(counts)) and random.random() < 0.2
            add(f, group, t, "lieutenant" if lieut and f != "Men In Suits" else "member", nm, car["id"], teams.pop(0) if teams else "")
for t, n, c, cr in FREE:
    used_names.add(n); add("Freelance", "free", t, "freelancer", n, c, crack=cr)
for n, c in TOURISTS:
    add("Tourists", "free", 5, "tourist", n, c, crack="Fold (applause)", nerve=1700, skill=10)
rows[-1]["welch"] = rows[-2]["welch"] = "0%"
for r in rows[-6:]: r.update(group="tourist", welch="0%", weather="any", tier="secret")
add("Legend", "free", 5, "legend", "the Last Toll", "C-441", crack="Ghost", nerve=1800, skill=10)
rows[-1].update(group="legend", tier="Legend", welch="0%", weather="any", plate="(none)")
# sacred cars: 10 members at Tier 3 and up, never a leader, lieutenant, ace or freelancer (Gate 69.4, D-R245)
cand = [r for r in rows if r["rank"] == "member" and isinstance(r["tier"], int) and r["tier"] >= 3 and CARS[r["car"]]["maker"] != "M-00"]
for r in random.sample(cand, 10): r["sacred"] = "yes"
# licensed for sanctioned events (Gate 90.4)
LIC_F = {"Eclipse", "Men In Suits", "Lab Coat", "Deadstock"}
LIC_N = {"Ingrid Solberg", 'Yuna Sato, "Kabuki"', "Dieter Falk", "Nadia Haddad"}
for r in rows:
    r["licensed"] = "yes" if (r["faction"] in LIC_F or r["name"] in LIC_N or (r["faction"] == "Kuro-Kai" and r["team"] == "Syndicate")) else ""
out = os.path.join(HERE, "data", "rivals.csv")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
# checks
cnt = collections.Counter((r["faction"], r["tier"]) for r in rows)
bad = [(f, t, cnt[(f, t)], n) for f, (g, c) in ALLOC.items() for t, n in c.items() if cnt[(f, t)] != n]
fit_bad = [r["rid"] for r in rows if isinstance(r["tier"], int) and r["rank"] not in ("freelancer",) and r["faction"] in rivals.F
           and not rivals.fits(CARS[r["car"]], r["tier"])]
tiers = collections.Counter(r["tier"] for r in rows)
print("rivals:", len(rows), "| by tier:", dict(sorted(((str(k), v) for k, v in tiers.items()))))
print("allocation mismatches:", bad or "none")
print("named rides outside Gate 76's fit rule:", fit_bad or "none")
print("duplicate names:", [n for n, k in collections.Counter(r["name"] for r in rows).items() if k > 1])
print("sacred:", sum(r["sacred"] == "yes" for r in rows), "| weather-locked:", sum(r["weather"].startswith("refuses") for r in rows),
      "| likes rain:", sum(r["weather"] == "likes rain" for r in rows))
print("cars used more than once:", {k: v for k, v in used_cars.items() if v > 1})
