from act4 import *
from act0 import throne,stepsky,STEPS,ELK,VAS,HOR,quiet,steam
from act1 import rduck
import act4
TOP5=STEPS[-1][1]+.26
KR=('#e8252b','#ffffff')
BC=dict(outfit='race',c1=RED,c2='#fff4df')
PATS=('PAT',)
# ---------------------------------------------------------------- one night for the whole finale
def stars(r,n=64,seed=0):
    c=r.campos
    for i in range(n):
        a=rnd(i,seed)*6.283;e=.16+rnd(i,seed+1)**1.4*1.15;P_sphere(r,T(c[0]+math.cos(a)*math.cos(e)*330,c[1]+math.sin(e)*330,c[2]+math.sin(a)*math.cos(e)*330),.55+.75*rnd(i,seed+2),'#ffffff',flags=UNLIT|NOSHADOW|NOINKI)
def moon(r,az=2.3,el=.42,s=15):
    c=r.campos;p=(c[0]+math.cos(az)*math.cos(el)*325,c[1]+math.sin(el)*325,c[2]+math.sin(az)*math.cos(el)*325);P_sphere(r,T(*p),s,'#fff0c2',flags=UNLIT|NOSHADOW|NOINKI)
def road5(r,q,ahead=420,behind=120,kerb=KR):TK.draw(r,q,ahead,behind,road='#8d86e2',grass='#4a30cc',kerb=kerb,line='#ffffff',wall=(8,1.0,['#12c6b4','#ffffff','#2f7bff','#ffffff'],'#ffffff'))
def nsky(r):r.skyc('#120a58','#a04bff','#5a34dc',pow=.62);r.fog('#7a42ee',640,.66)
def skyline(r,seed=0,rad=235,n=22):
    """a lit city all the way round the horizon"""
    c=r.campos;f=math.atan2(r.camf[2],r.camf[0])
    for i in range(n):
        a=(i+rnd(i,seed)*.6)/n*6.283;d=(a-f+math.pi)%(2*math.pi)-math.pi
        if abs(d)>1.15:continue
        R_=rad+30*rnd(i,seed+1);w=13+13*rnd(i,seed+2);h=16+44*rnd(i,seed+3)**1.6;P_block(r,T(c[0]+math.cos(a)*R_,-1,c[2]+math.sin(a)*R_)@RY(-a+math.pi/2+math.pi),w,h,10,['#4a2ad0','#5a34e0','#6a2fc8','#3a2ac0'][i%4],['#ffd86a','#7fe9ff','#ff8ad8'][i%3],lit=True)
def night(r,q,M=None,radius=14,center=None,ah=420,be=140,sun=(-.4,.7,.6),n=8,stands=True,t=0.,rim=.34,L0=None,st=True):
    """floodlit night. call AFTER r.cam for the stars. stands: True both sides, 'R' right only, 'L' left only"""
    M=TK.M(q) if M is None else M;env(r,4.,radius=radius,center=center,sun=rel(M,sun));nsky(r);r.light(sun=rel(M,sun),sunc=(1.12,1.08,1.10),shade=(.47,.41,.88),rim=rim,rimc=(.15,.75,1),center=center,radius=radius);road5(r,q,ah,be)
    a=math.floor(q/45)*45 if L0 is None else L0;lights(r,a-45,n+1,45)
    if stands:
        for i in range(5):
            if stands!='L':P_stand(r,TK.M(a-90+i*64,31)@RY(math.pi),t=t,seed=i,roof='#ff5fc0')
            if stands!='R':P_stand(r,TK.M(a-60+i*64,-31),t=t,seed=i+3,roof='#22d8ff')
    if st:stars(r);skyline(r)
def dusk(r,q,M=None,radius=14,center=None,ah=420,be=140,sun=(-.4,.7,.6),lit=99,t=0.,rim=.34):
    """the purple evening act 4 ends on"""
    M=TK.M(q) if M is None else M;env(r,4.,radius=radius,center=center,sun=rel(M,sun));r.light(sun=rel(M,sun),sunc=(1.10,1.06,1.10),shade=(.46,.40,.86),rim=rim,rimc=(.15,.75,1),center=center,radius=radius);road(r,q,4.,ah,be);a=math.floor(q/45)*45;lights(r,a-45,9,45,on=lit)
    for i in range(5):P_stand(r,TK.M(a-90+i*64,31)@RY(math.pi),t=t,seed=i,roof='#ff5fc0');P_stand(r,TK.M(a-60+i*64,-31),t=t,seed=i+3,roof='#22d8ff')
def ferr(r,M,dist,tyre='soft',brake=0,slim=False,steer=0,vopen=0.):
    if slim:carh(r,M,16,dist,tyre);helmet(r,M@T(.02,1.0,0),**HELM['PAT'],vopen=vopen,id=77)
    else:car(r,M,'FER',16,driver='PAT',dist=dist,tyre=tyre,brake=brake,steer=steer)
def cgo(r,M,cs,ls,t,fov=44,roll=0.,**k):r.cam(xf(M,spline(t,cs)),xf(M,spline(t,ls)),fov,roll=roll,**k)
def lapboard(k,a,b,c=YEL):return tex('a5_lb'+k,512,256,lambda g:(g.text(a,256,112,96,'#ffffff',al='c',maxw=470),g.text(b,256,222,96,c,al='c',maxw=470)),'#24222b')
def gloveh(r,tip,d,s=1.,col='#1b1b20',sleeve=RED,up=(0,1,0),reach=4.):
    """a proper cartoon glove: index finger pointing at `tip` along -d, three curled fingers, thumb, cuff, sleeve"""
    d=np.array(d,float);d/=np.linalg.norm(d);u=np.array(up,float);w=np.cross(d,u);w/=np.linalg.norm(w);u=np.cross(w,d);tip=np.array(tip,float);P=lambda a,b,c:tip+(d*a+u*b+w*c)*s
    r.tube([P(0,0,0),P(.42,.02,0),P(.82,-.02,0)],[.10*s,.125*s,.14*s],col);C=P(1.12,-.06,.10);B=np.eye(4);B[:3,0]=d;B[:3,1]=u;B[:3,2]=w;B[:3,3]=C;P_sphere(r,B@S(1.15,.85,1.0),.36*s,col)
    for j,c in enumerate((.20,.36,.50)):r.tube([P(1.02,.10,c-.10),P(.74,.10-.03*j,c-.04),P(.70,-.14,c-.02),P(.92,-.22,c-.08)],[.125*s,.125*s,.115*s,.10*s],col)
    r.tube([P(1.12,-.16,-.12),P(.86,-.30,-.02),P(.66,-.30,.10)],[.13*s,.12*s,.10*s],col);r.tube([P(1.38,-.06,.10),P(1.52,-.06,.10)],[.31*s,.31*s],'#3a3a46',round_=False);r.tube([P(1.5,-.06,.10),P(2.3,-.12,.10),P(reach,-.5,.10)],[.27*s,.32*s,.38*s],sleeve)
def mic(r,o,k='handR',dy=0.):
    h=o[k][:3,3]+np.array([0,dy,0]);P_cyl(r,T(h[0],h[1]-.16,h[2]+.03),.026,.36,'#24222b');P_sphere(r,T(h[0],h[1]+.24,h[2]+.03),.075,'#d5dbe6');P_rbox(r,T(h[0],h[1]+.10,h[2]+.03),.17,.11,.17,YEL,.02)
BOT=lambda b:b.lathe([(0,-.25),(.09,-.25),(.095,.05),(.035,.2),(.035,.36),(0,.36)],14,['A','A','A','B','B'],GLOSS)
def bottle(r,M):r.draw(mesh('a5_bot',BOT),M,'#1f7a4d',YEL)
def spray(r,a,d,t,n=60,L_=1.,seed=0,col='#ffffff',g_=4.2,sp=.16,s=1.):
    """a jet: thin core plus lots of small drops"""
    a=np.array(a,float);d=np.array(d,float)*L_;pt=lambda q:a+d*q+np.array([0,-g_*.5*q*q,0]);r.tube([pt(q) for q in(0,.12,.26,.42,.6)],[.018*s,.034*s,.042*s,.036*s,.012*s],'#fffdf0',flags=NOSHADOW)
    for i in range(n):
        q=(t*1.7+rnd(i,seed))%1;c=int(t*1.7+rnd(i,seed));p=pt(q*1.12)+(np.array([rnd(i,c+1),rnd(i,c+2),rnd(i,c+3)])-.5)*2*sp*(.15+q*1.5);P_sphere(r,T(*p),(.018+.028*rnd(i,seed+5))*s*(1.2-q*.5),col,flags=NOSHADOW)
def confetti(r,M,t,t0,n=130,w=30,h=12,d=22,s=1.,seed=0,cols=(YEL,RED,'#ffffff',TEAL,PINK)):
    u=t-t0
    for i in range(n):x=(rnd(i,seed+1)-.5)*w;z=(rnd(i,seed+2)-.5)*d;y=(h*rnd(i,seed+3)-u*2.6*(.6+rnd(i,seed+4)))%h;P_box(r,T(*xf(M,(x+math.sin(t*2+i)*.3,y,z)))@RX(t*5+i)@RY(i+t*3),.28*s,.02,.18*s,cols[i%len(cols)],flags=NOSHADOW)
def firework(r,M,t,t0,p,R=5.,col=YEL,n=18):
    ph=pr(t,t0,1.0)
    if not 0<ph<1:return
    c=np.array(xf(M,p));X=M[:3,2];
    for ring,(rr,cc) in enumerate(((1.,col),(.6,'#ffffff'))):
        for j in range(n):a=j/n*6.283+ring*.17;q=R*rr*eo(ph);v=X*math.cos(a)*q+np.array([0,math.sin(a)*q-ph*ph*1.6,0]);P_sphere(r,T(*(c+v)),(.30*(1-ph)+.03)*(1 if ring==0 else .7),cc,flags=UNLIT|NOSHADOW|NOINKI)
def ribbon(r,pts,w,col,y=.022):
    """flat tyre mark on the road"""
    P=np.array(pts,float);D=np.gradient(P,axis=0);D[:,1]=0;D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9;Nn=np.c_[-D[:,2],0*D[:,0],D[:,0]]
    for a,b,na,nb in zip(P,P[1:],Nn,Nn[1:]):
        m=(a+b)/2;L_=np.linalg.norm(b-a);
        if L_>1e-3:e=(b-a)/L_;P_box(r,T(m[0],m[1]+y,m[2])@RY(math.atan2(-e[2],e[0])),L_*1.08,.012,w,col,flags=NOSHADOW|NOINKI)
trans(748.4,'flash',.24,col='#ffffff')
@scene(748.4,751.75)
class SCin:
    """the safety car ducks out; two laps left"""
    def world(s,t,r):
        u=t-748.4;q=1530+u*24;dusk(r,q,t=t,lit=0,rim=.2);k=eio(pr(t,749.0,1.0));safety_car(r,TK.M(q+11+u*2,lerp(.4,9.4,k),yaw=-.16*math.sin(k*math.pi)),q,t)
        for i,(tm,nu,d) in enumerate((('RBR',3,'VER'),('MER',12,'ANT'),('FER',16,'PAT'))):x=q-i*8.4+pr(t,750.6,1.1)**2*10;w=.8*math.sin(t*4+i)*(1-pr(t,750.4,.4));(ferr(r,TK.M(x,w+.6),x) if d=='PAT' else car(r,TK.M(x,w-.3+i*.4),tm,nu,driver=d,dist=x,tyre='hard'))
        M=TK.M(q);y=lerp(9,0,back(pr(t,749.62,.35),1.2));P_screen(r,TK.M(q-2.5,4.9)@RY(math.pi/2-.12)@T(0,2.5+y,0),4.6,2.3,lapboard('57','LAP 57','2 TO GO'),frame=YEL,glow=True);P_box(r,TK.M(q-2.7,4.9)@T(0,.6+y,0),.2,1.6,.2,'#24222b')
        r.toon(inkdist=70);r.cam(xf(M,spline(t,[(748.3,(20,.8,4.4)),(749.6,(19,1.1,.6)),(750.3,(10,1.4,-3.0)),(751.8,(7.4,1.5,-4.8))])),xf(M,spline(t,[(748.3,(9,1.1,1)),(749.8,(4,1.1,.6)),(751.8,(-6,1.0,0))])),46)
    def over(s,t,g,r):
        tower(g,t,748.7,751.6,lap=57,soft=PATS)
@scene(751.75,755.7)
class Blaze:
    """floodlights slam on along the whole circuit, then the sky gets switched off, for good"""
    LT=[751.98,752.2,752.42,752.64,752.84,753.02,753.16,753.28]
    def world(s,t,r):
        on=sum(t>=x for x in s.LT);u=t-751.75;q=1560+u*40;M=TK.M(1700);env(r,4.,radius=40,center=xf(M,(-60,0,0)),sun=rel(M,(-.4,.8,.5)),fogd=700)
        dk=eio(pr(t,753.6,.35));C=TK.M(q);r.toon(inkdist=70);r.cam(xf(C,spline(t,[(751.6,(-34,20,-4)),(753.4,(-27,13,2)),(755.8,(-19,5.2,3))])),xf(C,(26,lerp(0,5,ss(pr(t,753,2))),0)),50)
        r.skyc(mixc('#1d0f96','#120a58',dk),mixc('#a04dff','#6f38ee',dk),mixc('#a04dff','#4a2ad0',dk));r.fog(mixc('#8a4cf0','#5a34dc',dk),700,.78);TK.draw(r,1700,460,240,road='#7a72cc',grass='#3d27b8',kerb=('#12b8d8','#ffffff'),line='#ffffff',wall=(8,1.0,['#12c6b4','#ffffff','#2f7bff','#ffffff'],'#ffffff'))
        for i in range(8):
            for sg in(-1,1):
                l=i<on;B=TK.M(1590+i*48,sg*18)@RY(sg*math.pi/2);P_light(r,B,on=l,h=15,col='#e6fbff')
                if l:r.draw(mesh('a5_cone',lambda b:b.cyl(1,1,T(0,.5,0),'A',NOINK,18,.12)),TK.M(1590+i*48,sg*18)@T(0,0,-sg*8)@np.array([[9,0,0,0],[0,14.6,0,0],[0,0,9,0],[0,0,0,1.]]),'#bfeaff',flags=NOINKI|UNLIT,alpha=.10+.12*max(0,1-(t-s.LT[i])*4))
        for i in range(5):P_stand(r,TK.M(1590+i*60,32)@RY(math.pi),t=t,seed=i,roof='#ff5fc0');P_stand(r,TK.M(1590+i*60,-32),t=t,seed=i+3,roof='#22d8ff')
        for o,(tm,nu,d) in zip((25,14,3),(('RBR',3,'VER'),('MER',12,'ANT'),('FER',16,'PAT'))):x=q+o;(ferr(r,TK.M(x),x) if d=='PAT' else car(r,TK.M(x),tm,nu,driver=d,dist=x,tyre='hard'))
        if dk>0:
            c=r.campos;h=TK.at(q)[2]
            for i in range(70):a=-h+(rnd(i)-.5)*1.9;e=.12+rnd(i,2)*.55;P_sphere(r,T(c[0]+math.cos(a)*math.cos(e)*330,c[1]+math.sin(e)*330,c[2]+math.sin(a)*math.cos(e)*330),(.6+.8*rnd(i,3))*back(pr(t,753.6+.4*rnd(i,4),.3))+1e-3,'#ffffff',flags=UNLIT|NOSHADOW|NOINKI)
    def over(s,t,g,r):
        if t>753.6:g.slab('PITCH BLACK*',960,250,150,'#ffffff',stampk(t,754.0),-3);t>754.6 and g.text('*apart from the 400 floodlights',960,372,46,YEL,'bar9','c',ink=13)
        for x in s.LT:
            if 0<=t-x<.09:g.fill('#dff6ff',.22*(1-(t-x)/.09))
