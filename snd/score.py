"""original score: every section is written here note by note and fitted to an exact start and end time"""
import mido,random,subprocess,numpy as np,soundfile as sf,os
random.seed(16)
SF=os.environ.get('SOUNDFONT','/usr/share/sounds/sf2/FluidR3_GM.sf2')
D=50  # D3
CH={'Dm':(0,3,7),'Bb':(-4,0,3),'F':(3,7,10),'C':(-2,2,5),'Gm':(5,8,12),'A':(-5,-1,2),'Eb':(1,5,8),'Am':(-5,-2,2),'D':(0,4,7),'G':(5,9,12),'Bm':(-3,0,4),'Ab':(-6,-2,1)}
P1=['Dm','Dm','Bb','C'];P2=['Dm','Gm','Bb','A'];P3=['Dm','Eb','Dm','A'];HERO=['D','Bm','G','A'];EPIC=['Dm','Bb','F','C','Gm','Bb','A','A']
THEME=[(0,1.5,12),(1.5,.5,15),(2,2,19),(4,1.5,17),(5.5,.5,15),(6,2,14),(8,1.5,15),(9.5,.5,12),(10,2,10),(12,3,14)]  # Pattinson motif, D minor
class Sec:
    def __init__(s,a,b,bpm,prog,layers,fin='hit',lv=0.,fade=.25):s.a,s.b,s.prog,s.layers,s.fin,s.lv,s.fade=a,b,prog,layers,fin,lv,fade;n=max(1,round((b-a)*bpm/240));s.n=n;s.spb=(b-a)/(n*4);s.ev=[]
    def note(s,ch,beat,dur,p,v):
        t=beat*s.spb+random.uniform(-.006,.008);v=int(max(1,min(127,v+random.randint(-7,7))));s.ev+=[(max(0,t),0,mido.Message('note_on',channel=ch,note=int(p),velocity=v)),(max(0,t)+dur*s.spb*.97,1,mido.Message('note_off',channel=ch,note=int(p)))]
    def exp(s,ch,f):
        for i in range(int((s.b-s.a)*8)+1):x=i/((s.b-s.a)*8);s.ev.append((i/8,-1,mido.Message('control_change',channel=ch,control=11,value=int(max(1,min(127,f(x)*127))))))
    def build(s):
        pr={0:48,1:42,2:43,3:47,4:60,5:44,6:45,7:52,8:70,10:14,11:57,12:116,13:40}
        pan={0:50,1:78,2:84,3:64,4:44,5:40,6:52,7:64,8:80,10:72,11:88,12:64,13:36}
        for c,p in pr.items():s.ev+=[(0,-3,mido.Message('program_change',channel=c,program=p)),(0,-2,mido.Message('control_change',channel=c,control=10,value=pan[c])),(0,-2,mido.Message('control_change',channel=c,control=91,value=78))]
        L=s.layers;N=s.n
        for k in range(N):
            c=CH[s.prog[k%len(s.prog)]];r=D+c[0];x=k/max(1,N-1);b=k*4;grow=.62+.38*x
            if 'ost' in L: # spiccato cello + viola engine
                pat=[c[0],c[2],c[0]+12,c[2],c[1]+12,c[2],c[0]+12,c[2]]
                for i in range(16):ac=1.18 if i%4==0 else .86;s.note(1,b+i*.25,.17,D+pat[i%8],78*ac*grow);(i%2==0 or x>.45) and s.note(0,b+i*.25,.15,D+12+pat[(i+2)%8],62*ac*grow)
            if 'ost8' in L:
                pat=[c[0],c[0],c[2],c[0],c[1]+12,c[0],c[2],c[0]]
                for i in range(8):s.note(1,b+i*.5,.26,D+pat[i],74*(1.15 if i in(0,3,6) else .85)*grow)
            if 'bass' in L:s.note(2,b,1.8,r-12,86*grow);s.note(2,b+2,1.0,r-12,72*grow);s.note(2,b+3.5,.5,r-12,70*grow)
            if 'drone' in L:
                if k%2==0:s.note(2,b,8 if k+1<N else 4,D-12,70);s.note(1,b,8 if k+1<N else 4,D-5 if s.prog is P3 and 0 else D-12+7,46)
            if 'trem' in L:
                for q in(c[1]+24,c[2]+24):s.note(5,b,4,D+q,58)
                s.note(5,b,4,D+36+(1 if k%2 else 0),50)
            if 'climb' in L:
                for i in range(4):s.note(5,b+i,1,D+24+min(24,k*3+i),50+40*x)
            if 'timp' in L:
                s.note(3,b,1,r-12 if r-12>=38 else r,92*grow);s.note(3,b+2.5,.5,r-12 if r-12>=38 else r,64*grow);s.note(3,b+3,1,r-12 if r-12>=38 else r,78*grow)
                if k==N-1:[s.note(3,b+2+i*.125,.12,D-12+7,50+i*4) for i in range(16)]
            if 'taiko' in L:[s.note(12,b+q,.5,v_,w*grow) for q,v_,w in((0,41,104),(.75,45,66),(1.5,45,78),(2,41,96),(2.75,45,64),(3,45,80),(3.5,48,76))]
            if 'horn' in L:
                for q in(c[0],c[2],c[1]+12):s.note(4,b,3.8,D+q,74*grow)
            if 'brass' in L:
                for q in(c[0]-12,c[0],c[2]):s.note(11,b,.6,D+q,92*grow);s.note(11,b+1.5,.4,D+q,80*grow);s.note(11,b+3,.8,D+q,86*grow)
            if 'choir' in L:
                for q in(c[0]+12,c[1]+12,c[2]+12):s.note(7,b,4,D+q,64)
            if 'pad' in L:
                for q in(c[0],c[1],c[2],c[0]+12):s.note(0,b,4,D+q,54)
            if 'sneak' in L: # tip-toe pizzicato and bassoon
                for q,i,v in((0,c[0],84),(1,c[2],62),(1.5,c[1]+12,60),(2,c[0],78),(3,c[2]-12,66),(3.5,c[2]-11,58)):s.note(6,b+q,.3,D+i,v)
                if k%4==1:[s.note(8,b+q,d,D+i-12,70) for q,i,d in((0,c[0]+12,.4),(.5,c[1]+12,.4),(1,c[2]+12,.9),(2.5,c[1]+12,.4),(3,c[0]+12,.8))]
                if k%4==3:[s.note(8,b+q,d,D+i-12,70) for q,i,d in((0,c[2]+12,.4),(.5,c[2]+13,.4),(1,c[2]+12,.4),(1.5,c[1]+12,.4),(2,c[0]+12,1.4))]
            if 'bell' in L and k%2==0:s.note(10,b,6,D+12+c[2],54);s.note(10,b+3,4,D+24+c[0],38)
            if 'theme' in L and k%4==0 and k+4<=N+1:
                for q,d,i in THEME:q<(N-k)*4 and (s.note(4,b+q,d,D+i,88*grow),s.note(0,b+q,d,D+i+12,76*grow))
            if 'hero' in L and k%4==0:
                for q,d,i in((0,1.5,12),(1.5,.5,14),(2,2,16),(4,1.5,19),(5.5,.5,16),(6,2,14),(8,1.5,16),(9.5,.5,17),(10,2,19),(12,1.5,21),(13.5,.5,19),(14,2,21)):q<(N-k)*4 and (s.note(4,b+q,d,D+i,96),s.note(0,b+q,d,D+i+12,88),s.note(11,b+q,d,D+i-12,70))
        X=lambda x:min(1,.55+.55*x)
        s.exp(5,lambda x:.22+.72*x);s.exp(0,X);s.exp(7,lambda x:.35+.5*min(1,x*3));s.exp(2,lambda x:.8)
        if s.fin=='hit':
            B=s.n*4;major=s.prog is HERO
            for ch,ps in((3,(D-12,)),(11,(D-12,D,D+7)),(0,(D,D+7,D+12,D+(16 if major else 15))),(2,(D-12,)),(12,(41,))):[s.note(ch,B,2.2 if ch==0 else 1.4,p,100) for p in ps]
        s.ev.sort(key=lambda e:(e[0],e[1]));m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));last=0
        for t,_,msg in s.ev:tk=round(t*960);tr.append(msg.copy(time=max(0,tk-last)));last=max(last,tk)
        tr.append(mido.MetaMessage('end_of_track',time=960*3));f=f'/tmp/sc_{int(s.a*100)}';m.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','48000','-R','1','-C','0','-o','synth.reverb.room-size=.72','-o','synth.reverb.level=.55','-T','wav','-F',f+'.wav',SF,f+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        x,_=sf.read(f+'.wav');return x.astype(np.float32)
