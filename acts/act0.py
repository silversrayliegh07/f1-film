from film import *
FC=-math.pi/2   # RY(FC) = a figure faces the camera (+z)
def office(r,col='#ffe3b0',floor='#e9b872',w=16,d=12,h=4.4,trim=RED,win=True):
    """bright room: open towards +z camera side. back wall z=-d/2, left wall x=-w/2, right wall x=w/2"""
    P_box(r,T(0,-.05,0),w,.1,d,floor,id=240);P_box(r,T(0,h/2,-d/2-.1),w,h,.2,col,id=241);P_box(r,T(-w/2-.1,h/2,0),.2,h,d,mixc(col,'#ffffff',.25),id=242);P_box(r,T(w/2+.1,h/2,0),.2,h,d,mixc(col,'#ffffff',.25),id=243);P_box(r,T(0,.15,-d/2+.03),w,.3,.06,trim)
    if win:
        for k in range(3):P_box(r,T(-w/2+.02,2.3,-3+k*3),.06,1.9,2.2,'#ffffff');P_box(r,T(-w/2+.05,2.3,-3+k*3),.06,1.65,1.95,'#8fdcff',flags=UNLIT)
def room_light(r,c=(0,0,0),rad=11):r.light(sun=(-.45,.85,.5),sunc=(1.05,1.0,.93),shade=(.66,.56,.72),center=c,radius=rad);r.fog('#ffe3b0',900,.6);r.skyc('#8fdcff','#ffe9c2')
VAS=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',hair='side',hairc='#6b5a4a',skin=0)
STR_=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',headset='#24222b')
HOR=dict(outfit='suit',c1='#27408f',c2='#8fd0ff',legs='#1f2e66',hair='short',hairc='#a06a3a')
ELK=dict(outfit='suit',c1='#5a3fb0',c2=YEL,legs='#40308a',hair='puff',hairc='#5a4632')
VIG=dict(outfit='suit',c1='#2f7d6a',c2='#ffffff',legs='#235c4f',hair='short',hairc='#cfcfd6')
# ---------- the running gag: a man in a black helmet with an espresso, always somewhere in the shot
def quiet(r,M,hy=1.15,cs=1.55,hx=.38,**k):
    """Robert, dinner jacket, espresso on a saucer in his left hand (screen right when he faces us)"""
    k.setdefault('hands',((hx,hy,-.17),(.05,.72,.35)));o=rob(r,M,**k);R_=M[:3,:3]/np.linalg.norm(M[:3,0]);s=np.linalg.norm(M[:3,0]);h=o['handL'][:3,3]+R_@np.array([.045,.062,0])*s
    C=np.eye(4);C[:3,:3]=R_*s;C[:3,3]=h;P_cyl(r,C@T(0,-.014,0),.115,.016,'#ffffff');P_cup(r,C@S(cs),'#ffffff');o['cup']=C;return o
def decal(r,M,w,h,tx):r.draw(mesh('uquad'),M@S(w,h,1),tex=tx,flags=NOSHADOW|NOINKI)
def nosh(r,n=1):
    """the last n things drawn cast no shadow (so a falling thing is not announced by its shadow)"""
    r.inst['flags'][r.n-n:r.n]|=NOSHADOW
def steam(r,C,t,n=3,s=1.):
    for i in range(n):
        q=(t*.55+i/n)%1;p=xf(C,(math.sin(q*6+i)*.03,.17+q*.32,0));P_sphere(r,T(*p),(.012+.024*math.sin(q*math.pi))*s,'#ffffff',flags=NOSHADOW|NOINKI)
def scrib(g,t,t0,pts,label='',lx=0,ly=0,size=80,c='#ffffff',t1=1e9,rot=-5,al='c',w=12):
    """hand-drawn arrow through pts (tip = last point) with a scrawled label; it draws itself on and wobbles like a pencil test"""
    if t<t0 or t>t1:return
    f=int(t*7);k=eo(pr(t,t0,.22));P=[(x+(rnd(i,f)-.5)*5,y+(rnd(i,f+3)-.5)*5) for i,(x,y) in enumerate(pts)];x,y,a=g.along(P,1.)
    H=[(x+math.cos(math.radians(a+d))*46,y+math.sin(math.radians(a+d))*46) for d in(148,-148)]
    for cc,ww in((INK,w+13),(c,w)):
        g.stroke(P,cc,ww,k)
        if k>.93:g.stroke([H[0],(x,y),H[1]],cc,ww,smooth=False)
    if label:
        with g.at(lx,ly,back(pr(t,t0,.2)),rot+math.sin(f*1.7)*.8):g.text(label,0,0,size,c,'bang',al,ink=20)
def vhs(g,t,a=1.):
    """tape-rewind tearing: shift bands of the picture sideways, add noise bars"""
    A=g.arr;f=int(t*30)
    for i in range(9):
        y=int(((rnd(i,1)+f*.071*(1+i%3))%1)*1040);h=int(14+rnd(i,f)*70);A[y:y+h]=np.roll(A[y:y+h],int((rnd(i,f+2)-.5)*340*a),1)
    for i in range(5):y=((rnd(i,8)+f*.09)%1)*1080;g.rect(0,y,1920,5+rnd(i,f+4)*9,'#ffffff',.55*a)
def cal(g,x,y,k,rot,m='DECEMBER',d='14',yr='2026'):
    if k<=.01:return
    with g.at(x,y,k,rot):g.rect(-210,-135,420,275,CREAM,1,16,8,sh=12);g.rect(-210,-135,420,76,RED,1,16,8);g.text(m,0,-79,50,'#ffffff',al='c');g.text(d,0,68,138,al='c');g.text(yr,0,122,50,RED,'bar9',al='c')
# ============================================================ 0  cold open
@scene(-1,2.25)
class Tease:
    """cold open: car 16 on two wheels past the blue car, dive to the calm black helmet, tape rewind"""
    def __init__(s):s.tk=Track('ae-2009',width=14)
    def tw(s,t):return t if t<1.83 else max(-.25,1.83-(t-1.83)*4.4)
    def world(s,t,r):
        t=s.tw(t);q=1500+t*30;push=eio(pr(t,.42,.55));r.skyc('#4a2bd8','#ff6aa8','#7a3fd8',sun=True,sund=(.95,.13,.35),sunsize=.10,sunc='#ffd98a');r.light(sun=(.25,.75,-.6),sunc=(1.18,1.04,1.0),shade=(.55,.40,.86),rim=.8,rimc=(.3,.95,1),center=s.tk.P(q,0,1),radius=9);r.fog('#ff7ab0',420,.75);M=s.tk.M(q,1.6);ground(r,'#4a35a8')
        s.tk.draw(r,q,500,140,road='#6a62a0',grass='#5a3fc0',kerb=(RED,'#ffffff'),wall=(9,1.1,['#12c6b4','#ff5d8f','#ffc21a'],'#ffffff'))
        for i in range(10):P_light(r,s.tk.M(q-60+i*45,17)@RY(math.pi/2),h=13,col='#e8f6ff')
        for sd in(-1,1):
            for i in range(5):X=int(q/40)*40-40+i*40;P_stand(r,s.tk.M(X,sd*22)@RY(math.pi if sd>0 else 0),w=30,roof=['#12c6b4','#ffc21a'][i%2],t=t+i)
        tilt=.70+.05*math.sin(t*5);C=M@T(0,0,-.95)@RX(-tilt)@T(0,0,.95);car(r,C,'FER',16,dist=q,driver=None,tyre='soft')
        # the car leans, the head stays level: he is not bothered
        hp=xf(C,(-.02,1.17,0));hd=s.tk.at(q,1.6)[2];s.h=hp;helmet(r,T(*hp)@RY(hd-.10)@RX(-tilt*.22),scale=1.16)
        bl=1.6-7.0*ss(pr(t,-.35,1.5));car(r,s.tk.M(q+bl,-2.35),'RBR',3,dist=q,driver='VER',tyre='hard',cols=('#2f5bff','#e0303a','#ffc21a'))
        for i in range(34):
            a=rnd(i,int(t*15));p=xf(M,(-1.7-rnd(i,3)*3.8,.06+a*1.2*rnd(i,5),-.9+rnd(i,6)*.5));P_box(r,T(*p)@RY(hd)@RZ(rnd(i,8)*2-1),.26,.035,.035,YEL,flags=UNLIT|NOSHADOW)
        W=lambda x,y,z:xf(M,(x,y,z));a=ss(pr(t,-.2,.9));c0=np.array(W(lerp(6.9,5.6,a),lerp(1.5,1.6,a),lerp(-3.6,-5.0,a)));L=RY(hd);c1=hp+(L[:3,:3]@np.array([1.02-.10*pr(t,1,.9),.20,-.62]));tg0=np.array(W(.2,1.0,-1.1));tg1=hp+L[:3,:3]@np.array([.03,.055,.12]);r.cam(c0+(c1-c0)*push,tg0+(tg1-tg0)*push,lerp(46,38,push),roll=lerp(.05,-.10,push))
    def over(s,t,g,r):
        u=s.tw(t);push=pr(u,.42,.55)
        if t<1.83:
            if push<.9 or 1:g.speed(960,540,t,34,'#ffffff',.55*(1-.45*push),600)
            g.slab('ONE YEAR LATER',960,150,132,YEL,lerp(1.25,1,eo(pr(t,-.05,.16))),-3)
            p=r.project(s.h);
            if t>.95:scrib(g,t,.95,[(1560,700),(1500,560),(p[0]+300,p[1]+25)],'HIM.',1590,810,150,'#ffffff')
        else:
            vhs(g,t);k=back(pr(t,1.86,.16))
            with g.at(1500,880,1,0):
                g.text('REWIND',0,30,88,'#ffffff','mono',al='c',ink=16)
                for i in(0,1):g.poly([(-250-i*58,0),(-196-i*58,-38),(-196-i*58,38)],'#ffffff',ink=8)
            cal(g,960,470,1.75*k,-4)
@scene(2.25,5.7)
class Strategy:
    def __init__(s):
        def wb(g):
            g.text('RACE STRATEGY',512,84,70,RED,al='c');bx=[('PLAN B',90,150),('PLAN C',420,150),('PLAN F?',740,150),('PRAY',740,330),('PIT (NO TYRES)',330,330),('START',90,330)]
            for t_,x,y in bx:g.rect(x,y,220 if len(t_)<9 else 330,100,CREAM if t_!='START' else YEL,1,12,7);g.text(t_,x+(110 if len(t_)<9 else 165),y+66,42,al='c',maxw=300)
            for p in [((312,200),(415,200)),((642,200),(735,200)),((850,255),(850,325)),((735,380),(665,380)),((325,380),(315,380)),((200,325),(200,255))]:g.line(*p[0],*p[1],RED,9)
        s.wb=tex('wb0',1024,512,wb,'#ffffff');s.pp=tex('paper',256,256,lambda g:(g.text('PLAN',128,60,44,al='c'),[g.line(30,90+i*24,226-rnd(i)*70,90+i*24,'#8b8f99',7) for i in range(6)]),'#fffdf5')
    def world(s,t,r):
        u=t-1.15;office(r);room_light(r,(0,0,-1),10);P_screen(r,T(-.9,2.55,-5.85),6.0,2.9,s.wb,frame='#24222b')
        for k,(x,z) in enumerate([(-4.4,-2.6),(5.2,-1.6),(-4.2,1.0),(4.6,1.6)]):
            f=1 if x<0 else -1;P_desk(r,T(x,0,z),2.0,.9);P_screen(r,T(x+.1*f,1.12,z)@RY(-f*math.pi/2),.85,.5,s.pp);j=math.sin(t*9+k*2)*.05
            fig(r,T(x-f*1.0,0,z)@RY(0 if f>0 else math.pi),mood=['worried','sweat','scream','worried'][k],skin=k%5,hair=['short','puff','bald','side'][k],**STR_,**sit(.44),hands=((.62,1.02+j,-.16),(.62,1.02-j,.16)),hr=(math.sin(t*2+k)*.3,.05,0));P_chair(r,T(x-f*1.0,0,z)@RY(0 if f>0 else math.pi)@S(.9),'#3d4a8a')
        a=lerp(math.pi/2,-math.pi/2+.25,eio(pr(t,3.0,.7)));fig(r,T(-.55,0,-3.0)@RY(a),mood='neutral' if t<4.3 else 'dead',**VAS,hands=((.1,.72,-.36),(.34,.98,.26)),hr=(0,.06-.25*pr(t,4.4,.4),0),sq=1+.03*math.sin(t*2))
        # him: behind his own desk, as if he had always worked here
        P_desk(r,T(2.15,0,-4.25)@RY(math.pi/2),1.7,.7);P_screen(r,T(2.72,1.05,-4.25)@RY(.25),.5,.34,s.pp);P_rbox(r,T(1.6,.79,-4.2),.34,.05,.26,'#fffdf5',.01);o=quiet(r,T(2.1,0,-5.05)@RY(FC-.12*0+.10),hr=(.05,0,0));s.h=o['head'][:3,3];steam(r,o['cup'],t)
        for i in range(30):
            x=-6+rnd(i,1)*12;z=-4+rnd(i,2)*8;v=.35;y=(5.2-(u*v*1.6+rnd(i,4)*5.2)%5.2)
            if 1.0<x<3.4 and z<-1.5 or abs(x+.5)<1.0 and z>-3.6:continue
            P_board(r,T(x+math.sin(t*1.5+i)*.3,y+.03,z)@RY(t*.8+i)@RX(-1.2+math.sin(t*2+i)*.4),.42,.55,s.pp)
        c=spline(t,[(2.0,(1.0,3.0,7.0)),(3.2,(1.05,2.2,2.6)),(4.5,(1.0,1.75,.35)),(5.8,(.75,1.6,-.45))]);tg=spline(t,[(2.0,(.6,1.9,-5)),(3.2,(.35,1.6,-4)),(5.8,(.22,1.42,-3.5))]);r.cam(c,tg,42)
    def over(s,t,g,r):
        if t<2.34:vhs(g,t,1-pr(t,2.25,.1))
        z=eio(pr(t,2.25,.35));cal(g,lerp(960,330,z),lerp(470,300,z),lerp(1.75,1.05,z)*(1-ei(pr(t,3.15,.25))),lerp(-4,-6,z))
        g.name(t,2.6,4.45,'FRED VASSEUR','Ferrari team principal (for now)',60,815)
        p=r.project(s.h);scrib(g,t,3.35,[(p[0]+210,p[1]-250),(p[0]+190,p[1]-150),(p[0]+95,p[1]-75)],'who is that?',1620,max(p[1]-275,150),88,YEL,4.95,4)