trans(755.7,'whip',.3)
Q5=1312
@scene(755.7,760.3)
class Parked:
    """Turn 5, the real hairpin: Antonelli literally parks it"""
    def __init__(s):s.p=tex('a5_P',256,256,lambda g:(g.rect(10,10,236,236,BLUE,1,30,10,'#ffffff'),g.text('P',128,196,200,'#ffffff',al='c')));s.m=tex('a5_meter',256,256,lambda g:(g.text('PAID',128,110,74,GREEN,al='c'),g.text('2 HOURS',128,190,50,al='c')),CREAM);s.tn=tex('a5_t5',512,256,lambda g:g.text('TURN 5',256,170,120,'#ffffff',al='c',maxw=460),'#e8252b')
    def world(s,t,r):
        Q=Q5;M=TK.M(Q-12);k=eio(pr(t,756.55,.95));x=lerp(-46,0,eo(pr(t,755.55,1.4)));A=TK.M(Q+x,lerp(-1.0,.6,k),yaw=k*math.pi/2)
        cgo(r,M,[(755.6,(-9,1.5,5.0)),(757.4,(-3.5,2.1,3.2)),(760.4,(.8,2.3,1.6))],[(755.6,(8,1.0,-1)),(757.6,(11.5,1.1,-1.6)),(760.4,(12,1.15,-2.0))],t,46)
        night(r,Q-20,t=t,radius=15,center=TK.P(Q,0),L0=1215,stands='R',ah=330,be=120);car(r,A,'MER',12,driver='ANT',dist=x,tyre='hard',brake=float(t<757.5))
        P_box(r,TK.M(Q-26,11.4)@T(0,1.5,0),.16,3,.16,'#24222b');P_screen(r,TK.M(Q-26,11.4)@RY(-math.pi/2+.35)@T(0,3.4,.1),3.2,1.6,s.tn)
        if 756.6<t<758.1:
            for i in range(14):
                ph=pr(t,756.6+i*.07,.8)
                if 0<ph<1:P_smoke(r,xf(A,(-1.6+rnd(i)*3.2,.25+ph*1.1,(-1 if i%2 else 1)*(1.0+ph*.9))),(.16+ph*.55)*(1-ph*.35),'#dcd4ff',i)
        for t0,z,f in((757.75,-3.9,0),(758.15,5.0,1)):
            y=lerp(14,0,bounce(pr(t,t0,.55)))
            if t>t0:
                B=TK.M(Q-2.6,z)@T(0,y,0);P_cyl(r,B,.07,2.5 if not f else 1.4,'#d5dbe6');P_screen(r,B@RY(-math.pi/2)@T(0,3.0 if not f else 1.8,.1),1.25 if not f else .95,1.25 if not f else .95,s.p if not f else s.m,frame='#24222b')
        for i in range(5):
            y=lerp(9,0,bounce(pr(t,758.75+i*.1,.45)))
            if t>758.75+i*.1:P_cone_t(r,TK.M(Q-3.6,-3.6+i*2.0)@T(0,y,0)@S(1.5))
    def over(s,t,g,r):
        if t>759.2:p=r.project(TK.P(Q5,.6,1.3));g.bubble("Occupied.",p[0]+250,p[1]-210,58,back(pr(t,759.25,.2)),(-170,110))
@scene(760.3,762.2)
class NoSteer:
    """he does not even steer"""
    def world(s,t,r):
        u=t-760.3;q=1120+u*34;M=TK.M(q);a=lerp(.95,.55,ss(u/1.9));r.cam(xf(M,(math.cos(a)*3.0+.3,1.55,-math.sin(a)*2.7)),xf(M,(.12,.98,0)),34);night(r,q,M,t=t,sun=(.6,.7,-.4),radius=7,center=xf(M,(0,1,0)));ferr(r,M,q,slim=True)
        W=M@T(.72,.93,0)@RZ(.35);P_rbox(r,W,.05,.17,.34,'#24222b',.02);[r.tube([(0,-.09,z),(.0,-.01,z*1.18),(0,.09,z)],.025,'#24222b',W) for z in(-.17,.17)]
        for z in(-1,1):r.tube([(.0,.72,.30*z),(.35,.74,.33*z),(.66,.93,.20*z)],[.07,.065,.055],RED,M);r.draw(mesh('hand'),M@T(.70,.94,.2*z)@S(1.2),'#1b1b20')
    def over(s,t,g,r):
        g.speed(960,520,t,34,'#ffffff',.5,620)
        if t>760.8:
            with g.at(1530,300,back(pr(t,760.8,.2)),3):g.rect(-250,-130,500,260,'#14122e',1,18,8,sh=12);g.text('STEERING INPUT',0,-62,44,'#7fe9ff','bar9','c');g.text('0.0°',0,76,130,'#ffffff',al='c')
@scene(762.2,766.0)
class RedButton:
    """the one Q Branch installed"""
    def __init__(s):s.l=tex('a5_lab',512,128,lambda g:g.text('FIA: IGNORE THIS',256,88,62,INK,al='c',maxw=480),YEL)
    def world(s,t,r):
        r.skyc('#3a22c0','#8a3cf0');r.light(sun=(-.4,.7,.75),shade=(.44,.38,.82),rim=.3,rimc=(.15,.75,1),center=(0,0,0),radius=3.4);r.fog('#8a3cf0',900,.4)
        P_rbox(r,T(0,-.25,0),5.2,.5,3.2,'#2b2838',.18);P_box(r,T(0,-.7,0),12,.5,8,'#c4161d')
        for i,(x,z,c) in enumerate([(-2.0,-1.0,TEAL),(-2.0,.0,YEL),(-2.0,1.0,GREEN),(2.0,-1.0,ORANGE),(2.0,.0,'#ffffff'),(2.0,1.0,PINK)]):P_cyl(r,T(x,0,z),.26,.16,c)
        P_box(r,T(0,.02,-.05),2.0,.05,2.0,YEL);[P_box(r,T(-.9+i*.36,.05,-.05),.16,.02,2.0,'#24222b') for i in range(6)];P_cyl(r,T(0,.05,0),.70,.12,'#d5dbe6')
        pr_=eio(pr(t,762.98,.12))*(1-.55*pr(t,763.45,.3));P_cyl(r,T(0,.14,0),.56,.34-.2*pr_,mixc(RED,'#ff6a4a',pr_));o=back(pr(t,762.35,.3))
        H=T(0,.12,-.78)@RX(-o*1.9);P_box(r,H@T(0,.42,.78),1.5,.06,1.5,'#ffffff',alpha=.45);[P_box(r,H@T(x,.21,.78),.05,.44,1.5,'#ffffff',alpha=.5) for x in(-.75,.75)]
        P_board(r,T(0,.07,1.27)@RX(-math.pi/2),2.1,.5,s.l)
        k=eo(pr(t,762.55,.4))*(1-eio(pr(t,763.7,.4)))
        if k>.01:gloveh(r,(lerp(3.4,.10,k),lerp(1.9,.56-.2*pr_,k),lerp(.5,.0,k)),(.95,.52,.16),.92)
        r.cam(spline(t,[(762.1,(1.4,3.9,3.4)),(763.2,(.2,2.7,2.7)),(766.1,(-.5,2.7,3.2))]),spline(t,[(762.1,(0,.1,.1)),(763.2,(0,.1,.25)),(766.1,(-.15,.1,.3))]),40,cy=-60)
    def over(s,t,g,r):
        if 763.08<t<763.75:p=r.project((0,.5,0));g.star(p[0]-360,p[1]-130,120,210,11,YEL,ink=9,a=1);g.text('CLICK',p[0]-360,p[1]-100,84,RED,'bang','c')
        if t>764.4:
            with g.at(400,330,back(pr(t,764.42,.2)),-4):g.rect(-290,-130,580,260,'#1b2350',1,18,8,sh=13);g.text('INSTALLED BY',0,-40,60,'#ffffff','bar9','c');g.text('Q BRANCH',0,66,100,YEL,al='c',maxw=520)
        if t>765.7:g.fill('#ff9a3a',.75*ei(pr(t,765.72,.28)))
SMC=['#ff8a2a','#ffb347','#ff5d8f','#8a4dff','#b46bff','#ff7a1a']
def cloud(r,pts,cam,rad):
    """many small comic puffs, never inside the lens"""
    cam=np.array(cam)
    for i,(p,k) in enumerate(pts):
        p=np.array(p,float);q=rad*k*(.7+.6*rnd(i,91));d=np.linalg.norm(p-cam);q*=cl((d-q*1.15-1.0)/2.2,0,1)
        if q>.05:P_smoke(r,tuple(p),q,SMC[i%6],i)
class SmokeWorld:
    def front(s,t):return 1225+(t-766.0)*lerp(20,46,ss(pr(t,767.2,1.2)))        # how far along the road the wave has rolled
    def rq(s,t):return 1222+(t-766.0)*17 if t<769.4 else 1222+3.4*17+(t-769.4)*24
    def wave(s,r,t,cam,back_=46,n=130,rad=1.75):
        f=min(s.front(t),1352);b=max(s.rq(t)-back_,1206);P=[]
        for i in range(n):
            x=lerp(b,f,rnd(i,1));edge=cl((f-x)/9,.15,1);z=(rnd(i,2)-.5)*(9+10*edge)+.5*math.sin(t*2+i);y=.5+rnd(i,3)*4.6*edge*min(1,.4+(t-766.1)*.8);hole=abs(z-s.lane(x,t))<1.7 and y<2.4 and x<s.rq(t)+5 and t>770.3
            if not hole:P.append((TK.P(x,z,y+.25*math.sin(t*3+i*1.7)),edge*min(1,(t-766.02)*2.4)))
        cloud(r,P,cam,rad)
    def lane(s,x,t):return -3.2*ss(cl((x-1262)/32,0,1))
@scene(766.0,767.95)
class SmokeA(SmokeWorld):
    """out of the diffuser it comes"""
    def world(s,t,r):
        q=s.rq(t);M=TK.M(q);cp=xf(M,spline(t,[(765.9,(-4.4,.75,2.9)),(766.9,(-3.6,1.7,7.4)),(768.0,(-1.0,3.0,10.6))]));r.cam(cp,xf(M,spline(t,[(765.9,(-1.6,.5,0)),(766.9,(-3.4,1.1,0)),(768.0,(-3.6,1.3,0))])),48);night(r,q,M,t=t,radius=15,stands='R',ah=300,be=110);ferr(r,M,q);car(r,TK.M(Q5,.6,yaw=math.pi/2),'MER',12,driver='ANT',tyre='hard')
        P=[]
        for i in range(96):
            ph=((t-766)*1.15+rnd(i))%1;cy=int((t-766)*1.15+rnd(i))
            if (t-766)*1.15+rnd(i)<1 and ph<rnd(i):continue
            sg=1 if i%2 else -1;P.append((xf(M,(-3.0-ph*lerp(13,5.5,ss(pr(t,766.8,.9))),.45+ph*3.8*rnd(i,cy+4),sg*(.25+ph*(1.5+4.5*rnd(i,cy+3))))),min(1,ph*6+.25)*(.35+ph)))
        cloud(r,P,cp,1.5)
        for sg in(-1,1):P_cyl(r,M@T(-2.72,.36,sg*.34)@RZ(math.pi/2),.10,.34,'#d5dbe6')
    def over(s,t,g,r):
        if t<766.3:g.fill('#ff9a3a',.75*(1-pr(t,766.0,.25)))
@scene(767.95,769.2)
class SmokeB(SmokeWorld):
    """from above: the wave overtakes its own car and swallows the parked one"""
    def world(s,t,r):
        q=s.rq(t);M=TK.M(1278);cp=xf(M,spline(t,[(767.9,(-34,21,14)),(769.3,(-14,15,17))]));r.cam(cp,xf(M,spline(t,[(767.9,(4,0,-2)),(769.3,(20,0,-6))])),46);night(r,1250,t=t,radius=34,center=TK.P(1285,0),stands='R',ah=330,be=110,L0=1215,st=False);ferr(r,TK.M(q),q);car(r,TK.M(Q5,.6,yaw=math.pi/2),'MER',12,driver='ANT',tyre='hard');s.wave(r,t,cp,40,150,2.3)
@scene(769.2,770.5)
class SmokeC(SmokeWorld):
    """Antonelli looks in his mirrors. there are no mirrors any more"""
    def world(s,t,r):
        A=TK.M(Q5,.6,yaw=math.pi/2);cp=xf(A,(2.9,1.5,lerp(-.7,.6,ss(pr(t,769.1,1.5)))));r.cam(cp,xf(A,(.1,.95,0)),36);night(r,Q5-10,t=t,radius=8,center=xf(A,(0,1,0)),stands=False,ah=200,be=90,st=False);car(r,A,'MER',12,driver=None,tyre='hard');helmet(r,A@T(.02,1.01,0)@RY(.75*math.sin((t-769.2)*7.5)),**HELM['ANT'],id=66,scale=1.05)
        P=[]
        for i in range(90):
            a=rnd(i)*6.283;R=2.3+rnd(i,1)*5+(.8*(1-pr(t,769.1,.4)));P.append((xf(A,(math.cos(a+t*.25)*R-1.6,.3+rnd(i,2)*3.4,math.sin(a+t*.25)*R)),1.))
        cloud(r,P,cp,1.05)
    def over(s,t,g,r):
        for x,sg in((330,-1),(1590,1)):
            k=back(pr(t,769.3,.2))
            if k<=.01:continue
            with g.at(x,500,k,sg*4):
                g.rect(-250,-150,500,300,'#24222b',1,56,20,INK,sh=14)
                with g.clip(skia.Path().addRoundRect(skia.Rect.MakeXYWH(-232,-132,464,264),46,46)):
                    g.rect(-240,-140,480,280,'#ff9a3a')
                    for i in range(18):g.circle(-240+rnd(i,sg)*480+math.sin(t*3+i)*26,-130+rnd(i,sg+3)*270,46+46*rnd(i,5),['#ff8a2a','#ffc26b','#8a4dff','#ff5d8f'][i%4],1,6)
                g.rect(-250,-20-16,500,72,INK,.78);g.text('NO SIGNAL',0,20,62,'#ffffff','bar9','c')
        if t>769.76:g.bubble('Hello?',960,210,70,back(pr(t,769.8,.18)),(20,150))
