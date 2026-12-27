"""act3 - 431.0 to 605.6 : Silverstone, Austria, Spa, Monza, the results run, 464/464/458"""
from film import *
import kit
PI=math.pi
# ---------------------------------------------------------------- helpers
_MB0=kit.MB
class _UpMB(_MB0):
    """turns flat faces that look down so they look up (Track strips come out upside down)"""
    def build(s):
        V=np.vstack(s.V);F=np.vstack(s.F);N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);b=N[:,1]<-.8*np.linalg.norm(N,axis=1);F[b]=F[b][:,::-1];s.F=[F];s.V=[V];return _MB0.build(s)
class Trk(Track):
    def _chunk(s,*a):
        o=kit.MB;kit.MB=_UpMB
        try:return Track._chunk(s,*a)
        finally:kit.MB=o
ANTS=dict(outfit='race',c1='#eef2f5',c2='#12c6b4',legs='#eef2f5',glove='#1f2a2e',head='ANT')
VERS=dict(outfit='race',c1='#1b2350',c2='#e0303a',legs='#1b2350',glove='#e0303a',head='VER')
HAMS=dict(outfit='race',c1=RED,c2='#fff4df',legs=RED,glove='#1b1b20',head='HAM')
MARS=dict(outfit='team',c1='#ff7a1a',c2='#ffffff',legs='#e0531a')
def road(r,off=0.,w=14.,col=ASPH,kerb=RED,line='#ffffff',M=I4,dash=True):
    """straight road along x (400 m) that scrolls by off metres"""
    def f(b):
        L=200;h=w/2
        def st(z0,z1,y,x0,x1,c,m=MATTE):b.tris([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,2,1),(0,3,2)],c,m)
        st(-h,h,0,-L,L,'A')
        for z in(-h,h-.25):st(z,z+.25,.012,-L,L,'C',NOINK)
        for i in range(-50,50):
            for z in(-h-1.1,h):st(z,z+1.1,.03,i*4,i*4+2,'B');st(z,z+1.1,.03,i*4+2,i*4+4,'#ffffff')
        if dash:
            for i in range(-25,25):st(-.12,.12,.014,i*8,i*8+3.4,'C',NOINK)
    r.draw(mesh(f'a3_road{w}{dash}',f),M@T(-(off%8),0,0),col,kerb,line,id=250)
def _fans(k,cols):
    def f(b):
        for i in range(8):
            for j in range(8):
                n=i*8+j+k*70;x=(i-3.5)*.78+(rnd(n,1)-.5)*.35;z=(j-3.5)*.78+(rnd(n,2)-.5)*.35;c=cols[int(rnd(n,3)*len(cols))];h=.92+.16*rnd(n,4)
                b.box(.34,.62*h,.46,T(x,1.02*h,z),c);b.sphere(.17,T(x,1.52*h,z),kit.SKIN[int(rnd(n,5)*5)],0,7,5);b.box(.3,.72,.4,T(x,.36,z),'#2b2c44')
                if rnd(n,6)>.45:
                    for s in(-1,1):b.box(.1,.55,.1,T(x,1.5*h,z+s*.27)@RX(s*.35),c)
                if rnd(n,7)>.6:b.box(.36,.07,.36,T(x,1.67*h,z),[RED,YEL,'#ffffff'][n%3])
    return f
TIF=(RED,RED,'#c4161d',RED,YEL,'#ffffff','#ff5a4a')
MIXC=(RED,BLUE,YEL,'#ffffff',TEAL,ORANGE)
def fans(r,M,k=0,cols=TIF,key='tif'):r.draw(mesh(f'a3_fans{key}{k%3}',_fans(k%3,cols)),M)
def fansL(r,M,k=0,cols=TIF):
    def f(b):
        for i in range(8):
            for j in range(8):n=i*8+j+(k%2)*70;x=(i-3.5)*.78+(rnd(n,1)-.5)*.35;z=(j-3.5)*.78+(rnd(n,2)-.5)*.35;b.box(.4,1.3,.5,T(x,.65,z),cols[int(rnd(n,3)*len(cols))]);b.box(.28,.3,.28,T(x,1.5,z),kit.SKIN[int(rnd(n,5)*5)])
    r.draw(mesh(f'a3_fansL{k%2}',f),M)
