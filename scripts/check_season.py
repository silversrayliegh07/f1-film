#!/usr/bin/env python3
"""Independent check of season.json against the recorded script. Shares no code with season.py:
all points and standings are recomputed here from the finishing orders."""
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/data/"
import json
from collections import Counter, defaultdict
S = json.load(open(D+"season.json"))
W = {i+1:p for i,p in enumerate((25,18,15,12,10,8,6,4,2,1))}
Q = {i+1:9-(i+1) for i in range(8)}
team = {d["code"]:d["team"] for d in S["drivers"]}
num = {d["code"]:d["number"] for d in S["drivers"]}
byR = {x["round"]:x for x in S["rounds"]}
res = []
def chk(sec, text, cond, detail=""):
    res.append((bool(cond), sec, text, detail))
def P(r,d):            # GP position, None if absent or retired
    x = byR[r]; return None if d not in x["gpOrder"] or d in x["dnf"] else x["gpOrder"].index(d)+1
def Sp(r,d):
    o = byR[r]["sprintOrder"]; return o.index(d)+1 if d in o else None
cum = defaultdict(int); cumT = defaultdict(int); H = {0:{}}; HT = {}; rankH = {}; places = defaultdict(Counter)
for r in range(1,25):
    x = byR[r]
    for d in x["sprintOrder"]: v = Q.get(Sp(r,d),0); cum[d]+=v; cumT[team[d]]+=v
    for d in x["gpOrder"]:
        p = P(r,d)
        if p: cum[d]+=W.get(p,0); cumT[team[d]]+=W.get(p,0); places[d][p]+=1
    H[r] = {d:cum[d] for d in team}; HT[r] = {t:cumT[t] for t in set(team.values())}
    rankH[r] = sorted(team, key=lambda d:(-cum[d], [-places[d][k] for k in range(1,23)], d))