@scene(770.5,773.0)
class SmokeD(SmokeWorld):
    """he comes through the wall like a knife. Antonelli has rolled back in fright and left the door open"""
    def world(s,t,r):
        q=1287+(t-770.5)*35;l=s.lane(q,t);M=TK.M(q,l);cq=spline(t,[(770.4,(1327.,.6,1.1)),(771.3,(1331.,-.4,1.2)),(772.1,(1354.,-1.2,1.35)),(773.1,(1386.,.4,1.9))]);cp=tuple(TK.P(cq[0],cq[1],cq[2]));lq=lerp(1312,q,ss(pr(t,770.9,.6)));r.cam(cp,tuple(TK.P(lq,s.lane(lq,t)*.9,lerp(1.6,.95,ss(pr(t,770.7,.8))))),48);night(r,1330,t=t,sun=(.55,.7,.45),radius=22,center=TK.P(1325,0),stands='R',ah=300,be=120,L0=1215)
        ro=eo(pr(t,770.5,.9))*2.6;car(r,TK.M(Q5,.6+1.2+ro,yaw=math.pi/2),'MER',12,driver='ANT',dist=-ro,tyre='hard');yaw=(TK.at(q+1)[2]-TK.at(q)[2]);ferr(r,TK.M(q,l,yaw=-.10*math.sin(cl((q-1262)/32,0,1)*math.pi)),q);P=[]
        for i in range(150):
            x=1246+rnd(i,1)*67;z=(rnd(i,2)-.5)*19;y=.4+rnd(i,3)*4.8;c=s.lane(x,t);
            if abs(z-c)<(1.55 if x<q+3.6 else -1) and y<2.6:z=c+(1.9+.8*rnd(i,5))*(1 if z>=c else -1)
            v=cl((x-q)/8,-1,1);z+=(z-c)*.12*max(0,1-abs(x-q)/9);k=cl((1316-x)/7,.25,1)*(1-.55*pr(t,771.6,1.2));P.append((TK.P(x,z,y*(1+.15*max(0,1-abs(x-q)/9))+.2*math.sin(t*3+i)),k))
        cloud(r,P,cp,1.7)
        for i in range(4):a=pr(t,771.0+i*.03,.6);0<a<1 and P_cone_t(r,TK.M(1309+i*1.5,-2.2-i*.5)@T(a*3,2.6*math.sin(a*math.pi),-a*2)@RX(a*7)@S(1.5))
    def over(s,t,g,r):
        if 770.95<t<771.9:g.speed(960,560,t,40,'#ffffff',.6,600)
        if t>771.8:g.slab('P2',1450,300,300,YEL,stampk(t,772.0),-6,ink=24,depth=(14,17))
trans(773.0,'dots',.34)
def finish_line(r,q=5155,n=14):
    for i in range(2):
        for j in range(n):P_box(r,TK.M(q+i*.8,-6.5+j)@T(0,.03,0),.8,.02,1.0,'#ffffff' if (i+j)%2 else INK,flags=NOSHADOW,id=250)
def gantry5(r,q,txt,key,y=0.,col=RED):
    sc=lambda a:P_screen(r,TK.M(q)@RY(a)@T(0,7.4+y,.55),17,2.2,tex('a5g_'+key,1024,128,lambda g:g.text(txt,512,96,92,'#ffffff',al='c',maxw=980),col),frame=col);sc(math.pi/2);sc(-math.pi/2)
    G=TK.M(q);[P_box(r,G@T(0,3.5+y,z),.7,7,.7,'#ffffff') for z in(-9.6,9.6)];P_box(r,G@T(0,7.4+y,0),1.0,2.6,20,col)
@scene(773.0,775.05)
class LastLapA:
    """across the line together: the final lap"""
    def world(s,t,r):
        u=t-773;q=5078+u*58;M=TK.M(5155);cgo(r,M,[(772.8,(30,1.0,6.0)),(774.2,(22,1.3,3.0)),(775.1,(27,2.0,-3.2))],[(772.8,(-10,3.2,0)),(774.1,(-4,2.6,0)),(775.1,(14,1.0,0))],t,48);night(r,5150,t=t,sun=(.55,.7,.45),radius=30,center=xf(M,(4,0,0)),ah=190,be=130);y=lerp(18,0,bounce(pr(t,772.95,.55)));gantry5(r,5157,'LAP 58 · FINAL LAP','l58',y);finish_line(r);x=q+30;car(r,TK.M(x,1.4),'RBR',3,driver='VER',dist=x,tyre='hard');ferr(r,TK.M(q,-1.2),q)
    def over(s,t,g,r):tower(g,t,773.2,780.2,lap=58,order=('VER','PAT','ANT'),hi='PAT',soft=PATS)
@scene(775.05,777.2)
class LastLapB:
    """from the helicopter: the gap, measured on the road"""
    def world(s,t,r):
        u=t-775.05;q=1520+u*56;M=TK.M(q+15);cgo(r,M,[(775.0,(-4,19,17)),(777.3,(3,13,15))],[(775.0,(0,0,0)),(777.3,(1,0,0))],t,48);night(r,q+15,M,t=t,radius=30,center=xf(M,(0,0,0)),ah=260,be=120,stands='L',st=False);x=q+30;car(r,TK.M(x,.8),'RBR',3,driver='VER',dist=x,tyre='hard');ferr(r,TK.M(q,.8),q);k=eo(pr(t,775.55,.45))
        if k>.01:
            a,b=q+3.6,q+26.2;n=11
            for i in range(n):
                f=i/(n-1)
                if f<=k:P_box(r,TK.M(lerp(a,b,f),.8)@T(0,.05,0),1.3,.03,1.0 if i%2 else 1.9,YEL if i%2 else '#ffffff',flags=NOSHADOW)
    def over(s,t,g,r):
        tower(g,t,773.2,780.2,lap=58,order=('VER','PAT','ANT'),hi='PAT',soft=PATS)
        if t>775.7:q=1520+(t-775.05)*56;p=r.project(TK.P(q+15,.8,.4));g.slab('1.5 s',p[0],p[1]-150,170,YEL,back(pr(t,775.72,.22)),-3)
@scene(777.2,780.0)
class Weave:
    """like a madman"""
    def V(s,t):return 1670+(t-777.2)*54,4.3*math.sin((t-777.2)*4.3)*min(1,.35+(t-777.2)*1.2)
    def world(s,t,r):
        x,l=s.V(t);dl=(s.V(t+.02)[1]-s.V(t-.02)[1])/.04;M=TK.M(x);cgo(r,M,[(777.1,(11,1.3,-4.2)),(778.4,(8.4,1.0,1.0)),(780.1,(12.5,2.6,4.6))],[(777.1,(-3,1.2,0)),(780.1,(-7,.9,0))],t,46,roll=-.09*math.sin((t-777.2)*4.3));night(r,x,M,t=t,sun=(.55,.7,.45),radius=20,center=xf(M,(-8,0,0)),ah=140,be=230);car(r,TK.M(x,l,yaw=-math.atan2(dl,54)*1.5),'RBR',3,driver='VER',dist=x,tyre='hard',steer=.35*math.cos((t-777.2)*4.3))
        for o in(-.8,.8):ribbon(r,[TK.P(s.V(tt)[0]-1.8,s.V(tt)[1]+o,0) for tt in np.linspace(max(777.2,t-.95),t-.02,20)],.34,'#2a1f6a')
        for i in range(12):tt=t-.04-i*.05;a,b=s.V(tt);tt>777 and P_smoke(r,TK.P(a-2.0,b+(1 if i%2 else -1)*.8,.22+i*.07),.14+i*.055,'#e9dcff',i)
        q=x-26;ferr(r,TK.M(q,0),q)
    def over(s,t,g,r):
        tower(g,t,773.2,780.2,lap=58,order=('VER','PAT','ANT'),hi='PAT',soft=PATS)
        if t>777.9:x,l=s.V(t);p=r.project(TK.P(x,l,1.4));g.bubble('NO NO NO NO',cl(p[0],420,1180)-60,cl(p[1]-230,170,400),60,back(pr(t,777.95,.18)),(70,150))
class PurpleW:
    def go(s,t,r,q,cs,ls,qs,txt,key,sg_):
        M=TK.M(q);cgo(r,M,cs,ls,t,48);night(r,q,M,t=t,sun=(.5,.7,-.4) if key=='s1' else (-.4,.7,.6),radius=13,ah=300,be=130,stands='R')
        for i in range(0,22):
            a=math.floor(q/7)*7-i*7+7
            if a<q-1.5:D=TK.M(a,0,y=.02);r.draw(mesh('a5_pstrip',lambda b:b.box(7.3,.02,13.4,None,'A',NOINK)),D,['#ff3fe0','#c02dff'][int(a/7)%2],flags=NOSHADOW)
        ferr(r,M,q);gantry5(r,qs,txt,key,0.,'#7a1fe0')
        for i in range(24):ph=(t*2.6+rnd(i))%1;p=xf(M,(-2.5-ph*9,.3+rnd(i,2)*2.2*ph,(rnd(i,3)-.5)*4));P_box(r,T(*p)@RY(i),.5*(1-ph),.05,.05,'#e6b3ff',flags=UNLIT|NOSHADOW)
@scene(780.0,781.5)
class Purple1(PurpleW):
    """wherever he has been, the road turns purple"""
    def world(s,t,r):s.go(t,r,452+(t-780)*62,[(779.9,(11,1.3,-4.6)),(781.6,(6.4,2.6,4.6))],[(779.9,(-2,1.0,0)),(781.6,(-1.5,.7,0))],510,'SECTOR 1','s1',1)
    def over(s,t,g,r):t>780.6 and g.slab('PURPLE',520,250,190,'#e08cff',stampk(t,780.6),-5,ink=22,depth=(12,15));t>780.98 and g.slab('SECTOR 1',560,420,110,'#ffffff',back(pr(t,781.0,.18)),-5)
@scene(781.5,782.7)
class Purple2(PurpleW):
    def world(s,t,r):s.go(t,r,2640+(t-781.5)*66,[(781.4,(-9,9.5,-9)),(782.8,(-13,3.2,2.5))],[(781.4,(2,0,0)),(782.8,(8,1.0,0))],2705,'SECTOR 2','s2',1)
    def over(s,t,g,r):t>781.9 and g.slab('PURPLE',1400,240,190,'#e08cff',stampk(t,781.92),5,ink=22,depth=(12,15));t>782.24 and g.slab('SECTOR 2',1370,410,110,'#ffffff',back(pr(t,782.26,.18)),5)
trans(782.7,'whip',.24,dir=-1)
class T9:
    """Turn 9, the long banked left-hander. the inside (left) has a red and white kerb"""
    def geo(s,t):return 3440+(t-782.7)*33
    def lv(s,t):return lerp(.6,-5.0,eio(pr(t,784.0,.75)))
    def vq(s,t):return s.geo(t)+lerp(19,8.4,eo(pr(t,782.7,2.4)))
    def cars(s,t,r,pl=0.):q=s.geo(t);vx=s.vq(t);car(r,TK.M(vx,s.lv(t),yaw=.10*math.sin(pr(t,784.0,.75)*math.pi)),'RBR',3,driver='VER',dist=vx,tyre='hard',steer=.18);ferr(r,TK.M(q,pl),q,steer=.18);return q,vx
    def lock(s,t,r,vx,k):
        """a padlock the size of a fridge, bolted between his car and the kerb"""
        B=TK.M(vx-.2,-6.62);d=lerp(1.9,0,k);P_rbox(r,B@T(0,.62,0),.42,.95,.92,YEL,.10);P_cyl(r,B@T(-.215,.66,0)@RZ(math.pi/2),.12,.03,INK);P_box(r,B@T(-.225,.46,0),.03,.26,.10,INK);r.tube([(0,1.0,-.28),(0,1.55+d*.35,-.28),(0,1.80+d*.35,0),(0,1.55+d*.35,.28),(0,1.0+d*.35,.28)],.085,'#d5dbe6',B)
        for i in range(4):r.tube([(1.3-i*.8,.55,.40),(1.0-i*.8,.62,.62)],.05,'#d5dbe6',B)
@scene(782.7,784.2)
class NoGapA(T9):
    """Max sees him coming and dives for the inside"""
    def world(s,t,r):
        q=s.geo(t);vx=s.vq(t);M=TK.M(vx);cgo(r,M,[(782.6,(10.5,3.0,4.6)),(784.3,(8.2,1.6,-.6))],[(782.6,(-5,1.0,0)),(784.3,(-3.0,1.0,-1.6))],t,46);night(r,vx,M,t=t,sun=(.45,.7,-.5),radius=13,center=xf(M,(-3,0,-1)),stands='R',ah=250,be=120);s.cars(t,r)
    def over(s,t,g,r):
        if t>783.42:g.slab('TURN 9',430,280,150,'#ffffff',back(pr(t,783.42,.2)),-5)
@scene(784.2,785.35)
class Lock(T9):
    """clunk"""
    def world(s,t,r):
        q=s.geo(t);vx=s.vq(t);M=TK.M(vx);cgo(r,M,[(784.1,(-4.6,2.3,-9.0)),(785.4,(-3.4,1.4,-7.9))],[(784.1,(.3,.8,-5.6)),(785.4,(.1,.75,-6.1))],t,46);night(r,vx,M,t=t,sun=(-.45,.7,-.5),radius=11,center=xf(M,(0,0,-5)),stands='R',ah=250,be=120);s.cars(t,r);s.lock(t,r,vx,eio(pr(t,784.86,.10)))
    def over(s,t,g,r):
        if t>784.9:g.star(1390,300,120,205,11,YEL,ink=9);g.text('CLUNK',1390,332,82,RED,'bang','c')
@scene(785.35,788.15)
class NoGapB(T9):
    """a car is 2.0 m wide. the gap is not."""
    def world(s,t,r):
        q=s.geo(t);M=TK.M(q);cgo(r,M,[(785.3,(-5.5,2.6,-1.8)),(786.4,(-5.6,3.6,-4.6)),(788.3,(-4.4,3.0,-5.6))],[(785.3,(6,.8,-2.5)),(786.4,(7.4,.3,-5.4)),(788.3,(7.8,.35,-6.0))],t,46);night(r,q,M,t=t,radius=12,center=xf(M,(4,0,-3)),stands='R',ah=250,be=60,st=False);_,vx=s.cars(t,r,lerp(0,-4.6,eio(pr(t,785.4,1.1))));s.lock(t,r,vx,1.)
    def over(s,t,g,r):
        k=back(pr(t,785.65,.25))
        if k>.01:
            with g.at(1420,320,k,2):
                g.rect(-370,-190,740,350,CREAM,1,18,8,sh=13);g.text('CAR',-330,-106,56);g.rect(-160,-152,480,60,RED,1,8,6);g.text('2.0 m',80,-107,46,'#ffffff',al='c');g.text('GAP',-330,-10,56);g.rect(-160,-56,lerp(0,264,eo(pr(t,785.95,.25))),60,TEAL,1,8,6);t>786.1 and g.text('1.1 m',-28,-11,46,al='c')
                if t>786.8:g.stamp('NOPE',40,98,92,RED,stampk(t,786.85),-4)
