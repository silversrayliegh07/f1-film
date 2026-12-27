#!/usr/bin/env python3
"""Fictional parody 2027 F1 season. Generates season.json.
Step 1: exact DP over the title trio (PAT/VER/ANT) finishing positions, constrained by the script.
Step 2: fill the other 19 cars with a seeded strength model.
Checking is done by season_check.py, which only reads the JSON."""
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/data/"
import json, random, itertools, sys
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 170
rng = random.Random(SEED)
GP = [0,25,18,15,12,10,8,6,4,2,1]+[0]*20
SP = [0,8,7,6,5,4,3,2,1]+[0]*20

# (round, name, country, circuit, race day, sprint) - real 2027 calendar
CAL = [
(1,"Bahrain Grand Prix","Bahrain","Sakhir","2027-03-14",1),
(2,"Saudi Arabian Grand Prix","Saudi Arabia","Jeddah","2027-03-21",0),
(3,"Australian Grand Prix","Australia","Melbourne","2027-04-04",1),
(4,"Japanese Grand Prix","Japan","Suzuka","2027-04-11",1),
(5,"Chinese Grand Prix","China","Shanghai","2027-04-18",0),
(6,"Miami Grand Prix","United States","Miami","2027-05-02",0),
(7,"Canadian Grand Prix","Canada","Montreal","2027-05-23",1),
(8,"Monaco Grand Prix","Monaco","Monte Carlo","2027-06-06",1),
(9,"Portuguese Grand Prix","Portugal","Portimao","2027-06-20",0),
(10,"British Grand Prix","Great Britain","Silverstone","2027-07-04",1),
(11,"Austrian Grand Prix","Austria","Red Bull Ring","2027-07-11",0),
(12,"Belgian Grand Prix","Belgium","Spa-Francorchamps","2027-07-25",0),
(13,"Hungarian Grand Prix","Hungary","Hungaroring","2027-08-01",0),
(14,"Italian Grand Prix","Italy","Monza","2027-09-05",1),
(15,"Spanish Grand Prix","Spain","Madring, Madrid","2027-09-12",0),
(16,"Azerbaijan Grand Prix","Azerbaijan","Baku","2027-09-26",0),
(17,"Turkish Grand Prix","Turkey","Istanbul Park","2027-10-03",0),
(18,"Singapore Grand Prix","Singapore","Marina Bay","2027-10-10",0),
(19,"United States Grand Prix","United States","Austin","2027-10-24",0),
(20,"Mexico City Grand Prix","Mexico","Mexico City","2027-10-31",0),
(21,"Sao Paulo Grand Prix","Brazil","Interlagos","2027-11-07",1),
(22,"Las Vegas Grand Prix","United States","Las Vegas","2027-11-20",0),
(23,"Qatar Grand Prix","Qatar","Lusail","2027-12-05",1),
(24,"Abu Dhabi Grand Prix","United Arab Emirates","Yas Marina","2027-12-12",1)]

DR = {
"HAM":("Lewis Hamilton",44,"Ferrari",88),"LEC":("Charles Leclerc",16,"Ferrari",89),
"PAT":("Robert Pattinson",16,"Ferrari",99),
"VER":("Max Verstappen",3,"Red Bull",99),"HAD":("Isack Hadjar",6,"Red Bull",80),
"ANT":("Kimi Antonelli",12,"Mercedes",99),"RUS":("George Russell",63,"Mercedes",89),
"NOR":("Lando Norris",4,"McLaren",88),"PIA":("Oscar Piastri",81,"McLaren",87),
"LAW":("Liam Lawson",30,"Racing Bulls",66),"LIN":("Arvid Lindblad",41,"Racing Bulls",64),
"GAS":("Pierre Gasly",10,"Alpine",67),"COL":("Franco Colapinto",43,"Alpine",62),
"SAI":("Carlos Sainz",55,"Williams",66),"ALB":("Alex Albon",23,"Williams",64),
"BEA":("Ollie Bearman",87,"Haas",67),"CAM":("Rafael Camara",50,"Haas",58),
"HUL":("Nico Hulkenberg",27,"Audi",63),"BOR":("Gabriel Bortoleto",5,"Audi",64),
"ALO":("Fernando Alonso",14,"Aston Martin",61),"STR":("Lance Stroll",18,"Aston Martin",52),
"PER":("Sergio Perez",11,"Cadillac",54),"BOT":("Valtteri Bottas",77,"Cadillac",54)}
COLOR = {"Ferrari":"#E5262B","Red Bull":"#2B4C9B","Mercedes":"#1FC7B6","McLaren":"#F58A1F",
"Racing Bulls":"#7C8CF0","Alpine":"#F06BB4","Williams":"#3FA0F5","Haas":"#B9BEC6",
"Audi":"#8E2F3C","Aston Martin":"#1F7A5A","Cadillac":"#D9B45B"}

