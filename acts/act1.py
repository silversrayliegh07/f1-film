from film import *
from kit import _cache,_wheel,_hand,_visor
WF=lambda:mesh('wheelF',lambda b:_wheel(b,.34))
WR=lambda:mesh('wheelR',lambda b:_wheel(b,.42))
PI=math.pi;FC=-PI/2   # RY(FC) = figure faces the camera (+z)
STAFF=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a')
HAIRS=['short','puff','side','bald','long'];HC=['#3a2618','#a06a3a','#1d1a20','#777777','#7a3b1e','#c9a05a']
BEA=dict(outfit='race',c1='#f6f6f8',c2='#e0303a',legs='#24222b',hair='side',hairc='#8a5a34',skin=0)
TX,FL=TEX,NOSHADOW
def st(r,M,i,mood='neutral',**k):
    """assorted Ferrari staff member number i"""
    a=dict(STAFF,skin=i%5,hair=HAIRS[i%5],hairc=HC[i%6]);a.update(k);return fig(r,M,mood=mood,**a)
def decal(r,M,w,h,tx,**k):
    """flat art on a surface: no outline, no shadow"""
    r.draw(mesh('uquad'),M@S(w,h,1),tex=tx,flags=NOSHADOW|NOINKI,**k)
def stand_left(g,t,t0,t1,n,top,x,y):
    """the points table, but sliding in from the left edge"""
    k=eo5(pr(t,t0,.45))*(1-ei(pr(t,t1,.3)))
    with g.at((k-1)*(1960-x+x+380),0):g.standings(t,t0,t1,n,top,x,y)
def fc(x,z,y=0.,dy=0.):return T(x,y,z)@RY(FC+dy)
def room(r,wall,floor,w=16,d=12,h=4.6,trim=RED,front=2.):
    P_box(r,T(0,-.05,front/2),w,.1,d+front,floor,id=240,flags=MATTEI);P_box(r,T(0,h/2,-d/2-.1),w,h,.2,wall,id=241);P_box(r,T(-w/2-.1,h/2,0),.2,h,d+front,light(wall,.22),id=242);P_box(r,T(w/2+.1,h/2,0),.2,h,d+front,light(wall,.22),id=243)
    if trim:P_box(r,T(0,.16,-d/2+.03),w,.32,.06,trim)
def day(r,c=(0,1,0),rad=9,sun=(-.45,.8,.6),shade=(.62,.53,.76),**k):r.light(sun=sun,shade=shade,center=c,radius=rad,**k)
def confetti(r,t,t0,p,d,n=40,seed=0,spd=6.,g=5.,life=3.,cols=(RED,YEL,'#ffffff',TEAL,PINK,BLUE),size=.09,floor=.02,drag=1.4,fl=0):
    u=t-t0
    if u<0 or u>life:return
    for i in range(n):
        v=np.array(d,float)*spd*(.45+.75*rnd(i,seed))+np.array([rnd(i,seed+1)-.5,rnd(i,seed+2)-.35,rnd(i,seed+3)-.5])*spd*.55;f=(1-math.exp(-drag*u))/drag;q=np.array(p)+v*f+np.array([math.sin(u*4+i)*.08*u,-g*.5*u*u*.42,0]);k=1-pr(u,life-.4,.4)
        if q[1]<floor:q[1]=floor+.004*(i%5);R=RY(i*1.)
        else:R=RX(u*(5+i%5)+i)@RY(u*4+i)
        P_box(r,T(*q)@R@S(max(k,.01)),size*1.3,size*.12,size,cols[i%len(cols)],flags=fl)
def sparks(r,t,p,n=14,col=YEL,rate=3.,R=1.,seed=0,size=.05):
    for i in range(n):
        q=(t*rate+rnd(i,seed))%1;k=int(t*rate+rnd(i,seed));a=rnd(k*13+i,seed+1)*6.283;v=rnd(k*7+i,seed+2);P_box(r,T(p[0]+math.cos(a)*q*R,p[1]+(v*1.4*q-1.3*q*q)*R,p[2]+math.sin(a)*q*R)@RZ(a+q*4),size*2.2*(1-q)+.004,size*.5,size*.5,col,flags=UNLIT|NOSHADOW)