@scene(788.15,789.66)
class TapTap:
    """macro: one boot, two polite taps"""
    def world(s,t,r):
        r.skyc('#3a22c0','#ff5fc0');r.light(sun=(-.5,.75,.6),shade=(.46,.36,.8),rim=.3,rimc=(.2,.8,1),center=(0,.6,0),radius=3);P_box(r,T(0,-.1,0),9,.2,6,'#c4161d');P_box(r,T(1.5,1.4,0),.2,3.4,6,'#8f1218')
        d=0
        for x in(788.55,789.02):q=(t-x)/.3;d+=math.sin(max(0,min(1,q))*math.pi)
        pedal(r,.30*d);r.cam((-.9-.2*(t-788),1.75,4.3-.45*(t-788)),(-.2,.95,0),40)
    def over(s,t,g,r):
        for x,w,px,py in((788.62,'TAP',560,300),(789.1,'TAP',1330,360)):
            if t>x:
                with g.at(px,py,back(pr(t,x,.14)),-7 if px<900 else 6):g.star(0,0,120,205,11,YEL if px<900 else '#ffffff',ink=9);g.text(w,0,36,100,RED,'bang','c')
def pedal(r,a,col='#d5dbe6'):
    H=T(1.2,2.0,0)@RZ(-a);P_box(r,H@T(-.32,-.55,0)@RZ(-.45),.12,1.5,.2,col);P_rbox(r,H@T(-.68,-1.15,0)@RZ(-.35),.14,.72,1.0,'#24222b',.04);[P_box(r,H@T(-.76,-1.38+i*.16,0)@RZ(-.35),.03,.07,.84,YEL) for i in range(4)]
    f=xf(H,(-.86,-1.18,0));ank=np.array([f[0]-1.15,f[1]-.30,0]);r.tube([(-5,2.2,.1),(-3.4,1.7,.05),ank+[-.1,.42,0]],[.55,.46,.36],RED);r.tube([ank+[-.12,.35,0],ank+[-.05,.0,0],ank+[.4,.06,0],f+[-.16,.12,0]],[.36,.36,.30,.24],'#17131c');P_box(r,T(*(ank+[.42,-.30,0]))@RZ(.25),1.25,.09,.42,'#ffffff')
@scene(789.66,797.0)
class TwoWheels:
    """THE move, on the red and white kerb inside Turn 9. The camera rolls with him, so he stays level and the world falls over."""
    def st(s,t):
        slow=lambda x:x if x<791.7 else 791.7+(min(x,795.6)-791.7)*.42+max(0,x-795.6);T_=slow(t)-789.66;q=3545+T_*31;a=1.48*eio(pr(t,789.75,1.1))*(1-ei(pr(t,796.02,.32)));o=lerp(-7.5,7.0,ss(pr(t,790.6,5.4)));return q,a,o
    def world(s,t,r):
        q,a,o=s.st(t);M=TK.M(q);kr=eio(pr(t,792.5,1.0))*(1-eio(pr(t,795.0,.8)));roll=a*kr*.98;sh=max(0,1-(t-796.32)*3.2)*(t>796.32);jx,jy=noise(t*38)*.10*sh,noise(t*38,4)*.14*sh
        c=np.array(spline(t,[(789.5,(-9.0,1.5,-13.4)),(791.4,(-6.0,1.3,-14.0)),(792.8,(9.0,1.35,-6.5)),(794.4,(12.2,1.5,-6.0)),(795.3,(14.4,1.45,-8.6)),(796.0,(12.6,1.4,-11.6)),(797.2,(12.2,1.1,-11.6))]));g_=spline(t,[(789.5,(-7.6,1.35,-7.4)),(791.4,(-5.4,1.45,-6.8)),(792.8,(-.2,1.05,-6.2)),(794.6,(.8,1.05,-6.1)),(796.0,(4.2,.9,-6.6)),(797.2,(5.6,.8,-7.2))]);r.cam(xf(M,c+[0,jy,jx]),xf(M,g_),lerp(46,36,kr),roll=roll);s.roll=roll
        night(r,q,M,t=t if t<791.7 else t*.4,sun=(.45,.75,-.55),radius=10,ah=260,be=110,center=xf(M,(o*.5,.5,-6)),stands='R');car(r,TK.M(q,-5.0),'RBR',3,driver=None,dist=q,tyre='hard',steer=.18)
        VM=TK.M(q,-5.0);yaw=max(0,min(1.2,1.5-abs(o)*.4))*pr(t,791.5,1.0);helmet(r,VM@T(.02,1.01,0)@RY(yaw),**HELM['VER'],id=66,scale=1.02)
        F=TK.M(q+o,-7.55)@RX(a)@T(0,0,-.98);ferr(r,F,q+o)
        if .3<a:sparks(r,t*(.45 if 791.7<t<795.6 else 1),xf(F,(-1.6,.05,.98)),rel(M,(-1,.12,-.10)),26,3,YEL,1.5)
        if t>796.3:
            for i in range(14):ph=pr(t,796.3+i*.012,.7);ph<1 and P_smoke(r,xf(TK.M(q+o,-6.2),(-2.6+i*.4,.12+ph*.5,(1 if i%2 else -1)*(1.0+ph*1.5))),(.14+ph*.5)*(1-ph*.5),'#e9dcff',i)
            sparks(r,t,xf(F,(-1.6,.1,-.9)),rel(M,(-1,.3,-.2)),20,9,'#ffffff',1.6)
    def over(s,t,g,r):
        ro=math.degrees(getattr(s,'roll',0))
        if 790.3<t<791.75:g.slab('TWO WHEELS',960,220,170,YEL,stampk(t,790.75) if t>790.75 else 0,-3)
        if 792.2<t<796.2:
            with g.at(400,330,1,ro*.10):g.rect(-250,-150,500,300,CREAM,1,18,8,sh=12);g.text('CAR (SIDEWAYS)',0,-88,44,al='c');g.rect(-170,-60,264,56,RED,1,8,6);g.text('1.0 m',-38,-17,42,'#ffffff',al='c');g.text('GAP',-228,64,40,al='l');g.rect(-120,22,320,56,TEAL,1,8,6);g.text('1.1 m',44,65,42,al='c');t>793.4 and g.text('FITS.',0,128,52,GREEN,al='c')
        if 794.0<t<795.4:p=r.project(TK.P(s.st(t)[0],-5.0,1.3));g.bubble('...hi.',p[0]+330,p[1]+40,60,back(pr(t,794.1,.2)),(-170,-30))
        if 796.32<t<796.6:g.fill('#ffffff',.5*(1-(t-796.32)/.28))
        if t>796.34:
            with g.at(1560,300,back(pr(t,796.34,.14)),7):g.star(0,0,140,245,13,'#ffffff',ink=10);g.text('SLAM',0,34,100,RED,'bang','c')
@scene(797.0,799.75)
class Ahead:
    def world(s,t,r):
        u=t-797;q=3752+u*42;M=TK.M(q);v=lerp(-3.4,-11.5,eo(u/2.4));cgo(r,M,[(796.9,(9.5,.75,-5.4)),(799.9,(8.0,1.25,-3.2))],[(796.9,(-1.4,.95,-.5)),(799.9,(-1.4,.95,-.5))],t);night(r,q,M,t=t,sun=(.55,.7,-.45),radius=12,ah=200,be=200);ferr(r,TK.M(q,-1.8,yaw=.10*math.exp(-u*3)*math.sin(u*16)),q);car(r,TK.M(q+v,2.2),'RBR',3,driver='VER',dist=q,tyre='hard');sparks(r,t,xf(M,(-2.6,.1,-1.8)),rel(M,(-1,.2,0)),16)
    def over(s,t,g,r):
        if t>798.6:g.slab('P1',1440,300,320,YEL,stampk(t,798.66),-6,ink=26,depth=(15,18))
        g.speed(960,560,t,34,'#ffffff',.45,640)
OFF=[dict(outfit='suit',c1='#27408f',c2=RED,hair='side',hairc='#c9c9d2'),dict(outfit='suit',c1='#5a3fb0',c2=YEL,hair='bald'),dict(outfit='suit',c1='#2f7d6a',c2='#ffffff',hair='puff',hairc='#3a2618')]
trans(799.75,'slide',.3,dir='u')
class Stew:
    PG=['RULE 1','RULE 27','RULE 164','RULE 398','RULE 511','RULE 742']
    def __init__(s):
        def pg(i):
            def f(g):
                g.text(s.PG[i],256,96,64,RED,al='c')
                for k in range(9):g.rect(50,150+k*46,412-rnd(i*9+k)*170,20,'#c9c2b0',1,6)
            return f
        s.p=[tex(f'a5_pg{i}',512,640,pg(i),'#fffdf5') for i in range(6)]
        s.b=tex('a5_blank2',512,640,lambda g:(g.text('RULE 743',256,84,54,RED,al='c'),g.text('TWO WHEELS,',256,170,58,al='c'),g.text('TURN 9',256,236,58,al='c'),g.text('(this page',256,420,54,GREY,'bar',al='c'),g.text('left blank)',256,480,54,GREY,'bar',al='c')),'#fffdf5');s.bk=tex('a5_rb',512,640,lambda g:(g.text('RULE',256,240,130,'#ffffff',al='c'),g.text('BOOK',256,370,130,'#ffffff',al='c')),'#1b2350');s.sg=sign('THE STEWARDS','#ffffff','#1b2350',1024,128)
        s.fn=tex('a5_fine',512,640,lambda g:(g.text('RULE 743',256,84,54,RED,al='c'),g.text('TWO WHEELS,',256,170,58,al='c'),g.text('TURN 9',256,236,58,al='c'),g.text('(this page',256,420,54,GREY,'bar',al='c'),g.text('left blank)',256,480,54,GREY,'bar',al='c'),g.stamp('FINE.',256,350,120,GREEN,1,-10)),'#fffdf5')
        im=cv2.imread(ROOT+'/data/replay.png');im=np.zeros((512,1024,3),np.uint8) if im is None else im  # scripts/make_replay.py draws it
        a=np.zeros((512,1024,4),np.uint8);a[...,:3]=cv2.resize(im,(1024,512),interpolation=cv2.INTER_AREA);a[...,3]=255;from kit import tex_from;s.rp=tex_from(np.ascontiguousarray(a))
    def room(s,r,c=(0,1,0)):
        r.skyc('#ff7ab0','#ffc26b');r.light(sun=(-.4,.8,.6),shade=(.62,.44,.72),center=c,radius=6);P_box(r,T(0,-.05,0),24,.1,16,'#ff9a5c',id=250);P_box(r,T(0,3,-2.9),24,8,.2,'#ff6f9a',id=251)
        for x in(-5.2,-3.9,3.9,5.2):P_box(r,T(x,3,-2.78),.16,8,.05,'#ff8fb2',id=251)
        P_box(r,T(0,.21,-.9),6,.42,1.4,'#c9476f');P_rbox(r,T(0,.46,.7),5.4,.92,1.3,'#ffffff',.05)
    def men(s,r,t,moods,hands=None,hr=None,lean=0.,yaw=-math.pi/2):
        for i,o in enumerate(OFF):fig(r,T(-1.5+i*1.5,.42,-.75)@RY(yaw),mood=moods[i],**o,hands=hands(i) if hands else ((.5,1.0,-.22),(.5,1.0,.22)),hr=hr(i) if hr else (0,0,0),lean=(lean,0,0))
    def book(s,r,t,L,R_,y=0.,a=.42,flip=None,z=.72):
        B=T(0,1.24+y,z)@RX(a);P_box(r,T(0,1.02+y,z-.27),.5,.34,.3,'#1b2350');P_box(r,B@T(-.72,.05,0),1.4,.1,1.7,'#1b2350');P_box(r,B@T(.72,.05,0),1.4,.1,1.7,'#1b2350');P_board(r,B@T(.70,.112,0)@RX(-math.pi/2),1.3,1.62,R_);P_board(r,B@T(-.70,.112,0)@RX(-math.pi/2),1.3,1.62,L)
        if flip:
            for j in range(2):a_=((t-flip)*4.2+j*.5)%1*math.pi;P_board(r,B@T(0,.13,0)@RZ(a_)@T(.66,0,0)@RX(-math.pi/2),1.3,1.62,s.p[(int((t-flip)*4.2)+j)%6])
        return B
@scene(799.75,803.6)
class Stew1(Stew):
    """they watch the replay. they watch it again. they turn round."""
    def world(s,t,r):
        s.room(r);P_screen(r,T(0,3.0,-2.72),4.7,2.35,s.rp,frame='#24222b',glow=False);tn=[eio(pr(t,801.3+i*.28,.4)) for i in range(3)]
        for i,o in enumerate(OFF):fig(r,T(-1.5+i*1.5,.42,-.75)@RY(lerp(math.pi/2,-math.pi/2,tn[i])),mood=['shock','scream','worried'][i],**o,hands=((lerp(.06,.24,tn[i]),lerp(.7,1.52,tn[i]),lerp(-.34,-.24,tn[i])),(lerp(.06,.24,tn[i]),lerp(.7,1.52,tn[i]),lerp(.34,.24,tn[i]))))
        r.cam(spline(t,[(799.6,(0,2.7,2.6)),(801.0,(.2,2.6,3.6)),(803.7,(.7,2.3,5.4))]),spline(t,[(799.6,(0,2.8,-2)),(801.0,(0,2.4,-1)),(803.7,(0,1.85,0))]),44)
    def over(s,t,g,r):
        if t<803.45:g.bubble('ZERO chance the FIA lets that stand.',420,250,58,back(pr(t,799.98,.22)),(-300,-140),YEL,maxw=500)
@scene(803.6,807.0)
class Stew2(Stew):
    """one very big book"""
    def world(s,t,r):
        s.room(r);y=lerp(5,0,bounce(pr(t,803.62,.42)));j=max(0,1-(t-803.8)*4)*(t>803.75)*.12;s.men(r,t,['sweat','worried','sweat'],hr=lambda i:((1-i)*.45,-.3,0),lean=.12);op=t>804.35;s.book(r,t,s.p[(int(max(0,t-804.4)*4.2)+5)%6],s.p[int(max(0,t-804.4)*4.2+1)%6],y,flip=804.4) if op else None
        if not op:B=T(0,1.24+y,.72)@RX(.42);P_box(r,T(0,1.02+y,.45),.5,.34,.3,'#1b2350');P_box(r,B@T(0,.09,0),1.4,.18,1.7,'#1b2350');P_board(r,B@T(0,.19,0)@RX(-math.pi/2),1.35,1.66,s.bk)
        r.cam(spline(t,[(803.5,(-1.6,2.3+j,4.4)),(805.0,(-.3,3.3+j,3.7)),(807.1,(1.3,3.6,2.6))]),spline(t,[(803.5,(0,1.5,0)),(805.0,(0,1.3,.4)),(807.1,(.3,1.2,.6))]),42)