# ---- trio options: tuples (PAT,VER,ANT) positions; 0 = not driving, 99 = DNF ----
R = range
def combos(p, v, a):
    out = []
    for c in itertools.product(p, v, a):
        real = [x for x in c if 0 < x < 99]
        if len(set(real)) == len(real): out.append(c)
    return out
T = [2,3,4,5]
gp = {1:([0],[2,3,4],[1]), 2:([0],[1],[2,3,4]), 3:([0],[2,3,4],[2,3,4]), 4:([3],[1,2],[1,2]),
5:([1],[2,3,4],[2,3,4]), 6:([2],[1,3,4],[1,3,4]), 7:([1],T,T), 8:([1],T,T),
9:([2,3,4],[1,2,3,4,5],[1,2,3,4,5]), 10:([2],[3,4,5],[3,4,5]), 11:([1],[2],T), 12:([1],T,T),
13:([2,3,4],T,T), 14:([1],T,T), 15:([2,3,4],[1],T), 16:([1],[2,3,4],[99]), 17:([1],T,T), 18:([1],T,T),
19:([2,3,4],[1],T), 20:([2,3,4],T,[1]), 21:([2,3,4],[1],T), 22:([1],[3],[2,4]), 23:([2,3,4],[2,3,4],[1])}
sp = {1:([0],[2,3,4],[1]), 3:([0],[1,2,3],[1,2,3]), 4:([4],[1,2,3],[1,2,3]), 7:([1],T,T), 8:([1],T,T),
10:([2,3],[1,2,3,4],[1,2,3,4]), 14:([1],T,T), 21:([2,3,4],[1],T), 23:([2,3,4],[2,3,4],[1])}
NEED_TRIO_WIN = {6, 9}            # someone in the trio wins these; R13 goes to NOR
SP_NEED_WIN = {3, 4, 10}
stages = []
for r in R(1,24):
    if r in sp:
        o = [c for c in combos(*sp[r]) if r not in SP_NEED_WIN or 1 in c]
        stages.append((r,"S",o))
    o = [c for c in combos(*gp[r]) if r not in NEED_TRIO_WIN or 1 in c]
    stages.append((r,"G",o))
def pts(c,k):
    t = GP if k=="G" else SP
    return tuple(0 if x in (0,99) else t[x] for x in c)
TARGET = (464,464,458)
n = len(stages)
lo = [(0,0,0)]*(n+1); hi = [(0,0,0)]*(n+1)
for i in R(n-1,-1,-1):
    ps = [pts(c,stages[i][1]) for c in stages[i][2]]
    lo[i] = tuple(lo[i+1][j]+min(p[j] for p in ps) for j in R(3))
    hi[i] = tuple(hi[i+1][j]+max(p[j] for p in ps) for j in R(3))
def ok(r,s):
    p,v,a = s; m = max(v,a)
    if r <= 16 and p >= m: return False
    if r == 10 and not (15 <= m-p <= 60): return False
    if 12 <= r <= 16 and v <= a: return False      # Max is the man being hunted ("stop the bleeding")
    if 17 <= r <= 20 and p <= m: return False
    if r == 21 and not (v == p+6 and a < p): return False
    if r == 22 and not (p == v+4 and a < v): return False
    if r == 23 and s != TARGET: return False
    return True
def cost(c,k):
    x = 0
    for q in c: x += {1:0,2:0,3:0,4:.5,5:1.4}.get(q,0)
    if sorted(q for q in c if q) == [1,2,3]: x += .7     # avoid endless lockouts
    return x*(1 if k=="G" else .4) + rng.random()*.5
layers = [{(0,0,0):(0,None,None)}]
for i,(r,k,o) in enumerate(stages):
    oc = [(c,pts(c,k),cost(c,k)) for c in o]
    nx = {}
    L,H = lo[i+1],hi[i+1]
    for s,(co,_,_) in layers[-1].items():
        for c,p,w in oc:
            t = (s[0]+p[0],s[1]+p[1],s[2]+p[2])
            if any(t[j]+L[j] > TARGET[j] or t[j]+H[j] < TARGET[j] for j in R(3)): continue
            if k=="G" and not ok(r,t): continue
            z = co+w
            if t not in nx or z < nx[t][0]: nx[t] = (z,s,c)
    layers.append(nx)
    if not nx: sys.exit(f"INFEASIBLE at round {r}{k}")
print("max DP layer", max(map(len,layers)))
s = TARGET; trio = {}
for i in R(n-1,-1,-1):
    _,prev,c = layers[i+1][s]
    trio[(stages[i][0],stages[i][1])] = c; s = prev
trio[(24,"S")] = (1,2,3); trio[(24,"G")] = (1,2,3)

# ---- everyone else ----
PIN = {(1,"G"):{"LEC":4,"HAM":5}, (2,"G"):{"HAM":6,"LEC":8}, (3,"G"):{"LEC":1}, (10,"G"):{"HAM":1},
       (13,"G"):{"NOR":1}, (24,"G"):{"HAM":4}}
