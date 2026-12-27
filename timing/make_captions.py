"""step 3: splits the words into captions"""
import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/data")
import json,re
W=json.load(open('words_final.json'))
def rng(p,q,near):
    T=[w for w in W if abs(w[1]-near)<6];x=next(w for w in T if w[0].startswith(p));y=next(w for w in T if w[0].startswith(q) and w[1]>=x[1]);return x[1]-.02,y[2]
H=[rng('Bro','sense',76),rng('Wait,','life',219),rng('True','True',241),rng('Wait','Tibetan',336),rng('I','script',350.5),rng('Physics','right?',390),rng('Are','now?',560),rng('There','stand',615)];print([(round(a,1),round(b,1)) for a,b in H])
who=lambda t:'h' if any(a<=t<b for a,b in H) else 'n'
W=[w for w in W if w[0]]
# 1) sentences / pauses, 2) inside each, balanced lines that never strand "the", "to", a first name or a single word
SMALL=set("a an the to in of at on for and or but with by from as his her their its my your he she it they we i you that this is was were be been are had has have so if when while into onto up like just what who how than then because lap round turn".split())
runs=[];cur=[]
for w in W:
    if cur and (who(w[1])!=who(cur[0][1]) or w[1]-cur[-1][2]>.7 or re.search(r'[.?!]$',cur[-1][0])):runs.append(cur);cur=[]
    cur.append(w)
runs.append(cur)
def L(a):return len(' '.join(q[0] for q in a))
def split(r):
    n=len(r);INF=1e9;best=[INF]*(n+1);prev=[0]*(n+1);best[0]=0
    for j in range(1,n+1):
        for i in range(max(0,j-11),j):
            l=L(r[i:j])
            if l>42 and j-i>1:continue
            c=((30-l)/9)**2 if l<30 else ((l-30)/9)**2
            if j<n:
                a,b=r[j-1][0],r[j][0];end=a[-1] in ',;:'
                if end:c-=2.2
                elif a.lower().strip('.,?!') in SMALL:c+=6
                if not end and a[:1].isupper() and b[:1].isupper():c+=7
                if re.match(r'^[\d.,%]+$',a) or re.match(r'^\d',b) and not end:c+=3
                if r[j][1]-r[j-1][1]<.2:c+=1.5
            if j-i==1 and n>1:c+=6
            if best[i]+c<best[j]:best[j]=best[i]+c;prev[j]=i
    o=[];j=n
    while j:o.append(r[prev[j]:j]);j=prev[j]
    return o[::-1]
C=[c for r in runs for c in split(r)]
out=[];A=[c[0][1] for c in C]
for i in range(1,len(C)):   # the last word of a line stays up at least a quarter second
    A[i]=max(A[i],min(C[i-1][-1][1]+.27,C[i][0][1]+.24))
for i,c in enumerate(C):
    n=A[i+1] if i+1<len(C) else 1e9;out.append(dict(a=A[i],b=min(c[-1][2]+.55,n-.06),who=who(c[0][1]),w=[[q[0],q[1]] for q in c]))
json.dump(out,open('captions.json','w'))
with open('script_timed.txt','w') as f:
    for c in out:f.write(('[HECKLER] ' if c['who']=='h' else '')+' '.join(f"{q[0]}@{q[1]:.2f}" for q in c['w'])+'\n')
print(len(out),'shortest last-word hold',min(c['b']-c['w'][-1][1] for c in out),'one-word lines',[c['w'][0][0] for c in out if len(c['w'])==1])