@scene(807.0,809.3)
class Stew3(Stew):
    """the one page that matters"""
    def world(s,t,r):
        s.room(r,(0,1.2,.7));B=s.book(r,t,s.p[5],s.b);x=.70+.34*math.sin((t-807)*2.1-.6);z=-.42+.75*eio(pr(t,807.2,1.5));G=B@T(x,.34,z);tor=mesh('a5_lens',lambda b:(b.torus(.34,.035,RX(math.pi/2),'A') if 0 else b.tube([(.34*math.cos(a),0,.34*math.sin(a)) for a in np.linspace(0,2*math.pi,25)],.035,'A'),b.tube([(.30,0,.30),(.75,.0,.75)],.05,'B')));r.draw(tor,G,YEL,'#8f1218');P_cyl(r,G@T(0,-.01,0),.33,.015,'#bfeaff',alpha=.30);r.tube([xf(G,(.86,.10,.92)),xf(G,(1.2,.28,1.45)),xf(G,(1.6,.6,2.4))],[.125,.135,.17],'#27408f');r.tube([xf(G,(.78,.07,.81)),xf(G,(.88,.11,.95))],[.145,.145],'#ffffff');P_sphere(r,G@T(.68,.03,.70)@RY(-math.pi/4)@S(1.25,.8,.95),.150,SKIN[0],id=88);[r.tube([xf(G,(.60+j*.062-.085,.05,.60+j*.062+.085)),xf(G,(.60+j*.062-.02,.115,.60+j*.062+.02)),xf(G,(.60+j*.062+.085,.05,.60+j*.062-.085))],[.036,.040,.036],SKIN[0],id=88) for j in range(4)]
        r.cam(spline(t,[(806.9,(1.0,3.3,2.2)),(809.4,(.75,2.6,1.95))]),spline(t,[(806.9,(.6,1.2,.7)),(809.4,(.70,1.2,.74))]),40)
    def over(s,t,g,r):
        if t>808.3:g.slab('NOTHING.',400,560,130,'#ffffff',stampk(t,808.36),-5)
@scene(809.3,812.0)
class Stew4(Stew):
    """logic"""
    def world(s,t,r):
        k=lambda i:back(pr(t,809.5+i*.2,.3))*(1-pr(t,810.75,.3));s.room(r);s.men(r,t,['neutral','smug','happy'],hands=lambda i:((lerp(.5,.18,k(i)),lerp(1.0,1.16,k(i)),lerp(-.22,-.52,k(i))),(lerp(.5,.18,k(i)),lerp(1.0,1.16,k(i)),lerp(.22,.52,k(i)))),hr=lambda i:(((1-i)*.7 if t<810.6 else 0),0,.12*math.sin(t*3+i)*(t<810.6)));dn=t>811.2;s.book(r,t,s.p[5],s.fn if dn else s.b)
        q=ei(pr(t,810.95,.25))*(1-eo(pr(t,811.32,.3)));B=T(0,1.24,.72)@RX(.42);S_=B@T(.70,lerp(3.2,.15,q),-.05)
        if .01<q:P_rbox(r,S_@T(0,.08,0),.62,.16,.34,'#24222b',.04);P_cyl(r,S_@T(0,.16,0),.07,.5,GREEN);P_sphere(r,S_@T(0,.72,0),.13,GREEN)
        r.cam(spline(t,[(809.2,(-.9,2.0,4.6)),(811.0,(.1,2.5,4.0)),(812.1,(.45,2.7,3.4))]),spline(t,[(809.2,(0,1.8,-.3)),(811.0,(.1,1.65,0)),(812.1,(.35,1.5,.3))]),42)
@scene(812.0,813.75)
class Stew5(Stew):
    """case closed"""
    def world(s,t,r):
        s.room(r);nod=lambda i:(.0,-.16*abs(math.sin((t-812)*5+i*.5)),0);s.men(r,t,['smug','smug','smug'],hands=lambda i:((.34,.98,-.10),(.36,1.06,.10)) if i!=1 else ((.44,1.12,-.42),(.44,1.12,.42)),hr=nod);P_board(r,T(0,1.62,-.20)@RY(0),1.0,.0001+1.25*0+.0001,s.fn) if 0 else None;F=T(0,1.18,-.26);P_box(r,F@T(0,.0,-.02),1.04,1.0,.03,'#1b2350');P_board(r,F@T(0,0,.012),.98,.95,s.fn);r.cam((lerp(.25,-.15,ss((t-812)/1.8)),1.9,lerp(3.5,3.1,ss((t-812)/1.8))),(0,1.62,-.4),40)
    def over(s,t,g,r):
        if t>812.05:g.bubble("That's so dumb.",1500,230,70,back(pr(t,812.1,.18)),(290,-130),YEL,maxw=620)
trans(813.75,'whip',.3,dir=1)
@scene(813.75,816.35)
class Tow:
    """a massive tow, with an actual tow rope, under the hotel"""
    def world(s,t,r):
        u=t-813.75;q=4262+u*42;M=TK.M(q);r.cam(xf(M,spline(t,[(813.6,(-2,2.0,-8.4)),(815.2,(-4.6,2.3,-7.8)),(816.4,(3.0,2.2,-8.2))])),xf(M,spline(t,[(813.6,(-3,.9,1)),(815.2,(-4.6,.9,1)),(816.4,(-3.2,.9,1))])),46);env(r,4.,radius=13,sun=rel(M,(-.4,.7,.6)));nsky(r);r.light(sun=rel(M,(-.4,.7,.6)),sunc=(1.12,1.08,1.10),shade=(.50,.43,.88),rim=.3,rimc=(1,.6,.9),radius=13);road5(r,q,300,120);hotel(r,4240,t,5,32)
        sd=ei(pr(t,815.75,.75));vx=q+lerp(-9.6,-1.6,sd);V=TK.M(vx,lerp(1.0,2.0,sd));F=TK.M(q,lerp(1.0,-1.2,eio(pr(t,815.6,.7))));ferr(r,F,q,steer=.1);car(r,V,'RBR',3,driver='VER',dist=vx,tyre='hard',steer=.1);k=back(pr(t,814.3,.25));off=pr(t,815.75,.25)
        if k>.05 and off<1:a=xf(F,(-2.85,.45,0));b=xf(V,(3.05,.35,0));m=(a+b)/2-[0,.18+.1*math.sin(t*9)+off*.6,0];r.tube([a,a+(m-a)*k,a+(b-a)*k*(1-off*.7)],.07,YEL);P_sphere(r,T(*a),.14,'#d5dbe6');k>.9 and off<.05 and P_sphere(r,T(*b),.14,'#d5dbe6')
    def over(s,t,g,r):
        if 814.4<t:g.slab('TOW',430,280,210,YEL,stampk(t,814.9) if t>814.9 else 0,-6)
@scene(816.35,819.1)
class FinalCorner:
    """side by side through the last corner, a real one"""
    def world(s,t,r):
        u=t-816.35;q=4862+u*42;M=TK.M(q);cgo(r,M,[(816.3,(9.6,1.1,-4.8)),(817.6,(10.4,1.5,.5)),(819.2,(8.0,1.0,3.4))],[(816.3,(0,.9,.2)),(819.2,(0,.9,0))],t);night(r,q,M,t=t,sun=(.55,.7,.45),radius=12,ah=200,be=170,stands='L');d=.35*math.sin(t*3.2);ferr(r,TK.M(q+d*.6,1.35,yaw=-.02),q,steer=-.2);car(r,TK.M(q-d*.6,-1.35,yaw=.015),'RBR',3,driver='VER',dist=q,tyre='hard',steer=-.2);t>817.4 and sparks(r,t,xf(M,(0,.3,0)),rel(M,(-1,.3,0)),14)
    def over(s,t,g,r):
        if t>817.3:g.slab('DEAD LEVEL',960,220,140,'#ffffff',back(pr(t,817.35,.22)),-2)
        if t>818.0:g.slab('FINAL CORNER',960,360,96,YEL,back(pr(t,818.12,.2)),-2)
@scene(819.1,821.45)
class SparksFly:
    """slow motion: carbon hangs in the air like confetti"""
    def world(s,t,r):
        u=t-819.1;q=5000+u*9;M=TK.M(q);r.cam(xf(M,(lerp(6.8,5.4,ss(u/2.3)),lerp(.7,1.5,ss(u/2.3)),lerp(-1.4,1.6,ss(u/2.3)))),xf(M,(.6,.85,0)),46);night(r,q,M,t=t*.2,sun=(.55,.7,.45),radius=8,ah=170,be=60);F=TK.M(q,-1.12,yaw=.01);V=TK.M(q+.25,1.12);ferr(r,F,q);car(r,V,'RBR',3,driver='VER',dist=q,tyre='hard')
        for i in range(60):
            a=rnd(i)*6.28;e=rnd(i,1)*1.3;v=(.6+rnd(i,2)*3.4)*(.35+u*.42);p=xf(M,(1.6-rnd(i,4)*3.4+math.cos(a)*v*.7,.35+math.sin(e)*v*.75-.12*u*u,math.sin(a)*v*.55));shard(r,T(*p)@RX(i+u*1.4)@RY(i*2+u),.14+.2*rnd(i,5),SHC[i%6])
        for i in range(40):a=rnd(i,9)*6.28;v=.3+u*1.1*rnd(i,8)+rnd(i,7)*1.6;p=xf(M,(1.75+math.cos(a)*v,.3+abs(math.sin(a))*v*.8,(rnd(i,6)-.5)*1.4*v));P_box(r,T(*p)@RZ(a),.20,.03,.03,YEL if i%2 else '#ffffff',flags=UNLIT|NOSHADOW)
@scene(821.45,823.3)
class Visor1:
    """in the cockpit, wheel to wheel, one hand off the wheel"""
    def world(s,t,r):
        u=t-821.45;q=5025+u*14;M=TK.M(q,-1.12);a=ss(u/1.9);r.cam(xf(M,(lerp(2.5,1.75,a),lerp(1.72,1.42,a),lerp(-1.75,-1.05,a))),xf(M,(.06,1.0,.03)),lerp(36,31,a));night(r,q,t=t,sun=(.6,.7,-.45),radius=7,center=xf(M,(0,1,0)),ah=180,be=90);v=.34*(1-eio(pr(t,822.54,.16)));ferr(r,M,q,slim=True,vopen=v);car(r,TK.M(q-.5+.2*math.sin(t*2.4),1.12),'RBR',3,driver='VER',dist=q,tyre='hard')
        k=eo(pr(t,821.6,.45));vy=1.0+.02+.17*math.sin(v*1.2)*1.1;h=np.array([lerp(.55,.205,k),lerp(.80,vy+.055,k),lerp(-.22,-.10,k)]);r.tube([(-.05,.72,-.30),(.20,.84,-.60),(.40,1.06,-.42),(h[0]+.05,h[1]-.02,h[2]-.08)],[.075,.072,.062,.05],RED,M);H=T(*(h+[.03,.0,-.05]));r.draw(mesh('hand'),M@H@RY(2.2)@S(1.35),'#1b1b20');r.tube([h+[.03,.01,-.03],h],[.022,.018],'#1b1b20',M)
        W=M@T(.74,.80,0)@RZ(.35);P_rbox(r,W,.05,.17,.34,'#24222b',.02);[r.tube([(0,-.09,z),(.0,-.01,z*1.18),(0,.09,z)],.025,'#24222b',W) for z in(-.17,.17)];r.draw(mesh('hand'),M@T(.72,.82,.2)@S(1.2),'#1b1b20')
    def over(s,t,g,r):
        g.speed(960,520,t,30,'#ffffff',.4,640)
        if t>822.54:g.text('click',1340,300,100,'#ffffff','bang','l',ink=18)