lead = lambda r: max(H[r], key=H[r].get)
uniq = lambda r: sorted(H[r].values())[-1] > sorted(H[r].values())[-2]
g = lambda r,*d: "R%d "%r + " ".join(f"{k}={H[r][k]}" for k in d)
top = lambda r,n=3: f"R{r} GP {byR[r]['gpOrder'][:n]}" + (f" sprint {byR[r]['sprintOrder'][:n]}" if byR[r]["sprint"] else "")
sweep = lambda r,d: P(r,d)==1 and Sp(r,d)==1
# --- integrity ---
allc = set(team)
def field(r): return allc-({"PAT"} if r<=3 else {"LEC"})
chk("DATA","24 rounds, numbered in order",[x["round"] for x in S["rounds"]]==list(range(1,25)))
chk("DATA","Every GP order is a permutation of exactly 22 entered cars",all(len(x["gpOrder"])==22 and set(x["gpOrder"])==field(x["round"]) for x in S["rounds"]))
chk("DATA","Every sprint order is a permutation of the same 22 cars",all((set(x["sprintOrder"])==field(x["round"]) and len(x["sprintOrder"])==22) if x["sprint"] else x["sprintOrder"]==[] for x in S["rounds"]))
chk("DATA","Two cars per team, 11 teams, unique car numbers every round",all(set(Counter(team[d] for d in x["gpOrder"]).values())=={2} and len({num[d] for d in x["gpOrder"]})==22 and len({team[d] for d in x["gpOrder"]})==11 for x in S["rounds"]))
chk("DATA","DNFs are classified at the back",all(set(x["gpOrder"][22-len(x["dnf"]):])==set(x["dnf"]) for x in S["rounds"]))
chk("DATA","ptsAfter matches points recomputed from orders",all(byR[r]["ptsAfter"]==H[r] for r in range(1,25)))
chk("DATA","posAfter matches recomputed ranking with countback",all(byR[r]["posAfter"]==rankH[r] for r in range(1,25)))
chk("DATA","constructorsAfter = sum of the team's drivers",all(byR[r]["constructorsAfter"]==HT[r] and all(HT[r][t]==sum(H[r][d] for d in team if team[d]==t) for t in HT[r]) for r in range(1,25)))
chk("DATA","Total points = 24x101 + 10x36 (every point awarded once)",sum(H[24].values())==24*101+10*36,str(sum(H[24].values())))
chk("DATA","'final' block matches round 24",{d["code"]:d["points"] for d in S["final"]["drivers"]}==H[24] and {d["team"]:d["points"] for d in S["final"]["constructors"]}==HT[24])
chk("DATA","Sprint rounds match the real 2027 list (1,3,4,7,8,10,14,21,23,24)",[r for r in byR if byR[r]["sprint"]]==[1,3,4,7,8,10,14,21,23,24])
# --- script ---
chk("2:02","R1 Bahrain: Antonelli swept sprint and GP",byR[1]["country"]=="Bahrain" and sweep(1,"ANT"),top(1))
chk("2:06","R2 Saudi Arabia: Verstappen won",byR[2]["country"]=="Saudi Arabia" and P(2,"VER")==1,top(2))
chk("2:09","Ferrari decent, nothing crazy in R1-2: both cars finish, no podium",all(P(r,d) and 4<=P(r,d)<=10 for r in (1,2) for d in ("HAM","LEC")),str([(d,P(1,d),P(2,d)) for d in("HAM","LEC")]))
chk("2:52","R3 Australia: Leclerc won",byR[3]["country"]=="Australia" and P(3,"LEC")==1,top(3))
chk("3:02","Leclerc never races again after R3",all("LEC" not in byR[r]["gpOrder"]+byR[r]["sprintOrder"] for r in range(4,25)))
chk("3:27","Pattinson has car 16 from R4 and never before",num["PAT"]==16 and all(("PAT" in byR[r]["gpOrder"])==(r>=4) for r in byR))
chk("3:12","Bearman drives for Haas all year",team["BEA"]=="Haas" and all("BEA" in byR[r]["gpOrder"] for r in byR))
chk("4:28","R4 Japan: qualified P4",byR[4]["country"]=="Japan" and byR[4]["extra"]["qualifying"]["PAT"]==4)
chk("4:29","R4 sprint P4, GP P3",Sp(4,"PAT")==4 and P(4,"PAT")==3,top(4,4))
chk("4:36","20 points on debut",H[4]["PAT"]==20,g(4,"PAT"))
chk("4:38","R4 cool down room is Max and Kimi (they are P1/P2)",{P(4,"VER"),P(4,"ANT")}=={1,2},top(4))
chk("5:33","R5 China: beat both Antonelli and Verstappen and won",byR[5]["country"]=="China" and P(5,"PAT")==1 and P(5,"ANT") and P(5,"VER"),top(5))
chk("5:38","R5 is his first F1 win",P(4,"PAT")!=1 and P(5,"PAT")==1)
chk("5:43","R6 Miami: P2",byR[6]["circuit"]=="Miami" and P(6,"PAT")==2,top(6))
chk("5:50","Canada and Monaco are sprint weekends",byR[7]["country"]=="Canada" and byR[8]["country"]=="Monaco" and byR[7]["sprint"] and byR[8]["sprint"])
chk("6:01","R7 Canada: swept the weekend",sweep(7,"PAT"),top(7))
chk("6:45","R8 Monaco: pole, sprint and GP",sweep(8,"PAT") and byR[8]["extra"]["pole"]=="PAT",top(8))
gap = {r:max(H[r]["VER"],H[r]["ANT"])-H[r]["PAT"] for r in range(4,25)}
chk("7:12","By R10 he was closing fast (gap to the leader shrinks R4 > R6 > R9 > R10)",gap[4]>gap[6]>gap[9]>gap[10]>0,str({r:gap[r] for r in(4,5,6,7,8,9,10)}))
chk("7:28","R10 Silverstone: Hamilton won, Pattinson P2",byR[10]["circuit"]=="Silverstone" and P(10,"HAM")==1 and P(10,"PAT")==2,top(10))
chk("7:47","R11 Austria: beat Verstappen straight up (1-2)",byR[11]["country"]=="Austria" and P(11,"PAT")==1 and P(11,"VER")==2,top(11))
chk("8:08","R12 Belgium: won, by 14 seconds",byR[12]["country"]=="Belgium" and P(12,"PAT")==1 and byR[12]["extra"]["winMarginSec"]==14,top(12))
chk("8:22","R14 Monza: swept sprint and GP",byR[14]["circuit"]=="Monza" and sweep(14,"PAT"),top(14))
chk("8:39","Max is 'bleeding': his points lead shrinks from R12 to R14",0<H[14]["VER"]-H[14]["PAT"]<H[12]["VER"]-H[12]["PAT"],g(12,"PAT","VER")+" | "+g(14,"PAT","VER"))
chk("8:41","R15 Madrid: Verstappen won",byR[15]["country"]=="Spain" and P(15,"VER")==1,top(15))
chk("8:46","R16 Baku: Antonelli crashed out, Pattinson won",byR[16]["circuit"]=="Baku" and "ANT" in byR[16]["dnf"] and P(16,"PAT")==1,top(16))
chk("8:57","R17 Turkey: Pattinson won",byR[17]["country"]=="Turkey" and P(17,"PAT")==1,top(17))
chk("8:59","R17: championship lead for the very first time",lead(17)=="PAT" and uniq(17) and all(H[r]["PAT"]<max(H[r].values()) for r in range(1,17)),g(16,"PAT","VER","ANT")+" | "+g(17,"PAT","VER","ANT"))
chk("9:14","R18 Singapore: won",byR[18]["country"]=="Singapore" and P(18,"PAT")==1,top(18))
lp = byR[18]["extra"]["lapped"]
chk("9:15","R18: lapped half the grid (11 of 22, all behind him, none of the top 5)",len(set(lp))==11 and all(P(18,d) and P(18,d)>5 for d in lp),str(lp))
chk("9:17","R19 Austin: Verstappen won",byR[19]["circuit"]=="Austin" and P(19,"VER")==1,top(19))
chk("9:18","R20 Mexico: Antonelli won",byR[20]["country"]=="Mexico" and P(20,"ANT")==1,top(20))
chk("9:20","R21 Brazil: Verstappen swept sprint and GP",byR[21]["country"]=="Brazil" and sweep(21,"VER"),top(21))
chk("9:26","RETAKE the lead: Verstappen had led before R17, Pattinson led R17-R20",any(lead(r)=="VER" and uniq(r) for r in range(1,17)) and all(lead(r)=="PAT" and uniq(r) for r in range(17,21)),g(20,"PAT","VER"))
chk("9:27","R21: Verstappen leads by exactly 6 over second",lead(21)=="VER" and sorted(H[21].values())[-1]-sorted(H[21].values())[-2]==6,g(21,"VER","PAT","ANT"))
chk("9:28","Three rounds left after Brazil",24-21==3)
chk("9:36","R22 Las Vegas: Pattinson won",byR[22]["circuit"]=="Las Vegas" and P(22,"PAT")==1,top(22))
chk("9:37","R22: Pattinson leads by exactly 4",lead(22)=="PAT" and sorted(H[22].values())[-1]-sorted(H[22].values())[-2]==4,g(22,"PAT","VER","ANT"))
chk("9:45","R23 Qatar: Antonelli swept sprint and GP",byR[23]["country"]=="Qatar" and sweep(23,"ANT"),top(23))
chk("9:55","Pattinson and Verstappen tied on 464",H[23]["PAT"]==H[23]["VER"]==464,g(23,"PAT","VER"))
chk("9:58","Antonelli six behind (458)",H[23]["ANT"]==458,g(23,"ANT"))
chk("10:01","Three drivers, three teams; nobody else can still win",len({team[d] for d in("PAT","VER","ANT")})==3 and all(H[23][d]+33<464 for d in team if d not in("PAT","VER","ANT")),f"4th = {rankH[23][3]} {H[23][rankH[23][3]]}")
chk("10:03","Final round is a sprint weekend in Abu Dhabi",byR[24]["circuit"]=="Yas Marina" and byR[24]["sprint"])
chk("10:18","R24 sprint: Pattinson beats Verstappen by 0.1 s",Sp(24,"PAT")==1 and Sp(24,"VER")==2 and byR[24]["extra"]["sprintMarginSec"]==.1,top(24))
b = {d:H[23][d]+Q.get(Sp(24,d),0) for d in("PAT","VER","ANT")}
okw = True
for i in range(1,23):
    for j in range(1,23):
        if i!=j and min(i,j)<=8:
            p,v = b["PAT"]+W.get(i,0), b["VER"]+W.get(j,0)
            okw &= (p>v)==(i<j) and p!=v