NDNF = {2:1, 12:4, 16:3, 24:2, 8:3}
FORCED_DNF = {2:["ALB"], 16:["ANT"], 24:["ALB"]}
NO_DNF = {(2,"HAM"),(2,"LEC"),(3,"LEC")}
CAP = {"HAM":1, "RUS":2, "NOR":2, "ANT":1}   # season limit on retirements
dnfs = {d:0 for d in DR}
def fill(r,k):
    third = "LEC" if r <= 3 else "PAT"
    entrants = [d for d in DR if d not in ("LEC","PAT")]+[third]
    slots = {}
    for d,q in zip(("PAT","VER","ANT"),trio[(r,k)]):
        if 0 < q < 99: slots[q] = d
    for d,q in PIN.get((r,k),{}).items():
        assert q not in slots,(r,k,d,q); slots[q] = d
    out = list(FORCED_DNF.get(r,[])) if k=="G" else []
    rest = [d for d in entrants if d not in slots.values() and d not in out]
    if k=="G":
        want = NDNF.get(r, rng.choices([0,1,2,3],[.25,.35,.27,.13])[0])
        while len(out) < want:
            d = rng.choice(rest)
            if (r,d) in NO_DNF or dnfs[d] >= CAP.get(d,4): continue
            out.insert(0,d); rest.remove(d)
        for d in out: dnfs[d] += 1
    sig = 8 if k=="G" else 6
    rest.sort(key=lambda d:-(DR[d][3]+rng.gauss(0,sig)))
    order = []
    it = iter(rest)
    for q in R(1,23-len(out)):
        order.append(slots[q] if q in slots else next(it))
    return order+out, out

rounds = []; tot = {d:0 for d in DR}; fin = {d:[] for d in DR}
for r,name,country,circuit,date,isS in CAL:
    so = []
    if isS:
        so,_ = fill(r,"S")
        for q,d in enumerate(so,1): tot[d] += SP[q]
    go,dnf = fill(r,"G")
    for q,d in enumerate(go,1):
        if d in dnf: continue
        tot[d] += GP[q]; fin[d].append(q)
    rank = sorted(DR, key=lambda d:(-tot[d],)+tuple(-fin[d].count(q) for q in R(1,23))+(d,))
    con = {}
    for d in DR: con[DR[d][2]] = con.get(DR[d][2],0)+tot[d]
    con = dict(sorted(con.items(), key=lambda x:-x[1]))
    rounds.append(dict(round=r,name=name,country=country,circuit=circuit,date=date,sprint=bool(isS),
        sprintOrder=so,gpOrder=go,dnf=dnf,ptsAfter=dict(tot),posAfter=rank,constructorsAfter=con))
X = {4:{"qualifying":{"PAT":4}}, 7:{"pole":"PAT"}, 8:{"pole":"PAT"}, 12:{"winMarginSec":14.0}, 24:{"sprintMarginSec":0.1,"winMarginSec":0.042}}
for r,e in X.items(): rounds[r-1]["extra"] = e
g = rounds[17]; fin18 = [d for d in g["gpOrder"] if d not in g["dnf"]]
g["extra"] = {"lapped": fin18[-11:]}     # "lapped half the grid" = 11 of 22 cars
last = rounds[-1]
wins = {d:sum(x["gpOrder"][0]==d for x in rounds) for d in DR}
swins = {d:sum(x["sprint"] and x["sprintOrder"][0]==d for x in rounds) for d in DR}
out = dict(note="Fictional parody season. Real 2027 calendar and line-ups; every result is invented.",
    seed=SEED, pointsGP=GP[1:11], pointsSprint=SP[1:9],
    drivers=[dict(code=c,name=v[0],number=v[1],team=v[2],teamColorHex=COLOR[v[2]]) for c,v in DR.items()],
    rounds=rounds,
    final=dict(champion=last["posAfter"][0],constructorsChampion=next(iter(last["constructorsAfter"])),
        drivers=[dict(pos=i+1,code=d,points=tot[d],gpWins=wins[d],sprintWins=swins[d]) for i,d in enumerate(last["posAfter"])],
        constructors=[dict(pos=i+1,team=t,points=p) for i,(t,p) in enumerate(last["constructorsAfter"].items())]))
json.dump(out,open(D+"season.json","w"),indent=1)
for x in rounds:
    print(x["round"],x["circuit"],x["sprintOrder"][:5],x["gpOrder"][:6],"DNF",x["dnf"],[(d,x["ptsAfter"][d]) for d in x["posAfter"][:4]],list(x["constructorsAfter"].items())[:3])
print([(d["code"],d["points"],d["gpWins"]) for d in out["final"]["drivers"]]); print(out["final"]["constructors"])