@scene(823.3,825.0)
class Visor2:
    """the same thing at a thousand times the size: one millimetre"""
    def __init__(s):s.rl=tex('a5_rule2',256,1024,lambda g:[(g.line(256,92+i*140,120 if i%2==0 else 176,92+i*140,INK,14 if i%2==0 else 9),i%2==0 and g.text(str(i//2),78,112+i*140,74,al='c')) for i in range(7)]+[g.text('mm',84,990,56,RED,al='c')],YEL)
    def world(s,t,r):
        r.skyc('#ff4f9a','#ffb0d0');r.light(sun=(-.5,.7,.7),shade=(.55,.42,.85),rim=.6,rimc=(.3,.9,1),center=(0,0,0),radius=4);r.fog('#ffb0d0',900,.3);gap=lerp(1.0,0,eio(pr(t,823.72,.14)))*1.093;j=.05*math.exp(-(t-823.86)*9)*math.sin(t*90) if t>823.86 else 0
        P_rbox(r,T(.6,-2.2,0),6.4,2.6,1.6,'#2b2b33',.22);P_rbox(r,T(.6,-.96,.05),6.4,.22,1.66,'#e8252b',.08);V=T(.6,-.85+gap+j,0);P_rbox(r,V@T(0,1.45,0),6.4,2.9,1.45,'#14141c',.24);P_rbox(r,V@T(1.2,1.5,.735),2.3,1.5,.06,'#7fe9ff',.03);P_rbox(r,V@T(0,.10,.05),6.4,.20,1.6,'#3a3a46',.06)
        P_board(r,T(-1.55,-.85+.0,.95),.95,3.8,s.rl) if 0 else P_board(r,T(-1.75,.76,1.0),.95,3.8,s.rl);gloveh(r,(1.2,-.85+gap+j+2.98,.1),(.35,.95,.25),1.25,up=(1,0,0),reach=3.4)
        r.cam((lerp(-.3,.0,ss((t-823.2)/1.8)),.35,lerp(6.4,5.6,ss((t-823.2)/1.8))),(0,.15,0),42)
    def over(s,t,g,r):
        g.text('VISOR  x1000',1870,90,50,'#ffffff','bar9','r',ink=14)
        if t<823.74 or t>823.9:pass
        if t>823.86:g.slab('1 mm',1500,800-0,190,YEL,stampk(t,823.88),-5)
@scene(825.0,826.75)
class Aero:
    """airflow, before and after"""
    def world(s,t,r):
        r.skyc('#1d0f96','#7c4dff');r.light(sun=(.2,.8,.6),shade=(.5,.44,.9),rim=.7,rimc=(.3,.9,1),center=(0,0,0),radius=3);r.fog('#7c4dff',900,.3);helmet(r,T(.25,0,0)@RY(math.pi)@S(5.2),id=60)
        for i in range(13):
            y=-1.15+i*.20;z=.55+.05*(i%3);pts=[]
            for x in np.linspace(-5.2,5.2,22):
                d=math.exp(-((x+.05)/1.35)**2);Y=y+(y+.12)*d*1.25/(abs(y)+.55)*.9;pts.append((x,Y,z+d*.55))
            ph=(t*1.9+i*.137)%1;c=['#7fe9ff','#ffffff','#22d8ff'][i%3];r.tube(pts,[.022]*len(pts),c,flags=NOSHADOW);j=int(ph*21);a=np.array(pts[j]);b=np.array(pts[min(21,j+2)]);r.tube([a,b],[.075,.02],c,flags=NOSHADOW|UNLIT)
        r.cam((lerp(-.5,.4,ss((t-825)/1.8)),.25,5.6),(0,.05,0),42)
    def over(s,t,g,r):
        with g.at(960,215,back(pr(t,825.02,.2)),-1):
            v=.001*eo(pr(t,825.12,.5));g.rect(-480,-110,960,200,'#14122e',1,20,8,sh=13);g.text('AERO GAIN',-440,18,58,'#7fe9ff','bar9');g.text(f'+{v:.3f}%',440,32,112,'#ffffff',al='r');g.rect(-440,50,880,20,'#2f2a66',1,8);g.rect(-440,50,4+5*pr(t,825.8,.4),20,GREEN,1,2)
@scene(826.75,828.0)
class Throttle:
    """plants it"""
    def world(s,t,r):
        k=ei(pr(t,827.1,.12));j=.05*noise(t*40)*(t>827.2);r.skyc('#ff8a2a','#ffd25a');r.light(sun=(-.5,.75,.6),shade=(.60,.36,.55),rim=.5,rimc=(1,.9,.4),center=(0,.6,0),radius=3);P_box(r,T(0,-.1,0),9,.2,6,'#c4161d');P_box(r,T(1.5,1.4,0),.2,3.4,6,'#8f1218');pedal(r,.02+.62*k,GREEN)
        if t>827.2:
            for i in range(14):ph=pr(t,827.2+i*.01,.5);0<ph<1 and P_smoke(r,(.35+rnd(i)*.5+ph*.4,.25+rnd(i,1)*1.2+ph*.5,(rnd(i,2)-.5)*2.2),(.08+ph*.22)*(1-ph*.6),'#fff0c2',i)
        r.cam((-.7+j,1.5+j,lerp(4.5,3.7,ss(pr(t,826.7,1.3)))),(-.15,1.0,0),42)
    def over(s,t,g,r):
        if t>827.2:g.slab('FLAT OUT',520,790,150,'#ffffff',stampk(t,827.22),-4,ink=24,depth=(13,16));g.speed(960,560,t,44,'#ffffff',.6,600,14)
        if t>827.75:g.fill('#ffffff',.9*ei(pr(t,827.75,.24)))
QF=5150
def near_(t):return t<829.25
@scene(828.0,832.85)
class PhotoFinish:
    """three strobed panels, then total stillness"""
    T0=829.62
    def world(s,t,r):
        M=TK.M(QF);tt=min(t,s.T0);x=(tt-s.T0)*62;V=TK.M(QF-3+x);near=t<829.25;c=spline(t,[(827.9,(9,1.0,-7)),(829.4,(4.5,.9,-7.6)),(829.7,(.4,3.0,-8.4)),(832.9,(-.4,3.6,-7.4))]);r.cam(xf(M,c),xf(M,spline(t,[(827.9,(-14,1,0)),(829.4,(-3,.8,0)),(829.7,(-1.9,.6,.1)),(832.9,(-2.3,.55,.4))])),lerp(44,42,ss(pr(t,829.7,3.0))))
        if near:r.cam(xf(V,spline(t,[(827.9,(7.6,.8,-5.0)),(829.3,(9.0,1.5,4.4))])),xf(V,(-.6,.85,0)),46,roll=.03*noise(t*30))
        night(r,QF,M,t=tt,radius=11,center=xf(V if near else M,(-1,0,0)),sun=(.5,.75,-.4) if near else (-.4,.75,-.6),ah=150,be=260 if near else 190);finish_line(r,QF)
        ferr(r,TK.M(QF-3.12+x+.20,-1.7),QF+x);car(r,TK.M(QF-3.12+x-2.40,1.75),'RBR',3,driver='VER',dist=QF+x,tyre='hard')
    def over(s,t,g,r):
        if t<s.T0:
            if near_(t):g.speed(960,540,t,44,'#ffffff',.6,600,12)
            elif int((t-828)*9)%3==2:desat(g,.6,tint=(1.0,.7,1.25))
        else:
            if t<829.75:g.fill('#ffffff',.8*(1-(t-s.T0)/.13))
            desat(g,.42*pr(t,829.65,.3),tint=(1.12,.92,.98));X=r.project(TK.P(QF,-1.7,0))[0];g.line(X,0,X,1080,RED,5);g.rect(20,20,1880,1040,None,1,0,16,CREAM);g.text('PHOTO FINISH',1850,84,46,CREAM,'bar9','r',ink=13)
            if t>830.1:g.slab('0.042 s',960,205,200,YEL,stampk(t,830.16),0,ink=24,depth=(12,15))
            if t>831.2:g.text('(exactly one visor click)',960,372,56,'#ffffff','bar9','c',ink=15)
@scene(832.85,835.75)
class Champion:
    """start on the one calm helmet. pull back until the whole world is losing it, car and all"""
    def world(s,t,r):
        q=5190;by=.10*abs(math.sin((t-832.85)*8.2));y=lerp(1.02,1.50,back(pr(t,833.0,.45)))+by;M=TK.M(q);w=.05*math.sin((t-832.85)*8.2)
        cgo(r,M,[(832.8,(2.5,2.75,-.9)),(833.35,(3.6,2.7,-1.6)),(834.3,(10.8,2.3,-4.2)),(835.9,(13.2,3.3,-1.2))],[(832.8,(.0,2.5,0)),(833.35,(.0,2.45,0)),(834.3,(-1.2,2.9,.2)),(835.9,(-1.6,3.3,.2))],t,44);night(r,q,M,t=t*1.6,sun=(.6,.7,-.4),radius=11,center=xf(M,(0,1,0)),ah=120,be=240,rim=.45)
        C=M@T(0,y,0)@RX(w);carh(r,C,16,0,'soft');helmet(r,C@T(.02,1.0,0)@RY(.0),**HELM['PAT'],id=77);r.tube([(-.05,.72,.30),(.16,.80,.46),(.30,1.04,.42)],[.075,.07,.055],RED,C);r.draw(mesh('hand'),C@T(.32,1.06,.42)@S(1.3),'#1b1b20');K=np.eye(4);K[:3,3]=xf(C,(.34,1.14,.43));P_cyl(r,K@T(0,-.012,0),.115,.016,'#ffffff');P_cup(r,K@S(1.5));steam(r,K,t)
        for i in range(10):
            x=[-2.45,-1.05,.15,1.0,2.35][i%5];sg=1 if i<5 else -1;hh=y+.10 if x not in(1.0,) else y+.12;fig(r,M@T(x,by*.75,sg*1.52)@RY(sg*math.pi/2),mood=['scream','happy','grin'][i%3],**dict(CREW,hair=['short','puff','side','bald','long'][i%5]),skin=i%5,headset='#24222b' if i%3==0 else False,hands=((.36,min(1.66,hh),-.16),(.36,min(1.66,hh),.16)),hr=(0,.25,0))
        for i in range(6):
            x=[-5.2,-4.4,4.4,5.4,-3.9,4.9][i];z=[-2.6,2.9,-3.2,2.4,-4.3,4.2][i];j=abs(math.sin(t*8+i*1.3))*.34;fig(r,M@T(x,j,z)@RY(math.sin(t*4+i)*.7+(0 if i%2 else .4)),mood='scream',**dict(CREW,hair=['puff','short','long'][i%3]),skin=(i*2)%5,hands=((.1,1.55,-.36),(.1,1.55,.36)))
        up=eo(pr(t,833.75,.55));L_=M@T(-9.5,lerp(-3.4,3.7,back(up,1.1)),0)@RY(math.pi/2)
        if up>0:letters(r,'WORLD',L_@T(0,2.35,0)@S(2.05,2.05,1.6),'#ffd021','#c4161d',.6);letters(r,'CHAMPION',L_@S(2.05,2.05,1.6),'#ffd021','#c4161d',.6)
        confetti(r,M@T(0,0,0),t,832.9,150,26,11,18,1.0)
        for i,(p,c) in enumerate((((-24,15,-13),YEL),((-26,17,10),PINK),((-22,20,0),'#7fe9ff'),((-28,14,17),GREEN),((-25,18,-20),ORANGE),((-24,21,7),YEL))):firework(r,M,t,833.2+i*.38,p,6.5,c)
    def over(s,t,g,r):
        if t<833.1:g.fill('#ffffff',.8*(1-pr(t,832.85,.18)))
        if 834.24<t<834.42:g.fill('#fff0b0',.22*(1-(t-834.24)/.18))
trans(835.75,'dots',.45)
class PodW:
    def set(s,r,t,c=(0,1.4,0),rad=9):
        r.skyc('#120a58','#6f38ee');r.light(sun=(-.4,.7,.7),sunc=(1.12,1.05,1.0),shade=(.52,.40,.84),rim=.35,rimc=(1,.7,.9),center=c,radius=rad);r.fog('#6f38ee',500,.5);P_box(r,T(0,-.05,0),60,.1,40,'#7c3cf0',flags=MATTEI,id=250);P_box(r,T(0,3.2,-3.4),16,6.4,.3,'#14b5a6',id=251);[P_box(r,T(-7.5+i*1.5,3.2,-3.24),.75,6.4,.06,'#22c9b8',id=251) for i in range(11)];P_screen(r,T(0,4.85,-3.2),8.6,1.1,sign('WORLD CHAMPION · HIMSELF',YEL,'#8f1218',1024,128),frame=YEL)
        P_podium(r,RY(-math.pi/2));[letters(r,n,T(x,y,.86)@S(.52,.52,1),INK,INK,.03) for n,x,y in(('1',0,.36),('2',1.75,.18),('3',-1.75,.04))]
    def trio(s,r,t,**k):
        M0=T(0,1.2,0)@RY(-math.pi/2);o=rob(r,M0,'race',**k)
        for sx,h_,cc in((1.75,.85,'VER'),(-1.75,.60,'ANT')):fig(r,T(sx,h_,0)@RY(-math.pi/2),head=cc,**(VERK if cc=='VER' else ANTK),hands=((.05,.6,-.32),(.05,.6,.32)),lean=(.22,0,0),hr=(0,-.25,0))
        P_trophy(r,T(-.56,1.2,.46)@S(.85),YEL);return o
@scene(835.75,839.3)
class Podium(PodW):
    """Hamilton sprays absolutely everything. the champion brought an umbrella"""
    def world(s,t,r):
        s.set(r,t);up=back(pr(t,836.55,.25));o=s.trio(r,t,hands=((.1,.72,-.34),(.24,lerp(.8,1.30,min(1,up)),.24)));h=o['handR'][:3,3]
        r.tube([h+[0,-.18,0],h+[.0,.86,.0]],.022,'#24222b');rr=.92*up+.05;r.draw(mesh('a5_umb',lambda b:b.lathe([(1.,0),(.86,.16),(.6,.30),(.3,.38),(.02,.41)],12,['A','B','A','B'],0)),T(h[0],h[1]+.62+.0,h[2])@RX(.16)@S(rr,rr*.9,rr),'#24222b','#3a3a46')
        a=math.sin(t*2.6);H=T(1.35,0,2.55)@RY(math.pi/2+.62+.10*a);jm=abs(math.sin(t*7))*.14;L_=fig(r,H@T(0,jm,0),head='HAM',**BC,glove='#1b1b20',hands=((.40,1.18,-.05),(.44,1.05,.07)));p=(L_['handL'][:3,3]+L_['handR'][:3,3])/2;tg=np.array([.62+.25*a,3.0,.25]);d=tg-p;d/=np.linalg.norm(d);bottle(r,look(p,p+d)@RZ(-math.pi/2));m=p+d*.36
        if t>836.62:spray(r,m,(tg-m)*1.25+np.array([0,1.2,0]),t,80,1.,3,g_=2.4)
        if t>836.9:
            for i in range(34):
                ph=(t*1.5+rnd(i))%1;an=rnd(i,2)*6.283;P_sphere(r,T(h[0]+math.cos(an)*(.55+ph*1.0),h[1]+.92+ph*.55-ph*ph*2.3,h[2]+math.sin(an)*(.55+ph*1.0)),.022+.02*rnd(i,4),'#ffffff',flags=NOSHADOW)
        confetti(r,I4,t,835,60,14,7,7,.62,5);r.cam(spline(t,[(835.6,(-1.4,1.7,6.6)),(837.4,(.5,2.1,6.2)),(839.4,(1.5,2.6,5.4))]),spline(t,[(835.6,(0,2.0,0)),(837.4,(.2,2.1,.2)),(839.4,(.2,2.3,.2))]),42)
    def over(s,t,g,r):
        if t>836.9:g.name(t,837.0,839.2,'LEWIS HAMILTON','mentally: 8 titles',1890,262,YEL,'r')
        F=SEASON['rounds'][-1]['ptsAfter']
        for i,c in enumerate(('PAT','VER','ANT')):
            k=back(pr(t,837.3+i*.12,.25))*(1-pr(t,839.15,.12))
            if k>.01:
                with g.at(230,300+i*98,k):g.rect(-180,-44,360,84,YEL if i==0 else CREAM,1,10,6,sh=8);g.text(str(i+1),-148,16,44,al='c');g.text(c,-116,16,46);g.text(str(F[c]),160,18,50,al='r')
        k=back(pr(t,837.2,.25))*(1-pr(t,839.15,.12))
        if k>.01:
            with g.at(230,214,k):g.rect(-180,-34,360,64,INK,1,8);g.text('FINAL POINTS',0,14,42,YEL,'bar9','c')
@scene(839.3,840.42)
class Tears:
    """the chairman, filling two buckets"""
    def world(s,t,r):
        r.skyc('#ff8ac0','#ffd0e8');r.light(sun=(-.4,.7,.7),shade=(.6,.48,.82),center=(0,1,0),radius=4);r.fog('#ffd0e8',500,.4);P_box(r,T(0,-.05,0),40,.1,30,'#ff6fa8',flags=MATTEI,id=250);E=RY(-math.pi/2);o=fig(r,E,**dict(ELK),mood='sad',hands=((.30,1.02,-.22),(.30,1.02,.22)),hr=(0,.05,.10*math.sin(t*9)),lean=(.05,0,0));hd=o['head']
        for sg in(-1,1):
            B=T(sg*.62,0,.62);r.draw(mesh('a5_buck',lambda b:b.lathe([(0,.02),(.20,.02),(.27,.46),(.29,.46),(.29,.42)],18,['A','A','B','B'],0)),B,BLUE if sg>0 else TEAL,'#ffffff');P_cyl(r,B,.24,.24+.16*pr(t,839.3,1.2),'#7fd3ff');a=xf(hd,(.13,.02,-sg*.055));b=np.array([sg*.62,.38,.62]);m=(a+b)/2+[sg*.10,.42,.18];pts=[(1-q)**2*a+2*q*(1-q)*m+q*q*b for q in np.linspace(0,1,9)];r.tube(pts,[.022+.012*math.sin(t*22+i) for i in range(9)],'#7fd3ff',flags=NOSHADOW)
            for i in range(8):ph=(t*2.4+i/8)%1;P_sphere(r,T(b[0]+(rnd(i,int(t*2.4+i/8))-.5)*.5*ph,b[1]+.1+ph*.35-ph*ph*.4,b[2]+(rnd(i,int(t*2.4+i/8)+1)-.5)*.5*ph),.022,'#bfeaff',flags=NOSHADOW)
        r.cam((.25,1.35,lerp(3.5,3.1,pr(t,839.3,1.1))),(0,1.12,0),40)
@scene(840.42,843.65)
class Garage:
    """the whole garage, from the champion's shoulder"""
    def world(s,t,r):
        r.skyc('#ffb52e','#ffe28a');r.light(sun=(-.35,.75,-.5),shade=(.64,.44,.62),center=(0,1,2),radius=10);r.fog('#ffe28a',300,.5);P_box(r,T(0,-.05,4),60,.1,40,'#ff8a5a',flags=MATTEI,id=250);P_box(r,T(0,3,10.5),40,9,.3,RED,id=251);[P_box(r,T(-9+i*4.5,2.6,10.3),3.6,5.2,.2,['#ffd9a0','#ffc26b'][i%2],id=251) for i in range(5)]
        x0=lerp(-.7,.7,ss(pr(t,840.4,3.2)));rob(r,T(x0-.78,.95,-.6)@RY(math.pi/2+math.pi),'race',hands=((.10,.72,-.34),(.10,.72,.34)))
        for i in range(9):
            x=-4.6+i*1.15;z=3.0+1.15*(i%3);b=abs(math.sin(t*8.5+i*1.3));kk=back(pr(t,840.42+i*.03,.25))
            if i==4:   # one has fainted, one fans him
                F=T(1.05,.17,1.55)@RY(.10)@RZ(math.pi/2);fig(r,F,mood='dead',**dict(CREW,hair='short'),hands=((.05,.9,-.5),(.05,.9,.5)));continue
            if i==6:   # hugging a tyre
                M=T(x,b*.12,z)@RY(math.pi/2+.4*math.sin(t*4));fig(r,M,mood='happy',**dict(CREW,hair='puff'),skin=3,hands=((.46,.95,-.16),(.46,.95,.16)));wheel(r,M@T(.42,.98,0)@RY(math.pi/2),True);continue
            fig(r,T(x,b*.42*kk,z)@RY(math.pi/2+math.sin(t*5+i)*.7),mood=['scream','grin','happy'][i%3],**dict(CREW,hair=['short','puff','side','bald','long'][i%5]),skin=i%5,headset='#24222b' if i%2 else False,hands=((.12,1.56,-.36+.1*math.sin(t*9+i)),(.12,1.56,.36)))
        for i in range(5):ph=pr(t,840.9+i*.5,1.1);0<ph<1 and r.draw(mesh('a5_cap',lambda b:(b.sphere(.16,S(1,.7,1),'A',0,12,8),b.box(.2,.02,.2,T(.17,-.01,0),'A'))),T(-3+i*1.5,1.8+4.2*ph-4.4*ph*ph,3.3)@RZ(ph*9),[RED,'#ffffff'][i%2])
        confetti(r,T(0,0,4),t,840,80,16,8,8,.7,9);r.cam((x0,2.45,-2.6),(x0*.4,1.35,3.2),46)
    def over(s,t,g,r):
        if t>842.2:g.slab('LOSING THEIR MINDS',620,170,94,'#ffffff',back(pr(t,842.22,.22)),-2)
trans(843.65,'slide',.3,dir='l')
@scene(843.65,850.3)
class WorkDone(PodW):
    """the bottle stays shut; then a wall of microphones attacks"""
    def world(s,t,r):
        s.set(r,t,(0,2,0),6);Y=1.2;dn=eio(pr(t,845.30,.42));mk=eo(pr(t,845.72,.4));bh=lerp(1.02,.62,dn);o=rob(r,T(0,Y,0)@RY(-math.pi/2),'race',hands=((lerp(.34,.16,dn),bh if t<845.75 else lerp(.62,.72,pr(t,845.75,.2)),lerp(-.20,-.36,dn)),(lerp(.1,.30,mk),lerp(.72,1.00,mk),lerp(.34,.10,mk))),hr=(lerp(-.25,0,dn),lerp(-.12,0,dn),0),lean=(0,0,0))
        h=o['handL'][:3,3];b=h+np.array([0,-.33,.01]) if t<845.75 else s.b0;s.b0=b if t<845.75 else getattr(s,'b0',np.array([.36,Y+.27,.16]));bottle(r,T(b[0],max(b[1],Y+.275),b[2])@S(1.08))
        for sx,h_,cc in((1.75,.85,'VER'),(-1.75,.60,'ANT')):fig(r,T(sx,h_,0)@RY(-math.pi/2),head=cc,**(VERK if cc=='VER' else ANTK),hands=((.05,.6,-.32),(.05,.6,.32)),lean=(.22,0,0),hr=(0,-.25,0))
        if mk>.02:mic(r,o)
        for i in range(9):
            k=back(pr(t,846.6+i*.13,.3))
            if k>.01:
                sg=-1 if i%2 else 1;tip=np.array([sg*(.44+.13*(i%3)),Y+.96+.17*(i//3)+.02*math.sin(t*3+i),.46+.06*(i%4)]);fr=tip+np.array([sg*1.5,-.75,.9]);p=fr+(tip-fr)*k;d=(fr-tip)/np.linalg.norm(fr-tip);r.tube([p,p+d*.55,p+d*1.6],[.032,.026,.05],'#24222b');P_sphere(r,T(*p),.085,[TEAL,PINK,ORANGE,'#ffffff',BLUE][i%5]);P_rbox(r,T(*(p+d*.17)),.15,.12,.15,[YEL,'#ffffff',GREEN,PINK][i%4],.02)
        r.cam(spline(t,[(843.5,(1.3,Y+.9,3.3)),(845.4,(.7,Y+1.0,2.9)),(846.8,(.2,Y+1.35,3.0)),(848.4,(-.3,Y+1.5,2.6)),(850.4,(0,Y+1.52,2.0))]),spline(t,[(843.5,(.1,Y+.85,0)),(845.4,(.1,Y+.95,0)),(846.8,(0,Y+1.25,0)),(850.4,(0,Y+1.42,0))]),38)
    def over(s,t,g,r):
        if 844.5<t<845.7:
            with g.at(420,330,back(pr(t,844.5,.2)),-5):g.rect(-250,-120,500,230,CREAM,1,16,8,sh=12);g.text('BOTTLE',0,-44,60,GREY,'bar9','c');g.text('STILL SEALED',0,46,62,RED,al='c',maxw=460)
        for x in (847.0,848.05):
            if 0<=t-x<.08:g.fill('#ffffff',.25*(1-(t-x)/.08))
        if t>849.1:g.bubble('My work here is done.',1500,230,66,back(pr(t,849.12,.2)),(-230,130),maxw=520)
@scene(850.3,852.2)
class BondShoot:
    """the set for the next job is already being built around him"""
    def __init__(s):s.cl=tex('a5_clap',1024,640,lambda g:(g.text('SPY MOVIE',60,150,110,'#ffffff',maxw=900),g.rect(60,190,900,8,'#ffffff'),g.text('DIR: D. VILLENEUVE',60,310,76,YEL,'bar9',maxw=900),g.text('TAKE 1',60,450,90,'#ffffff'),g.text('STAR: LATE (F1)',60,570,76,PINK,'bar9',maxw=900)),'#1b1b24')
    def world(s,t,r):
        r.skyc('#12b8d8','#fff0b8');r.light(sun=(.5,.7,.7),shade=(.5,.5,.85),rim=.4,rimc=(1,.8,.5),center=(0,1,0),radius=6);r.fog('#fff0b8',900,.4);P_box(r,T(0,-.05,0),40,.1,30,'#ffd27a',flags=MATTEI,id=250);P_box(r,T(0,1.9,-1.9),6.4,3.8,.12,'#12a89a');[P_box(r,T(-2.6+i*1.3,1.9,-1.82),.1,3.8,.06,'#0d7f78') for i in range(5)]
        k=eo(pr(t,850.35,.35));o=rob(r,T(-.7,0,0)@RY(-math.pi/2+.35),'race',hands=((.1,.72,-.34),(.30,1.00,.10)),hr=(0,.18*pr(t,850.9,.3),0));mic(r,o)
        for sg in(-1,1):
            B=T(sg*2.5,lerp(4,0,bounce(pr(t,850.45+.12*(sg+1),.4))),-.6);P_cyl(r,B,.05,2.4,'#24222b');P_rbox(r,B@T(0,2.5,0)@RY(-sg*.6)@RX(.3),.7,.5,.4,'#24222b',.04);P_box(r,B@T(0,2.5,0)@RY(-sg*.6)@RX(.3)@T(0,0,.21),.58,.4,.03,'#fff3b8',flags=EMIS)
        x=lerp(3.4,.66,k);C=T(x,1.35,.55)@RY(-.22)@RZ(-.05);P_board(r,C,1.45,.9,s.cl);op=.55*(1-pr(t,850.92,.07))+.45*pr(t,851.2,.25)*(1-pr(t,851.70,.07));H=C@T(-.72,.50,0)@RZ(op);P_box(r,H@T(.72,.06,0),1.45,.12,.06,'#1b1b24');[P_box(r,H@T(.14+i*.29,.06,.032),.13,.12,.01,'#ffffff') for i in range(5)]
        r.cam((lerp(.5,.15,ss((t-850.3)/1.9)),1.5,lerp(4.4,3.7,ss((t-850.3)/1.9))),(.05,1.35,0),42)
    def over(s,t,g,r):
        for x in(850.98,851.76):
            if 0<=t-x<.35:g.text('CLACK',960,190,96,'#ffffff','bang','c',ink=18)
@scene(852.2,855.05)
class IAm:
    """everything goes quiet and blue. he leans in."""
    def world(s,t,r):
        k=eo(pr(t,853.55,.14));r.skyc(mixc('#ff8a3a','#3a22d0',k),mixc('#ffd25a','#8a5cff',k));r.light(sun=(lerp(-.45,.1,k),lerp(.65,.9,k),lerp(.75,.45,k)),sunc=(1.1,1.05,1.1),shade=(.44,.38,.80),rim=lerp(.4,.9,k),rimc=(.3,.9,1),center=(0,1.4,0),radius=2.5);r.fog('#8a5cff',900,.3)
        o=rob(r,RY(-math.pi/2),'race',hands=((.1,.72,-.34),(.30,.96,.10)),hr=(0,lerp(.10,-.10,eio(pr(t,853.3,.4))),0),lean=(.10*eio(pr(t,853.3,.5)),0,0));mic(r,o)
        for i in range(16):a=i/16*6.283+.1;P_box(r,T(math.cos(a)*5,1.5+math.sin(a)*5,-5)@RZ(a),5.4,.55,.05,mixc('#ffb347','#5a3cf0',k),flags=UNLIT|NOSHADOW|NOINKI)
        r.cam((lerp(-.9,0,eio(pr(t,852.9,.75))),lerp(1.25,1.52,ss(pr(t,852.2,1.4))),lerp(2.7,1.62,eio(pr(t,852.4,1.3)))-.10*(t-853.6)*(t>853.6)),(0,lerp(1.4,1.56,ss(pr(t,852.2,1.4))),0),38)
    def over(s,t,g,r):
        if t<853.4:g.slab('FOR THE RECORD:',960,200,110,'#ffffff',back(pr(t,852.3,.22)),-2)
        if t>853.84:g.slab('I AM BATMAN.',960,205,170,YEL,stampk(t,853.88),0,ink=24,depth=(12,15))
@scene(855.05,857.55)
class Keys:
    """the key to car 16 is the size of a surfboard. one hand lets go when the other has it"""
    def __init__(s):s.t16=tex('a5_16',256,256,lambda g:g.text('16',128,176,150,'#ffffff',al='c'),RED)
    def world(s,t,r):
        r.skyc('#2a7bff','#ffd0e8');r.light(sun=(-.4,.75,.6),shade=(.55,.46,.82),center=(0,1,0),radius=5);r.fog('#ffd0e8',900,.4);P_box(r,T(0,-.05,0),40,.1,30,'#5a3fe0',flags=MATTEI,id=250);car(r,T(.2,0,-2.8)@RY(.25),'FER',16,driver=None)
        kx=spline(t,[(855.0,(-.30,)),(855.6,(-.24,)),(856.25,(.04,)),(856.7,(.20,)),(857.6,(.24,))])[0];ky=1.02+.05*math.sin((t-855)*3);R0=-.72;L0=.72;ho=1-eio(pr(t,856.42,.3));gr=eio(pr(t,855.75,.42));a=rob(r,T(R0,0,.35),'race',hands=((.1,.72,-.34),(lerp(.08,kx-R0,ho),lerp(.72,ky,ho),lerp(.34,.13,ho))))
        LM=T(L0,0,.35)@RY(math.pi);b=fig(r,LM,head='LEC',**BC,glove='#1b1b20',hands=((lerp(.12,L0-kx,gr),lerp(.72,ky-.20,gr),lerp(-.34,-.13,gr)),(.12,.72,.34)),hr=(0,-.10*gr,0));w=b['handR'][:3,3];r.tube([w+[.02,.03,0],w+[.03,.24,-.03]],.082,'#ffffff')
        K=T(kx,ky-.05,.50);P_box(r,K@T(0,.0,0),.12,1.0,.09,YEL);P_cyl(r,K@T(0,.72,-.05)@RX(math.pi/2),.28,.1,YEL);[P_box(r,K@T(.13,-.30-j*.16,0),.16,.09,.09,YEL) for j in range(2)];P_board(r,K@T(0,.72,.07),.38,.38,s.t16)
        r.cam((lerp(-.5,.5,ss((t-855)/2.6)),1.45,3.3),(0,1.12,.2),42)
    def over(s,t,g,r):
        if t>856.9:g.bubble('merci?',1590,190,64,back(pr(t,856.95,.2)),(-250,110))
@scene(857.55,863.75)
class Exit:
    """resigns, grapples, gone. the press conference starts without him"""
    def __init__(s):s.np=sign('R. PATTINSON',INK,CREAM,512,128);s.cl=sign('PADDOCK CLUB','#ffffff','#7a1fe0',1024,128)
    def world(s,t,r):
        if t<861.85:
            r.skyc('#120a58','#6f38ee');r.fog('#6f38ee',500,.5);up=ei(pr(t,859.62,1.05));y=up*8.35;r.cam(spline(t,[(857.4,(.6,1.7,5.2)),(859.2,(.2,1.6,6.0)),(860.6,(.4,2.2,9.6)),(861.9,(0,6.0,10.5))]),spline(t,[(857.4,(0,1.35,0)),(859.2,(0,1.6,0)),(860.6,(0,6.2,-1)),(861.9,(0,8.4,-3))]),44);r.light(sun=(-.45,.7,.65),sunc=(1.1,1.05,1.1),shade=(.52,.44,.88),rim=.4,rimc=(.2,.8,1),center=(0,lerp(1,7,up),0),radius=9);P_box(r,T(0,-.05,0),60,.1,40,'#5a37d8',flags=MATTEI,id=250);P_box(r,T(0,4.1,-6.2),16,8.2,8,'#ff7ab0');stars(r,50)
            for i in range(7):
                for j in range(3):lit=rnd(i*3+j)>.25;P_box(r,T(-6.6+i*2.2,1.5+j*2.0,-2.17),1.3,1.15,.06,'#ffe6a0' if lit else '#a04a8a',id=249)
            P_box(r,T(0,8.3,-6.2),17,.3,9,'#ffffff');P_screen(r,T(0,7.4,-1.95),8.6,.9,s.cl,frame=YEL)
            on=t>=860.66;z=lerp(.3,-3.0,ss(pr(t,860.5,.25)));yy=min(y,8.46) if t<860.5 else 8.46+.6*math.sin(pr(t,860.5,.25)*math.pi);gone=pr(t,861.0,.35)
            if gone<.6:o=rob(r,T(0,yy,z)@RY(-math.pi/2),'race',hands=((.1,.72,-.34),(.12,lerp(.72,1.62,pr(t,859.2,.2)*(t<860.7)),.30)));h=o['handR'][:3,3]
            if 859.3<t<860.6:k=eo(pr(t,859.32,.22));a=np.array([h[0],h[1],h[2]]);b=np.array([.3,8.5,-1.65]);r.tube([a,a+(b-a)*k],.022,'#24222b')
            if t>860.95:
                for i in range(18):ph=pr(t,860.95+i*.015,.85);0<ph<1 and P_smoke(r,((rnd(i)-.5)*2.4*(.4+ph),8.5+ph*2.0*rnd(i,2)+.3,-3.0+(rnd(i,3)-.5)*1.8),(.35+ph*.7)*(1-ph)*1.7,['#ffffff','#e0c8ff','#ffc8e8'][i%3],i)
            for i,x in enumerate((-3.5,-2.1,2.1,3.5)):
                M=T(x,0,1.7+.4*(i%2))@RY(math.pi/2+math.atan2(x,1.9)*.8);o=fig(r,M,'suit',['#5a3fb0','#2f7d6a','#a5453a','#27408f'][i],hair=['short','puff','side','bald'][i],hairc='#2a2028',skin=i,mood='shock',hands=((.35,1.35,-.1),(.3,1.25,.2)),hr=(0,.55*up,0));h=o['handL'][:3,3];P_box(r,T(h[0],h[1]+.06,h[2]-.05),.09,.17,.03,'#24222b')
        else:
            r.skyc('#1b2350','#1b2350');r.light(sun=(-.35,.7,.75),shade=(.52,.46,.82),center=(0,1,0),radius=5);P_box(r,T(0,-.05,0),20,.1,14,'#2f4fd0',id=250);P_screen(r,T(0,2.2,-2.2),9.2,4.6,tex('pressbk',1024,512,lambda g:[g.text(['SILVER SECTOR','PRESS ROOM'][(i+j)%2],100+i*330-(j%2)*120,70+j*84,40,['#8fd0ff','#ffffff'][(i+j)%2],'bar9') for i in range(4) for j in range(6)],'#1b2350'),frame='#24222b');P_rbox(r,T(0,.55,.55),4.2,1.1,.8,'#ffffff');P_screen(r,T(0,.62,.98),1.5,.38,s.np);sp=max(0,1-(t-861.85)/1.7);P_chair(r,T(0,.55,-.5)@RY(-math.pi/2+sp*sp*7)@S(1.2),RED)
            for i in range(5):P_cyl(r,T(-1.2+i*.6,1.1,.55),.016,.42,'#24222b');P_sphere(r,T(-1.2+i*.6,1.55,.55),.06,[RED,YEL,TEAL,ORANGE,'#ffffff'][i])
            P_cup(r,T(.9,1.1,.4)@S(1.6));r.cam((.5-.25*(t-862),1.7,4.2),(0,1.25,0),40)
    def over(s,t,g,r):
        if t<859.3:
            fl=t>858.45;g.lower(t,857.65,859.1,'MEMBER OF THE PUBLIC' if fl else 'TEAM PRINCIPAL','formerly everything' if fl else 'ferrari')
            if 858.45<t<858.55:g.fill('#ffffff',.2)
trans(863.75,'panels',.45)
@scene(863.75,866.95)
class Recap1:
    """he walks down the line and looks at each of them. each of them fixes something"""
    def world(s,t,r):
        r.skyc('#12b8d8','#bff0ff');r.light(sun=(-.35,.75,.6),shade=(.58,.48,.80),center=(0,1,0),radius=8);r.fog('#bff0ff',500,.5);P_box(r,T(0,-.05,0),40,.1,30,'#ff8a5a',flags=MATTEI,id=250);P_box(r,T(0,2.6,-2.1),24,5.2,.2,'#ffc21a',id=251);[P_box(r,T(-9+i*1.5,2.6,-1.98),.75,5.2,.04,'#ffcf4a',id=251) for i in range(13)];d,w=walk(t-863.6,1.55);X=-4.1+d
        for k in range(7):x=-4.2+k*1.4;hit=eo(pr(t,863.65+(x+4.1)/1.55-.1,.18));fig(r,T(x,.0+.12*math.sin(hit*math.pi),-.9)@RY(-math.pi/2),**dict(CREW,hair=['short','puff','side','bald'][k%4]),headset='#24222b',mood='shock' if hit>.5 else 'smug',hands=((.06,.70,-.24),(lerp(.06,.22,hit),lerp(.70,1.52,hit),lerp(.24,.13,hit))),skin=k%5)
        w=dict(w);w['hr']=(1.15,-.02,0);rob(r,T(X,0,.55),**w);r.cam((X+.9,1.55,4.3),(X+.35,1.2,0),44)
    def over(s,t,g,r):
        if t>864.95:g.slab('FIXED BY STARING',960,215,130,'#ffffff',back(pr(t,865.0,.22)),-3)
@scene(866.95,868.05)
class Recap2:
    def world(s,t,r):
        r.skyc('#7fd3ff','#ffd0e8');r.light(sun=(-.35,.75,.6),shade=(.6,.5,.8),center=(0,1,0),radius=6);P_box(r,T(0,-.05,0),40,.1,30,'#ffb0d4',flags=MATTEI,id=250);P_box(r,T(0,.44,0),.62,.06,.62,BLUE);[P_box(r,T(x,.22,z),.05,.44,.05,'#24222b') for x in(-.27,.27) for z in(-.27,.27)];P_box(r,T(0,.9,-.3),.62,.45,.05,BLUE);fig(r,RY(-math.pi/2),'race','#f6f6f8','#e0303a',legs='#24222b',mood='sad',hair='short',hairc='#8a5a36',**sit(.44),hands=((.30,.72,-.12),(.30,.72,.12)),hr=(.1*math.sin(t*2),-.15,0));P_cloud(r,T(0,2.6,0)@S(.55),'#8a86b8')
        for k in range(16):y=2.3-((t*2.2+rnd(k))%1)*2.3;P_box(r,T(-.6+rnd(k,1)*1.2,y,-.3+rnd(k,2)*.7),.02,.16,.02,BLUE,flags=NOSHADOW)
        r.cam((lerp(1.3,.7,pr(t,866.9,1.2)),1.4,3.3),(0,1.25,0),42)
    def over(s,t,g,r):
        if t>867.05:g.slab('YEAR: RUINED',960,215,130,'#ffffff',back(pr(t,867.1,.2)),-3)
@scene(868.05,873.35)
class Recap3:
    """the last stamp, and he is gone"""
    def world(s,t,r):
        B=TK.M(1700);r.cam(xf(B,spline(t,[(867.9,(2.6,1.3,-1.9)),(871,(6.0,1.35,-1.0)),(873.5,(9.6,1.4,.3))])),xf(B,spline(t,[(867.9,(-2,1.1,0)),(873.5,(3.6,1.15,0))])),40);night(r,1700,t=t,sun=(.55,.7,.45),radius=12,ah=120,be=300)
        for lane,cc,tm,nu in((-3.0,'VER','RBR',3),(3.0,'ANT','MER',12)):car(r,TK.M(1690,lane*1.35),tm,nu,driver=None,tyre='hard');fig(r,TK.M(1693.8,lane),head=cc,**(VERK if cc=='VER' else ANTK),hands=((.2,1.35,-.18),(.05,.7,.34)),hr=(.12*math.sin(t*3+lane),.05,0))
        d,w=walk(t-868.0,1.35);rob(r,TK.M(1697.5+d,0),'race',**w)
        for i,(p,c) in enumerate((((-60,24,-18),YEL),((-60,28,16),PINK),((-56,31,2),'#7fe9ff'),((-62,25,-6),GREEN))):firework(r,B,t,868.6+i*1.05,p,9,c)
    def over(s,t,g,r):
        g.monk(t,868.5,4,1500,270,dur=3.05)
        if t>871.7:g.slab('AND LEFT.',400,250,118,'#ffffff',back(pr(t,871.72,.2)),-5)
trans(873.35,'iris',.5,x=960,y=560,x2=960,y2=430)
class OutW:
    def st(s,r,t,yaw=0.):stepsky(r);P_chair(r,T(0,TOP5,0)@RY(-math.pi/2+yaw)@S(1.25),RED);[P_box(r,T(math.cos(a)*6.4,3.8+math.sin((t-873)*2+i)*.25,math.sin(a)*6.4)@RY(-a)@RX(t+i),.22,.22,.02,[YEL,'#ffffff'][i%2]) for i,a in [(i,i/16*6.283+(t-873.35)*.25) for i in range(16)] if math.sin(a)<.1]
@scene(873.35,876.65)
class Vote(OutW):
    """four candidates, one chair. one of them is a duck"""
    CN=[('A','HORNER',-3.9),('B','RIVOLA',-1.95),('C','COLETTA',1.95),('D','THE DUCK',3.9)]
    def __init__(s):s.tg=[tex('a5_c'+a,512,256,lambda g,a=a,b=b,i=i:(g.rect(0,0,132,256,[BLUE,GREEN,'#7a1fe0',RED][i],1),g.text(a,66,170,120,'#ffffff',al='c'),g.text(b,322,152,76,al='c',maxw=350)),CREAM) for i,(a,b,_) in enumerate(s.CN)]
    def world(s,t,r):
        s.st(r,t);k=ss((t-873.35)/3.3)
        for i,(a,b,x) in enumerate(s.CN):
            t0=[873.75,874.05,874.35,874.95][i];kk=pr(t,t0,.4)
            if kk<=0:continue
            y=lerp(6.5,0,bounce(kk));P=T(x,y,5.9-.35*abs(x)*.5);P_rbox(r,P@T(0,.55,0),1.55,1.1,.9,['#3157ff','#2fa75a','#7a1fe0',RED][i],.05);P_screen(r,P@T(0,.55,.47),1.42,.71,s.tg[i],frame=INK)
            if i<3:fig(r,P@T(0,1.1,0)@RY(-math.pi/2),**[HOR,dict(outfit='suit',c1='#3a3a4a',c2=GREEN,hair='short',hairc='#6b6b76'),dict(outfit='suit',c1='#4a4a58',c2='#7a1fe0',hair='side',hairc='#3a2e26')][i],mood=['grin','neutral','neutral'][i],hands=((.24,1.0+.35*abs(math.sin(t*4+i)),-.16),(.06,.7,.34)) if i==0 else ((.06,.7,-.34),(.06,.7,.34)))
            else:rduck(r,P@T(0,1.085,0)@RY(-math.pi/2+.25*math.sin(t*3))@S(1.5))
        r.cam((lerp(-1.0,1.0,k),2.9,14.6),(0,1.75,1),38)
    def over(s,t,g,r):
        k=back(pr(t,874.15,.25))
        with g.at(960,190,max(k,.001),-1.5):g.rect(-620,-80,1240,150,CREAM,1,12,8,sh=13);g.rect(-620,-80,22,150,RED);g.text('WHO GETS THE FERRARI JOB?',10,14,74,al='c',maxw=1140)
@scene(876.65,880.4)
class Outro(OutW):
    """the duck is already in the chair"""
    def world(s,t,r):
        s.st(r,t,.30*math.sin(t*1.6));j=eo(pr(t,876.6,.4));rduck(r,T(0,TOP5+.67+.6*math.sin(j*math.pi)*(j<1),0)@RY(-math.pi/2+.30*math.sin(t*1.6))@T(.18,0,0)@S(1.12));r.cam((lerp(-.6,.5,ss((t-876.6)/3.8)),4.3,lerp(9.0,8.2,ss((t-876.6)/3.8))),(0,3.35,0),40)
    def over(s,t,g,r):subs(g,t)
def subs(g,t):
    k=back(pr(t,876.7,.3));pr_=math.sin(pr(t,878.72,.26)*math.pi);on=t>878.85
    with g.at(960,230,k*(1-.07*pr_)):g.rect(-370,-84,740,168,'#5b5470' if on else RED,1,84,10,sh=0 if pr_>.3 else 14);g.text('SUBSCRIBED' if on else 'SUBSCRIBE',0,34,92,'#ffffff',al='c')
    if on and t<879.4:
        for i in range(14):a=i/14*6.283;d=430+pr(t,878.85,.35)*150;g.line(960+math.cos(a)*d,230+math.sin(a)*d*.5,960+math.cos(a)*(d+60),230+math.sin(a)*(d+60)*.5,YEL,12,1-pr(t,879.0,.3))
    y=lerp(620,0,eo(pr(t,877.9,.5)))+lerp(0,620,ei(pr(t,879.3,.4)))-pr_*22
    if y<600:   # a cartoon pointer glove: index finger up, three folded fingers, thumb, cuff
        with g.at(1240,300+y,1.0,-22):
            F='#24222b';H_='#4a4a58'
            g.rect(-105,300,210,330,RED,1,20,10);g.rect(-122,262,244,72,'#ffffff',1,24,10);g.rect(-100,110,200,180,F,1,60,10);g.rect(-98,-20,66,210,F,1,33,10)
            for i in range(3):g.rect(-28+i*44,86+i*8,52,104,F,1,26,9)
            g.rect(-150,168,110,58,F,1,29,9);g.stroke([(-78,10),(-78,70)],H_,8)
@scene(880.4,887.0)
class EndCard(OutW):
    """room for two videos and the subscribe button"""
    def world(s,t,r):
        sp=(.30+.30*ss(pr(t,880.4,1.2)))*math.sin(t*1.6);s.st(r,t,sp);rduck(r,T(0,TOP5+.67,0)@RY(-math.pi/2+sp)@T(.18,0,0)@S(1.12,1.12*(1+.04*math.sin(t*5)),1.12));r.cam((.5-.10*(t-880.4),4.3,8.2+.25*(t-880.4)),(0,2.2+.0,0),40)
    def over(s,t,g,r):
        for i,x in enumerate((490,1430)):
            k=back(pr(t,880.45+i*.12,.3))
            if k>.01:
                with g.at(x,395,k):g.rect(-372,-222,744,444,INK,1,22,0,sh=14);g.rect(-352,-202,704,404,'#3a2a6a',1,12);g.text('NEXT VIDEO' if i==0 else 'BEST VIDEO',0,-240,54,'#ffffff','bar9','c',ink=15)
        with g.at(960,900,back(pr(t,880.7,.3)) or .001):g.text('A, B, C or D? TELL ME IN THE COMMENTS',0,0,64,'#ffffff','bar9','c',ink=18)
for c_ in [(749.1,'beep',-6),(753.02,'thud',-2),(753.62,'powerdown',-6),(757.75,'thud',-4),(763.05,'click',2),(766.0,'steam',-6),(771.25,'engine_pass',-4),(773.5,'clank',-6),(784.93,'clank',-2),(786.85,'stamp',-1),(788.62,'click',1),(789.1,'click',1),(791.6,'heartbeat',-5),(796.32,'boom',1),(803.98,'thud',-1),(811.18,'stamp',-3),(815.8,'spring',-6),(819.2,'glass',-4),(822.54,'click',2),(823.86,'clank',-3),(827.2,'thud',0),(828.4,'engine_pass',-3),(829.62,'camera',0),(832.8,'crowd',-3),(833.0,'boom',-1),(834.24,'gong',-6),(836.6,'champagne',-6),(836.75,'zip',-8),(840.4,'cheer',-4),(845.7,'clink',-4),(850.95,'snap',-3),(856.3,'clink',-3),(859.32,'zip',-6),(868.85,'stamp',1),(875.1,'bonk',-3),(878.8,'click',2)]:cue(*c_)