# (start, end) -> music lives only here; everything else is voice alone
S=[Sec(0.00,9.84,118,P3,('ost8','trem','timp'),lv=1),
 Sec(42.91,55.64,96,P3,('drone','trem','horn','timp'),lv=1),
 Sec(65.28,78.96,60,['Dm','Bb','F','C'],('choir','drone','bell'),fin='none',fade=1.5,lv=-1),
 Sec(85.41,96.48,126,P1,('ost','bass','timp','theme')),
 Sec(112.54,123.97,104,P3,('sneak',),fin='none',lv=1.5),
 Sec(153.49,167.85,112,P2,('ost8','bass'),fin='none',fade=1.2),
 Sec(178.08,191.32,84,P3,('drone','trem'),fin='none',fade=1.0,lv=-1),
 Sec(214.75,227.75,108,P3,('sneak',),fin='none',lv=1.5),
 Sec(269.90,280.44,100,P3,('drone','climb','ost8'),fin='cut'),
 Sec(284.74,298.70,132,EPIC,('ost','bass','timp','theme','horn')),
 Sec(314.28,326.65,100,P2,('sneak','bell'),fin='none',lv=1.5),
 Sec(353.62,366.00,124,P1,('ost','bass','timp'),fin='none',fade=1.0),
 Sec(379.19,388.04,76,P3,('drone','trem','timp'),lv=1),
 Sec(396.05,402.08,120,HERO,('hero','horn','timp','bass'),fin='cut',lv=-1),
 Sec(417.58,432.33,116,EPIC,('ost','bass','trem','timp','horn')),
 Sec(433.56,439.63,96,P2,('sneak',),fin='none',fade=.5,lv=1),
 Sec(441.06,454.78,128,P1,('ost','bass','taiko'),lv=-1),
 Sec(475.68,491.77,92,P3,('drone','trem','timp','horn')),
 Sec(507.35,516.38,126,P2,('ost','bass'),fin='none',fade=.8),
 Sec(521.40,528.70,80,P3,('drone','climb'),fin='cut',lv=1),
 Sec(533.85,541.05,132,P3,('ost','timp','bass'),fin='none',fade=.4),
 Sec(550.05,558.74,96,P3,('drone','climb','timp','choir')),
 Sec(570.66,586.80,132,P1,('ost','bass','timp','trem')),
 Sec(587.76,601.18,138,EPIC,('ost','bass','timp','theme','taiko'),fin='cut'),
 Sec(603.62,610.60,90,['Dm','Eb','Ab','A'],('trem','drone','choir','climb'),fin='cut',lv=2),
 Sec(610.60,613.94,140,P1,('ost','brass','taiko'),lv=-2),
 Sec(617.57,623.43,112,P3,('sneak',),fin='none',lv=1.5),
 Sec(624.30,641.60,144,EPIC,('ost','bass','timp','theme','taiko','brass','horn'),fin='cut',lv=-1),
 Sec(645.91,657.66,112,HERO,('hero','horn','timp','bass','choir','ost8'),lv=1),
 Sec(672.22,677.79,120,P1,('ost','bass','horn','timp'),lv=0),
 Sec(680.25,689.87,118,P1,('ost','bass','theme','horn','timp')),
 Sec(690.06,695.98,118,HERO,('ost8','bass'),fin='none',fade=.3,lv=0),
 Sec(695.98,702.17,118,HERO,('hero','ost8','bass','timp'),lv=4)]
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    import pyloudnorm as pl
    M=pl.Meter(48000);out=np.zeros((int(704.5*48000),2),np.float32);tot=0
    for s in S:
        x=s.build();L=s.b-s.a;k=M.integrated_loudness(x[:int(L*48000)]);x=x*10**((-34+s.lv-k)/20)   # every section to the same quiet level
        n=int(L*48000)
        if s.fin=='cut':e=np.ones(len(x),np.float32);e[n:]=0;q=int(.04*48000);e[n-q:n]=np.linspace(1,0,q);x*=e[:,None]
        if s.fin=='none':e=np.ones(len(x),np.float32);q=int(s.fade*48000);e[n-q:n]=np.linspace(1,0,q)**1.5;e[n:]=0;x*=e[:,None]
        q=int(.12*48000);x[:q]*=np.linspace(0,1,q)[:,None] if s.fin!='x' else 1
        a=int(s.a*48000);m=min(len(x),len(out)-a);out[a:a+m]+=x[:m];tot+=L;print(f'{s.a:.1f}-{s.b:.1f} bars {s.n} bpm {60/s.spb:.0f} raw {k:.1f}',flush=True)
    sf.write('music.wav',out,48000,subtype='FLOAT');print('music on',round(tot),'s of 696 =',round(tot/6.96),'%  peak',abs(out).max())