trans(5.7,'dots',.3)
@scene(5.7,10.05)
class ToyTrack:
    """the desk becomes the track: two toy cars bump each other, watched by two giants"""
    def __init__(s):
        s.pts=[(4.6*math.cos(a)*(1+.18*math.cos(2*a)),3.0*math.sin(a)*(1+.12*math.sin(3*a))) for a in np.linspace(0,2*math.pi,121)]
        def tr(b):
            P=np.array(s.pts[:-1]);D=np.roll(P,-1,0)-np.roll(P,1,0);D/=np.linalg.norm(D,axis=1)[:,None];N=np.c_[-D[:,1],D[:,0]];n=len(P)
            for a,c,y,col in [(-1.35,1.35,.012,ASPH),(-1.55,-1.35,.02,None),(1.35,1.55,.02,None),(-.05,.05,.016,'#ffffff')]:
                v=np.vstack([np.c_[(P+N*a)[:,0],np.full(n,y),(P+N*a)[:,1]],np.c_[(P+N*c)[:,0],np.full(n,y),(P+N*c)[:,1]]]);f=[];cc=[]
                for i in range(n):
                    j=(i+1)%n
                    if col=='#ffffff' and i%4>1:continue
                    f+=[(i,i+n,j+n),(i,j+n,j)];cc+=[col or (RED if (i//3)%2 else '#ffffff')]*2
                b.tris(v,f,cc,MATTE,flip=False);b.tris(v,f,cc,MATTE,flip=True)
        s.m=mesh('toytrack',tr)
    def pos(s,k,lat=0):
        n=len(s.pts)-1;i=(k%1)*n;a=int(i);f=i-a;p=np.array(s.pts[a])*(1-f)+np.array(s.pts[(a+1)%n])*f;q=lambda j:(lambda d:d/np.linalg.norm(d))(np.array(s.pts[(j+2)%n])-np.array(s.pts[(j-1)%n]));d=q(a)*(1-f)+q((a+1)%n)*f;d/=np.linalg.norm(d);nn=np.array([-d[1],d[0]]);p=p+nn*lat;return T(p[0],.02,p[1])@RY(math.atan2(-d[1],d[0]))
    HIT=[6.10,6.95,7.80,8.42,9.15,9.90]
    def gap(s,t):
        """how far each car is from the shared middle line, over touching distance. 0 = wheels touching"""
        H=s.HIT
        for a,b in zip(H,H[1:]):
            if a<=t<b:k=(t-a)/(b-a);return .40*math.sin(math.pi*k)**.8,(t-a)
        return (.40*math.sin(math.pi*pr(t,H[0]-.8,.8)) if t<H[0] else .30*math.sin(math.pi*pr(t,H[-1],.7)),9 if t<H[0] else t-H[-1])
    def world(s,t,r):
        r.light(sun=(-.5,.75,.4),shade=(.62,.5,.68),center=(0,0,0),radius=9);r.skyc('#59c8ff','#c9f1ff');P_box(r,T(0,-.3,0),34,.6,20,'#d99a5b',id=250);r.draw(s.m,I4,id=250,flags=NOSHADOW)
        g_,ag=s.gap(t);W_=.345;u=t-5.7;k=-.05+u*.137;M=s.pos(k);D=.30*math.sin(t*2.1)
        for sg,n,d in((-1,44,'HAM'),(1,16,'LEC')):
            # same heading, never closer than wheel to wheel; the hit rocks each car away on its outer wheels
            rk=.30*math.exp(-ag*5)*math.sin(min(ag*9,math.pi));car(r,M@T(sg*D*.5,0,sg*(W_+g_))@T(0,0,sg*W_)@RX(sg*rk)@T(0,0,-sg*W_)@S(.34),'FER',n,dist=u*24,driver=d,tyre='soft' if n==16 else 'med')
        if ag<.55:
            for i in range(22):
                a=rnd(i,int(t*0)+3)*6.28;v=.6+rnd(i,5)*1.5;q=ag/.55;p=xf(M,(math.cos(a)*v*q*1.1+.3*math.sin(i),.16+(1.0+rnd(i,6))*q-1.5*q*q,math.sin(a)*v*q*.7));P_box(r,T(*p)@RY(a)@RZ(q*8+i),.13*(1-q)+.01,.03,.03,[YEL,'#ffffff',ORANGE][i%3],flags=UNLIT|NOSHADOW)
        for i,(x,z,c) in enumerate([(-9.5,-5.2,BLUE),(9.6,-4.6,TEAL)]):P_box(r,T(x,.14,z)@RY(.4+i),3.4,.28,2.4,c);P_box(r,T(x,.30,z)@RY(.55+i),3.2,.05,2.2,'#fffdf5')
        P_cyl(r,T(5.2,.0,-6.0)@RZ(math.pi/2)@RY(0),.16,3.2,RED)
        # two giants look over the edge of the desk: Fred, and him
        F=T(-8.6,-19.6,-14.2)@RY(FC+.28)@S(14);fig(r,F,mood='worried' if t<8.2 else 'sad',**VAS,hr=(lerp(-.25,-.40,pr(t,5.7,4.2)),-.18,0),hands=((.06,.7,-.34),(.06,.7,.34)))
        o=quiet(r,T(1.7,-19.3,-14.6)@RY(FC-.22)@S(14),hands=((.40,1.40,-.44),(.05,.72,.35)),hr=(lerp(-.12,-.62,pr(t,5.7,4.2)),-.10,0));steam(r,o['cup'],t);s.h=o['head'][:3,3]
        c0=M[:3,3];a=lerp(.42,-.55,ss(pr(t,5.8,4.2)));c=c0+np.array([math.sin(a)*4.1,1.25+.25*math.sin(u*.8),math.cos(a)*4.1]);r.cam(c,c0*np.array([.9,1,.9])+np.array([-math.cos(a)*.78,.98,math.sin(a)*.78]),48)
    def over(s,t,g,r):
        g.name(t,6.3,7.75,'LEWIS HAMILTON','car 44',60,812,YEL);g.name(t,7.95,9.8,'CHARLES LECLERC','car 16',60,812,RED)
        for h,t0 in enumerate(s.HIT):
            if t0<t<t0+.42:
                k=back((t-t0)/.12) if t-t0<.12 else 1
                with g.at([1690,1660,1690,1660,1690,1660][h],590,k,-8+h*4):g.star(0,0,130,225,11,[YEL,'#ffffff',ORANGE][h%3],ink=9,jag=.2,seed=h);g.text(['BONK','CRUNCH','MINE','NO, MINE','BONK','CRUNCH'][h],0,24,[92,70,92,58,92,70][h],RED,'bang','c',ink=0)
@scene(10.05,12.25)
class ImGood:
    def __init__(s):s.l=tex('letter',512,512,lambda g:(g.text('DEAR FERRARI,',50,90,52,'#444','bar9'),g.text("I'M GOOD.",256,280,84,INK,al='c'),g.stroke([(300,410),(330,360),(350,430),(390,370),(410,430),(470,380)],BLUE,10)),'#fffdf5')
    def world(s,t,r):
        office(r,col='#7fdcff',floor='#ffcf6e',win=False);room_light(r,(0,0,0),6);k=eo(pr(t,10.75,.3));o=fig(r,T(-.35,0,0)@RY(FC+.15),mood='smug' if t>10.9 else 'neutral',**VAS,hands=((lerp(.1,.40,k),lerp(.72,1.0,k),lerp(-.34,-.22,k)),(lerp(.15,.40,k),lerp(.72,1.0,k),lerp(.3,.22,k))),hr=(0,-.03,.05*math.sin(t*2)))
        a_,b_=o['handR'][:3,3],o['handL'][:3,3];b_=a_ if a_[0]>b_[0] else b_;h=b_*(1-k)+(o['handR'][:3,3]+o['handL'][:3,3])/2*k;P_board(r,T(h[0]+.01+.10*(1-k),h[1]+lerp(-.02,.05,k),h[2]+.10)@RY(.15)@RX(-.12)@RZ(-.5*(1-k)),.62,.56,s.l)
        P_box(r,T(1.35,2.3,-5.95),2.6,2.0,.05,'#ffffff');P_box(r,T(1.35,2.3,-5.92),2.35,1.75,.05,'#ffe9a0')
        q=quiet(r,T(1.35,0,-1.55)@RY(FC-.25),hr=(-.18,0,0));steam(r,q['cup'],t)
        r.cam((.55-.12*(t-10),1.42,3.0-.22*(t-10)),(.32,1.30,0),40)
    def over(s,t,g,r):
        if t>10.9:g.bubble("Yeah, I'm good.",900,190,84,back(pr(t,10.9,.2)),(-190,95),maxw=800)
trans(12.25,'slide',.3,dir='l')
@scene(12.25,17.3)
class Shelf:
    """4 years, 2 runner-up cups, a zero that falls over, and Fred follows it out of the door"""
    def __init__(s):
        def zero(b):
            n=36;o=[(math.cos(2*math.pi*i/n)*.62,math.sin(2*math.pi*i/n)*.85) for i in range(n)];h=[(math.cos(2*math.pi*i/n)*.27,math.sin(2*math.pi*i/n)*.48) for i in range(n)];b.extrude(o,.42,T(0,0,-.21),'A',0,[h],'B')
        s.z=mesh('zero3d',zero);s.pl={k:sign(k,YEL,'#24222b',512,128) for k in('2024','2026')};s.yr=[tex(f'a0_yr{k}',256,256,lambda g:(g.rect(0,0,256,76,RED),g.text(str(2023+k),128,196,96,INK,al='c')),'#fffdf5') for k in range(4)]
        s.no=tex('a0_x',256,256,lambda g:(g.line(40,50,216,216,RED,30),g.line(216,50,40,216,RED,30)))
    A,B=np.array([3.55,2.0]),np.array([6.1,-4.6])
    def zpos(s,t):
        """drops onto the bench, tips off the end, rolls out through the door"""
        if t<15.0:
            k=pr(t,14.26,.30);b=t-14.56;return T(2.45,1.06+.85+lerp(3.2,0,ei(k))+(abs(math.sin(b*11))*.16*math.exp(-b*7) if b>0 else 0),0) if t>14.24 else None
        u=t-15.0;d=s.B-s.A;L_=np.linalg.norm(d);d/=L_;yaw=math.atan2(-d[1],d[0])
        if u<.52:k=u/.52;return T(2.45+1.05*k+.05,lerp(1.91,.83,k*k)+.25*math.sin(math.pi*k),1.95*ss(k))@RY(yaw*ss(k))@RZ(-1.3*k)
        v=u-.52;q=v*8.2;th_=-1.3-q/.74;return T(s.A[0]+d[0]*q,math.hypot(.85*math.cos(th_),.62*math.sin(th_))+abs(math.sin(v*9))*.16*math.exp(-v*5),s.A[1]+d[1]*q)@RY(yaw)@RZ(-1.3-q/.74)
    def world(s,t,r):
        w='#7fd3ff';r.light(sun=(-.3,.8,.7),shade=(.55,.52,.8),center=(1.5,1,0),radius=7.5);r.skyc('#ffe28a','#fff4cf');r.fog('#fff4cf',600,.5);P_box(r,T(0,-.05,0),26,.1,22,'#e3a862',id=240)
        P_box(r,T(-3.8,3.9,-3.1),16.4,7.8,.2,w,id=241);P_box(r,T(10.4,3.9,-3.1),7.4,7.8,.2,w,id=241);P_box(r,T(5.55,5.5,-3.1),2.4,4.6,.2,w,id=241);P_box(r,T(-3.8,.15,-2.98),16.4,.3,.06,INK);[P_box(r,T(x,1.6,-2.98),.14,3.2,.2,'#ffffff') for x in(4.40,6.65)];P_box(r,T(5.52,3.22,-2.98),2.4,.14,.2,'#ffffff');P_screen(r,T(5.52,3.62,-2.95),1.2,.42,sign('EXIT','#ffffff',GREEN,256,96))
        for i in range(5):P_tree(r,T(2.5+i*2.6,0,-13-rnd(i)*3)@S(1.2),'#46b868')
        P_rbox(r,T(-.1,1.0,-.1),6.6,.12,1.0,'#8a4f2a');[P_box(r,T(x,.5,-.1),.12,1,.8,'#6e3d20') for x in(-3.1,2.9)];P_box(r,T(-.1,.35,-.45),6.4,.7,.06,'#a5653a')
        # four seasons on the wall, each crossed out on "four years"
        for i in range(4):
            x=-3.1+i*1.55;P_screen(r,T(x,3.35,-2.92),1.05,1.05,s.yr[i],frame='#ffffff');k=stampk(t,12.28+i*.15)
            if k>0:decal(r,T(x,3.28,-2.88)@S(k),1.0,1.0,s.no)
        for i,(x,t0,y) in enumerate([(-2.3,13.04,'2024'),(-.75,13.28,'2026')]):
            k=pr(t,t0-.22,.24);b=t-t0
            if k>0:P_trophy(r,T(x,1.06+3.4*(1-ei(k))+(abs(math.sin(b*12))*.12*math.exp(-b*8) if b>0 else 0),0)@S(1.7),'#d5dbe6');k<1 and nosh(r);P_screen(r,T(x,1.17+3.4*(1-ei(k))+(abs(math.sin(b*12))*.12*math.exp(-b*8) if b>0 else 0),.45),.72,.18,s.pl[y]);k<1 and nosh(r,2)
        z=s.zpos(t)
        if z is not None:r.draw(s.z,z,RED,'#8f1218',flags=NOSHADOW if t<14.56 else 0)
        # him, behind the bench
        zz=z[0,3] if z is not None else 0;q=quiet(r,T(.95,0,-1.15)@RY(FC),hr=(keys(t,[(12,-.45),(13.4,-.45),(14.3,.45),(15.2,.45),(17,.75)]),0,0));steam(r,q['cup'],t)
        if t>14.95:
            # Fred leaves: back to us, one hand up, does not turn round
            v=(t-15.5);d,w_=walk(v,2.75,.85);D=np.array([5.35-3.0,-3.2-3.3]);L_=np.linalg.norm(D);D/=L_;w_['hands']=((w_['hands'][0]),(.12,1.72,.40+.10*math.sin(t*9)));fig(r,T(3.0+D[0]*d,0,3.3+D[1]*d)@RY(math.atan2(-D[1],D[0])),mood='happy',**VAS,**w_)
        c=spline(t,[(12.1,(-2.6,2.1,4.5)),(13.6,(-.7,1.9,4.7)),(14.7,(1.1,1.75,5.0)),(15.6,(2.2,1.7,6.3)),(17.4,(3.2,1.75,5.0))]);r.cam(c,spline(t,[(12.1,(-1.7,2.15,-1)),(13.6,(-.7,1.86,-1)),(14.7,(1.1,1.72,-1)),(15.6,(2.5,1.5,-1)),(17.4,(4.4,1.5,-2))]),44)
    def over(s,t,g,r):
        for t0,t1,a,b in((12.28,13.0,'4','YEARS'),(13.08,14.22,'2','RUNNER-UPS'),(14.30,15.26,'0','TITLES')):
            if t0<t<t1:
                k=back(pr(t,t0,.2))*(1-ei(pr(t,t1-.14,.14)));w=g.tw(a,230)+30+g.tw(b,96)
                with g.at(960,880,max(k,.001),-3):g.text(a,-w/2,60,210,YEL if a!='0' else RED,ink=22,sh=(9,11));g.text(b,-w/2+g.tw(a,230)+30,42,96,'#ffffff',ink=18,sh=(6,8))
trans(17.3,'whip',.3)
STEPS=[(5.2-i*.62,i*.26) for i in range(7)]
def stepsky(r,rad=9,c=(0,1,0)):
    r.skyc('#ffb52e','#ffe28a');r.light(sun=(-.25,.9,.45),shade=(.72,.45,.55),center=c,radius=rad);r.fog('#ffcf5c',900,.5);P_box(r,T(0,-.05,0),80,.1,80,'#ffb52e',id=250)
    for i,(R,y) in enumerate(STEPS):P_cyl(r,T(0,y,0),R,.26,[RED,'#c4161d'][i%2])
def throne(r,t,spot=True):
    stepsky(r);P_chair(r,T(0,STEPS[-1][1]+.26,0)@RY(-math.pi/2)@S(1.25),RED)
TOP=STEPS[-1][1]+.26
@scene(17.3,21.0)
class EmptySeat:
    """the seat gets a cinema sign, then a VACANT board. He is already sitting on the steps"""
    def __init__(s):
        s.a=tex('a0_seat',1024,256,lambda g:(g.text('MOST PRESTIGIOUS SEAT',512,112,74,YEL,al='c',maxw=960),g.text('IN MOTORSPORT',512,214,92,'#ffffff',al='c')),INK);s.v=sign('VACANT',RED,'#fffdf5',512,160)
    def world(s,t,r):
        throne(r,t);u=t-17.3
        # the same red zero rolls in from the left and lies down
        k=eo(pr(t,17.0,1.35));x=lerp(-9.5,-4.4,k);fl=ei(pr(t,18.35,.4));z0=5.2;r.draw(mesh('zero3d'),T(x,lerp(.80,.22,fl),z0)@RX(-fl*math.pi/2)@RZ(-(x+9.5)/.74),RED,'#8f1218')
        for sg in(-1,1):P_cyl(r,T(sg*2.55,.9,.75),.09,4.9,'#ffffff');P_sphere(r,T(sg*2.55,5.85,.75),.16,YEL)
        P_screen(r,T(0,5.05,.85),5.2,1.3,s.a,frame=RED)
        for i in range(22):
            on=(i+int(t*7))%2;xx=-2.55+i*5.1/21
            for yy in(4.30,5.80):P_sphere(r,T(xx,yy,.93),.055,'#fff6c0' if on else '#c98a00',flags=UNLIT if on else 0)
        vk=pr(t,19.60,.26);b=t-19.86
        if vk>0:
            y=4.20-1.30*bounce(pr(t,19.60,.5));sw=.10*math.sin(b*9)*math.exp(-max(0,b)*2.2) if b>0 else 0;[r.tube([(xx,4.38,.80),(xx,y+.3,.80)],.018,INK) for xx in(-.8,.8)];P_screen(r,T(0,y+.36,.86)@RX(sw)@T(0,-.36,0),2.5,.78,s.v,frame=RED)
        th=.62;o=quiet(r,T(math.sin(th)*3.17,STEPS[2][1]+.26,math.cos(th)*3.17)@RY(FC+th*.7),hy=1.0,hip=(0,.33,0),feet=((.52,0,-.16),(.52,0,.16)),knee=((.3,1,-.12),(.3,1,.12)),hr=(.0,.05,0));s.h=o['head'][:3,3];steam(r,o['cup'],t)
        for i in range(12):a=i/12*math.pi*2+u*.25;P_box(r,T(math.cos(a)*7.4,3.4+math.sin(u*2+i)*.25,-3-abs(math.sin(a))*4)@RY(-a)@RX(u+i),.30,.30,.02,[RED,'#ffffff'][i%2])
        a=lerp(-.42,.34,ss(pr(t,17.2,3.8)));R=lerp(12.0,8.9,ss(pr(t,17.1,2.6)));r.cam((math.sin(a)*R,lerp(1.0,3.0,ss(u/3.7)),math.cos(a)*R),(lerp(-.3,.45,ss(u/3.0)),lerp(2.6,2.98,ss(u/3.7)),0),43)
    def over(s,t,g,r):
        p=r.project(s.h);scrib(g,t,18.75,[(p[0]+330,p[1]-190),(p[0]+250,p[1]-60),(p[0]+88,p[1]-5)],'him again',p[0]+330,p[1]-215,84,'#ffffff',20.7,4)
def equity_cake():
    def sec(b,a0,a1,R,y,h,col):
        n=max(3,int((a1-a0)/.16));P=[(0,0)]+[(R*math.cos(a0+(a1-a0)*i/n),R*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)];b.extrude(P,h,T(0,y,0)@RX(-math.pi/2),col)
    def f(a0,a1):
        def q(b):
            for y,h,c,R in((0,.28,'#c4161d',.95),(.28,.09,'#fff4df',.95),(.37,.28,'#e8252b',.95),(.65,.11,'#fff4df',.98)):sec(b,a0,a1,R,y,h,c)
        return q
    # angles run anticlockwise seen from above with +z at -90 degrees: the slice points front right
    a,b=math.radians(-62),math.radians(-8);return mesh('a0_cake',f(b,a+2*math.pi)),mesh('a0_slice',f(a,b)),(a+b)/2
@scene(21.0,25.26)
class Horner:
    """right there: sign planted next to him, then on his knees"""
    def __init__(s):s.sg=tex('fa',512,256,lambda g:(g.text('FREE',256,110,100,RED,al='c'),g.text('AGENT',256,216,100,INK,al='c')),'#fffdf5')
    def world(s,t,r):
        throne(r,t);cut=t>=23.78;z=6.4
        SG=T(2.66,0,z-.30)
        if not cut:P_cyl(r,SG,.26,.10,INK);P_cyl(r,SG,.03,1.75,'#7a4a2b');P_screen(r,SG@T(0,2.05,.05)@RZ(.05*math.sin(t*5)),1.2,.63,s.sg,frame=RED)
        o=quiet(r,T(-1.55,0,5.95)@RY(FC+.35),hr=(.35 if cut else keys(t,[(21,.0),(22.2,0),(22.7,.40)]),0,0));steam(r,o['cup'],t)
        if not cut:
            w=.5+.5*math.sin(t*11);sx=1.45-.30*ss(pr(t,21.95,.28))-.42*ss(pr(t,23.0,.3));hp=.14*math.sin(math.pi*pr(t,21.95,.28))+.14*math.sin(math.pi*pr(t,23.0,.3));fig(r,T(sx,hp,z)@RY(FC-.12),mood='grin',**HOR,hands=((.10,1.70,-.40-.12*w),(.30,1.05,.30)) if t<22.0 else ((.10,.72,-.34),(.18+.16*0,lerp(1.05,1.20,pr(t,22.0,.2)),lerp(.30,.06,pr(t,22.0,.2)))),sq=1+.03*math.sin(t*8),hr=(0,0,.10*math.sin(t*4)))
        else:
            sh=math.sin(t*9);x=lerp(1.10,.62,pr(t,23.8,1.4));fig(r,T(x,0,z)@RY(FC-.55),mood='sad',**HOR,hip=(0,.42,0),feet=((-.33,0,-.13),(-.33,0,.13)),hands=((.36,1.02+.04*sh,-.035),(.36,1.02+.04*sh,.035)),hr=(-.10,.12,.10*sh),lean=(.12+.05*sh,0,0))
            for i in range(6):q=(t*1.5+i/6)%1;P_sphere(r,T(x+(-.16 if i%2 else .16)*(1+q*1.6),1.42+.45*q-1.5*q*q,z+.26+.12*q)@S(.8,1.2,.8),.035*(1-q*.4),'#5fc4ff',flags=NOSHADOW)
        a=ss(pr(t,20.9,2.8));b=ss(pr(t,23.7,1.5))
        if not cut:r.cam((lerp(-1.2,.2,a),lerp(.9,1.25,a),lerp(11.2,10.1,a)),(lerp(.45,.72,a),lerp(1.95,1.72,a),4),42)
        else:r.cam((lerp(1.9,1.2,b),lerp(1.15,.95,b),lerp(9.3,8.9,b)),(lerp(.45,.15,b),1.12,5.9),42)
    def over(s,t,g,r):
        g.name(t,21.3,22.8,'CHRISTIAN HORNER','free agent · very available',560,826,BLUE)
        if 23.85<t<25.26:g.slab('PLEASE?',1570,150,120,'#ffffff',back(pr(t,24.16,.2)) if t>24.16 else 0,-5)
@scene(25.26,27.35)
class Equity:
    """he wants a slice of the team. The team is a cake. He brought a saw"""
    def __init__(s):s.tm=sign('THE TEAM','#ffffff',INK,512,128)
    def world(s,t,r):
        stepsky(r,5,(0,1.2,8));O=T(0,0,8.2);body,sl,mid=equity_cake();P_cyl(r,O,.16,.86,'#ffffff');P_cyl(r,O,.7,.08,'#ffffff');P_cyl(r,O@T(0,.86,0),1.5,.08,'#ffffff');P_cyl(r,O@T(0,.70,0),1.44,.17,TEAL);C=O@T(0,.945,0);r.draw(body,C)
        out=eo(pr(t,26.72,.42))*.52;r.draw(sl,C@T(math.cos(mid)*out,0,-math.sin(mid)*out))
        for x in(-.62,.42):P_cyl(r,C@T(x,.76,-.30),.02,.62,'#ffffff')
        P_screen(r,C@T(-.10,1.30,-.28),1.42,.36,s.tm,frame=YEL);[P_sphere(r,C@T(.72*math.cos(a),.80,-.72*math.sin(a)),.07,RED) for a in np.radians([25,70,115,160,205,250])]
        cutk=pr(t,25.55,1.05);st_=math.sin((t-25.5)*21)*.17*(25.5<t<26.62);dn=eio(pr(t,26.62,.25))
        # he stands on the right, facing the cake; saw in his right hand, slice hand in front
        HM=O@T(2.12,0,-.10)@RY(math.pi-.10);by=lerp(1.86,1.20,cutk);hx=.62-.0+st_*-1;hy=lerp(by+.02,1.08,dn);sh=(lerp(hx,.42,dn),hy,lerp(.10,.36,dn))
        g2=(lerp(.42,.70,eo(pr(t,26.60,.15)))-out*.55,lerp(1.05,1.28,pr(t,26.60,.15)),lerp(-.30,-.52,pr(t,26.60,.15)));o=fig(r,HM,mood='smug' if t<26.72 else 'grin',**HOR,hands=(g2,sh),lean=(.16*(1-dn),0,0),hr=(.50,-.05,0));h=o['handR'][:3,3]
        BL=T(h[0]-.10,h[1],h[2])@RY(.10*(1-dn))@RZ(lerp(-.05,-1.15,dn)*-1);P_box(r,BL@T(-.60,-.02,0),1.10,.17,.018,'#dfe6f2');P_rbox(r,BL@T(.02,0,0),.20,.15,.05,'#7a4a2b',.015);[P_box(r,BL@T(-1.12+i*.10,-.115,0)@RZ(math.pi/4),.05,.05,.016,'#dfe6f2') for i in range(11)]
        if 25.6<t<26.6:
            for i in range(14):q=(t*3+rnd(i))%1;P_box(r,T(h[0]-.55+(rnd(i,2)-.5)*.7,by-.04+.5*q-1.1*q*q,h[2]+.1+q*.6*rnd(i,3))@RZ(i+t*8),.06,.05,.05,[RED,'#fff4df'][i%2])
        q=quiet(r,O@T(-1.72,0,-.95)@RY(FC+.35),hr=(.35,0,0));steam(r,q['cup'],t)
        a=ss(pr(t,25.2,2.2));r.cam((lerp(-.75,.35,a),lerp(2.0,2.25,a),8.2+lerp(4.3,3.65,a)),(lerp(.10,.22,a),1.55,8.2),43)
    def over(s,t,g,r):
        if t>26.3:g.slab('EQUITY',1530,170,140,YEL,back(pr(t,26.3,.2)),-5)
trans(27.35,'whip',.34)
@scene(27.35,32.4)
class FoldHQ:
    """the company folds itself flat like a cardboard box; he watches from the fence"""
    def __init__(s):s.fl=sign('THIS WAY UP',RED,'#d9a066',512,128);s.nm=sign('RED CAR FACTORY','#ffffff',RED,1024,128)
    def world(s,t,r):
        r.skyc('#36b3ff','#ffeec8',sun=True,sund=(.42,.30,-.9),sunsize=.10,sunc='#fff6cf');r.light(sun=(-.4,.7,.55),shade=(.60,.48,.76),center=(1,1,8),radius=17);r.fog('#ffeec8',600,.7);ground(r,'#8fd66b',0)
        k=eio(pr(t,28.85,1.35));a=k*math.pi/2*.99;W_,H_,D=16,6.5,10;c='#fff4df'
        def wall(M,w,h,col,te=None):
            P_box(r,M@T(0,h/2,0),w,h,.25,col)
            for i in range(int(w/2.6)):P_box(r,M@T(-w/2+1.4+i*2.6,h*.55,.14),1.5,1.5,.05,'#7fd3ff')
            if te is not None:P_screen(r,M@T(0,h-.95,.17),min(w*.75,11),1.3,te,frame=RED)
        wall(T(0,.02,D/2)@RX(a),W_,H_,c,s.nm);wall(T(0,.06,-D/2)@RY(math.pi)@RX(a),W_,H_,c);wall(T(W_/2,.10,0)@RY(math.pi/2)@RX(a),D,H_,mixc(c,RED,.12));wall(T(-W_/2,.14,0)@RY(-math.pi/2)@RX(a),D,H_,mixc(c,RED,.12))
        P_box(r,T(0,lerp(H_+.15,.35,ei(pr(t,29.2,.85))),0),W_+.6,.3,D+.6,RED)
        if t>30.42:
            b=back(pr(t,30.42,.4));P_box(r,T(0,1.5*b+.4,0)@RY(.25),5.0*b+.01,3.0*b+.01,3.6*b+.01,'#d9a066');P_screen(r,T(0,1.5*b+.4,0)@RY(.25)@T(0,0,1.92)@S(max(b,.01)),3.6,.9,s.fl,frame='#c28a50')
        for i in range(12):P_tree(r,T(-26+i*4.8,0,-13-rnd(i)*4)@S(1+rnd(i,2)*.6),['#2f9e55','#46b868'][i%2])
        # fence and the man leaning on nothing
        for i in range(17):
            x=-12+i*1.5
            P_box(r,T(x,.55,12.9),.10,1.1,.10,'#ffffff')
        [P_box(r,T(0,y,12.9),25,.10,.05,'#ffffff') for y in(.42,.88)]
        o=quiet(r,T(3.2,0,13.75)@RY(FC-.55+.25*0),hr=(keys(t,[(28.4,0),(29.0,-.65),(31.0,-.65),(31.5,0)]),0,0));steam(r,o['cup'],t)
        # the British guy arrives with his slice, and is told
        if t>29.7:
            v=cl(t-29.7,0,1.05);d,w=walk(v,2.6,.8);stp=v>=1.05;w['hands']=((.40,1.06,-.12),(.40,1.06,.12));f=fig(r,T(-3.15+d,0,14.2)@RY(lerp(0,FC+.12,eio(pr(t,30.72,.25)))),mood='grin' if t<31.06 else 'sad',**HOR,**(dict(hands=w['hands']) if stp else w),hr=(0,-.12*pr(t,31.1,.2),0));h=(f['handL'][:3,3]+f['handR'][:3,3])/2;P_cyl(r,T(h[0],h[1]+.045,h[2]),.24,.02,'#ffffff');_,sl,mid=equity_cake();r.draw(sl,T(h[0],h[1]+.066,h[2])@RY(-mid+(0 if not stp else -1.2))@T(-.16,0,0)@S(.36))
        if t>30.05:
            for i in range(16):q=pr(t,30.05+(i%4)*.03,1.0);q<1 and P_smoke(r,(-9+i*1.2,.35+q*1.5,11.6+q*.5+(i%3)*.2),(.9+q)*(1-q)*1.0+.02,'#fff1d6',i)
        u=t-27.35;a_=ss(pr(t,27.3,3.0));b_=ss(pr(t,30.2,2.0));r.cam((lerp(-3.2,1.1,a_)+.7*b_,lerp(1.0,1.9,a_)+.5*b_,lerp(20.5,18.6,a_)-.4*b_),(lerp(-.6,.9,a_),lerp(3.1,2.0,a_)-.1*b_,8),44)
    def over(s,t,g,r):
        if t>31.0:g.stamp('0 SHARES',610,230,140,RED,lerp(1.45,1,eo(pr(t,31.04,.14))),-6)
ENG_=dict(outfit='team',c1=BLUE,c2='#ffffff',legs='#24407a',hair='side',hairc='#3a2618',skin=1)
@scene(32.4,35.2)
class Interim:
    """one big chair, one small CEO: he dusts it, hops in, and it swallows him"""
    def __init__(s):s.st=tex('a0_int',256,128,lambda g:(g.text('INTERIM',128,60,54,RED,al='c'),g.text('(sorry)',128,108,40,INK,'bar',al='c')),'#fffdf5')
    def world(s,t,r):
        stepsky(r,6,(0,TOP+.8,0));Y=TOP;sp=0
        P_chair(r,T(0,Y,0)@RY(FC+.10)@S(1.75),RED)
        o=quiet(r,T(-1.28,Y-.26,-.42)@RY(FC+.22),hr=(.30*pr(t,33.0,.4),0,0));steam(r,o['cup'],t)
        j=pr(t,33.72,.42);sk=.13*math.sin(pr(t,34.14,.30)*math.pi)+.10*pr(t,34.30,.5);sg=.84+.10
        if t<33.72:
            # dusts the seat with his sleeve
            w=math.sin(t*17)*.13*pr(t,32.5,.2)*(1-pr(t,33.5,.15));fig(r,T(1.05,Y-.0,.42)@RY(math.pi+.45)@S(.8),mood='happy',**VIG,hands=((.10,.72,-.34),(.50,1.12,.02+w)),lean=(.18,0,0),hr=(.55,-.05,0))
        else:
            x=lerp(1.05,0,ss(j));z=lerp(.42,.12,ss(j));y=Y+lerp(0,.62,j)+1.0*math.sin(math.pi*j)*(j<1)-sk;yaw=lerp(math.pi+.45,2*math.pi+FC+.10,ss(j));q=1-pr(t,34.14,.12)*0
            kw=dict(hip=(0,.52,0),feet=((.40,.22+.07*math.sin(t*8),-.14),(.40,.22-.07*math.sin(t*8),.14)),knee=((.3,1,-.1),(.3,1,.1)),hands=((.16,.72,-.40),(.16,.72,.40))) if j>=1 else dict(hands=((.1,1.6,-.42),(.1,1.6,.42)))
            fig(r,T(x,y,z)@RY(yaw)@S(.8),mood='shock' if t<34.35 else 'worried',**VIG,**kw)
        a=ss(pr(t,32.3,1.6));b=ss(pr(t,33.9,1.2));r.cam((lerp(-1.1,.55,a)-.35*b,Y+lerp(1.0,1.30,a)-.1*b,lerp(5.9,4.9,a)-.65*b),(lerp(-.45,-.1,a),Y+1.12,0),41)
    def over(s,t,g,r):
        g.name(t,33.05,35.05,'BENEDETTO VIGNA','CEO · interim boss',90,790,TEAL)
@scene(35.2,37.75)
class Choice:
    """Elkann in close-up between two very keen, very qualified people. And one other man"""
    def __init__(s):s.a=sign('ENGINEER','#ffffff',BLUE,512,128);s.b=sign('EX-DRIVER',INK,YEL,512,128)
    def world(s,t,r):
        stepsky(r,5,(0,1.2,8));e=pr(t,36.0,.25);w=lambda k:math.sin(t*12+k)*.06*e
        for x,d,kw,tx,k in((-1.80,.45,dict(ENG_,headset=INK),s.a,0),(2.12,-.45,dict(outfit='race',c1='#ffffff',c2=TEAL,legs='#ffffff',hair='short',hairc='#a06a3a',skin=3),s.b,2)):
            M=T(x,abs(math.sin(t*8+k))*.10*e,8.0)@RY(FC+d);o=fig(r,M,mood='happy' if t<36.0 else 'grin',**kw,hands=((.24,lerp(.95,1.86,back(e)),-.26),(.24,lerp(.95,1.86,back(e)),.26)));h=(o['handL'][:3,3]+o['handR'][:3,3])/2;P_screen(r,T(h[0],h[1]+.25+w(k),h[2]+.10)@RY(d*.5)@RZ(w(k)),1.18,.36,tx,frame='#ffffff')
        lk=keys(t,[(35.2,0),(36.3,0),(36.55,.62),(36.85,.62),(37.05,-.62),(37.3,-.62),(37.5,0)])
        fig(r,T(-.10,0,9.6)@RY(FC),mood='neutral' if t<36.5 else 'worried',**ELK,hands=((.05,.72,-.34),(.24,1.33,.05)),hr=(lk,.04,0),sq=1+.02*math.sin(t*3))
        o=quiet(r,T(.72,0,8.55)@RY(FC-.06));steam(r,o['cup'],t);s.h=o['head'][:3,3]
        P_chair(r,T(0,TOP,0)@RY(FC)@S(1.75),RED);fig(r,T(0,TOP+.40,.12)@RY(FC)@S(.8),mood='worried',**VIG,hip=(0,.52,0),feet=((.40,.22,-.14),(.40,.22,.14)),knee=((.3,1,-.1),(.3,1,.1)),hands=((.16,.72,-.40),(.16,.72,.40)))
        a=ss(pr(t,35.1,2.7));r.cam((lerp(.75,-.12,a),lerp(1.45,1.60,a),lerp(12.9,12.5,a)),(lerp(.18,.06,a),1.55,8.5),40)
    def over(s,t,g,r):
        g.name(t,35.45,37.2,'JOHN ELKANN','chairman',90,790,PURPLE)
trans(37.75,'dots',.4)
SEG=[('ENGINEER',BLUE),('EX-DRIVER',TEAL),('ANYONE',ORANGE),('ENGINEER',PURPLE),('EX-DRIVER',PINK),('ANYONE',GREEN),('A TEAM BOSS',YEL),('ANYONE',RED)]
def wheel_tex():
    def f(g):
        for i,(n,c) in enumerate(SEG):
            with g.at(512,512,1,i*45):p=skia.Path();p.moveTo(0,0);p.arcTo(skia.Rect.MakeLTRB(-500,-500,500,500),-22.5,45,False);p.close();g.poly(p,c,ink=9)
        for i,(n,c) in enumerate(SEG):
            with g.at(512,512,1,i*45):g.text(n,474,24,68,'#ffffff' if c not in(YEL,) else INK,al='r',maxw=350,ink=8 if c!=YEL else 0)
        g.circle(512,512,496,None,1,18);g.circle(512,512,64,CREAM,1,10)
    return tex('cvwheel',1024,1024,f)
def diffm():
    def f(b):
        b.torus(.20,.045,RX(math.pi/2),'A',GLOSS,24,8);[b.box(.055,.06,.09,RZ(i*math.pi/8)@T(0,.255,0),'A') for i in range(16)];b.cyl(.045,.86,RZ(0)@RX(math.pi/2),'B',GLOSS,12);b.cyl(.13,.16,T(0,0,.14)@RX(math.pi/2),'C',GLOSS,14,.07);b.cyl(.13,.16,T(0,0,-.14)@RX(-math.pi/2),'C',GLOSS,14,.07);[b.box(.30,.05,.09,RZ(a),'B') for a in(0,math.pi/2)]
    return mesh('a0_diff',f)
@scene(37.75,43.55)
class Wheel:
    """a wheel of sensible candidates: it lands on each one as it is said, and each one is crossed out"""
    LAND=[(38.55,0),(39.72,1),(40.78,2)]
    def __init__(s):s.w=wheel_tex();s.x=tex('a0_xx',512,256,lambda g:[g.line(*p,c,w) for c,w in(('#ffffff',30),(RED,18)) for p in((30,30,482,226),(482,30,30,226))]);s.tg=sign('DIFFERENTIAL',INK,'#fffdf5',512,96)
    def ang(s,t):
        k=math.pi*2;a=lerp(-1.7*k,0,eo(pr(t,37.55,1.0)));a+=(k+math.pi/4)*eo(pr(t,38.98,.74));a+=(k+math.pi/4)*eo(pr(t,40.08,.70))
        if t>42.0:v=t-42.0;a+=v*v*11
        return a
    def world(s,t,r):
        r.skyc('#6a48e0','#b39bff','#7c4dff');r.light(sun=(-.35,.6,.9),shade=(.55,.42,.85),center=(0,2,0),radius=8);P_box(r,T(0,-.05,0),60,.1,60,'#8a5cff',id=250)
        if 41.32<=t<42.62:
            # cutaway: Elkann holds one upside down
            tw_=t*1.0;o=fig(r,T(-.10,0,0)@RY(FC),mood='worried' if t<42.1 else 'dead',**ELK,hands=((.44,1.08,-.27),(.44,1.08,.27)),hr=(.12*math.sin(t*3),-.10,.16*math.sin(t*2.2)));h=(o['handL'][:3,3]+o['handR'][:3,3])/2;tu=eio(pr(t,41.55,.3))*math.pi+eio(pr(t,42.1,.3))*math.pi
            D=T(h[0],h[1]+.02,h[2]+.06)@RY(math.pi/2-.42)@RZ(t*2.2);r.draw(diffm(),D,'#d5dbe6','#3a3a48',YEL)
            P_screen(r,T(h[0],h[1]-.44,h[2]+.12)@RZ(.05*math.sin(t*4)),1.10,.24,s.tg,frame=YEL);[r.tube([(h[0]+x,h[1]-.30,h[2]+.10),(h[0]+x*.95,h[1]-.02,h[2]+.02)],.008,INK) for x in(-.36,.36)]
            q=quiet(r,T(1.02,0,-.75)@RY(FC-.18),hr=(-.30,-.06,0));steam(r,q['cup'],t);u=pr(t,41.3,1.4);r.cam((lerp(-.25,.15,u),1.50,lerp(3.3,2.95,u)),(.24,1.07,0),40);return
        fly=pr(t,42.80,.85);jig=math.sin(t*34)*.05*pr(t,42.3,.4);M=T(jig,2.75+abs(jig)*.5,0)
        if fly>0:M=T(fly*1.6,2.75+fly*3.9,fly*1.9)@RY(fly*.8)@RX(-fly*.6)
        P_box(r,T(0,1.3,-.40),.4,2.7,.3,INK);P_box(r,T(0,.10,-.4),1.8,.2,1.0,INK);fly>0 and P_cyl(r,T(0,2.75,-.3)@RX(math.pi/2),.10,.35,'#d5dbe6')
        P_cyl(r,M@RX(math.pi/2)@T(0,-.12,0),2.3,.2,'#ffffff');P_board(r,M@T(0,0,.10)@RZ(s.ang(t)),4.5,4.5,s.w,ds=False)
        # pointer at three o'clock, so the winning word reads level
        P_box(r,T(2.95,1.4,-.40),.16,2.8,.16,INK);P_cone(r,T(2.95,2.75,.12)@RZ(math.pi/2),.22,.62,RED);P_box(r,T(2.95,2.75,-.14),.22,.30,.5,RED)
        for (tl,i) in s.LAND:
            k=stampk(t,tl+.10,.12);a0=i*(2*math.pi+math.pi/4)
            if k>0:decal(r,M@RZ(s.ang(t)-a0)@T(1.32,0,.115+.004*i)@S(min(k,1.9)),1.72,.84,s.x)
        hit=any(tl+.08<t<tl+.45 for tl,_ in s.LAND);fig(r,T(-3.15,0,.9)@RY(-.95),mood='shock' if t>42.6 else 'worried' if hit else 'neutral',**ELK,hands=((.1,.72,-.34),(.45,1.0+.45*math.sin(min(max(0,t-[37.75,38.95,40.05][0 if t<38.9 else 1 if t<40.0 else 2]),.5)*6.28),.05)),hr=(.35,.12,0))
        q=quiet(r,T(3.85,0,.95)@RY(FC-.30),hr=(-.30 if t<42.8 else keys(t,[(42.8,-.3),(43.2,0)]),0,0));steam(r,q['cup'],t)
        r.cam(keys(t,[(37.7,(-.9,2.0,8.9)),(39.0,(.5,2.25,7.4)),(41.2,(.9,2.35,6.7)),(41.4,(.6,1.9,7.6)),(43.6,(1.0,1.6,7.9))]),keys(t,[(37.7,(0,2.35,0)),(39.0,(.45,2.4,0)),(41.2,(.6,2.4,0)),(41.4,(.4,2.35,0)),(43.6,(.75,3.5,0))]),44)
    def over(s,t,g,r):pass
@scene(43.55,45.0)
class Hired:
    """he catches the wheel without spilling. Elkann's mind leaves on a spring"""
    B=False
    def __init__(s):
        def cv(g):
            g.rect(24,24,464,976,None,1,12,8);g.text('CURRICULUM VITAE',256,104,42,RED,al='c',maxw=420);g.circle(256,226,84,'#ffd9a0',1,8);g.poly(g.smooth([(196,226),(200,166),(256,138),(312,166),(316,226),(300,276),(256,290),(212,276)],True),'#1b1b20',ink=5);g.rect(206,202,100,40,'#7fe9ff',1,14);g.text('R. PATTINSON',256,384,58,al='c',maxw=430)
            for i,(n,v,c) in enumerate([('AERO',0,GREY),('STRATEGY',0,GREY),('DIFFERENTIALS',0,GREY),('STARING',1,RED)]):y=458+i*128;g.text(n,56,y,52,f='bar9');g.rect(56,y+18,400,44,'#e6dcc6',1,8,5);v and g.rect(56,y+18,400,44,c,1,8,5)
        s.x=tex('a0_xx',512,256,lambda g:[g.line(*p,c,w) for c,w in(('#ffffff',30),(RED,18)) for p in((30,30,482,226),(482,30,30,226))]);s.cv=tex('cv',512,1024,cv,'#fffdf5');s.sp=mesh('a0_spring',lambda b:b.tube([(.045*math.cos(a),a/43.98,.045*math.sin(a)) for a in np.linspace(0,43.98,100)],.010,'A',seg=5));s.br=mesh('a0_mind',lambda b:[b.sphere(q,T(x,y,z),'A',0,12,8) for x,y,z,q in[(-.05,.08,.05,.09),(.05,.08,.05,.09),(-.05,.08,-.05,.09),(.05,.08,-.05,.09),(0,.13,.0,.09),(-.08,.05,0,.07),(.08,.05,0,.07)]])
    def world(s,t,r):
        r.skyc(*(('#ffc21a','#ffe9a0','#ffc21a') if s.B else ('#ff5a4a','#ffb08a','#ff5a4a')));r.light(sun=(-.4,.6,.8),shade=(.50,.40,.66),rim=.6,rimc=(1,.86,.6),center=(0,1,0),radius=7);P_box(r,T(0,-.05,0),60,.1,60,'#ffb52e' if s.B else '#ff4a3f',id=250);B=s.B
        # catch: comes in spinning from the upper left, stops dead against his raised hand
        c=pr(t,43.42,.40);e=c*c;hs=lerp(.6,1,eo(pr(t,43.4,.3)));o=quiet(r,T(0,0,0)@RY(FC+.10),hands=((.34,1.10,-.20),(lerp(.06,.24,hs),lerp(.72,1.44,hs),.54)),hr=(0,0,0));steam(r,o['cup'],t)
        h=o['handR'][:3,3];st_=.05*math.exp(-(t-43.82)*9)*math.sin((t-43.82)*40) if t>43.82 else 0;R_=1.28;wx=T(lerp(-6.5,h[0]-R_-.045,e)-abs(st_),lerp(4.6,h[1]+.10,e),h[2]);spin=lerp(-13,0,eo(c)) if c<1 else 0
        P_cyl(r,wx@RX(math.pi/2)@T(0,-.05,0),R_,.1,'#ffffff');P_board(r,wx@T(0,0,.055)@RZ(spin),R_*1.955,R_*1.955,wheel_tex(),ds=False);[decal(r,wx@T(0,0,.062+.003*i)@RZ(spin-i*math.pi/4)@T(.735,0,0),.955,.467,s.x) for i in range(3)]
        if not B:
            j=abs(math.sin((t-43.55)*7.5))*.16*(t>43.9);up_=back(pr(t,44.02,.22),2.6);f=fig(r,T(1.75,j,.15)@RY(FC-.25),mood='shock' if t<43.95 else 'grin',**dict(ELK,hair='bald'),hands=((.12,1.68,-.42),(.12,1.68,.42)) if t>43.95 else ((.2,1.2,-.3),(.2,1.2,.3)),hr=(0,.05,.12*math.sin(t*11)*(t>44)));H=f['head']
            L_=up_*(.42+.05*math.sin(t*17));sw=.16*math.sin(t*10)*up_;X=H@RX(sw)
            if up_>.03:r.draw(s.sp,X@T(0,.12,0)@S(1,max(L_,.01),1),'#d5dbe6');r.draw(s.br,X@T(0,.12+L_,0)@S(.85),'#ff9ac0')
            r.draw(mesh('hair_puff'),X@T(0,(L_+.10)*(up_>.03),0)@RZ(.30*up_),ELK['hairc'])
            r.cam((lerp(-.1,.35,ss(pr(t,43.5,1.5))),1.45,lerp(5.4,4.9,ss(pr(t,43.5,1.5)))),(.15,1.42,0),42)
        else:
            k=1;P_board(r,T(lerp(6,1.62,k),1.40,.55)@RY(-.16)@RZ(-.03),1.05,2.1,s.cv);a=ss(pr(t,45,3.2));r.cam((lerp(.15,.42,a),lerp(1.30,1.40,a),lerp(4.4,4.0,a)),(.34,1.34,0),42)
    def over(s,t,g,r):
        if 43.80<t<44.0:g.speed(760,460,t,40,'#ffffff',.6,300)
        g.name(t,45.35,48.0,'ROBERT PATTINSON','actor · stares at things',90,790)
        if t>47.0:g.slab('HIRED',470,250,170,YEL,stampk(t,47.0),-8)
@scene(45.0,48.2)
class HiredCV(Hired):
    """a real cut: new colour, new angle, his CV already in frame"""
    B=True
trans(45.0,'slide',.26,dir='l')
trans(48.2,'slide',.34,dir='r')
def page(m,d0):
    def f(g):
        g.rect(0,0,1024,230,RED);g.text(m,512,172,150,'#ffffff',al='c',maxw=960);g.text('2026',512,330,96,RED,'bar9',al='c')
        for i in range(31 if d0==0 else 30):j=i+(1 if d0==0 else 6);x,y=112+(j%7)*134,440+(j//7)*108;g.text(i+1,x,y,72,INK if j%7<5 else RED,'bar9','c')
    return tex('a0_pg'+m,1024,1024,f,'#fffdf5')
@scene(48.2,50.35)
class Earlier:
    """one month earlier: the giant page falls back over the top, from December to November"""
    def world(s,t,r):
        r.skyc('#12c6b4','#c8fff2');room_light(r,(0,1.4,0),6);r.skyc('#12c6b4','#c8fff2');P_box(r,T(0,-.05,0),40,.1,20,'#0fae9f');P_box(r,T(0,3.4,-1.5),40,8,.2,'#19c7b3');[P_box(r,T(-9+i*2.0,3.4,-1.38),.95,8,.02,'#2bd6c2',flags=NOINKI) for i in range(11)]
        C=T(.85,1.95,-1.1);W_=2.9;P_box(r,C@T(0,0,-.10),W_+.24,W_+.24,.14,INK);P_board(r,C@T(0,0,.0),W_,W_,page('DECEMBER',0),ds=False)
        hinge=C@T(0,W_/2,.03);a=lerp(math.pi*.98,0,bounce(pr(t,48.72,.72))) if t>48.4 else math.pi*.98
        P=hinge@RX(-a)
        if a<math.pi*.93:P_box(r,P@T(0,-W_/2,-.005),W_,W_,.008,'#fffdf5');P_board(r,P@T(0,-W_/2,.006),W_,W_,page('NOVEMBER',1),ds=False)
        for i in range(9):P_cyl(r,C@T(-1.28+i*.32,W_/2+.02,.03)@RX(math.pi/2)@T(0,-.05,0),.045,.12,'#d5dbe6')
        o=quiet(r,T(-1.45,0,.55)@RY(FC+.20),hr=(keys(t,[(48.7,0),(49.3,.0),(49.6,.45)]),0,0));steam(r,o['cup'],t);u=ss(pr(t,48.2,2.2));r.cam((lerp(-1.3,.25,u),lerp(1.3,1.65,u),lerp(5.3,4.1,u)),(lerp(.15,-.35,u),lerp(1.80,1.74,u),-.5),42)
    def over(s,t,g,r):pass
@scene(50.35,52.12)
class Broke:
    """he touches the internet with one finger"""
    def __init__(s):
        def scr(ck):
            def f(g):
                g.grad('#2f8bff','#12c6b4',0,0,1024,640);g.rect(0,0,1024,96,'#ffffff');[g.circle(48+i*52,48,17,c,1,5) for i,c in enumerate((RED,YEL,GREEN))];g.rect(220,22,740,54,'#e9edf5',1,27,5);g.text('www.everything',250,62,38,GREY,'bar9');g.text('THE INTERNET',512,330,124,'#ffffff',al='c',ink=22,maxw=930);[g.text(q,180+i*220,520,110,c,'black','c',ink=16) for i,(q,c) in enumerate(((':)',YEL),(':D','#ffffff'),(':)',PINK),(':|',YEL)))]
                if ck:
                    g.fill('#1b2350',.45)
                    for i in range(15):
                        a=i/15*6.283+rnd(i)*.4;P=[(170,460)]
                        for j in range(1,8):P.append((170+math.cos(a+(rnd(i,j)-.5)*.5)*j*150,460+math.sin(a+(rnd(i,j)-.5)*.5)*j*150))
                        g.stroke(P,'#ffffff',12,smooth=False);g.stroke(P,INK,4,smooth=False)
                    for q in(1,2.2,3.6):g.stroke([(170+math.cos(i/15*6.283)*q*110*(1+.25*rnd(i,int(q))),460+math.sin(i/15*6.283)*q*110*(1+.25*rnd(i,int(q)))) for i in range(16)],'#ffffff',7,smooth=False)
            return tex(f'a0_net{ck}',1024,640,f,'#2f8bff')
        s.a,s.b=scr(0),scr(1)
    def world(s,t,r):
        r.skyc('#ff8a3c','#ffe0a0');room_light(r,(0,1.4,0),6);r.skyc('#ff8a3c','#ffe0a0');P_box(r,T(0,-.05,0),40,.1,24,'#ffb04a');P_box(r,T(0,3.4,-4.2),40,8,.2,'#ff9a45')
        ck=t>51.40;u=t-51.40;fall=ei(pr(t,51.62,.45))*1.36;Q=T(1.0,.12,-.9)@RX(-fall);jt=math.sin(t*60)*.03*math.exp(-max(0,u)*7)*ck
        P_box(r,T(1.0,.06,-.9),2.4,.12,.8,INK);P_box(r,Q@T(0,.35,-.05),.5,.7,.16,INK);P_screen(r,Q@T(jt,1.85,.08),3.7,2.31,s.b if ck else s.a,frame='#ffffff')
        k=eio(pr(t,51.05,.33))*(1-eio(pr(t,51.70,.2)));tn=eio(pr(t,51.72,.33));o=quiet(r,T(-1.27,0,-.37+.35*tn)@RY(lerp(1.1,FC,tn)),hands=((.32,1.14,-.22),(lerp(.05,.54,k),lerp(.72,1.44,k),lerp(.35,.22,k))),hr=(-.25*(1-tn),0,0));steam(r,o['cup'],t)
        if ck and u<.9:
            for i in range(34):
                a=rnd(i)*6.28;v=1+rnd(i,2)*2.6;p=(-.45+math.cos(a)*v*u*1.1+.5*rnd(i,4),1.45+math.sin(a)*v*u-4.6*u*u,-.62+(.4+rnd(i,3)*1.7)*u);p[1]>.02 and P_box(r,T(*p)@RZ(a+u*9)@RX(u*8+i),.16*(1-u*.5),.11,.02,['#7fe9ff','#ffffff','#2f8bff'][i%3])
        for i,(x,z) in enumerate([(3.35,.5),(4.1,-.3)]):st=ck;fig(r,T(x,abs(math.sin(t*13+i))*.08*ck,z)@RY(math.pi+.75),mood='scream' if ck else 'happy',outfit='suit',c1=[TEAL,PURPLE][i],c2='#ffffff',hair=['long','short'][i],hairc='#7a3b1e',skin=i+1,hands=((.05,1.70,-.36),(.05,1.70,.36)) if ck else ((.36,1.15,-.05),(.36,1.12,.06)))
        a=ss(pr(t,50.3,1.7));r.cam((lerp(1.3,-.2,a),lerp(1.5,1.65,a),lerp(5.6,5.0,a)),(lerp(.9,.45,a),lerp(1.65,1.5,a),-.4),42)
    def over(s,t,g,r):pass
@scene(52.12,54.0)
class Landing:
    """he lands the role. Literally"""
    def __init__(s):s.pc=mesh('a0_chute',lambda b:[b.tris([(math.cos(a0)*r0,y0,math.sin(a0)*r0),(math.cos(a1)*r0,y0,math.sin(a1)*r0),(math.cos(a1)*r1,y1,math.sin(a1)*r1),(math.cos(a0)*r1,y1,math.sin(a0)*r1)],[(0,2,1),(0,3,2)] if q else [(0,1,2),(0,2,3)],'A' if i%2 else 'B') for q in(0,1) for i in range(12) for a0,a1 in((i*math.pi/6,(i+1)*math.pi/6),) for (r0,y0),(r1,y1) in zip([(1.6,0),(1.45,.55),(1.0,1.0),(.5,1.22)],[(1.45,.55),(1.0,1.0),(.5,1.22),(.01,1.28)])])
    def world(s,t,r):
        r.skyc('#2f9bff','#d8f4ff');day_=r.light(sun=(-.45,.75,.65),shade=(.58,.52,.80),center=(0,1,0),radius=7);r.fog('#d8f4ff',400,.6);P_box(r,T(0,-.05,0),80,.1,60,'#ffd98a',id=250);P_box(r,T(0,.0,1),2.6,.03,18,RED,id=249);[P_box(r,T(sg*1.2,.012,1),.10,.03,18,YEL,id=248) for sg in(-1,1)]
        for i in range(6):P_palm(r,T(-10+i*4,0,-9-(i%2)*2)@S(.9))
        l=52.36;y=max(0,lerp(8.5,0,pr(t,l-.36,.36)));u=t-l;q=.17*math.exp(-max(0,u)*8)*math.cos(max(0,u)*20) if u>0 else -.10
        o=quiet(r,T(0,.02+y,0)@RY(FC),sq=1-q,feet=((.0,0,-.16),(.0,0,.16)));steam(r,o['cup'],t)
        if 0<u<.8:
            for i in range(16):a=i*math.pi/8;k=u/.8;P_smoke(r,(math.cos(a)*(.5+k*2.3),.12+k*.35,math.sin(a)*(.5+k*1.8)),(.24+k*.3)*(1-k)*1.4+.01,'#fff1d6',i)
        if u>0:
            for i in range(9):a=i*2.4+.3;P_box(r,T(math.cos(a)*(.5+.13*i),.03,math.sin(a)*(.35+.08*i))@RY(-a),.55*eo(u*8),.012,.05,INK,flags=NOSHADOW)
        cy=max(.02,lerp(7.6,1.0,pr(t,52.3,1.9)));cx=1.9+.35*math.sin(t*2.4);r.draw(s.pc,T(cx,cy+1.2,-2.9)@RZ(.16*math.sin(t*2.4)),RED,'#ffffff');[r.tube([(cx+math.cos(a)*1.55,cy+1.2,-2.9+math.sin(a)*1.55),(cx+.1,cy-.9,-2.9)],.012,INK) for a in np.arange(6)*math.pi/3]
        for i in range(8):
            sg=-1 if i%2 else 1;z=1.4-(i//2)*1.15;w=u>0;f=fig(r,T(sg*2.15,abs(math.sin(t*9+i))*.10*w,z)@RY(math.pi if sg>0 else 0)@RY(-.5*sg*1),mood='shock' if u<.25 else 'grin',outfit='suit',c1=[TEAL,PURPLE,ORANGE,BLUE][i//2],c2='#ffffff',skin=i%5,hair=['short','puff','long','side'][i%4],hairc=['#a06a3a','#7a3b1e','#e0b060','#cfcfd6'][(i*3)%4],hands=((.36,1.36,-.10),(.36,1.36,.10)));h=(f['handL'][:3,3]+f['handR'][:3,3])/2;P_rbox(r,T(*h)@RY(0),.16,.15,.24,INK,.02);fl=rnd(int(t*9),i)>.72 and u>.1;fl and P_sphere(r,T(h[0]-sg*.12,h[1]+.10,h[2]),.11,'#ffffff',flags=UNLIT|NOSHADOW)
        a=ss(pr(t,52.1,1.9));r.cam((lerp(-1.3,.5,a),lerp(.45,1.0,a),lerp(5.0,4.3,a)),(lerp(0,.1,a),lerp(1.55,1.5,a),0),44)
    def over(s,t,g,r):
        if t>52.98:g.slab('JAMES BOND',960,205,180,'#ffffff',stampk(t,52.98),-4)
@scene(54.0,56.0)
class Still:
    """and still the other job: a rooftop, a huge moon, and a pigeon with no respect"""
    def world(s,t,r):
        r.skyc('#2b1fa8','#ff5fa0','#5a35c8');r.light(sun=(.35,.65,.75),sunc=(.95,.95,1.25),shade=(.50,.42,.92),rim=1.,rimc=(.3,.95,1),center=(0,10,0),radius=6);r.fog('#b04ac8',150,.75);Y=9.0
        P_sphere(r,T(-1.6,14.6,-34),8.6,'#ffe9a6',flags=NOSHADOW|NOINKI|MATTEI)
        for i in range(22):a=i*2.399;R=17+rnd(i)*26;x,z=math.cos(a)*R,-abs(math.sin(a))*R-7;P_block(r,T(x,-22,z),7+rnd(i,2)*3,22+rnd(i,3)*15+(-7 if abs(x)<9 else 2),7,['#4a3ad0','#6a45e0','#8a4fd8'][i%3],YEL if i%2 else '#7fe9ff',lit=True,seed=i)
        P_block(r,T(0,-21,-2.6),7,Y+21-.6,6,'#5a45d8',YEL,lit=True,seed=1);P_box(r,T(0,Y-.32,-2.6),7.6,.62,6.5,'#8a6cff');P_box(r,T(0,Y+.0-.04,.52),7.8,.10,.34,'#b39bff')
        o=quiet(r,T(0,Y+.0,.05)@RY(FC),hr=(keys(t,[(54,.55),(54.7,.55),(55.0,0)]),0,0));steam(r,o['cup'],t,5,1.5);H=o['head'][:3,3]
        g_=ss(pr(t,54.75,.60));p=np.array([lerp(3.8,H[0],g_),lerp(Y+3.6,H[1]+.27,g_)+.4*math.sin(math.pi*g_),lerp(1.4,H[2],g_)])
        if t>54.75:
            fl=math.sin(t*24)*(g_<1);M=T(*p)@RY(math.pi+.75);P_sphere(r,M@T(0,.12,0)@S(1.45,.9,.85),.115,'#c9d2ea');P_sphere(r,M@T(.15,.27,0),.072,'#8a93c8');P_cone(r,M@T(.21,.265,0)@RZ(-math.pi/2),.024,.085,ORANGE);[P_sphere(r,M@T(.195,.295,q),.016,INK) for q in(-.045,.045)];[r.tube([xf(M,(.02,.04,q)),xf(M,(.03,-.01,q))],.010,ORANGE) for q in(-.04,.04)]
            for sg in(-1,1):P_box(r,M@T(-.03,.16,sg*.085)@RX(sg*(-.2-fl) if g_<1 else sg*1.35)@T(0,0,sg*.15),.15,.022,.30,'#9aa4d0')
        c=spline(t,[(53.9,(3.0,6.2,7.2)),(54.7,(1.6,8.6,5.2)),(55.4,(-.5,9.75,4.5)),(56.1,(-.95,9.95,4.15))]);r.cam(c,spline(t,[(53.9,(0,9.4,0)),(54.7,(0,10.0,0)),(55.4,(0,10.25,0)),(56.1,(0,10.28,0))]),44)
    def over(s,t,g,r):
        if t>54.34:g.slab('STILL BATMAN',960,865,150,YEL,stampk(t,55.12) if t>55.12 else 0,-3)
HR_=['short','puff','side','bald','long'];HC_=['#3a2618','#a06a3a','#1d1a20','#777777','#7a3b1e']
def crowdman(r,M,i,mood,**k):
    a=dict(outfit=['team','suit','team'][i%3],c1=[RED,'#3b4a8a','#ffffff'][i%3],c2=['#fff4df',YEL,RED][i%3],legs='#3a3a4a',skin=i%5,hair=HR_[i%5],hairc=HC_[i%5]);a.update(k);return fig(r,M,mood=mood,**a)
def maran(r,rad=13,c=(0,1,0)):
    r.skyc('#36b3ff','#ffeec8',sun=False);r.light(sun=(-.55,.75,.5),shade=(.56,.48,.78),center=c,radius=rad);r.fog('#ffeec8',500,.8);ground(r,'#8fd66b',-.08);P_box(r,T(0,-.04,0),9,.1,60,'#f1d9a7',id=250)
def gate(r,z=-9):
    for x in(-5.2,5.2):P_box(r,T(x,2.2,z),1.4,4.4,1.4,'#fff4df');P_box(r,T(x,4.45,z),1.7,.2,1.7,RED)
    P_box(r,T(0,4.7,z),12,1.4,.8,RED);P_screen(r,T(0,4.7,z+.5),9.4,1.25,sign('MARANELLO','#ffffff',RED,1024,136),frame=RED)
    for sx in(-1,1):P_block(r,T(sx*15,0,z-15),14,8,10,'#ffd9a0','#7fd3ff',seed=sx+1);[P_pine(r,T(sx*(8.5+rnd(i)*2.5),0,z-5+i*4.2)@S(.9+rnd(i,3)*.4)) for i in range(7)]
@scene(56.0,57.92)
class Gates:
    """low and wide: he walks in under the sign; the heads start to turn"""
    def world(s,t,r):
        maran(r,14,(0,1,-4));gate(r);u=t-56;d,w=walk(u,1.9,.74);z=-6.1+d;w['hands']=((.38,1.15,-.17),w['hands'][1]);o=quiet(r,T(0,.01,z)@RY(FC),**w);steam(r,o['cup'],t)
        for i in range(16):
            sx=-1 if i%2 else 1;zz=-7.4+(i//2)*1.05;x=sx*(2.5+(i%3)*.5);base=-math.pi/2 if i%4<2 else math.pi/2;to=math.atan2(-(z-zz),-x);rel=((to-base+math.pi)%(2*math.pi))-math.pi;on=eio(pr(t,56.75+i*.04,.25));crowdman(r,T(x,0,zz)@RY(base+rel*.8*on),i,'shock' if on>.5 else 'neutral',hr=(max(-.9,min(.9,rel*.3))*on,0,0))
        a=ss(pr(t,56,1.9));r.cam((lerp(-1.7,.5,a),lerp(.45,1.05,a),lerp(1.5,1.2,a)),(0,lerp(2.6,2.05,a),-6),52)
    def over(s,t,g,r):pass
@scene(57.92,60.0)
class Question:
    """over his shoulder: everybody holds up the same question"""
    def __init__(s):s.q=[tex(f'a0_q{i}',256,256,lambda g:(g.rect(8,8,240,240,None,1,20,12),g.text('?',128,212,240,c,al='c')),b) for i,(c,b) in enumerate(((RED,'#fffdf5'),(INK,YEL),('#ffffff',RED)))]
    def world(s,t,r):
        maran(r,12,(0,1,-1));gate(r,13)
        for sx in(-1,1):P_block(r,T(sx*7.5,0,-16),12,9,8,'#ffd9a0','#7fd3ff',seed=sx+1)
        P_box(r,T(0,2.4,-11.5),7,4.8,1,'#fff4df');P_box(r,T(0,1.5,-10.96),2.2,3.0,.05,'#7fd3ff');P_box(r,T(0,4.9,-11.4),7.4,.4,1.4,RED)
        u=t-57.92;d,w=walk(u,1.25,.66);z=3.0-d;w['hands']=((.38,1.15,-.17),w['hands'][1]);o=quiet(r,T(0,.01,z)@RY(-FC),**w)
        for i in range(17):
            row=0 if i<7 else 1;x=(i-3)*1.05 if i<7 else (i-11.5)*1.0;zz=-1.9-abs(x)*.12-row*1.15;k=back(pr(t,58.40+rnd(i)*.32,.24));f=crowdman(r,T(x,.32*row+abs(math.sin(t*9+i))*.05*(k>.5),zz)@RY(FC-x*.05),i,'shock' if i%3 else 'worried',hands=((.12,lerp(.8,1.72,k),-.30),(.12,lerp(.8,1.72,k),.30)));row and P_box(r,T(x,.16,zz),1.0,.32,.7,'#d9a066')
            if k>.02:h=(f['handL'][:3,3]+f['handR'][:3,3])/2;P_board(r,T(h[0],h[1]+.36*k,h[2]+.06)@RZ(.10*math.sin(t*5+i))@S(k),.70,.70,s.q[i%3])
        a=ss(pr(t,57.9,2.1));r.cam((lerp(1.25,.75,a),lerp(1.95,1.80,a),z+lerp(2.6,2.05,a)),(lerp(-.3,-.15,a),lerp(1.5,1.72,a),-2),46)
    def over(s,t,g,r):pass
@scene(60.0,62.95)
class Actor:
    """two engineers work it out while he walks between them and the lens"""
    def world(s,t,r):
        r.skyc('#36b3ff','#ffeec8');r.light(sun=(-.5,.75,.6),shade=(.58,.50,.80),center=(0,1,0),radius=6);P_box(r,T(0,-.05,0),60,.1,30,'#f1d9a7',id=250);P_box(r,T(0,3,-4),40,7,.2,'#ff5a4a');[P_box(r,T(-9+i*3,1.9,-3.85),2.3,2.6,.05,'#ffd9a0' if i%2 else '#ffffff') for i in range(7)]
        a_=t>60.94;b_=t>62.26;j=abs(math.sin(t*10))*.05*(60.94<t<61.6)
        fig(r,T(-.85,j,0)@RY(FC+.50),mood='scream' if 60.9<t<61.7 else 'worried',**dict(STR_,skin=1,hair='short'),hands=((.10,.95,-.30),(.42,1.38,.10)) if t<60.85 else ((.12,1.62,-.42),(.12,1.62,.42)) if t<61.7 else ((.10,.72,-.34),(.2,1.42,.14)),hr=(.35 if t<61.8 else 0,0,.08*math.sin(t*6)))
        pt=eio(pr(t,61.9,.25));f=fig(r,T(.95,0,.05)@RY(FC-.50),mood='shock' if t<62.2 else 'dead',**dict(STR_,headset=False,hair='puff',hairc='#a06a3a',skin=0),hands=((.10,.80,-.34),(.25,1.05,.12)),hr=(-.35 if t<61.8 else 0,-.05,0))
        # he crosses, close, left to right, sipping nothing
        v=(t-60.05);x=-2.15+v*2.15;d,w=walk(v,2.15,.8);w['hands']=(w['hands'][0],(.40,1.16,.17));z=1.55
        if x<3.8:
            o=rob(r,T(x,0,z),**w,hr=(-.55*pr(t,60.9,.3)*(1-pr(t,61.9,.3)),0,0));h=o['handR'][:3,3]+np.array([.045,.062,0]);P_cyl(r,T(*h)@T(0,-.014,0),.115,.016,'#ffffff');P_cup(r,T(*h)@S(1.55),'#ffffff');steam(r,T(*h),t)
        a=ss(pr(t,60,2.9));r.cam((lerp(-.35,.25,a),lerp(1.45,1.52,a),lerp(4.9,4.3,a)),(lerp(-.15,.05,a),1.50,0),44)
    def over(s,t,g,r):
        if 60.9<t<62.05:g.bubble('An ACTOR?!',430,240,92,back(pr(t,60.92,.18))*(1-ei(pr(t,61.95,.1))),(165,150),maxw=620)
        if t>62.2:g.bubble('Running a TEAM?!',1440,235,80,back(pr(t,62.2,.18)),(-160,140),maxw=420)
@scene(62.95,65.5)
class Paddock:
    """how do you survive in here: the whole front of the paddock falls on him. He was standing in the window"""
    def __init__(s):s.p=sign('PADDOCK','#ffffff',RED,1024,176)
    def world(s,t,r):
        maran(r,9,(0,1.5,0));P_block(r,T(-9,0,-14),12,9,8,'#ffd9a0','#7fd3ff',seed=1);P_block(r,T(9,0,-14),12,9,8,'#ffb0a0','#7fd3ff',seed=2);[P_pine(r,T(x,0,-9)@S(1.2)) for x in(-7.5,-5.2,5.4,7.6)]
        wk=cl(t-62.7,0,1.0);d,w=walk(wk,1.5,.7);z=-1.5+d;go=max(0,t-64.72);d2,w2=walk(go,1.45,.7);z+=d2;y=.22*ss((z-.95)/.25)*(1-ss((z-2.75)/.3)) if go else 0
        mv=w if wk<1 else w2 if go>0 else {};mv['hands']=((.38,1.15,-.17),mv.get('hands',(0,(.05,.72,.35)))[1]);o=quiet(r,T(0,.01+y,z)@RY(FC),**mv);steam(r,o['cup'],t)
        th=ei(pr(t,63.60,.62))*math.pi/2;b=t-64.22;th-=.10*abs(math.sin(b*13))*math.exp(-b*8) if b>0 else 0;H=T(0,.02,-2.2)@RX(th);c='#ffb52e'
        P_box(r,H@T(0,.62,0),7.4,1.24,.2,c);P_box(r,H@T(-2.22,2.30,0),2.96,2.12,.2,c);P_box(r,H@T(2.22,2.30,0),2.96,2.12,.2,c);P_box(r,H@T(0,4.18,0),7.4,1.64,.2,c)
        for sg in(-1,1):P_box(r,H@T(sg*.74,2.30,.02),.10,2.2,.28,'#ffffff');P_box(r,H@T(0,2.30+sg*1.06,.02),1.58,.10,.28,'#ffffff');P_box(r,H@T(sg*2.2,2.3,.12),1.5,1.4,.05,'#7fd3ff')
        P_screen(r,H@T(0,4.18,.17),5.6,1.05,s.p,frame='#ffffff')
        if 0<b<1.0:
            for i in range(22):a=i*math.pi/11;q=b;P_smoke(r,(math.cos(a)*(3.6+q*1.6),.25+q*.7,.35+math.sin(a)*(2.7+q*1.3)),(.40+q*.45)*(1-q)**1.6*1.2+.01,'#fff1d6',i)
        for i in range(8):sx=-1 if i%2 else 1;crowdman(r,T(sx*(4.3+(i//2%2)*.8),abs(math.sin(t*12+i))*.10*(b>0),-1.4+(i//2)*1.25)@RY(math.pi if sx>0 else 0),i,'worried' if t<63.6 else 'scream' if t<64.8 else 'shock',hands=((.10,1.68,-.36),(.10,1.68,.36)) if t>63.65 else None)
        a=ss(pr(t,62.9,1.3));bb=ss(pr(t,64.5,1.0));sh=.05*math.sin(t*50)*math.exp(-b*7) if b>0 else 0;r.cam((lerp(2.4,1.2,a)-.7*bb,lerp(1.15,1.5,a)+.4*bb+sh,lerp(6.0,6.7,a)-.9*bb),(0,lerp(1.7,2.0,a)-.55*bb,0),lerp(44,47,a)-3*bb)
    def over(s,t,g,r):pass
trans(65.5,'tear',.34)
class _Him:
    def __init__(s):
        def mt(b):
            for k in range(26):
                a=math.pi*(k+.5)/26;R=70+(k%3)*28+rnd(k)*10;h=8+(k%3)*7+rnd(k,2)*15;x,z=math.cos(a)*R*1.5,-math.sin(a)*R*.75-40;n=7;rr=(h+12)*.8;P=[(x+math.cos(q*2*math.pi/n)*rr*(1+.25*rnd(q,k)),z+math.sin(q*2*math.pi/n)*rr*(1+.25*rnd(q,k))) for q in range(n)];M_=[(x+(p-x)*.42,z+(q-z)*.42) for p,q in P]
                for i in range(n):
                    j=(i+1)%n;v=[(P[i][0],-14,P[i][1]),(P[j][0],-14,P[j][1]),(M_[j][0],h*.55+rnd(j,k)*2,M_[j][1]),(M_[i][0],h*.55+rnd(i,k)*2,M_[i][1]),(x,h,z)];b.tris(v,[(0,2,1),(0,3,2)],'A');b.tris(v,[(3,4,2)],'B')
                    b.tris(v,[(0,1,2),(0,2,3)],'A');b.tris(v,[(3,2,4)],'B')
        s.m=mesh('himal',mt);s.pr=tex('a0_price',256,128,lambda g:(g.rect(6,6,244,116,None,1,14,8),g.text('$$$',128,94,92,RED,al='c')),'#fffdf5')
    def set(s,r,t,night=0.,sn=0.,mt=True):
        W=lambda a,b:mixc(a,b,night);r.skyc(W('#3f8cff','#3a2bb8'),W('#ffd9ec','#ff7ab8'),W('#ffd9ec','#b86ad8'),sun=night<.5,sund=(-.45,.42,-.9),sunsize=.10,sunc='#fff3c0');r.light(sun=(-.45,.65,.65),sunc=tuple(lerp(a,b,night) for a,b in zip((1.06,1.0,.95),(.80,.82,1.2))),shade=(.55,.52,.92),center=(.6,1,0),radius=9);r.fog(W('#ffd9ec','#c87ad8'),330,.75);mt and r.draw(s.m,I4,W('#6f7fd6','#5a55c8'),W('#ffffff','#c9c4ff'))
        P_cyl(r,T(.6,-1.2,-.2),4.3,1.2,W('#ffffff','#cfc8ff'));P_cyl(r,T(.6,-6,-.2),3.8,4.8,'#8f86d8')
        for i in range(30):x=-5+rnd(i,1)*11;z=-4+rnd(i,2)*7;y=4.4-(t*(.7+2.2*sn)+rnd(i,3)*5)%5;P_sphere(r,T(x+math.sin(t+i)*.3,y,z),.035+.03*rnd(i,5),'#ffffff',flags=NOSHADOW|NOINKI)
    def him(s,r,t,yaw=.12,lev=None,hr=(0,0,0),pile=0.,x=-.35,orb=1):
        lev=(.72+math.sin(t*1.8)*.07) if lev is None else lev;o=rob(r,T(x,lev,0)@RY(FC+yaw),hip=(0,.36,0),feet=((.36,.10,.26),(.36,.10,-.26)),knee=((.6,.1,-1.4),(.6,.1,1.4)),hands=((.36,.62,-.42),(.36,.62,.42)),elbow=((-.2,-.3,-1),(-.2,-.3,1)),shoe='#17131c',hr=hr);H=o['head']
        if pile>.02:P_sphere(r,H@T(-.01,.165,0)@S(1,.25+.75*pile,1),.145,'#ffffff');[P_sphere(r,xf_(o['torso'],(-.01,.55,q))@S(1.1,.3+.7*pile,1),.10,'#ffffff') for q in(-.17,.17)]
        for i in range(5*orb):P_sphere(r,T(x+math.cos(i*1.26+t*.6)*1.15,lev+.72+math.sin(t*2+i)*.12,math.sin(i*1.26+t*.6)*1.15),.075,YEL)
        return o,lev
    def engine(s,r,t,E,fire=1.,wild=0.):
        P_rbox(r,E@T(0,.5,0),1.1,.6,.7,'#8b8f99');[P_cyl(r,E@T(-.35+.23*k,.78,s_*.2),.08,.25,'#d5dbe6') for k in range(4) for s_ in(-1,1)];P_rbox(r,E@T(.75,.45,0),.4,.4,.4,RED);[P_box(r,E@T(x,.10,z),.12,.22,.12,INK) for x in(-.4,.4) for z in(-.22,.22)]
        P_board(r,E@T(-.05,.50,.37),.66,.33,s.pr,ds=False)
        if fire>0:
            for i in range(12):q=(t*(.8+.8*wild)+i/12)%1;P_smoke(r,xf(E,(math.sin(i*2.1)*.3*(1+q),.95+q*(2.2+wild),math.cos(i*1.7)*.22)),((.18+q*.45)*(1-q*.25)*(1+.5*wild))*fire+.002,mixc(ORANGE if q<.35 else '#6b6480','#6b6480',cl(q*2.4)),i)
            for i in range(7):q=(t*2.3+i/7)%1;P_cone(r,E@T(-.4+.13*i,.80,.12*math.sin(i*2)),.13*fire*(1-q*.3)+.002,(.32+.55*q*(1+wild))*fire+.002,[ORANGE,YEL,RED][i%3],flags=UNLIT|NOSHADOW)
def xf_(M,p):return M@T(*p)
E_=T(2.05,0,-.75)@RY(-.32)
@scene(65.5,67.95)
class Easy1(_Him):
    """arrival: a tiny black dot becomes a man floating over a mountain top"""
    def world(s,t,r):
        s.set(r,t);lev=-.10+.82*eo(pr(t,66.05,1.1))+math.sin(t*1.8)*.07;s.him(r,t,.1,lev);s.engine(r,t,E_,.55);u=ss(pr(t,65.4,2.3));r.cam((lerp(-5.5,-.35,u),lerp(4.0,1.65,u),lerp(9.5,4.8,u)),(lerp(.6,.35,u),lerp(1.0,1.45,u),0),42)
    def over(s,t,g,r):pass
@scene(67.95,70.0)
class Easy2(_Him):
    """monk technique, front on"""
    def world(s,t,r):s.set(r,t);s.him(r,t,-.05);u=ss(pr(t,67.9,2.1));r.cam((lerp(.75,-.15,u),lerp(1.05,1.45,u),lerp(3.9,3.4,u)),(-.95,1.55,0),42)
    def over(s,t,g,r):g.monk(t,67.98,1,440,330,1.75)
@scene(70.0,72.82)
class Crisis(_Him):
    """a multimillion dollar engine is on fire. He does nothing at all and the mountain deals with it"""
    def world(s,t,r):
        s.set(r,t);w=pr(t,71.0,1.0);p=pr(t,72.28,.22);dn=pr(t,72.50,.12);o,lev=s.him(r,t,.28,hr=(.0,0,0));s.engine(r,t,E_,(1-dn),w)
        F=E_@T(1.55,0,.55)@RY(math.pi-.5);j=abs(math.sin(t*12))*.12*(1-dn);fig(r,F@T(0,j,0),mood='scream' if t<72.5 else 'shock',**STR_,hands=((.18+.15*math.sin(t*13),1.6,-.36),(.18-.15*math.sin(t*13),1.6,.36)) if t<72.5 else ((.2,1.35,-.10),(.2,1.35,.10)))
        for i in range(12):
            q=(t*.8+rnd(i))%1
            if t>71.0:P_box(r,T(*xf(E_,(math.sin(i*2.4)*(.3+q*1.1),1.1+q*2.4,math.cos(i*1.9)*.5+.2)))@RZ(t*3+i)@RX(t*2+i),.24*(1-q*.5),.012,.13,['#6fd07a',ORANGE][q>.55],flags=NOSHADOW)
        if p>0:
            y=lerp(6.5,1.02,ei(p))-.40*dn;P_sphere(r,E_@T(0,y,.0)@S(1.1,lerp(1.0,.75,dn),.85),.70,'#ffffff');dn<=0 and nosh(r)
            if dn>0:
                k=pr(t,72.5,.7);[P_smoke(r,xf(E_,(math.cos(a)*(.8+1.2*k),.25+.4*k,math.sin(a)*(.6+1.0*k))),.42*(1-k)+.01,'#ffffff',i) for i,a in enumerate(np.arange(10)*math.pi/5)]
        u=ss(pr(t,69.9,2.6));r.cam((lerp(1.9,.35,u),lerp(1.0,1.55,u),lerp(4.4,5.1,u)),(lerp(1.75,1.05,u),1.32,0),44)
    def over(s,t,g,r):pass
@scene(72.82,75.72)
class Months(_Him):
    """three months in three seconds: day, night, snow; he does not move"""
    def world(s,t,r):
        n=.5-.5*math.cos(max(0,t-72.82)*math.pi*2/.72) if t<75.0 else 0;P=cl((t-72.9)/1.9);s.set(r,t,n if t<75.0 else 0,.8);s.him(r,t,.10,pile=P);E=E_;P_sphere(r,E@T(0,.62,0)@S(1.1,.75+.35*P,.85),.70,'#ffffff');P_rbox(r,E@T(.75,.45,0),.4,.4,.4,RED)
        # snowman builds itself next to him
        for i,(y,q,t0) in enumerate(((.36,.42,73.3),(.95,.30,73.55),(1.38,.21,73.75))):k=back(pr(t,t0,.22));k>0 and P_sphere(r,T(-2.35,y,.15),q*k,'#ffffff')
        if t>73.9:k=back(pr(t,73.9,.2));P_sphere(r,T(-2.35,1.45,.15)@S(1.06,.95,1.06),.215*k,'#1b1b20');P_box(r,T(-2.35,1.45,.35),.26*k,.09*k,.05,'#7fe9ff')
        u=ss(pr(t,72.8,1.9));b=eio(pr(t,74.38,1.15));r.cam((lerp(-1.9,.6,u)+5.5*b,lerp(1.35,1.5,u)+3.4*b,lerp(4.5,4.3,u)+11.0*b),(lerp(-.6,-.45,u)+1.0*b,lerp(1.35,1.3,u)+1.4*b,0),42)
    def over(s,t,g,r):
        if 73.05<t<74.6:
            n=1+int(t>73.42)+int(t>73.75);k=back(pr(t,[73.05,73.42,73.75][n-1],.16))
            with g.at(1500,270,1*(1-ei(pr(t,74.45,.15)))+.001,4):g.rect(-250,-120,500,250,CREAM,1,16,8,sh=12);g.rect(-250,-120,500,66,RED,1,16,8);g.text('MEDITATING',0,-70,48,'#ffffff',al='c')
            with g.at(1500,290,(1.25-.25*k)*(1-ei(pr(t,74.45,.15)))+.001,4):g.text(f'{n} MONTH'+('S' if n>1 else ''),0,60,86,INK,al='c',maxw=450)
@scene(75.72,79.15)
class Sense(_Him):
    """a voice from the side; the snow-covered helmet turns very slowly. Then he is simply Batman"""
    def world(s,t,r):
        s.set(r,t,0,.2);hd=keys(t,[(76.1,0),(76.9,.62),(77.35,.62),(77.9,0)]);b=t>=78.18;o,lev=s.him(r,t,0,.80,hr=(hd,0,0),pile=1. if not b else 0,x=0,orb=0)
        if b:
            k=pr(t,78.18,.6)
            if k<1:[P_sphere(r,T(math.cos(a)*(.2+1.5*k),lev+1.55+.9*k-2.2*k*k,math.sin(a)*(.2+1.2*k)+.1),.09*(1-k)+.01,'#ffffff') for a in np.arange(14)*.45]
            u=ss(pr(t,78.1,1.0));r.cam((lerp(-.3,.0,u),lev+lerp(1.05,1.12,u),lerp(1.95,1.5,u)),(0,lev+lerp(1.0,1.03,u),0),44,roll=.0)
        else:u=ss(pr(t,75.7,2.4));r.cam((lerp(.25,-.35,u),lev+1.0,lerp(3.0,2.5,u)),(lerp(.45,.22,u),lev+.98,0),42)
    def over(s,t,g,r):
        if 75.78<t<77.2:g.bubble('Bro, that makes ZERO sense.',1480,330,82,back(pr(t,75.8,.2))*(1-ei(pr(t,77.1,.1))),(330,-40),YEL,maxw=520,rot=2)
        if t>78.42:g.slab("HE'S BATMAN.",960,850,150,YEL,stampk(t,78.42),-3)
trans(79.15,'slide',.32,dir='u')
@scene(79.15,86.35)
class Press:
    """microphones lean in under his chin, then all droop"""
    def __init__(s):s.bk=tex('pressbk',1024,512,lambda g:[g.text(['SILVER SECTOR','PRESS ROOM'][(i+j)%2],100+i*330-(j%2)*120,70+j*84,40,['#ffffff','#fff0b0'][(i+j)%2],'bar9') for i in range(4) for j in range(6) if not(i==0 and j<3)],'#ff7a3c')
    def world(s,t,r):
        r.skyc('#ff8a4a','#ff8a4a');r.light(sun=(-.35,.7,.75),shade=(.60,.48,.74),center=(0,1,0),radius=6);P_box(r,T(0,-.05,0),20,.1,14,'#ffb04a',id=250);P_box(r,T(0,3,-2.5),30,8,.2,'#e85a2a');P_screen(r,T(0,2.35,-2.2),9.2,4.6,s.bk,frame='#ffffff')
        P_rbox(r,T(0,.50,.55),4.2,1.0,.8,'#ffffff');P_box(r,T(0,.50,.97),4.2,.22,.04,RED)
        tl=eio(pr(t,84.4,.3));o=fig(r,T(0,.14,-.35)@RY(FC),'team','#2a45c8',YEL,legs='#1b2350',hair='short',hairc='#b98a4a',mood='neutral' if t<83.74 else 'shock' if t<85.6 else 'worried',hands=((.5,1.02,-.28),(.5,1.02,.28)) if t<83.7 else ((.45,1.02,-.28),(.40,1.30+.03*math.sin(t*9),.34)),hr=(.22*math.sin(t*.9)*(t<83.5),.02,.24*tl))
        dr=elastic(pr(t,85.62,.9)) if t>85.62 else 0;ln=eo(pr(t,81.2,.8))
        for i in range(13):
            x=-1.75+i*.29;b=(x,1.0,.62+.1*(i%2));L_=lerp(.24,.30,ln)+.05*(i%3);ed=abs(i-6)/6;ty=1.0+L_*(1+.35*ed*ln);top=(x*(1-.42*ln)+(.10 if i>6 else -.10 if i<6 else 0)*ln,ty,.62-ln*.26);dro=(x*1.05,1.06,1.08);e=tuple(lerp(a_,b_,dr) for a_,b_ in zip(top,dro));m=(lerp((b[0]+e[0])/2,x,dr),lerp((b[1]+e[1])/2+.02,1.36,dr),lerp((b[2]+e[2])/2,.80,dr));r.tube([b,m,e],.015,INK);P_sphere(r,T(*e)@S(1,1.2,1),.055,[RED,YEL,TEAL,PURPLE,'#ffffff'][i%5])
        for i in range(9):
            f=fig(r,T(-3.4+i*.85,-.35,3.5+.4*(i%2))@RY(math.pi/2),'suit',['#5a3fb0','#2f7d6a','#a5453a'][i%3],hair=['short','puff','long'][i%3],hairc='#2a2028',skin=i%5,hands=((.4,1.3,-.1),(.3,1.2,.2)))
        r.cam(keys(t,[(79,(1.8,2.0,6.2)),(81.2,(.55,1.62,3.6)),(83.5,(-.35,1.58,3.0)),(84.3,(-.1,1.58,2.45)),(85.5,(.0,1.58,2.45)),(86.4,(.35,1.75,3.6))]),(.05,1.50,0),40)
        for i in range(4):
            if rnd(int(t*7),i)>.78:P_sphere(r,T(-3+i*2,1.6,3.0),.10,'#ffffff',flags=UNLIT|NOSHADOW)
    def over(s,t,g,r):
        g.name(t,79.6,83.6,'MAX VERSTAPPEN','4-time champion · confused',90,790,'#3b5bff')
        if t>83.74:g.bubble('Wait...' if t<84.35 else 'Wait... the VAMPIRE guy?',1460,250,84,back(pr(t,83.74 if t<84.35 else 84.35,.2)),(-300,165),maxw=560)
trans(86.35,'dots',.44)
def helm2(g):
    """flat black crash helmet, about 200 px tall, base at y=0"""
    g.poly(g.smooth([(-92,-20),(-104,-110),(-62,-186),(20,-204),(92,-164),(112,-84),(96,-14),(20,2)],True),'#1b1b22',ink=26,inkc='#ffffff');g.poly(g.smooth([(-92,-20),(-104,-110),(-62,-186),(20,-204),(92,-164),(112,-84),(96,-14),(20,2)],True),'#1b1b22',ink=9);g.poly([(-30,-128),(108,-122),(114,-66),(-34,-62)],'#08080e',ink=6,inkc='#44445a');g.poly([(48,-116),(100,-113),(102,-84),(70,-83),(66,-98),(44,-98)],'#7fe9ff')
KEYS_=['bh-2002','sa-2021','au-1953','jp-1962','cn-2004','us-2022','ca-1978','mc-1929','pt-2008','gb-1948','at-1969','be-1925','hu-1986','it-1922','es-2026','az-2016','tr-2005','sg-2008','us-2012','mx-1962','br-1940','us-2023','qa-2004','ae-2009']
@scene(86.35,92.2)
class Season:
    """24 real circuit outlines fly in as neon-ink ribbons and lock into 2027"""
    def __init__(s):
        s.P=[]
        for k in KEYS_:
            C=Track(k).C[::6];C=C-C.mean(0);C=C/np.abs(C).max();s.P.append(C)
    def over(s,t,g,r):
        u=t-86.35;g.grad('#ff5d8f','#ffb52e');g.rays(960,540,'#ffffff',18,u*.12,.13);g.dots(0,620,1920,470,'#e8252b',30,0,.9,.55)
        zz_=1+.012*u+.05*eo(pr(t,89.0,.5));g.c.translate(960,540);g.c.scale(zz_,zz_);g.c.translate(-960,-540)
        for i,C in enumerate(s.P):
            c,rw=i%8,i//8;gx,gy=960+(c-3.5)*224,250+rw*236;t0=86.10+i*.052;k=eo5(pr(t,t0,.5))
            if k<=0:continue
            ang=rnd(i)*6.28;x=lerp(960+math.cos(ang)*1500,gx,k);y=lerp(540+math.sin(ang)*1100,gy,k);z=lerp(3.2,1,k)*88
            jt=5*pr(t,88.2,.5)*(1-pr(t,89.0,.2));x+=noise(t*19,i)*jt;y+=noise(t*19,i+40)*jt;fo=eio(pr(t,89.4+rnd(i,2)*.25,.5));zz=z*(1-.25*fo);Q=[(x+p[0]*zz,y+p[1]*zz) for p in C];pp=g.path(Q);g.c.drawPath(pp,paint(INK,1,19));g.c.drawPath(pp,paint(RED if 0<(t-90.75-i*.05)<.22 else [CREAM,YEL,'#ffffff'][i%3],1,9+8*math.sin(math.pi*cl((t-90.75-i*.05)/.22))));g.text(f'{i+1}',x-96,y-76,30,'#ffffff','bar9',ink=9)
            # one dot races around each
            q=Q[int((t*.35+rnd(i,7))%1*len(Q))];g.circle(*q,8,RED,1,4)
        k=back(pr(t,89.0,.35)) if t>89.0 else 0
        if k>0:
            f=eio(pr(t,89.0,.2));g.fill(INK,.35*f)
            with g.at(960,470,k,-4):
                for i,ch in enumerate('2027'):
                    kk=back(pr(t,89.05+i*.11,.3));t>89.05+i*.11 and g.slab(ch,-420+i*280,0,440*1,[YEL,'#ffffff',RED,'#7fe9ff'][i],kk,-3+i*2,ink=30,depth=(18,22))
            if t>90.12:
                hk=pr(t,90.12,.26);hb=t-90.38;hy=lerp(-260,322,ei(hk))-(abs(math.sin(hb*11))*46*math.exp(-hb*5) if hb>0 else 0)
                with g.at(842,hy,.95,-6+(7*math.sin(hb*16)*math.exp(-hb*4) if hb>0 else 0)):helm2(g)
            g.text('24 ROUNDS. ONE ACTOR.',960,805,104,'#ffffff',al='c',ink=18,a=pr(t,90.0,.2),sh=(6,8))
trans(92.2,'panels',.4)
CU=[(0.0,'engine_pass',-2),(0.95,'drop',-10),(1.83,'static',-6),(2.25,'thud',-4),(3.35,'zip',-12)]+[(q,'clank' if k%2 else 'bonk',-6) for k,q in enumerate(ToyTrack.HIT)]+[(10.85,'paper',-6),(13.04,'thud',-7),(13.28,'thud',-7),(14.56,'thud',-4),(15.5,'bonk',-4),(16.0,'roll',-9),(19.86,'chips',-6),(22.3,'clink',-14),(23.85,'thud',-9),(25.6,'saw',-6),(26.74,'drop',-6),(28.85,'cardboard',0),(30.12,'thud',-1),(31.04,'stamp',-3),(33.0,'cardboard',-14),(34.14,'creak',-3),(36.0,'crowd',-14),(37.8,'ratchet',-6),(38.65,'stamp',-6),(39.0,'ratchet',-7),(39.82,'stamp',-6),(40.1,'ratchet',-7),(40.88,'stamp',-6),(42.3,'ratchet',-5),(42.8,'spring',-2),(43.82,'thud',0),(44.02,'spring',-5),(47.0,'stamp',0),(48.72,'paper',-4),(49.3,'thud',-7),(51.4,'glass',0),(52.0,'thud',-4),(52.36,'boom',-6),(52.9,'cameras',-8),(54.2,'wind',-10),(55.35,'bonk',-14),(56.9,'gasp',-5),(58.45,'paper',-8),(60.92,'gasp',-9),(63.6,'creak',-3),(64.22,'boom',-2),(66.0,'wind',-6),(68.33,'stamp',0),(70.9,'fire',-7),(72.5,'thud',0),(72.55,'steam',-6),(73.05,'tick',-6),(78.18,'snap',-10),(78.42,'boom',-3),(79.5,'cameras',-6),(85.62,'spring',-3),(89.05,'boom',0)]
for c_ in CU:cue(*c_)