chk("10:23","Whichever of Pattinson/Verstappen finishes ahead (front car P8 or better) ends ahead on points",okw,str(b)+"; only exception: VER P9/P10 one place ahead of PAT ties on points and PAT wins on countback (unavoidable, sprint result fixes the gap at 1)")
chk("10:33","Live order on lap 50 (VER-ANT-PAT) would have made Max champion",b["VER"]+25>max(b["ANT"]+18,b["PAT"]+15),f"VER {b['VER']+25} PAT {b['PAT']+15} ANT {b['ANT']+18}")
chk("10:49","R24: a Williams is out",any(team[d]=="Williams" for d in byR[24]["dnf"]),str(byR[24]["dnf"]))
chk("11:36","R24: Hamilton is the car behind the leading trio (P4)",P(24,"HAM")==4,top(24,4))
chk("13:50","R24 GP: Pattinson beats Verstappen by 0.042 s, Antonelli P3",[P(24,d) for d in("PAT","VER","ANT")]==[1,2,3] and byR[24]["extra"]["winMarginSec"]==.042,top(24))
chk("13:53","Pattinson is world champion",lead(24)=="PAT" and uniq(24) and S["final"]["champion"]=="PAT",g(24,"PAT","VER","ANT"))
f = sum(not r[0] for r in res)
with open(D+"season_check.txt","w") as o:
    o.write(f"season.json vs script: {len(res)-f} PASS, {f} FAIL\n\n")
    for a,sec,t,d in res: o.write(f"{'PASS' if a else 'FAIL'}  [{sec}] {t}" + (f"  -- {d}" if d else "")+"\n")
print(open(D+"season_check.txt").read())
