"""step 2: fixes the words the transcription got wrong"""
import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/data")
import json,re
W=json.load(open('words_final_raw.json'))
def fix(seq,new,near=None):
    """replace a run of words (by text) with new words, times shared out"""
    q=seq.split()
    for i in range(len(W)-len(q)+1):
        if [w[0] for w in W[i:i+len(q)]]==q and (near is None or abs(W[i][1]-near)<5):
            n=new.split();ts=[w[1] for w in W[i:i+len(q)]];e=W[i+len(q)-1][2]
            if len(n)==len(q):R=[[a,w[1],w[2]] for a,w in zip(n,W[i:i+len(q)])]
            elif len(n)<len(q):R=[[n[k],ts[k],(ts[k+1] if k+1<len(n) else e)] for k in range(len(n))]
            else:
                a=ts[0];tot=sum(len(x)+1 for x in n);R=[];c=0
                for x in n:R.append([x,a+(e-a)*c/tot,a+(e-a)*(c+len(x)+1)/tot]);c+=len(x)+1
            W[i:i+len(q)]=R;return
    print('MISS',seq)
def m(a,b,near=None):fix(a,b,near)
for a,b in [('Vassar finally','Vasseur finally'),('run -rupt finishes','runner-up finishes'),('Vunya','Vigna'),('John Elkin had','John Elkann had'),('John Elkin lost','John Elkann lost'),('drags. Just','tracks. Just'),('multi -million dollar','multi-million dollar'),('three -month','three-month'),('It didn\'t matter.',"Didn't matter."),('from Mercedes.','for Mercedes.'),('Jetta.','Jeddah.'),('favorite','favourite'),('realized','realised'),('millimeter','millimetre'),('Rumor','Rumour'),('Round 3 in','Round three in'),('drivers, 3 teams, 1 sprint','drivers, three teams, one sprint'),('Ferrari look.','Ferrari luck.'),('Bairman,','Bearman,'),('Zuzuka,','Suzuka,'),('25 -year -old','25-year-old'),('Behrman','Bearman'),('How?','Wait, how?'),('Cube Ranch','Q Branch'),('5G','5G'),('the panic','the paddock'),('Lab 18','Lap 18'),('Fox this','Box this'),('hearts.','hards.'),('the great on','the grid on'),('Tofosi,','Tifosi,'),('Matt Black helmet,','Matte black helmet,'),('Toto Wolf','Toto Wolff'),('Kimi Anseneli refused','Kimi Antonelli refused'),('Kimi Anseneli just','Kimi Antonelli just'),('outbaked','outbraked'),('bended at','binned it at'),('1 .9 second','1.9 second'),('on lawnmower.','on a lawnmower.'),('Q -Ranch','Q Branch'),('Kimmy','Kimi'),('1 .5 seconds','1.5 seconds'),('final quarter,','final corner,'),('0 .001 %','0.001%'),('0 .042 seconds','0.042 seconds'),('John Elkin was','John Elkann was'),('post -race','post-race'),('Denny.','Denis.'),('Patek','Paddock'),('Anthonylli,','Antonelli,'),('Vassar in','Vasseur in'),('gauge. Sky','gauge. Sky'),('No where','Nowhere'),('B? Box','B? Box')]:m(a,b)
i=next(i for i,w in enumerate(W) if w[0]=='hacked')
assert W[i+2][0]=='track'
W[i+1:i+6]=[['the',404.84,404.95],['track',404.95,405.2],['PA',405.2,405.45],['system',405.45,405.8],['and',405.8,405.95],['blasted',405.95,406.35],['Something',406.35,406.68],['in',406.68,406.78],['the',406.78,406.84],['Way',406.84,406.98]]
for w in W:
    if w[0].lower().startswith('tire') and w[1]>0:w[0]=w[0].replace('tire','tyre')
    if w[0]=='curb,':w[0]='kerb,'
    if w[0]=='fiber':w[0]='fibre'
    if w[0]=='license.':w[0]='licence.'
W=[[a,float(b),float(c)] for a,b,c in W]
json.dump(W,open('words_final.json','w'))