def rain(g,t,n=90,ang=.22,c='#dff1ff',a=.75,w=5,L=150,sp=2600):
    for i in range(n):
        q=(t*sp*(.8+.4*rnd(i,1))+rnd(i,2)*1500)%1500-200;x=rnd(i,int((t*sp*(.8+.4*rnd(i,1))+rnd(i,2)*1500)//1500)+9)*2300-200-q*ang;l=L*(.5+rnd(i,3));g.stroke([(x,q),(x-l*ang,q+l)],c,w*(.5+rnd(i,4)*.8),a=a*(.5+.5*rnd(i,5)),smooth=False)
def bolt(g,x,y,x2,y2,seed=0,w=20,c='#ffffff'):
    P=[(lerp(x,x2,i/8)+(rnd(i,seed)-.5)*170*(0<i<8),lerp(y,y2,i/8)) for i in range(9)];g.stroke(P,INK,w+14,smooth=False);g.stroke(P,YEL,w,smooth=False);g.stroke(P,c,w*.45,smooth=False)
def spray(r,M,t,n=14,x=-2.4,sp=1.,col='#e8f7ff',spread=1.,sz=.5,back_=7.,seed=0):
    """rooster tail behind a car"""
    for i in range(n):
        q=(t*2.6*sp+i/n)%1;s=1 if i%2 else -1;p=(x-q*back_,.35+math.sin(q*PI*.62)*1.7*(.6+.6*rnd(i,seed)),s*(.55+q*1.5*spread*rnd(i,seed+3)));P_smoke(r,xf(M,p),(.22+q*.75)*sz*2*(1-q*.55),col,i)
def backdrop(r,fn):
    """2D painted sky behind the 3D (1920x1080)"""
    a=np.zeros((1080,1920,4),np.uint8);a[...,3]=255;g=G(a);fn(g);g.sf.flushAndSubmit();r.sky=a
def cuffarm(r,a,e,h,M=None,col=RED,rad=.06,cuff=None):
    r.tube([a,tuple(lerp(x,y,.5) for x,y in zip(a,e)),e,tuple(lerp(x,y,.5) for x,y in zip(e,h)),h],[rad*1.15,rad*1.1,rad,rad*.92,rad*.85],col,M)
def _glv(c,th=0.):
    """glove: fingers along +x, palm down, thumb towards +z (a LEFT hand). c=curl per finger"""
    def f(b):
        b.box(.105,.05,.105,T(.05,0,0),'A',0,.02);b.lathe([(0,-.05),(.046,-.05),(.05,.03),(0,.03)],14,'B',0,T(-.02,0,0)@RZ(-PI/2));b.box(.05,.012,.07,T(.05,.027,0),'C',0,.005)
        for k in range(4):
            z=-.039+k*.026;p=np.array([.095,.004,z]);a=0;P=[p.copy()];cu=c[k] if isinstance(c,(tuple,list)) else c
            for s in range(3):a-=cu;p=p+np.array([math.cos(a),math.sin(a),0])*[.034,.028,.022][s]*(1.0 if k not in(0,) else .85);P.append(p.copy())
            b.tube([tuple(q) for q in P],[.0165,.0165,.0155,.012],'A',seg=8)
        q=lerp(0,1,th);b.tube([(.02,-.005,.045),(.05,-.012-.02*q,lerp(.075,.065,q)),(lerp(.085,.095,q),-.012-.045*q,lerp(.095,.03,q))],[.02,.019,.014],'A',seg=8)
    return f
GP={'flat':(.05,0.),'grip':(1.05,1.),'half':(.45,.4),'point':((1.2,1.2,1.2,.03),1.)}
def glove(r,M,pose='flat',right=False,s=1.,col='#1b1b20',cuff=RED,strap='#fff4df',id=None):
    c,th=GP[pose];r.draw(mesh('a3_glv'+pose,_glv(c,th)),M@S(s)@(S(1,1,-1) if right else I4),col,cuff,strap,id=id)
def helm2(g,x,y,s,shell='#1b1b20',trim='#34343f',visor='#0c0c12',glint='#7fe9ff',stripe=None,rot=0,ink=None):
    """2D front view of a crash helmet, s = half height in px"""
    ink=ink or max(3,s*.06)
    with g.at(x,y,s/100,rot):
        i=ink*100/s;P=g.smooth([(-78,20),(-80,-30),(-56,-82),(0,-100),(56,-82),(80,-30),(78,20),(66,66),(40,94),(0,100),(-40,94),(-66,66)],True);g.poly(P,shell,ink=i)
        with g.clip(P):
            if stripe:g.rect(-16,-110,32,72,stripe)
            g.poly([(20,-110),(110,-110),(110,110),(44,110),(66,40),(62,-40)],'#000000',.22);g.dots(24,-100,90,200,'#000000',9,0,.8,.35,'h')
            g.poly(g.smooth([(-74,-22),(0,-34),(74,-22),(76,14),(56,30),(0,36),(-56,30),(-76,14)],True),visor,ink=i*.8)
            g.poly([(-58,-15),(-26,-21),(-34,20),(-52,16)],glint);g.poly([(-18,-22),(-10,-23),(-18,23),(-26,22)],glint)
            g.rect(-34,58,68,16,trim,1,6);[g.rect(-26+k*20,62,12,8,'#000000',.55,2) for k in range(3)]
        g.poly(P,None,ink=i)
def wheelprop(r,W,sc,body='#3b3d52',grip='#24222b'):
    P_rbox(r,W@T(0,0,-.03),.50,.30,.07,body,.02)
    for x in(-1,1):r.tube([(x*.24,.17,-.02),(x*.32,.16,0),(x*.345,0,0),(x*.32,-.17,0),(x*.24,-.18,-.02)],[.03,.042,.046,.042,.03],grip,W);r.tube([(x*.31,.13,-.045),(x*.40,.10,-.05),(x*.42,.02,-.05)],.016,YEL,W)
    P_screen(r,W@T(0,.075,.012),.23,.115,sc,glow=False,depth=.02)
    for i,(x,y,c) in enumerate([(-.19,.1,GREEN),(.19,.1,BLUE),(-.19,.02,YEL),(.19,.02,ORANGE),(-.19,-.07,PINK),(.19,-.07,TEAL)]):P_cyl(r,W@T(x,y,.005)@RX(PI/2),.020,.022,c)
def ribbon(name,P,w=3.,road=ASPH,kerb=(RED,'#ffffff'),line='#ffffff',edge=.35,y=.0,base=None):
    """closed road along dense points P [(x,z)]; base=(extra_width,colour,drop) adds a slab under it"""
    def f(b):
        Q=np.array(P,float);n=len(Q);D=np.roll(Q,-1,0)-np.roll(Q,1,0);D/=np.linalg.norm(D,axis=1)[:,None];N=np.c_[-D[:,1],D[:,0]]
        def st(a,c,yy,col,mt=MATTE):
            A,B=Q+N*a,Q+N*c;v=np.vstack([np.c_[A[:,0],np.full(n,yy),A[:,1]],np.c_[B[:,0],np.full(n,yy),B[:,1]]]);fc=[];cc=[]
            for i in range(n):
                j=(i+1)%n;q=col(i) if callable(col) else col
                if q is None:continue
                fc+=[(i,i+n,j+n),(i,j+n,j)];cc+=[q,q]
            b.tris(v,fc,cc,mt)
        h=w/2
        if base:st(-h-base[0],h+base[0],y-.06,base[1])
        st(-h,h,y,road);st(-h-edge,-h,y+.02,lambda i:kerb[(i//3)%2]);st(h,h+edge,y+.02,lambda i:kerb[(i//3)%2]);st(-.05*w/3,.05*w/3,y+.012,lambda i:line if i%6<3 else None,NOINK)
    if name not in kit._cache:
        o=_UpMB();f(o);kit._cache[name]=o.build()
    return kit._cache[name]
class Path2:
    """closed smooth path through control points"""
    def __init__(s,pts,n=360,it=3):
        P=np.array(pts,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))];x=np.arange(n)*d[-1]/n;Q=np.r_[P,P[:1]];C=np.c_[np.interp(x,d,Q[:,0]),np.interp(x,d,Q[:,1])]
        for _ in range(it):k=np.hanning(11);k/=k.sum();C=np.stack([np.convolve(np.r_[C[-5:,j],C[:,j],C[:5,j]],k,'valid') for j in(0,1)],1)
        s.C=C;D=np.linalg.norm(np.roll(C,-1,0)-C,axis=1);s.c=np.r_[0,np.cumsum(D)];s.len=s.c[-1];s.CC=np.vstack([C,C[:1]])
    def P(s,q,lane=0.):
        q%=s.len;f=lambda a:np.array([np.interp(a%s.len,s.c,s.CC[:,j]) for j in(0,1)]);p=f(q);d=f(q+.4)-f(q-.4);d/=np.linalg.norm(d)+1e-9;return p[0]-d[1]*lane,p[1]+d[0]*lane,math.atan2(-d[1],d[0])
    def M(s,q,lane=0.,y=0.):x,z,h=s.P(q,lane);return T(x,y,z)@RY(h)
# ================================================================ SILVERSTONE
trans(431.0,'dots',.4)
@scene(431.0,435.45)
class Tape:
    """the points gap is a real tape measure between the two cars, and it is retracting"""
    G=[(431.0,88),(432.18,60)]   # VER - PAT after round 4 and after round 9 (season.json)
    def __init__(s):
        def tp(g):
            g.fill('#ffd21a')
            for i in range(64):g.line(i*32+16,0,i*32+16,[120,44,70,44][i%4],INK,5)
            for i in range(16):g.text(str(96-i*6),i*128+26,112,64,RED if i%2 else INK,'bar9')
        s.tp=tex('a3_tape',2048,128,tp);s.bd=sign('ROUND 10 · SILVERSTONE','#ffffff','#1f8a4c',1024,128)
    def gap(s,t):
        v=88
        for t0,x in s.G[1:]:v=lerp(v,x,back(pr(t,t0,.26),2.4)) if t>t0 else v
        return v
    def world(s,t,r):
        u=t-431;off=u*62;r.skyc('#1f9bff','#dff6ff','#dff6ff');r.light(sun=(-.35,.8,.6),shade=(.5,.5,.82),center=(4,0,0),radius=17);r.fog('#dff6ff',420,.9);ground(r,'#5fd06a',-.05);road(r,off,13)
        gp=s.gap(t);D=2.6+(gp-60)*.30-1.1*eio(pr(t,434.5,.6));xV=6.4+D
        car(r,T(0,.02,.2),'FER',16,dist=off,tyre='med');car(r,T(xV,.02,.2)@RY(.02*math.sin(t*9)),'RBR',3,dist=off,driver='VER',tyre='med')
        # tape: from his nose to a big tape case bolted to the rear wing
        x0,x1=3.0,xV-3.5;L_=x1-x0
        def tm(b):b.tris([(0,-.5,0),(1,-.5,0),(1,.5,0),(0,.5,0)],[(0,1,2),(0,2,3)],'#ffffff',TEX,None,[(0,1),(1,1),(1,0),(0,0)])
        P_box(r,T((x0+x1)/2,.62,.2),max(L_,.05),.42,.03,'#ffd21a')
        P_screen(r,T((x0+x1)/2,.62,.222),max(L_,.05),.40,s.tp if 0 else s._sub(L_),frame='#ffd21a',depth=.01)
        P_rbox(r,T(xV-3.55,.70,.2),.85,.85,.34,RED,.12);P_cyl(r,T(xV-3.55,.70,.36)@RX(PI/2),.27,.04,'#ffffff');P_box(r,T(3.02,.62,.2),.08,.6,.3,INK)
        P_stand(r,T(34-(off*.9)%110,0,-17),w=44,t=t);P_stand(r,T(-26-(off*.9)%110+110*0,0,-17),w=44,t=t,seed=4);P_stand(r,T(89-(off*.9)%110,0,-17),w=44,t=t,seed=2)
        for i in range(10):P_tree(r,T(((i*17-off)%170)-60,0,-34-(i%3)*6)@S(1.7),['#2f9e55','#46b868'][i%2])
        for i,(x,y,z,q) in enumerate([(-22,22,-70,8),(14,30,-90,12),(44,18,-80,9),(70,32,-95,11),(-55,34,-95,12)]):P_cloud(r,T(x-u*2.2,y,z)@S(q))
        k=ss(u/4.4);zz=lerp(11.5,7.6,k);r.cam((lerp(1.2,1.6,k),lerp(1.0,.8,k),zz),(lerp(5.2,3.7,k),lerp(2.0,1.65,k),0),44,roll=-.03)
    def _sub(s,L_):
        q=max(1,int(round(L_*1.5)));return tex(f'a3_tape{q}',min(2048,128*max(1,q)) if 0 else 1024,64,lambda g:(g.fill('#ffd21a'),[g.line(i*1024/(q*4),0,i*1024/(q*4),[52,20,32,20][i%4],INK,max(2,9/ max(1,q**.5))) for i in range(q*4+1)]))
    def over(s,t,g,r):
        k=eo(pr(t,432.18,.24));v=lerp(88,60,k);hit=(1-pr(t,432.18,.35)) if t>432.18 else 0;hit=max(hit,.55*(1-pr(t,434.62,.3)) if t>434.62 else 0);late=t>432.18
        g.text('GAP TO VERSTAPPEN',1150,150,66,'#ffffff','bar9','c',ink=17);g.slab(f'{v:.0f}',1075,300,280,RED if late else YEL,1+.22*hit,-4,depth=(13,16),ink=22);g.text('PTS',1300,365,104,'#ffffff',ink=20,sh=(7,8))
        g.text('GOING INTO ROUND 10' if late else 'AFTER ROUND 4',1150,470,54,YEL if late else '#ffffff','bar9','c',ink=15)
        gp=s.gap(t);D=2.6+(gp-60)*.30-1.1*eio(pr(t,434.5,.6));xV=6.4+D
        for c,x,big,c1,c2,t0 in(('PAT',.0,'ROBERT · 147',YEL,INK,432.5),('VER',xV+.2,'MAX · 207 · LEADER','#1b2350','#ffffff',432.5)):
            q=back(pr(t,t0,.25));p=r.project((x,1.5,.2));w=g.tw(big,46,'bar9')+44;px=min(max(p[0],w/2+20),1900-w/2)
            if q>0:
                with g.at(px,p[1]-46,q,-2):g.poly([(-16,24),(16,24),(cl((p[0]-px)/1.,-w/2+20,w/2-20),62)],c1,1,6);g.rect(-w/2,-34,w,66,c1,1,8,6,sh=7);g.text(big,0,17,46,c2,'bar9','c')
@scene(435.45,439.0)
class MI6:
    """a guarded button on the steering wheel nobody told the engineers about"""
    def __init__(s):
        s.lb=tex('a3_mi6',256,128,lambda g:(g.text('MI6',128,72,76,'#ffffff',al='c'),g.text('MOVE',128,118,44,YEL,'bar9','c')),'#24222b');s.sc=tex('a3_whs',512,256,lambda g:(g.fill('#0e3b2c'),g.text('P1',36,120,120,'#7dffb0'),g.text('LAP 47',250,90,64,'#ffffff','bar9'),g.text('ENGINEER: ???',40,220,54,YEL,'bar9')))
    def world(s,t,r):
        u=t-435.45;r.skyc('#e8252b','#ff8a5c');r.light(sun=(-.4,.75,.65),shade=(.5,.42,.74),center=(0,0,0),radius=1.4,rim=.4);sh=.004*noise(t*18,1);W=T(sh,.004*noise(t*16,2),0)
        P_box(r,T(0,-.62,-.75),3,1.6,.1,'#c4161d');P_rbox(r,T(0,-.42,-.35),1.5,.3,.9,'#24222b',.08)
        P_rbox(r,W@T(0,0,-.03),.50,.30,.07,'#3b3d52',.02)
        for x in(-1,1):r.tube([(x*.24,.17,-.02),(x*.32,.16,0),(x*.345,0,0),(x*.32,-.17,0),(x*.24,-.18,-.02)],[.03,.042,.046,.042,.03],'#24222b',W);r.tube([(x*.31,.13,-.045),(x*.40,.10,-.05),(x*.42,.02,-.05)],.016,YEL,W)
        P_screen(r,W@T(0,.075,.012),.23,.115,s.sc,glow=True,depth=.02)
        for i,(x,y,c) in enumerate([(-.19,.1,GREEN),(.19,.1,BLUE),(-.19,.02,YEL),(.19,.02,ORANGE),(-.19,-.07,PINK),(.19,-.07,TEAL)]):P_cyl(r,W@T(x,y,.005)@RX(PI/2),.020,.022,c)
        # guarded button
        B=W@T(0,-.075,.012);P_box(r,B,.20,.135,.02,YEL);[P_box(r,B@T(-.085+i*.034,sg*.058,.0101)@RZ(-.6),.012,.026,.002,INK,flags=NOINKI) for i in range(6) for sg in(-1,1)];pd=pr(t,438.40,.07);P_cyl(r,B@T(.0,0,.008)@RX(PI/2),.040,.036-.022*pd,RED)
        op=eio(pr(t,436.95,.35));C_=B@T(0,.062,.030)@RX(-op*1.95)@T(0,-.060,.022);P_box(r,C_,.15,.118,.014,'#ff5a4a',id=77);P_screen(r,C_@T(0,0,.010),.135,.085,s.lb,frame='#24222b',depth=.004)
        # left hand holds the wheel, right hand comes down and presses
        glove(r,W@T(-.335,.03,.075)@RZ(-.15)@RY(0)@T(-.04,0,0)@RX(PI/2),'grip',False,1.35);cuffarm(r,(-.42,-.62,.46),(-.60,-.32,.30),(-.42,.02,.10),W)
        k=eio(pr(t,436.3,.6));k2=eio(pr(t,438.0,.35));p=np.array([lerp(.42,.13,k),lerp(-.5,.01,k),.16]);d=look((0,0,0),(-.42,.52,-.62),(0,.2,1))
        if op>0:p=p+np.array([0,.05*op,0.02])
        tip=d[:3,:3]@np.array([.255,.0,-.052]);q=np.array([0,-.075,.062])-tip;p=p+(q-p)*k2;p=p+d[:3,0]*(-.05*(1-pr(t,438.32,.08))*k2-.02*0+.022*pd)
        G_=T(*p)@d;glove(r,G_,'point',True,1.35);h=xf(G_,(-.05,0,0));cuffarm(r,(.62,-.85,.62),tuple((np.array([.60,-.62,.50])+h)/2+np.array([.10,-.02,.05])),tuple(h),None)
        k=ss(u/3.4);r.cam((lerp(-.26,.05,k),lerp(.30,.14,k),lerp(.98,.60,k)),(0,lerp(-.02,-.05,k),0),38,roll=lerp(-.08,.04,k))
    def over(s,t,g,r):
        if t>437.14:g.slab('CLASSIFIED',385,880,96,YEL,stampk(t,437.64) if t>437.64 else 0,5)
        if t>438.42:
            k=pr(t,438.42,.5)
            for i in range(3):q=cl(k*1.4-i*.18);q>0 and g.circle(960,600,120+q*900,None,1-q,26*(1-q)+1,YEL)
trans(439.0,'whip',.3)
@scene(439.0,444.15)
class Leading:
    """leading at home, yellow helmet glued to his gearbox"""
    def __init__(s):s.tk=Trk('gb-1948',width=14)
    def world(s,t,r):
        u=t-439;q=900+u*58;tk=s.tk;r.skyc('#0f8bff','#d9f7ff','#d9f7ff');r.light(sun=(-.5,.75,.4),shade=(.48,.5,.84),radius=15);r.fog('#d9f7ff',480,.9);ground(r,'#4fc862',-.12)
        gp=lerp(9.5,7.0,ss(u/4));M=tk.M(q,.2);H=tk.M(q-gp,.2+.9*math.sin(t*2.2)*pr(t,442.4,.8));tk.draw(r,q,520,140,grass='#5fd06a',wall=(13,1.0,['#1f5fd8','#ffffff',RED],'#ffffff'))
        car(r,M,'FER',16,dist=q,tyre='med');car(r,H@RY(.05*math.cos(t*2.2)*pr(t,442.4,.8)),'FER',44,dist=q,driver='HAM',tyre='soft',cols=('#e0202a','#ffc21a','#fff4df'))
        for i in range(-4,9):
            qq=(math.floor(q/40)+i)*40
            for sg in(-1,1):P_stand(r,tk.M(qq,sg*24)@RY(0 if sg<0 else PI),w=30,t=t+i,seed=i%3) if (int(qq/40)+sg)%4==0 else P_tree(r,tk.M(qq+8,sg*(24+rnd(qq,1)*8))@S(1.6+rnd(qq)),['#2f9e55','#46b868'][int(qq/40)%2])
        c0=tk.at(q)
        for i,(a,y,d,z) in enumerate([(2.6,30,110,13),(3.1,42,130,16),(3.7,28,115,12),(-.2,38,140,15),(.6,30,120,12)]):P_cloud(r,T(c0[0]+math.cos(a+c0[2])*d,y,c0[1]-math.sin(a+c0[2])*d)@S(z))
        # camera: from ahead-low, swings round to put Lewis big
        k=eio(pr(t,441.9,1.0));c=(lerp(6.2,-1.6,k),lerp(.75,1.9,k),lerp(3.3,3.2,k));g_=(lerp(-1.4,-gp+.8,k),lerp(1.45,1.0,k),0);r.cam(xf(M,c),xf(M,g_),lerp(44,40,k),roll=lerp(.05,-.03,k))
    def over(s,t,g,r):
        k=back(pr(t,440.45,.35))*(1-ei(pr(t,442.35,.25)))
        if k>0:
            with g.at(1560,330+(1-k)*-700,1,4+2*math.sin(t*5)):
                g.rect(-30,-900,60,700,'#8b8f99',1,0,7);g.rect(-215,-215,430,470,'#24222b',1,20,9,sh=14);g.text('P1',0,-90,120,YEL,al='c');g.text('LAPS',-170,20,60,'#ffffff','bar9');sc=1+.5*(1-pr(t,440.58,.25))*(t>440.58)
                with g.at(0,150,sc):g.text('5' if t>440.58 else '6',0,62,210,RED if t>440.58 else '#ffffff',al='c')
        if t>442.6:g.name(t,442.64,443.95,'LEWIS HAMILTON','right behind him',1830,150,YEL,'r')
@scene(444.15,447.55)
class Radio:
    """left glove negotiates with right glove"""
    def world(s,t,r):
        u=t-444.15;off=u*62;r.skyc('#1f9bff','#dff6ff','#dff6ff');r.light(sun=(.5,.8,.35),shade=(.5,.48,.8),center=(.3,1,0),radius=3.2,rim=.3);r.fog('#dff6ff',300,.8);ground(r,'#5fd06a',-.05);road(r,off,13)
        car(r,T(0,.02,0),'FER',None,dist=off)
        for i in range(12):P_tree(r,T(-((i*13+off)%156)-8,0,(-1 if i%2 else 1)*(13+rnd(i)*8))@S(1.8),['#2f9e55','#46b868'][i%2])
        for x,y,z,q in [(-90,26,-34,10),(-95,34,20,12),(-90,20,50,9)]:P_cloud(r,T(x,y,z)@S(q))
        dn=eio(pr(t,446.42,.2))*(1-eio(pr(t,446.66,.24)));shk=eio(pr(t,446.66,.28));sk=math.sin((t-446.95)*22)*.035*(t>446.95)
        for sg,kk in((-1,0),(1,1)):
            talk=max(0,math.sin(t*17))*.03*((t<445.6) if sg<0 else (445.75<t<446.4));up_=eo(pr(t,444.2+.12*kk,.3))
            p0=np.array([.52,lerp(.7,1.47,up_)+talk,sg*.52]);p1=np.array([.80+sg*.035,1.40+sk,sg*.235]);p=p0+(p1-p0)*shk;p[1]-=dn*.5
            if shk<=0:G_=T(*p)@RY(sg*.35)@RZ(PI/2-.1)@RX(sg*.2)
            else:G_=T(*p)@RY(sg*PI/2*shk+(sg*.35)*(1-shk))@RZ((PI/2-.1)*(1-shk))@RX(PI/2*shk*(1 if sg<0 else -1)*-1)
            glove(r,G_,'half' if shk>0 else 'grip',sg>0,1.75,'#3d3f50',RED,[BLUE,YEL][kk]);h=xf(G_,(-.09,0,0));e=np.array([.34,.98,sg*.62]);cuffarm(r,(.05,.86,sg*.26),tuple(e),tuple(h),None,rad=.075)
            if shk<=0:
                H=T(p[0]+.03,p[1]+.09,p[2]-sg*.045)@RZ(.08);P_rbox(r,H,.075,.30,.12,[BLUE,YEL][kk],.02);P_cyl(r,H@T(0,.14,sg*.03),.012,.2,INK);P_box(r,H@T(.04,.05,0),.006,.09,.08,'#24222b');P_sphere(r,H@T(.035,-.06,0),.02,RED if talk>0 else '#7a1f2b',flags=UNLIT)
        k=ss(u/3.4);r.cam((lerp(3.1,2.45,k),lerp(1.95,1.72,k),lerp(.5,-.12,k)),(.2,1.22,0),38,roll=.02*math.sin(t*2))
    def over(s,t,g,r):
        if 444.72<t<446.4:g.bubble('Robert, let him past.',420,260,66,back(pr(t,444.75,.22)),(110,130),maxw=430)
        if 445.7<t<446.6:g.bubble('Copy, Robert.',1490,250,66,back(pr(t,445.75,.2)),(-110,130),maxw=420)
        if t>446.9:
            for i in range(10):a=i/10*6.28+.2;q=eo(pr(t,446.93,.3));q<1 and g.line(960+math.cos(a)*(190+q*120),560+math.sin(a)*(150+q*90),960+math.cos(a)*(250+q*200),560+math.sin(a)*(200+q*160),YEL,16)
trans(447.55,'slide',.3,dir='r')
@scene(447.55,451.35)
class Valet:
    """he parks the leading Ferrari and waves Lewis through like a hotel valet"""
    def __init__(s):s.v=sign('VALET',YEL,'#7a1020',512,128)
    def world(s,t,r):
        u=t-447.55;r.skyc('#1f9bff','#e6fbe2','#e6fbe2');r.light(sun=(-.5,.8,.5),shade=(.5,.46,.8),center=(0,.5,0),radius=11);r.fog('#dff6ff',360,.9);ground(r,'#5fd06a',-.05);road(r,0,15)
        # red carpet lane with gold posts
        P_box(r,T(0,.02,1.2),60,.03,3.4,RED,id=249)
        for i in range(-6,9):
            x=i*2.4+.6
            if not(-1.1<x<1.3):
                P_cyl(r,T(x,0,-.95),.2,.06,YEL);P_cyl(r,T(x,0,-.95),.045,1.0,YEL);P_sphere(r,T(x,1.04,-.95),.09,YEL)
                if not(-3.4<x<.2) :r.tube([(x,.92,-.95),(x+1.2,.62,-.95),(x+2.4,.92,-.95)],.045,'#c4161d')
        car(r,T(-4.4,.02,-3.6)@RY(.12),'FER',16,driver=None,tyre='med')
        if int(t*4)%2:None
        P_rbox(r,T(2.6,.6,-2.6)@RY(-.35),1.1,1.2,.6,'#7a1020',.05);P_screen(r,T(2.6,.72,-2.6)@RY(-.35)@T(0,0,.32),.95,.28,s.v,frame=YEL,depth=.02);P_rbox(r,T(2.6,1.23,-2.6)@RY(-.35),1.3,.08,.8,YEL,.03)
        # Robert: one arm sweeps the way through; tiny bow
        k=eio(pr(t,448.0,.55));bow=.22*math.sin(PI*pr(t,448.9,1.0));o=rob(r,T(0,.0,-.95)@RY(-PI/2),'race',glove='#ffffff',hands=((lerp(.06,.30,k),lerp(.70,1.22,k),lerp(-.34,-.62,k)),(.17,.92,-.02)),lean=(bow,0,-.12*k),hr=(-.55+1.25*eio(pr(t,449.0,.5)),0,0))
        # the tip: a coin comes back from the passing car and lands in his palm
        if t>449.62:
            k_=pr(t,449.62,.72);h=o['handL'][:3,3]+np.array([0,.13,.03]);p=np.array([4.4,1.0,.9])*(1-k_)+h*k_;coin(r,T(p[0],p[1]+4*k_*(1-k_)*.75,p[2])@RX(PI/2*(k_>=1)*0+(1-k_)*17)@S(.62))
        # Lewis sweeps by
        x=-26+ (t-448.35)*24.;car(r,T(x,.05,1.25),'FER',44,dist=x*1.,driver='HAM',tyre='soft',cols=('#e0202a','#ffc21a','#fff4df'))
        P_stand(r,T(-8,0,-17),w=44,t=t);P_stand(r,T(38,0,-17),w=44,t=t,seed=2);P_stand(r,T(-54,0,-17),w=44,t=t,seed=1)
        for x_,y,z,q in [(-30,26,-70,10),(16,30,-80,13),(55,22,-75,9)]:P_cloud(r,T(x_,y,z)@S(q))
        for i in range(24):
            if x>0:p=(rnd(i,1)*9-4.5+u*.4,(2.6+rnd(i,2)*2.2-(t-449.4)*1.1*(1+rnd(i,4))),-1+rnd(i,3)*2.4);p[1]>.08 and P_box(r,T(*p)@RY(t*4+i)@RX(t*5+i),.13,.01,.09,[YEL,'#ffffff',RED][i%3])
        k=ss(u/3.8);r.cam((lerp(2.9,1.1,k),lerp(1.0,1.25,k),lerp(6.6,4.6,k)),(lerp(.6,.0,k),lerp(1.30,1.12,k),-.6),lerp(40,32,k))
    def over(s,t,g,r):
        if 448.9<t:g.bubble('Sir.',640,330,84,back(pr(t,448.95,.2))*(1-pr(t,450.15,.15)),(150,70))
        if t>450.34:g.slab('TIP: £1',1400,290,130,YEL,stampk(t,450.36),4)
PAPERS=[('THE DAILY APEX','WHAT A GENTLEMAN'),('PIT LANE POST','HERO MOVES OVER'),('GRID GAZETTE','SAINT ROBERT'),('CHICANE TIMES','CLASS ACT')]
def newsp(k,big=None):
    def f(g):
        g.fill('#fffaf0');g.text(PAPERS[k][0],256,58,46,INK,'bar9','c',track=2);g.line(20,76,492,76,INK,6);g.text(big or PAPERS[k][1],256,170,92,RED if big else INK,al='c',maxw=470)
        g.rect(24,206,250,210,['#ffd21a','#7fd3ff','#ff8aa8','#8ce0a8'][k],1,4,6);helm2(g,149,316,86,ink=6)
        for i in range(8):g.line(296,222+i*26,486-(i%3)*30,222+i*26,'#9a93a0',9)
        for i in range(3):g.line(24,446+i*24,486-(i%2)*90,446+i*24,'#9a93a0',9)
    return tex(f'a3_news{k}{big}',512,512,f)
@scene(451.35,455.85)
class Rainpaper:
    """it rains front pages. he brought an umbrella."""
    @staticmethod
    def umb(r=None):
        def um(b):
            n=8;P=[(1.35*math.cos(i*2*PI/n),0,1.35*math.sin(i*2*PI/n)) for i in range(n)];Q=[(.82*math.cos(i*2*PI/n),.33,.82*math.sin(i*2*PI/n)) for i in range(n)]
            for i in range(n):
                j=(i+1)%n;v=[P[i],P[j],Q[j],Q[i],(0,.46,0)];c='A' if i%2 else 'B';b.tris(v,[(0,2,1),(0,3,2),(3,4,2)],c);b.tris(v,[(0,1,2),(0,2,3),(3,2,4)],'C')
        mesh('a3_umb',um)
    def world(s,t,r):
        u=t-451.35;r.skyc('#ffb52e','#fff0b8','#ffd36b');r.light(sun=(-.35,.85,.5),shade=(.7,.5,.55),center=(0,1,0),radius=6);r.fog('#ffe39a',200,.9);P_box(r,T(0,-.05,0),80,.1,80,'#ffc64d',id=250)
        o=rob(r,T(0,0,0)@RY(-PI/2+.15),'race',hands=((.06,.70,-.34),(.30,1.12,.17)));h=o['handR'][:3,3];U=T(h[0]-.02,2.42,h[2]-.02)
        r.tube([(h[0],h[1]-.25,h[2]),(h[0]-.01,h[1]+.3,h[2]-.01),(h[0]-.02,2.75,h[2]-.02)],.018,'#24222b')
        s.umb(r)
        r.draw(mesh('a3_umb'),U,RED,'#fff4df','#8f1218');P_sphere(r,U@T(0,.48,0),.05,YEL)
        for i in range(46):
            a=rnd(i,1)*6.28;R=.9+rnd(i,2)*5.5;x,z=math.cos(a)*R,math.sin(a)*R-1.2
            if z>1.6:continue
            ph=(u*(.55+rnd(i,3)*.35)+rnd(i,4)+.15);n=int(ph);f=ph-n;y=6.5*(1-f);rot=RY(t*.9*(1 if i%2 else -1)+i)@RX(-1.2+math.sin(t*3+i)*.6)
            if R<1.75:y=max(y,2.98)
            P_board(r,T(x,y+.05,z)@rot@S(1),.95,.95,newsp(i%4))
        for i in range(40):
            a=rnd(i,11)*6.28;R=.75+rnd(i,12)*4;x,z=math.cos(a)*R,math.sin(a)*R-.8;t0=451.2+rnd(i,13)*3.6;t>t0 and P_board(r,T(x,.03+i*.004+ (1-eo(pr(t,t0,.2)))*.6,z)@RY(rnd(i,14)*6)@RX(-PI/2),1.0,1.0,newsp(i%4))
        k=ss(u/4.5);r.cam((lerp(-1.4,.55,k),lerp(.75,1.35,k),lerp(6.3,4.5,k)),(0,lerp(1.75,1.55,k),0),40,roll=.02)
    def over(s,t,g,r):
        for t0,x,y,rot,k,b in((452.78,350,350,-7,0,'PRAISE!'),(453.82,1580,350,7,1,'SELFLESS'),(454.68,420,735,-4,2,'TEAM PLAYER')):
            if t>t0-.02:
                z=stampk(t,t0,.15);im=G(np.zeros((8,8,4),np.uint8)) if 0 else None
                with g.at(x,y,z*.78,rot):
                    g.rect(-256,-256,512,512,'#fffaf0',1,4,8,sh=16);g.c.save();g.c.translate(-256,-256);s.pg(g,k,b);g.c.restore();g.rect(-256,-256,512,512,None,1,4,8)
    def pg(s,g,k,b):
        g.text(PAPERS[k][0],256,58,46,INK,'bar9','c',track=2);g.line(20,76,492,76,INK,6);g.text(b,256,176,96,RED,al='c',maxw=470);g.rect(24,206,250,210,['#ffd21a','#7fd3ff','#ff8aa8'][k],1,4,6);helm2(g,149,316,86,ink=6);[g.line(296,222+i*26,486-(i%3)*30,222+i*26,'#9a93a0',9) for i in range(8)];[g.line(24,446+i*24,486-(i%2)*90,446+i*24,'#9a93a0',9) for i in range(3)]
trans(455.85,'tear',.36)
@scene(455.85,466.35)
class Fence:
    """in front: the podium with a mop on step two. behind it: him, climbing a fence, in no hurry"""
    FX=6.2;FH=3.1
    def __init__(s):s.bk=tex('a3_podbk',1024,256,lambda g:(g.fill('#1f5fd8'),[g.text(['BRITISH GP','SILVER SECTOR'][(i+j)%2],20+i*350-(j%2)*140,70+j*84,54,['#8fd0ff','#ffffff'][(i+j)%2],'bar9') for i in range(4) for j in range(3)]))
    def climb(s,t):
        """returns (x,y) of feet, stage"""
        k=pr(t,457.2,5.0);return k
    def world(s,t,r):
        u=t-455.85;r.skyc('#2fa8ff','#e9fbff','#e9fbff');r.light(sun=(.35,.8,.6),shade=(.5,.48,.82),center=(4.2,1,-3.2),radius=11);r.fog('#dff6ff',400,.8);ground(r,'#6fd873',-.03);P_box(r,T(-1,-.02,0),16,.05,14,'#d7dbe6',id=249)
        # podium (faces +z)
        PM=T(0,0,.6)@RY(-PI/2);P_podium(r,PM,('#ffc21a','#c9ccd8','#d08a4a'))
        for z,h,k in((0,1.2,'HAMS'),(1.75,.6,'ANTS')):
            b=abs(math.sin(t*5+z))*.10;fig(r,PM@T(0,h+b,z),**(HAMS if k=='HAMS' else ANTS),hands=((.1,1.35 if k=='HAMS' else .72,-.34),(.1,1.45,.34)))
        # the mop
        mp=PM@T(0,.85,-1.75);P_cyl(r,mp,.022,1.35,'#c98a4a');P_cyl(r,mp@T(0,0,0),.26,.34,'#1b1b20')
        for i in range(9):a=i*.7;r.tube([(0,1.36,0),(math.cos(a)*.10,1.28,math.sin(a)*.10),(math.cos(a)*.17,1.02,math.sin(a)*.17)],[.03,.035,.025],'#fff4df',mp)
        helmet(r,mp@T(.0,1.52,0),scale=1.15,**HELM['PAT'])
        P_screen(r,T(0,2.0,-1.35),7.6,3.6,s.bk,frame='#17335e',depth=.2);[P_box(r,T(x,1.9,-1.75),.12,3.8,.5,'#17335e') for x in(-3.4,0,3.4)]
        # fence runs along z at x=FX, behind the wall
        F=s.FX;H=s.FH;c='#8f97ad'
        for i in range(22):P_box(r,T(F,H/2,-8.2+i*.42),.022,H,.022,c,id=230)
        for i in range(8):P_box(r,T(F,.1+i*(H-.1)/7,-3.8),.022,.022,8.9,c,id=230)
        for z in(-8.2,-5.4,-2.6,.6):P_cyl(r,T(F,0,z),.07,H+.12,'#5d6480')
        P_box(r,T(F,H,-3.8),.08,.08,8.9,'#5d6480')
        # Robert: walks up, climbs hand over hand, sits over the rail, drops, strolls off
        Z=-3.3;t1,t2,t3=458.3,462.6,463.7
        if t<t1:d=(t1-t)*1.35;_,w=walk(t,1.35);rob(r,T(F-.42-d,0,Z),'race',**w)
        elif t<t2:
            y=(t-t1)/(t2-t1)*(H-1.0);ph=(t-t1)*1.55;n=math.floor(ph);f=ss(cl((ph-n)*1.7));y=(n+f)/((t2-t1)*1.55)*(H-1.0);a=n%2
            def hh(k):return .28*(((n+1)//2 if k==0 else n//2)*2+(0 if k==0 else 1))*0
            lh=1.28+(.16 if a==0 else -.16)*(2*f-1);rh=1.28-(.16 if a==0 else -.16)*(2*f-1);lf=.10+(-.12 if a==0 else .12)*(2*f-1)+.12;rf=.10-(-.12 if a==0 else .12)*(2*f-1)+.12
            rob(r,T(F-.42,y,Z),'race',hands=((.36,lh,-.20),(.36,rh,.20)),feet=((.20,lf,-.12),(.20,rf,.12)),hip=(-.04,.72,0),hr=(0,.10,0),knee=((.2,.4,-1),(.2,.4,1)))
        elif t<t3:
            k=ss((t-t2)/(t3-t2));a=PI*k;x=F-.42*math.cos(a) if 0 else lerp(F-.42,F+.55,k);y=H-1.0+math.sin(a)*1.15-(0)*k;lift=math.sin(a);rob(r,T(x,y,Z),'race',hip=(0,.72,0),feet=((.18+.28*lift,.12+.42*lift,-.13),(.18+.28*lift,.12+.42*lift,.13)),hands=((F-x+.0,H-y+.05,-.24),(F-x+.0,H-y+.05,.24)) if .12<k<.85 else ((.3,1.1,-.24),(.3,1.1,.24)),knee=((1,.5,-.3),(1,.5,.3)),hr=(0,-.1,0))
        else:
            v=t-t3;y=max(0,(H-1.0)-7*v*v);L_=v-math.sqrt((H-1.0)/7);sq=1-.14*math.sin(PI*cl(L_/.3)) if L_>0 else 1
            if L_<.35:rob(r,T(F+.55,y,Z),'race',sq=sq)
            else:d,w=walk(L_-.35,1.2);rob(r,T(F+.55+d,0,Z),'race',**w)
        # microphones: arrive at 462.2, pile against the fence
        for i in range(12):
            z=Z-1.7+(i%6)*.66;row=i//6;ar=eo(pr(t,461.7+rnd(i)*.5,1.0));x=lerp(-5.5,F-1.75-row*.75,ar);d_=x*1.1;j=abs(math.sin(t*9+i))*.07*(t>462.6);w=walk(t+i,2.2)[1] if ar<.98 else {};w.pop('hands',None);hy=lerp(1.35,1.78,pr(t,462.8,.4))
            if t<461.6:continue
            o=fig(r,T(x,j,z),['suit','team','suit'][i%3],['#5a3fb0','#ffffff','#2f7d6a','#ff8a5c'][i%4],YEL,legs='#2b2c44',skin=i%5,hair=['short','puff','long','side'][i%4],hairc=['#3a2618','#a06a3a','#1d1a20'][i%3],mood=['scream','shock','worried'][i%3],hands=((.25,.95,-.3),(.42,hy+.1*math.sin(t*7+i*2),.12)),**w);h=o['handR'][:3,3];M=T(*h)@RZ(-.55);P_cyl(r,M@T(0,-.05,0),.018,.42,INK);P_sphere(r,M@T(0,.42,0),.075,[RED,YEL,TEAL,'#ffffff',ORANGE][i%5])
        for i in range(9):P_tree(r,T(9+i*3.6-6,0,-13-rnd(i)*3)@S(1.5+rnd(i,2)*.5),['#2f9e55','#46b868'][i%2])
        for x,y,z,q in [(-20,24,-80,10),(22,20,-85,12),(60,30,-70,11)]:P_cloud(r,T(x,y,z)@S(q))
        c=spline(t,[(455.7,(-1.6,1.9,6.6)),(457.2,(.4,2.0,6.0)),(458.6,(4.9,2.2,4.3)),(460.2,(4.9,1.7,1.6)),(462.4,(4.3,1.5,1.5)),(464.0,(5.3,1.7,2.7)),(466.6,(7.2,1.5,3.0))]);q=spline(t,[(455.7,(-1.0,1.6,.6)),(457.2,(-.6,1.6,.4)),(458.6,(4.8,1.4,-2.6)),(460.2,(5.9,1.75,-3.3)),(462.4,(5.8,3.0,-3.3)),(463.2,(6.0,3.25,-3.3)),(464.2,(6.1,1.7,-3.3)),(466.6,(6.6,1.35,-3.3))]);r.cam(c,q,44)
    def over(s,t,g,r):
        if t<458.2:
            p=r.project(xf(T(0,0,.6)@RY(-PI/2),(0,2.0,-1.75)));k=back(pr(t,456.95,.25)) if t>456.95 else 0
            L_=r.project(xf(T(0,0,.6)@RY(-PI/2),(0,2.75,0)));bx,by=p[0]+30,p[1]-235;k>0 and g.bubble('Congrats, P2!',bx,by,54,k,(min(-150,L_[0]+75-bx),max(-6,min(30,L_[1]-by-46)) or 1),maxw=420)
        if 460.2<t<461.6:g.bubble('Robert! One question!',470,300,62,back(pr(t,460.28,.22))*(1-pr(t,461.4,.15)),(-560,110),maxw=430)
        if 463.8<t<466:
            k=back(pr(t,463.95,.25));
            with g.at(330,300,k,-5):g.rect(-220,-100,440,190,INK,1,18,8,'#ffffff');g.text('20:00',0,30,130,RED,'mono','c');g.text('MINUTES OF QUESTIONS',0,72,34,YEL,'bar9','c')
            if t>464.7:g.line(100,360,560,230,RED,20)
        g.standings(t,461.6,465.9,10,5,1500,130)
def a3_cow(r,M,t,look_=0.,chew=0.):
    def bd(b):
        b.loft([kit._ring(w,yb,yt,.9,.9,x,0,2.6) for x,w,yb,yt in [(-.95,.30,.75,1.35),(-.8,.42,.62,1.5),(0,.46,.56,1.5),(.65,.42,.62,1.55),(.9,.26,.85,1.5)]],'A')
        for x in(-.65,.6):
            for z in(-.24,.24):b.cyl(.085,.7,T(x,.35,z),'A',0,10);b.cyl(.095,.12,T(x,.06,z),'B',0,10)
        for x,y,z,q in [(-.4,1.3,.37,.26),(.35,1.05,.44,.22),(-.55,.95,.41,.2),(.3,1.35,-.35,.25),(-.3,1.0,-.44,.27),(0,1.47,0,.27)]:b.sphere(q,T(x,y,z)@S(1,.8,.35 if abs(z)>.1 else 1) if abs(z)>.1 else T(x,y,z)@S(1,.2,1),'B',0,12,8)
        b.tube([(-.95,1.35,0),(-1.15,1.2,.03),(-1.12,.75,.05)],[.035,.03,.05],'B')
    def hd(b):
        b.loft([kit._ring(w,yb,yt,.9,1,x,0,2.6) for x,w,yb,yt in [(-.1,.16,-.14,.2),(.05,.19,-.16,.22),(.28,.15,-.17,.12),(.42,.14,-.17,.05),(.47,.1,-.13,0)]],lambda i,j:'C' if i>=2 else 'A')
        for z in(-1,1):b.sphere(.09,T(-.02,.1,z*.25)@S(.6,.6,1.3),'B',0,10,6);b.tube([(0,.2,z*.1),(.02,.32,z*.17),(.05,.38,z*.14)],[.035,.025,.01],'#ffe9b0');b.sphere(.045,T(.2,.06,z*.155),'#ffffff',0,8,6);b.sphere(.024,T(.235,.06,z*.175),'#17131c',0,8,6);b.sphere(.02,T(.46,-.05,z*.05),'#8a3d4a',0,6,4)
    r.draw(mesh('a3_cowb',bd),M,'#ffffff','#4a2f2a');N=M@T(.95,1.5,0);r.draw(mesh('neck',lambda b:b.cyl(.05,.12)),N@RZ(-.7)@S(4,3.4,4),'#ffffff');H=N@T(.2,.28,0)@RY(look_)@RZ(.04*math.sin(chew*9));r.draw(mesh('a3_cowh',hd),H@S(1.2),'#ffffff','#4a2f2a','#ffb3b8')
    B=N@T(.16,-.22,0)@RZ(.25*math.sin(t*6));r.draw(mesh('a3_bell',lambda b:b.lathe([(0,-.02),(.05,-.22),(.13,-.24),(.09,-.05),(.04,0),(0,0)],14,'A',GLOSS)),B@S(1.2),YEL)
trans(466.35,'slide',.3,dir='u')
class _Hill:
    """a road up a very steep hill, as a curve in the x-y plane. s = metres along the road"""
    def __init__(s):
        A=[(0,6),(14,8),(46,60),(74,60),(86,0),(150,0)];S_=np.arange(0,150,.5);a=np.radians([keys(q,A) for q in S_]);s.S=S_;s.X=np.r_[0,np.cumsum(np.cos(a)*.5)][:-1];s.Y=np.r_[0,np.cumsum(np.sin(a)*.5)][:-1]
    def P(s,q,z=0.,up_=0.):return np.array([np.interp(q,s.S,s.X) if q>=0 else q,np.interp(q,s.S,s.Y)+up_,z])
    def C(s,q,z,n):
        """camera point: n metres off the road surface"""
        a,b=s.P(q-2),s.P(q+2);d=(b-a)/np.linalg.norm(b-a);p=s.P(q,z);return (p[0]-d[1]*n,p[1]+d[0]*n,p[2])
    def M(s,q,z=0.):
        a,b=s.P(q-1.8),s.P(q+1.8);m=(a+b)/2;return T(m[0],m[1]+.03,z)@RZ(math.atan2(b[1]-a[1],b[0]-a[0]))
    def mesh(s):
        def f(b):
            X=np.r_[-60,s.X,s.X[-1]+1];Y=np.r_[0,s.Y,s.Y[-1]];n=len(X);W=8.5
            def st(z0,z1,up_,col,mt=MATTE,y0=None):
                v=[];F_=[];c=[]
                for x,y in zip(X,Y):v+=[(x,y+up_,z0),(x,y+up_,z1)]
                for i in range(n-1):
                    q=col(i) if callable(col) else col
                    if q:p=i*2;F_+=[(p,p+1,p+3),(p,p+3,p+2)];c+=[q,q]
                b.tris(v,F_,c,mt)
            st(-W,W,0,lambda i:['#6ccb3a','#7ed84a'][(i//12)%2]);st(-4.6,4.6,.03,ASPH)
            for z in(-4.6,3.9):st(z,z+.7,.06,lambda i:[RED,'#ffffff'][(i//4)%2])
            st(-.12,.12,.045,lambda i:'#ffffff' if (i//6)%2 else None,NOINK)
            for sg in(-1,1):
                v=[];F_=[];c=[]
                for x,y in zip(X,Y):v+=[(x,y,sg*W),(x,(y-7)*.45,sg*(W+(y+7)*.22)),(x,-7,sg*(W+(y+7)*.42))]
                for i in range(n-1):
                    for j in(0,1):p=i*3+j;q=[(p,p+1,p+4),(p,p+4,p+3)];F_+=q if sg>0 else [t_[::-1] for t_ in q];c+=[['#58b52e','#4aa327'][j]]*2
                b.tris(v,F_,c,MATTE)
        return mesh('a3_bighill',f)
@scene(466.35,471.65)
class Climb:
    """a hill so steep it is nearly a wall. side by side, then Robert drives away from Max, straight up, to the trophy"""
    KP=[(466.2,13),(467.55,31.5),(468.2,41),(469.3,60),(470.0,79),(470.75,92.5),(471.8,93)]
    KV=[(466.2,14.5),(467.3,30),(468.0,37),(468.7,40.5),(469.2,40),(471.8,29)]
    def __init__(s):s.h=_Hill();s.bn=sign('RED BULL RING','#ffffff','#1b2350',1024,128)
    def q(s,K,t):return spline(t,[(a,(b,)) for a,b in K])[0]
    def world(s,t,r):
        h=s.h;r.skyc('#16b6e8','#fff2b0','#fff2b0',sun=True,sund=(-.62,.40,-.9),sunsize=.10);C=h.C;c=spline(t,[(466.2,C(1,4.6,1.0)),(467.3,C(17,9.5,4.0)),(468.2,C(37,13.5,8.0)),(469.0,C(51,13.5,8.5)),(469.6,C(66,14.0,10.0)),(469.88,C(83,14.0,11.0)),(470.2,C(97,12.0,6.5)),(470.8,C(103.3,7.0,2.3)),(471.8,C(103.0,5.6,1.8))]);g_=spline(t,[(466.2,C(22,-.5,4.0)),(467.3,C(33,-.5,2.0)),(468.2,C(39.5,0,.6)),(469.0,C(50.5,0,.6)),(469.6,C(67,0,.6)),(469.88,C(76,0,.6)),(470.2,C(86,0,.8)),(470.8,C(95.2,-.6,1.9)),(471.8,C(95.6,-.8,1.85))]);r.cam(c,g_,46,roll=spline(t,[(466.2,(-.05,)),(468.2,(.02,)),(471.8,(-.02,))])[0])
        r.light(sun=(-.15,.8,.62),shade=(.52,.5,.74),center=tuple(g_),radius=20);r.fog('#eaf7c0',420,.85);r.draw(h.mesh(),I4,id=250);P_box(r,T(60,-7.4,0),900,.8,900,'#8fe04a',id=251)
        sP,sV=s.q(s.KP,t),s.q(s.KV,t);air=.75*math.sin(PI*pr(t,469.98,.36));MP=h.M(sP,1.75);MP=T(0,air,0)@MP;sh=.02*noise(t*24)*(t<470.6)
        car(r,MP@T(0,sh,0),'FER',16,dist=sP,tyre='hard');slip=max(0,t-467.7);MV=h.M(sV,-1.75)@RY(.10*math.sin(t*15)*cl(slip*2));car(r,MV@T(0,.015,0),'RBR',3,dist=sV+slip*46,driver='VER',tyre='hard')
        if slip>0:
            for i in range(12):
                q=(t*1.9+i/12)%1
                if slip>q*.5:P_smoke(r,xf(MV,(-2.3-q*2.8,.25+q*.9,(-.8 if i%2 else .8)*(1+q*.5))),(.18+q*.62)*(1-q*.35),'#ffffff',i)
        if t<470.4:
            for i in range(6):q=(t*3.4+i/6)%1;P_smoke(r,xf(MP,(-2.6-q*1.8,.2+q*.4,(-.8 if i%2 else .8))),.10+q*.22*(1-q*.4),'#f4fbe0',i)
        # the top: trophy on a plinth, a gantry, the only spectator
        TP=h.P(98.9,-.9);P_rbox(r,T(TP[0],TP[1]+.40,TP[2]),.95,.8,.95,'#fff4df',.05);tk=.06*math.sin(t*26)*math.exp(-max(0,t-470.75)*4)*(t>470.75);P_trophy(r,T(TP[0],TP[1]+.8,TP[2])@RZ(tk)@S(1.7),YEL)
        CP=h.P(100.2,-4.4);a3_cow(r,T(*CP)@RY(PI*.80),t,keys(t,[(469.8,.1),(470.8,.5)]),t)
        for z in(-5.3,5.3):p=h.P(86.5,z);P_box(r,T(p[0],p[1]+2.7,z),.4,5.6,.4,'#ffffff')
        p=h.P(86.5);P_screen(r,T(p[0]+.3,p[1]+4.9,0)@RY(PI/2),11.2,1.4,s.bn,frame=RED);P_screen(r,T(p[0]-.3,p[1]+4.9,0)@RY(-PI/2),11.2,1.4,s.bn,frame=RED)
        for i in range(26):
            sg=-1 if i%3 else 1;q=6+i*5.2;p=h.P(q,sg*(6.6+rnd(i)*1.0)) if sg<0 else None
            if p is not None and not 82<q<91:P_pine(r,T(p[0],p[1]-.05,p[2])@S(.75+rnd(i,2)*.45),['#1f7a4d','#2a8f58'][i%2])
        def alp(b):
            for i in range(13):
                x=-150+i*32;hh=44+rnd(i,5)*42;w=26+rnd(i,6)*12;z=-150-rnd(i,7)*20;v=[(x-w,-8,z),(x+w,-8,z),(x-w*.35,hh*.62,z+4),(x+w*.3,hh*.66,z+4),(x,hh,z),(x,-8,z+26),(x+w*.02,hh*.56,z+9)];b.tris(v,[(0,5,6),(0,6,2),(5,1,6),(1,3,6)],'A');b.tris(v,[(2,6,4),(6,3,4)],'B')
        r.draw(mesh('a3_alps2',alp),I4,'#7d9be0','#ffffff')
        for i,(x,z) in enumerate([(-24,-44),(6,-60),(66,-52),(92,-58),(24,34)]):
            C=T(x,-7,z)@RY(.3*(i-1.5));P_box(r,C@T(0,1.4,0),6,2.8,5,'#fff4df');r.draw(mesh('a3_roof',lambda b:b.extrude([(-1,0),(1,0),(0,1)],1,T(0,0,-.5),'A')),C@T(0,2.8,0)@S(4.1,2.4,6.4),'#b5532e');P_box(r,C@T(0,1.4,2.52),1.2,1.4,.06,'#7a4a2b')
        for i in range(24):P_pine(r,T(-50+i*7+rnd(i)*3,-7,-62-rnd(i,3)*22)@S(2.2+rnd(i,2)),['#1f7a4d','#2a8f58'][i%2])
        for x,y,z,q in[(-30,46,-120,11),(38,66,-130,13),(96,58,-120,12)]:P_cloud(r,T(x+t-466,y,z)@S(q))
        if t>470.72:
            for i in range(40):
                q=t-470.72-rnd(i,9)*.15
                if q>0:P_box(r,T(TP[0]-3+(rnd(i)-.5)*9,max(TP[1]+.06,TP[1]+1+(3.5+2.5*rnd(i,2))*q-4.2*q*q),(rnd(i,3)-.5)*7)@RX(t*8+i)@RY(i),.2,.015,.14,[RED,YEL,'#ffffff',BLUE][i%4])
    def over(s,t,g,r):
        if 468.86<t<470.1:
            k=back(pr(t,468.9,.22))*(1-pr(t,469.95,.15));g.slab('STRAIGHT',520,270,150,YEL,k,-6)
            if t>469.4:g.slab('UP',560,440,210,YEL,stampk(t,469.44)*(1-pr(t,469.95,.15)),-6)
        if t>470.6:g.slab('BEAT MAX',1010,868,120,YEL,stampk(t,470.68) if t>470.68 else 0,-4)
        if t>470.86:p=r.project(tuple(s.h.P(99.6,-4.2,2.6)));g.bubble('Moo.',p[0]+150,p[1]-120,66,back(pr(t,470.9,.18)),(-90,70))

# ================================================================ SPA
def P_duck(r,M,c=YEL):
    def f(b):
        b.sphere(1,T(0,.55,0)@S(1.05,.62,.8),'A',GLOSS,16,10);b.sphere(.55,T(.62,1.45,0),'A',GLOSS,14,10);b.cyl(.34,.5,T(.5,1.05,0),'A',GLOSS,12);b.sphere(.2,T(1.2,1.38,0)@S(1.35,.45,1.1),ORANGE,GLOSS,10,6);b.tube([(-.8,.75,0),(-1.15,1.0,0),(-1.3,1.25,0)],[.35,.2,.05],'A')
        for z in(-1,1):b.sphere(.10,T(1.02,1.62,z*.27),'#17131c',GLOSS,8,6);b.sphere(.04,T(1.09,1.67,z*.27),'#ffffff',0,6,4);b.sphere(.5,T(-.1,.75,z*.62)@S(1,.55,.4),'A',GLOSS,10,7)
    r.draw(mesh('a3_duck',f),M,c)
trans(471.65,'dots',.45,col=BLUE)
@scene(471.65,477.25)
class Zip:
    """the sky unzips and a wall of water fills the valley"""
    def sky(s,t):
        def f(g):
            g.grad('#0a1f7a','#2f6bff',0,0,1024,576);z=keys(t,[(472.15,-60),(473.45,430)],eio);op=.62+.9*eio(pr(t,473.7,1.0))
            for i in range(60):x=rnd(i,1)*1024;y=(rnd(i,2)*900+t*1500)%900-200;g.line(x,y,x-16,y+130,['#8fd0ff','#ffffff','#4f9bff'][i%3],5+4*rnd(i,3),.9)
            if int(t*7)%5==0 and t>473.4:P=[(520+(rnd(i,int(t*7))-.5)*120,i*50) for i in range(9)];g.stroke(P,'#fff6a8',12,smooth=False)
            for sg in(-1,1):
                w=lambda y:max(0,(z-y))*op*(1+.06*math.sin(y*.02+t*3));E_=[(512+sg*w(y),y) for y in range(-60,600,30)];g.poly(E_+[(512+sg*2000,600),(512+sg*2000,-60)],'#5fc8ff')
                with g.clip(g.path(E_+[(512+sg*2000,600),(512+sg*2000,-60)])):
                    for i,(x,y,q) in enumerate([(120,120,60),(210,150,46),(300,250,52),(60,300,44),(850,110,62),(930,150,44),(740,260,54),(640,120,34),(400,90,36)]):[g.circle(x+sg*max(0,z-y)*op*.5+dx*q,y+dy*q,q*k,'#ffffff') for dx,dy,k in((-.9,.2,.7),(0,0,1),(.9,.2,.75))]
                for i,y in enumerate(range(-50,int(min(560,z)),22)):x=512+sg*w(y);g.rect(x-(16 if sg<0 else -2)-0,y,16,12,YEL,1,3,3)
                g.stroke(E_,'#17335e',7,smooth=False)
            for y in range(int(max(0,z)),580,16):g.rect(504,y,16,9,YEL,1,3,2)
            with g.at(512,z,1.15,8*math.sin(t*14)):g.rect(-30,-40,60,62,YEL,1,14,7);g.rect(-13,14,26,92,'#ffffff',1,12,7);g.circle(0,86,7,INK)
        return f
    def __init__(s):s.sg=tex('a3_spa',512,256,lambda g:(g.rect(10,10,492,236,'#1f5fd8',1,24,10,'#ffffff'),g.text('SPA',178,176,140,'#ffffff',al='c',maxw=270),g.stroke([(352,128),(452,128)],'#ffffff',24),g.stroke([(412,84),(456,128),(412,172)],'#ffffff',24,smooth=False)),'#1f5fd8')
    def world(s,t,r):
        dk=eio(pr(t,472.6,1.3));r.skyc(mixc('#5fc8ff','#1b3fd0',dk),mixc('#dff6ff','#4f8bff',dk));r.light(sun=(-.3,.8,.6),sunc=tuple(lerp(a,b,dk) for a,b in zip((1.04,1,.94),(.86,.95,1.12))),shade=(.44,.48,.86),center=(0,1,2),radius=16,rim=.5*dk,rimc=(.5,.9,1));r.fog(mixc('#dff6ff','#5f9bff',dk),520,.75);ground(r,mixc('#6fce5a','#2f9a8a',dk),-.05)
        backdrop(r,lambda g:[None for _ in [0] if g.c.scale(1.875,1.70) or s.sky(t)(g)])
        def rd(b):
            for i in range(20):
                z0,z1=14-i*9,14-(i+1)*9;f=lambda z:5*math.sin(z*.03);P=[(f(z0)-5,0,z0),(f(z0)+5,0,z0),(f(z1)+5,0,z1),(f(z1)-5,0,z1)];b.tris(P,[(0,1,2),(0,2,3)],ASPH,MATTE)
                for sg in(-1,1):b.tris([(f(z0)+sg*5-.5,.03,z0),(f(z0)+sg*5+.5,.03,z0),(f(z1)+sg*5+.5,.03,z1),(f(z1)+sg*5-.5,.03,z1)],[(0,1,2),(0,2,3)],RED if i%2 else '#ffffff')
        r.draw(mesh('a3_sparoad',rd),I4,id=250)
        # wave front
        wz=lerp(-175,42,pr(t,473.75,2.0)**2.0);on=t>473.7
        for i in range(56):
            sg=-1 if i%2 else 1;z=6-(i//2)*6.2;x=sg*(10+rnd(i,1)*9+(i//2)*.5);hit=cl((wz-z)/9) if on else 0;P_pine(r,T(x,-hit*2.0,z)@RX(.55*hit+.05*math.sin(t*3+i)*hit)@S(1.7+rnd(i,2)*.9),['#1f8a4d','#2aa35c'][i%2])
        if on:
            def wv(b):
                pf=[(-26,0),(-14,3.2),(-6,6.4),(-1,7.6),(2.6,7.0),(3.6,5.6),(2.2,5.2),(1.0,3.6),(1.4,1.6),(3.6,0)]
                secs=[[(x,y*(1+.13*math.sin(x*.21)),z+1.6*math.sin(x*.13)) for z,y in pf] for x in np.linspace(-70,70,29)];b.loft(secs[::-1],lambda i,j:'B' if j in(3,4,5) else 'A',GLOSS,caps=(0,0),closed=False);b.loft(secs[::-1],lambda i,j:'B' if j in(3,4,5) else 'A',GLOSS,caps=(0,0),closed=False,flip=True)
            r.draw(mesh('a3_wave',wv),T(0,-.6,wz)@S(1,1.25,1),'#2468ff','#bfe6ff')
            for i in range(40):x=-58+i*3;P_smoke(r,(x,7.4+math.sin(t*5+i)*.8+math.sin(x*.21)*1.0,wz+2.4+math.sin(x*.13)*1.6),1.1+.7*rnd(i,3),'#ffffff',i)
        lv=keys(t,[(475.0,-1.0),(475.62,.7),(476.8,1.62),(477.4,1.75)])
        if t>475.0:
            P_box(r,T(0,lv/2-1,-60),260,lv+2,150,'#1f63f2',alpha=.62)
            for i in range(26):P_box(r,T(((i*7.3+t*3)%44)-22,lv+.03,6-rnd(i,4)*40),1.4+rnd(i),.03,.12,'#dff1ff',flags=NOSHADOW)
            P_duck(r,T(-.3+.5*(t-476),lv-.12+.05*math.sin(t*5),1.5)@RY(-.9+.3*math.sin(t*2))@S(.5*pop(t,475.9,.3)+.001))
        # road sign, marshal with a snorkel
        P_cyl(r,T(2.3,0,3.0),.07,1.5,'#d5dbe6');P_screen(r,T(2.3,2.1,3.0)@RY(-.18)@RZ(.03*math.sin(t*6)*dk),2.5,1.25,s.sg,frame='#ffffff')
        MM=T(-2.7,0,2.6)@RY(-PI/2+.45);raise_=eo(pr(t,474.0,.4));o=fig(r,MM,'team','#ff7a1a','#ffffff',legs='#ff7a1a',skin=3,hair='bald',mood='shock' if t<475.3 else 'neutral',hands=((.08,.72,-.34),(.25,lerp(.9,1.55,raise_),.34)),hr=(1.3*eio(pr(t,472.4,.4))*(1-eio(pr(t,474.6,.4))),.25*(1-pr(t,474.6,.4)),0))
        h=o['handR'][:3,3];P_cyl(r,T(h[0],h[1]-.2,h[2]),.02,1.2,'#d5dbe6');P_box(r,T(h[0]-.4,h[1]+.78,h[2])@RZ(.12*math.sin(t*11)),.78,.5,.02,BLUE)
        if t>474.7:
            k=back(pr(t,474.75,.25));H=o['head']@S(k);P_rbox(r,H@T(.13,.015,0),.09,.11,.24,'#7fe9ff',.02);r.tube([(.13,-.10,.06),(.13,-.12,.19),(.02,-.02,.2),(-.02,.30,.2)],.022,YEL,H)
        c=spline(t,[(471.5,(.8,1.2,13.5)),(473.4,(.4,1.5,10.4)),(475.2,(0,1.9,8.8)),(477.3,(.2,2.15,8.0))]);r.cam(c,spline(t,[(471.5,(0,5.2,-20)),(473.4,(0,4.6,-20)),(475.4,(0,2.9,-14)),(477.3,(0,3.6,-14))]),46,roll=.03*noise(t*4)*(t>474))
    def over(s,t,g,r):
        if t>473.2:rain(g,t,int(90*pr(t,473.2,1.2)))
        if t>475.55:g.slab('DROWNED',960,240,190,'#ffffff',stampk(t,475.62) if t>475.62 else 0,-3)
def pitz(x):return -2.4-19*ss((x-60)/42)
TM=['RBR','MER','MCL','AST','MER','MCL','RBR','ALP','WIL','HAA','AUD','AST','CAD','RBU','WIL','ALP','HAA','AST','AUD']
@scene(477.25,482.95)
class Ducklings:
    """everybody queues in the pits like ducks. one red car, big, alone on the wet track, does not"""
    def __init__(s):s.pt=tex('a3_pit',512,256,lambda g:(g.text('PIT',150,190,190,YEL,al='c'),g.stroke([(300,128),(470,128)],YEL,34),g.stroke([(410,60),(475,128),(410,196)],YEL,34,smooth=False)));s.pb=tex('a3_pitb',512,256,lambda g:(g.rect(8,8,496,240,None,1,26,12,INK),g.stroke([(60,150),(190,150)],INK,30),g.stroke([(112,92),(52,150),(112,208)],INK,30,smooth=False),g.text('PITS',345,176,130,INK,al='c')),YEL);s.qs=sign('INTERMEDIATES','#ffffff','#1f9a4d',1024,128)
    X=lambda s,t:(t-477.9)*25+60
    def qx(s,i,X):
        """car i: follows the pack, then brakes into its place in the queue"""
        x=X+24-7.4*i;Q=184-7.4*i;b=Q-24;return x if x<b else Q-24*math.exp(-(x-b)/24)
    def world(s,t,r):
        X=s.X(t);r.skyc('#1b3fd0','#6fa4ff');r.light(sun=(.35,.8,.5),sunc=(.98,1.02,1.1),shade=(.46,.5,.88),center=(X,0,-6),radius=24 if t<481 else 12,rim=.4,rimc=(.6,.9,1));r.fog('#6fa4ff',420,.8);ground(r,'#19a08c',-.06)
        def rd(b):
            b.tris([(-120,0,-8),(330,0,-8),(330,0,8),(-120,0,8)],[(0,2,1),(0,3,2)],'A',MATTE)
            xs=np.linspace(56,330,60);v=[];f=[]
            for x in xs:z=pitz(x);v+=[(x,-.012,z-5),(x,-.012,z+5)]
            for i in range(59):p=i*2;f+=[(p,p+1,p+3),(p,p+3,p+2)]
            b.tris(v,f,'A',MATTE)
            for i in range(-30,82):
                x=i*4;b.box(2,.05,1,T(x,.02,8.6),RED);b.box(2,.05,1,T(x+2,.02,8.6),'#ffffff')
                if x<56 or x>96:b.box(2,.05,1,T(x,.02,-8.6),RED);b.box(2,.05,1,T(x+2,.02,-8.6),'#ffffff')
            for i in range(-28,80):b.box(3,.02,.25,T(i*4,.012,0),'#dfe9ff',NOINK) if i%2 else None
            for i in range(24):x=104+i*8;b.box(7.4,4,7,T(x,2,-31.5),['#e8edf7','#cfd8ee'][i%2]);b.box(5.4,2.7,.2,T(x,1.4,-27.95),['#ff7a1a','#12c6b4','#e8252b','#2f7bff','#ffc21a'][i%5])
        r.draw(mesh('a3_duckroad',rd),I4,'#3a56b8',id=250)
        r.draw(mesh('uquad2',lambda b:b.quad(1,1,ds=True)),T(66,.03,-5.6)@RY(.42)@RX(-PI/2)@S(9,4.5,1),tex=s.pt,flags=NOINKI|NOSHADOW,id=250)
        P_screen(r,T(116,6.0,-27.6),28,2.6,s.qs,frame='#ffffff')
        # pit board on the verge between the track and the pit lane
        for x in(104,):
            [P_cyl(r,T(x+q,0,-11.4),.08,2.0,'#d5dbe6') for q in(-1.2,1.2)];P_screen(r,T(x,2.9,-11.4),3.8,1.9,s.pb,frame='#24222b')
        for i in range(14):
            x=s.qx(i,X);z=pitz(x);a=math.atan2(-(pitz(x+.5)-pitz(x-.5)),1.);v_=cl((s.qx(i,X+.5)-x)/.5);w=.10*math.sin(t*6+i*1.3)*v_;d=['VER','ANT'][i] if i<2 else 'BEA';car(r,T(x,.02,z)@RY(a+w*.6),TM[i],None,dist=x,driver=d or 'LEC',tyre='med',brake=1-v_)
            if v_>.35:
                for k in(-1,1):P_box(r,T(x,.03,z)@RY(a)@T(-4.6,0,k*.9)@RY(-k*.12),3.6*v_,.02,.22,'#dff1ff',flags=NOSHADOW|NOINKI|UNLIT)
        # front of the queue: the only crew, holding green tyres
        for k in range(3):
            H=fig(r,T(189.6,0,-21.4+(k-1)*2.4)@RY(PI),'team',['#1b2350','#12c6b4','#ff7a1a'][k],'#ffffff',legs='#24222b',mood='sweat',hands=((.42,1.0,-.24),(.42,1.0,.24)));P_cyl(r,T(189.15,1.02,-21.4+(k-1)*2.4)@RZ(PI/2)@T(0,-.14,0),.36,.28,'#2bd45a')
        M=T(X,.02,2.9);car(r,M,'FER',16,dist=X*1.0,tyre='soft')
        spray(r,M,t,16,sz=.42,back_=6)
        for k in(-1,1):
            for j in range(5):q=(t*3+j/5+.1*k)%1;P_smoke(r,(X+1.9-q*1.7,.12+q*.55,2.9+k*(1.05+q*.9)),.10+.22*q,'#e8f7ff',j)
        for i in range(60):
            ph=(t*1.7+rnd(i))%1;n=int(t*1.7+rnd(i));x=X-34+rnd(i,n+3)*70;z=-24+rnd(i,n+7)*34;r.draw(mesh('a3_ring',lambda b:b.torus(1,.05,None,'A',0,18,4)),T(x,.03,z)@S(.3+ph*.9,.15,.3+ph*.9),'#bfe0ff',flags=NOSHADOW|NOINKI,alpha=1-ph) if ph<.95 else None
        for i in range(30):P_pine(r,T(-20+i*9,0,15+rnd(i)*6)@S(1.6+rnd(i,2)),['#1f8a6d','#17705c'][i%2])
        c=spline(t,[(477.1,(X+9.5,5.6,11.6)),(478.3,(X+8.4,4.6,11.2)),(479.6,(X+5.6,3.3,11.6)),(480.8,(X+2.0,2.3,11.2)),(481.65,(X+4.6,.85,7.6)),(483.0,(X+3.7,.55,6.2))]);q=spline(t,[(477.1,(X-1.6,.4,-1.5)),(478.3,(X-.8,.7,-2)),(479.6,(X+1.2,1.0,-3)),(480.8,(X+1.4,1.3,-4)),(481.65,(X+1.5,.85,3.0)),(483.0,(X+1.4,.72,3.6))]);r.cam(c,q,lerp(42,36,pr(t,480.6,1.2)))
    def over(s,t,g,r):
        rain(g,t,70,a=.55);X=s.X(t)
        for i,t0 in((1,477.9),(3,478.4),(5,479.0),(2,479.9),(6,480.45)):
            if t0<t<t0+.9:
                x=s.qx(i,X);p=r.project((x,1.5,pitz(x)))
                if 120<p[0]<1800 and p[1]>150:g.text('quack',p[0],p[1]-30-(t-t0)*50,52,'#ffffff','bang','c',ink=11,a=1-pr(t,t0+.7,.2))
        k=back(pr(t,479.86,.25))*(1-pr(t,481.4,.15))
        if k>0:
            p=r.project((X,1.55,2.9))
            with g.at(p[0],p[1]-70,k,-2):w=g.tw('ROBERT STAYS OUT',54,'bar9')+48;g.poly([(-18,28),(18,28),(0,70)],YEL,1,6);g.rect(-w/2,-40,w,76,YEL,1,8,6,sh=8);g.text('ROBERT STAYS OUT',0,19,54,INK,'bar9','c')
        if t>481.66:g.slab('SLICKS',1400,230,170,RED,stampk(t,481.70) if t>481.7 else 0,-6)
trans(482.95,'slide',.3,dir='u')
@scene(482.95,487.75)
class Hydro:
    """cutaway aquarium: a car, planing, wheels paddling underneath"""
    def world(s,t,r):
        u=t-482.95;off=u*46;fast=eio(pr(t,484.9,.9));r.skyc('#1f56e6','#9fd0ff','#9fd0ff');r.light(sun=(-.35,.8,.55),sunc=(1.0,1.03,1.08),shade=(.44,.52,.9),center=(0,0,0),radius=10,rim=.35,rimc=(.7,.95,1));r.fog('#8fc4ff',150,.95)
        D=1.75;road(r,off,15,col='#4a63b8',M=T(0,-D,-2));P_box(r,T(0,-D-.6,0),400,1,70,'#1c7f86',id=250)
        bob=.10*math.sin(t*4.2)+.05*noise(t*3);y=lerp(-.62,-.20,fast)+bob*.7;pit=lerp(.02,.10,fast)+.035*math.sin(t*4.2+1);M=T(lerp(-1.6,.2,ss(u/4.5)),y,0)@RZ(pit);car(r,M,'FER',16,dist=off*1.4,tyre='soft')
        # water volume + crest line on the glass
        P_box(r,T(0,-D/2-.02,-24.0),240,D,53.0,'#1766ff',alpha=.50)
        for j in range(7):r.tube([(x,.02+.05*math.sin(x*1.7-t*9)+.03*math.sin(x*3.1+t*5),2.53) for x in np.linspace(-14+j*4,-10+j*4,12)],.055,'#e8f7ff',flags=NOSHADOW,id=88,round_=False)
        # bow waves + wake
        for k in(-1,1):
            for j in range(9):q=(t*3.2+j/9)%1;P_smoke(r,xf(M,(2.9-q*5.5,.50-y+.05+math.sin(q*PI)*(.5+.5*fast)-.55*0-.0,k*(1.0+q*1.3)))*np.array([1,0,1])+np.array([0,.02+math.sin(q*PI)*(.10+.22*fast),k*.25]),.12+.22*q*(1-q*.4),'#ffffff',j+int(k))
        for i in range(18):q=(t*2.4+i/18)%1;P_smoke(r,(M[0,3]-2.9-q*8,.15+math.sin(min(1,q*1.15)*PI)*(1.0+2.1*fast)*(.7+.5*rnd(i)),(rnd(i,3)-.5)*(1.0+q*2.6)),(.25+q*.8)*(1-q*.3),'#f4fbff',i)
        # bubbles, fish
        for i in range(22):q=(t*.9+rnd(i))%1;P_sphere(r,T(M[0,3]+(1.8 if i%2 else -1.8)-q*3.5+rnd(i,2),-1.1-D*.3+q*1.2,1.2+rnd(i,4)*.9),.04+.06*rnd(i,5),'#dff6ff',flags=NOSHADOW)
        for i in range(5):
            x=11-((u*4.2+i*5.3)%24);yy=-1.35+.16*math.sin(t*2+i*2)+.10*i;F=T(x,yy,1.9-.4*i)@RY(PI);r.draw(mesh('a3_fish',lambda b:(b.sphere(.3,S(1.4,.8,.45),'A',0,12,8),b.extrude([(-.35,0),(-.72,.26),(-.72,-.26)],.05,T(0,0,-.025),'A'),b.sphere(.05,T(.26,.06,.10),'#17131c',0,8,6),b.sphere(.05,T(.26,.06,-.10),'#17131c',0,8,6))),F@RY(.2*math.sin(t*9+i)),[ORANGE,YEL,PINK,TEAL,ORANGE][i])
        # half drowned world going past
        for i in range(26):P_pine(r,T(((i*11-off)%170)-78,-3.0-rnd(i),-13-(i%4)*5)@S(1.5+rnd(i,2)*.8)@RZ(.06*math.sin(t*2+i)),['#1f8a6d','#17705c'][i%2])
        x=((40-off*.9)%95)-40;P_rbox(r,T(x,.05+.1*math.sin(t*3),-6)@RZ(.2+.1*math.sin(t*3)),3.4,.5,.9,'#ffffff',.05);P_box(r,T(x,.35+.1*math.sin(t*3),-6)@RZ(.2+.1*math.sin(t*3)),3.0,.1,.94,RED)
        dx=lerp(9.5,-8.5,pr(t,485.7,2.1));P_duck(r,T(dx,-.16+.07*math.sin(t*5),1.98)@RY(.12*math.sin(t*4))@RZ(.10*math.sin(t*6))@S(.52))
        k=ss(u/4.8);r.cam((lerp(2.4,.9,k),lerp(.70,.85,k),lerp(7.8,8.7,k)),(lerp(.6,.3,k),lerp(-.02,.14,k),0),38,roll=.02*math.sin(t*2.1))
    def over(s,t,g,r):
        rain(g,t,60,a=.5)
        k=back(pr(t,483.2,.3))
        with g.at(1600,215,k*.86,3):
            g.rect(-300,-150,600,300,'#101a4a',1,18,8,sh=12)
            if 1:
                with g.at(0,0,1):
                    d=keys(t,[(483.4,.1),(484.8,.4),(485.8,1.1),(487.6,2.5)]);g.text('DEPTH',-268,-88,56,'#7fe9ff','bar9');g.text(f'{d:.1f} m',-268,70,130,'#ffffff',maxw=370);g.rect(190,-110,60,220,'#24306e',1,12,6);h=208*min(1,d/2.6);g.rect(196,104-h,48,h,'#2f9bff',1,8);[g.line(190,-70+i*45,212,-70+i*45,'#ffffff',5) for i in range(4)]
        if t>485.42:
            v=int(300*eo(pr(t,485.0,.46)));g.slab('300',330,235,190,'#ffffff',stampk(t,485.46) if t>485.46 else 0,-6);t>485.95 and g.slab('KM/H',720,255,100,YEL,stampk(t,486.0),-6)
        if 486.35<t:p=r.project((lerp(9.5,-8.5,pr(t,485.7,2.1))+.6,1.3,1.45));p[0]>820 and g.bubble('?!',p[0]+90,p[1]-70,64,back(pr(t,486.35,.2))*cl((p[0]-820)/160)*cl((1290-p[0])/110),(-40,70))
@scene(487.75,491.15)
class Lamps:
    """count the lampposts between first and second"""
    X=lambda s,i:-6-i*9.0
    def __init__(s):s.f=tex('a3_fin',1024,128,lambda g:[g.rect(i*32,j*32,32,32,INK if (i+j)%2 else '#ffffff') for i in range(32) for j in range(4)])
    def world(s,t,r):
        r.skyc('#101c78','#3f7dff','#2a55d8');r.light(sun=(.55,.7,.35),sunc=(.80,.9,1.18),shade=(.38,.42,.9),radius=16,rim=.35,rimc=(1,.8,.5));r.fog('#3f7dff',210,.9);ground(r,'#157c84',-.05);road(r,0,13,col='#33489c')
        car(r,T(2.6+ (t-487.75)*3.0,.02,.6),'FER',16,dist=t*30,tyre='soft');spray(r,T(2.6+(t-487.75)*3,.02,.6),t,10,sz=.3,back_=4)
        for z in(-7.6,7.6):P_box(r,T(-1,3,z),.5,6,.5,'#ffffff')
        P_screen(r,T(-.7,6.2,0)@RY(PI/2),15.8,1.9,s.f,frame=RED);P_box(r,T(-1.6,.015,0),1.6,.02,13,'#ffffff',flags=NOSHADOW)
        cx=keys(t,[(487.7,13.5),(488.0,12),(489.62,-120),(491.2,-128)],lambda x:x if .0 else ss(x)*.35+x*.65)
        for i in range(1,15):
            x=s.X(i);t0=487.95+(i-1)*.1225;on=t>=t0;M=T(x,0,-7.9);P_cyl(r,M,.14,6.2,'#24306e');r.tube([(x,6.1,-7.9),(x,6.9,-7.3),(x,6.9,-5.6)],.11,'#24306e');P_rbox(r,T(x,6.75,-5.3),.55,.25,1.1,'#24306e',.04);P_box(r,T(x,6.58,-5.3),.45,.10,.95,'#ffd98a' if on else '#53609c',flags=UNLIT if on else 0)
            if on:k=back(pr(t,t0,.2));P_board(r,T(x+.4,4.4,-6.9)@RY(PI/2)@S(k),2.7,2.7,s.num(i))
        xv=s.X(14)-5.5;car(r,T(xv,.02,1.0),'RBR',3,dist=t*20,driver='VER',tyre='inter');spray(r,T(xv,.02,1.0),t,10,sz=.3,back_=4)
        for i in range(20):P_pine(r,T(-140+i*8,0,-17-rnd(i)*7)@S(1.8+rnd(i,2)),'#17606c');P_pine(r,T(-140+i*8+3,0,16+rnd(i)*7)@S(1.8+rnd(i,2)),'#17606c')
        hy=keys(t,[(487.7,1.5),(488.25,3.6),(489.3,3.2),(489.8,1.3),(491.2,1.05)]);cz=keys(t,[(487.7,2.6),(488.3,1.2),(489.3,.8),(489.8,2.6),(491.2,2.8)]);r.cam((cx,hy,cz),(cx-12,keys(t,[(487.7,2.0),(488.3,3.3),(489.3,3.0),(489.8,1.9),(491.2,1.75)]),keys(t,[(487.7,-.6),(488.3,-2.6),(489.3,-2.4),(489.9,.2),(491.2,.2)])),44)
    def num(s,i):return tex(f'a3_n{i}',256,256,lambda g:(g.circle(128,128,116,RED if i==14 else YEL,1,12),g.text(str(i),128,184,160 if i<10 else 140,'#ffffff' if i==14 else INK,al='c')))
    def over(s,t,g,r):
        rain(g,t,60,a=.5)
        if t>489.5:g.slab('14',480,330,330,YEL,stampk(t,489.54),-5,depth=(14,17),ink=24)
        if t>489.94:g.slab('SECONDS',500,560,110,'#ffffff',stampk(t,489.98),-5)

@scene(491.15,498.2)
class Physics:
    """the statue of PHYSICS cracks, resigns and leaves for good. then things stop falling down"""
    CR=[[(.05,.52),(-.02,.44),(.05,.36),(-.05,.26),(.03,.16)],[(-.02,.44),(-.11,.40),(-.15,.33)],[(.05,.36),(.13,.31),(.14,.22)],[(-.05,.26),(-.12,.20),(-.10,.12)]]
    def __init__(s):s.pl=sign('PHYSICS','#4b4f6b','#d9dcea',512,128);s.br=tex('a3_gone',512,256,lambda g:(g.rect(8,8,496,240,None,1,20,10,RED),g.text('GONE.',256,110,104,RED,al='c'),g.text('BACK NEVER.',256,212,74,RED,al='c',maxw=460)),'#fffdf5')
    def world(s,t,r):
        u=t-491.15;r.skyc('#1fa7c9','#fff0a8','#fff0a8',sun=True,sund=(-.6,.42,-.8),sunsize=.09);r.light(sun=(-.45,.75,.6),shade=(.5,.5,.86),center=(.3,1,0),radius=8,rim=.35,rimc=(1,.95,.7));r.fog('#d8f2c4',260,.9);ground(r,'#58c98a',-.05)
        up_=ss(pr(t,496.35,2.6));fl=lambda i,a=.05:a*math.sin(t*1.7+i*2.1)*cl(up_*3)
        P_cyl(r,T(0,-.03,0),4.6,.05,'#bfc6e2');P_cyl(r,T(0,.02,0),3.2,.08,'#d9dcea')
        for a in range(9):
            an=a*.7+.3;y=(1.1+rnd(a)*1.3)*up_
            if math.sin(an)>.6:continue
            if up_<=0:P_sphere(r,T(math.cos(an)*3.9,.0,math.sin(an)*3.6)@S(1,.06,.7),.55,'#7fc4ff',flags=NOSHADOW)
            else:q=.55+.45*cl(up_*2.5);P_sphere(r,T(math.cos(an)*3.9,.05+y+fl(a),math.sin(an)*3.6)@S(lerp(1,.62,cl(up_*2.5)),lerp(.06,.5,cl(up_*2.5)),lerp(.7,.6,cl(up_*2.5))),.55*q,'#7fc4ff')
        P_rbox(r,T(0,.25,0),1.7,.4,1.7,'#c3c7dc',.05);PY=.55*up_+fl(3,.04);PT=T(0,PY,0)@RZ(.06*up_*math.sin(t*1.1));P_rbox(r,PT@T(0,.85,0),1.25,.9,1.25,'#d9dcea',.04);P_rbox(r,PT@T(0,1.35+.18*up_,0),1.5,.14,1.5,'#c3c7dc',.04)
        P_screen(r,PT@T(0,1.0,.64),1.05,.27,s.pl,frame='#aeb3cc',depth=.02)
        ST='#d9dcea';sk=dict(outfit=None,c1=ST,legs='#c3c7dc',skin=ST,hair='puff',hairc='#eef0f8',shoe='#aeb3cc');top=1.42
        sh=math.sin(PI*pr(t,493.15,.75));sh=sh**.6 if sh>0 else 0;t1,t2=493.95,494.5
        ball=None
        if t<t1:
            hd=((lerp(.12,.24,sh),lerp(.72,1.05,sh),lerp(-.34,-.56,sh)),(lerp(.34,.24,sh),lerp(1.05,1.05,sh),lerp(.16,.56,sh)));o=fig(r,T(0,top,0)@RY(-PI/2),mood='neutral' if t<492.4 else 'worried',hands=hd,hr=(0,-.05*sh,.24*sh),**sk);ball=T(0,top,0)@RY(-PI/2)@T(.37,1.13,.12)
        elif t<t2:
            k=(t-t1)/(t2-t1);o=fig(r,T(1.5*k,lerp(top,.08,k)+math.sin(PI*k)*.55,.55*k)@RY(lerp(-PI/2,-.35,ss(k*1.6))),mood='smug',hands=((.2,.95,-.4),(.2,.95,.4)),feet=((.12,.1,-.11),(-.1,.16,.11)),**sk)
        else:
            d,w=walk(t-t2,3.3,.95);o=fig(r,T(1.5,.08*(1-pr(t,495.3,.3)),.55)@RY(-.10)@T(d,0,0),mood='angry',**w,**sk) if t<497.4 else None
        # the cracks stay on him wherever he goes
        if t>492.32 and o is not None:
            k=eo(pr(t,492.32,.22));TM_=o['torso']
            for Q in s.CR:
                n=max(2,int(round(1+k*(len(Q)-1))));L_=[]
                for z,y in Q[:n]:dx=float(np.interp(y,[.0,.08,.2,.34,.46,.54],[.135,.14,.135,.15,.155,.125]));dz=float(np.interp(y,[.0,.08,.2,.34,.46,.54],[.17,.175,.165,.19,.215,.19]));L_.append((dx*math.sqrt(max(0,1-(z/dz)**2))**.8+.006,y,z))
                for a,b in zip(L_,L_[1:]):r.tube([a,b],.0125,INK,TM_,flags=NOSHADOW|NOINKI)
        # his ball: dropped, left behind, later it forgets to stay down
        if t<493.1:P_sphere(r,ball,.11,RED)
        else:
            q=t-493.1;y=top+1.13-4.6*q*q;by=max(.19,y)
            if y<.19:e=q-.512;by=.19+abs(math.sin(e*7))*.45*math.exp(-e*3.2)
            P_sphere(r,T(.12+min(q,1.1)*.42,by+2.0*up_+fl(9),.37+min(q,1.1)*.95),.11,RED)
        for i in range(16):
            q=t-492.34-(i%4)*.05;a=i*.8
            if 0<q:qq=min(q,1.05);y=top+1.0+q*1.2-4.9*q*q;P_box(r,T(math.cos(a)*(.25+qq*1.0),max(.13,y)+(1.0+rnd(i)*1.6)*up_+fl(i),math.sin(a)*(.25+qq*.8)+.15)@RX((min(q,.8))*7+i+up_*2)@RZ(i),.10,.07,.07,ST)
        if t>494.6:k=bounce(pr(t,494.6,.5));P_screen(r,PT@T(0,lerp(4.6,1.96,k)+.18*up_,.1)@RZ(.06*math.sin(t*5)*(1-pr(t,495,1.5))+.03),1.5,.75,s.br,frame=RED);k>=1 and [P_cyl(r,PT@T(x,1.42+.18*up_,.05),.03,.22,'#8b8f99') for x in(-.4,.4)]
        o=rob(r,T(-1.75,.10,1.15)@RY(-PI/2+.2),'race',hands=((.06,.70,-.34),(.30,1.10,.12)),hr=(0,0,0));h=o['handR'][:3,3];r.tube([(h[0],h[1]-.25,h[2]),(h[0]-.01,h[1]+.3,h[2]-.01),(h[0]-.02,2.65,h[2]-.02)],.018,'#24222b')
        Rainpaper.umb()
        r.draw(mesh('a3_umb'),T(h[0]-.02,2.32,h[2]-.02)@S(.70),'#2f5bff','#fff4df','#17335e')
        for i in range(26):
            a=i*2.4;R=8+rnd(i)*14;x,z=math.cos(a)*R,-abs(math.sin(a))*R-3.5;(P_pine if i%3 else P_tree)(r,T(x,0,z)@S(1.4+rnd(i,2)),['#1f9a5d','#2aae6c'][i%2])
        k=ss(u/7);r.cam(spline(t,[(491,(1.7,1.7,6.0)),(492.6,(.55,2.1,4.9)),(493.9,(.4,2.0,6.0)),(495.0,(.0,1.75,7.2)),(498.3,(.2,1.75,6.7))]),spline(t,[(491,(.1,1.62,0)),(492.6,(0,1.72,0)),(493.9,(.1,1.45,0)),(495,(-1.0,1.42,0)),(498.3,(-1.05,1.50,0))]),42)
    def over(s,t,g,r):
        if t<493.3:g.bubble("Physics says that's impossible.",1530,235,62,back(pr(t,491.32,.22)),(470,60),YEL,maxw=520)
        if t>494.5:
            L=[('SLICKS IN A FLOOD',[494.7]),("BECAUSE HE'S BATMAN",[495.54]),("THAT'S CORRECT",[496.40,497.48])];k=back(pr(t,494.5,.3))
            with g.at(355,350,k*.84,-3):
                g.rect(-320,-200,640,390,'#fffdf5',1,14,8,sh=13);g.rect(-320,-200,640,86,TEAL,1,14,8);g.text('EXPLANATION',0,-138,58,'#ffffff',al='c')
                for i,(a,ts) in enumerate(L):
                    y=-60+i*92;g.rect(-288,y-34,56,56,'#ffffff',1,8,7);g.text(a,-208,y+14,44,maxw=440)
                    for j,q in enumerate(ts):
                        if t>q:z=lerp(1.8,1,eo(pr(t,q,.14)));P=[(-286+j*506,y-10),(-262+j*506,y+16),(-222+j*506,y-46)];g.stroke(P,GREEN if j==0 else RED,17*z,smooth=False)
        g.standings(t,495.55,498.4,12,5,1500,130)

# ================================================================ MONZA
def tableL(g,t,t0,t1,n,top=5,x=60,y=140):
    """the championship table sliding in from the left edge"""
    if t<t0 or t>t1+.3:return
    k=eo5(pr(t,t0,.45))*(1-ei(pr(t,t1,.3)))
    with g.at(-(1-k)*(1960-x)-(1-k)*(x+400),0):g.standings(t,t0,t1,n,top,x,y)
def monza_sky(r,c=(0,0,0),R=14,k=0.):
    r.skyc('#ff7a1f','#ffe9a0','#ffe9a0');r.light(sun=(-.5,.6,.62),sunc=(1.08,1.0,.88),shade=(.62,.38,.6),center=c,radius=R,rim=.3,rimc=(1,.9,.5));r.fog('#ffe0a0',260,.9)
def broom(r,M):
    r.draw(mesh('a3_broom',lambda b:(b.tube([(0,.12,0),(-1.15,1.02,0)],.025,'#c98a4a'),b.box(.16,.09,1.9,T(0,.17,0),'A',0,.02),[b.box(.13,.13,.055,T(.015,.065,-.9+i*.075),'B') for i in range(25)])),M,'#7a1020',YEL)
trans(498.2,'panels',.45)
@scene(498.2,504.6)
class Sweep:
    """he swept the sprint and the grand prix. with a broom."""
    def __init__(s):s.fz=sign('FORZA ROBERTO','#ffffff',RED,1024,192);s.l1=sign('SPRINT',INK,'#d5dbe6',256,64);s.l2=sign('GRAND PRIX',INK,YEL,256,64)
    def world(s,t,r):
        u=t-498.2;xr=-3.2+(t-500.6)*1.35;monza_sky(r,(xr,0,0),13);ground(r,'#b8c94a',-.05);road(r,0,12,col='#6d5f72')
        for sg in(-1,1):
            for i in range(7):fans(r,T(-34+i*6.3+(2 if sg>0 else 0),abs(math.sin(t*6+i*1.7))*.13,sg*13.5),i,TIF)
            for i in range(24):P_box(r,T(-38+i*2.2,.5,sg*9.3),2.1,1.0,.18,[RED,'#ffffff','#1f9a4d'][i%3])
        for i in range(4):P_stand(r,T(-46+i*32,0,-21),cols=TIF[:5],w=31,roof='#fff4df',t=t+i,seed=i)
        k=bounce(pr(t,500.36,.7));P_screen(r,T(-12,9.0-2.9*k,-14.6),16,3.0*k+.01,s.fz,frame='#8f1218') if k>0 else None
        for i in range(16):P_tree(r,T(-50+i*7,0,-46-rnd(i)*8)@S(3+rnd(i,2)),['#f29a2e','#e0662a','#ffc23a'][i%3],'#6b4326')
        # flags on poles, waved by the front row
        for i in range(12):
            sg=-1 if i%2 else 1;x=-30+i*4.6
            if sg<0 and -26<x<14:continue
            M=T(x,1.7,sg*10.3)@RX(sg*-.15)@RZ(.35*math.sin(t*3.2+i));P_cyl(r,M,.035,2.7,'#ffe9a0')
            for j in range(4):P_box(r,M@T(.27+j*.5,2.25+.09*math.sin(t*9-j*1.1+i),0),.52,.85,.03,RED if j!=3 or i%3 else YEL,id=90+i)
        # the broom
        rock=math.sin(t*5.3)*.05;_,w=walk(t,1.35);w['hands']=((.52+rock,1.02,-.10),(.36+rock,1.20,.12));w['hip']=(-.05,.73,0);rob(r,T(xr,.02,0),'race',**w,lean=(.18,0,0));hb=xr+1.45+rock;broom(r,T(hb,.02,0)@RZ(0))
        for x0,t0,z,sc,col,l in((0,502.45,.48,1.5,'#d5dbe6',s.l1),(0,503.42,-.50,2.3,YEL,s.l2)):
            xb=lambda q:-3.2+(q-500.6)*1.35+1.45+.32;x=xb(t0) if t<t0 else xb(t)+rock;j=max(0,math.sin(pr(t,t0,.3)*PI))*.25;til=.22*math.sin(pr(t,t0,.45)*PI*2)*(1-pr(t,t0,.45));P_trophy(r,T(x,.02+j,z)@RZ(-til)@S(sc),col);P_screen(r,T(x,.02+j,z)@RZ(-til)@T(0,.06*sc,.17*sc+.02),.34*sc,.10*sc,l,frame=INK,depth=.01)
        for i in range(60):
            x=hb+.92+rnd(i,1)*.55 if i<34 else -8+rnd(i,2)*20;z=(rnd(i,3)-.5)*1.8 if i<34 else (rnd(i,3)-.5)*9
            if i>=34 and abs(z)<1.0 and x<hb+.4:continue
            P_box(r,T(x,.05+(rnd(i,4)*.16 if i<34 else 0)+(abs(math.sin(t*8+i))*.05 if i<34 else 0),z)@RY(i)@RX(.3*rnd(i,6)),.14,.015,.10,[RED,'#ffffff','#1f9a4d',YEL][i%4])
        for i in range(30):P_box(r,T(-14+rnd(i,1)*30+math.sin(t+i),7-(t*1.1+rnd(i,2)*7)%7,-7+rnd(i,3)*13)@RX(t*4+i)@RY(i),.16,.012,.11,[RED,'#ffffff','#1f9a4d'][i%3])
        c=spline(t,[(498,(11.5,.65,2.3)),(500.0,(7.6,.9,3.3)),(501.7,(xr+5.4,1.35,4.4)),(504.7,(xr+3.6,1.45,4.0))]);q=spline(t,[(498,(0,2.6,-2)),(500,(-1,2.3,-1)),(501.7,(xr+.9,1.05,0)),(504.7,(xr+1.15,.95,0))]);r.cam(c,q,44)
    def over(s,t,g,r):
        if 499.5<t<501.9:g.slab('MONZA',560,300,210,'#ffffff',stampk(t,499.54)*(1-pr(t,500.95,.2)) if t>499.54 else 0,-4)
        if t>502.1:
            for t0,x,w,c in((502.24,1700,'SWEPT',YEL),):g.slab(w,x,650,88,c,stampk(t,t0),-6) if t>t0 else None
def deck(r,ext):
    M=T(0,0,-14*(1-ext));P_box(r,M@T(0,5.2,0),8.4,.5,3.4,'#fff4df');P_box(r,M@T(0,5.2,1.72),8.4,.5,.06,RED);P_box(r,M@T(0,5.0,-9),2.6,.5,15,'#d8c6b4')
    for x in(-1.2,1.2):r.tube([(x,4.8,-14),(x,3.6,-7),(x,4.9,-1.2)],.16,'#8f1218',M)
    for x in np.linspace(-4.1,4.1,9):P_cyl(r,M@T(x,5.45,1.6),.03,.75,'#c9ccd8')
    P_box(r,M@T(0,6.2,1.6),8.3,.06,.06,'#c9ccd8');P=M@T(0,5.45,-.35)@RY(-PI/2);P_podium(r,P,(YEL,'#c9ccd8','#d08a4a'));return M
@scene(504.6,511.2)
class Podium:
    """above the Tifosi. then nobody sings and even the hats stop"""
    ST=508.55
    def world(s,t,r):
        tt=min(t,s.ST);mv=1-pr(t,s.ST-.05,.06);monza_sky(r,(0,4,2),15);r.light(sun=(-.3,.75,.6),sunc=(1.08,1.0,.88),shade=(.76,.46,.6),center=(0,4,2),radius=15,rim=.3,rimc=(1,.9,.5));ground(r,'#8f4a50',-.05);ext=eo(pr(t,504.7,1.5));M=deck(r,ext)
        P_box(r,T(0,6.5,-19),46,13,8,'#fff4df')
        for i in range(8):P_box(r,T(-19.2+i*5.5,8.6,-14.95),3.4,2.2,.1,'#ff9a4a');P_box(r,T(-19.2+i*5.5,4.0,-14.95),3.4,3.0,.1,'#7a4a6a')
        P_box(r,T(0,11.6,-14.9),46,.8,.2,RED);P=M@T(0,5.45,-.35)@RY(-PI/2)
        b=abs(math.sin(tt*5))*.1*mv;look_=eio(pr(t,509.0,.4));fig(r,P@T(0,.85+b,-1.75),**ANTS,hands=((.1,.72,-.34),(.1,lerp(1.45,.72,1-mv),.34)),hr=(-.9*look_,0,0));nor=fig(r,P@T(0,.6+b,1.75),outfit='race',c1='#ff7a1a',c2='#ffffff',legs='#ff7a1a',glove='#17131c',head=dict(shell='#2ec4ff',trim='#ffffff',stripe='#ffc21a',visor='#20202a',glint='#ffffff'),hands=((.1,lerp(1.45,.72,1-mv),-.34),(.1,.72,.34)),hr=(.9*look_,0,0))
        rob(r,P@T(0,1.2,0),'race');P_trophy(r,P@T(.52,1.2,0)@S(.95),YEL)
        if t>509.95:   # one hat gives up and comes down on the man in third
            q=pr(t,509.95,.40);H_=nor['head']@T(0,.24+(1-q*q)*4.2/1.42,0)@RZ((1-q)*2.5+.12*math.sin((t-510.35)*24)*math.exp(-(t-510.35)*6)*(t>510.35));P_cyl(r,H_,.17,.13,RED);P_box(r,H_@T(.17,.02,0),.24,.025,.25,'#c4161d')
        for j in range(8):
            for i in range(-6,7):(fans if j<2 and abs(i)<4 else fansL)(r,T(i*6.2+(j%2)*2,abs(math.sin(tt*6+i*1.3+j*2.1))*.22*mv-.0,6.5+j*6.1),i+j*2+9)
        for i in range(5):P_stand(r,T(-62+i*31,0,60)@RY(PI),cols=TIF[:5],w=31,roof='#fff4df',t=tt*mv,seed=i%3)
        for i in range(22):P_tree(r,T(-88+i*8,0,78+rnd(i)*6)@S(4+rnd(i,2)*1.5),['#f29a2e','#e0662a','#ffc23a'][i%3],'#6b4326')
        cp=spline(t,[(504.4,(9,2.4,18)),(505.9,(11,6.4,9.5)),(507.4,(8.6,8.4,-2.4)),(508.5,(5.2,8.6,-5.4)),(511.4,(3.6,8.3,-5.0))])
        near=lambda p,d:np.linalg.norm(np.array(p)-np.array(cp))<d
        for i in range(64):
            ph=(tt*.75+rnd(i,1));n=int(ph);f=ph-n;x=-22+rnd(i,n+2)*44;z=6.5+rnd(i,n+5)*20;y=2.0+math.sin(PI*f)*(4.2+rnd(i,7)*4.2);rot=tt*6*(1-0)+i
            if i==7 and t>510.0:x,z=1.2,4.6;y=max(1.9,6.3-7*(t-510.0)**2)
            elif i==7:x,z=1.2,4.6;y=6.3 if t>s.ST else y
            if near((x,y,z),3.2):continue
            H=T(x,y,z)@RX(rot)@RZ(i);c=[RED,YEL,'#ffffff','#1f9a4d'][i%4];P_cyl(r,H,.22,.17,c);P_box(r,H@T(.2,.03,0),.3,.03,.32,c)
        # red smoke in the crowd: many thin soft puffs, not boulders
        for k in range(5):
            bx,bz=[(-13,11),(17,12),(-19,20),(12,22),(-7,17)][k]
            for i in range(26):ph=(tt*.16+i/26+rnd(k))%1;n=k*31+i;P_sphere(r,T(bx+(rnd(n,1)-.5)*(.8+4.2*ph)+2.2*ph,1.6+ph*6.2,bz+(rnd(n,2)-.5)*(.8+3.6*ph)),.32+1.25*ph,mixc('#ff3b30','#ffc0b0',ph*.9),flags=NOINKI|MATTEI,alpha=.34*(1-ph**1.6)*min(1,ph*9))
        r.cam(cp,spline(t,[(504.4,(0,5.0,0)),(505.9,(0,6.2,1)),(507.4,(-.6,6.3,3.5)),(508.5,(-1.2,6.4,5)),(511.4,(-1.0,6.5,5))]),46)
    def over(s,t,g,r):
        tableL(g,t,505.3,508.3,14)
        if t>508.6:   # the crowd noise meter dies on "sang"
            k=back(pr(t,508.62,.22));v=max(0,(118+4*noise(t*14))*(1-eo(pr(t,508.95,.35))));q=v/122
            with g.at(400,255,k,-2):
                g.rect(-330,-130,660,250,'#24222b',1,18,8,'#ffffff',sh=12);g.text('CROWD NOISE',-296,-62,60,YEL,'bar9')
                for i in range(20):on=i<q*20;g.rect(-296+i*20,-36,14,58,([GREEN,YEL,RED][min(2,i//8)] if on else '#4a4860'),1,3)
                g.text(f'{v:.0f}',210,62,128,'#ffffff' if v>=1 else RED,al='c',maxw=210);g.text('dB',-296,96,54,'#ffffff','bar9');v<1 and g.text('NOBODY SINGS',-214,96,54,RED,'bar9')
_PUF=[]
def _puffs():
    """soft smoke sprites: lumpy alpha, light on top, darker underneath"""
    if _PUF:return _PUF
    import cv2
    n=256;Y,X=np.mgrid[0:n,0:n].astype(np.float32)/n-.5
    for k in range(5):
        d=np.zeros((n,n),np.float32)
        for i in range(15):
            a=rnd(i,k)*6.28;R=.21*math.sqrt(rnd(i,k+20));cx,cy,q=math.cos(a)*R,math.sin(a)*R,.09+.075*rnd(i,k+40);d=np.maximum(d,np.clip(1.15-((X-cx)**2+(Y-cy)**2)/(q*q)*.62,0,1.15));
        d=cv2.GaussianBlur(d,(0,0),13);al=np.clip(d*1.05,0,1)**1.25;al*=np.clip((.5-np.hypot(X,Y))*5,0,1);up_=np.roll(d,14,0);L_=np.clip(.52+.75*(d-up_)-Y*.95,0,1);L_=cv2.GaussianBlur(L_,(0,0),6)
        row=[]
        for (lo,hi) in(((.80,.07,.10),(1.,.30,.20)),((.89,.17,.15),(1.,.56,.44)),((.95,.40,.33),(1.,.84,.75))):
            im=np.zeros((n,n,4),np.uint8)
            for c in range(3):im[...,2-c]=np.clip((lo[c]+(hi[c]-lo[c])*L_)*255,0,255)
            im[...,3]=np.clip(al*255,0,255);row.append(skia.Image.fromarray(im.copy(),colorType=skia.kBGRA_8888_ColorType,copy=True))
        _PUF.append(row)
    return _PUF
def puff2(g,x,y,rad,alpha,k,tone,rot=0.):
    """one soft puff at pixel x,y"""
    if alpha<=.01 or rad<2:return
    im=_puffs()[k%5];a=int(cl(tone)*1.999);f=cl(tone)*2-a
    with g.at(x,y,1,rot):
        R=skia.Rect.MakeXYWH(-rad,-rad,2*rad,2*rad);so=skia.SamplingOptions(skia.FilterMode.kLinear)
        for j,w in((a,1.),(a+1,f)):
            if j<3 and w>.02:g.c.drawImageRect(im[j],R,so,skia.Paint(Alphaf=alpha*w))
def P_bagman(r,M,t,**k):
    o=fig(r,M,'team','#3a3f6b','#8fd0ff',legs='#24263f',mood='neutral',**k);H=o['head'];P_box(r,H@T(0,.03,0),.36,.44,.34,'#d9a066',id=61)
    for z in(-.07,.07):P_box(r,H@T(.185,.06,z),.012,.07,.055,INK,id=61)
    return o
@scene(511.2,515.6)
class Hacked:
    """a man with a bag on his head versus the track PA"""
    def __init__(s):
        def cone(b):b.lathe([(.60,0),(.60,.31),(.5,.31),(.5,.26),(.44,.26),(.2,.10),(.16,.16),(0,.20)],24,['B','B','B','A','A','#24222b','#24222b'],0,RX(PI/2))
        s.cn=lambda:mesh('a3_spk',cone)
    def world(s,t,r):
        go=t>513.2;bt=max(0,1-((t-513.22)%.46)/.30) if go else 0;monza_sky(r,(0,2,0),12);r.skyc('#ff4f3a','#ffd36b','#ffd36b');ground(r,'#8f4a50',-.05)
        for i in range(5):P_stand(r,T(-58+i*32,0,-24),cols=TIF[:5],w=31,roof='#fff4df',t=t if go else 0,seed=i%3)
        for i in range(16):P_tree(r,T(-62+i*8,0,-46-rnd(i)*8)@S(3+rnd(i,2)),['#f29a2e','#e0662a','#ffc23a'][i%3],'#6b4326')
        # speaker stack, 3 wide 4 high
        for i in range(3):
            for j in range(4):
                jx=.03*bt*math.sin(i*9+j*5+t*60);M=T(1.8+i*1.92+jx,.95+j*1.9+(.05*bt*(j+1) if go else 0),-1.2)@RZ(jx);P_rbox(r,M,1.84,1.82,1.5,['#33364f','#3d4060'][(i+j)%2],.06);r.draw(s.cn(),M@T(0,-.02,.74-.13*(1-bt)+.12*bt)@S(1.32,1.32,1.1+.5*bt),RED if (i+j)%2 else YEL,'#d5dbe6')
        P_rbox(r,T(3.7,-.05+7.85,-1.2),6.1,.16,1.7,RED,.04)
        # flight case + laptop
        P_rbox(r,T(-1.9,.42,.5),1.5,.84,.8,'#7c4dff',.05);[P_box(r,T(-1.9+x*.72,.42,.92),.06,.84,.04,'#d5dbe6') for x in(-1,1)]
        def sc(g):
            g.fill('#0e2b3c')
            if t<512.3:
                for i in range(7):g.text(''.join('01<>#/%'[int(rnd(i*31+k,int(t*12))*7)] for k in range(20)),20,42+i*34,34,'#7dffb0','mono')
            else:g.rect(0,0,512,256,RED if int(t*6)%2 else '#c4161d');g.text('HACKED',256,160,96,'#ffffff',al='c',maxw=410)
        LM=T(-2.02,.86,.50)@RY(.12);P_box(r,LM@T(0,0,.1),.72,.035,.48,'#d5dbe6');P_screen(r,LM@T(0,.27,-.16)@RX(-.18),.72,.48,texlive('a3_hack',512,256,sc),frame='#d5dbe6',depth=.03)
        ty=.05*abs(math.sin(t*19));pl=eo(pr(t,512.95,.2));P_bagman(r,T(-2.75,.0,.62)@RY(-.45),t,hands=((.52,1.00+ty,-.10),(.50,lerp(1.04-ty,.96,pl),.12)),hr=(-.75*pl,-.12*(1-pl),.10*math.sin(t*9)*pl))
        r.tube([(-1.2,.2,.3),(-.4,.05,.7),(.4,.05,.1),(.95,.6,-.35)],.05,INK)
        # crowd in front loses its hats
        for i in range(-2,5):fans(r,T(i*6.1-1,abs(math.sin(t*6+i))*.05,9.6)@RX(.10+.10*bt if go else 0),i+3)
        for i in range(30):
            if go:
                q=(t-513.2)*1.0-(i%6)*.16;x=-4+rnd(i,1)*14;z0=4.6+rnd(i,2)*3
                if 0<q<1.9:H=T(x+q*(rnd(i,3)-.5)*4,1.75+q*6.0-4.4*q*q,z0+q*.7)@RX(q*9+i)@RZ(i);c=[RED,YEL,'#ffffff'][i%3];P_cyl(r,H,.24,.18,c);P_box(r,H@T(.2,.03,0),.3,.03,.32,c)
        sh=.05*bt;c=keys(t,[(511.1,(-.9,1.75,4.1)),(513.2,(-1.25,1.62,2.75))]) if t<513.2 else keys(t,[(513.2,(-3.4,2.8,14.4)),(515.8,(-1.8,2.8,13.2))]);q=keys(t,[(511.1,(-1.95,1.38,.4)),(513.2,(-2.0,1.34,.4))]) if t<513.2 else keys(t,[(513.2,(1.2,3.6,-1)),(515.8,(1.5,3.8,-1))]);r.cam((c[0]+sh*noise(t*40),c[1]+sh*noise(t*40,4),c[2]),q,42,roll=.05*bt*(1 if int((t-513.2)/.46)%2 else -1))
    def over(s,t,g,r):
        if t>513.2:
            p=r.project((3.7,4,-.4))
            for j in range(4):
                q=((t-513.22)/.46+j*.25*0)-j;f=q-0
                q=((t-513.22)%.92)/.92+j*.25;q-=int(q);g.circle(p[0],p[1],160+q*1300,None,.85*(1-q),34*(1-q)+4,['#ffffff',YEL][j%2])
            j=int((t-513.2)/.46)
            if t<515.45:g.slab(['BWOOM','DUN','DUN','BWAAA'][j%4],300+70*(j%2),620,130,'#ffffff',1.25-.25*eo(pr((t-513.2)%.46,0,.12)),-10+6*(j%3),f='bang')
        if t>513.45:   # what the hacked speakers are playing: title only
            k=eo5(pr(t,513.48,.32))
            with g.at(56-(1-k)*980,118,1,-1.5):
                g.rect(0,0,800,250,'#17131c',1,24,8,'#ffffff',sh=14);g.rect(24,24,202,202,'#e8252b',1,14,6)
                with g.at(125,125,1,(t-513)*150):g.circle(0,0,78,'#17131c',1,5);g.circle(0,0,56,None,1,3,'#5b5470');g.circle(0,0,26,YEL);g.line(0,-70,0,-34,'#8b8f99',6)
                g.text('NOW PLAYING',254,62,40,YEL,'bar9',track=2)
                for i in range(9):h=10+34*abs(math.sin(t*(7+i%4*2.3)+i*1.7));g.rect(640+i*15,64-h,10,h,'#ff5a4a',1,3)
                g.text('Something in the Way',254,138,56,'#ffffff','inter8',maxw=520);g.rect(254,176,520,14,'#4a4458',1,7);q=cl((t-513.2)/8+.02);g.rect(254,176,520*q,14,RED,1,7);g.circle(254+520*q,183,13,'#ffffff')
@scene(515.6,519.45)
class Void:
    """red smoke. the fans hold the flares. he stands there. one slow orbit into the visor"""
    FN_=[(-1.75,2.15),(1.85,2.0),(-3.95,1.2),(4.0,1.0),(-3.3,3.0),(3.5,2.7)]       # fans with flares, in front and at the sides
    BK_=[(-2.6,-2.0),(2.4,-2.2),(-.9,-3.4),(1.0,-3.8),(-4.4,-3.0),(4.4,-3.2),(-3.4,-4.6),(3.3,-4.8)]   # columns behind him
    def src(s,k):
        if k<6:x,z=s.FN_[k];sg=1 if x<0 else -1;return np.array([x+sg*.10,.62,z])
        x,z=s.BK_[k-6];return np.array([x,-1.9,z])
    def camr(s,t):
        az,d,h,gy=spline(t,[(515.4,(-1.02,5.6,.75,1.15)),(516.5,(-.42,5.0,1.15,1.15)),(517.5,(.16,3.6,1.5,1.35)),(518.3,(.10,2.2,1.62,1.56)),(519.6,(.0,1.45,1.63,1.60))]);return (math.sin(az)*d,h,math.cos(az)*d),(0,gy,0)
    def puffs(s,t):
        """(pos,radius,alpha,sprite,tone,rot) sorted by age"""
        o=[]
        for k in range(14):
            N=20 if k<6 else 17;life=3.4 if k<6 else 5.2;b=s.src(k)
            for i in range(N):
                q=((t-505)/life+i/N+rnd(k,5)*.7)%1;n=k*40+i;cy=int((t-505)/life+i/N+rnd(k,5)*.7);w=.10+q*1.25
                p=b+np.array([(rnd(n,cy+1)-.5)*w+.30*math.sin(q*5+k+t*.6)*q+(.55 if b[0]<0 else -.10)*q*q,(2.7 if k<6 else 5.4)*(q**.82),(rnd(n,cy+2)-.5)*w*.8]);o.append((p,(.14+(.66 if k<6 else 1.25)*q),(.70 if k<6 else .86)*min(1,q*14)*(1-q)**.8,n,cl(.05+q*1.05),n*37+t*(8 if i%2 else -8)))
        for i in range(22):   # a low bank of haze behind the step
            x=((i*1.93+t*(.25+.2*rnd(i,1)))%11)-5.5;o.append((np.array([x,-1.25+.75*rnd(i,2)+.12*math.sin(t*.7+i),-1.7-2.6*rnd(i,3)]),.95+.6*rnd(i,4),.62,i+900,.25+.5*rnd(i,5),i*40+t*5))
        return o
    def world(s,t,r):
        c,q=s.camr(t);r.cam(c,q,36);r.skyc('#ff2f2a','#ff8a4a','#c4161d')
        def bg(g):
            g.grad('#d81f2a','#ff9a52',0,0,1920,760);g.grad('#ff9a52','#a3141f',0,760,1920,320);cc=np.array(c)
            for p,rad,a,n,tone,rot in s.puffs(t):
                if np.linalg.norm(p-cc)>np.linalg.norm(cc-np.array([0,1.2,0])):x,y,z=r.project(p);z>.4 and puff2(g,x,y,rad*1662/z,a,n,tone,rot)
        backdrop(r,bg);r.light(sun=(-.55,.5,.7),sunc=(1.05,.98,.95),shade=(.45,.26,.42),center=(0,1.0,0),radius=5,rim=.9,rimc=(1,.72,.35));r.fog('#ff5a3a',26,.45)
        P_rbox(r,T(0,-.3,0),2.0,.6,1.8,YEL,.04);P_box(r,T(0,-.95,0),6.6,.7,2.6,'#fff4df')
        rob(r,T(0,0,0)@RY(-PI/2),'race',sq=1+.006*math.sin(t*1.6))
        for k,(x,z) in enumerate(s.FN_):
            if np.hypot(c[0]-x,c[2]-z)<1.15:continue
            sw=.05*math.sin(t*2.4+k*1.7);sg=1 if x<0 else -1;hp=s.src(k);M=T(x,-1.62,z)@RY(PI/2+(.35 if x<0 else -.35));L_=np.linalg.inv(M)@np.array([hp[0]+sw,hp[1]-.36,hp[2],1.]);side=0 if L_[2]<0 else 1;hd=[(.1,.72,-.34),(.1,.72,.34)];hd[side]=tuple(L_[:3]);o=fig(r,M,'team',[RED,YEL,'#ffffff',RED,'#c4161d',YEL][k],'#ffffff',legs='#2b2c44',skin=k%5,hair=['short','puff','long','side'][k%4],hairc=['#3a2618','#a06a3a','#1d1a20'][k%3],mood='happy',hands=hd);h=o['handL' if side==0 else 'handR'][:3,3]
            P_cyl(r,T(h[0],h[1]-.14,h[2]),.030,.42,'#8f1218');P_sphere(r,T(h[0],h[1]+.31,h[2]),.055+.012*math.sin(t*40+k),'#fff0a8',flags=UNLIT)
        for i in range(34):q=(t*.24+rnd(i))%1;P_sphere(r,T(-3+rnd(i,2)*6+.2*math.sin(t+i),-.4+q*3.6,-.9-rnd(i,3)*2.6 if i%3 else .9+rnd(i,3)),.016,YEL,flags=UNLIT|NOSHADOW)
    def over(s,t,g,r):
        c,_=s.camr(t);cc=np.array(c);H=r.project((0,1.62,0));B=r.project((0,.9,0));d0=np.linalg.norm(cc-np.array([0,1.2,0]))
        for p,rad,a,n,tone,rot in s.puffs(t):
            d=np.linalg.norm(p-cc)
            if d<=d0:
                x,y,z=r.project(p)
                if z<.55:continue
                R=rad*1662/z;hr=260*1.45/H[2]*1.1;gap=min(math.hypot(x-H[0],y-H[1])-R*.72-hr*.8,abs(x-B[0])-R*.6-hr*.45 if y>H[1] else 1e9);puff2(g,x,y,R,a*cl(gap/(R*.5+60)+.25)*cl((z-.55)/.7),n,tone,rot)

# ================================================================ THE RESULTS RUN
def coin(r,M,c=YEL):P_cyl(r,M@T(0,-.05,0),.30,.10,c);P_cyl(r,M@T(0,-.06,0),.20,.12,'#ff9d1a')
@scene(519.45,524.2)
class Madrid:
    """Max's lead is bleeding points. a plaster the size of a door goes on the car, and he wins the brand new street race"""
    V=27.
    def __init__(s):s.md=sign('MADRID','#ffffff','#e8452b',1024,160);s.nw=sign('BRAND NEW STREET RACE',INK,YEL,1024,96);s.ck=tex('a3_chk',256,1024,lambda g:[g.rect(i*64,j*64,64,64,INK if (i+j)%2 else '#ffffff') for i in range(4) for j in range(16)])
    def block(s,r,M,n):
        """one Madrid street front: shop, awning, three floors of windows with balconies"""
        def f(b,k):
            b.box(12.4,12+k*1.6,9,T(0,6+k*.8,0),'A');b.box(12.8,.5,9.5,T(0,12+k*1.6,0),'B');b.box(12.5,.3,9.2,T(0,3.5,0),'B')
            for i in range(4):
                x=-4.65+i*3.1;b.box(2.1,2.4,.1,T(x,1.35,4.52),'#3a3f6b')
                for j in range(2+(k>1)):
                    y=5.4+j*3.4;b.box(1.35,2.1,.1,T(x,y,4.53),'C');b.box(1.75,.12,.62,T(x,y-1.12,4.8),'B');b.box(1.75,.07,.07,T(x,y-.45,5.08),'#24222b');[b.box(.06,.6,.06,T(x+q*.8,y-.76,5.08),'#24222b') for q in(-1,-.5,0,.5,1)]
        k=n%3;c=['#ff8a5c','#ffd36b','#ff6f7f','#fff0d0','#ffb08a','#8fd6c8'][n%6];r.draw(mesh(f'a3_mblk{k}',lambda b:f(b,k)),M,c,'#fff8ea','#3f8fd8')
        for i in range(4):P_box(r,M@T(-4.65+i*3.1,2.75,5.1)@RX(.42),2.5,.09,1.3,[RED,'#ffffff',TEAL,YEL][(i+n)%4])
    def plaster(s,r,M,L_=2.7,W=.72):
        P_box(r,M,L_-W*.7,.085,W,'#f6bd8d',id=77);[P_cyl(r,M@T(q*(L_/2-W*.35),-.0425,0)@S(.7,1,1),W/2,.085,'#f6bd8d',id=77) for q in(-1,1)];P_box(r,M@T(0,.05,0),L_*.30,.03,W*.86,'#fff2e2')
        for sg in(-1,1):
            for i in range(3):
                for j in(-1,0,1):P_cyl(r,M@T(sg*L_*(.24+.08*i),.036,j*W*.27),.028,.016,'#c98a5e',flags=NOSHADOW|NOINKI)
    def world(s,t,r):
        X=(t-519.45)*s.V;FX=(523.10-519.45)*s.V+3.1;RX_=(521.62-519.45)*s.V+3.1;r.skyc('#29b6ff','#fff3c9','#fff3c9');r.light(sun=(-.16,.90,.40),shade=(.62,.52,.78),center=(X+1,0,0),radius=17);r.fog('#ffe9c0',210,.9);ground(r,'#ffcf8a',-.05);road(r,0,13.4,col='#77718c',kerb='#e8452b',M=T(60,0,0))
        for i in range(int(X/14)-2,int(X/14)+11):
            for sg in(-1,1):
                n=i*2+(sg>0)
                if i%4==3:   # side street with trees
                    [P_tree(r,T(i*14+q,0,sg*(15+3*q*q*.02))@S(1.7),['#2f9e55','#46b868'][n%2]) for q in(-3,3)];continue
                s.block(r,T(i*14,0,sg*17.0)@RY(0 if sg<0 else PI),n)
        for i in range(int(X/4)-7,int(X/4)+26):
            for sg in(-1,1):P_rbox(r,T(i*4+2,.5,sg*8.35),3.9,1.0,.32,['#ffffff','#e8452b',YEL][i%3],.05)
            if i%4==0:
                for sg in(-1,1):n=i+(sg>0);P_cyl(r,T(i*4,0,sg*9.6),.07,5.6,'#24222b');P_sphere(r,T(i*4,5.7,sg*9.6),.34,'#fff6d8')
        # crowd leaning over the barriers
        for i in range(int(X/2)-12,int(X/2)+40):
            for sg in(-1,1):
                n=i*2+(sg>0)
                if rnd(n)>.35:y=abs(math.sin(t*7+n*1.9))*.12;c=[RED,BLUE,YEL,'#ffffff',TEAL,ORANGE][int(rnd(n,2)*6)];P_box(r,T(i*2+rnd(n,3),.95+y,sg*9.1),.44,1.1,.34,c);P_sphere(r,T(i*2+rnd(n,3),1.68+y,sg*9.1),.18,kit.SKIN[int(rnd(n,4)*5)])
        # ribbon across the brand new street
        tb=521.62;q=t-tb
        if q<0:
            P_box(r,T(RX_,1.15,0),.05,.42,15.6,'#e8252b')
            for a in(.7,-.7):P_box(r,T(RX_-.06,1.2,0)@RX(a),.07,.34,1.5,'#ff5a4a')
            P_sphere(r,T(RX_-.08,1.2,0),.22,'#ff5a4a')
        elif q<1.6:
            for sg in(-1,1):
                P_=[(RX_+q*18*(1-j/5)**1.5*min(1,q*4)/2.4,max(.06,1.15+.7*math.sin(j*1.3+t*9)*min(1,q*4)-q*.9*(1-j/6)),sg*(7.6-j*1.25)) for j in range(6)];r.tube(P_,.11,'#e8252b')
            for i in range(16):z=(rnd(i)-.5)*6;y=1.2+(1.5+2*rnd(i,2))*q-4*q*q;y>.05 and P_box(r,T(RX_+q*(10+14*rnd(i,3)),y,z)@RX(t*9+i)@RY(i),.3,.02,.18,'#ff5a4a')
        # finish line and gantry
        P_screen(r,T(FX,.02,0)@RX(-PI/2),2.2,13.2,s.ck,depth=.01)
        for z in(-7.6,7.6):P_box(r,T(FX,3.3,z),.6,6.6,.6,'#8f1f12')
        P_screen(r,T(FX-.35,6.3,0)@RY(-PI/2),15.6,2.3,s.md,frame='#8f1f12');P_screen(r,T(FX-.35,4.75,0)@RY(-PI/2),15.6,.8,s.nw,frame='#8f1f12');P_screen(r,T(FX+.35,6.3,0)@RY(PI/2),15.6,2.3,s.md,frame='#8f1f12')
        MV=T(X,.02,1.5+.10*math.sin(t*1.9));car(r,MV,'RBR',3,dist=X,driver='VER',tyre='hard')
        g1=keys(t,[(519.4,24),(520.9,20),(521.7,8.0),(522.4,6.9),(523.1,8.4),(524.3,10)]);car(r,T(X-g1,.02,-2.4+.12*math.sin(t*2.3)),'FER',16,dist=X-g1,tyre='hard');car(r,T(X-g1-8.5-1.5*math.sin(t),.02,1.2),'MER',12,dist=X-g1,driver='ANT',tyre='hard')
        # his points leak out until the plaster lands
        for i in range(40):
            t0=519.2+i*.05
            if t<t0 or t0>520.80:continue
            q=t-t0;x0=(t0-519.45)*s.V-1.0
            if q<1.1 and x0>-30:y=max(.10,1.0+3.4*q-7.5*q*q);coin(r,T(x0+min(q,.6)*15,y,1.5+(1 if i%2 else -1)*(.55+min(q,.6)*(1.0+rnd(i)*1.4)))@RX(q*9 if y>.11 else 0)@S(.72))
        if t>520.5:
            k=ei(pr(t,520.54,.26));sq=1+.18*math.sin(PI*pr(t,520.80,.2));D=MV@T(-1.0,lerp(6.5,1.20,k),lerp(1.6,0,k))
            for j,a in enumerate((.62,-.62)):s.plaster(r,D@T(0,.07*j,0)@RY(a)@S(sq,1,sq),3.0,.86)
        if t>520.95:
            k=ei(pr(t,520.96,.2));s.plaster(r,MV@T(1.75,lerp(4,.70,k),0)@RZ(-.12)@RY(.75),1.5,.46)
        if t>523.1:
            for i in range(130):
                q=t-523.1-rnd(i,9)*.35-max(0,(rnd(i,1)-.4))*1.0
                if q>0:P_box(r,T(FX-6+rnd(i,1)*52,max(.05,7.2+1.5*q-(1.4+2.2*rnd(i,2))*q*1.6),(rnd(i,3)-.5)*13)@RX(t*7+i)@RY(i),.26,.02,.18,[RED,YEL,'#ffffff',BLUE][i%4])
        c=spline(t,[(519.3,(X+8.2,2.0,6.4)),(520.3,(X+5.0,3.2,7.0)),(520.9,(X+3.2,3.7,6.6)),(521.6,(X+7.8,1.7,5.0)),(522.3,(X+3.6,2.4,6.3)),(522.9,(X-7.2,3.0,5.2)),(523.3,(X-6.6,2.6,5.0)),(523.8,(X+2.4,1.9,6.6)),(524.35,(X+8.6,1.5,4.6))]);q=spline(t,[(519.3,(X-.6,1.1,.6)),(520.3,(X-.8,1.0,1.0)),(520.9,(X-.6,1.0,1.2)),(521.6,(X-2.6,1.0,0)),(522.3,(X-1.6,1.1,-.6)),(522.9,(X+4,2.0,.6)),(523.3,(X+5,2.1,.8)),(523.8,(X+.4,1.5,1.0)),(524.35,(X-2.2,1.25,.4))]);j_=.06*math.sin((t-520.8)*60)*math.exp(-(t-520.8)*9) if t>520.8 else 0;r.cam((c[0],c[1]+j_,c[2]),q,46)
    def over(s,t,g,r):
        # the lead over Robert, straight from the season table: 38 after Spa, 32, 18 after Monza, 25 after Madrid
        k=eo5(pr(t,519.5,.35));w=keys(t,[(519.75,38),(520.05,32),(520.12,32),(520.72,18),(523.16,18),(523.5,25)]);win=t>523.16;leak=519.75<t<520.8
        with g.at(60-(1-k)*980,126+(5*math.sin(t*60) if leak else 0)*0,1,0):
            g.rect(0,0,760,214,CREAM,1,14,8,sh=12);g.rect(0,0,760,62,'#1b2350',1,14,8);g.text("MAX'S POINTS LEAD",26,47,48,'#ffffff','bar9',track=1);g.text('OVER ROBERT',736,46,36,YEL,'bar9','r')
            g.rect(26,96,500,84,'#d8d2c4',1,10,6);W_=500*w/40;g.rect(26,96,W_,84,GREEN if win else RED,1,10,6);g.text(f'{w:.0f}',636,176,124,GREEN if win else(RED if t<520.8 else INK),al='c')
            if leak:
                for i in range(7):q=((t-519.75)*2.2+i/7)%1;g.circle(26+W_+4+30*q+8*math.sin(i*4),140+q*q*170+i%3*8,13*(1-q*.6),RED,1-q**3,5)
            if t>520.78:
                z=lerp(2.2,1,eo(pr(t,520.80,.14)));xp=26+500*18/40
                with g.at(xp,138,z*1.12,-24):
                    for a in(0,64):
                        with g.at(0,0,1,a):g.rect(-92,-27,184,54,'#f6bd8d',1,26,6);g.rect(-28,-23,56,46,'#fff2e2',1,4);[g.circle(q*(48+16*j),y,3.4,'#c98a5e') for q in(-1,1) for j in(0,1) for y in(-10,10)]
        if win:g.slab('+7',700,425,120,GREEN,stampk(t,523.2),-6)
        if t>523.0:g.slab('ROUND 15: MAX',1365,235,106,YEL,stampk(t,523.12) if t>523.12 else 0,-4)
trans(524.2,'whip',.32)
def castle(r,M,L=30,h=7,col='#ffb878'):
    P_box(r,M@T(0,h/2,0),L,h,1.6,col)
    for i in range(int(L/2)):P_box(r,M@T(-L/2+1+i*2,h+.45,0),1.15,.95,1.6,col)
    for i in range(int(L/6)):P_box(r,M@T(-L/2+3+i*6,h*.55,.82),.5,1.6,.05,dark(col,.45));P_box(r,M@T(-L/2+3+i*6,h*.18,.82),5.6,.12,.05,dark(col,.18))
def tower(r,M,R=4,h=12,col='#ffa860'):
    P_cyl(r,M,R,h,col);P_cyl(r,M@T(0,h,0),R*1.12,.8,light(col,.15))
    for i in range(10):a=i*2*PI/10;P_box(r,M@T(math.cos(a)*R*1.03,h+1.2,math.sin(a)*R*1.03)@RY(-a),.5,.9,1.3,col)
@scene(524.2,531.95)
class Mirrors:
    """the helmet fills one mirror, then both, then the drinks bottle, then everything"""
    def __init__(s):s.bk=sign('BAKU','#ffffff',TEAL,1024,200)
    def mir(s,sc,ox,t):
        def f(g):
            g.grad('#35c4e8','#ffe0a8',0,0,512,150);g.poly([(0,150),(512,150),(512,256),(0,256)],'#6d6478');g.poly([(0,40),(150,130),(150,150),(0,190)],'#ffb878',ink=5);g.poly([(512,40),(362,130),(362,150),(512,190)],'#ffa860',ink=5);g.poly([(248,150),(264,150),(300,256),(212,256)],'#ffffff')
            if sc>0:
                k=sc;y=128+20*k
                if k<.9:g.poly([(256-120*k*1.6,y+70*k),(256-60*k,y+20*k),(256+60*k,y+20*k),(256+120*k*1.6,y+70*k)],RED,ink=5)
                helm2(g,256+ox+4*math.sin(t*9),y,105*k,ink=6)
        return f
    def world(s,t,r):
        u=t-524.2;off=u*50;jt=pr(t,527.4,.6);r.skyc('#16b4e0','#ffe6b0','#ffe6b0');r.light(sun=(.35,.8,.5),shade=(.6,.44,.62),center=(1.2,.9,0),radius=2.6 if 1 else 12,rim=.2);r.fog('#ffdca6',150,.9);ground(r,'#ffcf96',-.05);road(r,off,9.5,col='#6d6478',kerb=TEAL)
        for sg in(-1,1):
            for i in range(-1,6):castle(r,T(((i*30-off)%210)-30,0,sg*7.4)@RY(0 if sg<0 else PI),30,6.4,['#ffb878','#ffa860'][i%2])
        for i in range(3):tower(r,T(((i*70-off)%210)+4-10,0,-12 if i%2 else 12.5),4.2,15)
        x=(525.75-t)*50+4
        if -8<x<120:[P_box(r,T(x,3.6,z),.7,7.2,.7,TEAL) for z in(-5.6,5.6)];P_screen(r,T(x-.4,6.9,0)@RY(-PI/2),12.4,2.5,s.bk,frame='#ffffff');[P_box(r,T(x+2+i*3.2,8.6+.15*math.sin(t*9+i),(-1)**i*3)@RY(t),.7,.03,.5,[RED,YEL,TEAL][i%3]) for i in range(6)]
        sh=np.array([0,.006*noise(t*21,1),.006*noise(t*19,2)])*(1+2.2*jt+5*pr(t,527.78,.1)*(1-pr(t,528.3,.7)));C=T(*sh);sway=.05*math.sin(t*2.7)*(1+jt)
        # own car, seen from his eyes
        r.draw(mesh('carbody',kit._car_body),C@T(-.30,.0,0),'#d3d9df','#1f2a2e',TEAL,id=40)
        for z in(-.80,.80):r.draw(mesh('wheelF',lambda b:kit._wheel(b,.34)),C@T(1.62,.43,z*1.02)@RY(sway*2)@RZ(-off/.43),'#ffffff','#30303a',YEL)
        # oversize mirrors
        g1=keys(t,[(527.3,0.),(527.7,.13),(528.55,.16),(528.98,.62),(530.0,.72),(530.45,1.25),(531.3,1.5)]);g2=keys(t,[(529.25,0.),(529.60,.70),(530.0,.78),(530.45,1.25),(531.3,1.5)])
        for z,sc,k in((-.60,g1,'L'),(.60,g2,'R')):
            M=C@T(.62,1.185,z)@RY(-PI/2+(-.30 if z>0 else .30));P_rbox(r,M@T(0,0,-.06),.58,.30,.10,TEAL,.04);P_screen(r,M@T(0,0,.012),.52,.25,texlive('a3_mir'+k,512,256,s.mir(sc,(-14 if z>0 else 14),t)),frame='#1f2a2e',depth=.02);r.tube([(.62,1.05,z),(.70,.86,z*.75),(.66,.70,z*.55)],.022,'#1f2a2e',C)
        # rattled: bolts shake loose off the mirrors
        for i in range(12):
            e=t-527.80-(i%4)*.11
            if 0<e<1.0:sg=-1 if i%2 else 1;y=1.36+(1.0+rnd(i)*.9)*e-4.0*e*e;y>.80 and P_cyl(r,T(.44+rnd(i,2)*.06,y,sg*(.34+rnd(i,3)*.5+e*.16))@RX(e*13+i)@RZ(i),.030,.065,[YEL,'#d5dbe6'][i%3>0])
        # drinks bottle on the dash: his helmet appears in the label too
        bk=eo(pr(t,530.62,.3));B=C@T(.60,.92,.0)@RZ(.12);P_cyl(r,B,.085,.27,'#ffffff');P_cyl(r,B@T(0,.27,0),.05,.06,RED);r.tube([(.6,1.24,0),(.55,1.36,.02),(.42,1.38,.10)],.012,'#24222b',C)
        P_screen(r,B@T(-.088,.135,0)@RY(-PI/2),.13,.18,texlive('a3_bot',128,256,lambda g:(g.fill('#12c6b4'),g.text('H2O',64,60,48,'#ffffff',al='c') if bk<.3 else None,helm2(g,64,136,58*max(bk,.001),ink=5) if bk>0 else None)),frame='#ffffff',depth=.004)
        # gloves
        for sg in(-1,1):glove(r,C@T(.30,.83,sg*.23)@RX(sg*.25+sway)@RZ(.25),'grip',sg>0,1.15,'#ffffff',TEAL,'#1f2a2e');cuffarm(r,(-.35,.62,sg*.34),(-.1,.66,sg*.36),(.24,.81,sg*.24),C,'#eef2f5',.06)
        P_rbox(r,C@T(.40,.80,0)@RZ(-.2)@RX(sway),.05,.18,.40,'#2f3040',.015)
        k=ss(u/7.7);z=pr(t,531.35,.6);r.cam((lerp(-.84,-.76,k),lerp(1.60,1.38,k),lerp(.05,.0,k)),(lerp(2.0,.7,ss(pr(t,527.5,3))),lerp(1.10,1.12,k),0),lerp(66,54,k),roll=sway*.4+.02*jt*math.sin(t*11))
    def over(s,t,g,r):
        g.name(t,526.72,528.95,'KIMI ANTONELLI','car 12 · Mercedes' if t<527.80 else 'car 12 · completely rattled',90+(6*math.sin(t*70)*(1-pr(t,527.82,.6)) if t>527.82 else 0),770,TEAL)
        if t>530.2:
            n=min(40,int(1+39.2*pr(t,530.22,.62)));
            if t<531.6:g.slab(f'LAP {n}',960,300 if 1 else 0,150,YEL,1+.15*(1-pr(t,530.86,.2)),-3)
        k=pr(t,531.35,.62)
        if k>0:helm2(g,960,560,lerp(60,1500,ei(k)),ink=lerp(10,60,k))
@scene(531.95,537.4)
class Castle:
    """tik on the castle wall, the front wheel leaves for good, car 16 calmly right behind, straight on into the tyres. then he glides by."""
    TC,TH=532.12,534.50
    def path(s,q):
        """Robert's line: straight along x, then a left-hander to -z. q metres past the turn-in"""
        R=9.5;x0=-7.
        if q<0:return x0+q,.6,0.
        a=q/R
        if a<PI/2:return x0+R*math.sin(a),.6-R*(1-math.cos(a)),a
        return x0+R,.6-R-(q-R*PI/2),PI/2
    def kimi(s,t):
        if t<s.TC:q=t-s.TC;return -23.4+q*26,-1.93-q*7.0,.0
        q=cl((t-s.TC)/(s.TH-s.TC));x=lerp(-23.4,1.55,1-(1-q)**1.45);z=lerp(-1.93,3.0,ss(q*1.12));return x,z,(-.10*math.sin(PI*cl(q*1.6))+.13*math.sin(q*17)*(1-q)*cl(q*8))
    def wheelM(s,t):
        """the lost front wheel: up over car 16, two bounces, a wobble, flat on the floor, and there it stays"""
        q=t-s.TC;K=[(0,(-21.6,.43,-2.72)),(.85,(-17.2,.43,5.0)),(1.4,(-13.8,.43,5.4)),(1.8,(-11.9,.43,5.5))];h=[5.6,1.0,.35];p=None
        for j in range(3):
            if q<K[j+1][0]:k=(q-K[j][0])/(K[j+1][0]-K[j][0]);a,b=K[j][1],K[j+1][1];p=[lerp(a[i],b[i],k) for i in range(3)];p[1]+=4*h[j]*k*(1-k);break
        fall=0 if q<1.8 else bounce(pr(q,1.8,.5))
        if p is None:p=[-11.9-.3*fall,lerp(.43,.17,fall),5.5]
        return T(*p)@RY(-.5)@RX(PI/2*fall)@RZ(-min(q,1.8)*13)
    def world(s,t,r):
        r.skyc('#16b4e0','#ffe6b0','#ffe6b0');r.light(sun=(.5,.75,.35),shade=(.6,.44,.62),center=(lerp(-18,-1,ss(pr(t,532.4,1.6))),0,0),radius=17);r.fog('#ffdca6',190,.9);P_box(r,T(0,-.05,0),300,.1,300,'#6d6478',id=250)
        for sg in(-1,1):
            z=-4.9 if sg<0 else 6.0;P_box(r,T(-58 if sg<0 else -46,.02,z),72,.05,.9,TEAL);[P_box(r,T((-92 if sg<0 else -80)+i*4,.03,z),2,.05,.9,'#ffffff') for i in range(18)]
        castle(r,T(-48,0,7.6)@RY(PI),70,7);castle(r,T(-47,0,-9.4),76,7,'#ffa860');tower(r,T(-7.5,0,-14.5),4.6,16);tower(r,T(-40,0,14),5,18)
        # the inside wall: a castle corner that sticks out to the kerb
        P_box(r,T(-18.6,2.2,-6.0),5.6,4.4,6.1,'#ffb878');[P_box(r,T(-20.7+i*2.1,4.8,-3.7),1.2,.9,1.5,'#ffb878') for i in range(3)];P_box(r,T(-18.6,.35,-2.955),5.6,.7,.03,TEAL);[P_box(r,T(-20.85+i*1.5,.35,-2.945),.75,.7,.03,'#ffffff') for i in range(4)]
        if t>s.TC:P_box(r,T(-20.1,.50,-2.92),2.0,.10,.02,INK,flags=NOINKI)
        hit=pr(t,s.TH,.07);sq=math.sin(PI*pr(t,s.TH,.55))
        for i in range(9):
            for j in range(3):
                near=math.exp(-((i-4.2)/2.0)**2);dx=near*.95*hit*(.7+.15*j);hop=near*abs(math.sin(PI*pr(t,s.TH+.03*j,.5)))*.55*(j+1)*.6*(t>s.TH);P=T(5+dx,.17+j*.36+hop,-1.2+i*1.02)@RZ((rnd(i,j)-.5)*.5*hit*near);r.draw(mesh('a3_tyre',lambda b:b.torus(.33,.165,None,'A',0,18,8)),P,[RED,'#ffffff',BLUE][(i+j)%3])
        P_box(r,T(6.9,1.0,4.2),.8,2.0,8.6,'#ffd9a0')
        x,z,yw=s.kimi(t);off_=t>=s.TC
        if t>=s.TH:x,z,yw=1.55+.55*hit-.25*eo(pr(t,534.6,.5)),3.0,.06*math.sin((t-534.5)*14)*math.exp(-(t-534.5)*3)
        M=T(x,.02+(.05 if off_ else 0),z)@RY(yw)@RZ(-.028*off_-.05*math.sin(PI*pr(t,s.TH,.3)))@RX(-.040*off_+.012*math.sin(t*38)*off_*(t<s.TH));car(r,M,'MER',12,dist=x,driver='ANT',tyre='med',steer=.42*math.sin(t*11) if off_ and t<s.TH else 0,wheels=(1,0,1,1) if off_ else (1,1,1,1))
        if off_:
            r.draw(mesh('wheelF'),s.wheelM(t),'#ffffff','#30303a',YEL)
            for i in range(22):
                e=(t-s.TC)*1.5-(i%5)*.03
                if 0<e<1:P_box(r,T(-21.4+e*(4+rnd(i)*8),max(.05,.5+e*(2+4*rnd(i,2))-5*e*e),-2.75+e*4.0*rnd(i,3))@RZ(i),.34,.05,.05,YEL if i%3 else '#ffffff',flags=UNLIT|NOSHADOW)
            if t<s.TH:   # the bare corner drags on the road and sparks
                for i in range(16):
                    e=(t*3.2+i/16)%1
                    if t-s.TC>e*.3:P_box(r,xf(M,(0,0,0)) is None or T(*(xf(M,(1.7,.08,-.75))*np.array([1,0,1])+np.array([-e*3.4,.08+e*(1.0+1.2*rnd(i))-1.3*e*e,(rnd(i,2)-.6)*e*1.8])))@RZ(rnd(i,3)*2),.24*(1-e)+.05,.04,.04,[YEL,ORANGE,'#ffffff'][i%3],flags=UNLIT|NOSHADOW)
                for i in range(6):e=(t*1.6+i/6)%1;P_smoke(r,(x-2.4-e*2.0,.25+e*.7,z+(.7 if i%2 else -.7)),.14+e*.36*(1-e*.3),'#ffffff',i)
        for i in range(26):
            e=pr(t,534.5+rnd(i,4)*.12,1.25+rnd(i,5)*.5)
            if 0<e<1:a=i*2.4;P_smoke(r,(2.9+math.cos(a)*(1+e*2.4)*.7,.35+e*(1.2+1.4*rnd(i)),3.3+math.sin(a)*(1.0+e*1.6)),(.40+.85*e)*(1-e**3),['#ffe9c4','#ffffff','#ffdcae'][i%3],i)
        if t>535.0:
            for i in range(5):a=t*3+i*1.257;P_board(r,T(M[0,3]+.02+math.cos(a)*.5,1.75+.05*math.sin(t*6+i),M[2,3]+math.sin(a)*.5)@RY(PI/2)@S(back(pr(t,535.0+i*.05,.25))),.3,.3,s.st)
        # Robert: same speed, three metres behind, no reaction at all
        q=spline(t,[(531.7,(-35.0,)),(532.12,(-25.4,)),(533.2,(-10.6,)),(534.5,(-3.4,)),(535.3,(2.2,)),(536.04,(10.2,)),(536.6,(17.5,)),(537.6,(33,))])[0];px,pz,ph=s.path(q);car(r,T(px,.02,pz)@RY(ph),'FER',16,dist=q,steer=.16 if 0<q<15 else 0,tyre='med')
        # kerbs round the corner, and the man with the flag
        for i in range(34):
            for off,c0 in((-4.3,TEAL),(4.6,RED)):
                q_=-2+i*1.5;x_,z_,h_=s.path(q_);P_box(r,T(x_,.03,z_)@RY(h_)@T(0,0,off),1.62 if off>0 or q_<0 or q_>15 else .9,.05,.8,c0 if i%2 else '#ffffff',id=249)
        fx=T(9.0,0,-14.6)@RY(PI-.25);wv=math.sin(t*9);o=fig(r,fx,**MARS,hands=((.10,.72,-.34),(.42+.10*wv,1.62,.10)),mood='grin',hair='short');h=o['handR'][:3,3];F_=T(*h)@RZ(.35+.35*wv);P_cyl(r,F_@T(0,-.12,0),.022,1.5,'#d5dbe6')
        for i in range(5):
            for j in range(4):P_box(r,F_@T(-.14-i*.24,1.30-j*.22+.05*math.sin(t*13-i*1.1),0),.245,.225,.02,INK if (i+j)%2 else '#ffffff',id=91)
        R_=np.array([px,.95,pz]);fo=ss(pr(t,535.55,.6));c=spline(t,[(531.8,(-14.6,1.15,2.9)),(532.3,(-12.6,1.25,2.6)),(533.2,(-1.2,1.7,-3.2)),(534.4,(3.4,2.3,-7.0)),(535.5,(8.2,2.0,-6.6)),(536.5,(9.4,1.6,-8.0)),(537.6,(8.6,1.5,-9.4))]);g_=spline(t,[(531.8,(-22.6,1.0,-1.5)),(532.3,(-21.5,1.2,-.9)),(533.2,(-10.2,.9,1.0)),(534.4,(-1.6,.9,2.0)),(535.5,(-2.6,.9,.6)),(537.6,(1.0,.9,-3))]);g_=tuple(np.array(g_)*(1-fo)+R_*fo);r.cam(c,g_,48,roll=.05*math.sin(PI*pr(t,534.5,.35))*math.sin(t*40))
    def __init__(s):s.st=tex('a3_star',128,128,lambda g:g.star(64,64,24,56,5,YEL,rot=-PI/2,ink=8))
    def over(s,t,g,r):
        for t0,w,c,sz in((s.TC,'TIK',"#ffffff",100),(534.5,'POOF',YEL,170)):
            if t0<t<t0+.62:
                if w=='TIK':q=r.project((-20.6,2.6,-2.9));x,y=cl(q[0]-60,180,1700),cl(q[1]-60,190,800)
                else:x,y=760,235
                with g.at(x,y,back(pr(t,t0,.16)),-8,1-pr(t,t0+.45,.17)):g.star(0,-10,sz*.95,sz*1.55,12,RED,ink=11,jag=.2);g.text(w,0,sz*.30,sz,c,'bang','c',ink=16)
        if t>536.45:g.slab('BAKU: WON',520,240,130,YEL,stampk(t,536.48) if t>536.48 else 0,-4)
trans(537.4,'iris',.42,x=1000,y=560,x2=960,y2=480)
@scene(537.4,542.85)
class Balloon:
    """three slabs in three numbered slots. a balloon lifts Robert's slab, with him on it, out, up and over Max's. thud: P1"""
    ORD=['VER','PAT','ANT'];H=1.25;B=1.55
    def row(s,c,n):
        d=DRV[c];return texlive('a3_row'+c,1024,192,lambda g:(g.fill(YEL if c=='PAT' else CREAM),g.rect(0,0,34,192,d['teamColorHex']),g.text(c,84,142,140),g.text(str(n),985,142,140,al='r')))
    def __init__(s):s.nm=[tex(f'a3_slot{i}',192,192,lambda g,i=i:(g.fill([YEL,'#c9ccd8','#d08a4a'][i]),g.text(str(i+1),96,152,160,INK,al='c'))) for i in range(3)];s.bs=sign('AFTER BAKU','#ffffff','#1b2350',1024,96);s.b2=sign('AFTER TURKEY','#ffffff','#1b2350',1024,96)
    def pat(s,t):
        """(height above slot 2, how far out) of Robert's slab"""
        up_=eio(pr(t,539.46,.42))*1.30*1.25-.375*ei(pr(t,540.06,.07));return up_,1.0+.85*eio(pr(t,539.28,.18))-1.85*eio(pr(t,539.86,.20))
    def world(s,t,r):
        H,B=s.H,s.B;r.skyc('#ff8fb8','#ffe7c2','#ffe7c2',sun=True,sund=(.55,.22,-.85),sunsize=.10);r.light(sun=(.40,.7,.7),shade=(.58,.46,.8),center=(0,3,0),radius=10,rim=.3,rimc=(1,.9,.6));r.fog('#ffd9c9',170,.9);ground(r,'#f0b98a',-.02)
        R16,R17=SEASON['rounds'][15]['ptsAfter'],SEASON['rounds'][16]['ptsAfter'];m=eio(pr(t,539.02,.34));up_,zf=s.pat(t);shake=.05*math.sin((t-540.13)*46)*math.exp(-(t-540.13)*9) if t>540.13 else 0
        P_rbox(r,T(-.35,B/2,-.85),8.0,B,2.2,'#8a5a4a',.08);P_screen(r,T(-.35,B-.42,.27),6.6,.62,s.b2 if t>539.40 else s.bs,frame=INK,depth=.02)
        P_box(r,T(-3.95,B+1.5*H,-1.0),.9,3*H+.2,.5,'#5d3a30')
        for i in range(3):P_screen(r,T(-3.95,B+(2.5-i)*H,-.68),.98,H-.12,s.nm[i],frame=INK,depth=.10)
        vy=2-eio(pr(t,539.70,.22));Y={'VER':vy,'ANT':0}
        for c in('VER','ANT'):
            y=B+Y[c]*H;M=T(0,y+(shake if c=='VER' else shake*.5),0);n=int(round(lerp(R16[c],R17[c],m)));P_rbox(r,M@T(0,H/2,-.8),6.4,H-.06,1.6,CREAM,.05);P_screen(r,M@T(0,H/2,.012),6.1,H-.2,s.row(c,n),frame=INK,depth=.01)
        y=B+H+up_+shake;M=T(0,y,zf)@RZ(.02*math.sin(t*3)*(1-pr(t,540.0,.1))*pr(t,539.4,.2));n=int(round(lerp(R16['PAT'],R17['PAT'],m)));P_rbox(r,M@T(0,H/2,-.8),6.4,H-.06,1.6,YEL,.05);P_screen(r,M@T(0,H/2,.012),6.1,H-.2,s.row('PAT',n),frame=INK,depth=.01)
        rob(r,M@T(0,H-.03,-.44)@RY(-PI/2),'race')
        top=y+H;go=ei(pr(t,540.42,1.7));By=top+4.6+8.5*go;bx=1.6*pr(t,540.42,2.2);Z=zf-.42
        r.draw(mesh('a3_bal',lambda b:b.lathe([(.35,0),(.75,.8),(1.55,1.9),(1.95,3.0),(1.75,4.0),(1.05,4.8),(0,5.05)],20,'A') or [b.lathe([(.36,0),(.76,.8),(1.57,1.9),(1.97,3.0),(1.77,4.0),(1.06,4.8),(0,5.07)],20,'A')] ),T(bx,By,Z),RED);P_cyl(r,T(bx,By-.12,Z),.40,.16,YEL)
        for sx in(-1,1):
            for sz in(-1,1):
                b0=(bx+.30*sx,By,Z+.25*sz);e=tuple(xf(M,(2.95*sx,H-.02,-.42+.26*sz))) if t<540.42 else tuple(lerp(a,b,eo(pr(t,540.42,.35))) for a,b in zip(xf(M,(2.95*sx,H-.02,-.42+.26*sz)),(bx+.5*sx,By-1.7,Z+.4*sz)));r.tube([b0,tuple(lerp(a,b,.5) for a,b in zip(b0,e)),e],.026,'#7a4a2b')
                if t<540.42:P_sphere(r,T(*e),.075,RED)
        for i,(x,y_,z,c,q) in enumerate([(-15,9,-22,TEAL,1.0),(17,13,-30,YEL,1.2),(-26,17,-46,PURPLE,1.3),(9,19,-50,ORANGE,1.2),(30,8,-44,PINK,1.1),(-8,24,-60,BLUE,1.4)]):M_=T(x+math.sin(t*.4+i),y_+.5*math.sin(t*.8+i),z)@S(q);r.draw(mesh('a3_bal'),M_,c);P_box(r,M_@T(0,-1.2,0),.7,.55,.7,'#a5653a')
        for i in range(17):
            x=-46+i*5.8;z=-15-rnd(i)*22;h=3+rnd(i,2)*5;P_cone(r,T(x,-.1,z),2.6+rnd(i,3),h*1.5,['#f2c79a','#e8b184'][i%2]);P_cone(r,T(x,h*.95,z),1.5,1.6,'#8a5a4a')
        # Max on a pair of steps beside it, watching his slab go down one
        P_rbox(r,T(5.35,.8,-.2),1.5,1.6,1.3,'#1b2350',.05);dn=pr(t,540.12,.3);fig(r,T(5.35,1.6,-.2)@RY(PI+.75),**VERS,hands=((.12+.02*dn,lerp(.72,1.52,dn),lerp(-.34,-.20,dn)),(.12+.02*dn,lerp(.72,1.52,dn),lerp(.34,.20,dn))),hr=(.25*(1-dn),.30*pr(t,539.4,.4)*(1-pr(t,540.4,.4)),0))
        for i in range(12):
            q=t-540.12
            if 0<q<.7:sx=-1 if i%2 else 1;P_smoke(r,(sx*(3.2+q*2.4),B+2*H+.1+q*.6,.2-(i//2)*.3),(.18+q*.5)*(1-q/.7)+.01,'#fff4df',i)
        for i in range(70):
            q=t-540.12-rnd(i,3)*.6
            if q>0:P_box(r,T((rnd(i)-.5)*15,max(.03,11.4-q*2.6-rnd(i,2)*3),-2.3-rnd(i,5)*5)@RX(t*5+i)@RY(i),.2,.015,.14,[RED,YEL,'#ffffff',TEAL][i%4])
        c=spline(t,[(537.2,(-7.4,2.4,9.6)),(538.6,(-4.2,3.4,10.4)),(539.7,(-1.6,4.4,10.6)),(540.6,(.2,4.9,10.4)),(543,(2.2,4.9,9.2))]);g_=spline(t,[(537.2,(-.2,3.0,0)),(538.6,(.1,3.8,0)),(539.7,(.4,4.0,0)),(540.6,(.7,3.92,0)),(543,(1.5,3.72,0))]);r.cam((c[0],c[1]+shake,c[2]),g_,46)
    def over(s,t,g,r):
        if t>541.38:g.slab('P1',1590,235,280,RED,stampk(t,541.42),6,ink=24,depth=(14,18))
        if t>541.62:g.slab('FIRST TIME EVER',1555,432,62,'#ffffff',back(pr(t,541.64,.22)),4)

trans(542.85,'slide',.3,dir='l')
@scene(542.85,545.5)
class Calendar:
    """the calendar flips to the night races and the moon falls out"""
    def __init__(s):
        def pg(a,b,day):
            def f(g):
                g.rect(0,0,512,110,RED if day else PURPLE);g.text(a,256,82,76,'#ffffff',al='c')
                if day:g.circle(256,270,92,YEL,1,10);[g.line(256+math.cos(i*.785)*115,270+math.sin(i*.785)*115,256+math.cos(i*.785)*142,270+math.sin(i*.785)*142,ORANGE,14) for i in range(8)]
                else:g.circle(256,270,100,'#fff4c0',1,10);g.circle(296,240,84,'#1b1550')
                g.text(b,256,476,82,INK if day else '#ffffff',al='c',maxw=470)
            return tex('a3_cal'+a+b,512,512,f,'#fffdf5' if day else '#1b1550')
        s.p=[pg('ROUND 15','MADRID',1),pg('ROUND 16','BAKU',1),pg('ROUND 17','TURKEY',1),pg('ROUND 18','NIGHT RACE',0)];s.hole=tex('a3_calh',512,512,lambda g:(g.rect(0,0,512,110,PURPLE),g.text('ROUND 18',256,82,76,'#ffffff',al='c'),g.circle(256,270,100,'#0c0830',1,10,'#5a3fd8'),g.text('NIGHT RACE',256,476,82,'#ffffff',al='c',maxw=470)),'#1b1550')
    def world(s,t,r):
        r.skyc('#ff9f1f','#ffe28a','#ffc94d');r.light(sun=(-.45,.7,.7),shade=(.62,.44,.66),center=(0,1.6,0),radius=6);P_box(r,T(0,-.05,0),60,.1,60,'#ffbf3a',id=250);r.draw(mesh('a3_calb',lambda b:b.extrude([(-1.1,0),(.55,0),(-.1,3.5),(-.3,3.5)],3.3,T(0,0,-1.65)@I4,'A')),T(0,0,-.35)@RY(-PI/2),'#7a1020')
        F=T(0,3.42,-.02)@RX(-.165);fl=[543.16,543.44,543.72]
        for i in range(3,-1,-1):
            k=eio(pr(t,fl[i],.30)) if i<3 else 0
            if k>=1:continue
            tx_=s.p[i] if i<3 or t<544.36 else s.hole;P_screen(r,F@RX(-k*PI*.96)@T(0,-1.62,.02+.012*(3-i)),2.95,3.0,tx_,frame='#ffffff',depth=.008)
        for i in range(9):r.draw(mesh('a3_cr',lambda b:b.torus(.13,.028,RX(0)@RZ(PI/2),'A',0,14,6)),T(-1.3+i*.325,3.45,-.05),'#d5dbe6')
        # the moon drops out on "night"
        if t>544.36:
            q=t-544.36;y=1.75;z=.55;fall=max(0,q-.12);yy=max(.55,y-7*fall*fall);b=fall-.42;yy+=abs(math.sin(b*8))*.5*math.exp(-b*3) if b>0 else 0;x=.0+max(0,fall-.2)*1.25;M=T(x,yy,z+min(1,q/.12)*.5)@RZ(-max(0,fall-.2)*2.2);P_sphere(r,M,.60,'#fff4c0');[P_sphere(r,M@T(math.cos(a)*.47,math.sin(a)*.47,.33)@S(1,1,.45),.11,'#e6cf86') for a in(.4,2.2,4.1)]
        k=eio(pr(t,543.0,.4));rob(r,T(-2.6,0,.6)@RY(-PI/2+.55-.0),'tux',hands=((.06,.70,-.34),(.22,1.05,.40)) if t<543.9 else ((.06,.70,-.34),(.06,.70,.34)),hr=(.15 if t<544.4 else .0,-.12*pr(t,544.6,.3),0))
        u=pr(t,542.8,2.8);r.cam((lerp(-1.6,1.1,ss(u)),lerp(1.7,1.4,u),lerp(6.6,5.2,ss(u))),(-.55,1.72,0),42)
@scene(545.5,547.45)
class Cufflinks:
    """white cuffs, gold links, hands at ten to two"""
    def __init__(s):s.sc=tex('a3_whs2',512,256,lambda g:(g.fill('#2b1a55'),g.text('SHAKEN',256,110,92,YEL,al='c'),g.text('NEVER RATTLED',256,200,56,'#ffffff','bar9','c')))
    def world(s,t,r):
        u=t-545.5;off=u*40;tn=.16*math.sin((t-545.5)*2.6);r.skyc('#18b8f0','#fff1c0','#8fe6e0',sun=True,sund=(-.4,.35,-.9),sunsize=.08);r.light(sun=(-.35,.8,.6),shade=(.6,.5,.76),center=(0,0,0),radius=1.5,rim=.3,rimc=(1,.95,.7));r.fog('#d9f5f0',400,.8)
        P_box(r,T(0,-6.2,-160),900,.2,300,'#18c0cf',flags=NOINKI|NOSHADOW,id=250);W=T(0,-.02,0)@RZ(tn)
        for i in range(5):x=((i*52-u*24)%240)-120;P_cone(r,T(x,-6.2,-110-i*9),26,18+i*3,['#6fcf8a','#8adf9a'][i%2])
        for i in range(5):x=((i*3.4-u*4.6)%16)-8;P_palm(r,T(x*3.2,-4.8,-18)@S(1.35),'#2fbf72')
        r.draw(mesh('a3_dash',lambda b:b.loft([[(x,-.42-.10*(x/.9)**2+ (.0 if z>-.4 else -.02),z) for x in np.linspace(.9,-.9,9)]+[(-.9,-.9,z),(.9,-.9,z)] for z in(.35,-.35,-.55)],'A',GLOSS)),T(0,.16,-.12),RED)
        wheelprop(r,W,s.sc,body='#2a2440')
        for sg in(-1,1):
            glove(r,W@T(sg*.335,.055,.075)@RZ(sg*.12)@T(sg*.0-.04,0,0)@RX(PI/2),'grip',False,1.0) if 0 else None
            h=np.array([sg*.352,.03,.075]);tap=.03*math.sin(PI*pr(t,546.64,.25))*(sg>0)
            G_=T(*h)@(RY(0) if sg<0 else RY(PI))@RZ(.35)@T(-.055,0,0)@RX(PI/2);glove(r,W@G_,'grip',sg>0,1.3,'#1b1b20','#1b1b20','#3b3b46')
            w=xf(G_,(-.075,0,0));e=(sg*.66,-.42,.34);D=look(tuple(w),e);r.draw(mesh('a3_cuff',lambda b:(b.cyl(.078,.085,T(.045,0,0)@RZ(PI/2),'A',0,20),b.cyl(.088,.03,T(.10,0,0)@RZ(PI/2),'A',0,20))),W@D,'#ffffff')
            r.tube([tuple(xf(D,(.10,0,0))),tuple(xf(D,(.32,-.0,0))),e],[.083,.095,.11],'#22222b',W)
            r.draw(mesh('a3_link',lambda b:(b.cyl(.024,.02,RX(PI/2),'A',GLOSS,14),b.cyl(.013,.03,RX(PI/2),'B',GLOSS,10))),W@D@T(.05,.0,0)@T(0,0,.0)@s.face(D),YEL,RED)
        k=ss(u/2);r.cam((lerp(-.34,.30,k),lerp(.20,.12,k),lerp(1.12,.98,k)),(lerp(-.12,.10,k),-.04,0),42,roll=-tn*.25)
    def face(s,D):
        """rotate so the link sits on the cuff side that faces the camera (+z)"""
        n=np.linalg.inv(D)[:3,:3]@np.array([0,.15,1.]);a=math.atan2(-n[1],n[2]);return RX(a)@T(0,0,.082)
    def over(s,t,g,r):
        for t0,sg in((546.0,-1),(546.7,1)):
            q=pr(t,t0,.5)
            if 0<q<1:
                x,y=(520,640) if sg<0 else (1390,640)
                g.star(x,y,16*math.sin(PI*q),120*math.sin(PI*q),4,'#ffffff',rot=q*1.2)
GLASS=[(-26,-46),(-9,-44),(-3.2,-40),(-3.2,-6),(-8,2),(-44,36),(-42,42),(42,42),(44,36),(8,2),(3.2,-6),(3.2,-40),(9,-44),(26,-46),(26,-52),(-26,-52)]
@scene(547.45,550.75)
class Martini:
    """from above, the corniche is a martini glass"""
    def __init__(s):s.p=Path2([(x,-z) for x,z in GLASS],420,3)
    def world(s,t,r):
        u=t-547.45;r.skyc('#18b8f0','#d9fbff');r.light(sun=(-.5,.8,.35),shade=(.5,.6,.85),center=(0,0,-8),radius=52);r.fog('#8fe6f0',900,.6);P_box(r,T(0,-3.6,0),900,.1,900,'#16bccf',id=250,flags=NOSHADOW)
        for i in range(70):x,z=-110+rnd(i,1)*220,-90+rnd(i,2)*170;P_box(r,T(x+2*math.sin(t+i),-3.5,z),3+rnd(i,3)*4,.05,.35,'#d9fbff',flags=NOSHADOW|NOINKI)
        # cliff slab under the road, liquid in the bowl
        r.draw(mesh('a3_glasscliff',lambda b:b.extrude([(x,z) for x,z in [(q[0],-q[1]) for q in s.p.C[::4]]][::1],3.0,None,'A')),T(0,-3.55,0)@RX(-PI/2),'#fff4df')
        r.draw(mesh('a3_liq',lambda b:b.extrude([(0,4),(34,34),(-34,34)],.5,None,'A')),T(0,-.56,0)@RX(-PI/2),'#8ff0d2',id=251);[P_box(r,T(-14+i*9+2*math.sin(t*2+i),.02,-28+(i%2)*4),6,.04,.4,'#ffffff',flags=NOSHADOW|NOINKI) for i in range(4)]
        r.draw(ribbon('a3_glassroad',s.p.C,5.6,'#5a5b69',edge=.9),I4,id=250)
        O=T(3+.6*math.sin(t*1.5),2.2,-21);P_sphere(r,O@S(1.25,1,1),5.2,'#9ccc3a');P_sphere(r,O@T(5.9,.6,0),1.9,RED);r.tube([tuple(xf(O,(-11,2.5,5))),tuple(xf(O,(0,1.2,0))),tuple(xf(O,(20,12,-9)))],.45,'#e8c07a')
        for x,z in [(-20,45.5),(20,45.5),(-12,45.5)]:P_palm(r,T(x,0,z)@S(1.1))
        for i in range(6):P_box(r,T(-60+i*22,-3.2,30+rnd(i)*30)@RY(i),5,1,1.6,'#ffffff');P_cone(r,T(-60+i*22,-2.8,30+rnd(i)*30),1.8,6,['#ffffff',YEL,PINK][i%3])
        q=s.q(t);M=s.p.M(q,0,.05);M=M@RY(PI);car(r,M@S(lerp(1.7,2.7,ss(pr(t,547.9,1.6)))),'FER',16,dist=-q*.7,tyre='soft')
        for i in range(1,15):
            a=s.p.M(q+5+i*1.7,0,.05);P_box(r,a,1.1,.02,.42*(1-i/16),'#fff4df',flags=NOSHADOW|NOINKI)
        px,_,pz=M[:3,3];c=spline(t,[(547.3,(px+10,8,pz+12)),(548.5,(px*.5,40,42)),(549.6,(-9,86,26)),(550.9,(-12,94,16))]);g_=spline(t,[(547.3,(px,0,pz-3)),(548.5,(px*.6-10,0,-2)),(549.6,(-15,0,2)),(550.9,(-16,0,4.5))]);r.cam(c,g_,lerp(48,56,pr(t,547.4,2)))
    def q(s,t):
        Q=getattr(s,'_i',None)
        if Q is None:C=s.p.C;s._i=Q=s.p.c[int(np.argmin(np.abs(C[:,0]-4)+np.abs(C[:,1]-30)))]
        return Q+s.dr()*(t-547.3)*38
    def dr(s):return -1
    def over(s,t,g,r):
        for t0,w,x,y,c in((548.24,'SMOOTH',370,300,'#ffffff'),(548.90,'CALCULATED',440,440,YEL),(549.58,'UNTOUCHABLE',440,580,RED)):
            if t>t0:g.slab(w,x,y,100 if w!='UNTOUCHABLE' else 90,c,stampk(t,t0),-4)
# ---------------------------------------------------------------- NIGHT MODE: from sunset on, car 16 and its driver are armour-plated matte black
NCOL=('#2c2d3a','#15151c',RED);NPL='#43455a';NSU='#2a2b37'
def crescent(name='a3_cres'):
    """clean crescent, unit outer radius, facing +z"""
    def f(b):
        d,q=.42,.86;x=(1-q*q+d*d)/(2*d);a0=math.acos(x);b0=math.atan2(math.sin(a0),x-d);O=[(math.cos(a),math.sin(a)) for a in np.linspace(a0,2*PI-a0,40)];I_=[(d+q*math.cos(a),q*math.sin(a)) for a in np.linspace(-b0,-(2*PI-b0),34)][1:-1];b.extrude(O+I_,.12,None,'A')
    return mesh(name,f)
BANDS=[(1.5,9),(.72,1.5),(-.42,.72),(-1.2,-.42),(-2.2,-1.2),(-9,-2.2)]
def carbands():
    """the F1 body cut into six slices along its length"""
    if ('a3_bands') not in kit._cache:
        b=_MB0();kit._car_body(b);V=np.vstack(b.V);F=np.vstack(b.F);UV=np.vstack(b.UV);cx=V[F][:,:,0].mean(1);o=[]
        for lo,hi in BANDS:
            s=np.flatnonzero((cx>=lo)&(cx<hi));q=_MB0();q.V=[V];q.F=[F[s]];q.C=[b.C[j] for j in s];q.K=[b.K[j] for j in s];q.UV=[UV];o.append(q.build())
        kit._cache['a3_bands']=o
    return kit._cache['a3_bands']
#            position, size, tilt (rx,rz), where it flies in from
CARPL=[((2.02,.60,0),(1.25,.09,.50),(0,-.12),(3,2.5,0)),((-.30,.42,1.00),(2.15,.44,.10),(0,0),(0,1.2,4)),((-.30,.42,-1.00),(2.15,.44,.10),(0,0),(0,1.2,-4)),((-.28,.735,.66),(1.45,.08,.50),(.18,.03),(0,3,2)),((-.28,.735,-.66),(1.45,.08,.50),(-.18,.03),(0,3,-2)),((-2.66,1.30,0),(.62,.06,1.55),(0,-.20),(-3,2.5,0))]
def carplates(r,M,t=None,t0=552.72):
    """armour for car 16. t=None: all on"""
    for k,(p,sz,(ax,az),fr) in enumerate(CARPL):
        q=1. if t is None else ei(pr(t,t0+.022*k,.11))
        if q<=0:continue
        (P_box(r,M@T(*(p[i]+fr[i]*(1-q) for i in range(3))),*sz,NPL,flags=kit.MATTEI) if k in(1,2) else P_rbox(r,M@T(*(p[i]+fr[i]*(1-q) for i in range(3)))@RX(ax)@RZ(az),*sz,NPL,.035))
        if k in(1,2) and q>=1:
            sg=1 if k==1 else -1;r.draw(mesh('numq',lambda b:b.quad(1,.5)),M@T(-.32,.43,sg*1.056)@(I4 if sg>0 else RY(PI))@S(.86),tex=kit._numtex('16','#ffffff'),flags=NOSHADOW|NOINKI);P_box(r,M@T(.55,.30,sg*1.052),.34,.05,.012,RED,flags=UNLIT|NOSHADOW|NOINKI);P_box(r,M@T(-1.17,.30,sg*1.052),.34,.05,.012,RED,flags=UNLIT|NOSHADOW|NOINKI)
        if k==5 and q>=1:[P_box(r,M@T(-2.66,1.18,sg*.70),.40,.26,.05,NPL) for sg in(-1,1)]
def nightcar(r,M,dist=0.,driver='PAT',tyre='soft',**k):
    car(r,M,'FER',16,dist=dist,driver=driver,tyre=tyre,cols=NCOL,numcol='#ffffff',flags=kit.MATTEI,**k);carplates(r,M)
def nightrob(r,M,t=None,t0=552.26,**k):
    """Robert in black armour. the bow tie stays on. t given: plates fly in one after another from t0"""
    a=dict(outfit=None,c1=NSU,c2=RED,legs='#20212b',glove='#15151c',shoe='#15151c',hands=((.08,.72,-.38),(.08,.72,.38)));a.update(k);o=fig(r,M,head='PAT',**a);TM_=o['torso'];L_=[]
    ft=a.get('feet') or ((.0,0,-.11),(.0,0,.11))
    L_.append((TM_@T(.105,.385,0),(.13,.25,.37),(1.3,0,0)));[L_.append((TM_@T(.0,.515,sg*.235)@RX(sg*.35),(.23,.11,.17),(0,2,sg*3))) for sg in(-1,1)]
    for sg,hk in((-1,'handL'),(1,'handR')):L_.append((o[hk]@T(-.17,0,0),(.20,.135,.135),(0,0,sg*4) if 0 else (-3,0,0)))
    L_.append((TM_@T(.10,.205,0),(.10,.075,.29),(1.2,0,0)));L_.append((TM_@T(.095,.115,0),(.10,.075,.27),(1.2,0,0)));L_.append((TM_@T(.0,.025,0),(.315,.075,.385),(1.2,-.5,0)))
    for k_ in(0,1):L_.append((M@T(ft[k_][0]+.055,ft[k_][1]+.28,ft[k_][2]),(.09,.30,.15),(1.3,-.1,0)));
    for j,(N,sz,fr) in enumerate(L_):
        q=1. if t is None else ei(pr(t,t0+.030*j,.10))
        if q<=0:continue
        P_rbox(r,N@T(*(f*(1-q) for f in fr)),*sz,NPL if j!=7 else '#15151c',.03)
        if j==0 and q>=1:P_box(r,N@T(.067,.045,0),.006,.030,.26,RED,flags=UNLIT|NOSHADOW|NOINKI)
        if j==7 and q>=1:P_rbox(r,N@T(.16,0,0),.03,.085,.11,RED,.01)
    B=TM_@T(.115,.555,0)
    for sg in(-1,1):r.draw(mesh('a3_bow',lambda b:b.cyl(.012,.085,T(0,.0425,0),'A',0,10,.045)),B@RX(sg*PI/2),RED)
    P_sphere(r,B,.020,'#a3141f');return o
def flap(r,M,k,sg):
    """one half of the dinner jacket, hinged at his side, swinging open"""
    A=M@T(.02,.33,sg*.19)@RY(-sg*k*2.7);P_rbox(r,A@T(.13,0,-sg*.09),.03,.46,.19,'#22222b',.01);P_box(r,A@T(.112,0,-sg*.09),.008,.42,.16,RED,flags=NOSHADOW)
@scene(550.75,554.0)
class Sundown:
    """the core of the film. the sun drops. the dinner jacket flips open, armour slams on. the car jumps, spins slice by slice from red to matte black, lands. boom. he fixes his bow tie."""
    TB=552.94
    def __init__(s):s.w=[(i,-86+i*8.6+rnd(i)*3,6+rnd(i,2)*(11 if i not in(7,8,9,10) else 4),6+rnd(i,3)*3,-78-rnd(i,4)*16) for i in range(21)]
    def world(s,t,r):
        TB=s.TB;d1,d2=ss(pr(t,551.36,.30)),ss(pr(t,551.58,.34));C3=lambda a,b,c:mixc(mixc(a,b,d1),c,d2);n=d2
        r.skyc(C3('#1fb8f5','#ff7a4a','#1c0d74'),C3('#fff0b0','#ffd36b','#e23fb0'),C3('#fff0b0','#ffb04a','#5a1fb0'))
        V3=lambda a,b:tuple(lerp(x,y,n) for x,y in zip(a,b));r.light(sun=V3((.35,.75,.55),(-.30,.72,.62)),sunc=V3((1.06,1.0,.92),(1.0,.90,1.14)),shade=V3((.55,.52,.78),(.42,.32,.88)),center=(1.6,.6,0),radius=6.5,rim=.9*n,rimc=(.15,.95,1));r.fog(C3('#fff0b0','#ffb04a','#b23bc0'),420,.8)
        # sea, sun, moon, stars, town across the bay
        P_box(r,T(0,-5.0,-212),900,.4,400,C3('#12b9c9','#e08a4a','#2f1fa0'),flags=NOINKI|NOSHADOW|kit.MATTEI|UNLIT,id=252)
        for i in range(26):P_box(r,T(-120+rnd(i)*240+3*math.sin(t+i),-4.75,-24-rnd(i,2)*70),4+rnd(i,3)*7,.05,.35,C3('#d9fbff','#fff0b0',['#2ee6ff','#ff5db0',ORANGE][i%3]),flags=NOSHADOW|NOINKI|UNLIT)
        f=t-551.34;ys=37 if f<0 else 37+16*f-560*f*f
        if ys>-30:
            for a in range(14):A_=T(-34,ys,-170)@RZ(a*PI/7+t*.25);P_box(r,A_@T(0,25+1.2*math.sin(t*5+a),0),2.6,6,.6,'#fff6cf',flags=UNLIT|NOSHADOW|NOINKI)
            P_cyl(r,T(-34,ys,-169.6)@RX(PI/2),19,.5,'#ffb52e',flags=UNLIT|NOSHADOW);P_cyl(r,T(-34,ys,-168.8)@RX(PI/2),16.4,.5,YEL,flags=UNLIT|NOSHADOW)
        if 551.60<t<552.3:
            k=pr(t,551.62,.55)
            for i in range(18):a=(i/17-.5)*2.4;P_sphere(r,T(-34+math.sin(a)*(14+34*k),-6+math.cos(a)*(46*k-52*k*k)+4,-150),2.4*(1-k)+.2,'#fff0b0',flags=UNLIT|NOSHADOW)
        mu=back(pr(t,551.70,.40),1.3)
        if mu>0:
            MO=T(-62,lerp(-60,28,mu),-176);P_cyl(r,MO@RX(PI/2),33,.5,'#fff3cf',flags=kit.MATTEI|NOSHADOW);[P_cyl(r,MO@T(x,y,.6)@RX(PI/2),q,.3,'#e8cf98',flags=kit.MATTEI|NOSHADOW|NOINKI) for x,y,q in((-12,13,6),(11,17,4),(15,-4,7),(-17,-8,4.5),(-2,-1,3.2))]
        for i in range(80):
            k=back(pr(t,551.66+rnd(i,5)*.4,.18))
            if k>0:P_sphere(r,T(-190+rnd(i,1)*400,12+rnd(i,2)*110,-200),(.35+.55*rnd(i,3))*k*(1+.25*math.sin(t*6+i)),'#ffffff',flags=UNLIT|NOSHADOW)
        for i,x,h,w,z in s.w:P_block(r,T(x,-5,z),w,h,6,C3(['#ffe2b8','#ffd0a0','#fff0d8'][i%3],'#e89a6a',['#3a1a9a','#4a22b8','#2f147f'][i%3]),C3('#8fd0e8','#ffb070',['#ffc21a','#2ee6ff','#ff8a4a'][i%3] if t>551.62+rnd(i,9)*.4 else '#3a1a9a'),seed=i%3)
        # the corniche
        r.draw(mesh('a3_corn',lambda b:(b.tris([(-60,0,-7.5),(60,0,-7.5),(60,0,60),(-60,0,60)],[(0,2,1),(0,3,2)],'A',MATTE),b.box(120,.6,.4,T(0,-.31,-7.4),'A',MATTE))),I4,C3('#8a8c9c','#a07a80','#4a39a8'),id=250);[P_box(r,T(-58+i*4,.012,5.2),2.4,.02,.18,C3('#ffffff','#fff0c0','#2ee6ff'),flags=NOINKI|NOSHADOW,id=250) for i in range(30)]
        for i in range(30):P_box(r,T(-58+i*4,.03,-5.0),4,.08,.9,[C3(RED,RED,'#ff7a1a'),C3('#ffffff','#ffe0c0','#d9ccff')][i%2],id=249,flags=kit.MATTEI)
        for i in range(24):x=-50+i*4.2;P_box(r,T(x,.55,-6.6),.16,1.1,.16,'#ffffff')
        for y in(.45,.95):P_box(r,T(0,y,-6.6),110,.10,.09,C3('#ffffff','#fff0c0','#ff5db0'),flags=UNLIT if n>.5 else 0)
        for x in(-15,-4.2,9.6,19):
            P_cyl(r,T(x,0,-6.0),.10,5.4,'#4a4c5e');on=t>551.70+.05*(x+15)/8;r.tube([(x,5.3,-6.0),(x,5.7,-5.5),(x,5.6,-4.7)],.08,'#4a4c5e');P_sphere(r,T(x,5.45,-4.6),.30,'#ffd98a' if on else '#e8ecf4',flags=UNLIT if on else 0)
        for x in(-9.5,14.5):P_palm(r,T(x,0,-5.9)@S(1.2),C3('#35b46a','#4a9a4a','#1f6a8a'),C3('#b07a45','#a0603a','#5a3a80'))
        # ---- the car
        lift=1.05*eo(pr(t,552.40,.17))*(1-ei(pr(t,552.80,.14)));out=.36*eo(pr(t,552.42,.14))*(1-ei(pr(t,552.84,.10)));sh=0
        if t>TB:q=t-TB;sh=.05*math.sin(q*50)*math.exp(-q*8);lift=max(0,.16*math.sin(PI*pr(t,TB,.16)));sh+=.008*math.sin(t*70)*pr(t,553.15,.2)
        M=T(0,.02+lift+sh,0)@RZ(.05*math.sin(PI*pr(t,552.40,.5)));B=carbands();black=False
        for k in range(6):
            q=pr(t,552.46+.052*k,.20);an=2*PI*(q*q*(3-2*q));blk=q>=.5;black=blk;N=M@T(0,.60,0)@RX(-an)@T(0,-.60+.03,0);c=NCOL if blk else kit.TEAMS['FER'];r.draw(B[k],N,*c,id=160 if q in(0,1) else 161+k,flags=kit.MATTEI if blk else 0)
            if .3<q<.75:   # sparks where the slice turns
                xb=(max(BANDS[k][0],-2.9)+min(BANDS[k][1],3.0))/2
                for i in range(5):a=i*1.26+t*20;P_box(r,M@T(xb,.6+math.sin(a)*1.05,math.cos(a)*1.05)@RX(-a),.05,.05,.30,YEL if i%2 else '#ffffff',flags=UNLIT|NOSHADOW)
        rim='#202027'
        for k,(x,z,w) in enumerate([(1.8,.80,.34),(1.8,-.80,.34),(-1.8,.76,.42),(-1.8,-.76,.42)]):
            sg=1 if z>0 else -1;r.draw(mesh('wheelF' if k<2 else 'wheelR'),M@T(x,.43,z+sg*out)@RX(0)@RZ(-6*eio(pr(t,552.42,.5))),'#ffffff',rim,kit.TYRE['soft'],id=180+k)
        if t<552.5:
            nt=kit._numtex('16','#fff4df');[r.draw(mesh('numq',lambda b:b.quad(1,.5)),M@T(-1.45,.93,sg*.022)@(I4 if sg>0 else RY(PI))@S(.62),tex=nt,flags=NOSHADOW|NOINKI,id=160) for sg in(-1,1)]
        if t>552.70:carplates(r,M,t)
        if t>TB:
            # exhaust growl, searchlight pool, ring of dust
            fl=.78+.22*math.sin(t*37);k=pr(t,553.12,.12)
            if k>0:
                fm=mesh('a3_flame',lambda b:b.lathe([(0,0),(.55,.05),(.95,.16),(1,.28),(.82,.46),(.50,.68),(.22,.86),(0,1)],16,['#ffffff','#ffffff','#ffe27a',YEL,ORANGE,'#ff5a1a','#ff3b1a'],EMIS|NOINK))
                for j in range(3):f2=fl*(1-.25*j)*(.8+.2*math.sin(t*41+j*2));r.draw(fm,M@T(-3.25,.55,.35*(j-1))@RZ(PI/2-1.02+.12*math.sin(t*33+j*2))@S(.30*k,(4.3-.6*abs(j-1))*f2*k,.30*k),flags=UNLIT|NOSHADOW,id=251)
                for i in range(10):q=(t*2.2+i/10)%1;P_sphere(r,T(-5.0-q*4,.4+q*1.6,(rnd(i)-.5)*(1+q*2)),(.2+q*.8)*k,'#d9ccff',flags=NOINKI|kit.MATTEI,alpha=.30*(1-q))
            q=t-TB
            if q<.5:
                for i in range(54):a=i*PI/27;P_sphere(r,T(math.cos(a)*(3.0+q*(5.5+rnd(i)*2)),.10+q*(.3+.7*rnd(i,2)),math.sin(a)*(1.3+q*(4+rnd(i)*2))),.20+q*.6,'#e6dcff',flags=NOINKI|kit.MATTEI,alpha=.40*(1-q/.5))
        sp=eo(pr(t,TB-.03,.16))
        if sp>0:
            [r.draw(mesh('a3_pool',lambda b:b.tris([(0,0,0)]+[(math.cos(a),0,-math.sin(a)) for a in np.linspace(0,2*PI,41)],[(0,i+1,i+2) for i in range(40)],'A',MATTE|NOINK)),T(1.4,.006*(j+1),0)@S(q*sp,1,q*sp*.8),c,id=250,flags=NOSHADOW) for j,(q,c) in enumerate(((6.2,'#6a58c8'),(5.4,'#9c8cf0')))]
            for i in range(2):x0=[-15,17][i];ap=np.array([x0,17.5,-9.0]);tg=np.array([.9+.5*math.sin(t*1.3+i),0,-.2]);D=look(tuple(ap),tuple(tg));L_=np.linalg.norm(tg-ap);r.draw(mesh('a3_beam',lambda b:b.lathe([(.04,0),(1,1)],22,'A')),D@RZ(-PI/2)@S(2.7*sp,L_,2.7*sp),'#e6e0ff',flags=UNLIT|NOSHADOW|NOINKI,alpha=.07)
        # ---- him: stands in front of the nose and does not react
        W=T(4.25,.0+(.05*math.sin(PI*pr(t,TB,.13))),-.35)@RY(-PI/2+.42)
        if t<552.15:
            hd=((.06,.70,-.34),(.06,.70,.34));o=rob(r,W,'tux',hands=hd,hr=(.30*(1-ss(pr(t,551.75,.3))),.10*(1-ss(pr(t,551.75,.3))),0))
        else:
            tie=ss(pr(t,553.32,.25))*(1-ss(pr(t,553.80,.2)));w_=.012*math.sin(t*24)*tie;o=nightrob(r,W,t if t<552.9 else None,552.27,hands=((.08,.72,-.38),(lerp(.08,.215,tie),lerp(.72,1.255,tie)+w_,lerp(.38,.045,tie)+w_)),elbow=((-.5,-.8,-.6),(-.2,-.8,1.0)),hr=(0,.0,0))
            if t<552.31:kf=ei(pr(t,552.14,.17));[flap(r,o['torso'],kf,sg) for sg in(-1,1)]
            q=t-552.31
            if 0<=q<.6:   # the jacket halves fly off
                for sg in(-1,1):A_=W@T(-.2-q*2.0,1.05+q*2.6-4*q*q,sg*(.35+q*4.6))@RY(sg*(1.5+q*9))@RX(q*7);P_rbox(r,A_,.03,.46,.24,'#22222b',.01);P_box(r,A_@T(-.018,0,0),.008,.42,.20,RED)
            for j in range(10):
                e=t-(552.27+.030*j+.10)
                if 0<e<.10:
                    for i in range(6):a=i*1.05+j;P_box(r,W@T(.32,1.05-j*.07+math.sin(a)*(.1+e*3.2),math.cos(a)*(.16+e*3.2))@RX(-a),.02,.02,.14,YEL if i%2 else '#ffffff',flags=UNLIT|NOSHADOW)
        c=spline(t,[(550.6,(8.0,1.15,7.0)),(551.7,(7.5,1.3,6.3)),(552.12,(6.15,1.35,2.75)),(552.40,(5.75,1.25,2.75)),(552.62,(3.1,1.45,5.5)),(552.84,(4.1,1.0,5.6)),(553.0,(7.0,.50,4.5)),(554.2,(6.35,.58,3.8))]);g_=spline(t,[(550.6,(2.0,1.65,-1)),(551.7,(2.3,1.55,-1)),(552.12,(4.15,1.22,-.4)),(552.40,(4.1,1.12,-.4)),(552.62,(1.15,1.35,0)),(552.84,(1.05,1.25,0)),(553.0,(2.0,1.15,-.2)),(554.2,(2.35,1.12,-.2))]);jj=.07*math.exp(-(t-TB)*7)*(t>TB)+.02*(552.36<t<552.7);r.cam(tuple(np.array(c)+jj*np.array([noise(t*37),noise(t*37,3),0])),g_,spline(t,[(550.6,(42,)),(552.1,(38,)),(552.62,(46,)),(554.2,(44,))])[0],roll=spline(t,[(550.6,(0,)),(552.4,(.04,)),(552.95,(-.06,)),(554.2,(-.035,))])[0])
    def over(s,t,g,r):
        q=t-s.TB
        if 0<=q<.10:g.fill('#ffffff',.75*(1-q/.10))
        if 0<=q<.3:g.speed(1000,600,t,40,'#ffffff',.8*(1-q/.3),470)

def city(g,t,top,hor,walls,wins,seed=0,base=640,sc=26,floor=None,amp=270,stars=60):
    """2D neon skyline for backdrop()"""
    g.grad(top,hor,0,0,1920,base);[g.circle(rnd(i,seed+1)*1920,rnd(i,seed+2)*430,1.5+rnd(i,seed+3)*3.5,'#ffffff',.85) for i in range(stars)];g.rect(0,base,1920,1080-base,floor or hor)
    for i in range(30):
        x=(i*92-t*sc)%2760-300;w=74+rnd(i,seed)*50;h=90+rnd(i,seed+4)*amp;g.rect(x,base-h,w,h+10,walls[i%len(walls)],1,0,6,'#170a4a')
        for a in range(int(w//24)):
            for b in range(int(h//34)):
                if rnd(i*7+a*3+b*11,seed)>.45:g.rect(x+9+a*24,base+10-h+b*34,13,18,wins[int(rnd(i+a+b*5,seed)*len(wins))])
def night(r,c=(0,0,0),R=12,rimc=(.1,.95,1),fog='#ff4fa0',fd=150,sun=(-.4,.6,.6),shade=(.46,.34,.88)):
    r.light(sun=sun,sunc=(1.02,.92,1.12),shade=shade,center=c,radius=R,rim=.7,rimc=rimc);r.fog(fog,fd,.85);r.toon(ink='#120a3a')
LAPPED=['STR','SAI','BEA','BOT','ALB','BOR','ALO','GAS','HUL','COL','PER']
TK={'Aston Martin':'AST','Williams':'WIL','Haas':'HAA','Cadillac':'CAD','Audi':'AUD','Alpine':'ALP'}
trans(554.0,'whip',.26)
@scene(554.0,556.85)
class Singapore:
    """lapped cars take a ticket and wait behind the rope"""
    def __init__(s):s.tk=[tex(f'a3_tkt{i}',256,256,lambda g,i=i:(g.rect(8,8,240,240,CREAM,1,26,12),g.rect(8,8,240,70,RED,1,26,12),g.text('LAPPED',128,60,46,'#ffffff','bar9','c'),g.text(f'{i+1:02d}',128,206,120,al='c'))) for i in range(11)]
    def world(s,t,r):
        X=-14+(t-554.0)*37;backdrop(r,lambda g:city(g,t-554,'#063b5c','#19e0c0',['#0a5a6e','#0c4a66','#0f6f78'],['#ffd21a','#ff5db0','#b7fff0'],7,630,60,'#0b7c86'));night(r,(X,.5,-1),13,(1,.35,.8),'#19c8b8',150,(.35,.7,.6),(.42,.46,.86));ground(r,'#0b7c86',-.06);road(r,0,13,col='#3b4f8e',kerb=PINK,line='#b7fff0')
        for i,c in enumerate(LAPPED):
            x=i*6.9;d=DRV[c];car(r,T(x,.02,-4.3),TK[d['team']],d['number'],dist=0,driver='LEC' if i%3 else 'BEA',tyre='med',brake=1);k=pop(t,554.15+i*.05,.25)
            P_cyl(r,T(x-.9,1.15,-4.3),.025,.9,'#ffffff')
            if k>0:P_board(r,T(x-.9,2.55,-4.3)@RZ(.08*math.sin(t*5+i))@S(k),1.35,1.35,s.tk[i])
        for i in range(-2,26):
            x=i*3.1-1;P_cyl(r,T(x,0,-2.35),.18,.05,YEL);P_cyl(r,T(x,0,-2.35),.045,1.0,YEL);P_sphere(r,T(x,1.04,-2.35),.085,YEL);r.tube([(x,.92,-2.35),(x+1.55,.60,-2.35),(x+3.1,.92,-2.35)],.05,RED)
        for i in range(12):x=i*9-10;P_sphere(r,T(x,5.6+.2*math.sin(t*2+i),-8),.75,['#ff5db0',YEL,'#ff7a1a'][i%3],flags=UNLIT);P_cyl(r,T(x,6.2,-8),.02,3,'#ffffff')
        nightcar(r,T(X,.02,1.2),dist=X)
        for i in range(12):q=(t*4+i/12)%1;P_box(r,T(X-3-q*5,.5+rnd(i)*.7,1.2+(rnd(i,2)-.5)*2.2),1.6*(1-q),.03,.03,'#b7fff0',flags=UNLIT|NOSHADOW)
        k=ss(pr(t,554,2.6));r.cam((X+lerp(7.0,6.0,k),lerp(1.2,1.7,k),lerp(6.6,5.6,k)),(X+.4,1.35,-1.4),50,roll=-.04)
    def over(s,t,g,r):
        X=-14+(t-554.0)*37;n=max(0,min(11,int(X/6.9+1)))
        if t>555.0:g.slab(f'{n}',360,330,260,YEL,1+.12*(1-pr((X/6.9)%1,0,.5))*(n<11),-6,ink=22);g.slab('LAPPED',400,510,100,'#ffffff',back(pr(t,555.12,.2)),-6)
def hat(r,H,c='#c98a4a'):r.draw(mesh('a3_hat',lambda b:(b.lathe([(0,0),(.30,.02),(.34,.07),(.345,.085),(.17,.04),(.16,.16),(.13,.21),(0,.19)],20,['A','A','A','A','B','A','A']),)),H@T(0,.165,0)@S(1,1,1.0),c,RED)
@scene(556.85,558.5)
class Austin:
    """Max brings a lasso"""
    def world(s,t,r):
        u=t-556.85;off=u*52;r.skyc('#12b5c9','#ffe08a','#ffe08a',sun=True,sund=(-.3,.25,-.9),sunsize=.14);r.light(sun=(-.3,.75,.6),shade=(.62,.42,.58),center=(1,0,0),radius=13);r.fog('#ffd58a',220,.9);ground(r,'#e8823a',-.05);road(r,off,13,col='#8a6a72',kerb=BLUE)
        for i in range(9):
            x=((i*24-off*.5)%200)-100;P_cyl(r,T(x,-.1,-55-rnd(i)*20),9+rnd(i)*5,7+rnd(i,2)*13,['#d2602c','#c04f2a'][i%2])
        for i in range(9):
            x=((i*13-off)%117)-58;C=T(x,0,-11-rnd(i)*4);[r.tube(q,.32,'#2f9e55',C) for q in([(0,0,0),(0,2,0),(0,3.6,0)],[(0,1.6,0),(1.0,1.7,0),(1.1,2.7,0)],[(0,1.2,0),(-.9,1.3,0),(-1.0,2.2,0)])]
        k=eio(pr(t,557.34,.75));xR=lerp(3.4,-3.6,k);xV=lerp(-6.6,4.2,k);zR,zV=-1.4,1.5;MR=T(xR,.02,zR)@RY(.10*math.sin(t*22)*(k>0)*(k<1));MV=T(xV,.02,zV)
        car(r,MR,'FER',16,dist=off,tyre='med',brake=float(0<k<1));car(r,MV,'RBR',3,dist=off*1.2,driver='VER',tyre='soft');hat(r,MV@T(.02,.98,0)@S(1.7))
        fl=eo(pr(t,557.0,.28));h=xf(MV,(.1,1.35,-.35));tgt=xf(MR,(-2.6,1.05,0));L_=tuple(lerp(a,b,fl) for a,b in zip(h,tgt));L_=(L_[0],L_[1]+math.sin(PI*fl)*2.2+(1-fl)*.9,L_[2]);rad=lerp(1.25,.85,fl);wob=.35*math.sin(t*26)*(1-fl)
        r.draw(mesh('a3_loop',lambda b:b.torus(1,.085,None,'A',0,26,6)),T(*L_)@RX(wob)@RZ(wob*.6)@S(rad*1.15,1,rad*1.25),'#ffe9b0');mid=tuple(lerp(a,b,.5) for a,b in zip(h,L_));r.tube([h,(mid[0],mid[1]+(.9*math.sin(t*20)*(1-fl)+.02),mid[2]),L_],.075,'#fff0c4');cuffarm(r,(xV+.05,.95,zV-.2),(xV+.05,1.1,zV-.5),h,col='#1b2350')
        if k>0:spray(r,MR,t,12,sz=.45,col='#ffe0b0',back_=4)
        r.cam((lerp(1.0,3.0,k),lerp(4.2,3.0,k),lerp(9.0,7.8,k)),(lerp(-1.6,.4,k),1.05,0),46,roll=.05)
    def over(s,t,g,r):
        if t>557.6:g.slab('YEEHAW',1430,250,150,'#ffffff',stampk(t,557.64),6,f='bang',ink=20)
        if t>556.95:g.slab('AUSTIN: MAX',400,850,96,YEL,back(pr(t,556.98,.2)),-5)
@scene(558.5,560.05)
class Mexico:
    """papel picado, a pinata and Antonelli"""
    def __init__(s):
        def pp(k):
            def f(g):
                c=[PINK,TEAL,ORANGE,PURPLE,YEL,GREEN][k];g.poly([(6,0),(250,0),(250,200)]+[(250-i*30.5,200+(34 if i%2 else 0)) for i in range(9)]+[(6,0)],c)
                p=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear);[g.c.drawCircle(128+math.cos(a)*52,104+math.sin(a)*52,17,p) for a in [i*PI/4 for i in range(8)]];g.c.drawCircle(128,104,18,p);[g.c.drawCircle(x,y,9,p) for x in(34,222) for y in(36,104,172)]
            return tex(f'a3_pp{k}',256,256,f)
        s.p=[pp(k) for k in range(6)]
    def world(s,t,r):
        u=t-558.5;r.skyc('#ff3f8e','#ffd23a','#ffd23a');r.light(sun=(-.35,.75,.65),shade=(.62,.4,.62),center=(0,1.5,0),radius=8);r.fog('#ffd23a',160,.8);ground(r,'#ff8a2a',-.02)
        for sg in(-1,1):P_stand(r,T(sg*15,0,-11)@RY(-sg*.5),cols=MIXC,w=30,roof=TEAL,t=t+sg,seed=sg+1)
        P_podium(r,T(0,0,0)@RY(-PI/2),(YEL,PINK,TEAL));b=abs(math.sin(t*7))*.35;fig(r,T(0,1.2+b,0)@RY(-PI/2),**ANTS,hands=((.12,1.5,-.42),(.12,1.5,.42)),feet=((.0,.12*b,-.16),(0,.12*b,.16)));P_trophy(r,T(.47,1.2+b+1.47,.12)@S(.9)@RZ(-.2),YEL)
        for j in range(5):
            z=1.6-j*2.0;y0=5.35+j*.5
            r.tube([(-9,y0+.6,z),(0,y0-.35,z),(9,y0+.6,z)],.025,'#ffffff')
            for i in range(11):x=-7.6+i*1.52;r.draw(mesh('uquad2',lambda b:b.quad(1,1,ds=True)),T(x,y0-.33+.0117*x*x-.62,z)@RX(.22*math.sin(t*5+i*.8+j))@S(1.4,1.4,1),tex=s.p[(i+j*2)%6],flags=NOSHADOW)
        # pinata star
        pk=pr(t,559.0,.5);S_=T(2.7,3.0,.4)
        if pk<=0:
            P_sphere(r,S_@RZ(.25*math.sin(t*8)),.42,PURPLE)
            for i in range(7):a=i*2*PI/7+t;P_cone(r,S_@RZ(a)@T(0,.32,0),.22,.7,[PINK,YEL,TEAL][i%3])
        for i in range(110):
            q=t-559.0-rnd(i,9)*.12;
            if i<60 and q>0:a=i*2.4;v=2+rnd(i)*5;p=(2.7+math.cos(a)*v*q,max(.03,3+3*rnd(i,2)*q+2*q-4.5*q*q),.4+math.sin(a)*v*q*.8)
            elif i>=60:p=(-6+rnd(i)*12,6-(t*1.6+rnd(i,2)*6)%6,-2+rnd(i,3)*5)
            else:continue
            P_box(r,T(*p)@RX(t*8+i)@RY(i),.20,.015,.14,MIXC[i%6])
        r.cam((lerp(-2.0,.7,ss(u/1.5)),lerp(1.3,1.8,u/1.5),lerp(5.6,4.4,ss(u/1.5))),(.45,2.55,0),50,roll=.05-.06*u)
    def over(s,t,g,r):
        if t>558.62:g.slab('MEXICO: KIMI',400,840,96,YEL,back(pr(t,558.65,.2)),-5)
trans(560.05,'tear',.32)
@scene(560.05,566.0)
class Interlagos:
    """Max's lane physically shoves the red lane out of the way, then he runs through two banners"""
    def __init__(s):s.b1=tex('a3_bn1',1024,512,lambda g:(g.text('SPRINT',512,340,230,INK,al='c'),),YEL);s.b2=tex('a3_bn2',1024,512,lambda g:(g.text('GRAND',512,220,210,'#ffffff',al='c'),g.text('PRIX',512,430,210,YEL,al='c')),'#1b2350')
    def world(s,t,r):
        u=t-560.05;off=u*60;fl=1. if (int(t*9)%13 in(0,2) and t>561) or 0<t-562.24<.12 else 0.
        r.skyc('#0f6b3a','#d8f03a','#d8f03a');r.light(sun=(-.35,.75,.6),sunc=(1.0+.3*fl,1.03+.3*fl,.95+.3*fl),shade=(.42,.52,.62),center=(0,0,0),radius=15,rim=.4,rimc=(.9,1,.5));r.fog('#b9dc3c',150,.95);ground(r,'#1f8a4a',-1.2)
        def slab(b):
            b.box(400,1.0,7.6,T(0,-.52,0),'A');b.box(400,.02,7.0,T(0,.0,0),'B',MATTE)
            for i in range(-50,50):
                for z in(-3.65,3.65):b.box(4,.05,.32,T(i*8,.02,z),'C')
            for i in range(-25,25):b.box(5,.012,.16,T(i*16,.012,0),'#ffffff',NOINK)
        sh=back(pr(t,562.24,.45),1.2);pre=ss(pr(t,561.4,.8))*.35*(1-pr(t,562.24,.1));zB=lerp(3.9,1.4-0,0)+0;zv=lerp(3.95,.2,sh)+.0;zr=lerp(-3.95,-9.8,sh);tl=.20*sh+.05*math.sin((t-562.6)*9)*math.exp(-max(0,t-562.6)*3)*(t>562.6)
        MB_=T(-(off%16),0,zv+.0);MRd=T(0,-.8*sh,zr)@RX(tl);r.draw(mesh('a3_laneslab',slab),MB_,'#1b2350','#4a5c96',YEL);r.draw(mesh('a3_laneslab'),MRd@T(-(off%16),0,0),'#8f1218','#8a4a56','#ffffff')
        xV=keys(t,[(560,-15),(562.1,-6.5),(562.5,0.5),(564,1.5),(566,1.8)]);xR=keys(t,[(560,1.5),(562.2,1.0),(563.6,-2.6),(565,-9),(566,-16)])
        MV=T(xV,.02,zv);car(r,MV,'RBR',3,dist=off,driver='VER',tyre='wet');MR=MRd@T(xR,.02,0)@RY(.10*math.sin(t*13)*(0<t-562.24<1.2));car(r,MR,'FER',16,dist=off,tyre='wet')
        spray(r,MV,t,18,sz=.6 if t<563.8 else .3,col='#f2ffd8',back_=8 if t<563.8 else 4);spray(r,MR,t,14,sz=.55,col='#f2ffd8',back_=8)
        if 562.2<t<563.4:
            for i in range(26):q=(t-562.24)*1.1+rnd(i)*.1;P_smoke(r,(-12+i*1.05,.1+q*2.2*rnd(i,2),-4.0-q*2.5),(.3+q*.7)*(1-cl(q)**2)+.01,'#f2ffd8',i)
        # banners across his lane
        for t0,tx_ in((564.55,s.b1),(565.60,s.b2)):
            dx=(t0-t)*46+xV+3.1
            if -30<dx<75:
                for z in(-4.3,4.3):P_box(r,T(dx,2.6,zv+z),.3,7.4,.3,'#ffffff')
                P_box(r,T(dx,6.2,zv),.35,.4,8.9,YEL)
                if t<t0:P_board(r,T(dx,3.1,zv)@RY(PI/2),8.2,5.6,tx_)
                else:
                    q=t-t0
                    for i in range(14):P_box(r,T(dx+q*(16+14*rnd(i)),max(.05,.8+rnd(i,2)*4+3*q-6*q*q),zv+(rnd(i,3)-.5)*8*(1+q))@RX(q*9+i)@RY(q*7+i),1.3,.02,1.0,YEL if tx_==s.b1 else '#1b2350')
        for i in range(16):x=((i*17-off*.8)%272)-120;P_tree(r,T(x,-1.2,-26-rnd(i)*14)@S(3+rnd(i,2)),['#157a3f','#1f9a4d'][i%2])
        c=spline(t,[(560,(8.6,1.4,2.2)),(562.0,(8.4,1.9,3.4)),(562.7,(8.0,3.6,8.8)),(563.4,(5.5,3.4,9.6)),(564.0,(-5.0,4.0,6.4)),(564.6,(-7.6,3.7,2.2)),(566.1,(-6.6,3.0,1.6))]);g_=spline(t,[(560,(-2,1.1,-1.9)),(562.0,(-2,1.0,.2)),(562.7,(-.6,.6,-2.6)),(563.4,(.4,.8,-1.4)),(564.1,(4,1.3,0)),(564.7,(8,1.9,0)),(566.1,(9,1.8,0))]);sk=.10*math.exp(-max(0,t-562.24)*4)*(t>562.24);r.cam(tuple(np.array(c)+sk*np.array([noise(t*30),noise(t*30,3),0])),g_,46,roll=.03*math.sin(t))
    def over(s,t,g,r):
        rain(g,t,90,a=.6,c='#f7ffe0')
        if 562.22<t<562.75:bolt(g,1500,-20,1180,470,int(t*20),24)
        if t<562.0:g.name(t,560.65,561.9,'INTERLAGOS','round 21 · of course it is raining',90,770,GREEN)
        if 562.24<t<563.9:g.slab('MOVE.',470,270,220,YEL,stampk(t,562.26)*(1-pr(t,563.7,.2)),-6,ink=22)
        for t0 in(564.55,565.6):
            if t0<t<t0+.3:g.speed(960,520,t,40,'#ffffff',.7,420)
@scene(566.0,569.8)
class Six:
    """the podium in the rain. Robert is still holding the P1 sign. Max leans over and takes it"""
    def __init__(s):s.p=neon('p1',['P1'],YEL,'#7a1040',256,200,'#ffffff')
    def world(s,t,r):
        u=t-566;r.skyc('#0f6b3a','#d8f03a','#d8f03a')
        def bg(g):g.grad('#118a48','#e4f53a');g.rays(960,700,'#fff27a',14,t*.12,.35);g.dots(0,640,1920,440,'#0f6b3a',34,0,.8,.5)
        backdrop(r,bg);r.light(sun=(-.35,.7,.7),shade=(.42,.5,.66),center=(0,1.5,0),radius=6,rim=.5,rimc=(1,1,.5));r.draw(mesh('a3_pool'  ,lambda b:b.tris([(0,0,0)]+[(math.cos(a),0,-math.sin(a)) for a in np.linspace(0,2*PI,41)],[(0,i+1,i+2) for i in range(40)],'A',MATTE|NOINK)),T(0,0,0)@S(8,1,6),'#1f8a4a',id=250);P_=T(0,0,0)@RY(-PI/2);P_podium(r,P_,(YEL,'#c9ccd8','#d08a4a'))
        # Robert, third step: holds the sign, then holds the air. he never moves
        o=rob(r,P_@T(0,.6,1.75),'race',hands=((.34,1.18,-.60),(.06,.70,.34)));hr_=o['handL'][:3,3]
        gr=eio(pr(t,565.96,.24));pl=eio(pr(t,566.34,.34));b=abs(math.sin(t*5.5))*.07*pr(t,566.95,.1)
        hd=(lerp(lerp(.10,.36,gr),.16,pl),lerp(lerp(.75,1.02,gr),1.56,pl),lerp(lerp(.34,.80,gr),.44,pl));m=fig(r,P_@T(0,1.2+b,0),**VERS,hands=((.12,1.50,-.42-.18*pl),hd),lean=(.06*gr*(1-pl),.34*gr*(1-pl),0),hr=(-.55*gr*(1-pl),0,0));hm=m['handR'][:3,3]
        h=m['handL'][:3,3];P_trophy(r,T(h[0],h[1]-.02,h[2])@S(1.15),YEL);P_trophy(r,T(.52,1.2,.45)@S(.8),'#d5dbe6')
        # the sign
        a=hr_+np.array([0,-1.05,0]);q=pr(t,566.30,.04);bt=a if q<1 else hm+np.array([0,-1.32,0]);
        if q>=1:e=ss(pr(t,566.34,.10));bt=a*(1-e)+bt*e
        wob=.10*math.sin((t-566.68)*16)*math.exp(-max(0,t-566.68)*3)*(t>566.68);M=T(*bt)@RZ(wob);P_cyl(r,M,.035,2.0,'#d5dbe6');P_screen(r,M@T(0,2.36,.05),1.15,.88,s.p,frame='#24104f',glow=True)
        # Kimi sprays the bottle over everybody
        sp=t-567.45;bp=eo(pr(t,567.25,.25));k=fig(r,P_@T(0,.85,-1.75),**ANTS,hands=((.10,.72,-.34),(lerp(.1,.40,bp),lerp(.72,1.22,bp),lerp(.34,.30,bp))),hr=(-.4*bp,.1*bp,0));kh=k['handR'];B=T(kh[0,3],kh[1,3]-.02,kh[2,3])@RZ(.95*bp)@T(0,.10,0);P_cyl(r,B@T(0,-.16,0),.06,.30,'#1f7a4d');P_cyl(r,B@T(0,.14,0),.028,.14,YEL);tip=xf(B,(0,.30,0))
        if sp>0:
            for i in range(90):
                q=((t-567.45)*1.5+i/90)%1
                if q<sp*1.5 and t<569.9:P_sphere(r,T(tip[0]-q*4.6*(.82+.3*rnd(i)),max(.05,tip[1]+q*2.9*(.8+.4*rnd(i,2))-3.6*q*q),tip[2]+.05+(rnd(i,3)-.3)*1.0*q),.028+.05*rnd(i,4)*(1-q*.4),['#ffffff','#fff0b0'][i%2],flags=NOSHADOW)
        for i in range(12):q=(t*1.6+rnd(i))%1;n=int(t*1.6+rnd(i));P_sphere(r,T(-3+6*rnd(i,n+2),.02,1.1+rnd(i,n+3)*1.4)@S(1,.15,1),.05+.16*q,'#d6f5a8',flags=NOSHADOW|NOINKI,alpha=.8*(1-q))
        k=ss(u/3.6);k0=ss(pr(t,566.45,.9));r.cam((lerp(-1.9,lerp(.5,.1,k),k0),lerp(1.75,1.55,k0),lerp(4.9,lerp(6.7,6.2,k),k0)),(lerp(-.95,.12,k0),lerp(2.0,2.30,k0),0),46,roll=lerp(-.05,.02,k0))
    def over(s,t,g,r):
        rain(g,t,80,a=.6,c='#f7ffe0');g.standings(t,566.72,569.75,21,3,1500,130)
        if 566.36<t<566.62:bolt(g,1180,-20,900,330,int(t*20),20)
        if t>567.08:g.slab('+6',330,285,260,YEL,stampk(t,567.12),-7,ink=24,depth=(14,17));t>567.55 and g.slab('POINTS',335,440,84,'#ffffff',back(pr(t,567.58,.2)),-7)
        for i,t0 in enumerate((568.02,568.2,568.38)):
            if t>t0:
                with g.at(1505+i*165,545,back(pr(t,t0,.25)),-4+i*4):g.rect(-70,-70,140,140,['#1b1550','#3a1a9a','#7a1f6a'][i],1,24,9,'#ffffff',sh=9);g.text(str(22+i),0,34,94,YEL,al='c')
        if t>568.55:g.text('ROUNDS LEFT',1670,690,66,'#ffffff','bar9','c',ink=16,a=pr(t,568.6,.15))

# ---------------------------------------------------------------- LAS VEGAS
def neon(key,lines,c='#ff5db0',bg='#1b0f4a',w=512,h=256,c2='#2ee6ff'):
    def f(g):
        g.rect(8,8,w-16,h-16,bg,1,34);g.rect(16,16,w-32,h-32,None,1,28,9,c2);n=len(lines)
        for i,l in enumerate(lines):sz=h*.62/n;y=h*(i+.5)/n*.86+h*.07+sz*.36;g.text(l,w/2,y,sz,c if i%2==0 else c2,al='c',maxw=w*.84)
    return tex('a3_ne'+key,w,h,f)
def bulbs(r,M,w,h,t,n=9,c=YEL,sz=.13):
    """chasing bulbs round a sign"""
    P=[(-w/2+i*w/n,h/2) for i in range(n)]+[(w/2,h/2-i*h/5) for i in range(5)]+[(w/2-i*w/n,-h/2) for i in range(n)]+[(-w/2,-h/2+i*h/5) for i in range(5)]
    for i,(x,y) in enumerate(P):on=(i+int(t*9))%3!=0;P_sphere(r,M@T(x,y,.08),sz,c if on else '#7a3a8a',flags=UNLIT if on else 0)
SIGNS=[('OPEN','LATE'),('ALL IN',),('LUCKY','16'),('BUFFET',),('21',),('$$$',),('NO','NAPS'),('JACKPOT',),('HOTEL','HOTEL')]
def vsigns():return [neon(f'v{i}',l,['#ff5db0',YEL,'#2ee6ff',ORANGE][i%4],['#1b0f4a','#3a0f5a','#0f2a6a'][i%3],c2=['#2ee6ff','#ff5db0',YEL][i%3]) for i,l in enumerate(SIGNS)]
trans(569.8,'dots',.4)
def vegas(r,g=None):r.skyc('#1a0b5c','#ff4fc0','#5a1a9a')
@scene(569.8,572.7)
class Vegas:
    """a street made only of signs, and a question the size of a hotel"""
    def __init__(s):
        s.q=tex('a3_vq',512,512,lambda g:(g.circle(256,256,240,'#1b0f4a',1,14,'#2ee6ff'),g.text('?',256,420,460,YEL,al='c')));s.sg=vsigns();s.an=neon('an',['ANOTHER','NIGHT RACE'],YEL,'#3a0f5a',1024,384,'#ff5db0')
    def world(s,t,r):
        X=(t-569.8)*30;vegas(r);night(r,(X,.5,0),15,(1,.4,.9),'#ff4fc0',130,(-.3,.8,.5),(.46,.34,.86));ground(r,'#4a1a9a',-.06);road(r,0,13,col='#3a2a7a',kerb='#ff7a1a',line='#2ee6ff');lit=pr(t,570.30,.5)
        for i in range(-2,16):
            for sg in(-1,1):
                n=i*2+(sg>0);x=i*9.5+(3 if sg>0 else 0);h=5.5+rnd(n)*8;w=6.5+rnd(n,2)*4;on=lit>rnd(n,5);M=T(x,h,sg*(11+rnd(n,3)*3))@RY(-PI/2+sg*.55*0+(-.55 if sg>0 else .55)*-1*0)
                M=T(x,h,sg*(11.5+rnd(n,3)*3))@RY(-PI/2+sg*.62);P_cyl(r,T(x,0,sg*(11.5+rnd(n,3)*3)-0),.22,h-w*.25,'#5a3aa8');P_box(r,M@T(0,0,-.3),w+.3,w*.5+.3,.4,['#5a2ab8','#2f1f8a','#8a1f7a'][n%3]);P_screen(r,M,w,w*.5,s.sg[n%len(SIGNS)],frame='#24104f',glow=on);on and bulbs(r,M,w+.2,w*.5+.2,t+n,7,[YEL,'#2ee6ff','#ff5db0'][n%3])
        nightcar(r,T(X,.02,.6),dist=X)
        # a blimp tows the question ahead of him
        k=eio(pr(t,571.28,.3));bx=X+lerp(33,21,ss(pr(t,569.8,2.8)));M=T(bx,8.3+.25*math.sin(t*2),-1.5+.3*math.sin(t*1.3))@RY(-PI/2);fl=(t>569.98 and int(t*17)%5!=0) or t>570.3
        P_sphere(r,M@T(0,8.4,0)@S(9.5,2.7,2.9),1,['#ff5db0','#7c4dff'][0]);P_sphere(r,M@T(0,8.4,0)@S(9.6,.7,2.98),1,'#2ee6ff')
        for x in(-4,4):P_cyl(r,M@T(x,4.6,0),.08,2.6,'#d5dbe6')
        if k<.5:P_screen(r,M@RY(k*PI),9.6,9.6,s.q,frame='#24104f',glow=bool(fl))
        else:P_screen(r,M@T(0,1.2,0)@RY(-(1-k)*PI),15.5,5.8,s.an,frame='#24104f',glow=True);k>=1 and bulbs(r,M@T(0,1.2,0),15.9,6.2,t,13,'#ffffff',.2)
        for i in range(14):q=(t*4+i/14)%1;P_box(r,T(X-3-q*6,.4+rnd(i)*.8,.6+(rnd(i,2)-.5)*2.2),2.0*(1-q),.035,.035,['#2ee6ff','#ff5db0'][i%2],flags=UNLIT|NOSHADOW)
        k=pr(t,569.8,2.9);r.cam((X-lerp(9.5,7.4,k),lerp(2.2,1.6,k),lerp(4.2,3.0,k)),(X+10,lerp(4.6,4.4,k),-.5),58,roll=.03*math.sin(t*1.5))
@scene(572.7,574.25)
class Clinic:
    """another clinic: the rest of the grid in bandages, queueing"""
    def __init__(s):s.c=neon('cl',['CLINIC'],'#ffffff','#7a1040',512,160,'#ff5db0');s.no=tex('a3_nx',256,256,lambda g:(g.rect(92,20,72,216,'#7dffb0',1,12),g.rect(20,92,216,72,'#7dffb0',1,12)))
    def world(s,t,r):
        u=t-572.7;vegas(r);r.skyc('#0b2a6a','#19e0c0','#0b7c86');night(r,(0,1,0),13,(.4,1,.8),'#19c8b8',130,(-.35,.8,.6),(.46,.44,.86));ground(r,'#2a4aa0',-.03);P_box(r,T(0,4,-9),40,8,.6,'#fff4df');P_box(r,T(0,.6,-8.65),40,1.2,.1,TEAL)
        k=pop(t,572.84,.25);P_screen(r,T(-1.2,5.9,-8.5)@S(max(k,.01)),8.5,2.6,s.c,frame='#24104f',glow=t>572.86);P_screen(r,T(6.3,5.9,-8.5)@RY(.6*math.sin(t*4))@S(max(k,.01)),2.6,2.6,s.no,frame='#0b7c86',glow=True)
        for i,(x,tm,d) in enumerate([(-8.6,'MCL','BEA'),(-1.6,'MER','ANT'),(5.4,'RBR','VER')]):
            M=T(x,.02,-4.6)@RY(.10);car(r,M,tm,None,driver=d,wheels=(1,1,1,1));[P_rbox(r,M@T(1.55,.72+.03*j,0)@RZ(-.12)@RY(a),1.7,.07,.42,'#ffc79a',.03) for j,a in enumerate((.7,-.7))];P_cyl(r,M@T(-.75,.86,0)@RZ(PI/2),.50,.42,'#ffffff');P_cyl(r,M@T(.02,1.06,0),.225,.10,'#ffffff')
            P_cyl(r,M@T(-.2,0,1.55),.03,2.5,'#d5dbe6');P_rbox(r,M@T(-.2,2.35,1.55),.36,.5,.14,'#ff8aa8',.05);r.tube([tuple(xf(M,(-.2,2.1,1.55))),tuple(xf(M,(0,1.6,1.3))),tuple(xf(M,(.05,1.05,.25)))],.02,'#ff8aa8')
        x=-15+(t-572.75)*21;nightcar(r,T(x,.02,.9),dist=x)
        fig(r,T(8.9,0,-2.2)@RY(PI+.5),'suit','#ffffff',TEAL,legs='#ffffff',mood='shock',hair='puff',hairc='#5a4632',hands=((.40,1.05,-.1),(.35,1.0,.15)));P_box(r,T(8.55,1.12,-2.0)@RY(.5)@RZ(.5),.03,.42,.32,'#ffc21a')
        r.cam((lerp(-2.2,1.2,ss(u/1.5)),2.3,5.4),(lerp(-1.0,.8,ss(u/1.5)),2.35,-4),56)
@scene(574.25,576.05)
class Slots:
    """0 - 0 - 0: zero mistakes"""
    S=['7','3','9','4','1','8','2','6','5']
    def reel(s,i,t):
        stop=574.98+i*.16
        def f(g):
            g.fill('#fffdf5');v=0 if t>=stop else 1
            off=0 if not v else (t*2600*(1+.1*i))%320
            for j in range(-1,3):
                d='0' if (not v and j==1) or (v and (j+int(t*8))%4==0) else s.S[(j+i*3+int(t*2600*(1+.1*i)//320 if v else 0))%9];g.text(d,128,190+(j-1)*320+off*(1 if v else 0)+70,240,RED if d=='0' else INK,al='c')
            g.grad('#00000000' if 0 else '#cfc4e8','#fffdf5',0,0,256,40) if v else None
        return texlive(f'a3_reel{i}',256,320,f)
    def __init__(s):s.m=neon('mis',['MISTAKES'],YEL,'#7a1040',1024,200,'#ffffff')
    def world(s,t,r):
        u=t-574.25;vegas(r);night(r,(0,1.4,0),6,(1,.4,.9),'#ff4fc0',60,(-.25,.55,.85),(.5,.36,.82));P_box(r,T(0,-.05,0),60,.1,40,'#5a1a9a',id=250)
        for i in range(7):
            x=-9+i*3.4;P_rbox(r,T(x,1.5,-6),2.3,3,1.4,['#ff5db0','#2ee6ff',YEL,ORANGE][i%4],.1);P_box(r,T(x,1.8,-5.25),1.7,1.0,.06,'#1b0f4a');bulbs(r,T(x,1.8,-5.2),1.8,1.1,t+i,5,'#ffffff',.06)
        P_rbox(r,T(.8,1.35,-.6),4.0,2.7,1.5,RED,.14);P_rbox(r,T(.8,2.98,-.6),4.3,.75,1.4,'#7a1040',.12);P_screen(r,T(.8,2.98,.12),3.8,.62,s.m,frame='#24104f',glow=True);P_rbox(r,T(.8,1.72,.16),3.5,1.45,.12,YEL,.05);bulbs(r,T(.8,1.72,.20),3.4,1.36,t,10,'#fff4c0',.05)
        for i in range(3):b=.03*math.sin(PI*pr(t,574.98+i*.16,.16));P_screen(r,T(.8+(i-1)*1.05,1.72-b,.26),.95,1.18,s.reel(i,t),frame='#24104f',depth=.05)
        lv=eio(pr(t,574.35,.18))*(1-eio(pr(t,574.6,.3)));A=T(3.0,1.25,-.5)@RX(lv*1.5);P_cyl(r,A,.05,1.15,'#d5dbe6');P_sphere(r,A@T(0,1.2,0),.17,YEL)
        P_rbox(r,T(.8,.42,.45),2.6,.12,.7,YEL,.04)
        for i in range(60):
            t0=575.32+rnd(i)*.55;q=t-t0
            if q>0:x=.8+(rnd(i,2)-.5)*2;y=max(.05+rnd(i,6)*.12,.5+1.2*q-5*q*q);coin(r,T(x+(rnd(i,3)-.5)*q*1.2,y,.75+min(q,.7)*(1+rnd(i,4)*2.0))@RX(q*8 if y>.2 else 0)@S(.55))
        nightrob(r,T(-1.75,0,.75)@RY(-PI/2+.22))
        k=ss(u/1.8);r.cam((lerp(-1.6,-.35,k),lerp(1.45,1.6,k),lerp(5.6,4.6,k)),(lerp(-.2,-.1,k),lerp(1.62,1.72,k),0),44,roll=-.03)
@scene(576.05,579.05)
class Snatch:
    """the P1 sign lives on a pole on Max's car. until it doesn't."""
    def __init__(s):s.sg=vsigns();s.p=neon('p1',['P1'],YEL,'#7a1040',256,200,'#ffffff');s.f=neon('p4',['+4'],YEL,'#3a0f5a',512,320,'#2ee6ff')
    def world(s,t,r):
        u=t-576.05;off=u*55;vegas(r);night(r,(0,.5,0),13,(.3,.8,1),'#ff4fc0',130,(-.35,.75,.55),(.48,.36,.86));ground(r,'#4a1a9a',-.06);road(r,off,13,col='#3a2a7a',kerb='#ff7a1a',line='#2ee6ff')
        for i in range(10):
            x=((i*14-off)%140)-70;h=4+rnd(i)*5;w=7+rnd(i,2)*2.5;M=T(x,h,-13-rnd(i,3)*4)@RY(.12);P_box(r,T(x,h/2,-13.4-rnd(i,3)*4),.4,h,.3,'#5a3aa8');P_screen(r,M,w,w*.5,s.sg[i%9],frame='#24104f',glow=True);bulbs(r,M,w+.2,w*.5+.2,t+i,7,[YEL,'#2ee6ff','#ff5db0'][i%3])
        k=eio(pr(t,576.15,1.1));xR=lerp(-8.5,1.6,k);xV=lerp(1.6,-2.4,eio(pr(t,576.5,1.3)));MV=T(xV,.02,-1.9);MR=T(xR,.02,1.35);car(r,MV,'RBR',3,dist=off,driver='VER',tyre='med');nightcar(r,MR,dist=off*1.05)
        h=pr(t,576.52,.42);a=xf(MV,(-1.0,1.05,0));b=xf(MR,(-1.0,1.05,0));e=ss(h);p=a*(1-e)+b*e;p[1]+=math.sin(PI*h)*1.6;land=math.sin(pr(t,576.94,.6)*PI*4)*.12*(1-pr(t,576.94,.6))*(t>576.94);M=T(*p)@RY(h*2*PI)@RZ(land+.05*math.sin(t*7));P_cyl(r,M,.05,1.5,'#d5dbe6');P_screen(r,M@T(0,2.05,.09),1.75,1.35,s.p,frame='#24104f',glow=True);P_screen(r,M@RY(PI)@T(0,2.05,.09),1.75,1.35,s.p,frame='#24104f',glow=True)
        if t>577.45:
            q=eo(pr(t,577.45,.25));on=t>577.72 and int((t-577.72)*24)!=2;M=T(6.6,lerp(14,5.4,q),-6.5)@RY(-.22);P_screen(r,M,7.2,4.5,s.f,frame='#24104f',glow=on);on and bulbs(r,M,7.4,4.7,t,10,'#ffffff',.14);[r.tube([tuple(xf(M,(x,2.2,0))),tuple(xf(M,(x,12,0)))],.05,'#d5dbe6') for x in(-3,3)]
        for i in range(16):q=(t*4+i/16)%1;P_box(r,T(xR-3-q*6,.4+rnd(i)*.8,1.35+(rnd(i,2)-.5)*2.2),2.0*(1-q),.035,.035,['#2ee6ff','#ff5db0'][i%2],flags=UNLIT|NOSHADOW)
        k=ss(u/3);r.cam((lerp(3.6,5.0,k),lerp(1.3,1.6,k),lerp(8.6,8.4,k)),(lerp(-.3,2.0,k),lerp(1.8,2.7,k),-1),50,roll=lerp(-.05,.03,k))
    def over(s,t,g,r):
        if t>577.9:g.slab('POINTS',420,300,130,'#ffffff',back(pr(t,577.96,.2)),-5) if 0 else None
# ---------------------------------------------------------------- WOLFF
WOL=dict(outfit='team',c1='#ffffff',c2=TEAL,legs='#24222b',hair='short',hairc='#3a3340',skin=0)
def faceless(r,o,sk=0):r.draw(mesh('head'),o['head']@S(1.045,1.02,1.045),kit.SKIN[sk],id=95+0)
@scene(579.05,583.25)
class Headsets:
    """snap. next one. snap. there is a rack."""
    def __init__(s):s.sc=[tex(f'a3_gs{i}',512,256,lambda g,i=i:(g.fill('#0e2b3c'),g.stroke([(20+j*24,130+70*math.sin(j*.9+i*2)*rnd(j,i)) for j in range(20)],['#7dffb0',YEL,'#ff5db0'][i],9),g.text(['P2','GAP +4','WHY'][i],30,232,54,'#ffffff','bar9'))) for i in range(3)];s.sg=sign("TODAY'S HEADSETS",'#ffffff',TEAL,1024,128)
    def hs(s,r,M,half=0,col='#24222b'):
        """headset; half -1/1 draws one broken half"""
        def f(sg):
            def g(b):b.tube([(0,.21*math.sin(q),.172*math.cos(q)*1) for q in (np.linspace(0,PI/2,8) if sg>0 else np.linspace(PI/2,PI,8))],.022,'A');b.cyl(.07,.06,T(0,-.01,sg*.165)@RX(PI/2),'B',0,14)
            return g
        for sg in((-1,1) if half==0 else (half,)):r.draw(mesh(f'a3_hs{sg}',f(sg)),M,col,TEAL,id=70)
    def world(s,t,r):
        u=t-579.05;r.skyc('#0f8f8a','#c9fff2');P_box(r,T(0,-.05,0),20,.1,14,'#dfe7ea',id=240);P_box(r,T(0,2.6,-3.4),20,5.2,.2,'#15b5a6',id=241);P_box(r,T(0,.5,-3.28),20,.16,.06,'#ffffff');r.light(sun=(-.45,.8,.6),shade=(.55,.55,.78),center=(0,1,0),radius=7);r.fog('#c9fff2',900,.4)
        for i in range(3):P_screen(r,T(-3.6+i*1.9,2.75,-3.2),1.7,.95,s.sc[i],frame='#24222b',glow=False)
        s1,s2=579.52,580.5
        # rack of spares on the right
        for x in(1.6,4.6):P_box(r,T(x,1.3,-2.2),.09,2.6,.09,'#24222b')
        for y in(.85,1.55,2.25):P_box(r,T(3.1,y,-2.2),3.1,.07,.07,'#24222b')
        P_screen(r,T(3.1,2.85,-2.15),3.3,.44,s.sg,frame='#0b5f59')
        for j in range(3):
            for i in range(6):
                if (i,j)==(0,1) and t>579.75:continue
                s.hs(r,T(1.95+i*.46,.62+j*.70,-2.08)@RY(PI/2+.06*math.sin(t*2+i)),0,['#24222b',RED,'#5a3fb0'][(i+j)%3])
        # boss: his fists always hold what is drawn: whole headset, then one half each
        W=T(0,0,.2)@RY(-PI/2+.10);CZ=.175;HY=1.12;br1,br2=ei(pr(t,s1-.22,.22)),ei(pr(t,s2-.22,.22))
        sp=keys(t,[(579.0,CZ),(s1-.22,CZ)],lambda x:x);y=HY;fx=.44
        if t<s1:sp=CZ+.05*br1
        elif t<579.68:k=eo5(pr(t,s1,.09));sp=lerp(CZ+.05,.44,k);y=HY+.06*k
        elif t<580.14:k=ss(pr(t,579.68,.26));sp=lerp(.44,.30,k);y=lerp(HY+.06,.98,k);k=ss(pr(t,579.96,.18));sp=lerp(sp,CZ,k);y=lerp(y,HY,k)
        elif t<s2:sp=CZ+.05*br2
        elif t<581.3:k=eo5(pr(t,s2,.09));sp=lerp(CZ+.05,.46,k);y=HY+.08*k
        else:k=ss(pr(t,581.3,.35));sp=lerp(.46,.50,k);y=lerp(HY+.08,1.06,k)+.03*math.sin(t*7)*k;fx=lerp(.44,.36,k)
        str_=(br1 if t<s1 else br2 if 580.14<t<s2 else 0);jt=.016*math.sin(t*55)*(0<str_<1);opn=ss(pr(t,579.74,.08))*(1-ss(pr(t,580.06,.06)))
        o=fig(r,W,mood='angry',**WOL,hands=((fx,y+jt,-sp),(fx,y-jt,sp)),lean=(.10*str_,0,0),hr=(.10*math.sin(t*9)*(t<581.4)-.38*eio(pr(t,581.5,.3))*(1-eio(pr(t,582.0,.3))),-.10*str_,0),elbow=((-.2,-.6,-1),(-.2,-.6,1)))
        def held(sg,col,tilt,rot=0.):
            """one half with its ear cup inside the fist"""
            h=o['handL' if sg<0 else 'handR'][:3,3];R_=np.eye(4);R_[:3,:3]=W[:3,:3];s.hs(r,T(*h)@R_@RY(rot)@RX(sg*tilt)@T(0,.01,-sg*.165),sg,col)
        def fell(sg,col,t0,p0):
            """a half let go at t0 from p0: drops, lies on the floor"""
            q=t-t0;y2=max(.075,p0[1]-1.3*q-4.9*q*q);l=pr(t,t0+.22,.14);R_=np.eye(4);R_[:3,:3]=W[:3,:3];s.hs(r,T(p0[0]+.10*min(q,.5),y2,p0[2]+.12*min(q,.5))@R_@RX(sg*.55*(1-l))@RZ(PI/2*l),sg,col)
        if t<s1:[held(sg,'#24222b',.30*br1) for sg in(-1,1)]
        elif t<579.68:[held(sg,'#24222b',.55+.12*math.sin((t-s1)*40)*math.exp(-(t-s1)*9)) for sg in(-1,1)]
        else:[fell(sg,'#24222b',579.68,tuple(xf(W,(.47,1.10,sg*.42)))) for sg in(-1,1)]
        if 580.14<=t<s2:[held(sg,RED,.30*br2) for sg in(-1,1)]
        elif t>=s2:[held(sg,RED,(.55+.15*math.sin((t-s2)*40)*math.exp(-(t-s2)*9))) for sg in(-1,1)]
        for tb in(s1,s2):
            if 0<=t-tb<.30:
                for i in range(12):a=i*.52;q=(t-tb);P_box(r,W@T(.5,HY+.2+math.sin(a)*q*4,math.cos(a)*q*4)@RX(-a),.03,.03,.28,YEL,flags=UNLIT)
                for i in range(8):q=t-tb;P_box(r,W@T(.48+q*rnd(i),HY+.2+q*(1+2*rnd(i,1))-5*q*q,(rnd(i,2)-.5)*q*5)@RX(t*20+i),.03,.02,.05,'#24222b' if tb==s1 else RED)
        # assistant hands over the next one
        k=eio(pr(t,579.62,.36))*(1-eio(pr(t,580.24,.45)));ax=lerp(2.9,1.10,k);A=T(ax,0,.45)@RY(PI-.12);w=walk(t,2)[1] if 0<k<1 else {};w.pop('hands',None);oa=fig(r,A,'team',TEAL,'#ffffff',legs='#24222b',skin=2,hair='side',mood='neutral' if t<580.5 else 'worried',hands=((.42,1.05,-.05),(.42,1.05,.14)),**w)
        if 579.5<t<580.14:   # the next one travels in the assistant's hands into his
            ha=(oa['handL'][:3,3]+oa['handR'][:3,3])/2+np.array([-.05,.03,0]);hb=(o['handL'][:3,3]+o['handR'][:3,3])/2;q=ss(pr(t,579.96,.17));c_=ha*(1-q)+hb*q;Ra=np.eye(4);Ra[:3,:3]=W[:3,:3];s.hs(r,T(*c_)@Ra@RY((1-q)*1.35)@T(0,.01,0),0,RED)
        # TV camera person, filming openly
        cm=eo(pr(t,581.2,.4));C=T(-1.95-2.2*(1-cm),0,1.7)@RY(.72);oc=fig(r,C,'suit','#3a3f6b',YEL,legs='#24263f',skin=1,hair='long',hairc='#1d1a20',mood='happy',hands=((.30,1.42,-.06),(.26,1.30,.26)));V=C@T(.26,1.58,.16);P_rbox(r,V,.62,.30,.26,'#24222b',.04);P_cyl(r,V@T(.30,0,0)@RZ(-PI/2),.11,.2,'#4a4c5e');P_sphere(r,V@T(.1,.21,0),.05,RED if int(t*3)%2 else '#7a1f2b',flags=UNLIT)
        c=spline(t,[(579,(.7,1.45,3.3)),(579.6,(.55,1.4,3.0)),(580.6,(.35,1.45,3.4)),(581.4,(.2,1.6,5.0)),(583.4,(.1,1.55,5.3))]);g_=spline(t,[(579,(0,1.30,0)),(579.6,(0,1.25,0)),(580.6,(.15,1.2,0)),(581.4,(.2,1.28,0)),(583.4,(.2,1.25,0))]);r.cam(c,g_,44,roll=.03*(pr(t,s1,.05)-pr(t,s2,.05)))
    def over(s,t,g,r):
        g.name(t,579.2,581.0,'TOTO WOLFF','Mercedes team boss',90,780,TEAL)
        for tb,x,y in((579.52,1330,300),(580.5,640,260)):
            if tb<t<tb+.28:
                with g.at(x,y,back(pr(t,tb,.10)),8):g.star(0,0,110,190,11,YEL,ink=10,jag=.2);g.text('SNAP',0,26,84,RED,'bang','c')
        if t>581.72:
            k=eo5(pr(t,581.75,.35))
            with g.at(260,800+(1-k)*330):g.rect(0,0,1400,128,CREAM,1,6,7,sh=10);g.rect(0,0,230,128,RED,1,6,7);g.text('LIVE',115,88,76,'#ffffff',al='c');g.text('NOT EVEN HIDING IT',264,90,82,maxw=1100)

# ---------------------------------------------------------------- QATAR
trans(583.25,'slide',.3,dir='u')
@scene(583.25,589.3)
class Qatar:
    """he climbs back into the picture and sweeps two trophies off their plinths"""
    def __init__(s):s.a=sign('SPRINT',INK,'#d5dbe6',256,64);s.b=sign('GRAND PRIX',INK,YEL,256,64);s.q=sign('ROUND 23 · QATAR','#fff1c9','#8a1f4a',1024,128)
    def world(s,t,r):
        u=t-583.25;r.skyc('#7a1f8f','#ffb36b','#ffb36b');r.light(sun=(-.45,.55,.7),sunc=(1.08,.98,.98),shade=(.50,.38,.74),center=(0,1,0),radius=9,rim=.18,rimc=(.3,1,.9));r.fog('#ffb36b',170,.85)
        def dn(b):
            n=30
            for k in range(4):
                z=-24-k*20;P=[(-120+i*8,1.5+k*3.2+3.4*math.sin(i*.55+k*1.9)+1.6*math.sin(i*.23+k),z) for i in range(n+1)];v=[];f=[]
                for x,y,z_ in P:v+=[(x,y,z_),(x,-14,z_+6)]
                for i in range(n):p=i*2;f+=[(p,p+1,p+3),(p,p+3,p+2)]
                b.tris(v,f,['#f08a4a','#e06a55','#b84a72','#7a3a8a'][k],MATTE);b.tris(v,f,['#f08a4a','#e06a55','#b84a72','#7a3a8a'][k],MATTE,flip=True)
        r.draw(mesh('a3_dunes',dn),I4,flags=NOSHADOW)
        for i in range(28):P_sphere(r,T(-60+rnd(i)*120,24+rnd(i,2)*34,-100),.18+.2*rnd(i,3),'#ffffff',flags=UNLIT|NOSHADOW)
        # crescent
        r.draw(crescent(),T(-30,33,-98)@RZ(-.45)@S(8.5,8.5,4),'#fff6d6',flags=NOSHADOW|kit.MATTEI|NOINKI)
        # platform: a cliff-like kerb block; top at y=0, front face at z=2
        P_box(r,T(0,-3,-2.5),15,6,9,'#8a1f4a');P_box(r,T(0,-.10,-2.5),15.3,.22,9.3,'#ffcf8f')
        for i in range(17):r.draw(mesh('a3_dia',lambda b:b.cyl(1,.12,None,'A',0,4)),T(-7+i*.88,-1.2,2.06)@RX(PI/2)@S(.42,1,.42),['#12c6b4','#fff1c9'][i%2])
        P_screen(r,T(4.0,-2.25,2.05),6.0,.78,s.q,frame='#fff1c9')
        # Antonelli comes up over the edge between the two plinths, turns round and takes a trophy in each hand
        XC,ZP=.70,.75;gr1,gr2=587.72,588.44;tz=-.98 # x of the gap, z of the plinths
        A_=dict(ANTS);o=None
        def F3(z,y,x):return (x,y,z)
        if t>=584.15 and t<586.62:
            # body (z,y) and both feet and hands in world space, so nothing goes through the ledge
            by=keys(t,[(584.15,-1.97),(585.30,-1.95),(585.92,-.70),(586.20,-.40),(586.45,-.02),(586.62,0)]);bz=keys(t,[(584.15,2.62),(585.92,2.62),(586.20,2.46),(586.62,1.62)]);kick=.10*math.sin(t*11)*(1-pr(t,585.8,.15))
            k1,k2=eo(pr(t,584.25,.3)),eo(pr(t,584.75,.3))
            def foot(sg,ta,tb,zend):
                hx=XC+sg*.12;hang=(bz+.04+kick*sg*.5,by+.03+max(0,kick*sg),hx)
                if t<ta:return hang
                q=cl((t-ta)/(tb-ta));e=ss(q);z0,y0=2.64,-.62;return (lerp(z0,zend,e),lerp(y0,.0,ss(cl(q*1.55)))+.34*math.sin(PI*cl(q*.98+.02))*(1-.35*q),hx)
            fR,fL=foot(1,585.86,586.22,1.86),foot(-1,586.18,586.58,1.60)
            hy=.02 if t<585.9 else lerp(.02,by+.78,ss(pr(t,586.15,.3)));ho=2.04 if t<586.15 else lerp(2.04,bz-.20,ss(pr(t,586.15,.3)));hands=[(ho,lerp(by+1.15,hy,k),XC+sg*lerp(.25,.33,ss(pr(t,586.15,.3)))) for sg,k in((-1,k1),(1,k2))]
            W_=T(XC,by,bz)@RY(PI/2);inv=np.linalg.inv(W_);loc=lambda q:tuple((inv@np.array([q[2],q[1],q[0],1.]))[:3]);lean_=.42*math.sin(PI*cl((t-585.6)/.95));bk_=-.0
            o=fig(r,W_,**A_,hands=(loc(hands[0]),loc(hands[1])),feet=(loc(fL),loc(fR)),lean=(lean_,0,0),hr=(0,.25,0),knee=((.6,.7,-.35),(.6,.7,.35)) if t>585.86 else ((-1,.1,-.1),(-1,.1,.1)))
        elif t>=586.62:
            st=ss(pr(t,586.62,.55));z=lerp(1.62,ZP,st);tn=eio(pr(t,587.10,.38));w=walk(t,1.7)[1] if st<.97 else {};w.pop('hands',None);hop=abs(math.sin(t*6))*.10*eio(pr(t,588.95,.2))
            # right hand (camera left) to the sprint cup, left hand to the big one, then both up
            def reach(tg,yg):
                a=eio(pr(t,tg-.22,.20));u_=eio(pr(t,588.62,.30));lift=eio(pr(t,tg+.04,.28));x=lerp(lerp(.10,.10,a),.12,u_);y=lerp(lerp(.72,yg,a),yg+.10,lift);zz=lerp(.34,.56,a);return (x,lerp(y,1.72,u_),lerp(zz,.44,u_))
            hr_=reach(gr1,1.47);hl_=reach(gr2,1.62);o=fig(r,T(XC,hop,z)@RY(PI/2-tn*PI),**A_,hands=((hl_[0],hl_[1],-hl_[2]),hr_),hr=(-.45*pr(t,587.5,.15)*(1-pr(t,587.95,.2))+.45*pr(t,588.15,.15)*(1-pr(t,588.62,.2)),0,0),**w)
        # plinths and trophies: each cup hangs on the hand that took it, by its inner handle
        P1,P2=XC-.82,XC+.88
        for px,tx_,sc,hk,c,g0,sg in((P1,s.a,.95,'handR','#d5dbe6',gr1,-1),(P2,s.b,1.20,'handL',YEL,gr2,1)):
            P_rbox(r,T(px,.45,ZP),.70,.9,.70,'#fff1c9',.04);P_screen(r,T(px,.55,ZP+.37),.62,.17,tx_,frame='#8a1f4a',depth=.02)
            home=np.array([px,.90,ZP]);off=np.array([sg*.27*sc,-.60*sc,.0])
            if t<g0 or o is None:p_=home
            else:h=o[hk][:3,3];p_=h+off;e=ss(pr(t,g0,.10));p_=home*(1-e)+p_*e
            P_trophy(r,T(*p_)@S(sc),c)
        # the other two, watching
        rob(r,T(3.0,0,-.5)@RY(-PI/2-.35),'race');fig(r,T(3.95,0,-.35)@RY(-PI/2-.55),**VERS,hands=((.1,.72,-.34),(.18,1.42,.10)) if t>587.9 else ((.1,.72,-.34),(.1,.72,.34)),hr=(.1*math.sin(t*3),0,0))
        if t>588.5:
            for i in range(46):q=t-588.5-rnd(i,9)*.2;q>0 and P_box(r,T((rnd(i)-.5)*9,max(.03,4.6-q*2.6-rnd(i,2)*2+2.2*math.sin(min(q,1)*PI)*.3),(rnd(i,3)-.5)*3+1.2)@RX(t*7+i)@RY(i),.17,.015,.12,[TEAL,'#fff1c9',YEL,PINK][i%4])
        c=spline(t,[(583.1,(-5.0,1.6,10.5)),(584.6,(-1.6,-.3,7.4)),(585.8,(-1.4,1.0,6.6)),(587.2,(.0,1.55,5.9)),(589.4,(1.0,1.35,4.7))]);g_=spline(t,[(583.1,(1.8,.4,0)),(584.6,(.9,-.5,2)),(585.8,(.8,.35,1.4)),(587.2,(1.1,1.05,1.0)),(589.4,(.85,1.28,.7))]);r.cam(c,g_,46)
    def over(s,t,g,r):
        if 585.9<t<586.95:g.slab('NOPE. STILL HERE.',1330,165,84,TEAL,back(pr(t,585.94,.22))*(1-pr(t,586.8,.15)),4)
# ---------------------------------------------------------------- ABU DHABI
@scene(589.3,593.45)
class Gates23:
    """twenty-three gates go past; the twenty-fourth is gold"""
    COL=['#ffb52e','#ff7a1a','#ff5d8f','#c13fb0','#7c4dff','#3b2fd0']
    def __init__(s):s.f=sign('24 · ABU DHABI','#2a0f7a',YEL,1024,160);s.n=[tex(f'a3_g{i}',256,256,lambda g,i=i:(g.circle(128,128,118,CREAM,1,14),g.text(str(i+1),128,190,160 if i<9 else 140,INK,al='c'))) for i in range(23)]
    def world(s,t,r):
        u=t-589.3;Z=keys(t,[(589.2,0),(592.35,276),(593.6,299)],lambda x:x*.72+ss(x)*.28);k=pr(t,589.3,3.4)
        r.skyc(mixc('#ff9f1f','#2a0f7a',k),mixc('#ffe28a','#ff5db0',k));r.light(sun=(-.35,.75,-.55) if 0 else (-.4,.8,.45),shade=(.55,.42,.72),center=(Z,1,0),radius=14,rim=.4,rimc=(1,.85,.5));r.fog(mixc('#ffe28a','#ff5db0',k),120,.95);ground(r,mixc('#ffbf3a','#4a1a9a',k),-.05);road(r,Z,15,col=mixc('#767886','#3a2a7a',k),kerb='#ff7a1a',M=T(Z,0,0))
        def gate(b):
            for sg in(-1,1):b.box(1.0,8.4,1.4,T(0,4.2,sg*8.9),'A');b.box(1.2,.5,1.7,T(0,.25,sg*8.9),'B')
            b.box(1.0,1.5,19.2,T(0,8.9,0),'A');b.box(1.15,.25,19.4,T(0,8.15,0),'B')
        for i in range(23):
            x=14+i*11.5
            if -14<x-Z<140:c=s.COL[min(5,i*6//23)];r.draw(mesh('a3_gate',gate),T(x,0,0),c,CREAM);P_board(r,T(x-.62,8.9,0)@RY(-PI/2),2.8,2.8,s.n[i])
        xF=318;kf=1+.02*math.sin(t*6);r.draw(mesh('a3_gate',gate),T(xF,0,0)@S(1.6,1.75,1.45),YEL,'#ffffff');P_screen(r,T(xF-1.0,15.7,0)@RY(-PI/2),24,3.6,s.f,frame='#ffffff');P_box(r,T(xF+30,9,0),.5,26,60,'#fff4c0',flags=UNLIT)
        for (dx,z,tm,n,d) in((0,-.0,'FER',16,'PAT'),(-1.0+.9*math.sin(t*1.7),-3.7,'RBR',3,'VER'),(-1.7+.9*math.sin(t*1.4+2),3.7,'MER',12,'ANT')):car(r,T(Z+dx,.02,z),tm,n,dist=Z,driver=d,tyre='soft')
        for i in range(18):q=(t*4+i/18)%1;P_box(r,T(Z-3-q*7,.4+rnd(i)*.7,(rnd(i,2)-.5)*9),2.2*(1-q),.035,.035,['#ffffff',YEL,'#ff5db0'][i%3],flags=UNLIT|NOSHADOW)
        c=spline(t,[(589.1,(5.5,1.5,6.5)),(590.0,(-4,2.6,6.8)),(591.0,(-9.0,3.4,2.4)),(593.6,(-8.2,2.2,-1.2))]);r.cam((Z+c[0],c[1],c[2]),(Z+lerp(0,13,ss(pr(t,589.4,1.4))),lerp(1.2,5.0,ss(pr(t,589.8,2.6))),0),58,roll=.05*math.sin(t*1.3))
    def over(s,t,g,r):
        if t>593.2:g.fill('#fff4c0',pr(t,593.2,.25)*.6)
trans(593.45,'flash',.3,col='#fff4c0')
@scene(593.45,600.6)
class Scale:
    """the title fight on a pair of scales: 464 drives on, 464 drives on, a referee checks the needle with a magnifying glass, then 458 drops in"""
    H=9.0;L=7.6;DY=-5.6;TK=598.30
    def disc(s):return mesh('a3_lensd',lambda b:b.tris([(0,0,0)]+[(.47*math.cos(a),.47*math.sin(a),0) for a in np.linspace(0,2*PI,33)],[(0,i+1,i+2) for i in range(32)],'#ffffff',TEX,None,[(.5,.5)]+[(.5+.5*math.cos(a),.5-.5*math.sin(a)) for a in np.linspace(0,2*PI,33)]))
    def __init__(s):
        def bd(a,c,f):return tex('a3_sc'+a+c,512,192,lambda g:(g.rect(6,6,500,180,c,1,26,12),g.text(a,256,152,160,f,al='c')))
        s.p=bd('464',YEL,INK);s.v=bd('464','#1b2350','#ffffff');s.a=bd('458',TEAL,'#ffffff');s.z=tex('a3_scz',512,192,lambda g:(g.rect(6,6,500,180,'#5b5470',1,26,12),g.text('- - -',256,140,150,'#8b8fb0',al='c')))
        def dl(g):
            g.circle(256,256,248,CREAM,1,16)
            for i in range(-6,7):a=i*.20;q=175 if i%3 else 150;g.line(256+math.sin(a)*q,256-math.cos(a)*q,256+math.sin(a)*218,256-math.cos(a)*218,RED if i==0 else INK,16 if i==0 else 8)
            g.text('0',256,420,120,INK,al='c')
        s.dl=tex('a3_dial',512,512,dl)
    def ang(s,t):
        """+ = left pan down"""
        w=.012*math.sin(t*2.1);
        if t>593.80:w=.20*(1-math.exp(-(t-593.80)*7)*math.cos((t-593.80)*13))
        if t>594.48:q=t-594.48;w=.20*math.exp(-q*2.5)*math.cos(q*8.2)-.10*math.sin(q*8.2)*math.exp(-q*2.6)
        if t>596.72:q=t-596.72;w+=.035*math.sin(q*11)*math.exp(-q*2.6)
        if t>s.TK:q=t-s.TK;w+=.085*math.sin(q*7.5)*math.exp(-q*1.5)
        return w
    def world(s,t,r):
        H,L_,DY=s.H,s.L,s.DY
        def bg(g):
            g.grad('#2a0f7a','#ff7a5c',0,0,1920,640);g.circle(960,600,250,'#ffd36b');[g.rect(700,470+i*38,520,6+i*4,'#ff7a5c') for i in range(4)];[g.circle(rnd(i,1)*1920,rnd(i,2)*340,1.5+rnd(i,3)*3,'#ffffff',.9) for i in range(46)];g.rect(0,640,1920,440,'#5a2ab8')
            for i in range(26):x=i*78-20+rnd(i)*20;h=(60+rnd(i,2)*150)*(1.25-abs(x-960)/1500);g.rect(x,640-h,46+rnd(i,3)*30,h+4,['#4a1a9a','#3a1586','#5a2ab0'][i%3]);[g.rect(x+10+a*16,650-h+b*26,8,12,YEL if rnd(i,a*7+b)>.5 else '#ff5db0') for a in range(3) for b in range(int(h//26)) if rnd(i+a*3,b)>.4]
            [g.rect((i*271+t*24)%2100-90,664+i*15,170-i*6,7,['#ffd36b','#ff5db0'][i%2],.85,3) for i in range(12)]
        backdrop(r,bg);r.light(sun=(-.35,.6,.75),sunc=(1.08,1.0,.98),shade=(.50,.36,.80),center=(0,3,0),radius=15,rim=.7,rimc=(1,.75,.35));r.fog('#ff7a5c',900,.3);G='#ffc21a'
        r.draw(mesh('a3_scfl',lambda b:b.tris([(0,0,0)]+[(math.cos(a),0,-math.sin(a)) for a in np.linspace(0,2*PI,61)],[(0,i+1,i+2) for i in range(60)],'A',MATTE)),T(0,.0,0)@S(19,1,13),'#7a45d6',id=250);r.draw(mesh('a3_scfl'),T(0,.01,0)@S(17.6,1,11.6),'#8d5ae6',id=250)
        an=s.ang(t);jolt=.10*math.exp(-(t-s.TK)*7)*math.sin((t-s.TK)*50) if t>s.TK else 0
        r.draw(mesh('a3_scb2',lambda b:(b.lathe([(0,0),(2.4,0),(2.4,.35),(1.4,.6),(.55,1.3),(.36,2.0),(.30,8.2),(.55,8.6),(.55,9.3),(0,10.1)],24,'A',GLOSS),b.sphere(.42,T(0,10.2,0),'B',GLOSS))),T(0,.02,-2.0),G,RED)
        B=T(0,H,-2.0)@RZ(an);r.draw(mesh('a3_scbeam2',lambda b:(b.tube([(-7.6,0,0),(-4.2,.36,0),(0,.55,0),(4.2,.36,0),(7.6,0,0)],[.16,.26,.36,.26,.16],'A',GLOSS,seg=12),b.sphere(.3,T(-7.6,0,0),'A',GLOSS),b.sphere(.3,T(7.6,0,0),'A',GLOSS))),B,G);P_cyl(r,T(0,H,-1.5)@RX(PI/2),.5,.35,CREAM)
        # the dial and its needle
        D=T(0,3.95,-1.50);P_cyl(r,D@T(0,0,-.16)@RX(PI/2),1.36,.14,'#24104f');r.draw(s.disc(),D@S(2.62,2.62,1),tex=s.dl,flags=NOSHADOW|NOINKI);N=D@T(0,0,.06)@RZ(-an*4.2);P_box(r,N@T(0,.48,0),.075,1.06,.04,RED);P_cyl(r,N@RX(PI/2),.13,.08,INK)
        for sg,tm,n,d,t0,tx_,ts in((-1,'FER',16,'PAT',593.76,s.p,596.02),(1,'RBR',3,'VER',594.44,s.v,596.02)):
            e=xf(B,(sg*L_,0,0));sway=.055*math.sin(t*3.1+sg)*math.exp(-max(0,t-595.2)*.9)+.05*math.sin((t-s.TK)*6+sg)*math.exp(-max(0,t-s.TK)*1.4)*(t>s.TK)+.010*math.sin(t*2.3+sg);Q=T(e[0],e[1],e[2])@RZ(sway)
            # two bails, front and back: a car can drive on from the side without touching a rope
            for x in(-1.7,1.7):
                for z in(-2.0,2.0):r.tube([tuple(e),tuple(xf(Q,(x,DY+.18,z)))],.05,'#8a5a10')
            P_sphere(r,T(*e),.20,G);r.draw(mesh('a3_pan',lambda b:b.lathe([(0,-.45),(2.4,-.38),(3.5,.0),(3.6,.22),(3.45,.22),(3.3,.05),(0,.0)],30,'A',GLOSS)),Q@T(0,DY,0)@S(1.0,1,.68),G)
            q=pr(t,t0-.42,.42);fx=sg*15*(1-q);fy=(1-q)*1.0+math.sin(PI*q)*1.7;bn=abs(math.sin((t-t0)*11))*.20*math.exp(-(t-t0)*5) if t>t0 else 0
            if t>t0-.44:M=Q@T(fx,DY+.04+fy+bn,0)@(I4 if sg<0 else RY(PI));car(r,M,tm,n,dist=(1-q)*-15,driver=d,tyre='soft')
            if 0<t-t0<.5:
                for i in range(10):k=(t-t0)/.5;P_smoke(r,xf(Q,((i-4.5)*.7,DY+.2+k*.6,2.2+k*.8)),(.14+.35*k)*(1-k)+.01,'#ffe9c4',i)
            on=t>ts;k=1+.35*(1-pr(t,ts,.2)) if on else 1;P_screen(r,Q@T(0,DY-.52,2.52)@S(k),2.75,1.03,tx_ if on else s.z,frame='#24104f')
        # the third pad, empty until Kimi arrives
        hit=pr(t,s.TK,.3);sq=.16*math.sin(PI*hit)*(1-hit);st_=pr(t,599.55,.2)*(1-pr(t,600.35,.2));PY=1.25-sq+st_*(.20+.05*math.sin(t*34));P_rbox(r,T(0,PY/2,3.0)@S(1,PY/1.25,1),6.7,1.25,2.5,'#fff4df',.06);on=t>599.02;P_screen(r,T(0,PY*.5,4.27)@S(1+.3*(1-pr(t,599.02,.2)) if on else 1),2.75,1.03,s.a if on else s.z,frame='#24104f')
        if t>597.86:
            q=pr(t,597.86,s.TK-597.86);y=PY+.03+15*(1-q*q)
            if t>s.TK:e=t-s.TK;y+=abs(math.sin(e*8))*.42*math.exp(-e*4.2)
            car(r,T(0,y,3.0)@RZ(.06*math.sin((t-s.TK)*9)*math.exp(-(t-s.TK)*4) if t>s.TK else .05),'MER',12,driver='ANT',tyre='soft',dist=max(0,t-599.55)*22*(t<600.6))
            if st_>0:   # he guns it on the pad: six points is nothing
                for i in range(14):k=(t*2.6+i/14)%1;P_smoke(r,(-2.4-k*1.5,PY+.25+k*.5,3.0+(.75 if i%2 else -.75)*(1+k*.4)),(.10+.36*k)*(1-k*.8)*st_+.01,'#ffffff',i)
            if 0<t-s.TK<.6:
                for i in range(18):k=(t-s.TK)/.6;a=i*.35;P_smoke(r,(math.cos(a)*(3.4+k*2),PY+k*.5,3.0+math.sin(a)*(1.3+k*1.4)),(.2+.5*k)*(1-k)+.01,'#ffe9c4',i)
        # referee on a crate with a very large magnifying glass
        P_rbox(r,T(-1.75,.85+jolt*.3,-.15),1.25,1.7,1.1,'#c98a4a',.04);[P_box(r,T(-1.75,.35+i*.5,.41),1.15,.06,.02,'#8a5a2a') for i in range(3)]
        up_=eo(pr(t,596.10,.35))*(1-eio(pr(t,s.TK,.12)));lk=eio(pr(t,597.05,.2))*(1-pr(t,597.75,.2));jp=.45*math.sin(PI*pr(t,s.TK,.42));mv=.16*math.sin((t-596.4)*3.0)*(t>596.4)*(1-pr(t,597.0,.2))
        R_=T(-1.75,1.70+jp,-.15)@RY(-.12);o=fig(r,R_,'team','#ffffff','#24222b',legs='#24222b',hair='short',hairc='#3a2618',skin=3,mood='scream' if t>s.TK else 'worried' if up_>.5 else 'neutral',hands=((.12,.72,-.34) if t<s.TK else (.1,1.55,-.40),(lerp(.16,.50,up_),lerp(.80,1.36,up_)+mv*.5,lerp(.34,.30,up_))),lean=(.12*up_,0,0),hr=(-1.35*lk+.10*up_,.12*up_-.05,0))
        h=o['handR'][:3,3];GL=T(h[0]+.02,h[1]+.05,h[2]+.06)@RZ(lerp(-.2,-.75,up_));P_cyl(r,GL@T(0,-.12,0),.045,.62,'#7a1020');C_=GL@T(0,1.04,0)
        def lens(g):
            g.fill('#dff6ff');a=-s.ang(t)*4.2*9;X=256+math.sin(max(-1.3,min(1.3,a)))*300
            for i in range(-9,10):x=256+i*92;g.line(x,60,x,210 if i%3 else 260,RED if i==0 else INK,26 if i==0 else 13)
            g.poly([(X-26,512),(X+26,512),(X,120)],RED,ink=9);g.text('0.000',256,452,120,INK,al='c',ink=0)
            g.poly([(60,150),(150,60),(190,90),(90,200)],'#ffffff',.6)
        Lr=C_[:3,3];LM=T(*Lr);r.draw(mesh('a3_lensr',lambda b:b.torus(.50,.065,RX(PI/2),'A',GLOSS,30,10)),LM,G)
        r.draw(s.disc(),LM@T(0,0,.0),tex=texlive('a3_lens',512,512,lens),flags=NOSHADOW|NOINKI)
        c=spline(t,[(593.3,(-11.5,2.2,13.0)),(594.5,(-2.5,3.0,17.8)),(595.5,(0,3.4,17.4)),(596.25,(.1,3.4,16.7)),(596.75,(.9,3.9,6.9)),(597.7,(.5,3.9,6.2)),(598.2,(.1,3.4,16.8)),(599.2,(0,3.3,16.6)),(600.7,(0,3.2,15.9))]);g_=spline(t,[(593.3,(-6.5,3.9,-1)),(594.5,(-.6,4.1,-1)),(595.5,(0,3.95,-1)),(596.25,(0,3.95,-1)),(596.75,(-.55,3.55,-.9)),(597.7,(-.5,3.55,-.9)),(598.2,(0,3.95,-1)),(599.2,(0,3.9,-1)),(600.7,(0,3.85,-1))]);r.cam((c[0],c[1]+jolt,c[2]),g_,44)
    def over(s,t,g,r):
        if 595.45<t<596.55:g.slab('TIED',960,165,190,'#ffffff',stampk(t,595.52)*(1-pr(t,596.38,.15)) if t>595.52 else 0,-3)
        if 597.05<t<598.1:g.bubble('Still tied.',430,330,76,back(pr(t,597.08,.2))*(1-pr(t,597.95,.12)),(110,110))
        if t>599.0:g.slab('-6 POINTS',960,165,130,TEAL,stampk(t,599.04) if t>599.04 else 0,-3)
@scene(600.6,605.6)
class Strips:
    """three helmets, three strips, one weekend"""
    D=[('PAT','#e8252b','#8f1218','#1b1b20'),('VER','#2f5bff','#1b2350','#ffffff'),('ANT','#12c6b4','#0b6f6a','#ffffff')];Y=[(0,316),(316,632),(632,936)]
    def strip(s,t,r,k):
        key,c1,c2,_=s.D[k];u=t-600.6;r.begin();y0,y1=s.Y[k];cy=(y0+y1)/2-540+8
        def bg(g):
            g.fill(c1);[g.poly([(x-60,-10),(x+70,-10),(x-190,1090),(x-320,1090)],c2,.8) for x in [((i*260+(t*260*(1 if k%2 else -1)))%2600)-200 for i in range(10)]]
        backdrop(r,bg);r.light(sun=(-.5 if k!=1 else .5,.55,.7),shade=(.48,.38,.70),center=(0,0,0),radius=1.5,rim=.8,rimc=[(1,.75,.35),(.4,.9,1),(1,1,.8)][k]);r.fog(c1,900,0)
        sg=1 if k!=1 else -1;turn=[0,.34,-.30][k];e=eio(pr(t,604.1,.45));a=-PI/2+(turn*(1-e) if k else 0)+(.02*noise(t*2,k) if k else 0);bob=(.004*noise(t*9,k) if k else 0)
        x=sg*.27*(1-e)+lerp(sg*1.5,0,eo5(pr(t,[600.6,600.75,600.9][k],.35)));r.v[0]['spec']=.15;helmet(r,T(x,bob-.018,0)@RY(a),**HELM[key])
        z=lerp(1.28,1.17,pr(t,600.6,3.5))-.14*e-.10*eio(pr(t,604.56,.18))+.004*e*math.sin(t*70)*(t>604.56);r.cam((0,.0,z),(0,0,0),40,cx=0,cy=cy)
    def world(s,t,r):s.strip(t,r,0)
    def over(s,t,g,r):
        for k in(1,2):
            s.strip(t,r,k);b=r.render().copy();im=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=False);y0,y1=s.Y[k]
            with g.clip(g.path([(-10,y0-(24 if 1 else 0)),(1930,y0+24*(1 if 1 else -1)),(1930,1090),(-10,1090)])):g.c.drawImage(im,0,0)
            g.line(-20,y0-24,1940,y0+24,INK,34);g.line(-20,y0-24,1940,y0+24,CREAM,14)
        g.poly([(-20,912),(1940,960),(1940,1100),(-20,1100)],INK);g.line(-20,912,1940,960,CREAM,14)   # a calm dark band where the captions live
        e=ei(pr(t,603.90,.28))
        for t0,w,x,y,c in((600.68,'THREE DRIVERS.',525,200,YEL),(601.92,'THREE TEAMS.',1440,490,'#ffffff'),(603.08,'ONE WEEKEND.',520,792,YEL)):
            if t>t0 and e<1:g.slab(w,x+(-1 if x<960 else 1)*1100*e,y,104,c,stampk(t,t0),-3)
        if t>604.2:g.slab('TO DECIDE',330,485,82,'#ffffff',stampk(t,604.24),-3)
        if t>604.54:g.slab('EVERYTHING.',1600,492,72,YEL,stampk(t,604.58),-3)
for c_ in [(432.18,'ratchet',-4),(434.62,'ratchet',-6),(437.0,'creak',-8),(438.42,'click',2),(439.05,'engine_pass',-3),(444.7,'radio_on',0),(445.75,'radio_on',-4),(446.95,'bell',-8),(449.3,'engine_pass',-3),(452.0,'paper',-2),(453.82,'paper_rip',-6),(454.68,'thud',-8),(458.6,'clank',-12),(460.3,'clank',-12),(462.2,'camera',-6),(463.9,'thud',-8),(466.6,'engine_pass',-5),(467.75,'engine_rev',-3),(470.36,'thud',-6),(470.9,'bell',-4),
 (472.2,'zip',2),(473.6,'thunder',0),(473.9,'rain',-4),(475.2,'splash',0),(478.9,'splash',-8),(481.5,'splash',-4),(484.6,'splash',-8),(486.3,'balloon',-8),(488.0,'tick',-4),(489.54,'gong',-8),(492.32,'crack' if 0 else 'snap',0),(494.6,'thud',-6),(496.4,'slide_whistle',-10),
 (500.4,'crowd',-3),(502.45,'clink',-4),(503.42,'clink',-2),(505.2,'crowd',-1),(508.55,'powerdown',-8),(510.35,'drop',-2),(512.95,'click',0),(513.22,'boom',-2),(515.6,'wind',-8),(519.8,'coin',-8),(520.8,'stamp',-2),(521.62,'paper_rip',-6),(523.12,'cheer',-6),(526.8,'heartbeat',-4),(530.6,'heartbeat',0),(532.12,'clank',-4),(532.2,'sparks',-8),(534.5,'thud',2),(536.4,'engine_pass',-3),(539.0,'charge',-10),(540.12,'thud',0),(540.3,'cheer',-4),(543.2,'paper',-4),(544.8,'bonk',-4),(546.7,'clink',-6),
 (551.44,'slide_whistle',-8),(551.95,'gong',-10),(552.16,'zip',-6),(552.36,'clank',-6),(552.5,'clank',-6),(552.66,'ratchet',-6),(552.94,'boom',0),(553.12,'engine_rev',0),(555.1,'bell',-8),(557.05,'stamp' if 0 else 'spring',-4),(559.0,'balloon',-2),(562.24,'thunder',2),(564.55,'paper_rip',0),(565.6,'paper_rip',0),(566.4,'thunder',-2),(566.68,'clank',-6),(567.12,'boom',-8),(567.45,'champagne',-6),(570.3,'charge',-6),(572.86,'click',-2),(575.0,'tick',2),(575.16,'tick',2),(575.32,'chips',0),(576.55,'spring',-4),(577.75,'charge',-6),(579.52,'snap',3),(580.5,'snap',3),(584.3,'thud',-10),(587.72,'clink',-4),(588.44,'clink',-2),(589.4,'engine_pass',-4),(593.78,'clank',-2),(594.46,'clank',-2),(595.52,'gong',-4),(596.72,'tick',-4),(598.30,'thud',0),(599.04,'clink',-6),(599.6,'engine_rev',-8),(600.68,'thud',-4),(601.92,'thud',-4),(603.08,'boom',-2),(604.2,'beep',-6)]:cue(*c_)