def lamp(r,M,w,h,d,on,col='#fff6d8',off='#54507c'):P_box(r,M,w,h,d,mixc(off,col,on),flags=UNLIT if on>.5 else 0)
# ============================================================ 92.2  HQ: the speech that never comes
@scene(92.2,99.0)
class HQ:
    def __init__(s):
        s.b=sign('BIG SPEECH TODAY','#ffffff',RED,1024,160);s.sg=[sign(q,c,'#fffdf5',512,256) for q,c in(('HI ROB',RED),('SPEECH!',INK),('BIG FAN',BLUE),('SPEECH!',RED),('I SAW ALL 9',PURPLE),('SPEECH!',INK))]
        def can(b):b.lathe([(0,0),(.17,0),(.19,.06),(.13,.12),(.15,.95),(.18,1.0),(.13,1.0),(.11,.7),(0,.7)],20,['B','B','A','A','C','B',INK,INK]);b.box(.5,.1,.34,T(0,-.02,0),'B',0,.03)
        s.can=mesh('a1_cannon',can)
        def mic(b):b.cyl(.24,.05,T(0,.025,0),'#24222b');b.cyl(.022,1.42,T(0,.72,0),'#24222b',0,8);b.tube([(0,1.40,0),(0,1.52,.02),(0,1.60,-.08)],.022,'#24222b');b.sphere(.085,T(0,1.64,-.14)@S(1,1.25,1),'#d5dbe6',0,14,10);b.cyl(.088,.03,T(0,1.60,-.13),RED,0,14)
        s.mic=mesh('a1_mic',mic)
    def rp(s,t):
        z=-8.6+(t-92.2)*1.30;x=.86*ss((z+4.2)/1.7);return x,z
    def world(s,t,r):
        r.skyc('#7fd3ff','#e6f7ff');day(r,(0,0,-3),11,sun=(.5,.8,.45));r.fog('#fff1d0',600,.5);room(r,'#ffd98a','#f7e7c4',12,20,6.5,front=8);P_box(r,T(0,.015,-1),2.7,.03,22,RED,id=239);[P_box(r,T(x,.02,-1),.10,.034,22,YEL,id=238) for x in(-1.27,1.27)]
        P_box(r,T(0,1.75,-9.96),2.9,3.5,.1,'#fff4df');P_box(r,T(0,1.65,-9.92),2.4,3.3,.1,'#8fdcff')
        P_screen(r,T(0,4.55,-9.8),7.2,1.12,s.b,frame='#8f1218')
        for sx in(-1,1):
            for k in range(5):P_box(r,T(sx*5.96,3.0,-7.5+k*3.6),.1,3.6,1.9,'#ffffff');P_box(r,T(sx*5.92,3.0,-7.5+k*3.6),.1,3.3,1.6,'#7fd3ff')
            for k in range(5):
                a=math.sin(t*1.6+k+sx)*.04;P_box(r,T(sx*3.1,5.3,-7+k*3.2)@RZ(a)@T(0,-.6,0),1.0,1.7,.04,[RED,YEL][k%2]);P_cyl(r,T(sx*3.1-.6,5.55,-7+k*3.2)@RZ(-PI/2),.03,1.2,'#8a4f2a')
        x,z=s.rp(t);_,w=walk(t-92.2,1.30,.72);d=(s.rp(t+.05)[0]-x)/(.05*1.3);rob(r,T(x,.035,z)@RY(FC+d*.8),**w)
        r.draw(s.mic,T(0,.035,-1.15))
        for i in range(12):
            sx=-1 if i%2 else 1;zz=-6.6+(i//2)*1.35;xx=sx*2.45;psd=z-zz;to=math.atan2(-(z-zz),x-xx);base=PI if sx>0 else 0;rel=((to-base+PI)%(2*PI))-PI;up_=back(pr(t,96.1+(i%5)*.07,.35));dn=eio(pr(t,98.0+(i//2)*.05,.5));late=t>98.62
            md='grin' if t<97.7 else ('worried' if t<98.0 else 'shock' if late else 'sad');jump=.10*abs(math.sin(t*7+i))*(1-dn)*(t>94.0);hy=lerp(.98,1.24,up_)-.22*dn
            o=st(r,T(xx,jump,zz)@RY(base),i,md,hr=(cl(rel,-1.2,1.2)*.9,-.15*dn,0),hands=((.34,hy,-.07),(.34,hy+.10,.07)),lean=(.12*(1-dn)+.18*dn,0,0));h=(o['handL'][:3,3]+o['handR'][:3,3])/2
            B=T(h[0],h[1],h[2])@RY(base)@RZ(-.55*dn-.06*math.sin(t*6+i)*(1-dn));P_cyl(r,B@T(0,-.32,0),.022,1.25,'#a5653a');P_board(r,B@T(.03,1.12,0)@RY(-base+(.62 if sx<0 else -.62)),.98,.5,s.sg[i%6])
        for i in range(6):
            sx=-1 if i%2 else 1;zz=-5.6+(i//2)*2.4;q=0
            if i==4 and t>98.6:q=.12*math.exp(-(t-98.6)*9)
            r.draw(s.can,T(sx*1.75,.06,zz)@RZ(sx*.42)@T(0,-q,0),[YEL,TEAL,PURPLE][i//2],INK,RED)
        confetti(r,t,98.6,(1.4,1.0,-.8),(-.55,1.1,.25),70,3,5.2)
        cz=z+lerp(4.3,2.75,ss(pr(t,92.2,5.2)));cx=keys(t,[(92.2,-.9),(94.9,.62),(97.0,.62),(98.6,.35)]);r.cam((cx,lerp(.55,1.45,ss(pr(t,92.6,4.5))),cz),(lerp(0,.42,ss(pr(t,96,2))),lerp(1.75,1.42,ss(pr(t,92.6,4.5))),z),lerp(46,42,pr(t,92,6)))
    def over(s,t,g,r):
        if 94.3<t<96.4:
            k=back(pr(t,94.3,.3))*(1-ei(pr(t,96.1,.28)))
            with g.at(1610,250,k+1e-3,6):g.rect(-190,-140,380,280,CREAM,1,16,8,sh=12);g.rect(-190,-140,380,78,RED,1,16,8);g.text('JANUARY',0,-82,52,'#ffffff',al='c');g.text('2027',0,82,136,al='c',maxw=340)
        if 97.72<t<98.62:g.slab('SPEECH?',470,300,150,'#ffffff',back(pr(t,97.72,.2)),-6)
        if 98.62<t<99.3:
            with g.at(1500,350,back(pr(t,98.62,.12)),8):g.star(0,0,150,280,12,YEL,ink=10,jag=.2,seed=4);g.text('pop',0,34,120,RED,'bang','c')
# ============================================================ 99.0  espresso, shaken
@scene(99.0,104.28)
class Shaken:
    def __init__(s):
        def scr(i):
            def f(g):
                c=[YEL,'#7fe9ff','#ff8fb3','#b7ff8a'][i];g.text(['TYRE DELTA','GAP','PLAN F','RAIN?'][i],256,64,50,c,al='c')
                if i<2:P=[(30+k*42,230-rnd(k,i)*120) for k in range(12)];g.stroke(P,c,10)
                elif i==2:[g.rect(50+k*88,240-60-rnd(k,9)*90,60,60+rnd(k,9)*90,c) for k in range(5)]
                else:g.text('ASK MUM',256,180,80,'#ffffff',al='c')
            return tex(f'a1_scr{i}',512,256,f,'#1b2360')
        s.sc=[scr(i) for i in range(4)]
        def mach(b):
            b.box(.95,.16,.62,T(0,.08,0),'B',0,.03);b.box(.95,.62,.34,T(0,.42,-.14),'A',GLOSS,.05);b.box(1.0,.26,.62,T(0,.82,0),'A',GLOSS,.06);b.box(.7,.05,.02,T(0,.86,.315),'C');[b.cyl(.05,.10,T(x,.66,.14),'B',0,12) for x in(-.22,.22)];[b.box(.26,.045,.05,T(x,.64,.30),'#4a2513',0,.01) for x in(-.22,.22)];[b.cyl(.045,.05,T(x,.93,.18)@RX(0),'#24222b',0,12) for x in(-.3,-.1,.1,.3)];b.torus(.10,.018,T(.52,.62,.1)@RZ(PI/2),'B')
        s.ma=mesh('a1_machine',mach);s.sh=mesh('a1_shaker',lambda b:b.lathe([(0,0),(.062,0),(.082,.20),(.086,.215),(.060,.29),(.040,.31),(.040,.36),(0,.375)],20,['A','A','B','A','A','B','A'],GLOSS))
    def world(s,t,r):
        r.skyc('#12c6b4','#c8fff2');day(r,(0,1,0),8,sun=(-.4,.75,.75),shade=(.52,.55,.82));room(r,'#19b7a8','#ffe6b8',14,7,4.4,trim=YEL)
        for i in range(4):P_screen(r,T(-3.75+i*2.5,2.95,-3.44),2.2,1.1,s.sc[i],frame='#0d4f57',glow=True)
        P_box(r,T(.4,.5,.35),6.4,1.0,.8,RED);P_box(r,T(.4,1.03,.35),6.7,.07,1.0,'#fff4df');[P_box(r,T(-2.4+i*1.12,.5,.76),.9,.72,.03,light(RED,.16)) for i in range(6)]
        sk=pr(t,103.0,.12)*(1-pr(t,104.1,.15));jit=(lambda s_:noise(t*24,s_)*sk);hop=lambda i:abs(noise(t*20,i))*.05*sk
        r.draw(s.ma,T(1.75,1.07+hop(3)*.4,.3)@RZ(jit(4)*.03)@S(1.25),'#e9edf5','#24222b',RED)
        wk=cl(t-99.0,0,2.1);d,w=walk(wk,2.45,.8);x=-5.2+d;turn=eio(pr(t,101.0,.35))
        if t<101.05:rob(r,T(x,0,-.6),**w)
        else:
            tk=eio(pr(t,101.75,.35));und=eio(pr(t,102.2,.3))*(1-eio(pr(t,102.75,.3)));up_=eio(pr(t,102.8,.22));hz=-.08-und*.46-.40*up_;Y=lerp(1.12,1.50,up_)+jit(1)*.14;X=lerp(.42,.34,up_)+jit(2)*.05
            sh=((X,Y+.13,hz-.02+jit(5)*.10),(X,Y-.05+.13*0+.0,hz+.05+jit(5)*.10)) if t>102.7 else ((lerp(.10,.42,tk),lerp(.72,1.18,tk),lerp(-.34,hz,tk)),(.08,.72,.34))
            o=rob(r,T(-.05,0,-.42)@RY(FC*turn),hands=sh)
            for gk in range(3 if sk>.3 else 1):
                tt=t-gk*.02;o_=0 if gk==0 else (noise(tt*24+gk*3,1)*.20)*sk
                if t>=101.9:
                    P=(-.05-hz+(noise(tt*24,5)*-.12*sk if gk else -jit(5)*.10),1.0,0);hL=o['handL'][:3,3];hR=o['handR'][:3,3];p=(hL+hR)/2 if t>102.7 else hL
                    r.draw(s.sh,T(p[0]+o_*.3,p[1]-.17+o_,p[2]+.075)@RZ(jit(6)*.35),'#e9edf5','#aab4c6',alpha=1 if gk==0 else .35)
        if t<101.9:r.draw(s.sh,T(.03,1.07,.33),'#e9edf5','#aab4c6')
        r.tube([(1.2,1.86,.30),(.85,1.98,.31),(.56,1.90,.32),(.50,1.72,.33)],.035,'#aab4c6')
        if 102.3<t<102.8:r.tube([(.50,1.70,.33),(.50,1.42,.33)],.014,'#4a2513')
        for i,(x_,c) in enumerate([(-.95,'#ffffff'),(-1.35,YEL),(-1.75,'#ffffff')]):P_cup(r,T(x_,1.07+hop(i)*2.2,.42)@RZ(jit(i+7)*.3)@S(1.5),c,False)
        # the spoon: stands up hopefully, then faints on "not stirred"
        a=eio(pr(t,102.9,.3))*(1-bounce(pr(t,103.6,.45)));M=T(-.62,1.09,.55)@RZ(a*1.45);P_box(r,M@T(.16,0,0),.26,.016,.022,'#c9d2e0');P_sphere(r,M@T(.33,0,0)@S(1.5,.4,1),.038,'#c9d2e0')
        for i in range(4):
            xx=-2.9+i*1.95+(i>1)*.5;to=x if t<101.05 else -.05;yaw=math.atan2(-( -.5-2.35),to-xx);b=PI/2;rel=cl(yaw-b,-1.1,1.1);o=st(r,T(xx,-.1+hop(i)*.6,2.35)@RY(b+rel*.5),i+1,'shock' if t>103 else 'neutral',headset='#24222b',hr=(rel*.5+jit(i)*.12,.05,jit(i+20)*.18),hands=((.42,1.05,-.12),(.42,1.05,.12)))
            P_board(r,T(*(o['handL'][:3,3]*.5+o['handR'][:3,3]*.5+np.array([0,.05,-.07])))@RX(-.9),.4,.5,sign('NOTES',INK,'#fffdf5',128,128))
        for i in range(10):
            if sk>.1:u=(t*1.7+rnd(i))%1;P_board(r,T(-3+rnd(i,2)*6,1.6+u*1.6,-1.8+rnd(i,4)*1.0)@RY(t*6+i)@RX(t*5+i),.3,.38,sign('PLAN',RED,'#fffdf5',128,128))
        c=spline(t,[(98.9,(-4.3,1.75,5.2)),(100.7,(-1.0,1.72,4.6)),(102.3,(.25,1.66,2.35)),(103.1,(.2,1.58,2.0)),(104.4,(.15,1.58,1.85))]);tg=spline(t,[(98.9,(-3.6,1.5,-.5)),(100.7,(-.6,1.45,-.5)),(102.3,(.18,1.46,-.4)),(103.1,(.13,1.43,-.4)),(104.4,(.13,1.43,-.4))]);r.cam(np.array(c)+np.array([jit(31),jit(32),0])*.02,tg,42)
    def over(s,t,g,r):
        if 101.8<t<102.95:g.bubble('Espresso.',1330,270,72,back(pr(t,101.8,.2)),(-265,150))
        if 103.02<t<104.15:g.speed(960,470,t,40,'#ffffff',.75,470);0
        if 103.02<t<103.52:g.slab('SHAKEN',960+noise(t*22,3)*16,850+noise(t*22,4)*12,170,YEL,back(pr(t,103.02,.14)),-4)
        elif 103.52<=t:g.slab('NOT STIRRED',960,860,130,'#ffffff',back(pr(t,103.52,.16)),2)
# ============================================================ 104.3  he pulls the plug
@scene(104.28,106.0)
class Unplug:
    def __init__(s):s.d=tex('a1_dnu',512,256,lambda g:(g.rect(10,10,492,236,None,1,14,12,RED),g.text('DO NOT',256,110,88,RED,al='c'),g.text('UNPLUG',256,206,88,RED,al='c')),'#fffdf5')
    def world(s,t,r):
        if t<104.92:
            r.skyc('#ffc21a','#ffc21a');day(r,(0,1,0),4,sun=(-.5,.7,.7));P_box(r,T(0,1,-.1),9,6,.2,'#ffc21a',id=241);P_box(r,T(0,.0,-.0),9,.3,.1,RED)
            k=eo(pr(t,104.4,.22));P_rbox(r,T(0,1.0,.03),.52,.52,.07,'#ffffff',.03);[P_box(r,T(x,1.0,.068),.05,.12,.005,INK) for x in(-.08,.08)];P_screen(r,T(0,1.62,.02),.92,.46,s.d,frame='#ffffff')
            z=.09+k*.62;M=T(k*.25,1.0-k*.05,z)@RZ(k*.35);[P_box(r,M@T(x,0,-.02+.0),.04,.08,.12,'#d5b04a') for x in(-.08,.08)];P_rbox(r,M@T(0,0,.12),.34,.30,.18,INK,.05);r.tube([xf(M,(0,-.1,.18)),xf(M,(-.05,-.3,.2)),(-.5,.35,.55),(-1.6,.12,.35)],.035,INK)
            H=xf(M,(.12,0,.16));r.tube([H+np.array([.06,.0,.03]),H+np.array([.6,-.25,.4]),H+np.array([1.4,-.7,1.0])],[.09,.12,.15],'#22222b');r.draw(mesh('hand',_hand),T(*(H+np.array([.02,0,.02])))@RY(PI-.5)@S(3.0),'#f4f0e6')
            r.tube([H+np.array([.10,-.02,.05]),H+np.array([.17,-.05,.10])],[.125,.13],'#ffffff')
            if t>104.42:sparks(r,t,(0,1.0,.12),18,'#ffffff',4,.7,2,.03)
            r.cam((.75-.15*(t-104.3),1.25,2.15),(.12,1.12,.1),40)
        else:
            off=lambda i:1-pr(t,104.98+i*.085,.06);D=eio(pr(t,104.98,.75));W=lambda a,b:mixc(a,b,D)
            r.skyc('#3f35a8','#3f35a8');r.light(sun=(-.3,.8,.6),sunc=tuple(lerp(a,b,D) for a,b in zip((1.05,1,.94),(.50,.52,1.0))),shade=tuple(lerp(a,b,D) for a,b in zip((.62,.53,.76),(.34,.30,.72))),rim=.9*D,rimc=(.35,.9,1),center=(0,1,-2),radius=12);room(r,W('#fff0cf','#9a86ff'),W('#f0d9a8','#6a5ae0'),22,18,7.5,front=6)
            for i in range(10):x=(-1 if i%2 else 1)*3.6;z=-8+(i//2)*2.8;o=off(9-i);lamp(r,T(x,6.3,z),2.6,.16,.7,o);P_box(r,T(x,6.9,z),.05,1.1,.05,'#54507c')
            for i in range(3):P_screen(r,T(-6.4+i*6.4,4.3,-8.9),4.2,2.0,sign('PRODUCTION: 100%' if off(i*2)>.5 else ' ','#7fffcf','#123a5c' if off(i*2)>.5 else '#1a1640',512,256),glow=off(i*2)>.5)
            ly=lerp(2.0,.32,ei(pr(t,105.15,.75)));car(r,T(0,ly,-3.6)@RY(-.5),'FER',16,driver=None,tyre='soft');[P_box(r,T(0,ly/2,-3.6)@RY(-.5)@T(0,0,z)@RZ(a),3.0,.12,.1,YEL) for z in(-.5,.5) for a in(math.asin(min(.95,ly/3.0)),-math.asin(min(.95,ly/3.0)))];P_box(r,T(0,ly-.06,-3.6)@RY(-.5),3.4,.12,1.4,YEL);P_box(r,T(0,.05,-3.6)@RY(-.5),3.4,.1,1.4,'#4a4c5e')
            for i,(x,z) in enumerate([(-5.4,-4.4),(5.6,-4.6),(-5.8,-.6)]):
                dr=eo(pr(t,105.2+i*.1,.5));sg=1 if x<0 else -1;P_cyl(r,T(x,0,z),.5,.5,ORANGE);r.tube([(x,.5,z),(x-sg*.2,2.1,z)],.19,ORANGE);e=(x+sg*1.5,lerp(3.0,.9,dr),z);r.tube([(x-sg*.2,2.1,z),(x+sg*.5,lerp(3.0,2.15,dr),z),e],.14,ORANGE);P_sphere(r,T(*e),.2,'#24222b')
            for i,(x,z) in enumerate([(-3.5,-1.9),(3.9,-1.7),(2.0,-6.4)]):st(r,T(x,0,z)@RY(-.6 if x<0 else PI+.5),i+2,'shock' if t>105.1 else 'happy',hands=((.45,1.15,-.1),(.45,1.15,.1)),hr=(0,.35*pr(t,105.1,.2),0))
            o=rob(r,T(1.15,0,2.3)@RY(PI/2+.35),hands=((.28,.98,-.34),(.05,.72,.35)));h=o['handL'][:3,3];P_rbox(r,T(h[0],h[1]-.05,h[2]-.02),.13,.16,.10,INK,.02);r.tube([h+np.array([0,-.1,0]),(h[0]-.15,.35,h[2]),(h[0]-.9,.04,h[2]+.3),(-2.5,.04,3.0)],.022,INK)
            r.cam((-.55,1.75,5.6-.3*(t-104.9)),(-.2,2.0,-2),46)
    def over(s,t,g,r):
        if 104.4<t<104.7:
            with g.at(1470,300,back(pr(t,104.4,.12)),7):g.star(0,0,170,290,11,'#ffffff',ink=9,jag=.2,seed=2);g.text('PLOP',0,46,140,RED,'bang','c')
# ============================================================ 106.0  THE STARE
def beard(r,HM,k,col):
    if k<=0:return
    for i in range(7):
        a=(i-3)*.30;M=HM@T(.105*math.cos(a)+.012,-.095-.012*math.cos(a*2),-.115*math.sin(a));r.tube([(0,0,0),(.03,-.10*k,0),(.012,-.30*k*(1-.25*abs(i-3)/3),0)],[.045,.044,.008],col,M,id=231)
@scene(106.0,111.3)
class Stare:
    def __init__(s):
        def clk(g):
            g.circle(256,256,250,INK);g.circle(256,256,222,'#fffdf5')
            for i in range(12):a=i*PI/6;g.line(256+math.sin(a)*190,256-math.cos(a)*190,256+math.sin(a)*214,256-math.cos(a)*214,INK,14 if i%3==0 else 8)
        s.ck=tex('a1_clock',512,512,clk)
    def world(s,t,r):
        u=ss(pr(t,107.0,2.9));cold=pr(t,109.3,.5);mx=lambda a,b,c:mixc(a,b,min(1,u*2)) if u<.5 else mixc(b,c,u*2-1)
        sky=mx('#7fdcff','#ffb14a','#ff4f7d');wall=mx('#ffe1a0','#ffb070','#7a55d8');sc=tuple(lerp(a,b,u) for a,b in zip((1.06,1.0,.92),(1.12,.72,.78)));r.skyc(sky,sky);r.light(sun=(lerp(-.7,.75,u),lerp(.8,.42,u),.75),sunc=sc,shade=tuple(lerp(a,b,u) for a,b in zip((.60,.55,.80),(.40,.32,.80))),rim=.2+.7*u,rimc=(1,.75,.45),center=(0,1.2,0),radius=5,spec=.7*(1-pr(t,107,1.5)))
        room(r,wall,mx('#f0c98a','#e59a68','#5a3fb8'),12,5.6,4.4,trim=None);P_box(r,T(-.95,2.0,-2.76),3.5,2.4,.08,'#fff4df');P_box(r,T(-.95,2.0,-2.73),3.2,2.1,.06,sky,flags=UNLIT)
        sy=lerp(2.75,1.05,u);P_cyl(r,T(-1.15,sy,-2.71)@RX(PI/2),.30,.02,mx('#fffbe0','#fff3b0','#ffd36b'),flags=UNLIT)
        for i in range(11):P_box(r,T(-.95,1.04+i*.192,-2.62)@RX(.55),3.24,.012,.13,mx('#ffffff','#ffd9a0','#a888ff'))
        # clock
        C=T(1.62,2.42,-2.66);P_board(r,C,.98,.98,s.ck);sec=-u*4*2*PI-pr(t,106.0,1)*.0;P_box(r,C@T(0,0,.02)@RZ(-.6-u*.42)@T(0,.17,0),.035,.40,.012,INK);P_box(r,C@T(0,0,.02)@RZ(-2.1)@T(0,.11,0),.045,.26,.012,INK);P_box(r,C@T(0,0,.035)@RZ(sec)@T(0,.15,0),.018,.46,.01,RED);P_cyl(r,C@RX(PI/2)@T(0,.02,0),.035,.03,RED)
        br=0 if t<106 else math.sin(t*1.7)*.0
        o=rob(r,T(0,0,0)@RY(FC),hands=((.30,1.17,-.30),(.05,.72,.35)));h=o['handL'][:3,3];cp=T(h[0]+.0,h[1]+.055,h[2]+.03);P_cyl(r,cp@T(0,-.012,0),.105,.014,'#ffffff');P_cup(r,cp@S(1.3),'#ffffff')
        # steam freezes solid, then snaps off
        fz=pr(t,109.2,.45);tm=min(t,109.2);sn=t-109.95;base=np.array([cp[0,3],cp[1,3]+.13,cp[2,3]]);col=mixc('#ffffff','#9fe6ff',fz)
        P=[(math.sin(tm*2.6+k*1.1)*.035*(k/3),k*.085,math.cos(tm*2+k)*.012) for k in range(5)];Ms=T(*base)
        if sn>0:Ms=T(base[0]+sn*.35,base[1]-4.9*sn*sn+.25*sn,base[2])@RZ(-sn*6)
        if sn<.75:r.tube(P,[.020,.026,.022,.016,.006],col,Ms)
        # engineers: beard and cobwebs
        L=[(-1.12,-1.05,0,'#6b3a1c'),(-2.05,-1.5,2,'#c9ccd4'),(2.02,-1.55,4,'#a4602c')]
        for i,(x,z,sk_,c) in enumerate(L):
            rel=math.atan2(-(0-z),0-x)-FC;rel=(rel+PI)%(2*PI)-PI;g_=u if i<2 else u*.0;ol=mixc(HC[i],'#e6e6ee',.75*u)
            q=fig(r,fc(x,z,0,rel*.35),mood='worried' if t<109.9 else 'dead' if i==1 else 'shock',**dict(STAFF,skin=sk_,hair=['short','side','puff'][i],hairc=ol),headset='#24222b' if i!=1 else False,hr=(rel*.35,0,0),hands=((.25,1.02,-.05),(.25,1.0,.08)));beard(r,q['head'],back(cl(u*1.15-.05))*(1.15 if i==0 else .85) if i<2 else 0,ol)
        # plant wilts
        X,Z=1.05,-1.05;P_cyl(r,T(X,0,Z),.20,.85,'#fff4df');P_cyl(r,T(X,.85,Z),.17,.26,ORANGE);w=u
        for i in range(7):
            a=i*.9+.3;hh=.62+.13*(i%3);c=mixc('#2fb45a','#a8743a',w);dx,dz=math.cos(a),math.sin(a);p0=(X,1.10,Z);p1=(X+dx*.08,1.10+hh*.55*(1-.25*w),Z+dz*.08);p2=(X+dx*(.20+.10*w),1.10+hh*(1-.62*w),Z+dz*(.20+.1*w));p3=(X+dx*(.30+.0*w),1.10+hh*(1.12-1.35*w),Z+dz*(.30));r.tube([p0,p1,p2,p3],[.014,.03,.055,.008],c)
        for i in range(3):
            q=pr(t,108.4+i*.45,.7)
            if q>0:P_box(r,T(X+.22-.1*i+math.sin(q*7)*.06,lerp(1.5,.02,q),Z+.3)@RZ(q*5+i)@RY(i),.10,.012,.05,'#a8743a')
        k=ss(pr(t,106.0,4.2));k2=eio(pr(t,109.95,.75));D=lerp(3.7,2.15,k)-.85*k2;r.cam((0,1.52+.06*k2,D),(lerp(.14,0,k2),lerp(1.50,1.585,k2),0),34)
    def over(s,t,g,r):
        if t>110.65:
            k=eo(pr(t,110.65,.2));[g.rect(0,y,1920,h_,INK) for y,h_ in((0,54*k),(1080-54*k,60))] if 0 else None
        if 109.42<t<110.0:g.slab('4 MINUTES',400,840,104,YEL,back(pr(t,109.42,.2)),-4)
# ============================================================ 111.3  aerodynamics
@scene(111.3,114.1)
class Duck:
    def __init__(s):
        def eq(g):
            L=['downforce = down + force','Cl = 2L / v²S','Re = vL / n','F = ½v² Cd A','a² + b² = car']
            for i,(q,x,y,z) in enumerate([(L[0],60,110,60),(L[1],70,220,60),(L[2],620,230,54),(L[3],80,350,60),('= PAIN',650,350,70),(L[4],90,460,54)]):g.text(q,x,y,z,'#eafff4','mono',maxw=930-x)
            g.stroke([(640,470),(720,420),(830,410),(930,455),(820,470),(640,470)],YEL,7);[g.stroke([(560,400+k*26),(700,380+k*20),(940,400+k*24)],'#7fe9ff',4) for k in range(4)]
        s.eq=tex('a1_eq',1024,512,eq,'#1f7a5c')
        def duck(g):
            W='#ffffff';body=g.smooth([(300,300),(360,380),(520,410),(680,380),(760,270),(690,290),(600,270),(500,280),(455,240),(470,170),(420,110),(345,115),(305,170),(318,235)],True);g.poly(body,YEL,ink=12,inkc=W);g.poly([(312,150),(210,170),(212,190),(310,205)],ORANGE,ink=10,inkc=W);g.circle(372,162,11,INK);g.stroke([(500,320),(560,360),(640,330)],W,10);[g.stroke([(160+k*0,440+k*24),(400,425+k*24),(620,445+k*24),(880,430+k*24)],'#7fe9ff',9) for k in range(2)];g.text('QUACK',810,170,88,W,'bang','c')
        s.dk=tex('a1_duck',1024,512,duck,'#1f7a5c')
    def world(s,t,r):
        r.skyc('#ff9a3c','#ffd08a');day(r,(0,1,0),7,sun=(.45,.75,.7));room(r,'#ff9a3c','#ffdc9c',14,6,4.8,trim='#ffffff')
        f=eio(pr(t,113.55,.34))*PI+math.sin(max(0,t-113.89)*16)*.10*math.exp(-max(0,t-113.89)*5)*(t>113.89);wob=math.sin(t*2)*.0
        P_box(r,T(.55,2.05,-1.6)@T(-2.15,-.95,0),.10,2.3,.10,'#8a4f2a');P_box(r,T(.55,2.05,-1.6)@T(2.15,-.95,0),.10,2.3,.10,'#8a4f2a');[P_box(r,T(.55+x,.06,-1.6),.12,.12,1.1,'#8a4f2a') for x in(-2.15,2.15)]
        B=T(.55,2.05,-1.6)@RX(-f);P_box(r,B,4.0,2.04,.07,'#8a4f2a');P_board(r,B@T(0,0,.04),3.8,1.88,s.eq,ds=False);P_board(r,B@RX(PI)@T(0,0,.04),3.8,1.88,s.dk,ds=False)
        re=eio(pr(t,113.2,.32))*(1-eio(pr(t,113.95,.3)));pt=eio(pr(t,111.7,.3))*(1-eio(pr(t,112.9,.3)));o=rob(r,fc(-2.25,-1.0,0,.12),hands=((lerp(lerp(.06,.10,pt),-.18,re),lerp(lerp(.72,1.35,pt),1.42,re),lerp(lerp(-.34,-.66,pt),-.62,re)),(.06,.72,.34)))
        h=o['handL'][:3,3];dn_=np.array([.16,-.56,.16]);up_=np.array([.62,.34,-.12]);bk=np.array([.10,.40,.30]);v=dn_+(up_-dn_)*pt;v=v+(bk-v)*re;v=v/np.linalg.norm(v)*.71;r.tube([h-v*.12,h+v],.016,'#ffffff')
        for i in range(5):
            x=-1.9+i*.95;late=t>113.72;j=abs(math.sin(t*13+i))*.03*late;w_=math.sin(t*26+i*2)*.05*late
            st(r,T(x,-1.05+j,1.5+.25*(i%2))@RY(PI/2+(.25-.1*i)),i,'shock' if late else 'neutral',hr=(0,.10 if not late else -.12,0),hands=((.36,1.12,-.12),(.36+w_,1.16,.10)));P_board(r,T(x+.02,.17+j,1.12+.25*(i%2))@RX(-.75),.42,.5,sign('DUCK' if late else '???',INK,'#fffdf5',128,128))
        a=ss(pr(t,111.3,2.8));r.cam((lerp(1.0,-.45,a),lerp(1.45,1.62,a),lerp(3.9,3.0,a)),(lerp(-.2,-.25,a),1.62,-1.3),44)
    def over(s,t,g,r):pass
# ============================================================ 114.1  the floor flips
def _cave(b):
    for k in range(34):
        x=-9+rnd(k,1)*18;z=-5+rnd(k,2)*7.5;h=.6+rnd(k,3)*1.5
        if abs(abs(x)-4.1)<2.3 and z>-4.9:continue
        b.cyl(.14+.22*rnd(k,4),h,T(x,-h/2,z)@RX(PI),['A','B'][k%2],0,7,.0)
def _rockwall(b):
    n=11
    for i in range(n):
        for j in range(4):
            x=-9+i*18/n;w=18/n;y=j*1.35;d=.25+rnd(i+j*17,5)*.7;v=[(x,y,0),(x+w,y,0),(x+w,y+1.35,0),(x,y+1.35,0),(x+w*(.3+.4*rnd(i,j)),y+.68,d)];b.tris(v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],['A','B'][(i+j)%2])
@scene(114.1,120.1)
class Flip:
    def __init__(s):s.cv=mesh('a1_stalac',_cave);s.rw=mesh('a1_rock',_rockwall);s.sg=[sign(q,c,'#24222b',512,128) for q,c in(('CAVE','#7fe9ff'),('GADGETS',YEL))];s.dc=tex('a1_xls',256,128,lambda g:[g.rect(12+i*60,14+j*26,52,18,['#8fdcff','#c8ffd8','#ffd08a'][(i+j)%3]) for i in range(4) for j in range(4)],'#ffffff');s.dk=tex('a1_radar',256,128,lambda g:([g.circle(128,64,rr,None,1,4,'#4dffc3') for rr in(20,40,58)],g.line(128,64,170,24,'#4dffc3',5)),'#0f2a5c')
    def flat(s,r,M,i):
        P_desk(r,M@T(0,0,-.1)@RY(PI/2),1.7,.75);P_screen(r,M@T(0,1.12,-.25),.9,.52,s.dc);P_cup(r,M@T(.6,.76,.05),'#ffffff');P_rbox(r,M@T(-.6,.83,-.1),.28,.14,.22,[TEAL,YEL,PINK][i%3],.02)
    def cave(s,r,M,i,t):
        P_rbox(r,M@T(0,.42,-.1),1.9,.84,.8,'#5b4bc4',.12);P_rbox(r,M@T(0,.88,-.1),2.1,.1,.95,['#ffb52e','#12c6b4','#ff5d8f'][i%3],.03);k=i%6
        if k==0:P_screen(r,M@T(0,1.42,-.3),1.3,.8,s.dk,glow=True)
        elif k==1:P_cyl(r,M@T(-.45,.93,0),.05,.42,'#d5dbe6');P_sphere(r,M@T(-.45,1.42,0),.12,'#7fe9ff',flags=UNLIT);P_cyl(r,M@T(.35,.93,0),.16,.30,'#7dff9a');P_smoke(r,xf(M,(.35,1.42+.05*math.sin(t*3),0)),.16,'#b7ffcb',1)
        elif k==2:helmet(r,M@T(0,1.16,0)@RY(FC),scale=1.3);P_cyl(r,M@T(0,.93,0),.12,.06,YEL)
        elif k==3:
            r.draw(WF(),M@T(0,1.37,0)@RZ(t*2),'#fff',YEL,RED);[P_cone(r,M@T(0,1.37,0)@RZ(a+t*2)@T(0,.42,0),.055,.16,'#d5dbe6') for a in np.arange(8)*PI/4]
        elif k==4:P_rbox(r,M@T(0,1.10,0),.6,.34,.34,RED,.04);r.tube([xf(M,(.2,1.27,0)),xf(M,(.3,1.55,0)),xf(M,(.62,1.75+.03*math.sin(t*5),0))],.025,'#d5dbe6');P_sphere(r,M@T(.62,1.78,0),.08,YEL,flags=UNLIT)
        else:[P_cyl(r,M@T(-.5+q*.33,.93,0),.045,.32+.08*(q%2),[RED,YEL,TEAL,PINK][q]) for q in range(4)]
    def world(s,t,r):
        k=eio(pr(t,114.95,2.6));mk=lambda a,b:mixc(a,b,k)
        r.skyc(mk('#fff0c0','#3a2bb0'),mk('#fff0c0','#ff7a3a'));r.light(sun=(-.45,.8,.6),sunc=tuple(lerp(a,b,k) for a,b in zip((1.05,1,.94),(.78,.76,1.18))),shade=tuple(lerp(a,b,k) for a,b in zip((.64,.55,.76),(.44,.34,.86))),rim=.9*k,rimc=(.25,.95,1),center=(0,.5,-1),radius=9)
        P_box(r,T(0,-2.2,0),22,.1,16,'#241a6e',flags=MATTEI);P_box(r,T(0,2.6,-5.3),20,5.4,.2,'#fff0c0');sl=eio(pr(t,115.9,.8))
        for sg in(-1,1):r.draw(s.rw,T(sg*9.2*(1-sl)+0*sg,-.1,-5.18)@S(1 if sl>.999 else 1,1,1) if sl>0 else T(sg*40,0,0),'#6a55e0','#4a39b8') if sg==1 else None
        P_box(r,T(-9.8,2.6,-1),.2,5.4,9,mk('#ffe3a0','#4a39b8'));P_box(r,T(9.8,2.6,-1),.2,5.4,9,mk('#ffe3a0','#4a39b8'))
        dc=back(pr(t,116.9,.5),1.2);r.draw(s.cv,T(0,8.2-2.9*dc,0),'#6a55e0','#8f7bff') if dc>0 else None
        # floor frame + six flipping slabs
        for i in range(8):
            c,rw=i%4,i//4;x=-5.1+c*3.4;z=-2.9+rw*3.3;t0=[115.15,115.4,115.65,115.9,116.25,116.5,116.75,117.0][i];a=eio(pr(t,t0,.75))*PI;j=.0;M=T(x,-.12,z)@RX(-a)
            P_box(r,M,3.2,.24,3.0,'#ffcf7a',flags=MATTEI);P_box(r,M@T(0,-.13,0),3.1,.03,2.9,'#7a5cff',flags=MATTEI)
            if a<PI*.93:s.flat(r,M@T(0,.12,0),i)
            if a>PI*.07:s.cave(r,M@RX(PI)@T(0,.12,0),[0,4,2,3,1,5,3,1][i],t)
        for rw in range(2):
            pass
        P_box(r,T(0,-.10,-1.25),15,.2,.24,mk('#e0a24a','#ff7a1a'));P_box(r,T(0,-.10,2.05),15,.2,.24,mk('#e0a24a','#ff7a1a'));[P_box(r,T(-6.8+i*3.4,-.10,-1.2),.14,.2,6.8,mk('#e0a24a','#ff7a1a')) for i in range(5)]
        # Robert on the fixed walkway in front with a lever; engineers cling on behind him
        P_box(r,T(0,-.06,3.1),20,.12,1.9,mk('#ffcf7a','#ff9a3c'),flags=MATTEI);lv=eio(pr(t,114.75,.2));L=T(.78,0,3.0);P_rbox(r,L@T(0,.3,0),.34,.6,.34,RED,.04);tip=(.78-.02,.6+.42*math.cos(lerp(-.45,.7,lv)),3.0-.0+.42*math.sin(lerp(-.45,.7,lv)));r.tube([(.78,.58,3.0),tip],.028,'#24222b');P_sphere(r,T(*tip),.075,YEL)
        on=pr(t,114.35,.3)*(1-eio(pr(t,115.25,.35)));hl=np.linalg.inv(T(0,0,3.0)@RY(FC))@np.array([tip[0]-.08,tip[1]+.03,tip[2],1]);rob(r,T(0,0,3.0)@RY(FC),hands=(tuple(lerp(a_,b_,ss(on)) for a_,b_ in zip((.06,.72,-.34),hl[:3])),(.06,.72,.34)))
        for i,(x,sg) in enumerate([(-4.2,1),(-2.5,1),(3.0,-1),(4.7,-1)]):
            sh=t>115.1;st(r,T(x,.0+abs(math.sin(t*9+i))*.05*(115.1<t<118.3),3.15)@RY(PI/2+sg*.5 if t<117.6 else FC+sg*.6),i,'grin' if t>118.1 else 'scream' if sh else 'neutral',headset='#24222b' if i%2 else False,hands=((.02,1.66,-.33),(.02,1.66,.33)) if sh and t<118.2 else ((.1,.72,-.34),(.1,.72,.34)),hr=(0,.1,0))
        if t>117.2:
            for i in range(2):
                q=back(pr(t,(117.3,118.1)[i],.3))
                if q>0:P_screen(r,T((-4.2,4.0)[i],3.75,-4.2)@S(max(q,.01)),3.1,.78,s.sg[i],frame=['#7fe9ff',YEL][i])
        a=ss(pr(t,114.1,1.2));b=ss(pr(t,115.0,2.6));c=ss(pr(t,117.8,2.4));r.cam((lerp(.35,-1.2,b)+c*1.9,lerp(1.5,2.6,b)-.8*c,lerp(6.0,8.4,b)-2.0*c),(lerp(.2,0,b)+.25*c,lerp(1.35,1.55,b)+.1*c,lerp(2,0,b)+.8*c),44)
    def over(s,t,g,r):pass
for c_ in [(92.9,'crowd',-10),(96.2,'cheer',-7),(98.6,'balloon',0),(99.05,'boom',-14),(102.25,'steam',-8),(103.05,'ratchet',-3),(104.4,'clank',-4),(105.0,'powerdown',0),(107.0,'tick',-4),(109.2,'snap',-8),(109.98,'clink',-2),(113.6,'creak',-3),(114.78,'clank',-4),(115.2,'roll',-4),(117.0,'thud',-4)]:cue(*c_)

# ============================================================ 120.1  Bahrain
def camel(r,M,t,hs=False,c='#d9a05a'):
    def f(b):
        b.sphere(.62,T(0,1.45,0)@S(1.35,.78,.72),'A',0,18,12);b.sphere(.36,T(.02,1.98,0)@S(.95,1.1,.75),'B',0,14,10)
        for x in(-.55,.55):
            for z in(-.24,.24):b.tube([(x,1.3,z),(x+.03,.7,z),(x,.1,z)],[.15,.09,.075],'A');b.sphere(.12,T(x+.04,.06,z)@S(1.2,.5,1),'B',0,10,6)
        b.tube([(.62,1.5,0),(1.0,1.42,0),(1.22,1.85,0),(1.28,2.2,0)],[.26,.19,.15,.15],'A');b.tube([(-.8,1.6,0),(-.98,1.2,0),(-.95,.95,0)],[.05,.035,.06],'B')
    r.draw(mesh('a1_camel',f),M,c,dark(c,.2),id=201);H=M@T(1.32,2.28,0)@RZ(.06*math.sin(t*3))
    r.draw(mesh('a1_camelh',lambda b:(b.sphere(.2,S(1.1,.95,.9),'A'),b.sphere(.15,T(.24,-.05,0)@S(1.3,.75,.9),'A'),[b.sphere(.06,T(-.08,.2,q)@S(.6,1.3,.6),'A',0,8,6) for q in(-.13,.13)],[b.sphere(.055,T(.12,.09,q),'#ffffff',0,10,8) for q in(-.13,.13)],[b.sphere(.03,T(.165,.09,q*1.05),INK,0,8,6) for q in(-.14,.14)])),H,c,id=202)
    r.draw(mesh('a1_cameljaw',lambda b:b.sphere(.12,S(1.3,.45,.85),'A')),H@T(.24+.03*math.sin(t*9),-.17,.04*math.cos(t*9)),dark(c,.15),id=203)
    if hs:
        r.tube([(0,0,.21),(0,.2,.17),(0,.26,0),(0,.2,-.17),(0,0,-.21)],.025,INK,H);[P_cyl(r,H@T(0,.0,q)@RX(PI/2)@T(0,-.03,0),.085,.06,RED) for q in(-.21,.21)];r.tube([(.02,-.05,.23),(.2,-.18,.22),(.36,-.17,.12)],.013,INK,H)
def dunes(r,z0=-16,c='#ffb765',n=9,x0=0.,seed=0):
    for i in range(n):P_sphere(r,T(x0+(i-n/2)*13+rnd(i,seed)*6,-3.4,z0-rnd(i,seed+1)*22)@S(11+rnd(i,seed+2)*7,5.2+rnd(i,seed+3)*2.6,7),1,mixc(c,'#ff8f4a',rnd(i,seed+4)*.5),flags=NOSHADOW,id=248)
@scene(120.1,122.0)
class Bahrain0:
    """rough: the car is nose-down in a dune, Vasseur has a beach spade, the camel has the headset"""
    def world(s,t,r):
        r.skyc('#ff8a4a','#ffe6b0',sun=True,sund=(-.5,.28,-.9),sunsize=.12,sunc='#fff6cf');r.light(sun=(-.5,.6,.55),shade=(.66,.42,.62),center=(0,1,0),radius=8);r.fog('#ffdca0',160,.8);ground(r,'#ffc77a',0);dunes(r)
        P_sphere(r,T(1.9,-.50,1.2)@S(2.6,1.25,1.9),1,'#ffb765')
        # nose down in the dune, wheels spinning; on "rough" it pops out and drives off past the lens
        po=eio(pr(t,121.10,.34));go=max(0,t-121.34);hop=.55*math.sin(math.pi*pr(t,121.10,.42));fx,fz=.36,.93;s_=9*go+9*go*go;X=1.15+fx*s_;Z=-.35+fz*s_;dq=1-((X-1.9)/2.6)**2-((Z-1.2)/1.9)**2;gy=max(0,-.5+1.25*math.sqrt(dq)) if dq>0 else 0;yy=lerp(1.05+.03*math.sin(t*31)*(t<121.1),gy+.03+hop,po);car(r,T(X,yy,Z)@RY(-1.20)@RZ(lerp(-.92+.03*math.sin(t*22),.10*(1-pr(t,121.4,.3)),po)),'FER',16,dist=t*26,driver='LEC',tyre='med')
        if t>121.12:
            for i in range(20):u=pr(t,121.12+.01*(i%5),.62);a_=i*2.4;u<1 and P_sphere(r,T(1.4+math.cos(a_)*(.5+2.2*u*rnd(i,1)),.5+(2.2+1.4*rnd(i,2))*u-3.4*u*u,.6+math.sin(a_)*(.4+1.4*u)),(.10+.20*rnd(i,3))*(1-u)+.01,'#ffb765')
            for i in range(5):P_smoke(r,(X-fx*(3.0+i*.8),gy+.30+.12*i,Z-fz*(3.0+i*.8)),(.34+.10*i)*min(1,go*6)+.001,'#ffd9a0',i)
        d=(t*2.4)%1;dg=math.sin(d*2*PI);o=fig(r,T(-1.15,0,2.05)@RY(.55),mood='sweat' if t<121.15 else 'shock',outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',hair='puff',hairc='#1d1a20',skin=1,headset=INK,lean=(.35+.15*dg,0,0),hands=((.52,.72+.16*dg,-.06),(.42,.92+.16*dg,.10)));h=o['handL'][:3,3];h2=o['handR'][:3,3];q=h+(h-h2)*2.2;r.tube([h2,q],.022,'#ffffff');P_sphere(r,T(*q)@RY(.55)@RZ(-.6)@S(1,.25,.8),.15,BLUE)
        for i in range(12):
            u=(t*2.4+i*.05)%1;P_sphere(r,T(q[0]-u*1.3-rnd(i)*.3,.3+u*2.4-u*u*2.6+rnd(i,2)*.2,q[2]+(rnd(i,3)-.5)*.5),.05*(1-u)+.01,'#ffb765')
        camel(r,T(5.0,0,.35)@RY(PI+.35),t,True);x=-16+(t-120.3)*42;car(r,T(x,0,-7.5),'MER',12,dist=x,driver='ANT')
        a=ss(pr(t,120.0,2.1));r.cam((lerp(-1.6,-.2,a),lerp(1.0,1.35,a),lerp(7.0,6.3,a)),(1.25,1.32,0),40)
    def over(s,t,g,r):g.slab('ROUND 1',1440,170,150,'#ffffff',back(pr(t,120.18,.25)),4)
def road(r,xc,w=13.,col=ASPH,kerb=(RED,'#ffffff'),line='#ffffff',back_=45,ahead=120):
    P_box(r,T(xc+30,-.05,0),400,.1,w,col,flags=MATTEI,id=250);i0=int((xc-back_)//3);i1=int((xc+ahead)//3)
    for i in range(i0,i1):
        for sg in(-1,1):P_box(r,T(i*3+1.5,-.01,sg*(w/2+.5)),3,.12,1.0,kerb[i%2],id=249)
        if i%3==0:P_box(r,T(i*3+1.5,.004,0),3,.004,.16,line,flags=MATTEI|NOINKI,id=250)
@scene(122.0,126.15)
class Bahrain1:
    """Antonelli scoops the two trophies like arcade pick-ups"""
    X0,V=0.,24.
    def world(s,t,r):
        r.skyc('#ff8a4a','#ffe6b0',sun=True,sund=(-.75,.16,-.75),sunsize=.13,sunc='#fff6cf');x=s.V*(t-122);r.light(sun=(.55,.62,.6),shade=(.66,.42,.66),center=(x+1,1,0),radius=11,rim=.25,rimc=(1,.8,.5));r.fog('#ffd49a',210,.85);ground(r,'#ffc77a',-.12);dunes(r,-30,x0=x-15,n=12,seed=3);road(r,x,13,'#6d5a72',(TEAL,'#ffffff'))
        for i in range(int((x-60)//18),int((x+100)//18)):on=t>122.4+((i*7)%5)*.3+max(0,i)*.02;P_light(r,T(i*18,0,-13)@RY(-PI/2+.5),on=on,h=12)
        for i in range(-2,10):P_palm(r,T(i*13-6,0,-10.5-(i%2)*2)@S(.95),['#35b46a','#2a9a72'][i%2])
        wob=math.sin(t*5)*.25;car(r,T(x,0,wob)@RY(-math.cos(t*5)*.05),'MER',12,dist=x,driver='ANT',tyre='soft')
        for t1,xl,yl,sc,nm in((123.95,2.25,.50,1.25,'S'),(124.6,-.58,1.20,1.55,'G')):
            X=s.V*(t1-122)+3.0;k=pr(t,t1,.42)
            if t<t1:X=x+3.2+(t1-t)*4.2;Z=-(t1-t)*2.6;t>t1-1.3 and P_trophy(r,T(X,.55+.15*math.sin(t*6),Z)@RY(t*4)@S(2.2),'#dfe6f2' if nm=='S' else '#ffc21a')
            else:
                p0=np.array([X,.7,0]) if 0 else np.array([x+3.2,.7,0]);p1=np.array([x+xl,yl,wob]);p=p0+(p1-p0)*ss(k)+np.array([0,2.4*math.sin(PI*k)*(1-.2*k),0]);P_trophy(r,T(*p)@RZ(-2*PI*ss(k))@RY(.5)@S(lerp(2.2,sc,k)),'#dfe6f2' if nm=='S' else '#ffc21a');t<t1+.4 and sparks(r,t,(x+3,1.2,0),16,YEL,3,2.2,5,.09)
        for i in range(16):q=(t*2.2+i/16)%1;P_smoke(r,(x-3-q*9,.25+q*.9,(rnd(i)-.5)*2.4),(.15+q*.65)*(1-q)*1.6+.01,'#ffe0b0',i)
        a=ss(pr(t,122,4.1));r.cam((x+lerp(6.0,6.8,a),lerp(.65,1.8,a),lerp(3.6,5.2,a)),(x+lerp(-.2,1.9,a),lerp(.95,1.0,a),0),44)
    def over(s,t,g,r):
        g.name(t,122.5,125.4,'KIMI ANTONELLI','Defending champion · Mercedes · 12',90,790,TEAL)
        for t1,a,b,c,y in((123.95,'SPRINT','+8','#ffffff',190),(124.6,'GRAND PRIX','+25',YEL,300)):
            if t>t1:g.slab(a+' '+b,1390,y-20,88,c,back(pr(t,t1,.2)),-4)
        stand_left(g,t,123.52,126.3,1,4,70,150)
trans(126.15,'whip',.3)
# ============================================================ 126.15  Jeddah
def jsky(r,c,rad=10):r.skyc('#2a1596','#ff3fa8','#3a1ab0');r.light(sun=(-.4,.7,.6),sunc=(1.10,1.0,1.12),shade=(.56,.40,.86),rim=.4,rimc=(.15,.95,.95),center=c,radius=rad);r.fog('#ff3fa8',330,.75)
@scene(126.15,129.1)
class Jeddah1:
    """the city switches on as Verstappen passes"""
    def __init__(s):s.f=tex('a1_chk',512,64,lambda g:[g.rect(i*32,j*32,32,32,'#ffffff' if (i+j)%2 else INK) for i in range(16) for j in range(2)])
    def world(s,t,r):
        V=34;x=V*(t-126.15);jsky(r,(x,1,0),11);ground(r,'#2c2490',-.12);road(r,x,12,'#4a4080',('#ff3fa8','#ffffff'),'#7fe9ff')
        for sg in(-1,1):
            for i in range(int((x-50)//6),int((x+110)//6)):on=i*6<x+4;P_box(r,T(i*6+3,.55,sg*8.0),5.9,1.1,.25,'#12c6b4' if on else '#3a318f',flags=UNLIT if on else 0)
        for i in range(int((x-60)//14),int((x+150)//14)):
            for sg in(-1,1):
                on=i*14<x+6;h=12+rnd(i,sg+3)*22;y=back(pr(x+6-i*14,0,9));P_block(r,T(i*14,-.1,sg*(20+rnd(i,4)*6))@S(1,1+.08*math.sin(PI*cl(y))*(y<1),1),11,h,10,['#5a35c8','#7a3fd0','#4046c8'][i%3],YEL if i%2 else '#7fe9ff',lit=on,seed=i)
        fx=V*(127.2-126.15)
        for sg in(-1,1):P_box(r,T(fx,3,sg*7.2),.6,6,.6,'#ffffff')
        P_box(r,T(fx,6.2,0),.8,1.3,15,INK);P_board(r,T(fx-.42,6.2,0)@RY(-PI/2),14.6,1.15,s.f);P_board(r,T(fx+.42,6.2,0)@RY(PI/2),14.6,1.15,s.f)
        if t<127.2+0:r.tube([(fx-.1,1.15,-7),(fx,1.05,0),(fx-.1,1.15,7)],.06,YEL,flags=UNLIT)
        else:
            for sg in(-1,1):e=min(1,(t-127.17)*2.2);r.tube([(fx,1.15,sg*7),(fx+3*e,1.6+math.sin(t*9)*.3,sg*(7-3.5*(1-e))),(fx+7*e,2.2*(1-e)+.4,sg*(1+4*e))],.06,YEL,flags=UNLIT)
        car(r,T(x,0,.3*math.sin(t*3)),'RBR',3,dist=x,driver='VER',tyre='hard',cols=('#3552e6','#e0303a','#ffc21a'))
        for sg in(-1,1):r.tube([(x-2.9,.95,sg*.6),(x-9,.97,sg*.6),(x-17,1.0,sg*.62)],[.05,.035,.005],'#ff3fa8',flags=UNLIT|NOSHADOW)
        confetti(r,t,127.22,(fx+14,4.5,-4),(1.5,.6,.3),44,3,11,cols=(YEL,'#ffffff','#7fe9ff','#ff3fa8'),size=.26,fl=UNLIT|NOINKI)
        c=spline(t,[(126.0,(-9.5,2.2,2.0)),(127.0,(-4.0,1.0,5.2)),(127.7,(4.8,.9,4.6)),(129.2,(6.6,1.35,3.2))]);r.cam((x+c[0],c[1],c[2]),(x+lerp(1.5,0,pr(t,126,1.6)),.95,0),46,roll=.05*math.sin(t*1.3))
    def over(s,t,g,r):
        if t>127.25:g.slab('ROUND 2',1450,250,120,'#ffffff',back(pr(t,127.26,.22)),-5)
@scene(129.1,131.7)
class Decent:
    """village-show judging: the car wins a rosette that says DECENT"""
    def __init__(s):
        def ros(g):
            g.poly([(180,280),(130,500),(200,460),(240,505),(256,300)],'#1b6fe0',ink=8);g.poly([(332,280),(382,500),(312,460),(272,505),(256,300)],'#1b6fe0',ink=8);g.star(256,200,160,196,20,'#2f8bff',ink=8);g.circle(256,200,128,CREAM,1,8);g.text('DECENT',256,222,62,INK,al='c',maxw=226)
        s.ro=tex('a1_ros',512,512,ros);s.n=[sign(q,INK,'#fffdf5',256,256) for q in('6','6½','6')]
    def world(s,t,r):
        r.skyc('#12c6b4','#c8fff2');day(r,(0,1,0),8,sun=(-.35,.75,.75),shade=(.46,.55,.80));P_box(r,T(0,-.05,0),60,.1,40,'#19c2ae',flags=MATTEI);P_box(r,T(0,3,-6.5),40,7,.2,'#0fae9f')
        for i in range(17):P_box(r,T(-12+i*1.5,4.9-.25*math.sin(i*PI/4)**2,-5.6)@RZ(PI/4),.55,.55,.04,[RED,YEL,'#ffffff',PINK][i%4],flags=NOSHADOW)
        for i in range(12):x=-9.5+i*1.7;st(r,T(x,-.35,-4.6)@RY(FC),i,'happy',c1=[BLUE,PURPLE,'#ff7a1a',PINK][i%4],hands=((.3,1.15,-.05-.12*abs(math.sin(t*9+i))),(.3,1.15,.05+.12*abs(math.sin(t*9+i)))) if t>130.3 else None)
        P_cyl(r,T(-.6,0,-.6),3.7,.28,YEL);P_cyl(r,T(-.6,.28,-.6),3.5,.06,'#ffffff');yaw=-.5+.10*math.sin(t*.8);C=T(-.6,.34,-.6)@RY(yaw);car(r,C,'FER',44,driver='HAM',tyre='med',dist=0)
        pn=pr(t,129.52,.14);b=1+.25*math.sin(PI*pr(t,129.66,.2));nose=xf(C,(1.9,.86,.05));frm=np.array([2.3,1.6,3.6]);p=frm+(nose+np.array([.25,.3,.42])-frm)*eo(pn)
        d,w=walk(cl(t-129.0,0,.45),2.4);jx=3.3-d+.95;hnd=((.1,.72,-.34),(lerp(.45,.62,pn),1.2,.05));o=fig(r,T(2.62+(1-pr(t,129.0,.45))*1.0,0,2.35)@RY(PI-.55),mood='smug',outfit='suit',c1='#8a5a34',c2=YEL,hair='long',hairc='#e6e6ee',skin=0,hands=((.45,1.05,-.15),hnd[1]) if t<129.9 else ((.45,1.1,-.10),(.35,1.05,.12)));h=o['handR'][:3,3]
        if pn>0:P_board(r,T(*p)@RY(.12)@RZ(.10*math.sin(t*3))@S(b*lerp(.7,1,pn)),1.35,1.35,s.ro)
        else:P_board(r,T(h[0]-.1,h[1],h[2]+.12)@S(.7),1.35,1.35,s.ro)
        P_board(r,T(*(o['handL'][:3,3]+np.array([-.03,.06,.06])))@RY(-.5)@RX(-.4),.42,.54,sign('CAR SHOW',INK,'#fffdf5',128,128))
        P_box(r,T(4.3,.42,-1.9)@RY(-.45),3.6,.84,.8,RED)
        for i in range(3):
            M=T(4.3,0,-1.9)@RY(-.45)@T(-1.15+i*1.15,0,-.95)@RY(FC);u=back(pr(t,130.3+i*.12,.25));o=st(r,M,i+2,['neutral','smug','sleepy'][i],outfit='suit',c1=['#3b4a8a','#a5453a','#5a3fb0'][i],hands=((.38,lerp(.95,1.5,u),-.2),(.38,lerp(.95,1.5,u),.2)),hr=(0,0,.05*math.sin(t*3+i)));h=(o['handL'][:3,3]+o['handR'][:3,3])/2;u>.02 and P_board(r,T(h[0]-.03,h[1]+.42*u,h[2]+.09)@RY(-.45),.8*u,.8*u,s.n[i])
        a=ss(pr(t,129.0,2.7));r.cam((lerp(2.6,3.4,a),lerp(1.35,1.75,a),lerp(5.6,6.9,a)),(lerp(.7,1.7,a),1.22,-.4),42)
    def over(s,t,g,r):
        if t>130.3:g.slab('NOTHING CRAZY',560,840,96,'#ffffff',back(pr(t,130.3,.2)),-3)

# ============================================================ 131.7  THE DOUBLE STACK
STRAT=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',hair='side',hairc='#ff9a3c',skin=3)
def hs_mesh():
    def hs(b):
        b.tube([(0,.21*math.sin(q),.172*math.cos(q)) for q in np.linspace(0,PI,15)],.018,INK);[b.cyl(.06,.05,T(0,-.01,z)@RX(PI/2),'A',0,14) for z in(-.16,.16)];b.tube([(0,-.04,-.17),(.1,-.11,-.15),(.175,-.115,-.06)],.010,INK);b.sphere(.022,T(.18,-.115,-.05),INK,0,8,6)
    return mesh('a1_hs',hs)
def garage(r,c1='#7a1fd0',floor='#3a2f8a',back_='#ff3f7a',lab='BOX',lane=True):
    """Jeddah pit box at night: magenta/teal, garage wall at z=-4.2, floor lane"""
    P_box(r,T(0,-.05,2),60,.1,26,floor,flags=MATTEI,id=250);P_box(r,T(0,3.6,-4.4),60,7.2,.3,'#5a2bc0')
    for x in(-9.6,0,9.6):P_box(r,T(x,1.7,-4.2),8.2,3.4,.1,back_ if x==0 else '#12a8a0');P_box(r,T(x,3.55,-4.0),8.6,.35,.5,'#ffffff');P_box(r,T(x,3.25,-3.9),7.8,.08,.1,'#7fe9ff',flags=UNLIT)
    for x in(-4.8,4.8):P_box(r,T(x,1.8,-3.95),.7,3.6,.6,'#ffffff')
    if lab:P_screen(r,T(0,4.75,-4.15),5.6,1.15,sign(lab,'#ffffff',RED,1024,208),frame='#ffffff')
@scene(131.7,134.65)
class Idea:
    """something terrifying: the strategist has an idea"""
    def world(s,t,r):
        z=eio(pr(t,132.45,.35));jsky(r,(0,1,0),7);garage(r,lab='FERRARI PIT WALL')
        bk=eio(pr(t,132.5,.45))
        for i in range(8):
            x=-3.5+i*1.0;sc=t>132.5;j=abs(math.sin(t*17+i))*.05*sc;zz=-1.5-.35*(i%2)-bk*1.1;ru=max(0,t-133.62-.05*abs(i-3.5));sd=1 if i>3 else -1;x+=sd*(ru*2+ru*ru*7);st(r,T(x,j,zz)@RY(FC+(.12*(3.5-i))*.6 if ru<=0 else (0 if sd>0 else PI)),i,'scream' if sc else 'worried' if t>132.1 else 'neutral',headset=INK if i%3==0 else False,hands=((.30,1.42+.05*math.sin(t*25+i),-.36),(.30,1.42-.05*math.sin(t*25+i),.36)) if sc else None,lean=(-.18*bk*(ru<=0),0,0),feet=walk(ru,7,.8)[1]['feet'] if ru>0 else None)
        P_rbox(r,T(0,.42,.95),2.6,.84,.62,'#ffffff');P_box(r,T(0,.55,1.27),2.6,.18,.02,RED);P_board(r,T(-.6,.86,.98)@RX(-1.45),.6,.42,sign('IDEAS:',INK,'#fffdf5',256,128))
        u=pr(t,132.0,.25);bl=(.45+.55*(rnd(int(t*16),3)>.35)) if t<132.55 else 1.;o=fig(r,fc(0,.12),mood='neutral' if t<132.02 else 'grin',headset=INK,**STRAT,hands=((.36,1.0,-.22),(lerp(.36,.15,u),lerp(1.0,1.78,u),lerp(.2,.44,u))),hr=(0,.10*u,0))
        k=back(pr(t,131.98,.3))
        if k>0:
            B=T(0,2.42+.03*math.sin(t*4),.12)@S(k*(1+.25*z));P_sphere(r,B,.24,mixc('#8a6a2a','#fff07a',bl),flags=UNLIT if bl>.6 else 0);P_cyl(r,B@T(0,-.36,0),.10,.16,'#c9ccd8')
            if bl>.6:
                for i in range(10):
                    a=i*PI/5+t*.6;P_box(r,B@RZ(a)@T(.45+.05*math.sin(t*9+i),0,0),.20,.05,.03,YEL,flags=UNLIT|NOSHADOW)
        r.cam((lerp(.9,.15,z),lerp(1.5,1.15,z),lerp(4.6,2.75,z)-.12*(t-132)),(0,lerp(1.5,1.72,z),0),46,roll=.16*z*(1 if t<133.3 else 1))
    def over(s,t,g,r):
        if 132.12<t<133.5:g.bubble('I have an idea.',1500,240,78,back(pr(t,132.12,.2)),(-440,165),maxw=600)
def tortoise(r,M,t):
    def f(b):b.sphere(.5,T(0,.34,0)@S(1.2,.72,.95),'A',0,14,10);b.cyl(.56,.10,T(0,.26,0)@S(1.12,1,.9),'B',0,16);b.sphere(.17,T(.78,.42,0)@S(1.1,1,.9),'B',0,12,8);[b.sphere(.035,T(.88,.48,q),INK,0,8,6) for q in(-.1,.1)];[b.tris([(x-.13,.66-abs(x)*.12,z-.1),(x+.13,.66-abs(x)*.12,z-.1),(x+.13,.66-abs(x)*.12,z+.1),(x-.13,.66-abs(x)*.12,z+.1)],[(0,2,1),(0,3,2)],'C') for x,z in((0,0),)]
    r.draw(mesh('a1_tort',f),M,GREEN,'#ffd27a','#1f7a3d')
    for k,(x,z) in enumerate([(.42,.36),(.42,-.36),(-.42,.36),(-.42,-.36)]):P_sphere(r,M@T(x+.09*math.sin(t*9+k*1.6),.10+.03*max(0,math.cos(t*9+k*1.6)),z)@S(1,.9,1),.12,'#ffd27a')
    P_cyl(r,M@T(0,.68,0),.09,.07,INK);on=int(t*5)%2;P_sphere(r,M@T(0,.82,0),.11,ORANGE if on else '#8a3d10',flags=UNLIT if on else 0)
@scene(134.65,137.1)
class VSC:
    """virtual safety car: so slow that a tortoise with an orange light laps them"""
    def __init__(s):s.v=tex('a1_vsc',512,174,lambda g:(g.text('VIRTUAL',256,76,74,YEL,al='c'),g.text('SAFETY CAR',256,150,74,'#ffffff',al='c',maxw=490)),'#24126a')
    def world(s,t,r):
        u=t-134.65;jsky(r,(u*.5,1,1),9);ground(r,'#2c2490',-.12);road(r,0,13,'#4a4080',('#ff3fa8','#ffffff'),'#7fe9ff',45,40)
        for i in range(-8,9):P_box(r,T(i*6+3,.55,-7.8),5.9,1.1,.25,'#12c6b4',flags=UNLIT)
        for i in range(-4,5):P_block(r,T(i*13,-.1,-23),11,14+rnd(i,2)*16,10,['#5a35c8','#7a3fd0','#4046c8'][i%3],YEL if i%2 else '#7fe9ff',lit=True,seed=i)
        fl=int(t*4)%2
        for x,txt,w in((-3.9,'VSC',5.6),(4.3,'LAP 32',5.0)):
            if x<0 or t>134.96:k=1 if x<0 else back(pr(t,134.96,.25));P_screen(r,T(x,3.35,-7.4)@S(max(k,.01)),w,1.9,s.v if x<0 else sign(txt,'#ffffff',RED,512,256),frame=YEL if fl or x>0 else '#ffffff')
        cr=u*.55
        for i,(tm,n,dr,x,z) in enumerate([('RBR',3,'VER',7.6,-1.6),('FER',44,'HAM',.2,-1.6),('FER',16,'LEC',-7.4,-1.6),('MER',12,'ANT',14.8,-1.6)]):car(r,T(x+cr,.012*math.sin(t*30+i),z),tm,n,dist=cr,driver=dr,tyre='med',brake=.9)
        tortoise(r,T(-4.4+u*3.4,0,1.75)@S(1.5),t)
        a=ss(pr(t,134.6,2.5));r.cam((lerp(-3.2,3.4,a),lerp(.55,.95,a),lerp(5.6,6.6,a)),(lerp(-1.4,2.0,a),lerp(1.35,1.45,a),-1.2),46)
    def over(s,t,g,r):
        pass
@scene(137.1,140.12)
class PartyTrick:
    """the pit wall dresses up for its favourite party trick"""
    def world(s,t,r):
        jsky(r,(0,1,0),7);garage(r,lab=None);d=back(pr(t,138.75,.5),1.1);dy=lerp(6.6,3.05,d)
        # disco ball
        P_cyl(r,T(0,dy,-.9),.02,6,'#ffffff');r.draw(mesh('a1_disco',lambda b:[b.box(.17*max(.25,math.sin(PI*(i+.5)/8)),.15,.04,RY(j*2*PI/14)@RX(0)@T(0,.45*math.cos(PI*(i+.5)/8),.45*math.sin(PI*(i+.5)/8))@RX(-(PI/2-PI*(i+.5)/8)),['A','B','C'][(i+j)%3]) for i in range(8) for j in range(14)]),T(0,dy,-.9)@RY(t*1.6),'#ffffff','#7fe9ff','#ff8fd0')
        if d>.6:
            for i in range(9):a=t*.9+i*.7;x=-4+(i*1.13+t*.8)%8;P_cyl(r,T(x,1.0+1.6*abs(math.sin(i*1.7+t)),-4.08)@RX(PI/2),.16,.02,[YEL,'#7fe9ff','#ff8fd0'][i%3],flags=UNLIT)
        P_rbox(r,T(0,.45,.75),5.6,.9,.7,'#ffffff');P_box(r,T(0,.55,1.11),5.6,.2,.03,RED);pt=eio(pr(t,139.2,.22))
        P_cyl(r,T(0,.90,.72),.30,.06,INK);P_cyl(r,T(0,.96,.72),.24,lerp(.12,.05,pt*(1-pr(t,139.6,.2))),RED if t<139.42 else '#ff6a5a',flags=UNLIT if t>139.42 else 0);P_screen(r,T(1.95,.62,1.14),1.25,.30,sign('BOX BOTH','#ffffff',INK,512,128))
        for i in range(5):
            x=-2.1+i*1.05;b=.09*abs(math.sin(t*8+i*.8))*(t>138.7);hat=back(pr(t,137.85+i*.12,.28));bl=pr(t,138.82+i*.05,.16)*(.75+.25*math.sin(t*13+i));m=dict(STAFF,skin=i%5,hair=HAIRS[i%5],hairc=HC[i%6]) if i!=2 else dict(STRAT);md='grin' if t>137.8 else 'neutral'
            up_=t>138.75 and i!=2;o=fig(r,fc(x,-.05,b,.10*(2-i)*.6),mood=md,**m,hr=(0,0,.14*math.sin(t*8+i)*(t>138.7)),hands=((.22,1.62,-.40),(.22,1.62+.08*math.sin(t*9+i),.40)) if up_ else ((.3,1.05,-.22),(lerp(.3,.50,pt),lerp(1.25,1.10,pt)+.0,lerp(.2,.04,pt))) if i==2 else ((.42,1.02,-.15),(.42,1.02,.15)))
            H=o['head'];hat>0 and (P_cone(r,H@T(-.02,.19,0)@S(hat),.115,.30,[YEL,TEAL,PINK,'#7fe9ff',PURPLE][i]),P_sphere(r,H@T(-.02,.19+.30*hat,0),.035,'#ffffff'))
            if bl>.05 and i!=2:r.tube([xf(H,(.15,-.085,0)),xf(H,(.15+.16*bl,-.085,0)),xf(H,(.15+.34*bl,-.10,0))],[.012,.026,.03],[RED,YEL,TEAL,RED,PINK][i])
        confetti(r,t,138.85,(-2.6,1.2,1.4),(.35,1.3,-.1),40,5,4.5);confetti(r,t,138.95,(2.6,1.2,1.4),(-.35,1.3,-.1),40,6,4.5)
        a=ss(pr(t,137.0,1.6));b=eio(pr(t,139.05,.45));r.cam((lerp(-2.1,.0,a),lerp(1.5,1.9,a)+.55*b,lerp(3.6,5.3,a)-2.3*b),(lerp(-.8,0,a),lerp(1.30,1.46,a)-.16*b,0),lerp(42,40,b))
    def over(s,t,g,r):
        z=1-ei(pr(t,139.95,.15));g.slab('PARTY',330,790,132,YEL,back(pr(t,139.05,.2))*z,-7);g.slab('TRICK!',1575,790,132,YEL,back(pr(t,139.40,.2))*z,6)
def umbrella(r,M,c=YEL):r.draw(mesh('a1_umb',lambda b:(b.lathe([(.75,.62),(.62,.80),(.35,.95),(0,1.02)],16,'A'),b.lathe([(0,.97),(.33,.90),(.60,.76),(.75,.62)][::-1],16,'B',0,S(1,1,1)),b.cyl(.018,1.25,T(0,.38,0),INK,0,8),b.tube([(0,-.22,0),(.03,-.30,0),(.10,-.30,0),(.12,-.22,0)],.022,'C'))),M,c,dark(c,.2),'#8a4f2a')
def sandwich(r,M):
    def f(b):
        tri=[(-.32,-.2),(.32,-.2),(0,.3)]
        for z,h,c,k in((0,.07,'#f3cf8e',1),(.07,.03,'#5cc75a',1.08),(.10,.035,'#ff5a4a',1.0),(.135,.025,'#ffd21a',1.05),(.16,.07,'#f3cf8e',1)):b.extrude([(x*k,y*k) for x,y in tri],h,T(0,0,z-.11),c)
    r.draw(mesh('a1_sand',f),M)
def fish(r,M,c='#7fb8ff'):
    def f(b):b.sphere(.3,S(1.5,.62,.36),'A',0,16,10);b.extrude([(-.40,0),(-.72,.22),(-.66,0),(-.72,-.22)][::-1],.05,T(0,0,-.025),'B');b.extrude([(-.05,.15),(.15,.16),(-.12,.30)],.04,T(0,0,-.02),'B');[b.sphere(.05,T(.28,.05,q*.085),'#ffffff',0,8,6) for q in(-1,1)];[b.sphere(.026,T(.29,.05,q*.128),INK,0,8,6) for q in(-1,1)]
    r.draw(mesh('a1_fish',f),M,c,dark(c,.3))
def rduck(r,M):
    def f(b):b.sphere(.24,T(0,.2,0)@S(1.25,.8,1),'A',0,14,10);b.sphere(.16,T(.18,.47,0),'A',0,12,9);b.box(.13,.05,.12,T(.36,.45,0),ORANGE,0,.015);[b.sphere(.028,T(.30,.52,q),INK,0,8,6) for q in(-.09,.09)];b.sphere(.1,T(-.30,.30,0)@S(1,1,.8),'A',0,8,6)
    r.draw(mesh('a1_rduck',f),M,YEL)
@scene(140.12,144.6)
class Stack:
    """double stacking, literally"""
    def world(s,t,r):
        jsky(r,(0,1,0),8);garage(r,lab='BOX BOX')
        P_box(r,T(0,.004,.6),7,.006,3.2,'#ffc21a',flags=MATTEI|NOINKI,id=250);P_box(r,T(0,.008,.6),6.7,.006,2.9,'#3a2f8a',flags=MATTEI|NOINKI,id=250)
        x1=lerp(-26,0,eo(pr(t,140.0,.62)));land=t-141.18;sqz=.10*math.exp(-land*7)*math.cos(land*26) if land>0 else 0;car(r,T(x1,0,.6)@S(1,1-abs(sqz)*.8,1),'FER',44,dist=x1,driver='HAM',tyre='none',brake=1)
        k=pr(t,140.32,.86);x2=lerp(-17,.12,k);y2=1.24*pr(k,.55,.3)+2.6*math.sin(PI*cl((k-.45)/.55))*(k>.45) if k<1 else 1.24+abs(math.sin(land*9))*.35*math.exp(-land*4.5);k>0 and car(r,T(x2,y2,.6)@RY(.05*min(1,max(0,land)*4))@RZ(.35*math.sin(PI*k*1.0)*(k<1)*(k>.45)+.05*math.sin(land*14)*math.exp(-land*3)*(land>0)),'FER',16,dist=x2,driver='LEC',tyre='none',brake=1)
        if 0<land<.8:
            for i in range(14):a=i*PI/7;q=land/.8;P_smoke(r,(math.cos(a)*(2.2+q*2.6),.25+q*.5,.6+math.sin(a)*(1.1+q*1.6)),(.35+q*.4)*(1-q)*1.4+.01,'#ffd0ee',i)
        # crew runs in with everything except tyres
        S_=[(-2.35,2.75,141.55),(-.75,3.05,141.75),(.95,3.0,141.95),(2.55,2.75,142.15)]
        for i,(x,z,t0) in enumerate(S_):
            k=eo(pr(t,t0,.5));dd,w=walk((t-t0),7);frm=(x+(6 if x>0 else -6),z+2.4);px,pz=lerp(frm[0],x,k),lerp(frm[1],z,k);run=k<.97;tn=eio(pr(t,143.0+i*.06,.3));yaw=lerp(PI/2,FC,tn) if not run else (0 if x<0 else PI);bnc=abs(math.sin(t*10+i))*.04*(1-tn)
            hh=[(.18,1.62,-.42),(.06,1.76,-.27),(.06,1.76,-.27),(.06,1.74,-.28)][i];kw=w if run else {};kw=dict(kw);kw['hands']=(hh,(hh[0],hh[1],-hh[2]) if i else (.18,1.40,-.36))
            o=st(r,T(px,bnc,pz)@RY(yaw),i,'grin' if t<143.05 else 'shock',legs='#e8252b',headset=INK,**kw,hr=(cl((lerp(-6.2,6.2,(t-143.3)/1.15)-x)*.3,-.75,.75)*pr(t,143.35,.12)*(1-pr(t,144.4,.2)),-.0,0));m=(o['handL'][:3,3]+o['handR'][:3,3])/2;H=T(*m)@RY(yaw)
            if i==3:s.hd=o['head'][:3,3]
            if i==0:umbrella(r,T(*o['handL'][:3,3])@RY(yaw)@T(0,.05,0)@RZ(-.12))
            elif i==1:sandwich(r,T(m[0],m[1]+.33,m[2])@RY(.2*math.sin(t*3))@S(1.35))
            elif i==2:fish(r,T(m[0],m[1]+.30,m[2])@RZ(.25*math.sin(t*22)*(t>142))@S(1.25))
            else:rduck(r,T(m[0],m[1]+.14,m[2])@RY(-.7))
        if t>143.3:q=(t-143.3)/1.15;tx=lerp(-6.2,6.2,q);r.draw(WF(),T(tx,.37+1.0*abs(math.sin(q*3.4*PI)),4.05)@RZ(-tx/.36),'#ffffff','#30303a',YEL)
        c=spline(t,[(140.0,(-4.6,.9,7.4)),(141.1,(-1.6,1.1,7.8)),(142.0,(1.2,1.75,8.2)),(144.7,(.25,1.7,7.2))]);r.cam(c,spline(t,[(140,(-1.5,1.3,.6)),(141.1,(0,1.6,.6)),(144.7,(.1,1.62,.8))]),40)
    def over(s,t,g,r):
        if 141.18<t<141.62:
            with g.at(1500,240,back(pr(t,141.18,.12)),8):g.star(0,0,170,300,12,YEL,ink=10,jag=.2,seed=4);g.text('STACK',0,42,120,RED,'bang','c')
        if t>143.05:p=r.project(s.hd);g.bubble('Tyres?',p[0]-330,p[1]+70,92,back(pr(t,143.05,.2)),(205,-62))
def pitwall(r,lit=True):
    P_rbox(r,T(0,.42,.80),4.6,.84,.9,'#ffffff');P_box(r,T(0,.50,1.26),4.6,.2,.03,RED)
@scene(144.6,148.45)
class Button:
    """slow-motion finger versus the RADIO button; the helmet arrives behind"""
    def world(s,t,r):
        jsky(r,(0,1,0),6);garage(r,lab='FERRARI PIT WALL');pitwall(r)
        P_screen(r,T(-.74,1.02,.92)@RY(.18)@RX(-.12),.86,.27,sign('RADIO','#ffffff',INK,512,160),frame=YEL);[P_cup(r,T(x,.84,.9)@S(1.4),c,False) for x,c in((.95,YEL),(1.35,'#ffffff'))]
        bx=(-.02,.84,1.02);pu=.5+.5*math.sin(t*9);P_cyl(r,T(*bx),.24,.05,INK);P_cyl(r,T(bx[0],.89,bx[2]),.185,.09,mixc('#e01520','#ff4a3a',pu),flags=UNLIT)
        k=keys(t,[(144.6,0),(145.7,.42),(146.5,.72),(147.4,.86),(148.4,.90)]);F=(lerp(.35,.98,k),lerp(1.55,1.14,k),lerp(.34,.05,k));late=t>147.75
        o=fig(r,fc(0,.02),mood='grin' if t<147.75 else 'sweat',headset=INK,**STRAT,hands=((.45,1.0,-.30),F),lean=(.30*k,0,0),hr=(0,-.28*k+.15*late,0));h=o['handR'];r.tube([h[:3,3],h[:3,3]+np.array([.0,-.045,.075])],[.026,.022],SKIN[3])
        wk=cl(t-146.72,0,1.33);d,w=walk(wk,3.05,.85);X=-4.6+d
        if t<146.7:pass
        elif t<148.2:rob(r,T(X,0,-1.15),**(w if wk<1.32 else {}))
        else:rob(r,T(X,0,-1.15)@RY(FC*eio(pr(t,148.2,.25))))
        for i in range(6):
            x=[-3.3,-2.3,-1.5,1.4,2.3,3.2][i];sc=(X>x-.5) if t>147.0 else False;st(r,T(x,0,-2.35)@RY(FC),i,'shock' if sc else 'worried',headset=INK if i%2 else False,hr=(cl((X-x)*.25,-.9,.9)*(1 if t>147 else 0),0,0))
        a=ss(pr(t,144.6,2.4));b=ss(pr(t,146.7,1.2));r.cam((lerp(.75,-.10,a),lerp(1.12,1.28,a)+.32*b,lerp(2.75,3.0,a)+.75*b),(0,lerp(1.05,1.18,a)+.17*b,.4),lerp(40,42,b))
    def over(s,t,g,r):
        pass
@scene(148.45,151.0)
class Crown:
    """he lifts the headset off like a crown"""
    def __init__(s):s.ray=mesh('a1_rays',lambda b:[b.tris([(0,0,0),(9*math.cos(a-.10),9*math.sin(a-.10),0),(9*math.cos(a+.10),9*math.sin(a+.10),0)],[(0,1,2)],'A',NOINK) for a in np.arange(16)*PI/8])
    def world(s,t,r):
        r.skyc('#ff3f7a','#ff8fb0','#ff3f7a');r.light(sun=(-.25,.9,.5),sunc=(1.08,1.02,.95),shade=(.56,.40,.80),rim=.22,rimc=(.75,.6,1),center=(0,1.3,0),radius=4);P_box(r,T(0,2,-4),30,14,.1,'#ff3f7a',flags=MATTEI);r.draw(s.ray,T(0,1.75,-3.8)@RZ(t*.22),'#ffc21a',flags=MATTEI|NOSHADOW|NOINKI)
        P_box(r,T(0,-.05,0),14,.1,7.8,'#5a2bc0',flags=MATTEI);pitwall(r)
        up_=ss(pr(t,148.9,1.7));gr=eio(pr(t,148.45,.3));o=fig(r,T(0,-.42,.12)@RY(FC),mood='worried' if t<149.6 else 'sad',headset=False,**STRAT,hip=(0,.62,0),hands=((.45,1.12,-.2),(.45,1.12,.2)),hr=(0,.05+.16*up_,0));H=o['head']
        L=H.copy();L[1,3]+=up_*.74;L=L@RY(0);r.draw(hs_mesh(),L,RED);R0=T(0,0,-.62)@RY(FC);inv=np.linalg.inv(R0);hl=[(inv@L@np.array([-.0,.0,q*.235,1]))[:3] for q in(-1,1)]
        rob(r,R0,hands=tuple((lerp(.12,p[0]-.02,gr),lerp(.8,p[1],gr),lerp(sg*.38,p[2],gr)) for p,sg in zip(hl,(-1,1))),elbow=((-.1,-.4,-1.2),(-.1,-.4,1.2)))
        if up_>.15:
            for i in range(7):a=t*1.4+i*.9;P_box(r,T(math.cos(a)*.52,L[1,3]+.12+.08*math.sin(t*3+i),.1+math.sin(a)*.3)@RZ(PI/4)@S(.6+.4*math.sin(t*7+i*2)),.07,.07,.02,'#fff6c0',flags=UNLIT|NOSHADOW)
        a=ss(pr(t,148.4,2.6));r.cam((lerp(.55,-.2,a),lerp(1.45,1.60,a),lerp(2.5,2.3,a)),(0,lerp(1.38,1.52,a),-.1),40)
    def over(s,t,g,r):pass
FIRE=['FIRED','LICENZIATO','VIRÉ','GEFEUERT','DESPEDIDO','DEMITIDO','ONTSLAGEN','ZWOLNIONY','KOVULDU','FIRED','SPARKAD','FYRET']
@scene(151.0,155.4)
class Fired:
    """live international television, then a trapdoor"""
    def __init__(s):
        def face(i,mood):
            def f(g):
                c=['#7fd3ff','#ffc21a','#ff8fb0','#8ff0d0'][i%4];g.fill(c);g.poly([(150,256),(160,214),(256,196),(352,214),(362,256)],RED,ink=8);g.circle(256,128,74,'#ffd9bd',1,8);g.poly(g.smooth([(180,120),(186,70),(256,44),(326,70),(332,120),(290,86),(230,92)],True),'#ff9a3c',ink=6)
                for x in(230,282):g.circle(x,126,13 if mood else 8,'#ffffff' if mood else INK,1,5 if mood else 0);mood and g.circle(x,126,5,INK)
                (g.circle(256,168,14,'#7a1f2b',1,5) if mood else g.stroke([(234,164),(256,174),(280,164)],INK,7));g.rect(14,14,104,44,RED,1,8);g.text('LIVE',66,48,34,'#ffffff','bar9','c')
            return f
        s.a=[tex(f'a1_tv{i}',512,256,face(i,0)) for i in range(4)];s.b=[tex(f'a1_tvb{i}',512,256,face(i,1)) for i in range(4)];s.f=[sign(q,'#ffffff' if i%3 else INK,[YEL,RED,'#2f5bff','#12a89a'][i%4] if i%3 else YEL,512,256) for i,q in enumerate(FIRE)]
    def world(s,t,r):
        jsky(r,(0,1,0),7);P_box(r,T(0,-.05-.0,-1.9),30,.1,2.6,'#4a35b0',flags=MATTEI);P_box(r,T(-8.6,-.05,.9),15,.1,3.0,'#4a35b0',flags=MATTEI);P_box(r,T(8.6-.0,-.05,.9),14.2,.1,3.0,'#4a35b0',flags=MATTEI);P_box(r,T(0,-.05,5.2),30,.1,5.6,'#4a35b0',flags=MATTEI);P_box(r,T(0,3,-3.3),30,8,.2,'#3a1ab0')
        # pit under the trapdoor: x -1.1..1.5  z -.6..2.4
        P_box(r,T(.2,-3,-.62),2.7,6,.06,'#1a1466');P_box(r,T(-1.12,-3,.9),.06,6,3,'#2a1f8a');P_box(r,T(1.52,-3,.9),.06,6,3,'#2a1f8a');[P_box(r,T(.2,-.09,z),2.6,.18,.05,YEL) for z in(-.6,2.4)]
        op=back(pr(t,154.05,.22),1.2)*1.45
        for sg in(-1,1):P_box(r,T(.2+sg*1.3,-.04,.9)@RZ(sg*op)@T(-sg*.65,0,0),1.29,.08,2.95,'#ff7a1a' if sg>0 else '#ffc21a',flags=0)
        on=t>151.56;n=0
        for j in range(3):
            for i in range(4):
                k=j*4+i;fl=on and t>151.56+rnd(k,4)*.18;later=t>152.38 and t>152.38+rnd(k,6)*.55;tx_=s.f[0] if (fl and not later and k%2==0) else s.f[k] if later and int(t*1.6+k*.37)%3 else (s.b if fl else s.a)[k%4];P_screen(r,T(-3.45+i*2.3,1.0+j*1.38,-3.05),2.12,1.2,tx_,frame='#ffffff')
        u=t-154.18;y=-max(0,u)**2*6.2 if u>0 else 0;hov=u>0 and u<.12
        sx=.2;m='worried' if t<151.6 else 'shock' if t<154.1 else 'scream';o=fig(r,T(sx,y if not hov else 0,.95)@RY(FC),mood=m,headset=False,**STRAT,hands=((.30,1.02,-.05),(.30,1.0,.07)) if u<0 else ((.1,1.75,-.42),(.1,1.75,.42)),feet=((0,0,-.11),(0,0,.11)) if u<0 else ((.2*math.sin(t*24),0,-.12),(-.2*math.sin(t*24),0,.12)))
        pk=eio(pr(t,151.35,.2))*(1-eio(pr(t,152.3,.4)));lv=0;ro=rob(r,T(-1.95,0,1.05)@RY(FC+.18),hands=((lerp(.08,.42,pk),lerp(.72,1.34,pk),lerp(-.34,-.52,pk)),(.34,1.08,.30)));h=ro['handR'][:3,3];r.draw(hs_mesh(),T(h[0]-.02,h[1]-.20,h[2]+.08)@RY(FC+.3)@S(1.25),RED)
        # camera drone / tv camera in the foreground
        P_rbox(r,T(2.45,1.42,2.6)@RY(PI-.95),.8,.42,.36,INK,.05);P_cyl(r,T(2.45,1.42,2.6)@RY(PI-.95)@T(.4,0,0)@RZ(-PI/2),.15,.22,'#4a4c5e');P_cyl(r,T(2.45,0,2.6),.05,1.25,INK);P_sphere(r,T(2.45,1.68,2.6),.05,RED,flags=UNLIT if int(t*3)%2 else 0)
        a=ss(pr(t,151,3));b=eio(pr(t,154.0,.35));r.cam((lerp(.8,-.35,a),lerp(1.55,1.75,a)+.9*b,lerp(5.4,6.1,a)-.2*b),(lerp(.1,-.25,a),lerp(1.55,1.6,a)-.55*b,0),42)
    def over(s,t,g,r):
        with g.at(0,-52):s.low(t,g)
    def low(s,t,g):
        if t<152.95:g.lower(t,151.12,156,'HEAD STRATEGIST','THIS GUY · FERRARI PIT WALL')
        elif t<154.75:
            k=pr(t,152.95,.3);q=abs(1-2*k);d=ei(pr(t,154.45,.3))*330
            with g.at(960,901+d,1,-10*pr(t,154.4,.2),sy=max(.03,q)):
                with g.at(-960,-901):g.lower(200,100,300,'HEAD STRATEGIST' if k<.5 else 'MEMBER OF THE PUBLIC','THIS GUY · FERRARI PIT WALL' if k<.5 else 'THIS GUY · JUST SOME GUY',c=RED if k<.5 else '#2f5bff')

# ============================================================ 155.4  errors drop to zero
@scene(155.4,158.75)
class Zero:
    """the strategy-error line dives off the chart, through the floor and lands next to the fired strategist"""
    def __init__(s):
        s.P=[(-3.6,1.15),(-3.0,1.75),(-2.4,1.40),(-1.8,2.05),(-1.2,1.70),(-.6,2.35),(0,1.95),(.8,2.55)]
        s.ax=tex('a1_err',1024,512,lambda g:([g.line(40,80+i*88,1000,80+i*88,'#ffd9b0',5) for i in range(5)],g.text('STRATEGY ERRORS',512,58,56,INK,al='c')),'#fff4df')
    def world(s,t,r):
        r.skyc('#ffc21a','#ffe58a');day(r,(0,1,0) if t<157.65 else (1,-4,0),8,sun=(-.35,.8,.7) if t<157.65 else (.3,.75,.8),shade=(.62,.48,.72),shadow=1. if t<157.65 else 0.);P_box(r,T(0,3,-2.9),40,9,.2,'#ffc21a')
        hx=1.62;[P_box(r,T(x,-.1,.0),w,.2,6,'#ff9a3c',flags=MATTEI,id=240) for x,w in((hx-.55-10,20),(hx+.55+10,20))];[P_box(r,T(hx,-.1,z),1.1,.2,d,'#ff9a3c',flags=MATTEI,id=240) for z,d in((-1.9,2.2),(1.85,2.3))]
        P_box(r,T(0,-3.9,-1.6),40,7.4,.2,'#5a3fd0');P_box(r,T(0,-4.6,2),40,.1,8,'#4331a8',flags=MATTEI)
        hit=t>157.52
        if not hit:P_box(r,T(hx,-.1,-.05),1.1,.2,1.5,'#ff9a3c',flags=MATTEI,id=240)
        else:
            u=t-157.52
            for i in range(9):a=i*.7;P_box(r,T(hx+math.cos(a)*(.2+u*1.7),.1+u*3.6-u*u*6.5,math.sin(a)*(.2+u*1.2))@RZ(u*8+i)@RX(u*6),.32,.18,.26,'#ff9a3c')
        P_screen(r,T(-.6,2.25,-2.6),7.4,3.7,s.ax,frame=INK)
        N=s.P;k=eio(pr(t,155.2,1.45))*(len(N)-1);pts=[N[0]];i=int(k);f=k-i;pts=N[:i+1]
        if i<len(N)-1:a_,b_=N[i],N[i+1];q=(lerp(a_[0],b_[0],f),lerp(a_[1],b_[1],f));pts=pts+[q]
        cx,cy=pts[-1];z0=-2.42;fall=ei(pr(t,156.95,.58))
        if t>156.75:
            h=pr(t,156.75,.22);cx=lerp(.8,hx,ss(h));cy=2.55+.16*math.sin(PI*h);z0=lerp(-2.42,.0,ss(h))
            if fall>0:cy=lerp(2.55,.0,fall)
            if hit:cy=max(-4.33,-(t-157.52)*13.5) if t<157.84 else -4.33+abs(math.sin((t-157.84)*8))*.45*math.exp(-(t-157.84)*3.5)
        L=[(x,y,-2.42) for x,y in N[:i+1]]+([(cx,cy,-2.42)] if t<=156.75 else [])
        for a_,b_ in zip(L,L[1:]):r.tube([a_,b_],.065,RED,flags=NOSHADOW)
        if t>156.77:h=pr(t,156.75,.22);r.tube([(lerp(.8,hx,ss(h*q/6)),2.55+.16*math.sin(PI*h*q/6),lerp(-2.42,0,ss(h*q/6))) for q in range(7)],.065,RED,flags=NOSHADOW);cy<2.50 and h>=1 and r.tube([(hx,2.55,0),(hx,cy,0)],.065,RED,flags=NOSHADOW)
        P_sphere(r,T(cx,cy,z0+.02),.21,YEL,flags=NOSHADOW)
        fig(r,T(-1.7,0,.7)@RY(FC+PI/2+.55),mood='neutral' if t<156.9 else 'shock' if t<158.2 else 'happy',**dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',hair='long',hairc='#7a3b1e',skin=4),hr=(0,keys(t,[(155.4,.35),(156.9,.40),(157.5,-.35)]),0),hands=((.1,.72,-.34),(.25,1.30,.12) if t>156.9 else (.1,.72,.34)))
        st(r,T(3.35,0,-.3)@RY(PI-.45),3,'worried' if t<157.6 else 'grin',hr=(0,keys(t,[(155.4,.35),(156.9,.40),(157.5,-.35)]),0))
        # basement: the fired strategist, still seated with his cardboard box
        fig(r,T(-.15,-4.55,.1)@RY(FC+1.0),mood='sad' if t<157.86 else 'shock',**STRAT,**sit(.46),hands=((.42,.86,-.20),(.42,.86,.20)),hr=(0,-.05,0));P_rbox(r,T(-.15,-4.35,.0),.62,.40,.6,'#8a4f2a',.04);bb=T(-.15,-4.55,.1)@RY(FC+1.0);P_box(r,bb@T(.36,.88,0),.34,.24,.36,'#d9a066')
        if t>157.84:kk=back(pr(t,157.86,.25));r.draw(mesh('a1_zero',_zero),T(3.2,-3.55,-.6)@RY(-.25)@S(kk*1.15),YEL,'#c98a00')
        d=eio(pr(t,157.42,.5));r.cam((lerp(-.9,.35,ss(pr(t,155.4,2)))+.7*d,lerp(1.6,1.75,ss(pr(t,155.4,2)))-4.75*d,lerp(5.6,5.1,ss(pr(t,155.4,2)))-.5*d),(lerp(-.6,.45,ss(pr(t,155.4,2)))+.75*d,lerp(2.0,1.85,ss(pr(t,155.4,2)))-5.35*d,-.6*(1-d)),44)
    def over(s,t,g,r):pass
def _zero(b):
    n=36;o=[(math.cos(2*PI*i/n)*.62,math.sin(2*PI*i/n)*.85) for i in range(n)];h=[(math.cos(2*PI*i/n)*.27,math.sin(2*PI*i/n)*.48) for i in range(n)];b.extrude(o,.42,T(0,0,-.21),'A',0,[h],'B')
# ============================================================ 158.75  nobody breathes
@scene(158.75,161.1)
class Drill:
    """a trembling, perfectly symmetrical pit stop under his gaze"""
    def world(s,t,r):
        r.skyc('#ff3f6a','#ff8fa0');r.light(sun=(-.4,.85,.35),shade=(.52,.40,.76),center=(0,0,0),radius=7);P_box(r,T(0,-.05,0),60,.1,60,'#ff4a66',flags=MATTEI,id=250);P_box(r,T(0,.004,0),8.4,.006,6.4,'#ffffff',flags=MATTEI,id=250);P_box(r,T(0,.008,0),8.1,.006,6.1,'#ff6a80',flags=MATTEI,id=250)
        out=ss(pr(t,159.45,.3))*(1-ss(pr(t,159.85,.24)));new=t>159.8;lf=.16*ss(pr(t,159.2,.2))*(1-ss(pr(t,160.1,.15)));car(r,T(0,0,0),'FER',16,driver='LEC',tyre='soft' if new else 'hard',lift=lf,wheels=(0,0,0,0))
        tr=lambda i:noise(t*26,i)*.016
        for k,(x,z,w) in enumerate([(1.8,.80,.34),(1.8,-.80,.34),(-1.8,.76,.42),(-1.8,-.76,.42)]):
            sg=1 if z>0 else -1;Z=z+sg*out*.62;r.draw(WF() if k<2 else WR(),T(x,.43+lf*(1-out),Z),'#ffffff',YEL,TYRE['soft' if new else 'hard'])
            for j,dx in enumerate((-.62,.62)):
                zz=sg*(2.05+.10*out);yaw=PI/2 if sg>0 else -PI/2;st(r,T(x+dx+tr(k*3+j),0,zz)@RY(yaw),k+j,'sweat',legs=RED,hip=(0,.60,0),lean=(.35,0,0),feet=((.12,0,-.14),(-.16,0,.14)),hands=((.52+tr(k),.62+tr(k+9),-.10),(.52+tr(k+4),.62,.10)),hr=(-(1 if (dx>0)==(sg>0) else -1)*.45*(t<159.4 or t>160.2),0,tr(k)*4),headset=INK if j else False)
        for sg in(-1,1):
            X=sg*3.95;st(r,T(X+tr(20),0,0)@RY(PI if sg>0 else 0),2+sg,'sweat',legs=RED,hands=((.44,.55,-.05),(.44,.55,.05)),lean=(.38,0,0),hip=(0,.66,0));r.tube([(X-sg*.50,.50,0),(X-sg*.92,.12+lf,0)],.045,INK)
        rob(r,T(4.9,0,3.35)@RY(PI-.62),hands=((.30,1.12,-.20),(.06,.72,.34)));
        a=ss(pr(t,158.7,2.5));an=lerp(-.25,1.02,a);R_=lerp(1.6,6.5,a);r.cam((math.sin(an)*R_+1.3*a,lerp(9.6,2.45,a),math.cos(an)*R_+2.0*a),(lerp(0,2.2,a),lerp(.2,1.0,a),lerp(0,1.0,a)),lerp(46,40,a),roll=lerp(-.35,0,a))
    def over(s,t,g,r):
        z=1-ei(pr(t,160.02,.16));g.slab('NOBODY',1625,712,92,'#ffffff',back(pr(t,158.90,.2))*z,-4);g.slab('BREATHE',1622,810,92,YEL,back(pr(t,159.16,.2))*z,-4)
# ============================================================ 161.1  the beef
def steak(r,M):
    def f(b):
        o=[(-.95,.05),(-.85,.42),(-.45,.55),(0,.42),(.45,.50),(.88,.36),(.95,-.05),(.75,-.42),(.3,-.38),(-.1,-.48),(-.6,-.42)][::-1];b.extrude(o,.24,T(0,0,-.12),'#ffe9d2');b.extrude([(x*.86,y*.80) for x,y in o],.28,T(0,0,-.14),'#d8343c')
        for z in(-.155,.145):b.extrude([(-.10,.34),(.10,.34),(.07,.08),(.30,.02),(.30,-.10),(-.30,-.10),(-.30,.02),(-.07,.08)][::-1],.012,T(0,.0,z),'#fff8ea')
    r.draw(mesh('a1_steak',f),M)
RACE=lambda **k:dict(dict(outfit='race',c1=RED,c2='#fff4df',legs=RED,glove=INK),**k)
@scene(161.1,164.0)
class Beef:
    """their beef is an actual steak; the helmet rises between them and it is suddenly over"""
    def world(s,t,r):
        r.skyc('#ff8a1a','#ffd35c');day(r,(0,1,0),6,sun=(-.4,.75,.75),shade=(.62,.44,.62));P_box(r,T(0,-.05,0),60,.1,40,'#ff9a2a',flags=MATTEI);P_box(r,T(0,3,-6),40,8,.2,'#ff7a1a')
        for i in range(9):P_box(r,T(-8+i*2,3,-5.85),.95,8,.05,'#ff9130',flags=MATTEI|NOINKI)
        st_=pr(t,162.72,.18);tug=math.sin((t-161)*8)*.22*(1-st_)+.04*math.sin(t*31)*(1-st_);ri=ss(pr(t,162.35,.42))
        rob(r,T(0,-1.98+1.98*ri,-1.0)@RY(FC));P_box(r,T(0,-.02,-1.0),1.0,.05,.9,'#c9480a',flags=MATTEI) if ri<1 else None
        fl=max(0,t-162.80);sy=1.02-4.9*fl*fl;sy=max(sy,.16);steak(r,T(tug,sy,.25+.38*eo(fl*3.2))@RX(min(1.45,fl*7))@RZ(.05*math.sin(t*9)*(1-st_)))
        for sg,hd in((-1,'HAM'),(1,'LEC')):
            M=T(sg*lerp(1.40,1.5,st_)+tug*.6,0,.25)@RY(0 if sg<0 else PI);sh=eio(pr(t,163.2,.3));gx=.80
            if st_<1:hands=((lerp(.88-tug*sg*-.4,.1,st_),lerp(1.08,.72,st_),lerp(-.12,-.34,st_)),(lerp(.88-tug*sg*-.4,.1,st_),lerp(1.02,.72,st_),lerp(.12,.34,st_)));lean=(-.42*(1-st_),0,0);feet=((lerp(.35,0,st_),0,-.14),(lerp(-.05,0,st_),0,.14))
            else:hands=((lerp(.1,.40,sh),lerp(.72,1.22,sh),lerp(-.34,-.05,sh)),(lerp(.1,.40,sh),lerp(.72,1.22,sh),lerp(.34,.05,sh)));lean=(.10*math.sin(PI*pr(t,163.5,.5)),0,0);feet=None
            fig(r,M,head=hd,**RACE(),hands=hands,lean=lean,feet=feet,hr=((1 if sg<0 else -1)*(-.55)*st_*(1-sh)*-1,.0,0))
        if t<162.7:sparks(r,t,(tug,1.1,.5),10,'#ffffff',3,.9,3,.05)
        a=ss(pr(t,161,1.8));b=eio(pr(t,162.35,.6));r.cam((lerp(-1.4,.1,a),lerp(1.0,1.35,a),lerp(4.3,4.6,a)-.35*b),(0,1.20+.05*b,-.1),40)
    def over(s,t,g,r):
        if 161.4<t<162.72:g.slab('THE BEEF',960,170,140,YEL,back(pr(t,161.4,.2)),-4)
trans(164.0,'slide',.3,dir='u')
# ============================================================ 164  door A or door B
def rope(r,a,b,rad=.03,c='#e8c98a'):r.tube([a,b],rad,c)
@scene(164.0,172.05)
class Doors:
    """game-show doors: candlelight on the left, an alley on the right, the same helmet between them"""
    def __init__(s):
        s.a=sign('CHARM','#ffffff','#ff3f7a',512,128);s.b=sign('INTERROGATE','#7fe9ff','#24206a',512,128);s.q=[tex(f'a1_q{i}',256,256,lambda g:g.text('?',128,205,230,'#ffffff',al='c'),c) for i,c in enumerate(('#ff5d8f','#3b36b0'))]
        s.rose=mesh('a1_rose',lambda b:(b.tube([(0,0,0),(.02,.2,0),(0,.42,0)],.012,'B',seg=6),[b.sphere(.055-.008*k,T(.02*math.cos(k*2.4),.44+.022*k,.02*math.sin(k*2.4))@S(1,.8,1),'A',0,10,7) for k in range(3)]))
    def world(s,t,r):
        oL=eio(pr(t,166.35,.45));oR=eio(pr(t,168.2,.45));r.skyc('#7c4dff','#b79bff');lk=eio(pr(t,167.9,.6));r.light(sun=(lerp(-.45,.35,lk),.7,.8),sunc=(1.05,1.0,1.0),shade=(.60,.44,.78),rim=.4,rimc=(1,.7,.5),center=(0,1.2,-.5),radius=7);P_box(r,T(0,-.05,2),40,.1,16,'#7c4dff',flags=MATTEI)
        # frame
        P_box(r,T(0,4.05,-.05),11.2,.9,.5,YEL);[P_box(r,T(x,1.79,-.05),w,3.58,.46,YEL) for x,w in((-5.35,.5),(0,1.1),(5.35,.5))];P_box(r,T(0,3.0,-4.6),40,8,.2,'#6a3fe0')
        for i in range(26):x=-5.4+i*.432;P_sphere(r,T(x,4.42,.24),.075,'#fff6c0' if (int(t*6)+i)%2 else '#c98a00',flags=UNLIT if (int(t*6)+i)%2 else 0)
        P_screen(r,T(-2.85,4.02,.26),2.6,.58,s.a,frame='#ffffff');P_screen(r,T(2.85,4.02,.26),2.9,.58,s.b,frame='#ffffff')
        for sg,o,i in((-1,oL,0),(1,oR,1)):
            X=sg*2.85
            if o<.999:dh=max(.02,min(3.6,4.35-o*3.55));P_box(r,T(X,o*3.55+dh/2,-.38),4.55,dh,.08,['#ff5d8f','#3b36b0'][i]);o<.44 and decal(r,T(X,1.9+o*3.55,-.33),1.9,1.9,s.q[i])
        # left: candlelit dinner
        if oL>0:
            P_box(r,T(-2.85,1.85,-3.4),4.9,3.8,.1,'#ff9aa8',id=241);P_box(r,T(-2.85,-.0,-1.9),4.9,.06,3.1,'#c22a52',flags=MATTEI);P_box(r,T(-5.3,1.85,-1.9),.1,3.8,3.1,'#ff8a9c');P_box(r,T(-.45,1.85,-1.9),.1,3.8,3.1,'#ff8a9c')
            P_box(r,T(-2.85,2.35,-3.32),2.0,1.5,.05,'#ffffff');P_box(r,T(-2.85,2.35,-3.29),1.8,1.3,.05,'#ff7a5c',flags=0);P_cyl(r,T(-2.85,2.05,-3.27)@RX(PI/2),.42,.03,'#ffe07a')
            P_cyl(r,T(-2.85,.03,-1.75),.09,.74,'#ffffff');P_cyl(r,T(-2.85,.75,-1.75),.62,.05,'#ffffff');P_cyl(r,T(-2.85,.30,-1.75),.60,.46,'#ffe9ef')
            for x in(-3.1,-2.6):P_cyl(r,T(x,.80,-1.7),.03,.30,'#fff4df');fk=1+.2*math.sin(t*17+x*9);r.draw(mesh('a1_flame',lambda b:b.lathe([(0,0),(.035,.04),(.028,.09),(0,.16)],10,'A',EMIS)),T(x,1.11,-1.7)@S(1,fk,1),ORANGE)
            P_cyl(r,T(-2.85,.80,-1.8),.07,.17,'#7fd3ff');[r.draw(s.rose,T(-2.85+.03*(k-1),.94,-1.8)@RZ((k-1)*-.4),RED,GREEN) for k in range(3)]
            for sg,hd in((-1,'HAM'),(1,'LEC')):
                R0=T(-2.85+sg*1.18,0,-1.75)@RY(0 if sg<0 else PI);P_chair(r,R0@T(-.02,0,0),RED);u=pr(t,166.9,.4);fig(r,R0,head=hd,**RACE(),**sit(.46),hands=((.40,.92,-.18),(.42,1.02+.16*u,.14)),hr=(sg*.12*math.sin(t*1.5),.05,0));r.draw(s.rose,R0@T(.47,.88+.16*u,.16),PINK,GREEN)
            for i in range(14):u=(t*.28+rnd(i))%1;P_box(r,T(-4.9+rnd(i,2)*4.1+math.sin(t+i)*.15,3.6-3.55*u,-1.0-rnd(i,3)*1.7)@RZ(t*2+i)@RX(t+i),.09,.012,.07,'#ff2f5f' if i%2 else '#ffd0da')
        # right: the alley
        if oR>0:
            P_box(r,T(2.85,1.85,-3.4),4.9,3.8,.1,'#3b36b0',id=241);P_box(r,T(2.85,0,-1.9),4.9,.06,3.1,'#2a6fb0',flags=MATTEI);P_box(r,T(5.3,1.85,-1.9),.1,3.8,3.1,'#2f2a96');P_box(r,T(.45,1.85,-1.9),.1,3.8,3.1,'#2f2a96')
            for j in range(8):
                for i in range(7):
                    if rnd(i,j)>.45:P_box(r,T(.85+i*.66+(j%2)*.3,.3+j*.44,-3.33),.56,.34,.03,'#4a44c8',flags=NOSHADOW)
            P_rbox(r,T(1.35,.55,-2.75),1.1,1.05,.9,'#12a88a',.05);P_box(r,T(1.35,1.12,-2.72)@RX(.12),1.2,.09,1.0,'#0d7f68');P_cyl(r,T(4.9,.02,-2.6),.05,2.7,INK);P_sphere(r,T(4.72,2.75,-2.5),.17,'#fff0a0',flags=UNLIT);P_box(r,T(3.0,3.3,-1.55),4.5,.09,.09,INK)
            for sg,hd in((-1,'HAM'),(1,'LEC')):
                X=2.95+sg*.82;sw=.16*math.sin(t*2.1+sg);D=back(pr(t,168.35+.12*(sg>0),.5),1.0);P=T(X,3.3,-1.55)@RZ(sw)@T(0,-1.02-(1-D)*-2.6,0);M=P@RZ(PI)@RY(FC+.5*math.sin(t*1.1+sg))
                fig(r,M,head=hd,**RACE(),hands=((.10+.1*math.sin(t*7+sg),1.70,-.42),(.10,1.70+.05*math.sin(t*8),.42)));tp=xf(M,(0,.05,0));rope(r,(X,3.3,-1.55),tp);rope(r,xf(M,(.02,.13,-.17)),xf(M,(.02,.13,.17)),.05)
            for i in range(5):
                u=(t*.9+i*.2)%1
                if t>169.0:P_cyl(r,T(2.1+i*.42,1.3-1.25*u*u,-1.45)@RX(t*6+i),.05,.015,YEL)
        # Robert, between the two, front; head goes left, then right
        yw=keys(t,[(166.5,0),(167.0,-.75),(167.75,-.75),(168.25,0),(168.7,.75),(171.0,.75),(171.35,0)]);rob(r,T(0,0,1.55)@RY(FC),hr=(yw,0,0))
        c=spline(t,[(163.9,(0,1.62,4.1)),(165.1,(0,1.62,4.0)),(165.9,(0,1.8,8.4)),(166.5,(-.35,1.8,8.0)),(167.2,(-1.95,1.75,6.7)),(168.0,(-1.2,1.75,7.0)),(168.8,(1.75,1.75,6.6)),(170.5,(2.1,1.70,6.2)),(171.3,(0,1.8,8.2)),(172.3,(0,1.75,7.6))]);g_=spline(t,[(163.9,(0,1.58,0)),(165.1,(0,1.58,0)),(165.9,(0,2.42,0)),(166.5,(-.35,2.42,0)),(167.2,(-2.15,2.36,-1)),(168.0,(-1.0,2.38,-.5)),(168.8,(2.0,2.36,-1)),(170.5,(2.2,2.34,-1)),(171.3,(0,2.42,0)),(172.3,(0,2.38,0))]);r.cam(c,g_,41)
    def over(s,t,g,r):pass
# ============================================================ 172.05  Melbourne
def sea_sky(r,c,rad=10,**k):r.skyc('#1fb7ff','#d8fff2',sun=False);r.light(sun=(-.45,.75,.5),shade=(.50,.58,.82),center=c,radius=rad,**k);r.fog('#d8fff2',330,.8)
def flower(r,M,c,k,i=0):
    if k<=.01:return
    r.draw(mesh('a1_flower',lambda b:(b.tube([(0,0,0),(.03,.35,0),(0,.68,0)],.03,'B',seg=6),[b.sphere(.17,T(.20*math.cos(a),.70,.20*math.sin(a))@S(1,.35,1),'A',0,10,6) for a in np.arange(6)*PI/3],b.sphere(.12,T(0,.73,0)@S(1,.7,1),'C',0,10,6))),M@S(k),c,'#1f9a4d',YEL if c!=YEL else ORANGE)
trans(172.05,'slide',.34,dir='l')
@scene(172.05,177.35)
class Melbourne:
    """fear tactics: the same helmet is standing motionless at every corner; Leclerc never lifts. Flowers bloom behind him"""
    def __init__(s):s.f=tex('a1_chk',512,64,lambda g:[g.rect(i*32,j*32,32,32,'#ffffff' if (i+j)%2 else INK) for i in range(16) for j in range(2)])
    def world(s,t,r):
        V=30.;x=V*(t-172.05);sea_sky(r,(x+1,1,0),11);P_box(r,T(x+100,-.16,-60),900,.1,95,'#19c9c0',flags=MATTEI|NOINKI);P_box(r,T(x+100,-.10,60),900,.1,107,'#57d977',flags=MATTEI);P_box(r,T(x+100,-.10,-9.5),900,.12,9.5,'#57d977',flags=MATTEI);road(r,x,9,'#5b6b8a',('#12c6b4','#ffffff'))
        for i in range(-1,12):X=(int(x/16)+i-1)*16;P_tree(r,T(X,0,10.5+rnd(int(X))*3)@S(1.3),['#1fae68','#12998a'][int(X/16)%2])
        for i in range(9):X=int((x-40)/26)*26+i*26;P_block(r,T(X,-.2,-88-rnd(i)*14),12,18+rnd(int(X/26),2)*30,12,['#8fd8ff','#ffffff','#7fe9e0'][int(X/26)%3],'#2f8bff',seed=int(X))
        wx=V*(175.72-172.05)
        # the helmet at each marker
        for i,tt in enumerate((172.75,173.35,173.95,174.55,175.1)):
            X=V*(tt-172.05)+1.5
            if abs(X-x)<60:P_cyl(r,T(X,0,-6.3),.6,.30,YEL);rob(r,T(X,.30,-6.3)@RY(FC));P_box(r,T(X+1.45,.9,-6.3),.10,1.8,.10,'#ffffff');P_screen(r,T(X+1.45,1.9,-6.15),1.4,.75,sign(str([150,100,50,25,1][i]) if i<4 else 'WIN','#ffffff',RED,256,128),frame='#ffffff')
        for i in range(300):
            X=i*.62-6;Z=-6.1-(i%4)*1.05-rnd(i,2)*.5
            if -32<X-x<26:
                k=back(cl((x+1.0-X)/5));near=any(abs(X-(V*(tt-172.05)+1.5))<2.2 for tt in(172.75,173.35,173.95,174.55,175.1)) and i%4<2
                if not near:flower(r,T(X,-.03,Z)@RX(.55)@RY(i),[PINK,'#ffffff',YEL,'#ff7a5c','#b48cff'][i%5],k*(1.25+.8*rnd(i,3)+(i%4)*.22))
        for sg in(-1,1):P_box(r,T(wx+3,3,sg*5.9),.5,6,.5,'#ffffff')
        P_box(r,T(wx+3,6.1,0),.8,1.2,12.4,INK);P_board(r,T(wx+2.56,6.1,0)@RY(-PI/2),12.0,1.05,s.f);P_board(r,T(wx+3.44,6.1,0)@RY(PI/2),12.0,1.05,s.f)
        car(r,T(x,0,.25*math.sin(t*2.2)),'FER',16,dist=x,driver='LEC',tyre='soft');confetti(r,t,175.75,(wx+15,5,-3.5),(1.7,.5,.4),50,9,10,size=.24,fl=NOINKI|MATTEI,cols=(RED,'#ffffff',YEL))
        c=spline(t,[(171.9,(-7.0,2.6,4.6)),(173.2,(-3.0,1.35,5.2)),(174.6,(1.8,1.3,5.6)),(175.8,(5.9,1.5,4.4)),(177.5,(6.9,2.2,3.4))]);r.cam((x+c[0],c[1],c[2]),(x+keys(t,[(172,1.6),(174.6,.6),(177.4,-.3)]),1.0,-1.0),44)
    def over(s,t,g,r):
        if 173.62<t<174.9:g.slab('FEAR TACTICS',1330,190,110,YEL,back(pr(t,173.62,.2)),-4)
        if 175.75<t<177.1:g.slab('LECLERC WINS',620,230,110,'#ffffff',back(pr(t,175.75,.2)),-4)
        g.standings(t,175.72,179.0,3,5,1500,140)

# ============================================================ 177.35  back
@scene(177.35,179.65)
class Back:
    """the whole grandstand jumps; one man does a single clap"""
    def __init__(s):s.b=[sign(q,'#ffffff',RED,1024,256) for q in('FERRARI IS','BACK')]
    def world(s,t,r):
        sea_sky(r,(0,1,0),9);P_box(r,T(0,-.05,0),80,.1,60,'#57d977',flags=MATTEI);P_stand(r,T(-9.2,0,-6.5)@RY(.12),(RED,RED,'#ffffff',YEL),16,'#12c6b4',t=t);P_stand(r,T(9.2,0,-6.5)@RY(-.12),(RED,RED,YEL,'#ffffff'),16,'#12c6b4',t=t+.3)
        for i,(t0,y,w) in enumerate([(177.42,4.55,5.4),(177.76,3.05,5.4)]):
            k=bounce(pr(t,t0,.4)) if i==0 else back(pr(t,t0-.1,.4),1.2)
            if t>t0-.12:P_screen(r,T(0,lerp((9.5,-.9)[i],y,k),-3.0)@RX(.05*math.sin(t*5)*(1-pr(t,t0+.4,.8))),w,1.4,s.b[i],frame=YEL)
        for x in(-2.95,2.95):P_cyl(r,T(x,0,-3.05),.09,6.4,'#ffffff')
        for i in range(8):
            x=[-4.1,-3.2,-2.3,-1.45,1.45,2.3,3.2,4.1][i];j=abs(math.sin(t*8+i*.7))*.35;o=st(r,T(x,j,.1+(i%2)*.55)@RY(FC-x*.06),i,'grin' if i%2 else 'happy',hands=((.05,1.76,-.36),(.05,1.76+.05*math.sin(t*12+i),.36)),sq=1+.06*math.sin(t*16+i*1.4))
            h=o['handR'][:3,3]
            if i in(0,7):P_cyl(r,T(*h)@RZ(.3*math.sin(t*7+i)),.02,1.1,'#ffffff');i in(0,7) and P_box(r,T(*h)@RZ(.3*math.sin(t*7+i))@T(.42,.85,0),.8,.5,.03,RED)
        cp=min(pr(t,178.35,.18),1-pr(t,178.56,.5));cp=ss(cp);rob(r,T(0,0,1.0)@RY(FC),hands=((.36,1.12,lerp(-.30,-.065,cp)),(.36,1.10,lerp(.30,.055,cp))))
        for k in range(2):confetti(r,t,177.72+k*.12,((-4,4,0)[k],.4,1.6),((.5,-.5,.1)[k],1.5,-.15),45,k+20,6,cols=(RED,YEL,'#ffffff'),g=4)
        # a single piece lands on the helmet
        q=pr(t,178.0,.9);P_box(r,T(.02+math.sin(q*9)*.25*(1-q),lerp(3.6,1.90,q),1.0)@RY(t*(1-q)*5)@RX(1.0*(1-q)),.13,.012,.10,YEL)
        a=ss(pr(t,177.3,2.4));r.cam((lerp(-1.6,.0,a),lerp(.75,1.35,a),lerp(6.6,4.4,a)),(0,lerp(2.35,1.85,a),0),46)
    def over(s,t,g,r):
        g.standings(t,175.72,178.32,3,5,1500,140)
        if 178.52<t<179.1:g.text('*clap*',1130,790,84,'#ffffff','bang','l',ink=16,a=1-pr(t,178.95,.15))
trans(179.65,'slide',.34,dir='l')
def castarm(r,C,tx,t,wv):
    """a forearm in plaster: red sleeve, white cast with wrap lines and a signature, bare fingers and a thumb that wave"""
    def f(b):
        b.lathe([(0,-.7),(.17,-.7),(.18,.38),(.20,.40),(.20,.46),(0,.46)],20,'B');b.lathe([(0,.42),(.225,.42),(.245,.50),(.25,.80),(.235,1.10),(.20,1.24),(.215,1.36),(.19,1.48),(0,1.50)],24,'A');[b.torus(q,.014,T(0,y,0)@RZ(z),'C',seg=24,rs=6) for y,q,z in((.60,.247,.08),(.68,.250,-.05),(1.28,.205,.06),(1.38,.212,-.05))]
    r.draw(mesh('a1_castarm',f),C,'#ffffff',RED,'#c9d2e6',id=228);k=SKIN[0]
    P_sphere(r,C@T(0,1.50,0)@S(1.25,.8,.8),.15,k,id=229);w=.16*math.sin(t*9)*wv
    for i,(x,l_) in enumerate(((-.135,.27),(-.047,.33),(.045,.32),(.132,.25))):a=x*1.6+w;r.tube([(x,1.56,.02),(x+math.sin(a)*l_*.55,1.56+l_*.55,.03),(x+math.sin(a)*l_,1.56+l_,.05)],[.050,.048,.040],k,C,id=230)
    r.tube([(.15,1.44,.02),(.27,1.52,.04),(.31+w*.3,1.66,.05)],[.055,.052,.044],k,C,id=230)
    g=[[(.254*math.sin(a),y,.254*math.cos(a)) for a in np.radians(np.linspace(-62,62,11))] for y in(1.24,1.11,.97,.83,.70)];r.draw(mesh('a1_castpatch',lambda b:b.patch([[(-q[0],q[1],q[2]) for q in row] for row in g],M=S(-1,1,1))),C,tex=tx,flags=NOINKI|NOSHADOW)
# ============================================================ 179.65  paddleboard
@scene(179.65,188.45)
class Paddle:
    """wobble, splash, then the plaster cast surfaces first"""
    def __init__(s):s.cs=tex('a1_cast',512,512,lambda g:(g.text('OW!',256,190,190,RED,'bang','c'),g.text('get well soon',256,280,60,BLUE,'bang','c'),g.text('Lewis',240,390,110,PURPLE,'bang','c'),g.stroke([(110,430),(200,418),(330,436),(410,414)],PURPLE,12)))
    def wy(s,x,z,t):return (.10*math.sin(x*.9+t*1.7)+.07*math.sin(z*1.3-t*1.3))*(1-.8*math.exp(-(x*x+z*z)/5))-.10*math.exp(-(x*x+z*z)/5)
    def world(s,t,r):
        sad=eio(pr(t,186.3,.8));r.skyc(mixc('#1fa8ff','#4a7fd8',sad),mixc('#d8fff2','#ffd9ec',sad));r.light(sun=(-.45,.75,.5),shade=(.46,.60,.86),center=(0,.5,0),radius=8);r.fog('#d8fff2',330,.8);P_box(r,T(0,-.24,0),600,.1,600,'#16b8c6',flags=MATTEI|NOINKI,id=250)
        # chunky toon waves
        for j in range(7):
            for i in range(9):
                x=-10+i*2.5+(j%2)*1.25+math.sin(t*.7+j)*.4;z=-7+j*1.75;P_sphere(r,T(x,-.62+s.wy(x,z,t),z)@S(1.75,.52,1.15),1,['#1fc9d0','#15b3c4','#2ad6d6'][(i+j)%3],id=251+0,flags=MATTEI|NOINKI)
        for i in range(8):P_block(r,T(-32+i*9.2,-1,-58-rnd(i)*6),8,12+rnd(i,2)*24,8,['#ffffff','#9fe0ff','#b8f5ea'][i%3],'#2f8bff',seed=i)
        P_cloud(r,T(-12,11,-34)@S(2.2));P_cloud(r,T(14,13,-38)@S(2.6))
        slip=pr(t,182.62,.55);u=t-182.62;am=lerp(.10,.34,pr(t,180.3,2.2));w=math.sin(t*4.2)*am+math.sin(t*7.7)*am*.4;y0=-.05+.03*math.sin(t*1.7)
        # board shoots away
        if u<0:B=T(0,y0,0)@RY(-.35)@RX(w*.8)@RZ(.05*math.sin(t*3))
        else:B=T(u*2.6-max(0,u-1.2)*1.6 if u<3 else 4.5,max(.12,y0+2.6*u-3.4*u*u)+(.06*math.sin(t*2) if u>1 else 0),-u*1.0 if u<2.4 else -2.4)@RY(-.35+u*1.6*(u<2.4)+3.84*(u>=2.4))@RZ(.5*max(0,1-u))
        r.draw(mesh('a1_sup',lambda b:(b.loft([[(x,y,z*math.sqrt(max(.0,1-(abs(x)/1.62)**3))) for y,z in((-.05,-.36),(.05,-.40),(.07,-.30),(.07,.30),(.05,.40),(-.05,.36))] for x in np.linspace(-1.6,1.6,13)],'A',GLOSS,flip=False),b.box(2.2,.012,.12,T(0,.078,0),'B'))),B,YEL,RED)
        if u<.60:
            sw_=math.sin(t*3.4)
            if u<0:M=B@T(0,.075,0)@RX(-w*.8);kw=dict(feet=((.12,0,-.16),(-.10,0,.16)),hip=(0,.66,0),lean=(.12*math.sin(t*5),w*1.5,0),hands=((.36+.05*sw_,1.20+w*.2,.04),(.38+.18*sw_,.80,.37)))
            else:M=T(-u*1.1,y0+.1+2.3*u-7.5*u*u,.2+u*.4)@RY(-.35)@RZ(u*3.6);kw=dict(feet=((.35,.35,-.2),(.15,.25,.2)),hands=((.35,1.65,-.45),(.05,1.7,.45)))
            o=fig(r,M,head='LEC',**RACE(),**kw)
            if u<0:
                # top hand on the grip, low hand on the shaft, blade really in the water beside the board
                a_,b_=o['handL'][:3,3],o['handR'][:3,3];d=b_-a_;d/=np.linalg.norm(d);L_=(a_[1]+.34)/max(.2,-d[1]);e=a_+d*L_;r.tube([a_-d*.10,e],.024,'#ffffff');r.tube([a_-d*.10+np.array([0,0,-.07]),a_-d*.10+np.array([0,0,.07])],.026,INK);P_sphere(r,look(e-d*.02,e+d)@S(1.9,.35,.95),.17,RED);q=a_+d*((a_[1]+.10)/max(.2,-d[1]))
                for i in range(9):f_=(t*1.8+i/9)%1;an=i*2.4;P_sphere(r,T(q[0]+math.cos(an)*(.10+.34*f_),-.10+.34*f_-.42*f_*f_,q[2]+math.sin(an)*(.08+.24*f_)),.055*(1-f_)+.008,'#ffffff' if i%2 else '#bff6ff')
        # splash crown
        v=t-182.98
        if 0<v<1.5:
            for i in range(26):a=i*2.4;sp=1.4+rnd(i)*2.2;y=.0+(3.2+3.0*rnd(i,2))*v-5.6*v*v;y>-.4 and P_sphere(r,T(-.75+math.cos(a)*sp*v,y,.5+math.sin(a)*sp*v),(.10+.13*rnd(i,3))*(1-.4*v),['#ffffff','#bff6ff','#5fe3ea'][i%3])
            for i in range(12):a=i*PI/6;k=pr(v,0,.7);P_smoke(r,(-.75+math.cos(a)*(.4+1.5*k),.05,.5+math.sin(a)*(.4+1.2*k)),.42*(1-k)+.02,'#ffffff',i)
        for i in range(8):
            q=(t*1.4+i/8)%1
            if 183.7<t<185.0:P_sphere(r,T(-.6+.35*math.sin(i*2.2),.02+.10*q,.55+.3*math.cos(i*1.7)),.05+.10*q,'#e8ffff')
        if t>183.4:rduck(r,T(lerp(-3.4,1.6,pr(t,183.4,3.4)),-.05+s.wy(1,1,t),-1.7)@RY(.3*math.sin(t*2))@S(1.1))
        # cast surfaces first, then the helmet
        ca=back(pr(t,184.55,.45),1.3);he=eio(pr(t,185.55,.6));bob=.06*math.sin(t*2.2)
        if t>184.5:
            cx,cz=-.15,.75;y=lerp(-1.9,0,ca)+bob;C=T(cx,y-.35,cz)@RZ(-.10+.05*math.sin(t*1.7));castarm(r,C,s.cs,t,cl((t-184.95)*3))
            for i in range(9):a=i*.7;P_smoke(r,(cx+math.cos(a)*.50,-.04,cz+math.sin(a)*.38),.15,'#ffffff',i)
        if t>185.5:
            y=lerp(-1.1,.16,he)+bob*.8;helmet(r,T(-1.05,y,.55)@RY(FC+.25)@RZ(-.10-.12*sad),**HELM['LEC'],scale=1.75);[P_smoke(r,(-1.05+math.cos(a)*.42,-.04,.55+math.sin(a)*.36),.14,'#ffffff',i) for i,a in enumerate(np.arange(8)*PI/4)]
        # seagull lands on the cast; one private rain cloud
        g_=ss(pr(t,186.3,.75))
        if t>186.2:
            p=np.array([lerp(4.5,-1.05,g_),lerp(4.0,.47+bob*.8,g_)+.6*math.sin(PI*g_),lerp(-3,.53,g_)]);fl=math.sin(t*22)*(g_<1);M=T(*p)@RY(PI+.6)
            P_sphere(r,M@T(0,.14,0)@S(1.5,.85,.85),.13,'#ffffff');P_sphere(r,M@T(.19,.29,0),.085,'#ffffff');P_cone(r,M@T(.26,.28,0)@RZ(-PI/2),.03,.13,ORANGE);[P_sphere(r,M@T(.235,.315,q),.018,INK) for q in(-.055,.055)]
            for sg in(-1,1):P_box(r,M@T(-.03,.18,sg*.10)@RX(sg*(-.2-fl*1.0) if g_<1 else sg*1.35)@T(0,0,sg*.17),.17,.025,.36,'#aeb9c9')
        cl_=back(pr(t,186.75,.4))
        if t>186.7:
            C=T(-.75,3.05+.05*math.sin(t*2),.4);P_cloud(r,C@S(.52*cl_),'#6f78b8')
            for i in range(16):q=(t*1.9+rnd(i))%1;P_box(r,T(-1.6+rnd(i,2)*1.7,2.75-q*2.6,.2+rnd(i,3)*.6),.022,.20,.022,'#bfe6ff',flags=UNLIT|NOSHADOW)
        c=spline(t,[(179.5,(2.4,1.1,6.4)),(181.2,(.7,1.3,5.0)),(182.6,(-.5,1.35,4.5)),(183.6,(-.7,1.2,4.3)),(184.8,(-.55,1.0,3.9)),(186.2,(-.75,1.15,4.3)),(188.6,(-.45,1.25,5.3))]);r.cam(c,spline(t,[(179.5,(0,1.35,0)),(182.6,(0,1.25,0)),(183.6,(-.4,.7,.3)),(184.8,(-.5,.62,.6)),(186.3,(-.65,.85,.6)),(187.2,(-.65,1.22,.5)),(188.6,(-.6,1.28,.4))]),44,roll=.04*math.sin(t*1.5))
    def over(s,t,g,r):
        if 180.1<t<182.45:
            n=4;f=1
            with g.at(1600,235,back(pr(t,180.1,.25))*(1-ei(pr(t,182.2,.22)))+1e-3,5):
                g.rect(-190,-150,380,300,CREAM,1,16,8,sh=12);g.rect(-190,-150,380,76,RED,1,16,8);g.text('JAPAN IN',0,-96,50,'#ffffff',al='c');g.text(str(n),-70,110,170,al='c');g.text('DAYS' if n>1 else 'DAY',95,96,58,RED,'bar9','c')
                if f<.8 and n<4:
                    with g.at(-70+f*160,40+f*260,1,f*70):g.rect(-90,-80,180,160,CREAM,1-f,10,6);g.text(str(n+1),0,56,150,al='c',a=1-f)
        if 183.12<t<183.75:
            with g.at(1420,330,back(pr(t,183.12,.12)),6):g.star(0,0,190,320,12,'#ffffff',ink=10,jag=.2,seed=6);g.text('SPLOSH',0,44,120,'#0f9fc0','bang','c')
trans(188.45,'dots',.45)
# ============================================================ 188.45  everyone knew
@scene(188.45,191.1)
class Knew:
    """a chain of pointing fingers, all pointing at the obvious reserve driver"""
    def world(s,t,r):
        r.skyc('#7fd3ff','#ffe3ef');day(r,(lerp(-6,3,ss(pr(t,188.4,2.6))),1,0),9,sun=(-.4,.75,.7));P_box(r,T(0,-.05,0),80,.1,30,'#ffd1df',flags=MATTEI);P_box(r,T(0,3,-5),80,8,.2,'#8fdcff')
        for i in range(14):P_box(r,T(-16+i*3,1.7,-4.8),2.7,3.4,.2,[PINK,'#ffffff','#5fc4ff'][i%3]);P_box(r,T(-16+i*3,3.6,-4.6),2.9,.3,.5,INK)
        T_=[(BLUE,'#ffffff'),(ORANGE,INK),('#0f6b5c','#c8f04a'),(RED,'#fff4df'),('#1b2350',YEL),('#2347d8','#7fd3ff')]
        for i in range(11):
            x=-9.2+i*1.12;t0=188.95+i*.105;k=back(pr(t,t0,.22));c1,c2=T_[i%6];ty=lerp(1.0,1.36,k);z=.2+.45*(i%2);fig(r,T(x,abs(math.sin(PI*pr(t,t0,.3)))*.12,z)@RY(-.42*k+FC*(1-k)),outfit='team',c1=c1,c2=c2,legs='#3a3a4a',skin=i%5,hair=HAIRS[(i*2)%5],hairc=HC[i%6],mood='neutral' if t<t0 else 'grin' if i%3 else 'happy',headset=INK if i%4==1 else False,hands=((.08,.72,-.34),(lerp(.08,.66,k),lerp(.72,ty,k),lerp(.34,.22,k))),lean=(.12*k,0,0))
        fig(r,T(4.75,0,.35)@RY(FC-.1),mood='grin' if t>190.35 else 'happy',**BEA,hands=((.12,.72,-.34),(lerp(.1,.18,pr(t,190.4,.2)),lerp(.72,1.02,pr(t,190.4,.2)),lerp(.34,.07,pr(t,190.4,.2)))),hr=(lerp(.6,0,pr(t,190.3,.3)),0,.06*math.sin(t*5)))
        k=back(pr(t,190.2,.3));k>0 and P_cone(r,T(4.75,2.62+.10*math.sin(t*7),.35)@RZ(PI)@S(k),.34,.62,YEL)
        q=eio(pr(t,188.8,1.75));r.cam((lerp(-8.4,4.15,q),lerp(1.5,1.55,q),lerp(4.4,4.0,q)),(lerp(-7.2,4.35,q),lerp(1.35,1.45,q),0),42,roll=-.05*math.sin(PI*q))
    def over(s,t,g,r):pass
# ============================================================ 191.1  Ollie Bearman
def haas(r,M,**k):car(r,M,'HAA',87,driver=k.pop('driver','BEA'),**k)
@scene(191.1,195.3)
class Bear:
    """name card, his Haas, and a pageant sash that says OFFICIAL RESERVE"""
    def world(s,t,r):
        r.skyc('#5fc4ff','#ffd6e6');day(r,(0,1,0),8,sun=(-.45,.75,.65),shade=(.60,.58,.86));P_box(r,T(0,-.05,0),80,.1,40,'#ffb3cd',flags=MATTEI);P_box(r,T(0,3,-6.5),60,9,.2,'#5fc4ff')
        for i in range(9):P_cloud(r,T(-14+i*3.6+math.sin(t*.4+i)*.3,3.2+rnd(i)*2.3,-5.6)@S(.55+.3*rnd(i,2),.5,.25))
        x=lerp(-14,.55,eo(pr(t,191.9,.75)));haas(r,T(x,0,-1.75)@RY(-.10),dist=x,tyre='soft',driver=None)
        ju=abs(math.sin(PI*pr(t,193.72,.4)))*.35;sa=eo(pr(t,193.72,.3));wv=t>191.2 and t<193.4;M=T(0,ju,.55)@RY(FC)
        o=fig(r,M,mood='grin',**BEA,hands=((.12,.95,-.30) if t>193.9 else (.08,.72,-.34),(.12,1.72,.44+.12*math.sin(t*11)) if wv else (.12,.95,.30) if t>193.9 else (.08,.72,.34)),hr=(0,.06,.07*math.sin(t*4)),sq=1+.05*math.sin(PI*pr(t,194.1,.25)))
        if sa>0:
            TM=o['torso'];P=[(.10,.52,-.17),(.175,.40,-.07),(.185,.28,.04),(.165,.14,.16),(.02,.08,.205)];n=max(2,int(2+sa*3.01));r.tube(P[:n],.045,YEL,TM@S(1.03,1,1.03));P_cyl(r,TM@T(.16,.12,.17)@RY(PI/2)@RX(PI/2),.075,.03,'#ffffff')
        if 193.72<t<195.3:
            k=back(pr(t,193.75,.3));P_screen(r,T(1.78,2.40+.04*math.sin(t*3),-.2)@RY(-.1)@S(max(k,.01)),2.0,.66,sign('RESERVE No. 1',INK,YEL,512,160),frame='#ffffff')
        confetti(r,t,193.78,(0,2.0,.4),(0,1.2,.1),40,4,3.4,cols=(YEL,'#ffffff',PINK,'#5fc4ff'))
        a=ss(pr(t,191,1.6));b=ss(pr(t,193.4,1.6));r.cam((lerp(-.7,.45,a)+.0*b,lerp(1.35,1.5,a),lerp(3.4,4.1,a)-.45*b),(lerp(0,.45,a),lerp(1.35,1.38,a)+.12*b,0),42)
    def over(s,t,g,r):g.name(t,191.6,193.45,'OLLIE BEARMAN','Haas driver · Ferrari junior · 87',90,790,'#2f9fe8')
@scene(195.3,197.5)
class Pack:
    """he sits on the suitcase until it explodes, then keeps the essentials"""
    def world(s,t,r):
        r.skyc('#ff8fb8','#ffe3ef');day(r,(0,1,0),6,sun=(-.45,.8,.65),shade=(.62,.52,.82));P_box(r,T(0,-.05,0),60,.1,30,'#ff9cc0',flags=MATTEI);P_box(r,T(0,3,-4.5),40,8,.2,'#5fc4ff');[P_box(r,T(-9+i*2.25,3,-4.38),1.1,8,.03,'#7fd3ff',flags=MATTEI|NOINKI) for i in range(9)]
        b=196.38;u=t-b;j=abs(math.sin((t-195.3)*9.5));sq=(1-j)*.12*(t<b);H=.62-sq
        P_rbox(r,T(0,.24,0),1.7,.48,1.1,'#2f8bff',.06);P_box(r,T(0,.24,.56),.30,.10,.05,YEL)
        if t<b:
            LD=T(0,.50,-.52)@RX(-.05-.22*(1-sq*5)*.5);P_rbox(r,LD@T(0,.10,.54),1.7,.20,1.1,'#5fb0ff',.06)
            for i in range(7):x=-.7+i*.23;P_box(r,T(x,.53,.52+.06*rnd(i))@RX(.5+.3*math.sin(t*9+i)),.17,.03,.30,[YEL,RED,'#ffffff',TEAL,PINK][i%5])
            fig(r,T(0,.70-sq*1.0+j*.34,0)@RY(FC),mood='happy',**BEA,**sit(.02),hands=((.2,.75+.3*j,-.45),(.2,.75+.3*j,.45)),hr=(0,.05,0)) if 0 else fig(r,T(0,.71-sq*1.2+j*.36,0)@RY(FC),mood='grin',**BEA,sq=1-.12*(1-j),hands=((.2,1.2+.3*j,-.52),(.2,1.2+.3*j,.52)))
        else:
            P_rbox(r,T(0,.40,-.60)@RX(-1.42)@T(0,.0,.45),1.7,.16,1.0,'#5fb0ff',.06)
            y=.02 if u>.75 else max(.02,.71+3.3*u-7.0*u*u);xx=lerp(0,-1.55,pr(u,0,.55));o=fig(r,T(xx,y,.45*pr(u,0,.5))@RY(FC)@(T(0,.9,0)@RZ(-2*PI*eio(pr(u,0,.6)))@T(0,-.9,0)),mood='scream' if u<.5 else 'grin',**BEA,hands=((.15,1.70,-.40),(.15,1.70,.40)) if u<.62 else ((.38,.98,-.20),(.38,.98,.20)))
            for i in range(26):
                a=i*2.4;v=1.2+2.3*rnd(i);p=(math.cos(a)*v*u,.55+(5.2+3.2*rnd(i,2))*u-5.2*u*u,-1.0+math.sin(a)*v*u*.35);y_=max(.05,p[1]);R_=RY(u*5+i)@RX(u*7*(y_>.06)+i) if y_>.06 else RY(i);k=i%6;M=T(p[0],y_,p[2])@R_
                if k==0:P_box(r,M,.42,.03,.46,[YEL,RED][i%2]);P_box(r,M,.74,.028,.16,[YEL,RED][i%2])
                elif k==1:P_cyl(r,M,.09,.34,'#ffffff')
                elif k==2:P_box(r,M,.13,.03,.42,TEAL)
                elif k==3:P_sphere(r,M@S(1.2,.7,1),.13,PINK)
                elif k==4:rduck(r,M@S(.6)) if i==4 else P_box(r,M,.3,.05,.22,'#ffffff')
                else:P_box(r,M,.30,.22,.04,PURPLE)
            if u<.4:[P_smoke(r,(math.cos(i_*.9)*(.6+u*3.2),.4+u*1.2,math.sin(i_*.9)*(.5+u*2)),.42*(1-u/.4)+.01,'#ffffff',i_) for i_ in range(7)]
            if u>.62:h=(o['handL'][:3,3]+o['handR'][:3,3])/2;k=back(pr(u,.62,.25));M=T(h[0],h[1]-.10,h[2]+.12)@S(max(k*.85,.01));P_sphere(r,M@T(0,.04,0),.16,'#a86a3a');P_sphere(r,M@T(0,.26,0),.13,'#a86a3a');[P_sphere(r,M@T(q,.37,0),.05,'#a86a3a') for q in(-.1,.1)];P_sphere(r,M@T(0,.24,.11),.055,'#ffe0b8');[P_sphere(r,M@T(q,.29,.115),.018,INK) for q in(-.05,.05)]
        a=ss(pr(t,195.2,2.2));r.cam((lerp(1.5,-.3,a),lerp(1.1,1.35,a),lerp(4.3,4.0,a)),(lerp(0,-.35,a),1.18,0),44)
    def over(s,t,g,r):
        if 196.38<t<196.95:
            with g.at(1500,300,back(pr(t,196.38,.12)),7):g.star(0,0,180,310,12,YEL,ink=10,jag=.2,seed=8);g.text('FWUMP',0,42,116,RED,'bang','c')
def pplane(r,M):
    def f(b):
        for sg in(-1,1):b.tris([(1.9,0,0),(-1.6,.12,sg*1.25),(-1.6,.02,sg*.16)],[(0,1,2)],'A');b.tris([(1.9,0,0),(-1.6,.12,sg*1.25),(-1.6,.02,sg*.16)],[(0,2,1)],'B');b.tris([(1.9,0,0),(-1.6,.02,sg*.16),(-1.6,-.55,0)],[(0,1,2)],'B');b.tris([(1.9,0,0),(-1.6,.02,sg*.16),(-1.6,-.55,0)],[(0,2,1)],'B')
    r.draw(mesh('a1_pplane',f),M,'#ffffff','#cfe3ff')
@scene(197.5,199.35)
class Fly:
    """a paper plane to Suzuka"""
    def world(s,t,r):
        u=t-197.5;r.skyc('#3fa9ff','#ffc9dc',sun=True,sund=(.55,.16,-.85),sunsize=.12,sunc='#ff5a6a');r.light(sun=(-.35,.8,.6),shade=(.62,.56,.90),center=(0,0,0),radius=7);r.fog('#ffd6e6',240,.8);P_box(r,T(0,-14,-60),900,.2,900,'#2fb0e6',flags=MATTEI|NOINKI)
        z=lerp(-120,-74,ss(pr(t,197.5,2)));r.draw(mesh('a1_fuji',lambda b:b.lathe([(34,0),(19,9),(9,19),(5,25),(4,24.4),(0,24.2)],22,['A','A','B','B','B'])),T(16,-14,z),'#7a86ff','#ffffff')
        for i in range(12):sp=9+rnd(i)*9;x=(60-((u*sp*2.0+rnd(i,2)*80)%85));P_cloud(r,T(x-14,-6+rnd(i,3)*11,-9-rnd(i,4)*26)@S(1.0+rnd(i,5)*1.3))
        for i in range(8):x=-12+i*5;P_box(r,T(24-((u*16+i*9)%60),-3+rnd(i,7)*7,-2.4-rnd(i,8)*1.6),2.4,.05,.05,'#ffffff',flags=UNLIT|NOSHADOW)
        M=T(lerp(-3.6,.0,eo(pr(t,197.45,.8))),lerp(-1.4,0,eo(pr(t,197.45,.8)))+.15*math.sin(t*4),0)@RY(-.45)@RZ(.16+.08*math.sin(t*3))@RX(.12*math.sin(t*2.6));pplane(r,M@S(1.35));fl=.05*math.sin(t*24)
        fig(r,M@T(-.75,.10,0),mood='grin',**BEA,feet=((.34,0,-.15),(-.22,0,.15)),hip=(0,.64,0),lean=(.10,0,0),hands=((.66,1.02,-.12),(-.25,1.62+fl,.48)));r.tube([xf(M,(-.08,1.0,-.12)),xf(M,(1.15,.05,0))],.012,INK)
        P_rbox(r,M@T(-1.65,.34,0),.40,.46,.60,'#2f8bff',.04)
        a=ss(pr(t,197.4,2.0));r.cam((lerp(3.0,1.5,a),lerp(.6,1.5,a),lerp(3.7,4.5,a)),(lerp(.1,.45,a),1.0,0),44,roll=.12-.18*a)
    def over(s,t,g,r):
        if t>198.38:g.slab('SUZUKA',1400,220,150,'#ffffff',back(pr(t,198.42,.25)),5)
trans(199.35,'whip',.3)

# ============================================================ 199.35  ear to ear
def grin_mesh(k):
    """a toothy arc wrapped round the head, k=half-angle 0..1 (1 = ear to ear)"""
    n=int(round(cl(k,.1,1)*8))
    def f(b):
        A=math.radians(14+48*n/8);m=18;g=[];top=[];bot=[]
        for j in range(m+1):
            a=-A+2*A*j/m;q=abs(a)/A;yt=-.050+.075*q*q*(n/8);yb=yt-.075*math.sqrt(max(0,1-q**2.2))-.004;rx=.147;rz=.135;c,s_=math.cos(a),math.sin(a);dr=.93 if 1 else 1
            top.append((rx*c*np.interp(yt,[-.13,-.08,0,.08],[.70,.92,1,.98]),yt,rz*s_*np.interp(yt,[-.13,-.08,0,.08],[.70,.90,1,1.0])));bot.append((rx*c*np.interp(yb,[-.14,-.08,0,.08],[.66,.92,1,.98]),yb,rz*s_*np.interp(yb,[-.14,-.08,0,.08],[.66,.90,1,1.0])))
        mid=[tuple((np.array(p)+np.array(q))/2*np.array([1.03,1,1.03])) for p,q in zip(top,bot)]
        for u,v in((top,mid),(mid,bot)):
            for j in range(m):b.tris([u[j],u[j+1],v[j+1],v[j]],[(0,1,2),(0,2,3)],'A');b.tris([u[j],u[j+1],v[j+1],v[j]],[(0,2,1),(0,3,2)],'A')
        b.tube(top,.0075,INK,seg=6);b.tube(bot,.0075,INK,seg=6);[b.tube([top[j],mid[j],bot[j]],.004,INK,seg=5) for j in range(2,m-1,2)]
    return mesh(f'a1_grin{n}',f)
def petals(r,t,n=22,x=(-4,4),y=4.5,z=(-3,2),seed=0,col='#ffb7d0'):
    for i in range(n):q=(t*.22+rnd(i,seed))%1;P_box(r,T(lerp(*x,rnd(i,seed+1))+math.sin(t*1.3+i)*.35,y*(1-q),lerp(*z,rnd(i,seed+2)))@RZ(t*2+i)@RX(t*1.5+i),.11,.012,.075,[col,'#ffffff','#ff8fb8'][i%3],flags=NOSHADOW)
def suzgar(r,c=(0,1,0),rad=8):
    r.skyc('#ff9ac0','#fff0d8');r.light(sun=(-.4,.75,.65),shade=(.60,.46,.74),center=c,radius=rad);P_box(r,T(0,-.05,0),60,.1,40,'#e9d8ff',flags=MATTEI)
@scene(199.35,204.55)
class Grin:
    def world(s,t,r):
        suzgar(r);P_box(r,T(-5.6,2.6,-4),7.6,5.4,.3,RED);P_box(r,T(5.6,2.6,-4),7.6,5.4,.3,RED);P_box(r,T(0,4.5,-4),4,1.6,.3,RED);P_screen(r,T(0,4.45,-3.8),3.6,.8,sign('SUZUKA · GARAGE 16','#ffffff','#8f1218',1024,208),frame='#ffffff')
        P_sphere(r,T(0,1.9,-26)@S(1),4.6,'#ff5a6a',flags=UNLIT|NOSHADOW);[P_tree(r,T(x,0,-9-abs(x))@S(1.2),'#ffb0cc','#8a4f3a') for x in(-3.4,3.3,-1.7,1.9)];P_box(r,T(0,-.02,-9),4,.05,10,'#ffd9a8',flags=MATTEI);petals(r,t,26,(-2,2),4.2,(-7,-4.4))
        for sg in(-1,1):
            for k in range(3):P_box(r,T(sg*4.2,.5+k*1.0,-3.4),2.2,.9,.8,[YEL,'#ffffff',YEL][k]);P_box(r,T(sg*4.2,.5+k*1.0,-2.98),.5,.08,.05,INK)
        wk=cl(t-199.2,0,1.75);d,w=walk(wk,2.6,.8);z=-4.7+d;st_=wk>=1.75;k=eio(pr(t,201.45,.75));tw=t>203.0
        kw=w if not st_ else dict(hands=((.10,1.70,-.44),(.10,1.70+.05*math.sin(t*10),.44)) if tw else ((.10,.74,-.36),(.08,.74,.34)));j=abs(math.sin((t-203)*7))*.16*tw;o=fig(r,T(0,j,z)@RY(FC),mood='happy',**BEA,**kw,hr=(0,.03,.06*math.sin(t*3)*(t>201)),sq=1+.03*math.sin(t*7)*st_)
        H=o['head'];r.draw(grin_mesh(.25 if t<201.45 else lerp(.25,1.0,k)),H@S(1.045+.015*k),'#ffffff')
        if not tw:h=o['handR'][:3,3];P_rbox(r,T(h[0],h[1]-.36,h[2]),.16,.44,.62,'#2f8bff',.04)
        else:P_rbox(r,T(-.72,.24,z),.62,.44,.18,'#2f8bff',.04)
        if t>202.2:
            for i,(a,b) in enumerate(((.07,.14),(.03,-.13))):
                q=(t*1.4+i*.5)%1;p=xf(H,(.19,-.02+a*.3,b));g_=math.sin(q*PI);[P_box(r,T(p[0],p[1],p[2]+.06)@RZ(e+t),.24*g_+.005,.02,.02,'#ffffff',flags=UNLIT|NOSHADOW) for e in(0,PI/2)]
        for i,(x,zz) in enumerate([(-1.75,.9),(1.8,.75),(-2.7,-.2),(2.75,-.3)]):
            aw=ss(pr(t,200.7+i*.1,.3));sg=1 if x<0 else -1;look_=(1 if x<0 else -1)*(.9 if (t%2.2<1.1)==(i%2==0) else -.35)*pr(t,202.3,.2);st(r,T(x,0,zz)@RY(FC+(.55 if x<0 else -.55)),i+1,'worried' if t>200.8 else 'neutral',headset=INK if i%2 else False,hr=(look_,.0,0),hands=((.22,.92,-.03),(.22,.90,.06)))
        c=spline(t,[(199.2,(1.3,1.0,3.6)),(200.9,(.35,1.4,3.5)),(202.2,(0,1.62,2.05)),(203.0,(-.1,1.62,2.0)),(203.7,(-.4,1.3,4.1)),(204.7,(-.3,1.35,4.5))]);r.cam(c,spline(t,[(199.2,(0,1.4,-3)),(200.9,(0,1.35,0)),(202.2,(0,1.56,0)),(203,(0,1.56,0)),(203.7,(0,1.55,0)),(204.7,(0,1.55,0))]),42)
        if tw:confetti(r,t,203.05,(-1.5,.2,-.9),(.2,1.5,0),30,2,5);confetti(r,t,203.15,(1.5,.2,-.9),(-.2,1.5,0),30,3,5)
    def over(s,t,g,r):pass
# ============================================================ 204.55  somebody is in the car
@scene(204.55,210.35)
class Taken:
    """slow orbit; the airbox hides the helmet until it doesn't; the grin falls off, the sticker moves to a folding chair"""
    def __init__(s):s.k=tex('a1_bea',512,128,lambda g:(g.rect(6,6,500,116,'#ffffff',1,16,8,INK),g.text('BEARMAN',256,94,86,INK,al='c')))
    def world(s,t,r):
        suzgar(r,(1,.8,0),8);P_box(r,T(0,2.6,-4.4),40,5.4,.3,RED);P_box(r,T(-9,2.6,0),.3,5.4,30,'#ffb0c8',flags=MATTEI)
        for i in range(7):P_box(r,T(-7.5+i*2.6,1.3,-4.1),2.3,2.6,.3,[ '#ffffff',YEL][i%2]);P_box(r,T(-7.5+i*2.6,2.2,-3.93),1.6,.10,.05,INK);P_box(r,T(-7.5+i*2.6,1.2,-3.93),1.6,.10,.05,INK)
        P_screen(r,T(3.6,3.22,-4.2),4.2,.90,sign('CAR 16','#ffffff',INK,512,112),frame=YEL);P_box(r,T(0,.006,0),7.4,.01,3.2,'#b89cff',flags=MATTEI|NOINKI)
        for x in(-1.0,1.2):P_box(r,T(x,.10,0),.25,.2,1.1,YEL)
        car(r,T(0,.10,0),'FER',16,driver=None,tyre='soft');yw=keys(t,[(209.5,0),(209.95,-.62)]);helmet(r,T(-.02,1.15,0)@RY(yw),scale=1.06)
        # folding chair
        C=T(1.55,0,2.35)@RY(FC);[P_box(r,C@T(x,.24,z)@RZ(a),.035,.60,.035,INK) for z in(-.24,.24) for x,a in((0,.55),(0,-.55))];P_box(r,C@T(0,.48,0),.46,.04,.54,'#e0303a');P_box(r,C@T(-.24,.86,0)@RZ(.08),.035,.30,.54,'#e0303a');[P_box(r,C@T(-.225,.66,z)@RZ(.08),.035,.42,.035,INK) for z in(-.25,.25)]
        # sticker peels off the sidepod and lands on the chair back
        A=np.array([-.35,.58,.955]);B=xf(C,(-.215,.87,0));p=pr(t,208.35,.35);f=ss(pr(t,208.7,.75))
        if t<208.7:P_board(r,T(*A)@T(-.55,0,0)@RY(-p*1.0)@T(.55,0,0),1.1,.275,s.k)
        else:q=A+np.array([.0,0,.6])+(B-A-np.array([0,0,.6]))*f+np.array([0,.85*math.sin(PI*f),0]);P_board(r,T(*q)@RY(2*PI*f)@RZ(.5*math.sin(f*9)*(1-f))@S(lerp(1,.46,f)),1.1,.275,s.k)
        # Ollie
        wk=cl(t-204.4,0,1.5);d,w=walk(wk,1.7,.7);X=5.9-d*.75;BM=T(X,0,.30)@RY(PI+.10);fr=t>209.1;o=fig(r,BM,mood='happy' if t<207.7 else 'worried' if t<208.4 else 'shock',**BEA,**(w if wk<1.5 else dict(hands=((.12,.72,-.34),(.12,.72,.34)))),hr=(0,-.10*pr(t,206,.5),0));H=o['head']
        gs=pr(t,209.15,.75)
        if gs<=0:r.draw(grin_mesh(1.0),H@S(1.06)@T(0,-.012*pr(t,208.5,.5)*(1+math.sin(t*30)*.4),0),'#ffffff')
        else:
            hp=xf(H,(0,0,0));y=lerp(hp[1],.20,ei(gs)) if gs<1 else .20;dn=gs>=1;fw=BM[:3,:3]@np.array([.26*eo(gs),0,0]);b=abs(math.sin((t-209.9)*13))*.10*math.exp(-(t-209.9)*5) if dn else 0
            M=T(hp[0]+fw[0]*1.4,y+b+(.05*abs(math.sin(t*22)) if t>209.98 else 0),hp[2]+fw[2]*1.4+.35*eo(gs))@RY(PI+.22+1.0*eo(gs))@RZ(.35*math.sin(gs*PI))@S(1.7);r.draw(grin_mesh(1.0),M,'#ffffff')
        for i,(x,z) in enumerate([(-3.4,-2.6),(-.8,-2.9),(2.6,-2.8)]):st(r,T(x,0,z)@RY(FC+.2-.2*i),i+2,'sweat',headset=INK,hr=((.5,-.2,-.5)[i],-.05,0),hands=((.25,1.0,-.04),(.25,1.0,.06)))
        c=spline(t,[(204.4,(-6.0,1.25,1.7)),(205.9,(-5.2,1.35,3.4)),(207.1,(-1.2,1.5,4.6)),(208.1,(2.6,1.75,2.5)),(208.75,(1.75,1.55,.62)),(209.2,(1.5,1.50,.46)),(209.7,(3.0,1.75,4.9)),(210.5,(3.2,1.72,5.3))]);r.cam(c,spline(t,[(204.4,(1.5,1.0,.1)),(205.9,(1.2,.95,0)),(207.1,(.7,.95,0)),(208.1,(.15,1.02,.1)),(208.75,(0,1.16,.0)),(209.2,(0,1.17,0)),(209.7,(2.3,.85,.7)),(210.5,(2.6,.68,.8))]),40)
    def over(s,t,g,r):pass
trans(210.35,'panels',.44)
# ============================================================ 210.35  the pickpocket
ROLE=[('DARK DETECTIVE','#5a4bd0',212.76),('SAND PRINCE','#ff9a3c',213.92),('SPY','#12a89a',215.2)]
def actor(r,X,z,i,md,c,t,look_=0.,cup=None,plate=None,rest=0.,hands=None):
    """a hopeful young actor with a name board on a string round his neck. rest 0..1 flips the board to RESTING"""
    kw=dict(outfit='suit',c1=c,c2='#ffffff',legs=dark(c,.35),hair=HAIRS[(i*3)%5] if i%5!=3 else 'side',hairc=HC[(i*2)%6],skin=(i*2)%5);o=fig(r,T(X,0,z)@RY(FC),mood=md,**kw,hands=hands or ((.36,1.10,-.09),(.36,1.10,.09)),hr=(look_,-.12*abs(look_),0),sq=1+.02*math.sin(t*5+i))
    if plate:
        a=PI*eio(rest);B=T(X,.80,z+.245)@RX(-.06);[r.tube([(X+q*.17,1.33,z+.10),(X+q*.28,1.12,z+.225),(X+q*.34,.92,z+.24)],.009,INK) for q in(-1,1)];M=B@RX(a);P_box(r,M,1.02,.25,.02,'#ffffff');decal(r,M@T(0,0,.012),.98,.21,plate);decal(r,M@RX(PI)@T(0,0,.012),.98,.21,sign('RESTING',INK,'#fffdf5',512,110))
    if cup:m=(o['handL'][:3,3]+o['handR'][:3,3])/2;P_trophy(r,T(m[0],m[1]-.06,m[2]+.06)@S(.62),cup,dark(c,.2))
    return o
def audition(r,x0,n=24):
    r.skyc('#ffcf3a','#fff0b0');P_box(r,T(20,-.05,0),110,.1,16,'#ff8fb8',flags=MATTEI);P_box(r,T(20,.004,1.25),110,.006,1.1,'#ff3f7a',flags=MATTEI|NOINKI);P_box(r,T(20,3.2,-2.4),110,7,.2,'#ffc21a')
    for i in range(n):P_box(r,T(-9+i*2.2,3.0,-2.28),1.1,7,.04,'#ffd24d',flags=MATTEI|NOINKI)
def bulbs(r,t,n=24):
    for i in range(n):P_sphere(r,T(-9+i*2.2,3.95,-2.15),.10,'#ffffff',flags=UNLIT if (i+int(t*4))%2 else 0)
@scene(210.35,215.95)
class Pickpocket:
    """three young actors, three roles. He strolls past and stacks them in his arms"""
    def __init__(s):s.t=[sign(q,'#ffffff',c,512,110) for q,c,_ in ROLE];s.o=sign('AUDITIONS','#ffffff','#ff3f7a',1024,200)
    def world(s,t,r):
        V=1.75;x=V*(t-212.76)-.42;day(r,(cl(x,-3,8)+.6,1,.5),8,sun=(-.4,.75,.75),shade=(.64,.46,.66));audition(r,x);bulbs(r,t);P_screen(r,T(-2.2,2.62,-2.2),4.0,.80,s.o,frame='#ffffff')
        n=sum(t>=q[2] for q in ROLE);cy=1.;d,w=walk((t-210)*1.,V,.8)
        w['hands']=((lerp(w['hands'][0][0],.40,cy),lerp(.74,1.04,cy),lerp(-.32,-.20,cy)),(lerp(w['hands'][1][0],.40,cy),lerp(.74,1.04,cy),lerp(.32,.20,cy)));rob(r,T(x,0,1.25),**w,hr=(keys(t,[(210.4,0),(212.4,0),(212.6,.5),(213.0,.5),(213.3,0),(213.75,.5),(214.2,.5),(214.5,0),(215.0,.5),(215.5,.5),(215.8,0)]),0,0))
        # the pile: two side by side on his forearms, the third standing on their rims. He is their tray
        P0=np.array([x+.60,1.075+.02*abs(math.sin((t-210)*V/.8*PI)),1.25]);SC=.60;slot=[(.15,0,0),(-.15,0,0),(0,.74*SC,0)]
        P_rbox(r,T(P0[0],P0[1]-.012,P0[2]),.64,.024,.34,'#ffffff',.01)
        for i,(q,c,t0) in enumerate(ROLE):
            X=i*2.03;got=t>=t0;u=t-t0;md='happy' if u<.1 else 'shock' if u<.8 else 'sad';lk=eio(pr(t,t0+.1,.2))*.5-eio(pr(t,t0+1.0,.3))*.5
            actor(r,X,.20,i,md,c,t,lk if i<3 else 0,cup=None if got else (YEL if i!=2 else '#e9edf5'),plate=s.t[i],rest=pr(t,t0+.42,.3),hands=((.36,1.10,-.09),(.36,1.10,.09)) if u<.35 else ((.28,1.02,-.26),(.28,1.02,.26)))
            if got:k=eo(pr(t,t0,.24));a=np.array([X,1.06,.63]);b=P0+np.array(slot[i]);p=a+(b-a)*k+np.array([0,.30*math.sin(PI*k),0]);P_trophy(r,T(*p)@RY(PI/2*k)@S(lerp(.62,SC,k)),YEL if i!=2 else '#e9edf5',dark(c,.2))
        actor(r,3*2.03,.20,3,'worried' if t>214.6 else 'happy',BLUE,t,0,cup=YEL)
        c=spline(t,[(210.2,(-3.4,1.5,5.2)),(212.6,(.1,1.45,4.75)),(213.9,(1.9,1.45,4.7)),(215.2,(3.9,1.45,4.5)),(216.1,(5.0,1.5,4.4))]);r.cam(c,spline(t,[(210.2,(-3.0,1.45,.2)),(212.6,(.25,1.30,.5)),(213.9,(2.05,1.30,.5)),(215.2,(4.05,1.30,.5)),(216.1,(5.1,1.32,.5))]),42)
    def over(s,t,g,r):
        for i,(q,c,t0) in enumerate(ROLE):
            if t0<t<t0+.75:g.slab('YOINK',[1480,1520,1500][i],[230,215,235][i],150,'#ffffff',back(pr(t,t0,.14))*(1-ei(pr(t,t0+.6,.15)))+1e-3,-6+i*5,'bang')
@scene(215.95,218.65)
class Trolley:
    """half of Britain's 25-year-old actors: an endless queue goes RESTING in a wave, he needs a shopping trolley"""
    def __init__(s):
        s.t=[sign(q,'#ffffff',c,512,110) for q,c in(('WIZARD',PURPLE),('SAD LORD',TEAL),('YOUNG COP',BLUE),('GHOST',PINK),('KING',ORANGE))]
        def tr(b):
            for y in(.42,.62,.82,.98):[b.box(1.5,.022,.022,T(0,y,z),'A') for z in(-.50,.50)];[b.box(.022,.022,1.0,T(x,y,0),'A') for x in(-.75,.75)]
            for i in range(9):[b.box(.018,.56,.018,T(-.75+i*.1875,.70,z),'A') for z in(-.50,.50)]
            for i in range(7):[b.box(.018,.56,.018,T(x,.70,-.5+i/6),'A') for x in(-.75,.75)]
            b.box(1.5,.03,1.0,T(0,.41,0),'A');[b.box(.03,.34,.03,T(x,.25,z),'B') for x in(-.62,.62) for z in(-.42,.42)];[b.cyl(.085,.05,T(x,.085,z)@RX(PI/2),'#24222b',0,14) for x in(-.62,.62) for z in(-.42,.42)];b.tube([(-.75,.96,-.45),(-.95,1.08,-.45),(-.95,1.08,.45),(-.75,.96,.45)],.028,'C',seg=8)
        s.m=mesh('a1_trolley',tr)
    def world(s,t,r):
        V=1.7;x=4.5+V*(t-215.95);day(r,(x+1.5,1,.3),9,sun=(-.4,.75,.75),shade=(.64,.46,.66));audition(r,x,34);bulbs(r,t,34)
        for i in range(22):
            X=3.2+i*1.32;t0=216.10+i*.074;u=t-t0;md='happy' if u<0 else 'shock' if u<.55 else 'sad'
            if X-x>30 or X-x<-5:continue
            c=[BLUE,PINK,TEAL,PURPLE,ORANGE][i%5];actor(r,X,.05,i+1,md,c,t,0,cup=YEL if (u<-.02 and i>2) else None,plate=s.t[i%5],rest=pr(t,t0+.10,.24),hands=((.36,1.10,-.09),(.36,1.10,.09)) if u<0 and i>2 else ((.28,1.0,-.26),(.28,1.0,.26)))
        C=T(x+1.45,0,1.55);r.draw(s.m,C,'#dfe6f2','#8b8f99',RED);jig=.012*math.sin(t*31)
        for k in range(12):a,b=k%4,k//4;P_trophy(r,C@T(-.52+a*.345,.43+jig*(k%3),-.32+b*.32)@RY(k*0+PI/2)@S(.52),[YEL,'#e9edf5',YEL,'#e8a06a'][k%4],[INK,RED,BLUE][k%3])
        for k in range(6):a,b=k%3,k//3;P_trophy(r,C@T(-.345+a*.345,.43+.74*.52,-.16+b*.32)@RY(PI/2)@S(.52),['#e9edf5',YEL,YEL][k%3],[INK,RED,BLUE][(k+1)%3])
        d,w=walk((t-210)*1.,V,.8);w['hands']=((.43,1.10,-.24),(.43,1.10,.24));rob(r,T(x,0,1.55),**w,hr=(-.45*eio(pr(t,217.2,.3)),0,0))
        a=ss(pr(t,215.9,2.7));r.cam((x+lerp(.9,3.6,a),lerp(1.5,1.75,a),lerp(5.4,5.6,a)),(x+lerp(1.0,2.0,a),lerp(1.12,1.10,a),lerp(.6,-.2,a)),44)
    def over(s,t,g,r):pass
# ============================================================ 218.65  visor
@scene(218.65,226.85)
class Visor:
    def world(s,t,r):
        r.skyc('#7c3fff','#ff7ab0','#ff7ab0',sun=True,sund=(0,.10,-1),sunsize=.20,sunc='#ffd36b',glow=.25);P=221.42<=t<223.0
        r.light(sun=(-.3,.6,.8) if not P else (.3,.7,.7),sunc=(1.05,1.0,1.0),shade=(.52,.40,.80),rim=.5,rimc=(1,.8,.5),center=(0,1.1,0),radius=6);P_box(r,T(0,-.05,0),200,.1,200,'#ff8ab8',flags=MATTEI);r.fog('#ff8ab8',160,.8)
        for x in(-6.5,6.3,-10,10.5):P_tree(r,T(x,0,-7-abs(x)*.3)@S(1.9),'#ffb7d0','#7a3f4a')
        petals(r,t if t<220.0 else 220+(t-220)*.35,30,(-4,4),4.2,(-4,1.2));dv=t<221.66
        vo=lerp(.72,0,ei(pr(t,221.00,.40)));H=dict(vopen=vo,visor='#20202c');tip=max(0,t-224.75);ta=min(PI/2*.985,tip*tip*4.2);bo=abs(math.sin((tip-.61)*9))*.10*math.exp(-(tip-.61)*5) if tip>.61 else 0
        OX,RX_=-1.02,.72
        hd=eio(pr(t,220.35,.45))*(1-eio(pr(t,221.75,.4)));az=math.radians(-40);ex,ey,ez=.176*math.cos(az)*1.18+.02*math.cos(az)**2,-.050,.176*math.sin(az)*1.03;ex,ey=ex*math.cos(vo)-(ey-.02)*math.sin(vo),.02+ex*math.sin(vo)+(ey-.02)*math.cos(vo);ks=1.42*1.02;hv=(.01+ks*ex+.015,1.595+ks*ey-.05,ks*ez-.04);o=rob(r,T(RX_,0,0)@RY(PI),suit='race',hands=((.08,.72,-.34),(lerp(.08,.34,hd),lerp(.72,lerp(1.92,1.66,pr(t,221.02,.6)),hd),lerp(.34,.10,hd))),**{}) if 0 else fig(r,T(RX_,0,0)@RY(PI),head=H,outfit='race',c1=RED,c2='#fff4df',legs=RED,glove=INK,hands=(tuple(lerp(a_,b_,hd) for a_,b_ in zip((.08,.72,-.34),hv)),(.08,.72,.34)),elbow=((-.2,-.5,-1.),(-.5,-.8,.6)))
        if vo>.02:
            # behind it: a plain black slot with two very calm eyes
            Hd=o['head']@S(1.02);r.draw(mesh('visor',_visor),Hd@S(.975),'#050507','#050507',flags=MATTEI)
            if vo>.16:
                for q in(-1,1):
                    a_=q*.285;E_=Hd@RY(a_)@T(.2145,.024,0);P_sphere(r,E_@S(.16,.62,1),.034,'#ffffff',flags=NOSHADOW);P_sphere(r,E_@T(.0045,-.001,0)@S(.16,1,1),.0125,INK,flags=NOSHADOW|NOINKI);P_box(r,E_@T(.004,.0165,0),.010,.012,.078,'#050507',flags=NOSHADOW|NOINKI)
        g_='happy' if t<219.4 else 'worried' if t<221.7 else 'sweat' if t<223.3 else 'shock' if t<224.75 else 'dead';fig(r,T(OX,.0+bo,0)@T(-.12,0,0)@RZ(ta)@T(.12,0,0),mood=g_,**BEA,hands=((.06,.72,-.34),(.06,.72,.34)),hr=(0,0,noise(t*18,3)*.05*(t>221.7)))
        if .61<tip<1.4:
            for i in range(8):q=(tip-.61)/.8;P_smoke(r,(OX-.4-1.4*rnd(i),.1+q*.5,(-.5 if i%2 else .5)*(1+q)),.26*(1-q)+.01,'#ffe0ee',i)
        if P:r.cam((RX_-.42,1.62,.02),(OX,1.56,0),36)
        elif t<220.0:a=ss(pr(t,218.6,1.4));r.cam((lerp(-.6,-.15,a),lerp(1.3,1.5,a),lerp(4.3,2.75,a)),(-.12,1.42,0),40)
        elif t<221.7:a=ss(pr(t,220.0,1.2));r.cam((lerp(-1.65,-.98,a),lerp(1.66,1.62,a),lerp(.95,.62,a)),(RX_,1.60,0),lerp(34,30,a))
        elif t<224.6:a=ss(pr(t,223.0,1.6));r.cam((-.55+.1*a,1.42+.05*a,1.15-.12*a),(RX_-.06,1.56,0),36)
        else:a=eo(pr(t,224.6,.5));r.cam((lerp(-.5,-.55,a),lerp(1.35,1.15,a),lerp(3.6,4.4,a)),(-.55,1.02,0),40)
    def over(s,t,g,r):
        k=ei(pr(t,221.42,.23));P=221.42<=t<223.0
        if P:
            # the visor closing over the lens: a dark tinted plate with a cyan glint
            q=k;y=-1150*(1-q);a=.97 if t<221.92 else lerp(.97,.42,ss(pr(t,221.92,.35)))
            with g.at(0,y):
                g.rect(-20,-80,1960,1190,'#0c0c1e' if 1 else INK,a);g.poly([(1240,-80),(1960,-80),(1960,520),(1560,520),(1500,330),(1210,330)],'#7fe9ff',.30 if t>221.92 else .9);g.poly([(80,-80),(330,-80),(120,1110),(-60,1110)],'#7fe9ff',.13)
                if q<1:g.rect(-20,1084,1960,26,'#2b2b3f')
        if 221.66<t<222.1:
            g.text('click',960,610,190,'#ffffff','bang','c',ink=26,sh=(8,10),a=1-pr(t,221.98,.12))
        if 223.2<t<224.6:g.bubble('I am Batman.',480,250,96,back(pr(t,223.2,.2)),(240,130),maxw=800)
        if t>225.5:g.slab('CLASSIC',700,190,150,YEL,back(pr(t,225.52,.2)),-5)
trans(226.85,'ink',.45)
# ============================================================ 226.85  super licence
def licence(g):
    """THE licence card, used finished at 226.9 and while Q Branch is still making it at 237.7"""
    g.rect(8,8,1008,624,None,1,30,14,INK);g.rect(14,14,996,120,RED,1,24);g.text('SUPER LICENCE',44,104,86,'#ffffff',maxw=900);g.rect(52,176,300,330,'#7fd3ff',1,18,9);g.poly(g.smooth([(96,400),(92,300),(130,216),(204,196),(278,216),(314,300),(308,400),(270,470),(134,470)],True),'#1b1b20',ink=8);g.rect(112,290,182,70,'#0c0c12',1,20,7,'#3a3a48');g.poly([(218,298),(284,298),(284,350),(240,350),(236,326),(214,326)],'#7fe9ff')
    for i,(a,b) in enumerate((('NAME','R. PATTINSON'),('CLASS','SUPER'),('RACES DONE','0'))):y=212+i*106;g.text(a,396,y,34,GREY,'bar9',track=2);g.text(b,396,y+56,60,INK if i<2 else RED,maxw=560)
    g.text('SIGNATURE',52,556,28,GREY,'bar9');g.stroke([(210,570),(260,520),(300,580),(360,530),(420,575),(520,540)],BLUE,9)
def lic_stamp(g,k=1.):
    with g.at(795,560,k,-6):g.rect(-200,-46,400,92,'#fffdf5',1,10);g.rect(-200,-46,400,92,None,1,10,9,GREEN);g.text('100% REAL',0,24,64,GREEN,al='c',maxw=370)
@scene(226.85,230.3)
class Licence:
    def __init__(s):s.c=tex('a1_lic',1024,640,lambda g:(licence(g),lic_stamp(g)),'#fffdf5')
    def world(s,t,r):
        r.skyc('#2f6bff','#9fc4ff');day(r,(0,1.2,0),6,sun=(-.35,.7,.8),shade=(.52,.50,.85));P_box(r,T(0,-.05,0),60,.1,30,'#3f7bff',flags=MATTEI);P_box(r,T(0,3,-4),40,9,.2,'#2f6bff')
        for i in range(11):P_box(r,T(-10+i*2,3,-3.86)@RZ(.35),.8,14,.03,'#4a86ff',flags=MATTEI|NOINKI)
        k=back(pr(t,227.2,.38));o=rob(r,T(-1.85,0,0)@RY(FC+.18),suit='race',hands=((lerp(.08,.42,k),lerp(.72,1.25,k),lerp(-.34,-.56,k)),(.08,.72,.34)));h=o['handL'][:3,3]
        if k>0:M=s.M=T(h[0]+.06,h[1]+.02,h[2]+.03)@RZ(.05*math.sin(t*2)+.03)@S(max(k,.01));P_rbox(r,M@T(1.43,.10,.0),2.86,1.80,.05,'#ffffff',.02);P_board(r,M@T(1.43,.10,.035),2.80,1.75,s.c,ds=False);r.draw(mesh('hand',_hand),T(h[0]+.05,h[1]+.0,h[2]+.075)@S(1.35),INK)
        a=ss(pr(t,226.8,3.4));r.cam((lerp(-.9,.05,a),lerp(1.35,1.5,a),lerp(4.6,3.95,a)),(lerp(-.6,-.12,a),1.42,0),42)
    def over(s,t,g,r):
        if t>228.7:g.bubble('Wait, how?',1590,130,82,back(pr(t,228.74,.2)),(330,-60),YEL,rot=3)
        if t>229.3:
            p=r.project(xf(s.M@T(1.43,.10,.04),(-.275,-.425,0)));k=pr(t,229.4,.4);g.stroke([(p[0]-74,p[1]+4),(p[0]-34,p[1]-46),(p[0]+52,p[1]-42),(p[0]+84,p[1]+6),(p[0]+26,p[1]+48),(p[0]-58,p[1]+38),(p[0]-78,p[1]-12)],RED,14,k)
def ridecar(b):
    """coin-ride racer: open tub (floor, sides, back), closed nose, black wings"""
    b.box(1.5,.06,.70,T(-.05,.05,0),'A',GLOSS);[b.box(.98,.40,.06,T(-.30,.24,q*.35),'A',GLOSS,.02) for q in(-1,1)];b.box(.10,.62,.76,T(-.80,.34,0)@RZ(.12),'A',GLOSS,.03);b.box(.06,.30,.50,T(-.735,.50,0)@RZ(.12),'B',0,.02)
    b.loft([_ring2(.38,.02,.46,.20),_ring2(.34,.03,.50,.62),_ring2(.20,.04,.36,1.05),_ring2(.12,.05,.26,1.28)],'A',GLOSS);b.box(.34,.04,1.24,T(1.30,.07,0),'B',GLOSS,.01);[b.box(.38,.20,.04,T(1.30,.14,q*.62),'B',GLOSS,.01) for q in(-1,1)]
    b.box(.30,.05,1.16,T(-1.02,.98,0)@RZ(-.15),'B',GLOSS,.01);[b.box(.40,.46,.04,T(-1.0,.86,q*.58),'B',GLOSS,.01) for q in(-1,1)];b.box(.10,.60,.08,T(-.96,.66,0),'B');b.box(.30,.10,.50,T(-.92,.36,0),'B')
def _ring2(w,y0,y1,x):return [(x,y0,w),(x,y0+(y1-y0)*.6,w),(x,y1,w*.62),(x,y1,-w*.62),(x,y0+(y1-y0)*.6,-w),(x,y0,-w)]
@scene(230.3,233.05)
class Ride:
    """his complete single-seater experience: a coin-operated ride outside a supermarket"""
    def world(s,t,r):
        r.skyc('#ffb0d8','#fff0c8');day(r,(0,1,0),6,sun=(-.45,.75,.65),shade=(.62,.50,.74));P_box(r,T(0,-.05,0),60,.1,30,'#c9b8ff',flags=MATTEI);P_box(r,T(0,3,-3),40,8,.2,'#ff8a5c');P_box(r,T(-.4,1.7,-2.86),6.2,2.5,.06,'#9fe4ff');[P_box(r,T(x,1.7,-2.8),.08,2.5,.06,'#ffffff') for x in(-3.5,-1.4,.6,2.7)]
        for i in range(12):P_box(r,T(-6.6+i*1.2,3.35,-2.3)@RX(.45),1.2,.06,1.35,['#ffffff',RED][i%2])
        rk=.13*math.sin((t-230.3)*5.2);P_rbox(r,T(0,.22,0),2.1,.44,1.1,YEL,.08);P_cyl(r,T(0,.42,0),.13,.32,INK);M=T(0,.62,0)@RY(-.42)@RZ(rk);r.draw(mesh('a1_ride',ridecar),M,RED,'#17151d','#ffffff',id=226)
        for x_ in(-.66,.72):
            for z_ in(-.52,.52):r.draw(WF(),M@T(x_,.10,z_)@S(.60)@RZ(-(t*3)),'#ffffff','#30303a',TYRE['soft'],id=227)
        decal(r,M@T(.78,.485,0)@RY(PI/2)@RX(-PI/2+.10),.44,.30,sign('16','#ffffff',RED,256,170));[decal(r,M@T(-.18,.27,sg*.386)@RY(0 if sg>0 else PI),.42,.24,sign('16',INK,'#ffffff',256,150)) for sg in(-1,1)]
        # he sits in the tub: legs inside the nose, both hands on a wheel that is on a column
        rob(r,M@T(-.30,.13,0),suit='tux',hip=(0,.11,0),feet=((.64,-.02,-.10),(.64,-.02,.10)),knee=((.3,.35,-.05),(.3,.35,.05)),hands=((.50,.60,-.125),(.50,.60,.125)));W_=M@T(.235,.735,0)@RZ(-.35);r.tube([xf(M,(.50,.42,0)),xf(W_,(0,0,0))],.028,INK);r.draw(mesh('a1_mwheel',lambda b:(b.torus(.13,.024,RZ(PI/2),INK),b.box(.02,.03,.24,None,INK),b.box(.02,.24,.03,None,INK))),W_,INK)
        P_rbox(r,T(2.18,.62,.15),.36,1.24,.36,BLUE,.04);P_screen(r,T(2.18,.95,.34),.30,.22,sign('1 COIN',INK,YEL,256,190));cq=pr(t,230.4,.3);cq<1 and P_cyl(r,T(2.18,1.75-.45*cq,.2)@RX(PI/2)@RY(t*9),.08,.02,YEL)
        # a small queue
        fig(r,T(-2.05,0,.55)@RY(-.25)@S(.72),mood='angry',outfit='team',c1=TEAL,c2='#ffffff',legs='#3a4a9a',hair='puff',hairc='#3a2618',skin=2,hands=((.22,1.02,-.05),(.22,1.0,.08)),hr=(.2,.16,0));P_sphere(r,T(-2.35,2.35+.05*math.sin(t*2),.3)@S(1,1.15,1),.26,RED);r.tube([(-2.35,2.08,.3),(-2.2,1.4,.42),(-2.1,.8,.62)],.008,INK)
        fig(r,T(-2.85,0,.1)@RY(-.1)@S(.66),mood='sleepy',outfit='team',c1=PINK,c2='#ffffff',legs='#5a3fb0',hair='long',hairc='#a06a3a',skin=3)
        a=ss(pr(t,230.2,2.8));r.cam((lerp(.9,-.75,a),lerp(1.2,1.45,a),lerp(4.6,4.0,a)),(-.25,1.28,0),44)
    def over(s,t,g,r):g.bubble("He's never driven a Formula 3 car in his LIFE.",1500,215,54,back(pr(t,230.42,.22)),(400,-60),YEL,maxw=560,rot=2)
trans(233.05,'whip',.3)
@scene(233.05,235.25)
class Monk2:
    """lotus on a stack of tyres; he and the stack rise politely and a car drives through underneath"""
    def world(s,t,r):
        u=t-233.05;r.skyc('#7c5cff','#ffd0a8','#ffd0a8',sun=True,sund=(.1,.22,-.95),sunsize=.17,sunc='#fff3c0');r.light(sun=(-.45,.65,.65),shade=(.58,.50,.92),center=(0,1,0),radius=8);r.fog('#ffd0c0',95,.9);r.draw(s.m,I4,'#8a7be0','#ffffff')
        P_cyl(r,T(0,-1.2,0),4.6,1.2,'#ffffff');P_cyl(r,T(0,-6,0),4.2,4.8,'#b08fd8')
        L_=1.02*back(pr(t,233.70,.36),1.1)*(1-bounce(pr(t,234.82,.36)));up=[L_+.03*i*pr(t,233.8,.3)*(t<234.9) for i in range(3)]
        for i in range(3):r.draw(WR(),T(0,.21+i*.42+up[i],0)@RY(i*.7+(pr(t,233.7,1.2))*(3 if i%2 else -3))@RX(PI/2),'#ffffff','#30303a',[RED,YEL,'#ffffff'][i])
        lev=1.27+.30+.03*math.sin(t*1.9)+L_;rob(r,T(0,lev-.30,0)@RY(FC+.12),hip=(0,.36,0),feet=((.36,.10,.26),(.36,.10,-.26)),knee=((.6,.1,-1.4),(.6,.1,1.4)),hands=((.36,.62,-.42),(.36,.62,.42)),elbow=((-.2,-.3,-1),(-.2,-.3,1)))
        cx=lerp(9.5,-9.5,pr(t,233.80,1.05));car(r,T(cx,.02,0)@RY(PI)@S(.62),'FER',16,driver=None,dist=t*30,tyre='soft')
        for i in range(16):
            q=pr(t,234.06,.75);b=i*PI/8+t*.6;0<q<1 and P_sphere(r,T(math.cos(b)*(.5+1.5*eo(q)),lev+.12,-math.sin(b)*(.5+1.5*eo(q))),.10*(1-q)+.005,YEL,flags=UNLIT|NOSHADOW)
        for i in range(14):P_smoke(r,(cx+2.1+i*.42,.18+.05*i,(rnd(i)-.5)*.7),(.12+.045*i)*(1-i/15)*1.5+.01,'#ffffff',i) if 233.8<t<234.85 else None
        for i in range(20):P_sphere(r,T(-5+rnd(i,1)*10+math.sin(t+i)*.3,4.5-(t*.7+rnd(i,3)*5)%5,-3+rnd(i,2)*6),.035+.03*rnd(i,5),'#ffffff',flags=NOSHADOW|NOINKI)
        b=lerp(.35,-.12,ss(u/2.2));r.cam((math.sin(b)*6.4,1.25,math.cos(b)*6.4-.3*u),(-.55,1.92,0),42)
    def __init__(s):
        def mt(b):
            for k in range(26):
                a=k*2.4;R=26+rnd(k)*34;h=14+rnd(k,2)*20;x,z=math.cos(a)*R,-abs(math.sin(a))*R-12;n=7;rr=h*.62;P=[(x+math.cos(q*2*math.pi/n)*rr*(1+.25*rnd(q,k)),z+math.sin(q*2*math.pi/n)*rr*(1+.25*rnd(q,k))) for q in range(n)];M_=[(x+(p-x)*.42,z+(q-z)*.42) for p,q in P]
                for i in range(n):
                    j=(i+1)%n;v=[(P[i][0],-4,P[i][1]),(P[j][0],-4,P[j][1]),(M_[j][0],h*.55+rnd(j,k)*2,M_[j][1]),(M_[i][0],h*.55+rnd(i,k)*2,M_[i][1]),(x,h,z)];b.tris(v,[(0,2,1),(0,3,2)],'A');b.tris(v,[(3,4,2)],'B')
                    b.tris(v,[(0,1,2),(0,2,3)],'A');b.tris(v,[(3,2,4)],'B')
        s.m=mesh('a1_himal',mt)
    def over(s,t,g,r):g.monk(t,233.1,2,370,300,1.95)
# ============================================================ 235.25  the forgery
@scene(235.25,241.1)
class Forge:
    """a laser hidden in a tyre pressure gauge burns a fake licence on a drafting board"""
    def __init__(s):
        s.pp=sign('PAPERWORK',RED,'#fffdf5',512,128);s.st=sign('100% REAL','#ffffff',GREEN,512,128)
        s.di=tex('a1_dial',256,256,lambda g:(g.circle(128,128,124,INK),g.circle(128,128,106,'#fffdf5'),[g.line(128+math.cos(a)*78,128+math.sin(a)*78,128+math.cos(a)*98,128+math.sin(a)*98,RED if a>5.4 else INK,9) for a in np.linspace(2.5,6.9,9)],g.text('TYRE',128,186,34,INK,al='c')))
        s.key=None
    ROW=((14,150),(150,335),(335,512),(512,630))
    def paper(s,k,stamp=0.):
        def f(g):
            for i,(y0,y1) in enumerate(s.ROW):
                q=cl((k-i/4)*4)
                if q>0:
                    with g.clip(skia.Path().addRect(skia.Rect.MakeXYWH(0,y0-(14 if i==0 else 0),1024*q,y1-y0+(24 if i in(0,3) else 0)))):licence(g)
            if stamp>0:lic_stamp(g,stamp)
        return texlive('a1_forged',1024,640,f,'#fffdf5')
    def world(s,t,r):
        r.skyc('#12a89a','#9ff0e0');r.light(sun=(-.4,.75,.7),sunc=(1.05,1.0,.96),shade=(.48,.50,.82),rim=.25,rimc=(1,.8,.5),center=(0,1.1,0),radius=6);P_box(r,T(0,-.05,0),40,.1,20,'#0d7f8a',flags=MATTEI);P_box(r,T(0,3,-2.6),30,8,.2,'#16b5a6')
        # pegboard of disguised gadgets
        P_box(r,T(0,2.3,-2.44),7.6,2.6,.08,'#ffc21a');[P_sphere(r,T(-3.4+i*.62,1.25+j*.42,-2.40),.028,'#c98a00',flags=NOSHADOW) for i in range(12) for j in range(6)]
        r.draw(WF(),T(-1.75,2.75,-2.15),'#fff','#7fe9ff',YEL);rduck(r,T(2.0,2.55,-2.15)@RY(FC)@S(1.1));P_box(r,T(2.0,2.52,-2.2),.8,.06,.35,'#8a4f2a');fish(r,T(3.05,2.9,-2.2)@RZ(.2)@S(.85));r.draw(hs_mesh(),T(-.75,2.9,-2.25)@RY(FC)@S(1.4),RED);P_cyl(r,T(3.1,1.85,-2.2),.16,.42,'#e9edf5');P_box(r,T(3.1,1.82,-2.2),.8,.06,.35,'#8a4f2a')
        P_box(r,T(1.3,.86,.10),4.0,.10,1.25,'#d9854a');P_box(r,T(1.3,.42,.45),3.8,.78,.10,'#a55a2a');[P_box(r,T(x,.42,.52),.9,.55,.04,'#c97040') for x in(.1,1.3,2.5)]
        # drafting board + paper
        k=pr(t,237.75,2.05);lift=eio(pr(t,240.2,.35));B=T(.62,1.42,.28)@RX(-.42);W_,H_=1.52,.95
        if lift<=0 or 1:Bd=T(.62,1.42,.28)@RX(-.42);P_rbox(r,Bd@T(0,-.02,-.06),1.66,1.14,.07,'#8a4f2a',.02);P_box(r,T(.62,1.12,-.05),.08,.55,.08,INK)
        P_board(r,B@T(0,0,.012 if lift<=0 else .012),W_,H_,s.paper(k,stampk(t,240.55)))
        # Robert with the gauge
        yy=s.ROW;i=min(3,int(k*4));q=k*4-i if k<1 else 1.;sw=.5+.5*math.sin(t*34);py=lerp(*yy[i],sw);pt=xf(B,((q-.5)*W_,(.5-py/640)*H_,.02));on=0<k<1
        sh=eio(pr(t,237.0,.35))*(1-lift);o=rob(r,T(-1.22,0,.12)@RY(lerp(FC+.35,-.62,sh)),hands=((lerp(.36,.66,sh),lerp(1.05,1.46,sh)+.05*(q-.5)*on,lerp(-.22,-.05,sh)),(.08,.74,.34)))
        h=o['handL'][:3,3];ax=pt-h;ax/=np.linalg.norm(ax);G_=T(h[0]+.05,h[1]+.12,h[2]+.12);P_cyl(r,G_@RX(PI/2)@T(0,-.03,0),.155,.07,RED);P_board(r,G_@T(0,0,.045),.28,.28,s.di,ds=False);nd=lerp(-.4,2.6,k)+.1*math.sin(t*30)*on;P_box(r,G_@T(0,0,.055)@RZ(1.9-nd)@T(.045,0,0),.10,.016,.01,RED);P_sphere(r,G_@T(0,0,.055),.017,INK)
        tip=G_[:3,3]+np.array([.20,-.05,.0]);r.tube([G_[:3,3]+np.array([.12,-.03,0]),tip],.032,'#d5dbe6')
        if on:
            r.tube([tip,pt],.022,'#ff2f4f',flags=UNLIT|NOSHADOW);r.tube([tip,pt],.009,'#ffffff',flags=UNLIT|NOSHADOW);sparks(r,t,pt,12,YEL,5,.42,3,.022)
        for i_ in range(10):
            z=(t*.9+i_/10)%1
            if 237.9<t<240.9:P_smoke(r,(pt[0]-.05+.08*math.sin(i_*2+t),pt[1]+.05+z*.95,pt[2]-.05),(.035+.085*z)*(1-z*.6)*(1-pr(t,240.3,.5))+.002,mixc('#ffffff','#b9a8d8',z),i_)
        # paperwork thumps down, assistants with goggles
        pk=pr(t,236.32,.18);[P_box(r,T(2.35+.03*math.sin(i_*3),.93+i_*.052+(1-ei(pk))*2.6,.28)@RY(.10*math.sin(i_*2.3)),.72,.05,.56,['#fffdf5','#ffe9c0'][i_%2]) for i_ in range(9)] if pk>0 else None
        if pk>0:P_screen(r,T(2.35,1.16+(1-ei(pk))*2.6,.62),.70,.20,s.pp,frame='#ffffff')
        for i_,(x,sg) in enumerate([(1.75,.6),(2.75,-.8)]):
            f_=fig(r,T(x,0,-1.25)@RY(FC+sg*.30),mood=['happy','grin'][i_] if t<237.75 else 'shock' if t<240.3 else 'happy',outfit='suit',c1='#ffffff',c2=TEAL,legs='#ffffff',skin=[1,3][i_],hair=['bald','puff'][i_],hairc='#cfcfd6',hr=(sg*.35,-.12,0),hands=((.12,.72,-.34),(.12,.72,.34)) if t<240.3 else ((.34,1.10,-.05-.12*abs(math.sin(t*11))),(.34,1.10,.05+.12*abs(math.sin(t*11)))));Hh=f_['head'];up_=.0 if t>237.6 else .10;[P_cyl(r,Hh@T(.125,.02+up_,q)@RZ(-PI/2),.052,.045,ORANGE) for q in(-.055,.055)]
        c=spline(t,[(235.1,(2.3,1.75,4.6)),(236.6,(1.3,1.65,4.3)),(237.9,(-.35,1.66,3.3)),(239.3,(.0,1.64,2.95)),(240.1,(.05,1.64,2.85)),(241.4,(.36,1.74,2.45))]);r.cam(c,spline(t,[(235.1,(.9,1.5,-.4)),(236.6,(.6,1.45,0)),(237.9,(-.05,1.44,.2)),(239.3,(.0,1.45,.2)),(240.1,(.06,1.46,.2)),(241.4,(.34,1.44,.2))]),42)
    def over(s,t,g,r):pass
for c_ in [(121.12,'spring',-6),(121.35,'engine_rev',-8),(123.95,'coin',-2),(124.6,'coin',0),(126.3,'engine_pass',-5),(127.22,'cheer',-8),(129.55,'stamp',-6),(130.3,'camera',-10),(132.0,'beep',-4),(132.58,'gasp',-2),(133.7,'whip' if 0 else 'spring',-8),(135.0,'radio_on',-6),(138.0,'balloon',-8),(138.85,'cheer',-6),(139.42,'clank',-3),(140.15,'screech',-5),(141.18,'thud',2),(143.1,'gasp',-7),(148.0,'heartbeat',-3),(149.3,'gong',-12),(151.56,'static',-6),(152.95,'click',-4),(154.05,'trapdoor',0),(154.2,'slide_whistle',-8),(157.52,'glass',-5),(157.86,'boom',-6),(159.45,'impact_gun',-5),(160.05,'impact_gun',-5),(162.75,'thud',-3),(166.35,'roll',-7),(168.2,'roll',-7),(168.9,'creak',-6),(172.4,'engine_pass',-6),(175.75,'cheer',-6),(177.76,'cheer',-2),(178.52,'snap',-2),(182.62,'slide_whistle',-8),(183.12,'splash',0),(186.9,'thunder',-8),(188.95,'typewriter',-9),(193.75,'bell',-6),(196.38,'balloon',0),(197.6,'paper',-4),(202.1,'bell',-9),(208.35,'paper_rip',-5),(209.92,'clink',-1),(212.76,'zip',-5),(213.0,'clink',-9),(213.92,'zip',-5),(214.16,'clink',-8),(215.2,'zip',-5),(215.44,'clink',-7),(216.2,'ratchet',-10),(221.64,'click',2),(223.2,'boom',-10),(225.38,'thud',0),(227.6,'paper',-6),(229.4,'paper',-9),(230.45,'coin',-2),(233.45,'stamp',0),(234.3,'engine_pass',-8),(236.45,'thud',-4),(237.75,'laser',-5),(240.55,'stamp',-1)]:cue(*c_)
