from film import *
import kit
# ============================================================ helpers
VER_=dict(outfit='race',c1='#1b2350',c2='#e0303a',legs='#1b2350',hair='short',hairc='#b98a4a',skin=3)
ANT_=dict(outfit='race',c1='#d3d9df',c2='#12c6b4',legs='#d3d9df',hair='puff',hairc='#3a2618',skin=0)
VAS2=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a',hair='side',hairc='#6b5a4a',skin=0)
CREW=dict(outfit='team',c1=RED,c2='#fff4df',legs='#3a3a4a')
FOLD=dict(hands=((.25,1.14,.13),(.27,1.05,-.13)),elbow=((-.1,-.7,-1),(-.1,-.7,1)))
def P_blossom(r,M,c='#ff9ecb'):
    r.draw(mesh('a2_blossom',lambda b:(b.tube([(0,0,0),(.1,.8,0),(-.05,1.6,.05)],[.2,.15,.1],'B'),b.tube([(0,1.2,0),(.6,2.0,.2)],[.1,.05],'B',seg=6),b.sphere(1.15,T(-.2,2.3,0)@S(1.1,.8,1),'A',0,12,8),b.sphere(.85,T(.95,2.35,.3)@S(1.1,.8,1),'A',0,10,7),b.sphere(.75,T(.15,3.05,-.2)@S(1.1,.85,1),'C',0,10,7))),M,c,'#6b3a4a',light(c,.35))
def P_lantern(r,M,c=RED):
    r.draw(mesh('a2_lantern',lambda b:(b.lathe([(0,-.5),(.2,-.5),(.22,-.44),(.42,-.25),(.48,0),(.42,.25),(.22,.44),(.2,.5),(0,.5)],16,['B','B','A','A','A','A','B','B']),b.cyl(.02,.5,T(0,.72,0),'B',0,6),b.cyl(.05,.35,T(0,-.66,0),'B',0,6))),M,c,'#ffc21a')
def _burstm(b):[b.tris([(0,0,0),(14*math.cos(a-.12),14*math.sin(a-.12),0),(14*math.cos(a+.12),14*math.sin(a+.12),0)],[(0,1,2)],'A',NOINK) for a in np.linspace(0,2*math.pi,15)[:-1]]
def P_drop(r,p,s=1.,c='#7fe0ff',up=1):
    r.draw(mesh('a2_drop',lambda b:b.lathe([(0,-.5),(.22,-.44),(.33,-.25),(.32,-.05),(.18,.22),(.06,.42),(0,.55)],14,'A',GLOSS)),T(*p)@S(s,s*up,s),c)
def _troph(b):
    b.box(.34,.12,.34,T(0,.06,0),'B',0,.02);b.lathe([(0,.12),(.12,.12),(.05,.18),(.035,.32),(.06,.38),(.17,.5),(.2,.72),(.215,.74),(.19,.74),(.15,.52),(0,.46)],24,'A',GLOSS)
    for s_ in(-1,1):b.tube([(s_*.17,.695,0),(s_*.27,.71,0),(s_*.325,.65,0),(s_*.30,.55,0),(s_*.22,.485,0),(s_*.12,.47,0)],.019,'A',GLOSS,seg=8)
def P_troph(r,M,col='#ffc21a',base='#24222b'):
    """same cup as the kit's, with both handles joined to it"""
    r.draw(mesh('a2_troph',_troph),M,col,base)
def rig(M,p):return tuple(xf(M,p))
def cylb(r,a,b,rad,col,**k):r.tube([a,b],rad,col,**k)
def confetti(r,t,t0,c=(0,0,0),n=60,sp=6.,h=7.,seed=0,cols=(RED,YEL,'#ffffff',TEAL),wide=0.):
    """wide = metres the starting points are spread along x, so nothing starts as a clump"""
    u=t-t0
    if u<0:return
    for i in range(n):
        a=rnd(i,seed)*6.283;v=sp*(.25+rnd(i,seed+1));x=c[0]+(rnd(i,seed+7)-.5)*wide+math.cos(a)*v*(1-math.exp(-u*1.6));z=c[2]+math.sin(a)*v*(1-math.exp(-u*1.6));vy=h*(.5+.5*rnd(i,seed+2));y=c[1]+(rnd(i,seed+8)-.5)*wide*.14+vy*(1-math.exp(-u*2.2))-1.15*u*(.7+.6*rnd(i,seed+3))
        if y>.03:P_box(r,T(x+math.sin(t*3+i)*.2,y,z)@RY(t*4+i)@RX(t*6+i*2),.2,.015,.12,cols[i%len(cols)],flags=NOSHADOW)
def back16():
    # engine maps the back patch mirrored, so the art is drawn mirrored
    def f(g):g.c.translate(256,0);g.c.scale(-1,1);g.text('PATTINSON',128,66,40,'#ffffff',al='c',maxw=128);g.text('16',128,200,140,'#ffffff',al='c')
    return tex('a2_back16',256,256,f,RED)
def folk(i):
    """varied bystander kwargs"""
    return dict(outfit=['suit','team','suit','team',None][i%5],c1=['#5a3fb0',BLUE,'#2f7d6a',ORANGE,PINK,TEAL,'#a5453a','#e8b020'][int(rnd(i,51)*8)],c2=['#ffffff',YEL,CREAM][i%3],legs=['#3a3a5a','#5a4a6a','#2f4a6a'][i%3],skin=int(rnd(i,52)*5),hair=['short','puff','bald','side','long'][int(rnd(i,53)*5)],hairc=['#3a2618','#a06a3a','#1d1a20','#cfcfd6','#7a3b1e'][int(rnd(i,54)*5)])
# ============================================================ 1. BETTING BOARD  241.1 - 249.1
trans(241.1,'dots',.5)
ROWS=[('MAKES IT OUT',['12/1','50/1','99/1','500/1']),('STALLS',['2/1','1/2','1/9','1/99']),('CRIES A LITTLE',['4/1','3/1','2/1','EVENS']),('SNAIL WINS',['90/1','9/1','2/1','1/4'])]
@scene(241.1,249.1)
class Bets:
    def board(s,t):
        def f(g):
            g.fill('#1a1730');g.rect(14,14,996,86,'#ffc21a',1,10);g.text('PIT EXIT: PLACE YOUR BETS',512,78,58,INK,al='c',maxw=950)
            for j,(lab,odds) in enumerate(ROWS):
                y=112+j*98;tt=[244.15,245.3,246.1,247.0];n=sum(t>q for q in tt)
                def cells(txt,x,m,c,flip=1.):
                    for i in range(m):
                        ch=txt[i] if i<len(txt) else ' ';g.rect(x+i*46,y,42,84,'#2d2850',1,6)
                        if ch!=' ':
                            with g.at(x+i*46+21,y+42,1,0,1,sy=max(.06,flip)):g.text(ch,0,27,76,c,'bar9','c')
                        g.rect(x+i*46,y+41,42,2,'#120f22',.8)
                cells(lab,20,14,'#ffffff');q=0
                for k,tk in enumerate(tt):
                    if t>tk+j*.07:q=k
                ts=tt[q]+j*.07;u=pr(t,ts,.34);fl=abs(math.cos(u*math.pi*3)) if u<1 else 1;o=odds[q] if u>.7 or t<tt[0] else '9731/428'[int(u*20)%6:][:4]
                if t>248.5 and j==0:o='PAID'
                cells(o.rjust(6),700,6,YEL if j else '#7dff9a',fl)
        return texlive('a2_bets',1024,512,f)
    def world(s,t,r):
        r.skyc('#ff7fb6','#fff0c9');r.light(sun=(-.45,.75,.6),shade=(.66,.46,.74),center=(0,0,-.5),radius=11);r.fog('#ffd9e6',220,.7);ground(r,'#8fd68a',-.12)
        P_box(r,T(0,-.05,0),90,.1,8.4,'#6a6488',id=250);P_box(r,T(0,.008,2.9),90,.012,.16,'#ffffff',flags=NOINKI|NOSHADOW,id=250);P_box(r,T(0,.008,-2.3),90,.012,.16,YEL,flags=NOINKI|NOSHADOW,id=250)
        for i in range(-5,6):P_box(r,T(i*3,.55,-3.6),2.96,1.1,.35,[RED,'#ffffff'][i%2])
        P_screen(r,T(0,6.15,-6.6),11.8,5.9,s.board(t),frame=RED,depth=.6);[P_box(r,T(x,1.6,-6.9),.5,3.8,.5,'#5a3f7a') for x in(-4.6,4.6)]
        for i in range(16):
            sx=1 if i%2 else -1;P_blossom(r,T(sx*(7.6+(i//2)*3.4),0,-7.5-rnd(i)*7)@RY(i)@S(1.5+rnd(i,3)*.7),['#ff8fc4','#ffb3d6'][i%3>0])
        win=t>248.5
        for i in range(13):
            x=-6.6+i*1.1;ex=1 if t>244.1 else .2;j=abs(math.sin(t*7+i*1.9))*ex;k=folk(i)
            m='grin' if win and i%3 else 'shock' if win else ['grin','scream','happy','worried'][(i+int(t*1.2+i*.37))%4] if t>244 else 'neutral'
            o=fig(r,T(x,.0+.10*j,-4.45-.35*(i%2))@RY(-math.pi/2+.1*math.sin(t*3+i)),mood=m,**k,hands=((.22,1.45+.35*j,-.32),(.2,1.02 if i%2 else 1.75+.2*j,.34)))
            for h in(('handL',) if i%2 else ('handL','handR')):
                p=o[h][:3,3]
                if not win:P_box(r,T(p[0],p[1]+.17,p[2]+.05)@RZ(.2*math.sin(t*9+i)),.24,.34,.012,['#ffffff',YEL,'#b7f0d8'][i%3])
        # slips into the air when he goes
        if win:confetti(r,t,248.5,(0,1.5,-4.2),46,7,7,3,('#ffffff',YEL,'#b7f0d8'))
        # the car
        go=max(0,t-248.42);x=-1.2+30*go*go*1.4+go*4;sh=math.sin(t*70)*.008 if go==0 else 0
        car(r,T(x,sh,0)@RZ(.05*min(1,go*6)),'FER',16,dist=x*1.0+(go*30),driver='PAT',tyre='soft')
        if go>0:
            for i in range(9):q=go*1.6-i*.05;0<q<1.4 and P_smoke(r,(-3.2-q*1.2+rnd(i)*1.6,.35+q*.9,(-.8 if i%2 else .8)),.45+q*.9,['#ffffff','#ffe3f0'][i%2],i)
        # snail with a flag
        k=pr(t,244.4,4.0);sx=lerp(-6.8,3.6,k**1.05)+.10*math.sin(t*6);sp=0 if go<.12 else (go-.12)*14*math.exp(-(go-.12)*1.5);S_=T(sx,0,2.15)@RY(sp)@S(1.55*(1+.05*math.sin(t*6)),1.55*(1-.05*math.sin(t*6)),1.55)
        r.draw(mesh('a2_snail',lambda b:(b.tube([(-.62,.03,0),(-.3,.07,0),(.2,.08,0),(.46,.12,0),(.56,.36,0),(.62,.46,0)],[.03,.11,.13,.12,.10,.09],'A'),b.lathe([(0,-.17),(.2,-.15),(.33,-.08),(.36,0),(.33,.08),(.2,.15),(0,.17)],20,'B',GLOSS,T(-.06,.46,0)@RX(math.pi/2)),b.torus(.235,.045,T(-.06,.46,.125)@RX(math.pi/2),'C',seg=20,rs=6),b.torus(.11,.04,T(-.03,.45,.175)@RX(math.pi/2),'C',seg=16,rs=6),b.torus(.235,.035,T(-.06,.46,-.10)@RX(math.pi/2),'C',seg=20,rs=6),[b.tube([(.62,.5,z*.5),(.7,.72,z)],.022,'A',seg=6) for z in(-.08,.08)],[(b.sphere(.055,T(.71,.76,z),'#ffffff',0,10,7),b.sphere(.028,T(.755,.77,z),INK,0,8,6)) for z in(-.08,.08)])),S_,'#ffe08a',PURPLE,'#ffd6f0')
        P_cyl(r,S_@T(-.10,.78,0),.016,.40,'#7a4a2b');P_board(r,S_@T(-.10-.27,1.02,0)@RY(.12*math.sin(t*8)),.52,.31,tex('a2_byeflag',256,160,lambda g:g.text('SLOW',128,112,90,'#ffffff',al='c',maxw=230),GREEN))
        c=spline(t,[(241.0,(1.55,1.25,1.0)),(242.7,(2.3,1.45,1.5)),(244.5,(2.6,1.9,10.2)),(246.8,(.6,1.25,8.8)),(248.4,(2.6,1.3,8.2)),(249.2,(3.4,1.6,8.8))]);tg=spline(t,[(241.0,(-1.2,1.02,0)),(242.7,(-1.0,1.15,-.1)),(244.5,(0,3.7,-3)),(246.8,(.2,2.6,-2)),(249.2,(1.6,2.4,-2))]);r.cam(c,tg,keys(t,[(241,34),(244.4,46),(249,46)]))
    def over(s,t,g,r):
        pass
cue(244.2,'ratchet',-5);cue(248.42,'screech',-4)
# ============================================================ 2. NECK TEST  249.1 - 259.0
def _ring_track(b):
    R=46
    for a,c,y,col in [(-70,-7.2,-.06,'#7ccf6a'),(7.2,60,-.06,'#8fd97a'),(-6,-1.6,0,ASPH),(-1.6,1.6,0,'#4f4e60'),(1.6,6,0,ASPH),(-7.2,-6,.04,None),(6,7.2,.04,None),(-5.9,-5.65,.012,'#ffffff'),(5.65,5.9,.012,'#ffffff')]:
        n=96;r0,r1=max(.5,R+a),R+c;v=[];f=[];cc=[]
        for i in range(n):q=2*math.pi*i/n;v+=[(r0*math.cos(q),y,-r0*math.sin(q)),(r1*math.cos(q),y,-r1*math.sin(q))]
        for i in range(n):
            p,q=2*i,2*((i+1)%n);f+=[(p,p+1,q+1),(p,q+1,q)];cc+=[col or (RED if i%2 else '#ffffff')]*2
        b.tris(v,f,cc,MATTE)
@scene(249.1,259.0)
class Neck:
    """a normal human's neck, five G, endless corner"""
    def world(s,t,r):
        u=t-249.1;om=.62;ph=u*om+.4;M=RY(ph)@T(46,0,0)@RY(math.pi/2);r.skyc('#25b8ff','#fff3d6');r.fog('#d6f3ff',260,.6);r.toon(inkdist=80)
        r.draw(mesh('a2_ring',_ring_track),I4,id=250)
        for i in range(30):q=i/30*6.283;P_blossom(r,RY(q)@T(57.5+3*rnd(i),0,0)@RY(i)@S(1.7+rnd(i,2)),['#ff8fc4','#ffc0de'][i%2])
        for i in range(12):q=i/12*6.283+.1;P_blossom(r,RY(q)@T(34-5*rnd(i),0,0)@RY(i)@S(1.4),'#ff9ecb')
        for i in range(24):q=i/24*6.283;P_box(r,RY(q)@T(54.6,.55,0),.3,1.1,7.2,[BLUE,'#ffffff'][i%2])
        k=keys(t,[(249.6,0),(251.8,.18),(252.4,.42),(253.6,.60),(255.0,.80),(255.3,1.0),(256.4,1.05),(259,1.05)]);pop_=t>256.95
        car(r,M@RX(-.06*k)@T(0,.04*k,0),'WIL',cols=('#ffb52e','#24222b','#ffffff'),dist=t*45,driver=None,steer=.16)
        w=math.sin(t*23)*.04*k;L_=k*3.0;base=(.02,.86,0);sk='#ffd38a'
        if not pop_:
            hx=(.02+w*.5,1.06+.22*math.sin(k*2.4)+w,.02+L_);pts=[base,(.02,1.0,L_*.12+.01),(.02,.98+.10*k+w,L_*.4+.01),(.02,1.0+.05*k-w,L_*.72+.01),(hx[0],hx[1]-.02,L_-.04+.04)]
            r.tube(pts,[.09,.085-.02*k,.075-.035*k,.07-.03*k,.075],sk,M);H=M@T(*hx)@RX(.5*k)@S(1.12)
        else:
            v=t-256.95;yy=1.1+4.2*v-4.9*v*v;b=0
            hx=(.02+1.6*min(v,1.),max(.3,1.1+3.6*v-5.2*v*v) if v<.86 else .30+abs(math.sin((v-.86)*5.2))*.95,3.1-.6*min(v,1));H=M@T(*hx)@RZ(-v*7)@S(1.12)
            n=24;amp=math.exp(-v*2.0);LL=1.0+.5*math.sin(v*22)*amp;pts=[(.02+.10*math.cos(i*1.05),.86+LL*(i/n)*.55,.10*math.sin(i*1.05)+.25*math.sin(v*18)*amp*(i/n)) for i in range(n+1)];r.tube(pts,.026,'#8a90a8',M)
        r.draw(mesh('head',kit._head),H,sk);r.draw(mesh('face',kit._face),H,tex=facetex('worried' if k<.35 else 'scream' if not pop_ else 'dead',INK),flags=NOINKI|NOSHADOW)
        r.draw(mesh('a2_target',lambda b:[b.tris([(0,0,0)]+[(.072*math.cos(a+q*math.pi/2),.072*math.sin(a+q*math.pi/2),0) for a in np.linspace(0,math.pi/2,6)],[(0,i,i+1) for i in range(1,6)],[INK,YEL][q%2],NOINK) for q in range(4)]),H@T(-.02,.10,.137)@RX(-.25),flags=NOSHADOW)
        for i in range(9):
            q=(t*1.4+i/9)%1;p=xf(M,(-1.9-q*3.5,.25+q*.8,(.95 if i%2 else -.95)));k>.3 and P_smoke(r,p,.25+q*.6,'#ffffff',i)
        c=spline(t,[(249.0,(5.6,1.5,-2.8)),(251.5,(4.4,1.7,-.2)),(254.0,(5.0,1.5,2.0)),(256.0,(5.6,1.35,2.3)),(259,(5.2,1.35,1.9))]);tg=spline(t,[(249.0,(0,.9,0)),(251.5,(0,1.0,.3)),(254.0,(0,1.1,1.0)),(259,(0,1.15,1.35))]);r.light(sun=tuple((M@np.array([.45,.8,-.35,0]))[:3]),shade=(.60,.50,.80),center=xf(M,(0,0,1)),radius=9);r.cam(xf(M,c),xf(M,tg),42,roll=-.07*k)
    def over(s,t,g,r):
        G5=keys(t,[(249.8,0),(251.8,1.2),(252.6,2.6),(253.6,3.6),(255.0,4.3),(255.3,5.0),(259,5)]);k=eo5(pr(t,249.9,.4));a=lerp(-210,30,G5/5.);X,Y=1610,330;j=math.sin(t*60)*4*(G5>4.9)
        with g.at(X+j,Y,k):
            g.circle(8,12,222,INK);g.circle(0,0,220,CREAM,1,10)
            for i in range(6):q=math.radians(-210+i*48);g.line(168*math.cos(q),168*math.sin(q),200*math.cos(q),200*math.sin(q),RED if i>3 else INK,12);g.text(str(i),134*math.cos(q),134*math.sin(q)+17,50,RED if i>3 else INK,al='c')
            q=math.radians(a);g.line(0,0,150*math.cos(q),150*math.sin(q),RED,16);g.circle(0,0,24,INK);g.text(f'{G5:.1f} G',0,140,66,RED if G5>4 else INK,al='c')
        g.name(t,250.0,254.0,'NORMAL HUMAN','test subject #1',90,790,ORANGE)
        if 255.06<t<256.6:g.slab('5 G',470,300,250,RED,stampk(t,255.06),-8)
        if 256.95<t<257.5:g.star(620,430,90,230,11,YEL,t*2,9,1,.2);g.text('POP!',620,462,110,RED,'bang','c')
        if 258.3<t<259.1:g.bubble('True.',560,190,76,back(pr(t,258.3,.2)),(-420,-150),YEL)
cue(252.0,'creak',-3);cue(256.95,'spring',0)
# ============================================================ 3. CAVE  259.0 - 267.1
def _cave(b):
    n=40
    def surf(y0,sg,seed):
        g=[]
        for j in range(9):
            R=[0.01,2,4,6,8.5,11,13.5,15.5,17][j];row=[]
            for i in range(n):a=2*math.pi*i/n;row.append((R*math.cos(a),y0+sg*((rnd(i+j*50,seed)-.5)*.35*(j>1)-max(0,j-4)**1.75*.42),-R*math.sin(a)))
            g.append(row)
        v=np.array(g).reshape(-1,3);f=[];c=[]
        for j in range(8):
            for i in range(n):
                p,q=j*n+i,j*n+(i+1)%n;f+=[(p,p+n,q+n),(p,q+n,q)];c+=['A' if (i+j)%3 else 'B']*2
        b.tris(v,f,c,0,flip=sg>0)
    surf(0,-1,1);surf(6,1,2)
    for i in range(54):
        a=rnd(i,5)*6.283;R=2.6+rnd(i,6)*8;h=.7+rnd(i,7)*2.0;w=.16+rnd(i,8)*.32
        if math.sin(a)*R<-1.0 and abs(math.cos(a)*R)<3.4 and R<7:pass
        if -math.sin(a)*R>1.2 and abs(math.cos(a))*R<4.6:continue
        b.cyl(w,h,T(R*math.cos(a),6-h/2+.1,-R*math.sin(a))@RX(math.pi),'C',0,8,0)
        if i%2:b.cyl(w*1.3,h*.8,T(R*math.cos(a+1),h*.4-.1,-R*math.sin(a+1)),'C',0,8,0) if not(-math.sin(a+1)*R>1.2 and abs(math.cos(a+1))*R<4.6) else None
@scene(259.0,267.1)
class Cave:
    def world(s,t,r):
        r.skyc('#ff4f8f','#ffd36b','#ff9a5a',pow=.7);r.light(sun=(.55,.45,.75),sunc=(1.12,1.0,1.02),shade=(.50,.40,.95),rim=.30,rimc=(.25,.95,1),center=(0,3.5,0),radius=8);r.fog('#ff7a9a',30,.6);r.draw(mesh('a2_cave',_cave),I4,'#a85cf0','#bb74ff','#5b3fd8',id=250)
        r.draw(mesh('a2_pool',lambda b:(b.cyl(2.2,.04,T(0,.0,0),'A',EMIS,30),b.torus(2.3,.24,T(0,-.10,0),'B',0,24,7))),T(.6,.34,-1.2),'#12a8c8','#7a55e8')
        r.draw(mesh('a2_mouth',lambda b:[b.tris([(0,0,k*.05)]+[(R*(1+.28*rnd(i%15,k+3))*math.cos(i*2*math.pi/15),R*(1+.28*rnd(i%15,k+3))*math.sin(i*2*math.pi/15),k*.05) for i in range(16)],[(0,i,i+1) for i in range(1,16)],c_,NOINK) for k,(R,c_) in enumerate(((2.35,'A'),(1.75,'B'),(1.1,'C')))]),T(0,3.95,-7),'#ff4f9a','#ff8a3c','#ffc64a',flags=NOSHADOW|UNLIT|NOINKI)
        fall=max(0,t-266.62);sw=.05*math.sin(t*1.5);A=T(0,5.95,0)@RZ(sw)@T(0,-5.95,0);M=A@T(0,5.30-14*fall*fall,0)@RZ(math.pi)@RY(-math.pi/2)
        look_=eio(pr(t,265.95,.7));rob(r,M,**FOLD,feet=((0,0,-.06),(0,0,.06)),hr=(.0-.55*look_*0,-.22*look_,.0))
        a=xf(M,(0,.12,-.05));P_cyl(r,A@T(0,5.33,0),.035,.75,YEL);r.draw(mesh('a2_ropeknot',lambda b:[b.torus(.135,.03,T(0,y,0),'A',seg=16,rs=6) for y in(-.05,0.02,.09)]),A@T(0,5.13-14*fall*fall,0)@S(1,1,1.25),YEL)
        # shelves of cosy cave life, true-side-up so the first look feels wrong
        for x,z,c in((-3.3,-1.6,ORANGE),(3.4,-2.0,PINK)):P_cyl(r,T(x,0,z),.16,1.5,'#4a35a0');r.draw(mesh('a2_lamp2',lambda b:b.sphere(.34,None,'A',EMIS,14,9)),T(x,1.75,z),c)
        P_cyl(r,T(1.5,0,1.0),.42,.75,'#c98a5e');P_cup(r,T(1.5,.76,1.0)@S(2.6),'#ffffff')
        for i in range(10):
            q=(t*.55+rnd(i,4))%1;x=-3.4+i*.78;z=-1.2+rnd(i,2)*1.2
            if abs(x)<.8:continue
            y=5.7-5.5*q*q;P_drop(r,(x,y,z),.26,'#7fe9ff')
        ro=lerp(math.pi,0,eio(pr(t,260.95,1.55)));cam=spline(t,[(258.8,(.35,4.3,3.0)),(260.8,(.2,4.25,3.5)),(262.6,(-.4,3.7,5.0)),(265.0,(.1,3.75,3.9)),(267.2,(.15,3.75,2.9))]);tg=spline(t,[(258.8,(0,4.15,0)),(260.8,(0,4.1,0)),(262.6,(0,3.75,0)),(265.0,(0,3.95,0)),(267.2,(0,3.75,0))]);r.cam(cam,tg,42,roll=ro)
    def over(s,t,g,r):
        if t>262.75:
            h=r.project((0,3.55,.2))
            for i in range(6):
                t0=262.8+i*.24;q=pr(t,t0,1.9)*(t<264.72)
                if 0<q<1:
                    sg=1 if i%2 else -1;x=h[0]+sg*(110+q*(330+60*rnd(i)));y=h[1]+(60 if sg<0 else -70)-q*(360 if sg<0 else 270)+math.sin(q*9+i)*34;z=back(min(1,q*6))*(1-ei(cl(q*4-3)))*(1-pr(t,264.56,.16))
                    with g.at(x,y,z*1.25+1e-3,math.sin(q*7+i)*14):
                        c=[YEL,'#ffffff','#7fe9ff',PINK][i%4]
                        for w_,cc in((30,INK),(12,c)):
                            if i%3:g.line(26,30,26,-74,cc,w_);g.line(26,-74,64,-44,cc,w_)
                            else:g.line(26,30,26,-74,cc,w_);g.line(96,20,96,-84,cc,w_);g.line(26,-74,96,-84,cc,w_+6)
                        for x0 in((4,) if i%3 else (4,74)):g.circle(x0,32-(10 if x0>9 else 0),26,c,1,10)
        if 263.2<t<264.72:
            hp=r.project((.02,3.62,.2));bx,by=1420,800;g.bubble('mmm-hmmmm',bx,by,58,back(pr(t,263.2,.2))*(1-pr(t,264.58,.12)),(hp[0]+118-bx,hp[1]+52-by+46))
        if t>264.78:
            z=lambda q:min(1.35,stampk(t,q));g.slab('ZERO',440,420,210,'#ffffff',z(264.78),-6);g.slab('NECK',1470,330,190,YEL,z(265.08),5);g.slab('PAIN',1500,540,190,YEL,z(265.28),5)
cue(261.0,'wind',-7);cue(266.62,'snap',-3);cue(267.0,'thud',-3);cue(264.8,'boom',-4)

# ============================================================ 4. RESULTS AS HOARDINGS  267.1 - 277.7
PW,PH=9.6,4.6
def shard(i,j,nx=8,ny=4):
    def f(b):
        x0,x1=-.5+i/nx,-.5+(i+1)/nx;y0,y1=.5-j/ny,.5-(j+1)/ny;jx=lambda a,c:0 if a in(0,nx) else (rnd(a*9+c,61)-.5)*.6/nx;jy=lambda a,c:0 if c in(0,ny) else (rnd(a*9+c,62)-.5)*.6/ny
        P=[(-.5+a/nx+jx(a,c),.5-c/ny+jy(a,c)) for a,c in((i,j+1),(i+1,j+1),(i+1,j),(i,j))];cx=-.5+(i+.5)/nx;cy=.5-(j+.5)/ny
        v=[((x-cx)*PW,(y-cy)*PH,.05) for x,y in P];w=[(a,c,-.05) for a,c,_ in v];uv=[(x+.5,.5-y) for x,y in P];b.tris(v,[(0,1,2),(0,2,3)],'#ffffff',TEX,None,uv);b.tris(w,[(0,2,1),(0,3,2)],'#c98a5e');b.tris(v+w,[(q,q+4,(q+1)%4+4) for q in range(4)]+[(q,(q+1)%4+4,(q+1)%4) for q in range(4)],'#c98a5e')
    return f
def shardc(i,j,nx=8,ny=4):return (-.5+(i+.5)/nx)*PW,(.5-(j+.5)/ny)*PH
def hoard(r,M,tx,u,hole=(0,-1.3)):
    """hoarding, centre origin, faces +z. u = seconds since the car burst through (<0 = intact)"""
    for i in range(8):
        for j in range(4):
            x,y=shardc(i,j);m=mesh(f'a2_sh{i}_{j}',shard(i,j));N=M@T(x,y,0)
            if u>0:
                d=math.hypot((x-hole[0])*.8,y-hole[1]);dl=max(0,u-d*.03);sp=max(.25,1.5-d*.28)
                if d<3.9 or j==3:N=M@T(x+(x-hole[0])*dl*1.3*sp,max(y+dl*(2.6+2*rnd(i,j))*sp-4.4*dl*dl,-PH/2-.9),dl*(5+4*rnd(i+j*8,3))*sp)@RX(dl*(rnd(i,j+3)-.3)*9)@RY(dl*(rnd(i,j+5)-.5)*8)
            r.draw(m,N,tex=tx,id=231 if u<=0 else None)
PAINTER=dict(outfit='team',c1='#ffffff',c2=ORANGE,legs='#ffffff',hair='bald',skin=0)
def slowx(t,hit,v0=46,v1=7,slow=.62):
    u=t-hit
    return v0*u if u<0 else v1*u+(0 if u<slow else 34*(u-slow)**1.6)
@scene(267.1,271.75)
class Boards:
    """same painter, two results, both destroyed"""
    P4=[(350,336),(350,72),(480,72),(530,140),(480,206),(350,214)];Q4=[(800,250),(600,250),(728,72),(728,336)]
    def tip(s,k):
        """where the wet end of the stroke is, in texture pixels"""
        L_=s.P4 if k<.5 else s.Q4;q=cl(k*2 if k<.5 else k*2-1);d=[math.dist(a,b) for a,b in zip(L_,L_[1:])];w=q*sum(d)
        for a,b,l in zip(L_,L_[1:],d):
            if w<=l:return (lerp(a[0],b[0],w/l),lerp(a[1],b[1],w/l))
            w-=l
        return L_[-1]
    def art(s,n,k,sub,bg,fg):
        def f(g):
            g.fill(bg);[g.rect(0,60+i*170,1024,60,light(bg,.18)) for i in range(3)];P,Q=s.P4,s.Q4
            for a,b,q in((INK,86,14),(fg,64,0)):g.stroke(P,a,b,cl(k*2),smooth=False);g.stroke(Q,a,b,cl(k*2-1),smooth=False)
            g.rect(0,416,1024,96,INK);g.text(sub,512,489,72,'#ffffff','black','c')
        return texlive('a2_hb'+str(n),1024,512,f)
    def world(s,t,r):
        A=t<269.55;hit=268.52 if A else 270.88;n=0 if A else 1;r.skyc('#ff7fb6' if A else '#3fb4ff','#fff0c9');r.light(sun=(.55,.7,.5 if A else -.5),shade=(.64,.48,.76),center=(1.5,0,0),radius=11);r.fog('#ffe3ea',230,.7);ground(r,'#8fd97a')
        for z0,z1,c in((-6,6,ASPH),):P_box(r,T(0,-.05,0),160,.1,12,c,id=250)
        for i in range(-14,14):P_box(r,T(i*2.4,.03,6.5),2.38,.1,1.0,[RED,'#ffffff'][i%2],id=250);P_box(r,T(i*2.4,.03,-6.5),2.38,.1,1.0,[RED,'#ffffff'][i%2],id=250)
        for i in range(12):P_blossom(r,T(-30+i*5+rnd(i)*2,0,(-12-rnd(i,3)*6)*(1 if i%2 else -1))@RY(i)@S(1.7+rnd(i,2)),['#ff8fc4','#ffc0de'][i%2])
        k=pr(t,267.25,.95) if A else pr(t,269.6,.85);tx=s.art(n,k,'QUALIFYING' if A else 'SPRINT',YEL if A else TEAL,RED if A else '#ffffff');u=t-hit;sh=math.sin(t*55)*.05*pr(t,hit-.35,.3)*(u<0)
        B=T(0,3.0,sh)@RY(math.pi/2);hoard(r,B,tx,u);[P_box(r,T(-.35,1.6 if abs(z)>4 else 0,z),.22,3.2,.22,'#7a4a2b') for z in(-4.4,4.4)]
        # painter
        zz=-3.9;q=s.tip(k);wet=np.array([.20,3.0+(.5-q[1]/512)*PH,-(q[0]/1024-.5)*PW]);dn=eio(pr(t,(268.2 if A else 270.45),.24));hot=RED if A else '#ffffff'
        fx=2.35;o=fig(r,T(fx,0,zz)@RY(math.pi*(.86-.41*dn) if u<0 else -.55),mood='happy' if u<-.15 else 'shock' if (A or u<.5) else 'dead',**PAINTER,hands=((.34,1.02,-.10),(.40,1.34,.10)) if u<0 else ((.1,.72,-.34),(.3,1.25,.25)),hr=(0,.30*(1-dn),0))
        # telescopic roller: both hands on the pole, the roller rides the end of the stroke
        hr_,hl=o['handR'][:3,3],o['handL'][:3,3];rest=hr_+np.array([.02,1.55,-.05]);end=wet+(rest-wet)*dn;d=end-hr_;d/=np.linalg.norm(d);r.tube([hr_-d*(.50 if u<0 else .25),end+np.array([.10*(1-dn),0,0])],.024,'#7a4a2b');P_cyl(r,T(*end)@RX(math.pi/2)@T(0,-.26,0),.10,.52,hot)
        P_cyl(r,T(2.9,0,zz-.85),.2,.36,'#c9ccd8');P_cyl(r,T(2.9,.33,zz-.85),.175,.04,RED if A else '#ffffff')
        x=-3.2+slowx(t,hit);car(r,T(x,.05*max(0,math.sin(min(u,.8)*6)) if u>0 else 0,0)@RY(.03*math.sin(u*8) if u>0 else 0),'FER',16,dist=x*2,tyre='soft')
        if u>0:
            for i in range(10):q=u*1.3;P_smoke(r,(-.6+rnd(i)*2-q,.3+rnd(i,3)*1.6+q*.8,-3+rnd(i,2)*6),(.3+q*1.0)*max(0,1-q*.75),'#fff4df',i) if q<1.3 else None
        if A:r.cam(spline(t,[(267,(9.6,1.5,1.4)),(268.5,(8.0,1.15,2.7)),(269.6,(7.6,1.0,3.6))]),spline(t,[(267,(0,3.1,-.4)),(268.5,(0,2.4,-.2)),(269.6,(2.4,1.3,0))]),46,roll=.05)
        else:r.cam(spline(t,[(269.5,(6.4,.55,-1.6+4.2)),(270.9,(8.2,.6,3.0)),(271.8,(7.4,.8,3.5))]),spline(t,[(269.5,(0,3.2,-.9)),(270.9,(0,2.5,-.3)),(271.8,(2.2,1.6,0))]),50,roll=-.09)
    def over(s,t,g,r):
        for h in(268.52,270.88):
            if h<=t<h+.14:g.speed(960,560,t,44,'#ffffff',.9,330)
def pod_flags(r,t):
    for i in range(7):P_cyl(r,T(-9+i*3,0,-4.6),.06,7.5,'#ffffff');P_board(r,T(-9+i*3+.85,6.7,-4.6)@RY(.18*math.sin(t*4+i)),1.6,1.0,sign(' ',INK,[RED,YEL,TEAL,'#ffffff',PURPLE,ORANGE,BLUE][i],64,64))
@scene(271.75,277.7)
class Podium3:
    """he drags the whole Ferrari onto the podium"""
    def world(s,t,r):
        r.skyc('#ffcf3a','#fff3c4');r.light(sun=(-.45,.75,.65),shade=(.70,.46,.66),center=(0,1,0),radius=9);r.fog('#fff0c0',200,.6);P_box(r,T(0,-.05,0),60,.1,40,'#ff8fc0',id=250)
        hit=273.22;u=t-hit;im=math.exp(-max(u,0)*4)*math.sin(max(u,0)*26)*.05 if u>0 else 0
        P_box(r,T(0,2.0+im,-3.0),13.5,4.0,.3,RED);P_box(r,T(0,4.05+im,-3.0),13.7,.2,.4,'#ffffff');P_screen(r,T(1.65,5.12,-2.9),5.4,.99,tex('a2_pod',1024,192,lambda g:g.text('SUZUKA  PODIUM',512,140,112,'#ffffff',al='c',maxw=960),'#1b2350'),frame='#ffffff')
        pod_flags(r,t)
        for i in range(10):P_blossom(r,T(-20+i*4.5,0,-10-rnd(i)*4)@RY(i)@S(2.2))
        for x,w,h,c,n in((-2.7,2.7,.8,'#e08a4a','3'),(0.35,2.2,1.55,YEL,'1'),(2.95,2.2,1.15,'#d5dbe6','2')):P_rbox(r,T(x,h/2,0),w,h,2.1,c,.05);P_board(r,T(x,h*.5,1.065),h*.85,h*.85,tex('a2_pn'+n,256,256,lambda g,n=n:g.text(n,128,210,230,INK,al='c')))
        for x,h,kw,nm in((.35,1.55,VER_,'v'),(2.95,1.15,ANT_,'a')):
            jp=max(0,math.sin(pr(t,hit,.55)*math.pi))*.34;st=t>272.35;fl=t>hit-.6
            fig(r,T(x,h+jp,0)@RY(-math.pi/2-(.55 if t>hit+.2 else 0)),mood='shock' if fl and t<275.2 else 'worried' if fl else 'grin',**kw,hr=(-.25 if fl else 0,.28*(1-pr(t,hit-.05,.15)) if st else 0,0),hands=((.1,1.55,-.45),(.1,1.55,.45)) if jp>.02 else ((.06,.72,-.34),(.28,1.02,.2)))
        # the Ferrari comes over the wall, facing us
        f=pr(t,272.55,hit-272.55);y=lerp(6.2,.82,f)+13.6*f*(1-f);z=lerp(-13,.15,f)
        if u>0:bn=abs(math.sin(u*7.5))*.42*math.exp(-u*3.4);tt=.09*math.sin(u*3.1)*math.exp(-u*.55)+.02;M=T(-2.7,.82+bn,.15)@RY(-math.pi/2)@RZ(tt)
        else:M=T(-2.7,y,z)@RY(-math.pi/2)@RZ(lerp(.30,-.34,ss(f)))
        if t>272.5:car(r,M,'FER',16,dist=t*30 if u<0 else hit*30+u*6*math.exp(-u),tyre='soft')
        if u>0:
            for i in range(12):q=u*1.5;a=i*.52;q<1.4 and P_smoke(r,(-2.7+math.cos(a)*(1.5+q*1.6),.15+q*.4,.3+math.sin(a)*(1.4+q*1.2)),(.5+q*.5)*max(0,1-q*.7),'#ffffff',i)
            confetti(r,t,hit,(0,3.4,-3.5),80,5,6.5,5,wide=13)
        # official pops a very small trophy on the nose
        if t>274.0:
            d,w=walk(min(t-274.0,1.15),2.6);fig(r,T(-7.6+d+.0,0,3.6)@RY(0 if t<275.1 else .35),mood='neutral',**dict(CREW,c1='#3b4a8a',legs='#2a3564'),**(w if t<275.15 else dict(hands=((.1,.72,-.34),(.55,1.05,-.05)))))
            k=pop(t,275.2,.3);k>0 and P_troph(r,M@T(2.35,.52,0)@S(.55*k),'#e08a4a')
        r.cam(spline(t,[(271.6,(2.6,1.0,7.4)),(273.1,(1.0,1.0,7.2)),(274.6,(-1.2,1.35,7.6)),(276.2,(.6,1.5,8.2)),(277.8,(1.0,1.6,8.4))]),spline(t,[(271.6,(0,2.2,0)),(273.1,(-.9,1.9,0)),(274.6,(-1.6,1.55,0)),(276.2,(.3,2.0,0)),(277.8,(.4,2.0,0))]),44,roll=im*.4)
    def over(s,t,g,r):
        g.standings(t,275.55,277.9,4,top=10,y=100,w=340,x=1530)
        if t>276.22:g.slab('+20',370,270,230,YEL,min(1.5,stampk(t,276.22)),-7);g.slab('POINTS ON DEBUT',452,425,54,'#ffffff',min(1.4,stampk(t,276.86)),-4)
trans(271.75,'flash',.24)
for c_ in [(268.52,'cardboard',2),(270.88,'cardboard',2),(273.22,'thud',2)]:cue(*c_)
# ============================================================ 5. COOL-DOWN ROOM  277.7 - 291.1
def graph(g,w,h,sd,t,k):
    """tyre wear chart in a w x h box from 0,0"""
    g.line(20,h-20,w-10,h-20,INK,6);g.line(20,h-20,20,10,INK,6)
    for i,c in enumerate((RED,'#e0a800','#9aa0b0')):
        P=[(20+q*(w-40),h-24-(h-50)*(.10+.75*(q**(1.3+i*.7))*(1-.18*i)+.03*math.sin(q*30+sd+i))) for q in np.linspace(0,1,14)];g.stroke(P,c,9,cl(k*1.5-i*.2),smooth=False)
@scene(277.7,291.1)
class CoolDown:
    def __init__(s):s.sgn=tex('a2_cdr',512,284,lambda g:(g.text('COOL-DOWN',256,122,86,'#ffffff',al='c',maxw=470),g.text('ROOM',256,236,110,YEL,al='c',maxw=470)),'#1b2350')
    def world(s,t,r):
        s.tl=eio(pr(t,287.0,1.5))*(1-.75*eio(pr(t,289.3,.6)));w2=t>=288.0;r.skyc('#ffd36b','#ffd36b');r.light(sun=(.25,.85,.65),shade=(.70,.52,.72),center=(-1.0,0,0),radius=9);wc='#ff8f4a';P_box(r,T(0,-.05,0),9.2,.1,9,'#22c3b0',id=240);P_box(r,T(0,2.3,-2.7),9.2,4.6,.2,wc,id=241);P_box(r,T(-4.5,2.3,0),.2,4.6,9,'#ffb35c',id=242);P_box(r,T(4.7,2.3,0),.2,4.6,9,'#ffb35c',id=243)
        for x in(-3,0,3):P_box(r,T(x,.012,1),.08,.012,7,'#1aa898',flags=NOINKI|NOSHADOW,id=240)
        P_screen(r,T(2.17,3.28,-2.55),1.45,.80,s.sgn,frame='#ffffff');P_rbox(r,T(-1.3,.95,-2.3),.95,1.9,.6,'#e8f4ff');P_box(r,T(-1.3,1.05,-1.99),.75,1.5,.03,'#7fd3ff');[P_cyl(r,T(-1.55+q*.17,.42+j*.42,-1.97),.05,.26,[TEAL,RED,YEL][(q+j)%3]) for q in range(4) for j in range(3)]
        sl=s.tl*1.1;talk=lambda i:math.sin(t*9+i*2)*.12*(t>279.2)
        for i,(x,ry,kw) in enumerate(((1.35-sl*.55,-math.pi/2+.45,VER_),(3.0-sl*.7,-math.pi/2-.45,ANT_))):
            M=T(x,0,-.6)@RY(ry);P_cyl(r,M@T(0,0,0),.26,.5,'#ffffff');wr=s.tl>.25
            fig(r,M,mood=('worried' if wr else ['neutral','grin','happy'][int(t*2.6+i)%3] if t>279.2 else 'neutral'),**kw,**sit(.5),hands=((.45,1.0+talk(i),-.25),(.45,1.0+talk(i+1.5),.25)),hr=((-.7 if i==0 else -.6)*(s.tl>.4)*1. if wr else (.25 if i else -.25),0,-s.tl*.25),lean=(.08,0,0))
        # a bottle slides down the tilt
        bx=min(0,0)+lerp(2.1,-2.35,ei(pr(t,287.5,1.3)));P_cyl(r,T(bx,0,.75),.07,.3,'#7fe0ff');P_cyl(r,T(bx,.3,.75),.035,.08,'#ffffff')
        # Robert on the floor, facing the wall
        o=rob(r,T(-2.95,0,.1)@RY(math.pi),'race',hip=(0,.17,0),feet=((.62,0,-.15),(.62,0,.15)),knee=((.2,1,-.15),(.2,1,.15)),hands=((.40,.62,-.2),(.40,.62,.2)),hr=(-.75*eio(pr(t,290.05,.5)),0,0))
        # the wall
        if t>285.6:
            m='neutral' if t<287.95 else 'sweat' if t<288.55 else 'scream' if t<289.2 else 'worried' if t<290.1 else 'happy';P_board(r,T(-4.385,1.72,.1)@RY(math.pi/2),2.5*pop(t,285.65,.35)+.001,1.7*pop(t,285.65,.35)+.001,facetex(m),ds=False)
            for i in range(16):
                q=((t-286.6)*(.5+.3*rnd(i))+rnd(i,3))
                if q<rnd(i,3)+.05:continue
                q%=1;zz=.1+(1 if i%2 else -1)*(.98+rnd(i,4)*.85)   # runs down either side of the face, never over the eyes
                if t>287.6:P_drop(r,(-4.33,3.3-q*3.2,zz),.24*min(1,q*8),'#8fe6ff',1.15)
            if t>287.6:k=pr(t,287.9,2.2);r.draw(mesh('a2_puddle',lambda b:b.cyl(1,.03,None,'A',GLOSS,26)),T(-3.9,.02,.1)@S(.5*k+.01,1,1.5*k+.01),'#8fe6ff',flags=NOSHADOW)
        # the call
        if t>289.15:
            k=eo5(pr(t,289.2,.5));M=T(lerp(1.6,-1.95,k),0,lerp(-1.0,-1.0,k))@RY(math.pi+.70);o=fig(r,M,mood='happy',**dict(CREW,c1='#3b4a8a',legs='#2a3564'),hands=((.1,.72,-.34),(.55,1.05,.05)));h=o['handR'][:3,3];P_troph(r,T(h[0]-.1,h[1]-.02,h[2])@S(.62),'#e08a4a')
        rl=-.17*s.tl
        if not w2:r.cam(spline(t,[(277.6,(3.1,1.7,4.6)),(280.3,(2.2,1.5,3.9)),(283.6,(2.15,1.55,4.3)),(285.0,(2.05,1.55,4.3)),(286.15,(-1.2,1.35,4.7)),(288.1,(-1.0,1.3,4.6))]),spline(t,[(277.6,(2.1,1.85,0)),(278.7,(2.15,1.75,-.3)),(280.3,(2.17,1.62,-.6)),(283.6,(2.2,1.75,-.6)),(285.0,(2.2,1.75,-.6)),(286.15,(-2.3,1.35,0)),(288.1,(-1.5,1.45,0))]),44,roll=rl)
        else:r.cam(spline(t,[(288.0,(-1.55,1.25,1.75)),(289.2,(-1.75,1.2,1.55)),(290.0,(-1.1,1.4,3.0)),(291.2,(-1.0,1.35,3.2))]),spline(t,[(288.0,(-4.0,1.15,-.1)),(289.2,(-4.1,1.2,-.1)),(290.0,(-2.9,1.0,.1)),(291.2,(-2.85,.95,.1))]),50,roll=rl*.6)
    def over(s,t,g,r):
        g.name(t,279.5,281.4,'MAX VERSTAPPEN','talking tyres',90,790,'#3b5bff') if 0 else None
        g.name(t,280.35,282.2,'KIMI ANTONELLI','Mercedes · car 12',1885,810,TEAL,'r')
        if t<288.0:
            for i,(p,t0) in enumerate((((1.35,1.62,-.6),281.75),((3.0,1.62,-.6),282.75))):
                k=back(pr(t,t0,.3))*(1-pr(t,285.02,.16))
                if k<=0:continue
                x,y,_=r.project(p);sc=lerp(.90,1.06,ss(pr(t,283.2,1.6)));w,h=500,300;sg=-1 if i==0 else 1;X=x+sg*235+math.sin(t*2+i*2)*7;Y=max(182*sc,y-h*.5*sc-112)
                with g.at(X,Y,k*sc,sg*2+math.sin(t*2.3+i)*1.2):
                    p_=skia.Path();p_.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),46,46);q=skia.Path();tx=(x+sg*70-X)/sc;q.moveTo(tx*.62-30,h/2-6);q.lineTo(tx,h/2+66);q.lineTo(tx*.62+30,h/2-6);q.close();p_=skia.Op(p_,q,skia.PathOp.kUnion_PathOp) or p_;g.c.save();g.c.translate(8,10);g.c.drawPath(p_,paint(INK));g.c.restore();g.c.drawPath(p_,paint('#ffffff'));g.c.drawPath(p_,paint(INK,1,7))
                    if i==0:
                        g.text('DEG vs LAPS',0,-h/2+52,40,INK,'bar9','c')
                        with g.at(-w/2+30,-h/2+58):graph(g,w-60,h-84,0,t,pr(t,t0+.2,.9))
                    else:   # Kimi's bubble is a very worried tyre, not a second chart
                        g.text('GRAINING?',84,-h/2+66,56,INK,'bar9','c')
                        with g.at(-138,6,1,t*50):
                            g.circle(0,0,104,'#1d1b24');g.circle(0,0,78,None,1,12,'#ffd21a');g.circle(0,0,58,'#c9ccd8',1,7);[g.line(0,0,50*math.cos(a_),50*math.sin(a_),INK,9) for a_ in np.linspace(0,2*math.pi,6)[:-1]]
                            for j in range(13):
                                a_=j*.4833;v=pr(t,t0+.25+j*.05,.15);v>0 and g.circle(104*math.cos(a_),104*math.sin(a_),(9+7*rnd(j))*v,'#1d1b24',1,5,'#8b8f99')
                        n=1+int(3*pr(t,t0+.4,1.0))
                        for j in range(4):g.rect(20+j*46,92-44*(j+1)*.95,36,44*(j+1)*.95,[GREEN,YEL,ORANGE,RED][j] if j<n else '#e4e0ea',1,6,5)
        if 286.5<t<287.72:
            # his thought bubble: big, blank, and well clear of the wall's face
            x,y,_=r.project((-2.95,1.35,.1));k=back(pr(t,286.5,.3))*(1-pr(t,287.58,.13))*lerp(.8,1.0,ss(pr(t,286.7,.8)))
            with g.at(x+430,y-250-20*s.tl,k,math.sin(t*2)*1.2):
                p_=skia.Path();p_.addRoundRect(skia.Rect.MakeXYWH(-290,-150,580,280),84,84);q=skia.Path();q.moveTo(-180,110);q.lineTo(-322,196);q.lineTo(-250,70);q.close();p_=skia.Op(p_,q,skia.PathOp.kUnion_PathOp) or p_;g.c.save();g.c.translate(12,15);g.c.drawPath(p_,paint(INK));g.c.restore();g.c.drawPath(p_,paint('#ffffff'));g.c.drawPath(p_,paint(INK,1,10))
        if 289.42<t<291.4:
            hd=r.project((lerp(1.6,-1.95,eo5(pr(t,289.2,.5))),1.86,-1.0));bx,by=hd[0]-400,max(118,hd[1]-150);g.bubble('Er... your trophy?',bx,by,62,back(pr(t,289.42,.22)),(hd[0]-110-bx,max(18,hd[1]-by-50)))
trans(277.7,'slide',.3,dir='l')
for c_ in [(286.6,'balloon',-3),(287.4,'creak',0),(290.2,'clink',-5)]:cue(*c_)
# ============================================================ 6. SHANGHAI PADDOCK  291.1 - 299.0
def _dhead(b):
    b.box(1.7,.9,1.5,T(.1,.45,0),'A',GLOSS,.25);b.box(1.2,.5,1.2,T(1.15,.25,0),'A',GLOSS,.18);b.sphere(.2,T(1.75,.55,.32),'B',GLOSS,10,7);b.sphere(.2,T(1.75,.55,-.32),'B',GLOSS,10,7)
    for z in(-.45,.45):
        b.sphere(.34,T(.45,1.0,z),'#ffffff',GLOSS,14,9);b.sphere(.13,T(.76,1.02,z),INK,GLOSS,10,7);b.tube([(-.3,.85,z),(-.7,1.5,z*1.3),(-1.3,1.75,z*1.6)],[.13,.09,.03],'B');b.tube([(1.55,.18,z*1.30),(1.85,.12,z*2.4),(1.75,.55,z*3.3)],[.05,.04,.015],'B')
        b.box(.5,.12,.4,T(.5,1.42,z)@RZ(.25),'C',0,.04);[b.cyl(.07,.24,T(.8+k*.28,-.06,z*1.0)@RX(math.pi),'#ffffff',0,8,0) for k in range(4)]
    for k in range(9):a=-1.4+k*.35;b.cyl(.2,.9,T(-.75,.45+math.cos(a)*.65,math.sin(a)*.8)@RX(a)@RZ(.7),'C' if k%2 else 'B',0,8,0)
def _djaw(b):
    b.box(1.9,.3,1.15,T(.85,-.15,0),'A',GLOSS,.1);b.box(1.6,.08,.9,T(.85,.03,0),'#7a1f2b');b.box(1.1,.07,.4,T(1.0,.10,0),'#ff7a8a',0,.03);[b.cyl(.06,.2,T(1.05+k*.25,.12,z),'#ffffff',0,8,0) for k in range(3) for z in(-.45,.45)]
def pagoda(r,M,c=RED):
    r.draw(mesh('a2_pagoda',lambda b:[(b.box(5-j*.9,2.2,4.4-j*.8,T(0,1.1+j*2.9,0),'A'),b.loft([[(sx*(3.4-j*.5+e),2.3+j*2.9+yy,sz*(3.1-j*.45+e)) for sx,sz in((1,1),(1,-1),(-1,-1),(-1,1))] for e,yy in((.35,.12),(0,.0),(-1.2,.7))][::1],'B',0,flip=False),[b.box(.7,1.2,.06,T(x,1.1+j*2.9,2.22-j*.4),'C',NOINK) for x in(-1.3,0,1.3)]) for j in range(3)]),M,c,'#12a37f','#ffe08a')
def dragon(r,t,x,y,z,alive=1.,yaw=.35,sc=1.25,tail=1):
    """parade dragon on poles, head at x,y,z looking at the camera; the body trails off to +x (tail=1) or -x"""
    jaw=(.12+.42*abs(math.sin(t*8.5)))*alive;H=T(x,y,z)@RY(-math.pi/2+yaw)@RZ(.13*math.sin(t*8.5)*alive)@S(sc)
    nk=xf(H,(-.75,.45,0));pts=[tuple(nk)]+[(nk[0]+tail*(1.0+q*1.6),y+.35+.75*math.sin(q*1.2+t*2.2*alive+1),nk[2]-.3-.35*q) for q in range(1,6)];r.tube(pts,[.70,.74,.72,.62,.48,.2],'#13b98c')
    for q in range(1,5):w=pts[q];r.draw(mesh('a2_fin',lambda b:b.cyl(.3,.9,None,'A',0,6,0)),T(w[0],w[1]+.95,w[2]),YEL);P_cyl(r,T(w[0],0,w[2]),.05,w[1]-.4,'#c4161d')
    r.draw(mesh('a2_dhead',_dhead),H,'#13b98c',YEL,RED);r.draw(mesh('a2_djaw',_djaw),H@T(-.2,-.05,0)@RZ(-jaw),'#13b98c',YEL,RED);return H
def china(r,t,cx=0.,lan=6.6,zl=-9.5):
    """yellow square, pagodas and a string of lanterns well behind the actors"""
    r.skyc('#18c9a4','#fff0b8');r.fog('#d9f5cf',170,.7);P_box(r,T(0,-.05,0),90,.1,70,'#ffc93c',id=250)
    for i in range(-7,8):P_box(r,T(i*3,.006,-2),.1,.012,34,'#f0a91e',flags=NOINKI|NOSHADOW,id=250)
    for x,z,s_ in((-13,-18,1.5),(13.5,-18,1.5),(-25,-23,1.9),(26,-24,1.9),(0,-29,2.1)):pagoda(r,T(x,0,z)@S(s_),'#e8453a')
    P=[];
    for i in range(17):x=cx-14+i*1.75;y=lan-.028*(i-8)**2;P.append((x,y+.96,zl));P_lantern(r,T(x,y+.05*math.sin(t*2+i),zl)@RZ(.08*math.sin(t*2.2+i)),[RED,ORANGE][i%2])
    r.tube([P[k] for k in(0,2,4,6,8,10,12,14,16)],.03,'#8a4f2a')
def laugher(r,t,i,x,y,z,to,lg,mood=None,kw=None,point=None,hr=None):
    """one paddock person facing the point `to` (x,z); lg 0..1 laughter"""
    f=math.atan2(-(to[1]-z),to[0]-x);w=t*9+i*1.7;b=abs(math.sin(w))*lg;k=dict(kw or folk(i));point=(i%3==0) if point is None else point;q=math.sin(w)*lg
    m=mood or (['grin','happy'][int(t*6+i)%2] if lg>.5 else 'neutral');st=0 if point else 1+i%3;L_=lambda a,c:lerp(a,c,lg);rest=((.27,.96,-.02),(.27,.92,.08));ln=0.
    if st==0:ha=((L_(.27,.62),L_(.96,1.34)+.04*q,-.10),(.24,L_(.92,.98),L_(.08,.12)));ln=-.14           # points straight at him
    elif st==1:ha=((.22,.98+.04*q,-.12),(.22,.94+.04*q,.12));ln=-.26+.10*q                                   # holds the belly, leans back
    elif st==2:ha=((L_(.27,.40),L_(.96,.60)+.10*abs(q),L_(-.02,-.20)),(L_(.27,.40),L_(.92,.58),L_(.08,.20)));ln=.44+.10*q  # doubled over, slapping the knees
    else:ha=((L_(.27,.24),L_(.96,1.62),L_(-.02,-.12)),(.24,.96,.10));ln=-.12+.08*q                          # wipes a tear
    return fig(r,T(x,y+.07*b,z)@RY(f),mood=m,**k,lean=(ln*lg,.10*math.sin(t*5+i)*lg,0),hr=hr or (0,(.40 if st==2 else .06)*lg+.10*q,0),hands=ha)
@scene(291.1,293.75)
class ChinaIn:
    """parade dragon, a full paddock, and one helmet walking through"""
    def world(s,t,r):
        r.light(sun=(-.4,.75,.6),shade=(.50,.52,.72),center=(.5,1,-.5),radius=11);china(r,t);dragon(r,t,4.3+.35*math.sin(t*1.7),3.95+.22*math.sin(t*3.4),-3.6,1.,.45,1.25)
        u=t-291.1;d,w=walk(u,1.15,.6);rx=-3.0+d;rob(r,T(rx,0,1.7),'race',**w,backtex=back16())
        for row in range(3):P_box(r,T(-3.6,row*.21-.001,-2.2-row*1.15),8.6,row*.42+.002,1.12,'#d99a2b') if row else None
        n=0
        for row in range(3):
            for i in range(7):x=-7.2+i*1.22+(row%2)*.6;laugher(r,t,n+3,x,row*.42,-2.2-row*1.15,(rx,1.7),1.);n+=1
        r.cam(spline(t,[(290.9,(4.6,3.2,5.0)),(292.0,(2.6,2.0,6.6)),(293.9,(.2,1.5,6.9))]),spline(t,[(290.9,(3.6,3.9,-3)),(292.0,(1.4,2.9,-2)),(293.9,(.2,2.35,-2))]),46)
    def over(s,t,g,r):
        x=250
        for w,t0 in(('ONE',291.64),('WEEK',292.24),('LATER',292.40)):W=g.tw(w,98);g.slab(w,x+W/2,250-(x-250)*.05,98,'#ffffff' if w!='LATER' else YEL,min(1.5,stampk(t,t0)),-3);x+=W+42
@scene(293.75,295.3)
class ChinaCrowd:
    """the whole front row, crying with laughter, at us"""
    def world(s,t,r):
        r.light(sun=(-.4,.75,.6),shade=(.56,.52,.72),center=(0,1,-.3),radius=6);china(r,t);dragon(r,t,1.6,3.35+.2*math.sin(t*3.4),-6.4,1.,-.12,1.75);k=t-293.75
        for i,(x,z,ii) in enumerate(((-2.5,.0,9),(-1.25,.35,4),(0,.1,12),(1.25,.4,3),(2.55,.0,8))):laugher(r,t,i+2,x,0,z,(x*.15,5),1.,kw=folk(ii),point=i in(1,3))
        for i in range(8):laugher(r,t,i+30,-4.6+i*1.3,.0,-1.5-.3*(i%2),(0,5),1.,point=False)
        r.cam((lerp(-.9,.7,k/1.55),1.15,lerp(4.5,3.9,k/1.55)),(lerp(-.35,.2,k/1.55),1.62,0),44,roll=.05*math.sin(t*6)*.5)
    def over(s,t,g,r):
        for i,(x,y,t0,sz) in enumerate(((330,300,293.95,150),(1640,250,294.40,170))):
            k=back(pr(t,t0,.2))
            if k>0:g.slab('HA HA' if i<2 else 'HAHAHA',x+math.sin(t*24+i)*6,y+math.sin(t*9+i)*12,sz*(.8 if i<2 else 1),[YEL,'#ffffff',RED][i],k,[-10,9,-3][i],'bang')
@scene(295.3,296.9)
class ChinaHim:
    """the laughter hits the helmet and falls off"""
    HIT=[(295.48,-1,235),(295.76,1,300),(296.04,-1,190)]
    def world(s,t,r):
        r.light(sun=(-.4,.75,.6),shade=(.50,.50,.74),center=(0,1.4,0),radius=5);china(r,t,0,6.0,-9);turn=eio(pr(t,296.34,.42))
        o=rob(r,T(0,0,0)@RY(-math.pi/2+.55),'race',hr=(-.62*turn,-.05*turn,0));s.hd=xf(o['head'],(0,.02,0));k=pr(t,295.2,1.8);r.cam((lerp(-.35,.12,k),1.62,lerp(2.75,2.05,k)),(0,1.63,0),42)
    def over(s,t,g,r):
        hx,hy,_=r.project(s.hd);hx2=205
        for i,(t0,sg,y0) in enumerate(s.HIT):
            u=t-t0
            if u<-.32:continue
            if u<0:q=1+u/.32;x=lerp(hx+sg*1300,hx+sg*(hx2+175),q);y=lerp(y0-60,hy-40,q);ro=-8*sg
            else:x=hx+sg*(hx2+175+520*u);y=hy-40-420*u+2300*u*u;ro=-8*sg+sg*300*u
            if y<1300:g.slab('HA HA',x,y,150,'#ffffff' if u<0 else '#b9b4c8',1,ro,'bang')
            if 0<=u<.13:g.star(hx+sg*hx2,hy-20,50,120,9,YEL,t0,8)
        if t>296.42:
            q=pr(t,296.42,.12);g.text('...',hx+330,hy-120,150,'#ffffff',ink=20,al='c',a=q)
@scene(296.9,299.0)
class ChinaDies:
    """the camera walks down the row and the laughter stops as it passes; one man has not noticed"""
    N=9
    def world(s,t,r):
        cx=keys(t,[(296.9,-4.4),(298.12,2.5),(299.1,2.95)]);still=t>298.24;r.light(sun=(-.4,.75,.6),shade=(.54,.52,.72),center=(cx,1,0),radius=6.5);china(r,t,1.5,7.0,-10);H=dragon(r,t if t<298.24 else 298.24,1.7,2.95,-5.6,0. if still else 1.,-.02,1.45,tail=-1)
        for i in range(s.N):
            x=-5.2+i*1.12;last=i==7;stop=296.98+max(0,(x+4.6)/6.9)*1.0;lg=1-pr(t,stop,.14)
            if last:lg=1-pr(t,298.48,.18)
            if last:m='happy' if t<298.46 else 'shock' if t<298.8 else 'sweat';hr=(0,.12*lg,0)
            else:
                m=None if lg>.5 else ['worried','neutral','shock','worried'][i%4];st=eio(pr(t,298.0,.25));dx=(-5.2+7*1.12)-x;hr=((.62 if dx>0 else -.62)*st,.10*lg,0) if lg<.5 else None
            laugher(r,t,i+2,x,0,.12*(i%2),(x*.9+cx*.1,5),lg,mood=m,kw=folk([9,4,12,3,8,14,6,21,11][i]),point=last and t<298.46,hr=hr)
        for i in range(11):
            x=-6.4+i*1.15;stop=296.98+max(0,(x+4.6)/6.9)*1.0;lg=1-pr(t,stop,.14);laugher(r,t,i+30,x,.34,-1.5,(x,5),lg,mood=None if lg>.5 else ['neutral','worried'][i%2],point=False)
        P_box(r,T(0,.165,-1.5),17,.33,1.1,'#d99a2b')
        if t>298.42:
            for i in range(2):q=(t-298.42)*1.5-i*.22;0<q<1.3 and P_drop(r,xf(H,(1.0,1.25-q*1.1,.95*(1 if i else -1))),.32,'#8fe6ff')
        r.cam((cx-.25,1.45,3.75),(cx+.12,lerp(1.6,1.95,ss(pr(t,297.9,.5))),0),46)
    def over(s,t,g,r):
        # one HA per person: it drops dead the moment the camera gets there (none is drawn over the dragon's face)
        dx=r.project((1.7,3.6,-3.5))[0]
        for i in range(1,7):
            x=-5.2+i*1.12;t1=296.98+max(0,(x+4.6)/6.9)*1.0;q=r.project((x,2.35,.1))
            if not(-200<q[0]<2100):continue
            u=t-t1;y=q[1]-30+(0 if u<0 else 2100*u*u)
            if y<1180 and not(u<0 and abs(q[0]-dx)<250):g.slab('HA',q[0],y+(math.sin(t*22+i)*7 if u<0 else 0),120,[YEL,'#ffffff',RED][i%3] if u<0 else '#b9b4c8',1,[-9,8][i%2]+max(0,u)*90,'bang')
        lx=r.project((-5.2+7*1.12,1.86,.12))
        if 297.75<t<298.24:g.bubble('HA HA HA!',lx[0]+330,300,64,back(pr(t,297.75,.15)),(lx[0]+70-(lx[0]+330),lx[1]-300-60))
        elif t>298.46:g.bubble('...ha?',lx[0]+330,330,64,back(pr(t,298.46,.2)),(lx[0]+70-(lx[0]+330),lx[1]-330-60))
trans(291.1,'iris',.5,x=700,y=520,x2=960,y2=480,col=TEAL)
cue(293.9,'laugh',-1);cue(298.24,'clank',0)
# ============================================================ 7. RADIO  299.0 - 317.9
ENG=dict(CREW,headset='#24222b',hair='short',hairc='#6b4a3a',skin=3)
def web(b):
    for a in np.linspace(0,math.pi/2,5):b.tube([(0,0,0),(.5*math.cos(a),.5*math.sin(a),0)],.006,'#ffffff',seg=5)
    for q in(.18,.32,.46):b.tube([(q*math.cos(a),q*math.sin(a),0) for a in np.linspace(0,math.pi/2,5)],.005,'#ffffff',seg=5)
def duck(r,p,yaw,t,s=1.):
    r.draw(mesh('a2_duck',lambda b:(b.sphere(.3,S(1.25,.75,1),'A',GLOSS,16,10),b.sphere(.2,T(.22,.34,0),'A',GLOSS,14,9),b.box(.16,.06,.14,T(.44,.32,0),ORANGE,0,.02),b.sphere(.03,T(.38,.41,.09),INK,0,8,6),b.sphere(.03,T(.38,.41,-.09),INK,0,8,6),b.cyl(.09,.22,T(-.36,.1,0)@RZ(.9),'A',GLOSS,8,0))),T(*p)@RY(yaw)@RZ(.10*math.sin(t*5))@S(s),YEL)
def flood(r,t,wy):
    """the pit wall from the shot before, still under water (surface at wy)"""
    r.skyc('#ff6f4a','#ffd98a');r.fog('#ffd98a',120,.6);P_box(r,T(0,-.05,0),60,.1,40,'#ff9a5c',id=250)
    for i in range(-3,4):pagoda(r,T(i*11,0,-26)@S(1.5),'#e8453a') if i%2 else P_stand(r,T(i*11,0,-20)@S(.62),t=t,seed=i+4)
    P_box(r,T(0,3.35,-2.0),7.4,.14,1.7,RED);[P_cyl(r,T(x,0,-1.9),.06,3.3,'#24222b') for x in(-3.4,3.4)];P_box(r,T(0,wy/2,0),60,wy,22,'#35c8ff',alpha=.80)
    for i in range(12):x=-5+rnd(i)*10;z=-3+rnd(i,2)*4.4;P_box(r,T(x+.2*math.sin(t+i),wy+.004,z),.25+.35*rnd(i,3),.006,.03,'#9be2ff',flags=NOINKI|NOSHADOW)
def console(r,on):
    """radio console sticking out of the water, top at y 1.49, button centre (0,.,.62)"""
    P_rbox(r,T(0,1.28,.62),1.05,.40,.62,'#ffcf3a',.05);P_cyl(r,T(0,1.48,.62),.19,.035,INK);r.draw(mesh('a2_rbtn',lambda b:b.lathe([(0,0),(.15,0),(.15,.05),(.12,.075),(0,.085)],22,'A',GLOSS)),T(0,1.505-(.025 if on else 0),.62),'#ff3a30' if on else '#d81f26');P_board(r,T(0,1.592-(.025 if on else 0),.62)@RX(-math.pi/2),.20,.10,tex('a2_tk',256,128,lambda g:g.text('TALK',128,96,92,'#ffffff',al='c')))
    P_sphere(r,T(.38,1.50,.74),.045,'#7dff9a' if on else '#5a5b69',flags=UNLIT if on else 0);P_sphere(r,T(.38,1.50,.58),.045,'#5a5b69' if on else '#ff5a4a');P_cyl(r,T(-.40,1.48,.42),.014,.9,'#24222b');P_sphere(r,T(-.40,2.38,.42),.035,RED)
def pointer(r,M,sleeve):
    """right hand pointing along +x, finger tip at x=.33"""
    r.draw(mesh('a2_pointer',lambda b:(b.sphere(.105,S(1.05,.95,.72),'A',0,16,10),b.tube([(.05,.05,0),(.18,.052,0),(.30,.03,0)],[.042,.038,.034],'A',seg=10),b.sphere(.034,T(.30,.03,0),'A',0,12,8),[b.sphere(.036,T(.125,.0-k*.055,0)@S(1,.9,1),'A',0,10,7) for k in range(3)],[b.sphere(.034,T(.115,-.045-k*.055,0),'A',0,10,7) for k in range(3)],b.sphere(.031,T(.12,-.01,.08),'A',0,10,7),[b.tube([(.05,.02-k*.055,0),(.125,.0-k*.055,.0),(.115,-.045-k*.055,.0),(.05,-.05-k*.05,0)],[.036,.036,.034,.03],'A',seg=8) for k in range(3)],[b.sphere(q_,T(.05,y_-k*d_,0),'A',0,10,7) for k in range(3) for q_,y_,d_ in((.0365,.02,.055),(.0335,-.052,.050))],b.tube([(-.02,.03,.06),(.06,.02,.105),(.12,-.01,.08)],[.036,.034,.03],'A',seg=8))),M@T(0,0,0),SKIN_ENG,id=61);r.tube([xf(M,(-.07,0,0)),xf(M,(-.30,.02,0)),xf(M,(-.95,.10,.0))],[.088,.105,.14],sleeve,id=62);r.draw(mesh('a2_cuff',lambda b:b.torus(.088,.022,RZ(math.pi/2),'A',0,18,7)),M@T(-.095,0,0),'#fff4df',id=62)
SKIN_ENG=kit.SKIN[3]
def horn(r,M,c):
    """loudspeaker horn, mouth faces +x, centre of the throat at the origin"""
    r.draw(mesh('a2_horn',lambda b:(b.lathe([(0,-.24),(.13,-.24),(.13,-.05),(.09,.0),(.12,.12),(.22,.25),(.40,.36),(.42,.385),(.38,.37),(.20,.26),(.08,.10),(0,.09)],22,['B','B','B','A','A','A','A','C','C','C','C'],GLOSS,RZ(-math.pi/2)))),M,c,'#24222b','#ffcf3a')
def speedway(r,t):
    """a fast bit of Shanghai seen from beside the car, which stays at the origin facing +x"""
    d=t*70;r.skyc('#12bfa8','#ffe9a8');r.fog('#ffe9a8',160,.7);ground(r,'#8bd96f',-.12);P_box(r,T(0,-.05,0),400,.1,13,ASPH,id=250)
    for i in range(-14,14):x=i*8-(d%16);P_box(r,T(x,.03,-7),7.96,.1,1.0,[RED,'#ffffff'][i%2],id=251);P_box(r,T(x,.62,-9.6),7.96,1.24,.3,['#ffffff',BLUE][i%2])
    for i in range(9):x=((i*31-d)%279)-190;pagoda(r,T(x,0,-30)@S(1.5),'#e8453a') if i%2 else P_stand(r,T(x,0,-15),t=t,seed=i%3)
    for i in range(16):x=((i*5.3-d*1.0)%84)-55;P_box(r,T(x,.55+2.4*rnd(i),-4.6-3*rnd(i,2)),5.5,.035,.035,'#ffffff',flags=UNLIT|NOSHADOW|NOINKI)
def radiobox(r,t,on):
    """a tiny speaker strapped to the right side of the cockpit; returns its centre"""
    j=.012*math.sin(t*66)*on;M=T(.42,.86+j,.50)@RY(-.55)@RZ(.10*math.sin(t*41)*on);P_rbox(r,M,.24,.20,.12,YEL,.025);r.draw(mesh('a2_grl',lambda b:(b.cyl(.075,.012,T(0,0,.064)@RX(math.pi/2),INK,0,18),[b.box(.13,.008,.006,T(0,-.04+k*.027,.074),'#c9ccd8') for k in range(4)])),M);r.tube([(.36,.70,.40),(.40,.78,.47)],.018,'#24222b');return xf(M,(0,0,.07))
@scene(299.0,305.0)
class Sweat:
    """race engineer, visibly sweating: the pit wall floods"""
    def world(s,t,r):
        r.skyc('#ff6f4a','#ffd98a');r.light(sun=(-.35,.34,.88),shade=(.60,.42,.70),center=(0,1,0),radius=7);r.fog('#ffd98a',120,.6);P_box(r,T(0,-.05,0),60,.1,40,'#ff9a5c',id=250)
        for i in range(-3,4):pagoda(r,T(i*11,0,-26)@S(1.5),'#e8453a') if i%2 else P_stand(r,T(i*11,0,-20)@S(.62),t=t,seed=i+4)
        lv=keys(t,[(299,0.0),(301.9,.10),(303.7,.36),(304.4,1.12),(305.4,1.24)]);sw=pr(t,302.9,1.0)
        P_box(r,T(0,3.35,-.4),7.4,.14,2.4,RED);[P_cyl(r,T(x,0,-1.3),.06,3.3,'#24222b') for x in(-3.4,3.4)];P_rbox(r,T(0,.5,.55),6.8,1.0,.7,RED);P_box(r,T(0,.78,.91),6.8,.16,.03,'#ffffff')
        for i,x in enumerate((-2.75,-1.05,1.05,2.75)):P_screen(r,T(x,1.16,.42)@RY(math.pi)@RX(-.45),.8,.34,sign('P3',YEL,NAVY,256,128),frame='#24222b')
        P_screen(r,T(0,3.0,.75),2.6,.52,tex('a2_lap',1024,192,lambda g:g.text('LAP 18 / 56',512,146,130,YEL,al='c'),NAVY),frame='#ffffff')
        j=.03*math.sin(t*31)*sw;fig(r,T(j,0,-.55)@RY(-math.pi/2),mood='worried' if t<303.7 else 'scream' if t<304.4 else 'sweat',**ENG,hands=((.40,1.12,-.24),(.40,1.12,.24)) if t<304.5 else ((.40,1.12,-.24),(.21,1.62,.20)),hr=(math.sin(t*3.2)*.22,-.08,0))
        for x,q in((-1.9,0),(1.9,1)):
            up=eo(pr(t,303.75+q*.18,.3));o=fig(r,T(x,0,-.65)@RY(-math.pi/2+(-.35 if q==0 else .35)*(t>303)),mood='neutral' if t<303 else 'shock' if t<304 else 'worried',**dict(ENG,hairc=['#1d1a20','#a06a3a'][q],skin=[2,4][q],hair=['puff','side'][q]),hr=((-.5 if q else .5)*pr(t,302.9,.3)*-1,0,0),hands=((.36,1.12,-.24),(.34,lerp(1.12,1.55,up),.12)))
            if up>.02:
                h=o['handR'][:3,3];P_cyl(r,T(*h),.018,.95*up,'#24222b');r.draw(mesh('a2_umb',lambda b:b.lathe([(1,0),(.86,.24),(.55,.44),(.2,.54),(0,.56)],10,'A')),T(h[0],h[1]+.72*up,h[2]+.04)@S(.70*up),[YEL,TEAL][q]);r.draw(mesh('a2_umbi',lambda b:b.lathe([(0,.5),(.2,.48),(.55,.38),(.86,.2),(.99,0)],10,'A')),T(h[0],h[1]+.71*up,h[2]+.04)@S(.70*up),dark([YEL,TEAL][q],.3))
        n=int(4+26*sw)
        for i in range(n):
            q=(t*1.5+rnd(i,1))%1;a=rnd(i,2)*6.283;sp=.35+.9*rnd(i,3)*sw;P_drop(r,(j+math.cos(a)*(.24+q*sp),1.85+q*(1.7*sw+.2)-q*q*(3.2),-.55+math.sin(a)*(.24+q*sp*.7)+.12),.10+.13*sw*rnd(i,4),'#6fdcff')
        if lv>.01:
            wy=lv+.02*math.sin(t*5);P_box(r,T(0,wy/2,1.0),40,wy,9,'#35c8ff',alpha=.72)
            if t>303.6:dx=lerp(3.8,1.0,eo(pr(t,303.6,1.0)));r.draw(mesh('a2_duck',lambda b:(b.sphere(.3,S(1.25,.75,1),'A',GLOSS,16,10),b.sphere(.2,T(.22,.34,0),'A',GLOSS,14,9),b.box(.16,.06,.14,T(.44,.32,0),ORANGE,0,.02),b.sphere(.03,T(.38,.41,.09),INK,0,8,6),b.sphere(.03,T(.38,.41,-.09),INK,0,8,6),b.cyl(.09,.22,T(-.36,.1,0)@RZ(.9),'A',GLOSS,8,0))),T(dx,wy+.12,1.55)@RY(-2.2+.3*math.sin(t*2))@RZ(.10*math.sin(t*5)),YEL)
        r.cam(spline(t,[(298.8,(2.2,2.5,5.8)),(301.3,(.8,2.0,3.7)),(303.2,(.0,1.8,2.1)),(303.9,(.0,1.95,2.9)),(305.1,(-.15,2.15,4.2))]),spline(t,[(298.8,(.2,2.1,0)),(301.3,(0,1.9,0)),(303.2,(0,1.72,0)),(303.9,(0,1.7,0)),(305.1,(0,1.7,0))]),42)
    def over(s,t,g,r):
        g.name(t,302.1,304.8,'RACE ENGINEER','95% water',90,790,BLUE)
@scene(305.0,306.55)
class Button:
    """macro: a very wet finger tries to press the radio button"""
    def world(s,t,r):
        pw=flood(r,t,1.24);r.light(sun=(-.45,.7,.7),shade=(.60,.42,.70),center=(0,1.4,.5),radius=2.2);on=t>306.0;console(r,on)
        # duck cruising past behind
        duck(r,(1.25-(t-305)*.75,1.30+.015*math.sin(t*5),-.75),2.9+.2*math.sin(t*2),t)
        pr_=pr(t,305.86,.14);sh=(1-pr_)*.028;hov=lerp(.20,0,eio(pr(t,305.55,.42)))
        tip=np.array([.02+sh*math.sin(t*61),1.585-.030*pr_+hov+sh*math.sin(t*47),.62+sh*math.sin(t*53+1)]);d=np.array([-.52,-.80,-.18]);d/=np.linalg.norm(d);H=look(tip-d*.33,tip);pointer(r,H,CREW['c1'])
        for i in range(7):   # sweat runs down the finger and drips on the console
            q=(t*1.7+rnd(i))%1;a=tip-d*(.33*(1-q));P_drop(r,(a[0]+.035,a[1]+.02,a[2]+.045),.055,'#bfeeff')
        u=(t-305.18)/.34
        if 0<u<1:P_drop(r,(-.12,2.3-.76*u*u,.72),.11,'#bfeeff',1.15)
        if 0<t-305.52<.4:
            q=(t-305.52)/.4
            for k in range(9):a=k*.7;P_sphere(r,T(-.12+math.cos(a)*q*.16,1.52+.30*q-.32*q*q,.72+math.sin(a)*q*.16),.018*(1-q),'#dff7ff',flags=NOSHADOW)
        k=(t-305)/1.55;r.cam((lerp(.62,.30,k),lerp(1.98,1.86,k),lerp(1.72,1.52,k)),(lerp(.06,.02,k),lerp(1.60,1.57,k),.55),38,roll=-.05+.004*math.sin(t*40)*(1-pr_))
    def over(s,t,g,r):
        if t>306.0:
            x,y,_=r.project((0,1.60,.62));u=t-306.0
            for i in range(3):
                q=(u*1.5-i*.22)
                if 0<q<1:g.circle(x,y,120+q*620,None,1-q,16*(1-q)+3,'#7dff9a')
@scene(306.55,308.2)
class EngFace:
    """extreme close-up: he has to say it before the water gets to his mouth"""
    def world(s,t,r):
        lv=lerp(1.17,1.375,ss(pr(t,306.5,1.6)))+.012*math.sin(t*5);flood(r,t,lv);r.light(sun=(-.45,.6,.8),shade=(.66,.50,.72),center=(0,1.6,0),radius=2.4);sp=307.38<t<307.95;j=.010*math.sin(t*37)
        o=fig(r,T(j,0,-.35)@RY(-math.pi/2),mood='worried' if t<307.38 else 'scream' if sp else 'sweat',**ENG,hands=((.30,1.0,-.24),(.17,1.60,.24)),hr=(.16*math.sin(t*2.4),.05,.05*math.sin(t*3)))
        H=o['head']
        for i in range(11):   # beads running down the face
            q=(t*(.55+.3*rnd(i,2))+rnd(i))%1;a=(i/10-.5)*2.1+.1;P_drop(r,xf(H,(.158*math.cos(a),.11-.24*q,-.155*math.sin(a))),.055+.045*rnd(i,4),'#9fe6ff',1.2)
        for i in range(10):   # and flying off
            q=(t*1.4+rnd(i,7))%1;sg=1 if i%2 else -1;P_drop(r,(j+sg*(.26+q*.8),1.78+q*.55-q*q*1.1,-.30+.2*rnd(i,8)),.10,'#9fe6ff')
        duck(r,(lerp(1.35,.62,eo(pr(t,307.0,1.0))),lv+.03,-.15),-2.5,t,.62);k=(t-306.55)/1.65;r.cam((lerp(-.34,-.12,k),lerp(1.70,1.62,k),lerp(1.18,.78,k)),(0,1.60,-.35),44,roll=lerp(-.10,.07,k))
@scene(308.2,309.5)
class AskHelmet:
    """same second, 300 km/h: the question comes out of a tiny speaker; the helmet has no comment"""
    def world(s,t,r):
        speedway(r,t);r.light(sun=(.55,.75,.6),shade=(.58,.48,.78),center=(0,.8,0),radius=6);sh=.006*math.sin(t*83);car(r,T(0,sh,0),'FER',16,dist=t*70,driver='PAT',tyre='med',steer=.02*math.sin(t*6));s.sp=radiobox(r,t,308.2<t<309.5)
        k=(t-308.2)/1.3;r.cam((lerp(2.15,1.45,k),lerp(1.72,1.52,k),lerp(1.35,.92,k)),(lerp(.15,.08,k),lerp(.93,.97,k),lerp(.05,.12,k)),40,roll=.05)
    def over(s,t,g,r):
        x,y,_=r.project(s.sp);k=back(pr(t,308.28,.2));bx,by=430,270
        for i in range(3):q=(t*2.2+i/3)%1;g.circle(x,y,30+q*150,None,1-q,10,YEL)
        g.bubble('What do you think about...',bx,by,70,k,(x-60-bx,y-by-150),maxw=560)
def flip(r,t):
    """flip chart in the water: PLAN A goes over the top, PLAN B is underneath"""
    def pg(a,b,c):return tex('a2_pl'+a,640,480,lambda g:(g.rect(10,10,620,460,'#fffdf5',1,10,8),g.text(a,320,170,132,c,al='c',maxw=560),g.line(70,206,570,206,INK,7),g.text(b,320,350,118,INK,al='c',maxw=560)))
    A,B=pg('PLAN A','HOPE',BLUE),pg('PLAN B','HOPE HARDER',RED);M=T(0,2.12,-.75)@RX(-.10);P_box(r,M@T(0,0,-.05),1.92,1.46,.06,'#8a4f2a');[P_cyl(r,T(x,0,-.98)@RZ(-x*.10),.035,1.7,'#8a4f2a') for x in(-.8,.8)];P_box(r,M@T(0,.74,.01),1.96,.09,.12,'#c9ccd8')
    P_board(r,M@T(0,0,.0),1.84,1.38,B,ds=False);q=eio(pr(t,309.50,.30))
    if q<1:r.draw(mesh('uquad2'),M@T(0,.69,.03+.05*math.sin(q*math.pi))@RX(-q*math.pi*1.02)@T(0,-.69,0)@S(1.84,1.38,1),tex=A)
@scene(309.5,310.8)
class PlanB:
    """the pit wall's plan B"""
    def world(s,t,r):
        flood(r,t,1.12);r.light(sun=(-.45,.7,.7),shade=(.62,.46,.72),center=(0,1.6,-.4),radius=4);flip(r,t)
        for i,(x,kw,sg) in enumerate(((-1.62,dict(ENG,skin=2,hair='puff',hairc='#1d1a20'),1),(1.62,dict(ENG,skin=4,hair='side',hairc='#a06a3a'),-1))):
            up=eo(pr(t,309.72+i*.12,.25));h1=(.42,lerp(1.05,1.50,up),-.12*1) if i==0 else (.42,1.05,-.2);h2=(.42,1.05,.2) if i==0 else (.42,lerp(1.05,1.50,up),.12)
            o=fig(r,T(x,.05*math.sin(t*3+i),-.45)@RY(-math.pi/2-sg*.62*-1),mood='grin' if t>309.75 else 'worried',**kw,hands=(h1,h2),hr=(0,.05,0));H=o['head'];r.tube([xf(H,(.13,-.09,.05)),xf(H,(.17,-.10,.16)),xf(H,(.02,.10,.205)),xf(H,(-.02,.38,.21))],.022,[YEL,TEAL][i]);r.draw(mesh('a2_mask',lambda b:b.box(.05,.09,.21,T(.145,.03,0),'A',GLOSS,.03)),H,'#7fe9ff',alpha=.55)
        duck(r,(lerp(-1.1,.9,pr(t,309.4,1.6)),1.19+.02*math.sin(t*5),.75),-.4,t,.8);k=(t-309.5)/1.3;r.cam((lerp(.45,-.05,k),lerp(1.85,1.95,k),lerp(4.0,3.35,k)),(0,1.92,-.6),42,roll=-.03)
@scene(310.8,313.15)
class Fork:
    """two signs, one car, no indicator light"""
    def world(s,t,r):
        x=spline(t,[(310.6,(-66,)),(311.6,(-41,)),(312.5,(-25,)),(313.3,(-17,))])[0];r.skyc('#ff7a4a','#ffe6a8');r.fog('#ffe0a8',260,.8);r.light(sun=(-.5,.7,.5),shade=(.60,.46,.74),center=(x+4,0,0),radius=16);ground(r,'#ffc93c',-.12);r.toon(inkdist=110)
        P_box(r,T(-60,-.05,0),260,.1,15,ASPH,id=250);P_box(r,T(70,-.05,-10)@RY(.12),150,.1,11,ASPH,id=250);P_box(r,T(70,-.055,10)@RY(-.12),150,.1,11,'#8f86d8',id=250)
        for i in range(-40,18):P_box(r,T(i*4-2,.03,-7.7),3.96,.1,.8,[RED,'#ffffff'][i%2],id=251);P_box(r,T(i*4-2,.03,7.7),3.96,.1,.8,[RED,'#ffffff'][i%2],id=251)
        for i in range(24):P_box(r,T(-150+i*7,.005,0),3.4,.012,.3,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        # the divider he is aimed at
        r.draw(mesh('a2_nose',lambda b:b.extrude([(0,0),(26,-4.2),(26,4.2)],1.5,T(0,0,0)@RX(-math.pi/2),'A')),T(2,0,0),'#ffffff')
        for i in range(4):P_box(r,T(1.6-i*.55,1.2,0),.5,2.4,3.6,[RED,'#ffffff'][i%2])
        P_board(r,T(-.65,1.25,0)@RY(-math.pi/2),3.4,2.2,tex('a2_chev',256,180,lambda g:[g.poly([(20+k*76,160),(58+k*76,90),(20+k*76,20),(56+k*76,20),(94+k*76,90),(56+k*76,160)],INK) for k in range(3)] and None,YEL))
        a,b=t>310.88,t>311.92;fl=t>312.52 and int(t*9)%2
        for sg,txt,on,c in((1,'BOX',a,YEL),(-1,'STAY OUT',b,'#4dffd0')):
            on=on and not(fl and sg==(1 if int(t*4.5)%2 else -1));z=sg*6.35;P_screen(r,T(3,7.4,z)@RY(-math.pi/2),12.0,4.12,tex(f'a2_fk{txt}{on}',768,264,lambda g,txt=txt,on=on,c=c,sg=sg:(g.text(txt,340 if sg>0 else 440,186,190 if txt=='BOX' else 150,INK if on else '#5d5a78',al='c',maxw=540),g.poly([(720,132),(620,62),(620,202)] if sg>0 else [(40,132),(140,62),(140,202)],INK if on else '#5d5a78')),c if on else '#2a2745'),frame=INK,depth=.4)
        P_box(r,T(3.3,9.8,0),.5,.5,26.4,RED);[P_box(r,T(3.3,4.9,z),.5,10.0,.6,RED) for z in(-13.0,13.0)]
        for i in range(7):[P_stand(r,T(-120+i*34,0,sg*24)@RY(0 if sg<0 else math.pi),t=t,seed=i) for sg in(-1,1)] if i%2==0 else pagoda(r,T(-120+i*34,0,-30)@S(1.6),'#e8453a')
        for sg in(-1,1):pagoda(r,T(62,0,sg*30)@S(2.0),'#e8453a')
        car(r,T(x,.004*math.sin(t*70),0),'FER',16,dist=x*2,driver='PAT',tyre='med')
        for i in range(8):q=(t*2.3+i/8)%1;P_smoke(r,(x-3.0-q*4.2,.3+q*.5,(-.8 if i%2 else .8)),.16+q*.42,'#fff4df',i)
        k=pr(t,310.8,2.35);r.cam((x-lerp(9.6,7.0,k),lerp(2.7,1.9,k),lerp(2.4,-.9,ss(k))),(x+12,lerp(2.1,2.6,k),0),lerp(38,48,k),roll=lerp(.05,-.03,k))
def silence(g,t):
    """the clock of silence: same place on every dead-air shot"""
    if 313.6<t<316.86:
        n=min(3,int(t-313.6)+1);q=pr(t,313.6+n-1,.16) if t<316.6 else 1;s_=1+.25*(1-q)
        with g.at(1700,170,s_):g.circle(6,9,112,INK);g.circle(0,0,110,CREAM,1,10);a=(t-313.6)*2*math.pi*.5;[g.line(88*math.sin(i*.5236),-88*math.cos(i*.5236),98*math.sin(i*.5236),-98*math.cos(i*.5236),INK,6) for i in range(12)];g.rect(-14,-138,28,26,RED,1,5,6);g.line(0,0,84*math.sin(a),-84*math.cos(a),RED,9);g.circle(0,0,11,INK)
        g.text(f'0:0{n}',1700,372,104,'#ffffff',al='c',ink=18,sh=(5,7))
@scene(313.15,314.3)
class Sofa:
    """a nation leans towards its television"""
    def world(s,t,r):
        r.skyc('#6a3fe0','#6a3fe0');ln=eio(pr(t,313.40,.72));f=.5+.5*noise(t*7,2);r.light(sun=(0,.25,1),sunc=(.95+.10*f,1.02+.08*f,1.18),shade=(.62,.48,.80),center=(0,.9,0),radius=5);P_box(r,T(0,-.05,0),16,.1,10,'#ff8a5c',id=250);P_box(r,T(0,2.5,-1.7),16,6,.2,'#7c4dff',id=241);[P_box(r,T(-6.5+i*1.0,2.5,-1.58),.45,6,.02,'#8f66ff',flags=NOINKI|NOSHADOW,id=241) for i in range(14)]
        for x,c in((-1.9,TEAL),(0,YEL),(1.9,PINK)):P_box(r,T(x,2.75,-1.55),.9,.7,.08,'#ffffff');P_box(r,T(x,2.75,-1.50),.74,.54,.04,c)
        P_rbox(r,T(0,.25,-.35),4.7,.44,1.25,TEAL,.12);P_rbox(r,T(0,.95,-.95),4.7,1.15,.4,'#14dcc8',.14);[P_rbox(r,T(sg*2.45,.55,-.35),.42,1.0,1.35,'#14dcc8',.14) for sg in(-1,1)]
        for i,x in enumerate((-1.62,-.55,.55,1.62)):
            k=folk([7,15,5,18][i]);bh=i==1;b=.55+.30*math.sin(i*2);h=((.34+.24*ln,.90-.12*ln,-.13),(.34+.24*ln,.90-.12*ln,.13)) if bh else ((.42+.1*ln,.72+.02*ln,-.17),(.42+.1*ln,.72+.02*ln,.17)) if i%2==0 else ((.26+.2*ln,1.22-.10*ln,-.08),(.42,.74,.17))
            o=fig(r,T(x,0,.02)@RY(-math.pi/2+.05*(1.5-i)),mood=['shock','worried','shock','worried'][i],**k,**dict(sit(.51),feet=((.50,0,-.16),(.50,0,.16)),knee=((1,1.0,-.05),(1,1.0,.05))),lean=(.05+.62*ln,0,0),hr=(0,.45*ln,0),hands=h)
            if bh:
                m=(o['handL'][:3,3]+o['handR'][:3,3])/2;r.draw(mesh('a2_pop',lambda b:(b.lathe([(0,0),(.12,0),(.17,.30),(.15,.30),(0,.26)],14,['A','A','A','B']),[b.sphere(.045,T(.10*math.cos(j*2.4)*(j%3)/2,.30+.02*(j%2),.10*math.sin(j*2.4)*(j%3)/2),'B',0,7,5) for j in range(9)])),T(m[0],m[1]-.16,m[2]),RED,'#fff3c4')
        # one piece of popcorn, waiting
        P_sphere(r,T(-.55,lerp(1.7,1.95,eo(pr(t,313.4,.3))),.38),.055,'#fff3c4')
        P_rbox(r,T(0,.22,1.45),1.9,.62,.4,'#24222b',.08);r.tube([(0,.53,1.45),(-.26,.80,1.45)],.012,INK);r.tube([(0,.53,1.45),(.26,.80,1.45)],.012,INK);k=pr(t,313.1,1.2);r.cam((lerp(-.1,.45,k),1.42,lerp(3.7,3.25,k)),(.36,1.02,0),46)
    def over(s,t,g,r):silence(g,t)
@scene(314.3,315.35)
class Ageing:
    """waiting for an answer, one strategist runs out of youth"""
    def world(s,t,r):
        flood(r,t if t<313.4 else 313.4,1.12);r.light(sun=(-.45,.7,.7),shade=(.62,.46,.72),center=(0,1.5,0),radius=3);k=ss(pr(t,314.42,.80));o=fig(r,T(0,0,-.25)@RY(-math.pi/2+.22),mood='worried' if k<.5 else 'sleepy',**dict(ENG,skin=0,hair='side',hairc=mixc('#7a3b1e','#f4f4f8',k)),hands=((.36,1.22,-.20),(.36,1.22,.20)),lean=(.06+.14*k,0,0),hr=(0,-.05-.14*k,0));H=o['head']
        if k>.02:r.draw(mesh('a2_beard',lambda b:b.lathe([(0,-1),(.03,-.92),(.075,-.62),(.115,-.25),(.125,0),(.09,.06),(0,.07)],14,'A',MATTE)),H@T(.055,-.085,0)@RZ(.12)@S(.92,.86*k,.92),'#ffffff');r.draw(mesh('a2_mous2',lambda b:(b.tube([(0,0,0),(.004,-.008,.045),(-.012,-.03,.10)],[.024,.022,.006],'A',seg=7),b.tube([(0,0,0),(.004,-.008,-.045),(-.012,-.03,-.10)],[.024,.022,.006],'A',seg=7))),H@T(.140,-.055,0)@S(min(1,k*1.6)+.001),'#ffffff')
        # cobwebs from him to the screen beside him
        P_rbox(r,T(1.02,1.50,-.05),.95,.66,.10,'#24222b',.03);P_screen(r,T(1.02,1.50,.005),.84,.54,tex('a2_wait',256,164,lambda g:(g.text('WAITING',128,74,50,YEL,al='c'),g.text('FOR ROBERT',128,120,31,'#ffffff',al='c')),NAVY),frame='#24222b',depth=.01);P_box(r,T(1.02,.95,-.05),.10,.7,.08,'#24222b')
        w=pr(t,314.62,.4);w>0 and r.draw(mesh('a2_web',web),T(.545,1.84,.02)@RZ(math.pi)@S(.66*eo(w)),flags=NOINKI|TWOSIDE)
        # a wall clock spins the years away
        P_cyl(r,T(-1.12,1.98,-.85)@RX(math.pi/2),.42,.06,'#ffffff');r.draw(mesh('a2_clkrim',lambda b:b.torus(.42,.045,None,'A',GLOSS)),T(-1.12,1.98,-.78)@RX(math.pi/2),RED);an=(t-314.3)**2*26
        for q,l,wd in((an,.33,.035),(an/12,.21,.05)):P_box(r,T(-1.12,1.98,-.765)@RZ(-q)@T(0,l/2,0),wd,l,.02,INK)
        P_box(r,T(-1.12,2.72,-.85),.04,1.1,.04,'#24222b');q=(t-314.3)/1.05;r.cam((lerp(.42,.05,q),1.72,lerp(2.75,2.15,q)),(lerp(.05,.02,q),1.62,-.2),42)
    def over(s,t,g,r):silence(g,t)
@scene(315.35,316.25)
class Pin:
    """you could hear it"""
    HIT=315.80
    def world(s,t,r):
        flood(r,313.4,1.20);r.light(sun=(-.45,.7,.7),shade=(.62,.46,.72),center=(0,1.5,.3),radius=2.2);console(r,True);u=t-s.HIT;y=1.495
        if u<0:M=T(-.30,y+.43+4.4*u*u,.86)@RZ(math.pi+.12*math.sin(u*9))
        elif u<.26:v=u/.26;M=T(-.30-.10*v,y+lerp(.43,.054,v)+.42*v*(1-v),.86)@RZ(math.pi+v*math.pi/2)
        else:M=T(-.40,y+.054,.86)@RZ(math.pi*1.5)
        r.draw(mesh('a2_pin',lambda b:(b.cyl(.007,.24,T(0,.12,0),'#d5dbe6',GLOSS,8),b.sphere(.032,None,'A',GLOSS,14,9))),M@S(1.7),PINK)
        lk=eio(pr(t,s.HIT+.03,.14))
        for i,(x,kw) in enumerate(((-.78,dict(ENG,skin=2,hair='puff',hairc='#1d1a20')),(0,ENG),(.78,dict(ENG,skin=4,hair='side',hairc='#a06a3a')))):
            tx=(-.25-x);fig(r,T(x,-.10,-.62)@RY(-math.pi/2),mood='worried' if u<0 else 'shock',**kw,hands=((.24,1.0,-.24),(.24,1.0,.24)),hr=(-.0+.45*max(-1,min(1,tx))*lk*1.,-.24*lk,0),lean=(.10+.14*lk,0,0))
        k=(t-315.35)/.9;r.cam((lerp(-.42,-.30,k),lerp(1.60,1.64,k),lerp(1.95,1.72,k)),(-.12,1.60,.2),38)
    def over(s,t,g,r):
        silence(g,t);u=t-s.HIT
        if 0<=u<.6:
            x,y,_=r.project((-.30,1.50,.86));g.text('tink',x-20,y+150-u*40,84,'#ffffff','bang','c',ink=14,a=1-ei(u/.6))
            for i in range(2):q=u*2.4-i*.3;0<q<1 and g.circle(x,y,14+q*110,None,1-q,7,'#ffffff')
@scene(316.25,316.9)
class NoComment:
    """the helmet, thinking about nothing"""
    def world(s,t,r):
        speedway(r,316.2+(t-316.2)*.12);r.light(sun=(.55,.75,.6),shade=(.58,.48,.78),center=(0,.9,0),radius=3);car(r,T(0,0,0),'FER',16,dist=316.2*70,driver='PAT',tyre='med');radiobox(r,316.2,False);k=(t-316.25)/.65;r.cam((lerp(1.42,1.22,k),lerp(1.46,1.42,k),lerp(.46,.36,k)),(.05,1.03,0),lerp(34,29,k))
    def over(s,t,g,r):silence(g,t)
@scene(316.9,317.9)
class Listen:
    """everybody on one loudspeaker"""
    def world(s,t,r):
        flood(r,t,1.12);r.light(sun=(-.45,.7,.7),shade=(.62,.46,.72),center=(0,1.6,0),radius=3);k=eo(pr(t,316.85,.35));cr=t>317.5;P_box(r,T(0,1.0,.1),.5,.72,.4,'#ffcf3a');horn(r,T(0,1.60,.10)@RY(-math.pi/2)@S(1.+(.05*math.sin(t*50) if cr else 0)),RED)
        for i,(x,z,kw) in enumerate(((-1.02,-.02,dict(ENG,skin=2,hair='puff',hairc='#1d1a20')),(1.02,-.02,ENG),(-.55,-.72,dict(ENG,skin=0,hair='short',hairc='#a06a3a')),(.55,-.72,dict(ENG,skin=4,hair='side',hairc='#6b5a4a')))):
            sg=1 if x<0 else -1;fig(r,T(x-sg*.35*(1-k),.30 if i>1 else 0,z)@RY(-math.pi/2+sg*.75),mood='worried' if not cr else 'shock',**kw,lean=(.10+.12*k,0,0),hr=(-sg*.45*0,.04,sg*.22),hands=((.20,1.58,-.30),(.30,1.05,.2)) if sg>0 else ((.30,1.05,-.2),(.20,1.58,.30)))
        q=(t-316.9)/1.0;r.cam((lerp(.5,.0,q),lerp(1.95,1.72,q),lerp(3.2,2.35,q)),(0,1.62,0),44,roll=.04*(1-q))
    def over(s,t,g,r):
        x,y,_=r.project((0,1.60,.45))
        if t>317.5:
            for i in range(3):q=((t-317.5)*2.6-i*.3);0<q<1 and g.circle(x,y,120+q*520,None,1-q,16*(1-q)+4,YEL)
trans(299.0,'whip',.34)
for c_ in [(303.0,'splash',-9),(306.0,'radio_on',-2),(309.55,'paper',-8),(313.6,'heartbeat',-6),(315.80,'clink',-4),(317.5,'static',-8)]:cue(*c_)
# ============================================================ 8. ORG CHART  317.9 - 324.5
@scene(317.9,324.5)
class OrgChart:
    """his voice drops down the org chart's pipework, then we fly back up to see who is on top"""
    PATH=[(1.3,7.80,.35),(2.35,7.55,.35),(2.62,6.8,.35),(2.62,5.6,.35),(2.62,4.4,.35),(2.62,3.3,.35),(2.35,2.72,.35),(1.7,2.55,.35),(1.15,2.40,.35),(.98,1.95,.35),(.98,1.62,.35)]
    def __init__(s):
        P=np.array(s.PATH);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=97;x=np.linspace(0,u[-1],n);C=np.stack([np.interp(x,u,P[:,j]) for j in range(3)],1)
        for _ in range(3):C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
        s.C=C;s.L=u[-1];s.x=x
    def sign(s,r,y,n,z,w,bg,fg,k,x=0.):P_screen(r,T(x,y,z),w,w*.135,tex('a2_org'+k,1024,138,lambda g:g.text(n,512,106,100,fg,al='c',maxw=960),bg),frame='#ffffff')
    def world(s,t,r):
        cyv=spline(t,[(317.7,(8.9,)),(318.55,(8.7,)),(319.35,(5.1,)),(320.1,(1.50,)),(321.12,(1.50,)),(321.62,(6.4,)),(321.98,(8.75,)),(324.7,(8.62,))])[0]
        r.skyc('#ffc21a','#ff8a3c','#ff8a3c');r.light(sun=(-.38,.30,.90),shade=(.68,.46,.62),center=(0,cyv-.5,.5),radius=8);P_box(r,T(0,5,-1.6),60,60,.2,'#ffb02e',id=241);[P_box(r,T(-14+i*2,5,-1.49),.9,60,.02,'#ffbd48',flags=NOINKI|NOSHADOW,id=241) for i in range(15)]
        # pipe, with his voice as a bulge in it (the bulge IS the pipe, so it can never be wider than it)
        sb=s.L*ss(pr(t,318.56,1.72)) if t>318.5 else -2.;R_=.125+.21*np.exp(-((s.x-sb)/.30)**2)*(sb>0)*(sb<s.L-.01)
        for i in range(0,96,8):r.tube([tuple(s.C[i+j]) for j in(0,2,4,6,8)],[R_[i+j] for j in(0,2,4,6,8)],'#ffffff',id=77)
        for y in(6.4,4.1):P_box(r,T(2.62,y,-.55),.12,.12,1.7,'#24222b');P_box(r,T(2.62,y,.35),.36,.10,.36,'#24222b') if abs(np.interp(sb,s.x,s.C[:,1])-y)>.55 or not 0<sb<s.L else None
        tb=320.28;bl=max(0,t-tb);sh=.03*math.sin(t*44)*math.exp(-bl*2.4)*(bl>0)
        # head of strategy: feels it go past
        y=4.0;pa=math.exp(-((t-319.42)/.22)**2);P_rbox(r,T(0,y-.09,-.45),4.3,.18,1.9,'#ffffff');P_box(r,T(0,y+1.2,-1.36),4.2,2.4,.12,PURPLE);s.sign(r,y+2.42,'HEAD OF STRATEGY',-1.20,3.9,INK,'#ffffff','hos')
        up=t>319.25;fig(r,T(.35+.05*math.sin(t*50)*pa,y+.22*pa,-.35)@RY(-math.pi/2+(.7 if up else 0)*eo(pr(t,319.25,.2))),mood='neutral' if not up else 'shock',**dict(CREW,skin=1,hair='bald'),hands=((.06,.70,-.34),(.06,.70,.34)) if not up else ((.10,1.66,-.22),(.10,.72,.33)),hr=(0,-.3*(t>319.55),0),sq=1+.10*pa)
        P_desk(r,T(-1.15,y,-.45)@RY(math.pi/2),1.2,.6,.72,'#ffcf3a');P_cup(r,T(-1.0,y+.74+.35*pa,-.35)@S(1.6))
        # race engineer: gets it full in the face
        P_rbox(r,T(0,-.09,-.45),4.3,.18,1.9,'#ffffff');P_box(r,T(0,1.2,-1.36),4.2,2.4,.12,BLUE);s.sign(r,2.44,'RACE ENGINEER',-1.20,3.0,INK,'#ffffff','re',-.62)
        H=T(.98,1.55,.35)@RY(math.pi)@RZ(-.05)@S(1.15*(1+.10*math.sin(t*60)*math.exp(-bl*1.6)*(bl>0)));horn(r,H,RED)
        k=eo(pr(t,tb,.14))*(1-ss(pr(t,320.95,.5))*.55);o=fig(r,T(-.75-.42*k+sh,0,.35),mood='sweat' if t<tb else 'scream' if t<320.9 else 'shock',**ENG,lean=(-.42*k,0,0),hands=((.30+.2*k,1.05+.45*k,-.24),(.30+.2*k,1.05+.45*k,.24)),feet=((.10*k,0,-.12),(-.12*k,0,.12)),hr=(0,.05,0))
        if t<tb+.05:
            for i in range(6):q=(t*1.3+rnd(i,1))%1;P_drop(r,xf(o['head'],(.15,.12-.26*q,(rnd(i,3)-.5)*.2)),.06,'#9fe6ff')
        for i in range(12):   # all of his sweat leaves at once
            q=bl*1.3-rnd(i,4)*.15;0<q<1.2 and P_drop(r,(-1.0-q*(1.2+1.2*rnd(i)),1.7+q*(.9*rnd(i,2))-q*q*1.2,.35+(rnd(i,3)-.5)*q*1.6),.13,'#9fe6ff')
        for i in range(5):   # sound rings
            q=(bl*1.9-i*.2);0<q<1 and r.draw(mesh('a2_sring',lambda b:b.torus(1,.055,RZ(math.pi/2),'A',0,30,7)),T(.42-q*.62,1.60,.35)@RY(-.75)@S(1-.7*q,.36+q*.42,.36+q*.42),YEL if i%2 else '#ffffff')
        # the top
        y=8.0;P_rbox(r,T(0,y-.12,.6),4.9,.24,6.6,RED);s.sign(r,y-.46,'TEAM PRINCIPAL',3.94,4.4,YEL,INK,'tp')
        r.draw(mesh('a2_burst2',_burstm),T(0,y+1.1,-1.46)@RZ(t*.2),'#ffdf70',flags=NOSHADOW|NOINKI,id=241)
        go=max(0,t-323.62);cz=go*go*16;car(r,T(-3.6*go,y+go*go*1.2,.4+cz)@RY(-math.pi/2-.30*min(1,go*3))@RZ(min(.35,go*.9)),'FER',16,dist=go*50,driver='PAT',tyre='med')
        if go>0:
            for i in range(9):q=go*1.4-i*.04;0<q<1.2 and P_smoke(r,((-1 if i%2 else 1)*(1+q),y+.3+q,-1.2-q*.3+rnd(i)*.6),.4+q*.7,'#ffffff',i)
        z=spline(t,[(317.7,(9.6,)),(318.6,(9.0,)),(319.4,(8.0,)),(320.2,(5.6,)),(321.1,(5.0,)),(321.7,(8.6,)),(322.0,(8.9,)),(323.4,(8.2,)),(324.6,(8.9,))])[0];x=spline(t,[(317.7,(3.0,)),(318.6,(2.4,)),(319.4,(1.0,)),(320.2,(.5,)),(321.1,(.2,)),(322.0,(2.2,)),(323.5,(1.6,)),(324.6,(2.0,))])[0]
        r.cam((x,cyv+.35,z),(lerp(.25,0,pr(t,321.1,.8)) if t>320 else .25,cyv-.35,0),46,roll=sh*.7)
    def over(s,t,g,r):
        if 321.95<t<323.42:g.slab("I'M YOUR BOSS.",960,205,150,'#ffffff',stampk(t,321.95),-4)
        if t>323.44:g.slab("I'M BOXING NOW.",960,205,150,YEL,stampk(t,323.44),3)
trans(317.9,'slide',.3,dir='d')
nocap(321.88,324.6)
for c_ in [(320.30,'boom',-10),(321.97,'thud',0),(323.62,'engine_rev',-3)]:cue(*c_)
# ============================================================ 9. HARDS + THE FORM  324.5 - 330.2
@scene(324.5,330.2)
class Hards:
    """crew change tyres; the paperwork has one line that matters"""
    def world(s,t,r):
        r.skyc('#7c4dff','#ffb3d9');r.light(sun=(-.4,.75,.55),shade=(.56,.46,.80),center=(0,.6,0),radius=8);P_box(r,T(0,-.05,0),60,.1,30,'#8f86d8',id=250);P_box(r,T(0,2.4,-5),30,4.8,.3,RED);P_box(r,T(0,4.1,-4.82),30,.5,.05,'#ffffff')
        for i in range(-3,4):P_box(r,T(i*4.2,1.5,-4.83),2.8,3.0,.04,'#4a1622')
        for z in(-1.7,1.7):P_box(r,T(0,.008,z),8,.012,.12,YEL,flags=NOINKI|NOSHADOW,id=250)
        ar=1-eo(pr(t,324.4,.55));x=-16*ar;out=max(0,t-330.0);x+=out*out*60;on=t>325.55;dn=t>325.2
        up=.16*eo(pr(t,325.0,.12))*(1-ei(pr(t,325.95,.12)));M=T(x,up,0);car(r,M,'FER',16,dist=x*2,tyre='hard' if on else 'med',wheels=(1,1,1,1) if (t<325.12 or on) else (0,0,0,0),driver='PAT')
        # per corner: one man takes the old tyre off, the other puts the new one on; both keep their hands on it
        k0=eo(pr(t,325.12,.26));k1=eio(pr(t,325.22,.32));bk=eio(pr(t,325.62,.45));fr=t>326.35;WM=lambda:mesh('wheelR',lambda b:kit._wheel(b,.42))
        for wx,wz,sg in((1.8,.8,1),(1.8,-.8,-1),(-1.8,.76,1),(-1.8,-.76,-1)):
            ox,oz=wx-.52*k0,wz+sg*1.05*k0;nx_,nz=wx+.52*(1-k1),wz+sg*1.05*(1-k1);F=math.pi/2 if sg>0 else -math.pi/2
            if 325.12<=t:r.draw(WM(),T(ox,.43+up*(1-k0),oz),'#ffffff','#30303a',YEL)
            if t<325.55:r.draw(WM(),T(nx_,.43+up*k1,nz),'#ffffff','#30303a','#ffffff')
            for q in(0,1):
                px,pz=(ox,oz) if q==0 else (nx_,nz+sg*.55*bk);px+=(-.36*(1-k0) if q==0 else .36*k1);ho=q==0 or t<325.62;lk=(-.55 if (q==0)==(sg>0) else .55)*0
                M_=T(px,0,pz+sg*.82)@RY(F);wk=t>325.0 and t<325.62;dx=((ox if q==0 else nx_)-px)*(1 if sg>0 else -1);jt=.02*math.sin(t*40+q+wx)*wk
                hd=((.60,.50+jt,dx-.36),(.60,.50-jt,dx+.36)) if ho else ((.30,.86,-.2),(.30,.86,.2))
                fig(r,M_,'race',RED,'#ffffff',head=dict(shell='#ffffff',trim=RED,stripe=RED,visor='#20202a',glint='#7fe9ff'),glove='#24222b',hip=(-.05,.52+.20*(bk if q else 0),0),feet=((.14,0,-.17),(-.34,0,.14)),lean=(.34-.22*(bk if q else 0),0,0),hands=hd,hr=(0,.25*fr,0))
        # marshal nods
        for i in range(5):fig(r,T(-5.6+i*2.8,0,-3.9)@RY(-math.pi/2),mood=['shock','worried','shock','worried','shock'][i] if t>326.9 else 'neutral',**dict(CREW,skin=i,hair=['short','puff','bald','side','long'][i]),headset='#24222b',hr=(0,.18*math.sin(t*9+i)*(t>329.6),0))
        r.cam(spline(t,[(324.4,(6.6,1.9,3.6)),(325.6,(5.6,1.7,2.4)),(326.6,(4.2,1.5,1.0)),(328.6,(3.3,1.42,.65)),(330.3,(3.0,1.4,.6))]),spline(t,[(324.4,(-.6,.7,0)),(325.6,(.2,.7,-.2)),(326.6,(0,1.0,-.9)),(328.6,(0,1.02,-.82)),(330.3,(0,1.02,-.75))]),keys(t,[(324.4,46),(326.6,44),(330,40)]))
    def over(s,t,g,r):
        if 325.5<t<326.5:g.slab('HARDS',960,230,190,'#ffffff',stampk(t,325.5),-5)
        if t>326.45:
            k=back(pr(t,326.45,.35));X,Y=1140,70+(1-k)*900
            with g.at(X,Y,1,2.2):
                g.rect(-24,-14,730,860,'#8a4f2a',1,20,8,sh=14);g.rect(0,30,682,790,'#fffdf5',1,6,5);g.rect(230,-34,220,76,'#c9ccd8',1,14,7);g.text('PIT STOP REQUEST FORM',341,112,46,RED,al='c',maxw=620);g.line(30,136,652,136,INK,5)
                for i,(a,b) in enumerate((('LAP','18'),('TYRES','HARD'),('REQUESTED BY','ME'),('APPROVED BY','ALSO ME'))):y=204+i*74;g.text(a,36,y,40,GREY,'bar9');g.text(b,650,y,46,INK,al='r');g.line(36,y+18,650,y+18,'#d8cdb4',4)
                g.text('REASON:',36,516,46,RED);w=[('BECAUSE',326.94),("I'M",327.64),('BATMAN.',328.75)];g.rect(30,540,622,236,'#fff2b8',1,8,5)
                for i,(q,t0) in enumerate(w):
                    if t>t0:n=int(pr(t,t0,.22)*len(q)+.99);g.text(q[:n],[52,470,52][i],[634,634,748][i],[92,92,118][i],INK,'black','l',maxw=[400,165,580][i])
                if t>329.68:g.stamp("I'M BATMAN.",345,330,92,GREEN,stampk(t,329.68),-12)
trans(324.5,'whip',.3,dir=1)
for c_ in [(325.15,'impact_gun',0),(327.0,'typewriter',-4),(329.7,'stamp',0)]:cue(*c_)

# ============================================================ 10. UNDERCUT  330.2 - 338.5
def _swheel(b):
    n=36;P=[]
    for i in range(n):a=2*math.pi*i/n;c,q=math.cos(a),math.sin(a);P.append((1.02*math.copysign(abs(c)**.55,c),.60*math.copysign(abs(q)**.62,q)))
    b.extrude(P,.16,T(0,0,-.08),'#2b2933',GLOSS)
    for sg in(-1,1):b.tube([(sg*1.0,.42,0),(sg*1.18,.2,.03),(sg*1.2,-.2,.03),(sg*1.02,-.46,0)],[.13,.16,.16,.13],'#17151d',MATTE,seg=10);b.box(.34,.12,.03,T(sg*.72,.50,.09),RED)
    b.box(.98,.60,.05,T(0,.16,.095),'#0f0d14',0,.02)
    for i,(x,y,c) in enumerate([(-.78,.24,YEL),(-.78,-.02,BLUE),(-.70,-.28,GREEN),(.78,.24,ORANGE),(.70,-.28,PINK),(-.38,-.36,'#ffffff'),(.38,-.36,TEAL)]):b.cyl(.075,.09,T(x,y,.12)@RX(math.pi/2),c,GLOSS,14)
def swheel(r,M,tx=None,glow=True):
    r.draw(mesh('a2_swheel',_swheel),M)
    if tx is not None:P_screen(r,M@T(0,.16,.135),.92,.54,tx,frame='#0f0d14',depth=.01,glow=glow)
def garages(r,x0,x1,z,sg=1):
    """row of open pit garages along x, fronts at z, facing -sg*z"""
    for i in range(int((x1-x0)//6)):
        x=x0+i*6+3;c=[RED,'#1b2350','#d3d9df',ORANGE,TEAL][i%5];P_box(r,T(x,2.1,z+sg*2.6),5.96,4.2,5,c);P_box(r,T(x,1.55,z+sg*.08),4.4,3.1,.06,'#2a2438');P_box(r,T(x,3.75,z+sg*.05),5.96,.5,.12,'#ffffff')
@scene(330.2,333.55)
class Cockpit:
    """first person, still in the pit box: his own strategist, his own engineer, his own boss. Button. Gone."""
    def world(s,t,r):
        u=max(0,t-332.24);d=5*u+13*u*u;r.skyc('#7c4dff','#ffb3d9');r.light(sun=(-.45,.8,.45),shade=(.58,.50,.78),center=(0,1,0),radius=7);r.fog('#ffc0d8',170,.7);ground(r,'#8bd96f',-.12)
        P_box(r,T(0,-.05,-60),9.6,.1,190,'#8f86d8',id=250);P_box(r,T(-12.5,-.05,-60),12,.1,190,ASPH,id=251);z0=d%6
        for i in range(30):z=8-i*6+z0;P_box(r,T(-3.6,.008,z),.14,.012,3,'#ffffff',flags=NOINKI|NOSHADOW,id=250);P_box(r,T(-5.4,.32,z),.35,.64,5.94,[RED,'#ffffff'][(i-int(d//6))%2]);P_box(r,T(-19.2,.03,z),1.2,.1,5.94,[RED,'#ffffff'][(i-int(d//6))%2],id=251)
        for i in range(-2,20):
            z=8-i*6+d;c=['#d3d9df',RED,RED,'#1b2350',ORANGE,TEAL,'#0f6b5c'][(i+2)%7]
            if -115<z<12:P_box(r,T(8.4,2.1,z),6,4.2,5.96,c);P_box(r,T(5.36,1.55,z),.08,3.1,4.4,'#2a2438');P_box(r,T(5.32,3.75,z),.12,.5,5.96,'#ffffff')
        for i in range(4):P_stand(r,T(-30,0,10-i*30+d%30)@RY(math.pi/2)@S(.9),t=t,seed=i)
        # pit exit light and the open track beyond it
        ze=-44+d;P_box(r,T(0,5.4,ze),10.4,.5,.5,'#24222b');[P_box(r,T(x,2.7,ze),.35,5.4,.35,'#24222b') for x in(-5,5)];P_screen(r,T(0,5.4,ze+.3),7.4,1.2,tex('a2_pex',1024,166,lambda g:g.text('PIT EXIT',512,132,140,INK,al='c'),GREEN),frame=INK)
        # the two he is after go past on the other side of the wall, on worn yellows
        for i,(tm,n,dr) in enumerate((('RBR',3,'VER'),('MER',12,'ANT'))):z=10-44*(t-330.45-i*.55);-150<z<14 and car(r,T(-9.0-1.6*(1-i),0,z+d*.3)@RY(math.pi/2),tm,n,dist=t*58,driver=dr,tyre='med')
        # crew chief with a board he no longer decides about
        g_=t>332.2;ex=eo(pr(t,332.2,.3));px=1.95+.95*ex;f=fig(r,T(px,0,-4.3+d)@RY(-math.pi/2-.10),mood='worried' if not g_ else 'shock',**dict(CREW,skin=0,hair='side'),headset='#24222b',hands=((.42,1.25,-.12),(.42,1.02,-.06)),lean=(-.15*ex,0,0));h=(f['handL'][:3,3]+f['handR'][:3,3])/2;q=lerp(0,1.0,ex);a=np.array([-math.cos(q),math.sin(q),0]);e=h+a*lerp(1.35,1.12,ex);r.tube([h-a*.2,e],.03,'#ffd98a');P_cyl(r,T(*e)@RX(math.pi/2),.42,.05,'#ffffff');P_board(r,T(e[0],e[1],e[2]+.062),.78,.78,tex('a2_lol'+str(g_),256,256,lambda g:(g.circle(128,128,124,GREEN if g_ else RED),g.text('GO' if g_ else 'WAIT',128,164 if g_ else 154,120 if g_ else 78,'#ffffff',al='c'))),ds=False)
        # his car body in first person: nose, halo post, wheels
        car(r,T(0,0,1.0)@RY(math.pi/2),'FER',16,dist=d,driver=None,tyre='hard');pr_=pr(t,332.02,.12)*(1-pr(t,332.35,.25))
        def scr(g):
            g.fill('#12305a');rows=[('STRATEGIST',330.75),('ENGINEER',331.2),('BOSS',331.6)]
            for i,(a,t0) in enumerate(rows):
                y=84+i*92;g.text(a,30,y,64,'#ffffff','bar9');t>t0 and g.text('ME',482,y,74,YEL,al='r')
            done=t>332.16;g.rect(20,286,472,84,GREEN if done else '#24457a',1,10);g.text('UNDERCUT' if done else 'READY?',256,350,64,INK if done else '#ffffff',al='c')
        W=T(.0,1.12,.05)@RX(-.38)@S(.42);swheel(r,W,texlive('a2_wscr',512,384,scr))
        # gloved hands on the grips, right one goes for the big red button
        r.draw(mesh('a2_bigbtn',lambda b:(b.cyl(.17,.08,T(0,0,.03)@RX(math.pi/2),YEL,GLOSS,20),b.cyl(.125,.1,T(0,0,.09)@RX(math.pi/2),RED,GLOSS,20))),W@T(.80,.02,.10-.03*pr_))
        k=eio(pr(t,331.6,.4))*(1-eio(pr(t,332.4,.3)));gl='#22222a'
        for sg in(-1,1):
            tg=np.array([sg*1.2,-.12,.12]) if sg<0 else np.array([lerp(1.2,.86,k),lerp(-.12,-.02,k),lerp(.12,.33-.09*pr_,k)]);h=xf(W,tg);el=np.array([sg*.62,.72,1.25]);r.tube([el,(el+h)/2+[sg*.06,-.04,0],h],[.13,.11,.085],RED,id=60+sg);H=T(*h);r.draw(mesh('a2_glove',lambda b:(b.sphere(.1,S(1,.9,.9),'A',MATTE,14,9),b.tube([(0,.02,-.03),(-.03,.09,-.06)],.035,'A',MATTE,seg=8),[b.tube([(x,.05,-.05),(x,.03,-.12),(x*.9,-.04,-.13)],.032,'A',MATTE,seg=8) for x in(-.06,0,.06)])),H,gl,id=60+sg)
        sq=ei(min(1,u*2))*.10;r.cam(spline(t,[(330.1,(0,1.78,1.55)),(331.9,(.10,1.62,1.18)),(332.3,(.02,1.72,1.30)),(333.6,(0,1.75,1.45))]),spline(t,[(330.1,(0,1.22,-2)),(331.9,(.08,1.04,-1)),(332.4,(0,.92,-3)),(333.6,(0,.95,-3))]),48+sq*80,roll=.012*math.sin(t*30)*(u>0)*math.exp(-u))
    def over(s,t,g,r):
        if 332.2<t<332.5:g.speed(960,480,t,34,'#ffffff',.7,460)
@scene(333.55,337.2)
class Undercut:
    """one flat map of one idea: they stop, he does not. Track on top, wall, pit lane below."""
    def pat(s,t):return -15+36*(t-333.55)
    ANT=[(333.4,(-2,)),(333.55,(3,)),(333.95,(17,)),(334.55,(38,)),(335.55,(38,)),(336.2,(48,)),(336.8,(68,)),(337.4,(90,))]
    VER=[(333.4,(7,)),(333.55,(12,)),(333.95,(26,)),(334.5,(50,)),(335.0,(71,)),(336.1,(71,)),(336.5,(80,)),(336.9,(95,)),(337.4,(112,))]
    def rx(s,K,t):return spline(t,K)[0]
    def rz(s,x):return keys(x,[(4,-3.0),(33,4.3),(92,4.3),(114,-3.4)])
    def world(s,t,r):
        X=s.pat(t);cx=X+keys(t,[(333.5,12.5),(334.3,10.5),(335.0,5),(335.9,4),(337.2,-9)]);r.skyc('#18c9a4','#18c9a4');r.light(sun=(-.35,.85,-.35),shade=(.60,.52,.78),center=(cx,0,0),radius=24);r.fog('#18c9a4',900,.1);r.toon(inkdist=170,cell=8)
        P_box(r,T(cx,-.06,-40),180,.1,67.0,'#1fc79a',id=249);P_box(r,T(50,-.055,0),260,.1,13.2,ASPH,id=250);P_box(r,T(62,-.045,4.4),60+0,.1,4.8,'#8f86d8',id=250)
        n=int(cx//4)
        for i in range(n-10,n+11):P_box(r,T(i*4+2,.03,-7.0),3.96,.12,.9,[RED,'#ffffff'][i%2],id=251)
        for i in range(n-10,n+11):P_box(r,T(i*4,.005,-3.0),1.9,.012,.16,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        P_box(r,T(-41,-.05,9),90,.14,5,'#1fc79a',id=249);P_box(r,T(155,-.05,9),90,.14,5,'#1fc79a',id=249)
        # wall between track and pit lane
        for i in range(14):P_box(r,T(36+i*4+2-.0,.45,.75),3.96,.9,.45,[RED,'#ffffff'][i%2])
        # painted labels
        for x in(52,88):P_board(r,T(x,.012,4.4)@RX(-math.pi/2),7.6,1.5,tex('a2_pl_',768,152,lambda g:g.text('PIT LANE',384,124,136,'#ffffff',al='c')))
        for i in range(12):   # garage roofs
            x=33+i*6+3;c=[RED,'#1b2350','#d3d9df',ORANGE,TEAL,YEL][i%6];P_box(r,T(x,1.6,10.2),5.96,3.2,5.4,c);P_box(r,T(x,3.25,10.2),2.4,.2,2.4,light(c,.35))
        for i in range(n-9,n+10):P_blossom(r,T(i*5+rnd(i)*2,0,-12.5-rnd(i,2)*5)@S(1.3+rnd(i,3)*.5),['#2fd06a','#19a86a','#7ce05a'][i%3])
        for K,tm,nm,dr,x0 in((s.ANT,'MER',12,'ANT',38),(s.VER,'RBR',3,'VER',71)):
            x=s.rx(K,t);h=math.atan2(-(s.rz(x+.6)-s.rz(x-.6)),1.2);t0=334.6 if dr=='ANT' else 335.0;t1=335.55 if dr=='ANT' else 336.1;stp=t0<t<t1;nw=t>(t0+t1)/2
            jk=.18*pr(t,t0,.08)*(1-pr(t,t1-.08,.08));car(r,T(x,jk,s.rz(x))@RY(h),tm,nm,dist=x*2.3,driver=dr,tyre='hard' if nw else 'med')
            cc={'ANT':('#d3d9df','#12c6b4'),'VER':('#1b2350','#e0303a')}[dr]
            for wx in(1.8,-1.8):
                for sg in(-1,1):b=.06*math.sin(t*38+wx+sg)*stp;fig(r,T(x0+wx,0,4.3+sg*(1.75+(0 if t<t1-.05 else 0)))@RY(math.pi/2 if sg>0 else -math.pi/2),'race',cc[0],cc[1],head=dict(shell='#ffffff',trim=cc[1],stripe=cc[1],visor='#20202a',glint='#7fe9ff'),glove='#24222b',hip=(-.05,.55,0),lean=(.40,0,0),feet=((.12,0,-.16),(-.34,0,.14)),hands=((.50,.55+b,-.16),(.50,.55-b,.16)))
        car(r,T(X,0,-3.0),'FER',16,dist=X*2,driver='PAT',tyre='hard')
        for i in range(9):q=(t*2.6+i/9)%1;P_smoke(r,(X-3.1-q*6.5,.3+q*.4,-3+(-.75 if i%2 else .75)),.22+q*.5*(1-q*.4),'#ffffff',i)
        q=cl((t-333.55)/3.6);r.cam((cx-1.5,lerp(21.5,19.0,q),lerp(10.5,14.0,q)),(cx,0,-2.4),43.5,roll=.02)
    def over(s,t,g,r):
        rows=[('PAT',RED),('ANT',TEAL),('VER','#3b5bff')];a=eio(pr(t,335.0,.3));b=eio(pr(t,335.9,.3));pos={'PAT':2-a-b,'ANT':1+a,'VER':0+b};k=eo5(pr(t,333.6,.35))
        with g.at(1500+(1-k)*500,110):
            for c,cc in rows[::-1]:
                y=pos[c]*96;p=c=='PAT';g.rect(0,y,360,86,YEL if p else CREAM,1,8,7,sh=8);g.rect(0,y,18,86,cc,1,4);g.text(f'P{int(round(pos[c]))+1}',46,y+62,54);g.text(c,340,y+62,56,al='r')
        # tags ride with the cars
        def tag(x,z,tx,c,k_,dy=-86,tc=INK):
            if k_<=0:return
            p=r.project((x,1.2,z));w=g.tw(tx,46,'bar9')+44
            with g.at(p[0],p[1]+dy,k_):g.poly([(-16,24),(16,24),(0,50)],INK);g.rect(-w/2,-34,w,62,c,1,12,6,sh=6);g.text(tx,0,13,46,tc,'bar9','c')
        xa,xv=s.rx(s.ANT,t),s.rx(s.VER,t)
        tag(s.pat(t),-3,'FRESH TYRES' if t<334.75 else 'PAT',YEL,back(pr(t,333.7,.2)))
        tag(xa,s.rz(xa),'ANT: OLD TYRES' if t<334.45 else 'ANT: PIT STOP' if t<335.55 else 'ANT',TEAL,back(pr(t,333.8,.2)),dy=-96 if t<334.0 else -86)
        tag(xv,s.rz(xv),'VER: PIT STOP' if t<336.1 else 'VER','#8fa8ff',back(pr(t,334.3,.2)))
@scene(337.2,338.5)
class Flag:
    """chequered line, seen from the grass; the other two are the small things behind him"""
    def world(s,t,r):
        X=(t-337.5)*30;r.skyc('#ff7a4a','#ffe6a8');r.light(sun=(.55,.75,.5),shade=(.60,.46,.74),center=(2,0,0),radius=11);r.fog('#ffe0a8',220,.7);ground(r,'#8bd96f',-.12);P_box(r,T(0,-.05,0),320,.1,12,ASPH,id=250)
        for i in range(-30,20):P_box(r,T(i*4+2,.03,6.5),3.96,.12,1.0,[RED,'#ffffff'][i%2],id=251);P_box(r,T(i*4+2,.03,-6.5),3.96,.12,1.0,[RED,'#ffffff'][i%2],id=251)
        for i in range(3):
            for j in range(10):P_box(r,T(i*1.2,.006,-5.4+j*1.2),1.2,.02,1.2,['#ffffff',INK][(i+j)%2],flags=NOSHADOW|NOINKI,id=252)
        for i in range(-5,3):P_stand(r,T(i*24,0,-14),t=t,seed=i+5,w=23)
        P_box(r,T(1.2,6.2,0),.5,1.3,14.2,RED);[P_box(r,T(1.2,3.1,z),.5,6.2,.5,RED) for z in(-7.4,7.4)];P_screen(r,T(1.5,6.2,0)@RY(math.pi/2),13.0,.9,tex('a2_fin',1024,72,lambda g:[g.rect(i*36,j*36,36,36,['#ffffff',INK][(i+j)%2]) for i in range(29) for j in range(2)] and None),frame='#ffffff')
        car(r,T(X,0,.4),'FER',16,dist=X*2,driver='PAT',tyre='hard');car(r,T(X-24,0,-1.8),'RBR',3,dist=X*2,driver='VER',tyre='hard');car(r,T(X-34,0,1.6),'MER',12,dist=X*2,driver='ANT',tyre='hard')
        for i in range(10):q=(t*2.6+i/10)%1;P_smoke(r,(X-3.1-q*5,.3+q*.5,.4+(-.75 if i%2 else .75)),.2+q*.5,'#fff4df',i)
        # flag man on the wall side
        f=fig(r,T(3.2,.0,-7.6)@RY(-math.pi/2+.5),mood='scream' if t>337.5 else 'happy',**dict(CREW,c1='#3b4a8a',legs='#2a3564'),hands=((.1,.72,-.34),(.30,1.72,.30)));h=f['handR'][:3,3];w=math.sin(t*13);r.tube([h-[0,.2,0],h+[.0+.25*w,1.25,.15]],.03,'#ffd98a');P_board(r,T(h[0]+.75+.25*w,h[1]+.85,h[2]+.15)@RY(.3*w)@RZ(-.15*w),1.3,.9,tex('a2_chq',256,176,lambda g:[g.rect(i*43,j*44,43,44,['#ffffff',INK][(i+j)%2]) for i in range(6) for j in range(4)] and None))
        confetti(r,t,337.5,(3,4,-5),50,6,6,9,wide=16);k=(t-337.2)/1.3;r.cam((lerp(8.5,10.5,k)+max(0,X)*.80,lerp(1.0,1.5,k),lerp(4.8,5.8,k)),(lerp(-6,1.5,ss(k*1.3))+max(0,X)*.80,1.35,-.6),48,roll=.05)
    def over(s,t,g,r):
        if t>337.45:g.slab('P1',370,330,300,YEL,stampk(t,337.48),-7)
trans(330.2,'zoom',.3,x=640,y=430);trans(333.55,'flash',.2)
for c_ in [(332.05,'click',2),(332.28,'engine_rev',-6),(334.62,'impact_gun',-8),(337.5,'crowd',-6)]:cue(*c_)
# ============================================================ 11. FIRST WIN  338.5 - 343.1
@scene(338.5,343.1)
class FirstWin:
    """everyone drowns him in champagne; the helmet has a windscreen wiper"""
    def world(s,t,r):
        r.skyc('#5a2fd8','#ff6fae');r.light(sun=(-.4,.65,.75),sunc=(1.1,1.02,1.0),shade=(.52,.42,.82),rim=.18,rimc=(1,.8,.4),center=(0,1.6,0),radius=8);r.fog('#ff6fae',140,.6);P_box(r,T(0,-.05,0),60,.1,40,'#ffc93c',id=250)
        for i in range(-2,3):pagoda(r,T(i*10,0,-20)@S(1.5),'#e8453a')
        # fireworks
        for i in range(6):
            t0=338.75+i*.62;u=(t-t0)
            if 0<u<1.5:
                cx,cy=-9+rnd(i)*18,7.5+rnd(i,2)*3
                for q in range(18):a=q/18*6.283;R_=3.6*eo(u/1.2);r.draw(mesh('a2_spark',lambda b:b.sphere(1,None,'A',EMIS,8,6)),T(cx+math.cos(a)*R_,cy+math.sin(a)*R_-u*u*.7,-13)@S(.20*(1-u/1.5)),[YEL,'#7fe9ff','#ffffff',PINK][i%4])
        for x,h,c,n in((0,1.5,YEL,'1'),(-2.3,1.0,'#d5dbe6','2'),(2.3,.7,'#e08a4a','3')):P_rbox(r,T(x,h/2,0),2.1,h,1.9,c,.05);P_board(r,T(x,h*.5,.965),h*.85,h*.85,tex('a2_pn'+n,256,256,lambda g,n=n:g.text(n,128,210,230,INK,al='c')))
        o=rob(r,T(0,1.5,0)@RY(-math.pi/2),'race',hands=((.08,.72,-.34),(.30,1.0,.52)),hr=(0,0,0));h=o['handR'][:3,3];P_troph(r,T(h[0]-.02,h[1]+.03,h[2]+.02)@S(1.0),YEL)
        # wiper on the visor
        H=o['head'];w=math.sin((t-341.15)*8.5)*.75 if t>341.15 else -.75
        k=pop(t,340.95,.25)
        if k>0:P=H@T(.226,-.045,0)@RX(w*1.15);r.draw(mesh('a2_wiper',lambda b:(b.box(.016,.155,.020,T(0,.085,0),'#ffffff',0,.004),b.sphere(.019,None,RED,0,10,7))),P@S(1,k,1))
        # champagne from both sides: bottle held out on the inner side, spray leaves away from their own faces
        sp=pr(t,338.9,.25)*(1-pr(t,341.0,.5))
        for sg,kw,x,y in((-1,ANT_,-2.3,1.0),(1,VER_,2.3,.7)):
            iz=lambda q:q*sg;hs=[(.40,1.06,iz(.46)),(.36,.93,iz(.22))];hs=hs if sg<0 else hs[::-1]
            f=fig(r,T(x,y,0)@RY(-math.pi/2-sg*.42),mood='happy' if t<341.2 else 'shock',**kw,hands=tuple(hs),hr=(sg*.35,.16,0));A_=(f['handL'][:3,3]+f['handR'][:3,3])/2;E_=np.array([sg*.20,3.22,.16]);up_=np.array([0,1.15,0]);d=(E_-A_)+up_;d/=np.linalg.norm(d);B=T(*A_)@look((0,0,0),d)@RZ(-math.pi/2);r.draw(mesh('a2_champ',lambda b:b.lathe([(0,-.22),(.075,-.22),(.08,.06),(.03,.2),(.03,.34),(0,.34)],12,['A','A','A','B','B'],GLOSS)),B,'#1f8a4d',YEL);N_=A_+d*.36
            if sp>0:
                for i in range(26):
                    q=(t*2.0+i/26)%1;c_=int(t*2.0+i/26);p=N_+(E_-N_)*q+up_*q*(1-q);w_=.16*q;P_sphere(r,T(p[0]+(rnd(i,c_)-.5)*w_,p[1]+(rnd(i,2)-.5)*w_,p[2]+(rnd(i,3)-.5)*w_),(.030+.055*q)*sp,['#fff6d6','#ffffff'][i%2],flags=NOSHADOW)
        # the race engineer edges in from the right, still wearing the duck
        if t>341.5:
            q=eo(pr(t,341.55,.42));ex=lerp(2.75,.92,q);f=fig(r,T(ex,1.5,.42)@RY(-math.pi/2-.42),mood='worried' if t<341.86 else ('scream' if t<342.5 and int(t*8)%2 else 'worried') if t<342.75 else 'grin',**ENG,hands=((.44,1.20+.03*math.sin(t*9),-.22),(.10,.74,.34)),hr=(.25,.05,0));hn=f['handL'][:3,3];r.tube([hn+[0,.03,.03],hn+[0,.145,.04]],.027,SKIN_ENG);duck(r,xf(f['head'],(-.02,.222,0)),-math.pi/2-.3,t,.40)
        for i in range(12):  # foam on the helmet, wiped away
            a=rnd(i,1)*2.4-1.2;k=pr(t,339.2+i*.08,.3)*(1-pr(t,341.4+.05*i,.3))
            if k>0:P_sphere(r,xf(H,(.215*math.cos(a),.0+.12*(rnd(i,2)-.3),.2*math.sin(a))) if 0 else T(*xf(H,(.215*math.cos(a),.12*(rnd(i,2)-.35),.2*math.sin(a)))),.075*k,'#fffbe8',flags=NOSHADOW)
        for i in range(7):fig(r,T(-4.8+i*1.6,0,2.5+.2*(i%2))@RY(math.pi/2),mood='happy',**dict(CREW,skin=i%5,hair=['short','puff','bald','side'][i%4]),hands=((.15,1.75+.12*math.sin(t*9+i),-.36),(.15,1.75+.12*math.sin(t*9+i+1),.36)),sq=1+.05*math.sin(t*9+i))
        confetti(r,t,338.6,(0,3,-1.6),70,6,7,11,wide=14)
        r.cam(spline(t,[(338.4,(-3.2,1.5,7.6)),(339.8,(-1.0,2.0,6.2)),(341.2,(.5,2.95,3.5)),(343.2,(.42,3.12,2.75))]),spline(t,[(338.4,(0,2.6,0)),(339.8,(0,2.5,0)),(341.2,(.05,2.95,0)),(343.2,(.28,3.10,0))]),44)
    def over(s,t,g,r):
        g.standings(t,338.7,341.25,5,top=8,y=110,w=340,x=1530)
        if 338.95<t<341.2:g.slab('FIRST WIN',430,250,110,YEL,min(1.4,stampk(t,339.0))*(1-pr(t,341.0,.2)),-6)
        if t>341.86:
            q=r.project((.80,3.02,.60));bx,by=830,130;g.bubble('So... you got this.',bx,by,62,back(pr(t,341.86,.2)),(q[0]-120-bx,q[1]-by-90),maxw=600)
trans(338.5,'dots',.44)
cue(338.7,'fireworks',-3);cue(339.0,'champagne',-2);

# ============================================================ 12. MIAMI POSTCARD  343.1 - 345.9
@scene(343.1,345.9)
class Miami:
    """fly through the postcard"""
    def __init__(s):
        def fr(b):
            o=[(-6.4,-4.0),(6.4,-4.0),(6.4,4.0),(-6.4,4.0)];h=[(-5.7,-2.9),(5.7,-2.9),(5.7,3.3),(-5.7,3.3)];b.extrude(o,.12,T(0,0,-.06),'#fffdf5',0,[h],'#d8cdb4')
        s.f=mesh('a2_pcard',fr)
        def fl(b):
            b.sphere(.42,T(0,1.35,0)@S(1.35,.85,.8),'A',0,14,9);b.tube([(.42,1.45,0),(.75,1.75,0),(.55,2.15,0),(.72,2.5,0)],[.12,.09,.08,.09],'A');b.tube([(-.05,1.1,0),(0,.0,0)],.035,'#ff8a5c');b.tube([(.05,1.1,.1),(.3,.65,.1),(.02,.55,.1)],.035,'#ff8a5c');b.cyl(.16,.5,T(-.6,1.42,0)@RZ(1.3),'B',0,8,0)
        s.fl=mesh('a2_flam',fl)
    def world(s,t,r):
        r.skyc('#12c6d8','#ff9ed0');r.light(sun=(-.5,.7,.5),shade=(.62,.48,.82),center=(0,1,-8),radius=13);r.fog('#ffb3dc',260,.7);ground(r,'#ffe0a8',-.02);P_box(r,T(0,-.01,-13),200,.04,9.5,'#5b5a78',id=250);P_box(r,T(0,-.0,-70),400,.06,60,'#18d0d8',flags=MATTEI,id=251)
        for i in range(-12,12):P_box(r,T(i*2.4,.03,-8.0),2.38,.08,.6,['#12c6b4','#ff5d8f'][i%2],id=250)
        r.draw(s.f,T(0,3.2,0)@RZ(.02*math.sin(t*3)));
        for i in range(12):sg=1 if i%2 else -1;P_palm(r,T(sg*((6.6 if i%3 else 11.2)+(i//2)*3.0),0,-6.2 if i%3 else -18.5)@RY(i*1.3)@RZ(.05*math.sin(t*2+i))@S(1.0+.25*rnd(i)),['#2fc47a','#1fa878'][i%2],'#c98a5e')
        P_board(r,T(0,3.6,-20)@S(1),17,6.2,tex('a2_mia',1024,374,lambda g:g.text('MIAMI',512,310,330,'#ffffff',al='c',ink=34,inkc='#ff2f7d',maxw=880)))
        for i in range(5):P_block(r,T(-26+i*13,0,-32),8,9+rnd(i)*9,6,['#ffd0e6','#b8f4ee','#fff0b8'][i%3],'#5ad0e8',seed=i)
        x=lerp(-15,5.5,pr(t,343.4,2.8));car(r,T(x,.02,-11.4),'FER',16,dist=x,tyre='med')
        for i,(fx,fz) in enumerate(((-2.7,-6.3),(3.35,-7.0),(4.5,-6.6),(-1.6,-7.0))):
            M=T(fx,0,fz)@RY(-.6+i*.9)@S(1.0);r.draw(s.fl,M,'#ff6fae','#ff9ecb')
            if i==1:helmet(r,M@T(.80,2.60,0),scale=1.15)
            else:P_sphere(r,M@T(.74,2.55,0),.13,'#ff6fae');P_cone(r,M@T(.84,2.53,0)@RZ(-2.0),.06,.24,INK)
        z=spline(t,[(343.0,(10.6,)),(344.2,(8.3,)),(344.75,(3.2,)),(345.2,(-.5,)),(346,(-3.4,))])[0];r.cam((lerp(-.6,.6,pr(t,343,3)),lerp(3.4,2.0,ss(pr(t,344.1,1.4))),z),(lerp(0,.5,pr(t,344,2)),lerp(3.05,2.2,ss(pr(t,344.1,1.4))),-9 if z<4 else lerp(0,-9,ss((8.3-z)/4.3)) if z<8.3 else 0),46)
    def over(s,t,g,r):
        if t>344.05:g.slab('P2',lerp(1480,1560,pr(t,344.4,1.2)),225,200,'#ffffff',stampk(t,344.05),6)
trans(343.1,'slide',.32,dir='r')
cue(344.05,'stamp',-1);
# ============================================================ 13. LUGGAGE  345.9 - 351.7
STK=[('CANADA',347.18,RED,(-.46,.52),-9),('MONACO',348.68,TEAL,(.46,.46),8),('SPRINT',349.78,YEL,(-.46,-.46),6),('SPRINT',350.52,PINK,(.46,-.54),-8)]
@scene(345.9,351.7)
class Luggage:
    """the suitcase is very obviously his; the belt runs through Canada, then Monaco, then gets a sprint"""
    def x(s,t):return spline(t,[(345.6,(-8.6,)),(346.5,(-3.9,)),(347.18,(-.2,)),(347.9,(3.6,)),(348.68,(8.3,)),(349.78,(14.2,)),(350.52,(18.2,)),(350.95,(21.0,)),(351.35,(27.0,)),(351.9,(42.0,))])[0]
    def case(s,r,M,t):
        r.draw(mesh('a2_case2',lambda b:(b.box(1.95,2.25,.62,T(0,1.24,0),'#1b1b20',MATTE,.14),[b.box(.07,2.0,.05,T(q,1.24,.31),'#33333e',0,.02) for q in(-.86,.86)],b.box(.1,.46,.1,T(-.32,2.55,-.08),'#2b2b33'),b.box(.1,.46,.1,T(.32,2.55,-.08),'#2b2b33'),b.box(.78,.13,.13,T(0,2.79,-.08),'#2b2b33',0,.04),[b.sphere(.1,T(q,.09,0),'#2b2b33',0,8,6) for q in(-.7,.7)])),M)
        r.draw(mesh('a2_cbow',lambda b:(b.box(.15,.17,.12,None,'A',0,.03),[b.extrude([(sg*.05,-.04),(sg*.36,-.17),(sg*.36,.17),(sg*.05,.04)][::sg],.09,T(0,0,-.045),'A') for sg in(-1,1)])),M@T(0,2.30,.36),RED)
        sw=.22*math.sin(t*4.3)+.12*math.sin(t*7);TG=M@T(1.36,2.22,.14)@RZ(sw);r.tube([xf(M,(.34,2.79,-.02)),xf(M,(.95,2.62,.10)),xf(TG,(0,0,0))],.014,'#ffffff');P_rbox(r,TG@T(.0,-.25,.0),.62,.42,.03,CREAM,.01);P_board(r,TG@T(.0,-.25,.02),.60,.40,tex('a2_rp',300,200,lambda g:(g.circle(30,32,12,INK),g.text('R.P.',150,142,110,INK,al='c',maxw=260))),ds=False)
    def world(s,t,r):
        X=s.x(t);r.skyc('#35d6c0','#e8fff0');r.light(sun=(-.4,.75,.6),shade=(.62,.54,.80),center=(X,1.4,0),radius=9);r.fog('#e8fff0',90,.35);P_box(r,T(10,-.05,4),90,.1,30,'#ffd23f',id=250)
        # rooms along the belt
        for x0,x1,c,c2 in((-30,-3.2,'#19bfa8','#46d8c4'),(-3.2,4.6,'#ff4f45','#ff6e60'),(12.4,70,'#7c4dff','#9a78ff')):
            w=x1-x0;P_box(r,T((x0+x1)/2,4.5,-6),w,10,.2,c,id=241)
            for i in range(int(w/2.4)):P_box(r,T(x0+1.2+i*2.4,4.5,-5.88),.9 if x0<10 else .5,10,.02,c2,flags=NOINKI|NOSHADOW,id=241)
        # canada
        for i,(x,z,q) in enumerate(((-2.4,-3.6,1.0),(-1.0,-4.6,1.35),(1.5,-4.6,1.2),(3.4,-3.7,.95))):P_pine(r,T(x,0,z)@S(q),['#1f9e5c','#28b56a'][i%2])
        P_box(r,T(.7,.06,-4.0),7.8,.14,3.2,'#ffffff')
        # monaco: open wall, sea and yachts
        P_box(r,T(8.5,.05,-16),8.0,.02,20,'#12c9c9',id=252);P_box(r,T(8.5,4.5,-26),40,9,.2,'#ffb648',id=253);[yacht(r,T(6.2+i*3.6,.15+.05*math.sin(t*2+i),-10-i*4)@RY(.3-i*.5)@S(.55)) for i in range(2)];[P_palm(r,T(x,0,-4.6)@S(.72),'#2fc47a') for x in(5.4,11.6)]
        for x in(4.6,12.4):P_box(r,T(x,4.5,-6),.5,10,.5,'#ffffff')
        # belt
        P_rbox(r,T(14,.42,0),66,.84,2.2,'#c9ccd8',.08);d=X*1.0
        for i in range(56):x=i*.95+(d%.95)-14;P_box(r,T(x,.87,0),.9,.06,1.9,'#2b2933',id=248)
        # gates
        for gx,n,c,tc in((-.2,'CANADA',RED,'#ffffff'),(8.3,'MONACO',TEAL,INK),(17.0,'SPRINT',YEL,INK)):
            P_box(r,T(gx,2.6,-1.55),.36,5.2,.36,c);P_box(r,T(gx,5.3,-.3),.42,.5,3.0,c)
            P_screen(r,T(gx+3.45,4.05,-1.5),2.9,.70,tex('a2_gt'+n,768,186,lambda g,n=n,tc=tc:g.text(n,384,146,150,tc,al='c',maxw=700),c),frame='#ffffff');[P_box(r,T(gx+3.45+q,5.0,-1.56),.06,2.2,.06,'#ffffff') for q in(-1.2,1.2)]
        # other people's bags keep a respectful distance
        for i in range(6):
            o_=[-3.4,-5.0,-6.8,3.3,5.0,6.7][i]+(.35*math.sin(t*2+i));bx=X+o_-(max(0,t-350.9)*22 if o_<0 else -max(0,t-350.9)*9);c=[PINK,ORANGE,BLUE,'#7cd45a',TEAL,'#ff8fc4'][i];h=[1.3,1.0,1.15,1.45,.95,1.2][i]
            hit=any(abs(bx-g_)<.0 for g_ in(0,));P_rbox(r,T(bx,.92+h/2,-.05)@RZ(.03*math.sin(t*6+i)),1.0+.2*(i%2),h,.5,c,.1);P_box(r,T(bx,.92+h/2,.215),1.02+.2*(i%2),.10,.02,dark(c,.3));P_rbox(r,T(bx,.92+h+.09,-.05),.4,.18,.1,'#2b2933',.03)
        wob=0
        for _,t0,*_q in STK:
            u=t-t0
            if 0<u<.6:wob+=math.sin(u*34)*.06*math.exp(-u*7)
        go=pr(t,350.85,.3);M=T(X,.90,.1)@RZ(wob-.10*go);s.case(r,M,t)
        def stx(n,c):
            def f(g):
                g.star(256,256,226,250,16,INK);g.circle(256,256,226,c,1,12);g.circle(256,256,188,None,1,7,'#ffffff')
                if n=='CANADA':
                    L=[(0,-150),(22,-104),(52,-120),(44,-50),(86,-92),(98,-64),(140,-72),(122,-24),(146,-4),(74,52),(82,82),(10,70),(10,130)];P=L+[(-a,b) for a,b in L[::-1]];g.poly([(256+a*.88,216+b*.80) for a,b in P],'#ffffff')
                elif n=='MONACO':
                    for i in range(8):
                        with g.at(256,256,1,i*45):g.rect(-20,-222,40,46,'#ffffff')
                    g.circle(256,225,92,'#ffffff',1,8);g.text('16',256,268,112,RED,al='c')
                else:g.poly([(290,80),(180,250),(250,250),(214,350),(340,190),(266,190)],'#ffffff',ink=9)
                g.rect(36,330,440,104,'#ffffff',1,12,9);g.text(n,256,412,82,INK,al='c',maxw=410)
            return tex('a2_stk'+n+c,512,512,f)
        for i,(n,t0,c,(sx,sy),ro) in enumerate(STK):
            q=pr(t,t0-.10,.12)
            if t>t0-.10:P_board(r,M@T(sx,1.20+sy,.345+.02*i+(1-q)*1.0)@RZ(math.radians(ro))@S(lerp(1.7,1,q)),.88,.88,stx(n,c))
        if go>0:
            for i in range(10):q=(t*2.6+i/10)%1;P_smoke(r,(X-1.0-q*4.5,1.0+q*.6,.2+(rnd(i)-.5)),(.18+q*.4)*go,'#ffffff',i)
        # staff salute it
        for i,(x,c) in enumerate(((-5.2,ORANGE),(3.4,RED),(11.4,TEAL),(20.6,ORANGE))):
            sl=eo(pr(X,x-3.2,1.2));k=[(0,'bald'),(2,'short'),(1,'puff'),(3,'side')][i];fig(r,T(x,0,-2.0)@RY(-math.pi/2+.0),mood='shock' if sl>.5 else 'neutral',outfit='team',c1=c,c2='#d8ff5a',legs='#3a3a5a',skin=k[0],hair=k[1],hands=((.06,.70,-.34),(lerp(.06,.17,sl),lerp(.70,1.66,sl),lerp(.34,.22,sl))),hr=(max(-.9,min(.9,(x-X)*.25)),.1,0)) if 0 else fig(r,T(x,.0,-2.0)@RY(-math.pi/2),mood='shock' if sl>.5 else 'neutral',outfit='team',c1=c,c2='#d8ff5a',legs='#3a3a5a',skin=k[0],hair=k[1],hands=((.06,.70,-.34),(lerp(.06,.17,sl),lerp(.70,1.66,sl),lerp(.34,.22,sl))),hr=(max(-.9,min(.9,(X-x)*.25)),.1,0),hip=(0,.74,0))
        o=spline(t,[(345.8,(3.0,1.5,4.6)),(346.8,(1.4,1.7,5.2)),(348.0,(-1.7,2.6,5.4)),(349.2,(1.5,2.2,4.7)),(350.4,(.3,2.0,4.2)),(351.0,(-.3,2.1,4.8)),(351.8,(-.4,2.2,5.6))]);lag=ei(pr(t,350.95,.9))*13.0;q=spline(t,[(345.8,(-.3,2.1)),(348.0,(.1,2.45)),(350.4,(.12,2.15)),(351.8,(.2,2.3))]);r.cam((X+o[0]-lag,o[1],o[2]),(X+q[0]-lag*.72,q[1],0),46,roll=.03*math.sin(t*1.7))
    def over(s,t,g,r):
        if t>350.88:g.slab('x2',1610,205,230,YEL,stampk(t,350.88),-6)
        if t>350.95:g.speed(960,520,t,40,'#ffffff',.65*pr(t,350.95,.2),470)
for t0 in(347.18,348.68,349.78):cue(t0,'thud',-6)
# ============================================================ 14. WALL OF CHAMPIONS  351.7 - 361.4
def _signature():
    """R. Pattinson, one letter at a time; returns pen strokes in a 1280 x 300 box"""
    A={'R':(128,[[(12,0),(24,-178)],[(2,-160),(66,-186),(104,-142),(66,-96),(20,-88),(62,-46),(118,2)]]),'.':(62,[[(22,-6),(27,-2)]]),
     'P':(116,[[(12,0),(26,-178)],[(4,-160),(76,-188),(112,-140),(78,-92),(22,-82)]]),'a':(100,[[(72,-78),(42,-94),(10,-54),(24,-6),(56,-24),(74,-86)],[(74,-86),(72,-22),(94,-3)]]),
     't':(70,[[(28,-150),(22,-34),(38,-2),(62,-12)],[(-4,-100),(62,-106)]]),'i':(52,[[(14,-90),(12,-22),(28,-2),(46,-12)],[(16,-134),(20,-130)]]),
     'n':(96,[[(12,-92),(10,-1)],[(12,-48),(42,-94),(66,-72),(66,-18),(88,-3)]]),'s':(80,[[(64,-80),(38,-97),(14,-76),(34,-52),(60,-30),(38,-1),(4,-14)]]),'o':(90,[[(44,-95),(12,-62),(20,-8),(58,-8),(74,-56),(44,-95)]])}
    x=70;O=[];k=1.13
    for c in 'R.Pattinson':
        w,S_=A[c];O+=[[(x+(a-b*.12)*k,232+b*k) for a,b in q] for q in S_];x+=w*k
    O.append([(300,274),(700,262),(1190,268)]);return O
SIGP=_signature()
@scene(351.7,359.0)
class WallKiss:
    X0=0.
    def cx(s,t):
        """distance along the wall"""
        return (t-353.5)*30
    def world(s,t,r):
        r.skyc('#2f7bff','#ffe3ef');r.light(sun=(-.35,.75,-.62),shade=(.56,.52,.82),center=(0,1,0),radius=11);r.fog('#ffe3ef',240,.6);cx=s.cx(t);late=t>=356.62
        ox=cx if not late else 86.5
        P_box(r,T(ox,-.05,-6),200,.1,12,ASPH,id=250);P_box(r,T(ox,-.06,-34),260,.1,45,'#7ccf6a',id=251)
        # the wall: runs along x, face at z=0 (looking from the track, -z side)
        n0=int(ox//6)
        for i in range(n0-9,n0+11):
            P_box(r,T(i*6+3,.85,.25),5.96,1.7,.5,'#f4f6ff');P_box(r,T(i*6+3,1.76,.25),6,.14,.6,'#2f5bff')
            r.draw(mesh('a2_fence',lambda b:([b.box(.09,2.5,.09,T(x,1.25,0),'A') for x in(-3,0)],[b.box(6,.022,.022,T(0,.35+j*.36,0),'A',NOINK) for j in range(6)],[b.box(.018,2.2,.018,T(-2.75+j*.5,1.2,0),'A',NOINK) for j in range(12)],b.box(6,.06,.06,T(0,2.45,0),'A'))),T(i*6+3,1.8,.35),'#7f8fb8',flags=NOSHADOW,id=243)
        for i in range(int(ox//21.5)-3,int(ox//21.5)+4):(abs(i*21.5+13-87.5)>14) and P_board(r,T(i*21.5+13,1.12,-.012)@RY(math.pi),20,.86,tex('a2_woc',2048,96,lambda g:g.text('WALL  OF  CHAMPIONS',1024,84,96,'#2f5bff',al='c',maxw=1980)))
        for i in range(int(ox//8)-6,int(ox//8)+7):P_tree(r,T(i*8+rnd(i)*4,0,8+rnd(i,2)*7)@S(2.1+rnd(i,3)),['#2fae5a','#49c46a','#1f9450','#7ccf4a'][i%4]);i%2 or P_tree(r,T(i*8+3,0,-30-rnd(i,4)*9)@S(2.4),['#2fae5a','#5fc85a'][i%4//2])
        ka=354.18;kb=356.75;con=ka<t<kb;lat=keys(t,[(351.7,-6.0),(ka,-1.0),(kb,-1.0),(357.6,-5)]);M=T(cx,0,lat)@RY(keys(t,[(351.7,-.10),(ka-.2,-.12),(ka+.1,0),(kb,0),(kb+.3,.13)]));shk=.012*math.sin(t*90)*con
        if cx<ox+60:car(r,M@T(0,shk+.01*con,0),'FER',16,dist=cx*2.6,tyre='soft')
        x0=s.cx(ka)+1.8;x1=min(s.cx(min(t,kb))-1.6,10**6);xs=83.5
        if t>ka+.1 and x1>x0:
            for i in range(int(x0//6),int(min(x1,xs)//6)+1):
                a,b=max(x0,i*6),min(x1,xs,i*6+6);b>a and P_box(r,T((a+b)/2,.45+.03*math.sin(i*2),-.012),b-a,.17+.05*math.sin(i*3),.02,RED,flags=NOINKI|NOSHADOW)
        if con:   # sparks: born where the outside shoulder of each tyre meets the concrete
            for w,xo in((0,1.8),(1,-1.8)):
                for i in range(26):
                    q=(t*3.4+rnd(i,w))%1;ang=.25+rnd(i,3)*1.1;v=2.2+3.2*rnd(i,4);P_box(r,T(cx+xo+.36-q*v*math.cos(ang),.50+q*v*math.sin(ang)-q*q*1.6,-.07-q*(.10+rnd(i,6)*1.1))@RZ(math.pi-ang+q*1.0),(.30*(1-q)+.05),.05,.05,['#fff2a8','#ffffff',ORANGE,YEL][i%4],flags=UNLIT|NOSHADOW|NOINKI)
                for i in range(3):q=(t*5+i/3)%1;P_smoke(r,(cx+xo-.5-q*1.3,.75+q*.5,-.12-q*.3),.10+q*.22,'#ffffff',i)
        if not late:
            cc=spline(t,[(351.6,(9.5,2.3,-7.6)),(353.4,(6.4,1.5,-4.4)),(354.4,(5.6,.95,-1.5)),(355.5,(5.0,.72,-.95)),(356.7,(5.6,1.0,-2.0))]);tg=spline(t,[(351.6,(0,1.2,-2.4)),(353.4,(.2,.9,-1.5)),(354.4,(.6,.75,-.6)),(355.5,(0,.72,-.62)),(356.7,(.0,.8,-.7))]);r.cam((cx+cc[0],cc[1],cc[2]),(cx+tg[0],tg[1],tg[2]),46,roll=.05)
        else:
            k=cl((t-356.62)/1.0)
            def sig(g):
                L_=[skia.PathMeasure(g.smooth(p),False).getLength() for p in SIGP];tot=sum(L_);d=tot*k
                for p,l in zip(SIGP,L_):
                    if d>0:g.stroke(p,RED,20,cl(d/l))
                    d-=l
            sx=87.5;P_box(r,T(82.3,.46,-.012),1.9,.17,.02,RED,flags=NOINKI|NOSHADOW) if 0 else None;P_board(r,T(sx,.92,-.035)@RY(math.pi),6.1,1.43,texlive('a2_sig2',1280,300,sig))
            f=bounce(pr(t,357.75,.45))
            if t>357.75:
                y=lerp(5.5,.98,f);r.draw(mesh('a2_frame2',lambda b:b.extrude([(-3.62,-.98),(3.62,-.98),(3.62,.98),(-3.62,.98)],.16,T(0,0,-.08),'#ffb91a',GLOSS,[[(-3.30,-.78),(3.30,-.78),(3.30,.78),(-3.30,.78)]],'#d98a10')),T(sx,y,-.14))
            # marshals run in and applaud the artwork
            for i in range(3):
                q=min(t-356.9-i*.12,.95);sx_=sx+[-4.2,-5.0,4.3][i]
                if q>0:d,w=walk(q,4.2,.9);st=q>=.95;fig(r,T(sx_+(-1 if i<2 else 1)*(4.0-d),0,-.75-.35*(i%2))@RY((0 if i<2 else math.pi) if not st else -math.pi/2+(.5 if i<2 else 2.7)*0+(-.9 if i<2 else 4.0-math.pi*0)),mood='happy' if st else 'grin',outfit='team',c1=ORANGE,c2='#ffffff',legs='#ffffff',skin=[1,3,2][i],hair=['short','puff','bald'][i],**(w if not st else dict(hands=((.38,1.2+.08*math.sin(t*22+i),-.05-.05*math.sin(t*22+i)),(.38,1.2,.06+.05*math.sin(t*22+i))))))
            r.cam(spline(t,[(356.5,(sx-3.4,1.2,-4.4)),(357.4,(sx-.8,1.4,-6.6)),(359.1,(sx+.2,1.5,-7.4))]),spline(t,[(356.5,(sx-1.6,1.0,0)),(357.4,(sx,1.15,0)),(359.1,(sx,1.3,0))]),46)
    def over(s,t,g,r):
        if 354.9<t<356.62:
            n=int(lerp(120,200,eo(pr(t,354.9,.45))));k=back(pr(t,354.9,.25))
            with g.at(1500,215,k,5):g.text(str(n),70,60,210,YEL,al='r',ink=22,sh=(9,12));g.text('KM/H',90,58,76,'#ffffff',ink=16,sh=(5,7))
        if 354.18<t<356.62:   # flash exactly where the tyre touches the wall
            for xo in(2.17,-1.45):
                q=r.project((s.cx(t)+xo,.52,-.05));f=int(t*30);z_=6.0/max(1.5,q[2])
                if q[2]>1:g.star(q[0],q[1],(20+10*rnd(f,3))*z_,(56+34*rnd(f,int(xo)))*z_,7,'#fff2a8',rnd(f)*3,0,1,.5)
        if 354.18<t<354.32:g.speed(700,620,t,40,'#ffffff',.8,300)
@scene(359.0,361.4)
class Brick:
    """the throttle has a brick on it"""
    def world(s,t,r):
        r.skyc('#ff7a1a','#ffc21a');r.light(sun=(-.35,.8,.6),shade=(.66,.44,.62),center=(0,.4,0),radius=3.2);P_box(r,T(0,-.05,0),10,.1,8,'#e8252b',id=250);P_box(r,T(.0,1.5,-1.7),10,3.6,.2,'#ff8a2a',id=241)
        for i in range(-4,5):P_box(r,T(i*.7,1.5,-1.59),.28,3.6,.02,'#ffa040',flags=NOINKI|NOSHADOW,id=241)
        sh=.008*math.sin(t*80)
        # throttle: flat to the floor
        P=T(.62,.16+sh,.0)@RX(-.18);P_rbox(r,P@T(0,0,0),.62,.10,1.35,'#c9ccd8',.03);[P_box(r,P@T(0,.056,-.45+i*.22),.5,.02,.07,'#6d7080') for i in range(5)]
        # bricks do the driving
        P_brick=lambda y,ry,t0:r.draw(mesh('a2_brick',lambda b:(b.box(.78,.26,.46,None,'A',0,.03),)),P@T(0,.055+.13+y+(2.6*(1-pr(t,t0-.16,.16)**2) if t0 else 0),.12)@RY(ry),'#d1523a') if (not t0 or t>t0-.16) else None
        BR=((0,0,0),(.262,.10,360.04),(.524,-.08,360.82))
        for y,ry,t0 in BR:
            P_brick(y,ry,t0)
            if not t0 or t>t0:P_board(r,P@T(0,.185+y,.12)@RY(ry)@T(0,0,.237),.62,.18,tex('a2_brk',256,72,lambda g:g.text('BRICK',128,62,68,'#ffe3b0',al='c')))
        # brake: never used, with a sign standing on the floor in front of it
        B=T(-.95,.62,-.35)@RX(-1.0);P_rbox(r,B,.80,.10,.62,'#8b90a8',.03);[P_box(r,B@T(0,.056,-.2+i*.2),.64,.02,.06,'#5a5f78') for i in range(3)];r.tube([xf(B,(0,-.05,-.1)),(-.95,.55,-1.0),(-.95,.9,-1.6)],.06,'#5a5f78')
        SG=T(-.95,0,.42)@RY(.16);P_rbox(r,SG@T(0,.24,0)@RX(-.20),.74,.48,.035,INK,.01);P_board(r,SG@T(0,.24,0)@RX(-.20)@T(0,0,.022),.68,.42,tex('a2_tag',256,158,lambda g:(g.text('BRAKE',128,72,62,INK,al='c'),g.text('NEVER USED',128,126,42,RED,al='c',maxw=230)),YEL),ds=False);P_box(r,SG@T(0,.21,-.17)@RX(.34),.10,.45,.03,INK)
        r.draw(mesh('a2_web',web),T(-1.34,.36,-.12)@RY(.2),flags=NOINKI)
        # his actual feet: crossed, on a cushion, off duty
        P_rbox(r,T(1.98,.17,.10),1.05,.34,.80,'#7c4dff',.10);P_cup(r,T(2.32,.345,.28)@S(1.9))
        tp=.05*max(0,math.sin(t*5.2))
        for i,(ax,ay,az,ro) in enumerate(((1.80,.36,-.02,.10),(1.86,.62,.04,-.26))):
            F=T(ax,ay,az)@RY(ro-math.pi/2+.35)@RZ(.95+tp*(1.5 if i else .4));r.draw(mesh('a2_boot2',lambda b:(b.loft([_ring2(w,y0,y1,x) for x,w,y0,y1 in [(-.16,.07,.02,.13),(-.10,.095,0,.20),(.04,.10,0,.21),(.18,.105,0,.15),(.34,.10,0,.12),(.44,.075,.01,.10),(.48,.035,.02,.07)]][::-1],'#1d1b24',GLOSS),b.box(.50,.03,.19,T(.14,.0,0),'#fff4df'))),F);an=xf(F,(-.06,.17,0));kn=np.array([2.75+.12*i,1.02+.20*i,.75+.15*i]);r.tube([an,an+(kn-an)*.5+[0,.03,0],kn,kn+[.9,.25,.6]],[.088,.115,.14,.16],RED,id=90+i)
        r.cam(spline(t,[(358.9,(-.6,1.55,4.0)),(360.2,(.25,1.35,3.6)),(361.5,(.8,1.25,3.45))]),spline(t,[(358.9,(.2,.62,0)),(360.2,(.42,.66,0)),(361.5,(.62,.68,0))]),42,roll=sh*.6)
    def over(s,t,g,r):
        k=eo5(pr(t,359.05,.3))
        with g.at(960,150-(1-k)*300):
            g.rect(-520,-62,1040,124,INK,1,24);g.text('THROTTLE',-486,20,62,'#ffffff','bar9','l');j=abs(math.sin(t*70))*6;g.rect(-190,-44,684,88,'#3a2a52',1,14);g.rect(-190,-44,684-j,88,GREEN,1,14)
            for i in range(9):g.line(-124+i*68,-44,-124+i*68,-20,INK,6)
            g.text('100%',152,27,74,'#ffffff',al='c',ink=12)
def _ring2(w,y0,y1,x,k=16):
    o=[]
    for j in range(k):a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);o.append((x,y0+(y1-y0)*(math.copysign(abs(q)**.7,q)+1)/2,-w*math.copysign(abs(c)**.75,c)))
    return o
trans(351.7,'dots',.44)
for c_ in [(354.18,'screech',0),(357.95,'thud',-3),(360.04,'clank',-5),(360.82,'clank',-4)]:cue(*c_)
# ============================================================ 15. SWEEP = CURLING  361.4 - 365.1
@scene(361.4,365.1)
class Curling:
    """swept the entire weekend: the trophies are curling stones"""
    def world(s,t,r):
        r.skyc('#ff5a4a','#ffd9d0');r.light(sun=(-.4,.8,.5),shade=(.62,.60,.92),center=(0,0,-2),radius=10);r.fog('#ffe8e8',120,.6);P_box(r,T(0,-.05,0),7.6,.1,70,'#eafaff',id=250);P_box(r,T(0,-.10,0),60,.1,70,RED,id=251)
        for sg in(-1,1):P_rbox(r,T(sg*3.95,.16,0),.3,.32,70,'#2f5bff');P_stand(r,T(sg*8.5,0,-6)@RY(-sg*math.pi/2)@S(.62),t=t,seed=sg+5,cols=(RED,'#ffffff',RED,'#ffd0d0'))
        for R_,c in((2.9,'#2f7bff'),(2.0,'#ffffff'),(1.15,RED),(.45,'#ffffff')):r.draw(mesh('a2_disc',lambda b:b.cyl(1,.01,None,'A',MATTE,40)),T(0,.004+.004*(3-R_),-7)@S(R_,1,R_),c,flags=NOINKI|NOSHADOW,id=250)
        # stones
        def zpos(t0,a,b,d):return lerp(a,b,eo(pr(t,t0,d)))
        for i,(x,a,b,t0,d,c) in enumerate(((-.62,1.2,-6.55,361.3,2.45,'#ffc21a'),(.70,4.4,-7.25,361.5,2.6,'#ffc21a'))):
            z=zpos(t0,a,b,d);M=T(x,0,z)@RY((t-361)*1.2*(1-pr(t,t0,d))+.3);r.draw(mesh('a2_stone',lambda b:(b.lathe([(0,.02),(.34,.02),(.46,.12),(.46,.26),(.36,.36),(0,.38)],24,['A','A','B','A','A'],GLOSS),)),M,'#8f95ab',[RED,TEAL][i]);P_troph(r,M@T(0,.37,0)@S(1.15),c);P_screen(r,T(x,.0+.44,z+.34),.56,.15,sign(['SPRINT','GP'][i],'#ffffff',INK,256,72),frame=INK,depth=.05)
        # Robert sweeps with minimum effort, between the two
        zr=zpos(361.35,.4,-5.2,2.5);x=1.75;st=min(1,max(0,(t-361.3)/2.0));d,w=walk((t-361.3)*(1-.0),.9*(1-pr(t,363.3,.5))+.001,.5);sw=math.sin(t*13)*.20*(t<363.8);o=rob(r,T(-1.95,0,zr)@RY(.55),'race',hands=((.42,.98,-.06+sw*.5),(.46,.78,.06+sw)),feet=((.0,0,-.13),(.05,0,.13)),lean=(.10,0,0));h1=o['handL'][:3,3];h2=o['handR'][:3,3];dv=h2-h1;dv/=np.linalg.norm(dv)+1e-6;e=np.array([-1.95+.85+sw*.5,.10,zr-1.15+sw*.7]);top=h1+(h1-e)/np.linalg.norm(h1-e)*.35;r.tube([top,e],.024,'#ffd98a');P_rbox(r,T(*e)@RY(.6),.52,.10,.16,YEL)
        for i in range(10):q=(t*2+i/10)%1;t<363.8 and P_smoke(r,(e[0]+(rnd(i)-.3)*q*1.2,.06+q*.25,e[2]-q*.6*rnd(i,2)),.10+q*.12,'#ffffff',i)
        # rivals sweeping like maniacs behind, going nowhere
        for i,kw in enumerate((VER_,ANT_)):
            zq=zr+2.6+i*3.4;xq=1.9;s2=math.sin(t*34+i)*.35;f=fig(r,T(xq,0,zq-.4)@RY(math.pi/2+.9),mood='scream',hr=(1.05,.05,0),**kw,hands=((.45,.85,-.05+s2*.4),(.5,.62,.05+s2)),lean=(.45,0,0));hh=f['handR'][:3,3];e2=np.array([xq-.95+s2*.4,.08,zq-1.1+s2]);r.tube([f['handL'][:3,3],e2],.022,'#ffd98a');P_rbox(r,T(*e2),.45,.1,.15,[BLUE,TEAL][i])
        cz=spline(t,[(361.2,(3.4,)),(362.4,(-.6,)),(363.7,(-2.0,)),(365.2,(-2.3,))])[0];r.cam((lerp(1.6,-.5,ss(pr(t,361.3,2.4))),spline(t,[(361.2,(1.0,)),(363.5,(1.6,)),(365.2,(2.3,))])[0],cz+keys(t,[(361.3,1.2),(363.6,.8),(365.2,.6)])),(-.4,.75,cz-4.6),50)
    def over(s,t,g,r):
        g.standings(t,363.0,365.0,7,top=6,y=110,w=340,x=1530)
        if t>363.66:g.slab('SWEPT',980,190,170,YEL,min(1.25,stampk(t,363.66)),-4)
trans(361.4,'whip',.3)
cue(363.66,'clink',-1)

# ============================================================ 16. MONACO ROULETTE  365.1 - 372.3
WHL=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
REDS={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
def harbour(r,t,dusk=1.,x=0,z=0):
    """turquoise bay with yachts, called around the origin"""
    for i in range(9):
        a=.5+i*.72;R_=52+rnd(i)*26;yx,yz=x+math.cos(a)*R_,z+math.sin(a)*R_;yacht(r,T(yx,-1.0+.12*math.sin(t*1.4+i),yz)@RY(rnd(i,2)*6)@S(1.3+rnd(i,3)*.8),[ '#ffffff','#fff0d8'][i%2])
def yacht(r,M,c='#ffffff',mast=True):
    r.draw(mesh('a2_yacht',lambda b:(b.extrude([(-4,0),(3.2,0),(4.8,1.3),(-4.2,1.3)],2.4,T(0,0,-1.2),'A',GLOSS),b.box(8.3,.12,2.50,T(-.1,1.02,0),'B'),b.box(4.6,.9,1.8,T(-1.2,1.75,0),'A',0,.12),b.box(4.70,.36,1.92,T(-1.18,1.82,0),'C'),b.box(2.6,.6,1.4,T(-1.6,2.5,0),'A',0,.1),b.box(2.70,.26,1.52,T(-1.58,2.55,0),'C'))),M,c,'#e8a91a','#23406b')
    mast and r.draw(mesh('a2_mast',lambda b:b.cyl(.04,1.4,T(-2.2,3.4,0),'B',0,6)),M,c,'#e8a91a')
@scene(365.1,372.3)
class Roulette:
    """the harbour wraps round a wheel and the car is the ball"""
    N=37;RB=25.;t1=371.4
    def __init__(s):
        def disc(b):
            n=s.N;w=2*math.pi/n
            for i,num in enumerate(WHL):
                c='#12a55c' if num==0 else '#e3202a' if num in REDS else '#22202c';A=[i*w-w/2+w*q/3 for q in range(4)]
                for a0,a1 in zip(A,A[1:]):
                    P=lambda R_,a,y:(R_*math.cos(a),y,-R_*math.sin(a))
                    for r0,r1,y0,y1,cc in((11.3,18.2,-.9,-.9,c),(18.2,21.4,-.35,.0,dark(c,.12)),(7.5,11.3,-.5,-.6,'#f0b030')):b.tris([P(r0,a0,y0),P(r1,a0,y1),P(r1,a1,y1),P(r0,a1,y0)],[(0,1,2),(0,2,3)],cc,0)
                    b.tris([P(18.2,a0,-.9),P(18.2,a0,-.35),P(18.2,a1,-.35),P(18.2,a1,-.9)],[(0,2,1),(0,3,2)],'#c98a1e');b.tris([P(11.3,a0,-.9),P(11.3,a0,-.6),P(11.3,a1,-.6),P(11.3,a1,-.9)],[(0,1,2),(0,2,3)],'#c98a1e')
                b.box(6.9,.55,.14,RY(i*w+w/2)@T(14.75,-.66,0),'#ffd35c',GLOSS)
            b.lathe([(7.5,-.5),(6.5,.3),(3.2,1.6),(2.0,2.2),(1.2,4.2),(1.6,5.0),(1.0,5.8),(0,6.2)],28,['#8a3f1f','#a8522a','#8a3f1f','#ffc83a','#ffc83a','#ffc83a','#ffc83a'],GLOSS)
            for k in range(4):b.tube([(1.3,3.4,0),(5.6,3.1,0)],[.28,.22],'#ffc83a',GLOSS,RY(k*math.pi/2),seg=8);b.sphere(.55,RY(k*math.pi/2)@T(5.8,3.1,0),'#ffc83a',GLOSS,10,7)
        s.d=mesh('a2_rdisc',disc)
        def ring(b):
            n=96
            for a,c,y,col in [(21.5,22.0,.05,'k'),(22.0,28.4,.02,'#5a5b72'),(28.4,29.0,.05,'k'),(29.0,33.5,.0,'#f2d9a0')]:
                v=[];f=[];cc=[]
                for i in range(n):q=2*math.pi*i/n;v+=[(a*math.cos(q),y,-a*math.sin(q)),(c*math.cos(q),y,-c*math.sin(q))]
                for i in range(n):p,q=2*i,2*((i+1)%n);f+=[(p,p+1,q+1),(p,q+1,q)];cc+=[(RED if i%2 else '#ffffff') if col=='k' else col]*2
                b.tris(v,f,cc,MATTE)
            b.lathe([(33.5,-3),(33.5,0),(33.5,.6),(34.0,.6),(34.0,-3)],64,['#c9ad78','#ffffff','#ffffff','#c9ad78']);[b.cyl(.12,1.1,T(33.7*math.cos(i*.262),1.1,33.7*math.sin(i*.262)),'#ffffff',0,6) for i in range(24)]
        s.r=mesh('a2_rring',ring)
        def nums(g):
            for i,n in enumerate(WHL):
                with g.at(1024,1024,1,-i*360/37):
                    with g.at(948,0,1,90):g.text(str(n),0,24,76,'#ffffff','black','c')
        s.nt=tex('a2_rnums',2048,2048,nums);s.pocket=WHL.index(16)*2*math.pi/s.N
    def phi(s,t):return -.42*(t-s.t1)*(1 if t<s.t1 else .75)
    def world(s,t,r):
        k=ss(pr(t,365,7));r.skyc('#6a3fe0','#ffb648',sun=True,sund=(-.75,.10,-.6),sunsize=.13,sunc='#fff0b0',pow=.6);r.light(sun=(-.6,.48,-.25+.6),sunc=(1.12,1.0,.86),shade=(.60,.44,.80),center=(0,0,0),radius=36);r.fog('#ffb06a',420,.75);r.toon(inkdist=190);P_box(r,T(0,-1.6,0),900,.1,900,'#12c9c9',flags=MATTEI,id=250)
        for i in range(26):
            a=math.pi*(1.02+.96*i/26);R_=66+rnd(i)*8+(i%3)*14;h=9+rnd(i,2)*17+(i%3)*8;P_block(r,T(math.cos(a)*R_,-1.6,math.sin(a)*R_)@RY(-a+math.pi/2),9+rnd(i,4)*4,h,8,['#ffd9a8','#ffc3a0','#fff0d0','#ffb7b0','#f5dcc0'][i%5],'#ffef9a' if i%2 else '#5a6bd8',seed=i)
        for i in range(9):a=math.pi*(1.0+i/8);r.draw(mesh('a2_hill',lambda b:b.sphere(1,None,'A',0,12,8)),T(math.cos(a)*150,-10,math.sin(a)*150)@S(52,44+rnd(i)*26,40),['#4f8f6a','#5f7fae'][i%2])
        harbour(r,t);ph=s.phi(t);r.draw(s.r,I4,id=250);W=RY(ph);r.draw(s.d,W);r.draw(mesh('a2_flat',lambda b:b.tris([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,2,1),(0,3,2)],'#ffffff',TEX,None,[(0,0),(1,0),(1,1),(0,1)])),W@T(0,.12,0)@S(21.4,1,21.4),tex=s.nt,flags=NOSHADOW|NOINKI)
        for i in range(16):a=i/16*6.283+.1;P_palm(r,T(32.7*math.cos(a),0,32.7*math.sin(a))@RY(i)@S(.8),'#2fb56a')
        # car = ball
        drop=370.25;thp=s.phi(s.t1)+s.pocket;w0=1.15
        def th(q):return thp-(w0*(s.t1-q)*1.0) if q<s.t1 else s.phi(q)+s.pocket
        a=th(t);dr=pr(t,drop,s.t1-drop);R_=lerp(s.RB+.6,14.9,ss(dr))
        hop=(abs(math.sin(dr*math.pi*3))*(2.6*(1-dr)+.35))*(0<dr<1);y=max(lerp(.02,-.86,ss(cl(dr*1.6-.6)))+hop,lerp(-.34,-.86,ss(pr(dr,.945,.055))) if dr>.5 else -9)
        ang=lerp(math.pi/2,0,eio(dr));M=RY(a)@T(R_,y,0)@RY(ang)@RZ(.35*math.sin(dr*math.pi*3)*(1-dr))
        car(r,M,'FER',16,dist=t*55 if dr<1 else 0,tyre='soft')
        if t<drop:
            for i in range(7):q=(t*2+i/7)%1;p=xf(RY(a-.02),(s.RB+.6+(-.8 if i%2 else .8),.2+q*.5,3.0+q*4));P_smoke(r,p,.22+q*.6,'#ffe8c8',i)
        if t>s.t1:confetti(r,t,s.t1,tuple(xf(RY(a),(14.9,0,0))),40,7,8,21,(YEL,'#ffffff','#7fe9ff'))
        cp=xf(M,(0,1,0));f1=spline(t,[(365.0,(56,25,50)),(366.6,(42,15,40)),(368.0,(30.,7,36))]);
        rel=lambda ax,R2,h:np.array([R2*math.cos(a+ax),h,-R2*math.sin(a+ax)])
        c2=rel(keys(t,[(367.2,.55),(369.4,.42),(370.3,.36),(371.4,.10),(372.4,.05)]),keys(t,[(367.2,29.8),(369.2,28.6),(370.4,29.0),(371.4,26.0),(372.4,22.2)]),keys(t,[(367.2,6),(369.2,3.0),(370.2,7.0),(371.4,7.4),(372.4,4.6)]));m=eio(pr(t,366.9,1.3));c=np.array(f1)*(1-m)+c2*m;tg=np.array([0,2.5,0])*(1-m)+cp*m;r.cam(c,tg,keys(t,[(365,44),(369,46),(372,40)]))
    def over(s,t,g,r):
        if t>371.4:g.slab('16',430,300,260,'#ffffff',min(1.6,stampk(t,371.42)),-6);g.slab('RED',480,470,130,RED,min(1.25,stampk(t,371.6)),-3)
trans(365.1,'iris',.5,x=900,y=560,col=YEL)
cue(367.6,'roll',-2);cue(371.35,'clink',2)
# ============================================================ 17. BACCARAT  372.3 - 382.1
def chipstack(r,M,h,c,rad=.24,lit=0.):
    def f(b):
        for i in range(12):
            y0,y1=i/12,(i+1)/12;b.lathe([(.96,y0),(1,y0+.012),(1,y1-.012),(.96,y1)],14,'A' if i%2 else 'B')
            for k in range(5):b.box(.05,.052,.46,RY(k*math.pi/2.5+(i%2)*.5)@T(.985,(y0+y1)/2,0),'#ffffff')
        b.lathe([(0,1.0),(.98,1.0)][::-1],14,'A');b.lathe([(.55,1.002),(.62,1.004),(.62,1.0)],14,'#ffffff')
    r.draw(mesh('a2_chips',f),M@S(rad,max(h,.004),rad),c,dark(c,.22))
@scene(372.3,382.1)
class Baccarat:
    """his chips grow into the harbour skyline"""
    def __init__(s):
        s.st=[]
        for i in range(34):
            sg=1 if i%2 else -1;z=-.25+1.05*(i%4)/3+.12*rnd(i,2);x=sg*(1.02+.28*z+(i//4)*.27+.12*rnd(i,1))
            s.st.append((x,z,(.35+1.15*rnd(i,3)**1.3)*lerp(1.25,.42,(z+.25)/1.17),[RED,YEL,'#12b8a6',PURPLE,'#ff7a4a','#2f5bff'][int(rnd(i,4)*6)]))
        def card_(v,su,c):
            def f(g):
                g.rect(4,4,248,376,'#ffffff',1,26,8);g.text(v,22,96,96,c)
                for i in range(int(v)):
                    x=[84,172][i%2] if int(v)!=5 or i<4 else 128;y=[150,150,300,300,225][i]
                    if su=='h':p=skia.Path();p.moveTo(x,y+30);p.cubicTo(x-56,y-10,x-30,y-46,x,y-16);p.cubicTo(x+30,y-46,x+56,y-10,x,y+30);g.poly(p,c)
                    else:p=skia.Path();p.moveTo(x,y-38);p.cubicTo(x+56,y+4,x+30,y+34,x+5,y+14);p.lineTo(x+14,y+36);p.lineTo(x-14,y+36);p.lineTo(x-5,y+14);p.cubicTo(x-30,y+34,x-56,y+4,x,y-38);g.poly(p,c)
            return f
        s.c4=tex('a2_c4',256,384,card_('4','h',RED));s.c5=tex('a2_c5',256,384,card_('5','s',INK));s.bk=tex('a2_cb',256,384,lambda g:(g.rect(4,4,248,376,RED,1,26,8),g.rect(28,28,200,328,None,1,16,8,'#ffffff'),g.text('16',128,226,100,'#ffffff',al='c')))
    def world(s,t,r):
        nt=eio(pr(t,379.55,.7));sk=mixc('#ffb648','#ff5fa8',nt);r.skyc(mixc('#19bfc8','#3a1fa8',nt),sk);r.light(sun=(-.45,.72,.58),sunc=(1.1,1.0,.9),shade=(.56,.44,.78),rim=.15+.2*nt,rimc=(1,.75,.35),center=(0,1.2,0),radius=6);r.fog(sk,90,.6);P_box(r,T(0,-.05,0),40,.1,30,'#a51c4a',id=250);P_box(r,T(0,.0,-40),200,.1,60,'#10b9c0',id=251,flags=MATTEI)
        for i in range(-4,5):P_box(r,T(i*2.8,2.8,-4.6),.34,5.8,.34,'#ffcf5a');P_box(r,T(i*2.8,5.55,-4.6),2.8,.5,.3,'#ffcf5a')
        P_box(r,T(0,.45,-4.6),26,.16,.3,'#ffffff')
        for i in range(12):P_block(r,T(-30+i*5.4,-1,-34-rnd(i)*8),5,7+rnd(i,2)*13,4,['#ffd9a8','#ffc3a0','#fff0d0'][i%3],'#ffe97a' if nt>.5 else '#5a6bd8',lit=nt>.5,seed=i)
        for i in range(4):yacht(r,T(-12+i*8,-.2+.05*math.sin(t*2+i),-17-i*2)@RY(.2*i)@S(.8))
        # table
        tb=lambda b:(b.extrude([(3.7*math.copysign(abs(math.cos(a))**.7,math.cos(a)),1.35*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.linspace(0,2*math.pi,41)[:-1]],.12,T(0,.92,0)@RX(-math.pi/2)@T(0,0,-.06),'A'),b.extrude([(3.5*math.copysign(abs(math.cos(a))**.7,math.cos(a)),1.2*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.linspace(0,2*math.pi,41)[:-1]],.02,T(0,.985,0)@RX(-math.pi/2)@T(0,0,-.01),'B',MATTE),b.cyl(.5,.86,T(0,.43,0),'A'))
        TZ=.55;r.draw(mesh('a2_btable',tb),T(0,0,TZ),'#8a3f1f','#0fae9e')
        o=rob(r,T(0,.0,-1.15)@RY(-math.pi/2),hands=((.56,1.05,-.26),(.56,1.05,.26)),hr=(0,-.05,0))
        grow=lambda i:back(pr(t,374.1+i*.085,.45))
        for i,(x,z,h,c) in enumerate(s.st):
            k=grow(i)
            if k>0:
                H=h*(1+.65*eio(pr(t,376.6+i*.008,.45)));zz=min(1.2,z)+TZ*.4;chipstack(r,T(x,.995,zz),H*k,c,.17 if i%3 else .22)
        # opponents and dealer
        for i,(x,z,ry,c) in enumerate(((-4.35,.2,0,'#2f7d6a'),(4.35,.2,math.pi,'#5a3fb0'),(-3.3,-1.35,-.75,BLUE),(3.3,-1.35,math.pi+.75,'#c2410c'))):
            m='grin' if t<375.0 else 'worried' if t<376.7 else ['scream','shock','sweat','scream'][i] if t<379 else 'dead' if i%2==0 else 'sad'
            fig(r,T(x,0,z)@RY(ry),outfit='suit' if i%2 else 'tux',c1=c,c2=YEL,skin=[2,0,3,1][i],hair=['side','bald','long','puff'][i],hairc='#cfcfd6' if i==0 else '#3a2618',mood=m,hands=((.5,1.05,-.2),(.5,1.05,.2)) if t<376.7 else ((.12,1.62,-.24),(.12,1.62,.24)),hr=(0,.10*(t>376.7),0))
        # the two cards
        for j,(tx_,x0,t0) in enumerate(((s.c4,-.42,378.24),(s.c5,.42,378.62))):
            k=eio(pr(t,t0,.3));up=math.sin(k*math.pi)*.35;sl=eo(pr(t,377.75+j*.12,.35));zc=lerp(-.35,1.0,sl)
            if sl>0:P_board(r,T(x0*(.25+.75*sl),1.012+up,zc+.465-.22*k)@RX(-math.pi/2+.62*k)@T(0,.465,0)@RY(math.pi*(1-k)),.62,.93,tx_ if k>.5 else s.bk)
        c=spline(t,[(372.2,(-1.0,1.8,5.6)),(373.7,(-.4,1.85,5.2)),(374.5,(-.3,1.75,3.9)),(375.6,(1.6,1.45,3.1)),(377.0,(1.0,2.4,5.0)),(378.6,(.2,2.25,3.5)),(380.2,(-.1,2.1,3.95)),(382.2,(0,2.0,3.65))]);tg=spline(t,[(372.2,(0,1.55,-.6)),(373.7,(0,1.6,-.7)),(374.5,(0,1.5,-.8)),(375.6,(-.1,1.5,-.6)),(377.0,(0,1.95,-.6)),(378.6,(0,1.5,-.2)),(380.2,(0,1.65,-.8)),(382.2,(0,1.6,-1.0))]);r.cam(c,tg,44)
    def over(s,t,g,r):
        for tx,t0,x,sg in(('psst...',372.75,3.3,-1),('no way',373.3,-3.3,1)):
            if t0<t<374.0:h=r.project((x,1.95,-1.35));bx=h[0]+sg*120;by=h[1]-190;g.bubble(tx,bx,by,64,back(pr(t,t0,.2))*(1-pr(t,373.85,.12)),(h[0]-bx,h[1]-by-70))
        if 376.55<t<379.0:n=int(2000000*eo(pr(t,376.55,.5)));g.slab(f'€{n:,}',960,205,170,YEL,back(pr(t,376.55,.25))*(1-pr(t,378.85,.12)),-3)
        if t>380.9:g.stamp('100% TRUE',1400,270,120,RED,stampk(t,380.94),-9)
trans(372.3,'dots',.4)

for c_ in [(376.7,'chips',2),(380.94,'stamp',-1)]:cue(*c_)

# ============================================================ 18. THE INTERN  382.1 - 387.2
@scene(382.1,387.2)
class Poison:
    """a very convincing waiter"""
    def world(s,t,r):
        r.skyc('#ff3f8e','#ff9ac0');r.light(sun=(-.35,.7,.75),shade=(.56,.42,.76),rim=.25,rimc=(.4,1,.45),center=(0,1.2,0),radius=5);P_box(r,T(0,-.05,0),30,.1,20,'#c21d6b',id=250);P_box(r,T(0,2.5,-2.6),30,6,.2,'#ff5c9e',id=241)
        for i in range(-7,8):P_box(r,T(i*1.3,2.5,-2.48),.6,6,.02,'#ff78b0',flags=NOINKI|NOSHADOW,id=241)
        P_rbox(r,T(0,.50,.75),7,1.0,.85,'#5b1fae');P_rbox(r,T(0,1.04,.75),7.2,.10,1.0,'#ffcf3a')
        for i in range(9):P_cyl(r,T(-3.6+i*.9,2.35,-2.25),.11,.5,[TEAL,YEL,'#ffffff',PURPLE][i%4]);P_cyl(r,T(-3.6+i*.9,2.85,-2.25),.045,.22,[TEAL,YEL,'#ffffff',PURPLE][i%4])
        P_box(r,T(0,2.31,-2.25),8.4,.08,.42,'#7a2a9a')
        dk=pr(t,384.2,1.4);gx=lerp(-.35,-.62,ss(pr(t,383.75,.45)));sip=t>384.15
        hic=max(0,math.sin(pr(t,386.32,.22)*math.pi))*.05
        vo=.42*eo(pr(t,383.45,.3));o=fig(r,T(-1.25,.0+hic,-.15)@RY(-math.pi/2+.35),outfit='tux',c1='#22222b',c2=RED,legs='#1b1b23',glove='#f4f0e6',head=dict(vopen=vo),hands=((.5,1.12,-.3),(.52,1.12,.22)),hr=(.0,-.10*ss(pr(t,383.9,.3)),0))
        # glass
        G_=T(-.42,1.09,.52)@S(1.15);fill=pr(t,382.45,.85)*(1-.72*dk);gl='#58ff3c'
        # the liquid is cut to the inside of the glass at every level (inner wall: r .135 at y .03 to .19 at y .50)
        lv=round(fill*48);ht=.40*lv/48;ri=lambda y:.135+(y-.03)*.117-.006
        lv>0 and r.draw(mesh(f'a2_lq{lv}',lambda b:b.lathe([(0,.032),(ri(.032),.032),(ri(.03+ht),.03+ht),(0,.03+ht)],20,['A','A','B'],GLOSS)),G_,'#35d436','#8dff6a');r.draw(mesh('a2_glass',lambda b:b.lathe([(0,0),(.14,0),(.15,.02),(.205,.50),(.19,.50),(.135,.03)],20,'A',GLOSS)),G_,'#e6fff4',alpha=.35)
        for i in range(6):
            q=(t*1.2+i/6)%1;fill>.2 and P_sphere(r,G_@T(.07*math.cos(i*2.1),.42*fill+.07+q*.5,.07*math.sin(i*2.1)),.028*(1-q*.6),gl,flags=UNLIT|NOSHADOW)
        # straw: over the rim, across, and in under the visor, which he has cracked open for it
        hd=xf(o['head'],(.212,.012,.0));sb=xf(G_,(.0,.10,0));st_=xf(G_,(-.04,.57,-.02));k=eo(pr(t,383.7,.35));fw=o['head'][:3,0]/np.linalg.norm(o['head'][:3,0]);pre=hd+fw*.09+np.array([.03,.01,.0]);hd=hd-fw*.08;rs=st_+np.array([.05,.22,.10]);end=rs+(hd-rs)*k;r.tube([sb,st_,(st_+rs)/2+np.array([-.005,0,0]),rs] if k<.02 else [sb,st_,rs-np.array([.03,.10,.05])*(1-k)-np.array([.06,.06,.0])*k,rs+(pre-rs)*k*.55+np.array([0,.02*k,0]),rs+(pre-rs)*k,end],.018,'#ffffff')
        if sip and dk<1:
            for i in range(5):q=(t*2.2+i/5)%1;w_=[sb,st_,rs-np.array([.06,.06,.0]),rs+(pre-rs)*.55+np.array([0,.02,0]),pre];w_=[np.array(v) for v in w_];j_=min(3,int(q*4));p=w_[j_]+(w_[j_+1]-w_[j_])*(q*4-j_);P_sphere(r,T(*p),.0235,gl,flags=NOSHADOW)
        # label card
        P_board(r,G_@T(0,.24,.200)@RX(-.13),.33,.15,tex('a2_fine',512,214,lambda g:(g.rect(8,8,496,198,'#fffdf0',1,26,16,'#0c7a2a'),g.text('TOTALLY',256,98,86,'#0c7a2a',al='c'),g.text('FINE',256,182,86,'#0c7a2a',al='c'))))
        # the intern
        lean=ss(pr(t,382.0,.5))*(1-ss(pr(t,383.3,.4)));rub=t>384.3;pd_=eio(pr(t,383.95,.35));fo_=eio(pr(t,384.3,.25));mx=lambda a,b,k:tuple(tuple(lerp(u_,v_,k) for u_,v_ in zip(p_,q_)) for p_,q_ in zip(a,b));m='smug' if t<384.5 else 'grin' if t<386.45 else 'shock'
        kw=dict(outfit='team',c1='#d3d9df',c2='#12c6b4',legs='#24323a',skin=3,hair='side',hairc='#1d1a20')
        f=fig(r,T(lerp(.56,1.15,ss(pr(t,383.3,.5))),0,-.25)@RY(-math.pi/2-.55),mood=m,**kw,lean=(.12*lean,0,0),hands=mx(mx(((lerp(.3,.50,lean),lerp(1.0,1.80,lean),.10),(.2,.98,.30)),((.46,1.16,-.22),(.46,1.16,.40)),pd_),((.34,1.10+.03*math.sin(t*16),-.05),(.34,1.10-.03*math.sin(t*16),.05)),fo_) if t<386.45 else ((.1,1.62,-.25),(.1,1.62,.25)),hr=(-.15+.0,.0,0))
        # bow tie and fake moustache
        NM=f['torso']@T(.10,.575,0);r.draw(mesh('a2_bow',lambda b:(b.box(.05,.05,.05),b.cyl(.07,.13,T(0,0,.08)@RX(-math.pi/2),'A',0,4,.01),b.cyl(.07,.13,T(0,0,-.08)@RX(math.pi/2),'A',0,4,.01))),NM,INK)
        fall=ei(pr(t,386.55,.5));MH=f['head']@T(.135+.05*fall,-.052-.35*fall,0)@RX(fall*2);r.draw(mesh('a2_mous',lambda b:(b.tube([(0,0,0),(.004,-.008,.045),(-.012,.02,.10)],[.024,.022,.004],'A',seg=7),b.tube([(0,0,0),(.004,-.008,-.045),(-.012,.02,-.10)],[.024,.022,.004],'A',seg=7))),MH,'#1d1a20')
        # tray and bottle
        if 1:
            tr=f['handR'][:3,3];P_cyl(r,T(*(np.array([tr[0],tr[1]+.05,tr[2]])*(1-pd_)+np.array([1.95,1.103,.62])*pd_)),.30,.025,'#d5dbe6');h=f['handL'][:3,3];rt=lerp(lerp(.2,1.75,lean),0,pd_);B=T(*(h*(1-pd_)+np.array([1.95,1.366,.62])*pd_))@RZ(rt);r.draw(mesh('a2_bot',lambda b:(b.lathe([(0,-.25),(.10,-.25),(.11,.05),(.04,.2),(.04,.34),(0,.34)],14,'A',GLOSS),b.box(.24,.14,.01,T(0,-.08,.10),'B'))),B,'#1f9e3a','#ffffff')
            if 382.42<t<383.3:nk=xf(B,(0,.36,0));tp=xf(G_,(.06,.42*fill+.02,-.03));rm=xf(G_,(.09,.55,-.05));r.tube([nk,(lerp(nk[0],rm[0],.55),max(nk[1],rm[1])+.02,lerp(nk[2],rm[2],.55)),rm,(tp[0]+.01,lerp(rm[1],tp[1],.5),tp[2]),tp],[.03,.03,.028,.024,.022],gl,flags=UNLIT)
        # visor leaks green, plant dies
        if t>385.9:
            for i in range(6):q=(t-385.9)*.8-i*.14;0<q<1.1 and P_smoke(r,(hd[0]+.1+q*.35+.08*math.sin(i*3),hd[1]+.05+q*.8,hd[2]+.05),(.08+q*.22)*(1-q*.6),'#8cff5a',i)
        w=eio(pr(t,386.0,.7));P_cyl(r,T(-2.75,1.09,.62),.17,.28,'#ff8a3c')
        for i in range(6):a=i*1.047;x,z=math.cos(a),math.sin(a);r.tube([(-2.75,1.34,.62),(-2.75+x*.13,1.34+lerp(.45,.28,w),.62+z*.13),(-2.75+x*lerp(.36,.42,w),1.34+lerp(.62,-.10,w),.62+z*lerp(.30,.40,w))],[.03,.05,.012],mixc('#2fd06a','#8a7a3a',w))
        r.cam(spline(t,[(382.0,(.2,1.45,2.5)),(383.3,(-.35,1.55,2.35)),(384.6,(-.7,1.75,2.7)),(386.2,(-.2,1.75,3.3)),(387.3,(-.25,1.7,3.1))]),spline(t,[(382.0,(-.15,1.38,.4)),(383.3,(-.45,1.45,.3)),(384.6,(-.55,1.58,0)),(386.2,(-.35,1.55,0)),(387.3,(-.4,1.5,0))]),46)
    def over(s,t,g,r):
        g.name(t,385.1,387.0,'ROGUE INTERN','definitely a waiter',1830,790,TEAL,'r')
trans(382.1,'tear',.36)
cue(384.3,'slurp',0);
# ============================================================ 19. SAFETY CARD  387.2 - 393.85
def pman(g,x,y,z,pose=0,helm=True,c='#1d2a6b',t=0.):
    """safety card pictogram, seated in profile facing right, origin hip"""
    with g.at(x,y,z):
        W=46;g.stroke([(0,0),(92,-6),(100,104),(138,104)],c,W-8,smooth=False);g.stroke([(0,0),(-6,-120)],c,W+10,smooth=False)
        if pose==0:g.stroke([(0,-104),(62,-54),(120,-70)],c,26,smooth=False)
        elif pose==1:g.stroke([(0,-104),(-46,-160),(-24,-214)],c,26,smooth=False);g.stroke([(0,-104),(56,-150),(48,-214)],c,26,smooth=False)
        elif pose==2:g.stroke([(0,-104),(60,-78),(28,-40)],c,26,smooth=False)
        if helm:g.circle(0,-186,48,INK);g.poly(g.smooth([(6,-206),(46,-206),(52,-184),(44,-170),(6,-172)],True),'#7fe9ff');g.rect(-20,-152,54,14,INK,1,6)
        else:g.circle(0,-182,40,c);g.circle(18,-170,9 if pose==1 else 4,'#ffffff');g.circle(12,-192,5,'#ffffff')
@scene(387.2,393.85)
class SafetyCard:
    """in the unlikely event of poisoning"""
    PX=[(0,0),(1000,0),(0,640),(1000,640)]
    def panel(s,g,i,t):
        n,ti,bg=[('1','IF POISONED','#c9f3ff'),('2','REMAIN CASUAL','#ffe9a8'),('3','OPEN WHEEL','#d5ffd0'),('4','EJECT MEDICINE','#ffd3dc')][i];g.rect(0,0,940,580,bg,1,34,9);g.dots(8,360,924,210,'#ffffff',26,0,.9,.55);g.circle(74,74,48,RED,1,7);g.rect(0,0,940,580,None,1,34,9);g.text(n,74,97,64,'#ffffff',al='c');g.text(ti,142,98,64,INK,maxw=760)
        with g.clip(skia.Path().addRoundRect(skia.Rect.MakeXYWH(6,6,928,568),30,30)):
            if i==0:
                g.rect(150,470,330,60,'#8b93c8',1,14,7);g.rect(150,250,56,250,'#8b93c8',1,20,7);pman(g,280,440,1.12,2);j=math.sin(t*9)*8
                for q in range(5):k=(t*.9+q/5)%1;g.circle(286+math.sin(q*2+t*4)*18,400-k*70,12*(1-k*.5),'#35d13a',1,4)
                with g.at(690,360,1+.03*math.sin(t*6),8):g.poly([(-90,-150),(90,-150),(62,130),(-62,130)],'#ffffff',.9,10);g.poly([(-80,-70),(80,-70),(62,122),(-62,122)],'#4be63c');g.circle(0,20,44,'#ffffff');g.rect(-26,40,52,34,'#ffffff');[g.circle(q,14,12,INK) for q in(-17,17)];[g.line(q,52,q,74,INK,5) for q in(-12,0,12)]
            if i==1:
                for q in range(3):
                    x=[190,480,770][q];g.rect(x-120,470,250,54,'#8b93c8',1,12,7);g.rect(x-120,270,46,230,'#8b93c8',1,18,7);h=q==1;jy=0 if h else -abs(math.sin(t*9+q))*26;pman(g,x-10,440+jy,.95,0 if h else 1,h,'#1d2a6b' if h else '#8a94d6')
                    if h:g.stroke([(560,240),(596,280),(664,186)],GREEN,24,eo(pr(t,388.3,.35)),smooth=False)
                    else:k=eo(pr(t,388.6+q*.1,.25));g.stroke([(x-86,210),(x+96,480)],RED,20,k,smooth=False);g.stroke([(x+96,210),(x-86,480)],RED,20,k,smooth=False)
            if i in(2,3):
                k=back(pr(t,390.3,.4)) if i==2 else 1;cx,cy=300,350
                g.rect(cx-220,cy-120,440,250,'#2b2933',1,90,9);[g.rect(cx+sg*200-44,cy-110,88,230,'#17151d',1,40,8) for sg in(-1,1)];g.rect(cx-104,cy-72,208,126,'#0f0d14',1,10,5);[g.circle(cx+x,cy+y,17,c,1,5) for x,y,c in((-150,-50,YEL),(-150,10,BLUE),(150,-50,ORANGE),(150,10,PINK))]
                if i==2:
                    a=k*118
                    with g.at(cx-104,cy-72,1,0):g.poly([(0,0),(208,0),(208+k*46,-116*k+126*(1-k)),(-k*46+0,-116*k+126*(1-k))],'#5a6bd8',1,8)
                    g.stroke([(560,430),(690,390),(700,250),(600,210)],RED,30,eo(pr(t,390.5,.5)));t>390.95 and g.poly([(610,160),(610,262),(540,206)],RED,ink=0)
                else:
                    e=elastic(pr(t,392.18,.7)) if t>392.18 else 0;x1=lerp(cx,730,e);zz=[(lerp(cx,x1-70,q/14),cy-20+(26 if q%2 else -26)*(1 if 0<q<14 else 0)) for q in range(15)]
                    if e>0:g.stroke(zz,INK,20,smooth=False);g.stroke(zz,'#aab2d8',10,smooth=False)
                    with g.at(x1,cy-20,1.0 if e>0 else .001):
                        g.rect(-90,-52,52,104,'#ffffff',1,8,8);g.poly(g.smooth([(-40,-66),(30,-84),(86,-40),(84,40),(30,76),(-40,62)],True),RED,ink=9);g.stroke([(-20,16),(26,26),(52,2)],INK,8)
                        with g.at(56,-30,1,18):g.rect(-26,-120,52,110,'#ffffff',1,10,8);g.rect(-26,-84,52,44,'#35c8ff');g.line(0,-120,0,-176,INK,9)
    def over(s,t,g,r):
        g.fill('#2f8cff');g.dots(0,0,1920,1080,'#1f6fe0',40,.35,.55)
        # flight path across the whole card
        cam=spline(t,[(387.1,(970,560,.92)),(387.55,(470,270,1.64)),(388.1,(490,270,1.64)),(388.75,(1465,270,1.64)),(390.0,(1480,272,1.66)),(390.55,(480,930,1.5)),(391.4,(490,930,1.54)),(392.0,(1450,930,1.5)),(392.7,(1475,930,1.55)),(393.4,(950,545,.67)),(393.9,(950,545,.68))]);x,y,z=cam
        with g.at(960,500,z,-1.5+math.sin(t*.8)*.8):
            with g.at(-x,-y):
                g.rect(-60,-170,2060,1470,INK,.35,50);g.rect(-80,-190,2060,1470,'#fffdf5',1,50,12);g.text('IN THE UNLIKELY EVENT OF POISONING',950,-68,82,RED,al='c',maxw=1840)
                for i,(a,b) in enumerate(s.PX):
                    with g.at(a,b):s.panel(g,i,t)
trans(387.2,'slide',.3,dir='u')
cue(392.2,'spring',0)
# ============================================================ 20. STEERING WHEEL MEDICINE  393.85 - 398.4
def _tub(b):
    """cutaway cockpit: x forward, sides end below the elbows"""
    side=[(-1.55,.22),(2.3,.22),(2.3,.62),(1.2,.86),(.40,.92),(-1.0,.92),(-1.15,1.02),(-1.55,1.02)]
    for sg in(-1,1):b.extrude(side,.09,T(0,0,sg*.56-.045),'A',GLOSS)
    b.box(3.9,.10,1.2,T(.35,.24,0),'#2a2450');b.box(.42,1.55,.86,T(-1.32,1.0,0)@RZ(.10),'B',0,.10);b.box(.24,.42,.60,T(-1.28,1.72,0)@RZ(.10),'#ffcf3a',0,.08)
    b.box(.30,.44,1.03,T(.52,.74,0),'#3f4fae',0,.04)
    b.loft([kit._ring(w,yb,yt,tp,1,x) for x,w,yb,yt,tp in [(3.5,.08,.24,.36,.9),(3.3,.17,.22,.44,.9),(2.7,.27,.22,.60,.88),(1.9,.42,.22,.74,.85),(1.1,.54,.22,.90,.86),(.66,.60,.22,.95,.88)]][::-1],'A',GLOSS)
    b.box(.36,.05,2.5,T(3.35,.18,0),'#ffffff',GLOSS);b.box(.24,.05,2.4,T(3.10,.30,0)@RZ(-.3),'A',GLOSS);[b.box(.62,.36,.05,T(3.25,.30,sg*1.24),'B') for sg in(-1,1)]
def syringe(r,M,f):
    """needle tip at the origin, needle points along +x; f = how full"""
    r.draw(mesh('a2_syr',lambda b:(b.cyl(.010,.17,T(-.085,0,0)@RZ(-math.pi/2),'#d5dbe6',GLOSS,8,.004),b.cyl(.036,.05,T(-.185,0,0)@RZ(-math.pi/2),'A',GLOSS,12),b.cyl(.105,.03,T(-.215,0,0)@RZ(-math.pi/2),'#ffffff',GLOSS,18),b.cyl(.13,.03,T(-.70,0,0)@RZ(-math.pi/2),'A',GLOSS,18),b.box(.05,.03,.40,T(-.70,0,0),'A',0,.01))),M,ORANGE)
    px=lerp(-.245,-.66,f);r.draw(mesh('a2_syl',lambda b:b.cyl(.082,1,T(-.5,0,0)@RZ(-math.pi/2),'A',GLOSS,18)),M@T(-.232,0,0)@S(max(.004,-.232-px),1,1),'#24d3ff')
    r.draw(mesh('a2_syp',lambda b:(b.cyl(.086,.04,T(-.02,0,0)@RZ(-math.pi/2),'#24222b',0,18),b.cyl(.026,.50,T(-.28,0,0)@RZ(-math.pi/2),'#ffffff',GLOSS,10),b.cyl(.10,.04,T(-.54,0,0)@RZ(-math.pi/2),'A',GLOSS,16))),M@T(px,0,0),ORANGE)
    r.draw(mesh('a2_syb',lambda b:(b.lathe([(.098,-.235),(.098,.235)],18,'A',GLOSS,T(-.46,0,0)@RZ(-math.pi/2)))),M,'#e6fbff',alpha=.34)
    for i in range(4):P_box(r,M@T(-.32-i*.09,0,.099),.012,.07,.004,INK,flags=NOINKI|NOSHADOW)
    return px-.56
@scene(393.85,398.4)
class Medicine:
    """a hatch in the steering wheel, a very large syringe, a man with no opinion about it"""
    HIT=396.92
    def world(s,t,r):
        d=(t-393)*26;r.skyc('#7c2be0','#ff8a3c');r.light(sun=(-.2,.75,.8),shade=(.56,.46,.84),rim=.2,rimc=(1,.7,.25),center=(0,1.1,0),radius=5);r.fog('#ff8a3c',70,.35);P_box(r,T(0,-.05,0),120,.1,11,'#5b4b9a',id=250);P_box(r,T(0,2.4,-5.2),120,6,.2,'#8a35e8',id=241)
        for i in range(12):x=((i*5.2-d)%62.4)-31;P_box(r,T(x,2.6,-5.06),2.4,6,.04,'#a04dff',flags=NOINKI|NOSHADOW,id=241);P_box(r,T(x,3.1,-4.95),1.5,.32,.14,'#ffd35c',flags=UNLIT);P_box(r,T(x,.45,-4.4),5.1,.9,.35,[RED,'#ffffff'][i%2])
        for i in range(10):x=((i*4-d)%40)-20;P_box(r,T(x,.006,-2.4),1.8,.012,.16,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        u=t-s.HIT;B=T(0,.012*math.sin(t*37),0);r.draw(mesh('a2_tub',_tub),B,RED,'#12b8a6')
        P_board(r,B@T(1.45,.50,.608),.82,.41,tex('a2_t16',256,128,lambda g:g.text('16',128,112,130,'#fff4df',al='c')),ds=False)
        for z in(-1.12,1.12):r.draw(mesh('wheelF'),B@T(2.15,.58,z)@S(1.35)@RZ(-d/.58),'#ffffff','#30303a',RED)
        for z in(-1,1):r.tube([xf(B,(1.95,.55,z*.4)),xf(B,(2.15,.6,z*.85))],.035,'#24222b')
        # him: both hands on the grips from first frame to last
        R0=B@T(-.80,.60,0);o=rob(r,R0,**{**sit(.10),'feet':((.95,.02,-.14),(.95,.02,.14)),'knee':((.2,1,-.1),(.2,1,.1))},hands=((.525,.66,-.40),(.525,.66,.40)),hr=(0,0,0))
        W=B@T(-.24,1.27,0)@RY(-math.pi/2)@RX(-.22)@S(.36);swheel(r,W,None);r.tube([xf(W,(0,0,-.1)),xf(B,(.10,1.08,0)),xf(B,(.42,.86,0))],.05,'#17151d')
        # hatch
        op=back(pr(t,395.56,.32))*(1-eio(pr(t,398.12,.25)))
        r.draw(mesh('a2_flap2',lambda b:(b.box(.96,.58,.05,T(0,-.29,.0),'A',GLOSS,.02),b.box(.86,.48,.012,T(0,-.29,.030),'B',NOINK))),W@T(0,.46,.14)@RX(-op*2.0),'#30303c','#12305a')
        op<.03 and P_board(r,W@T(0,.17,.180),.84,.46,tex('a2_dnp2',384,210,lambda g:(g.text('NOTHING',192,92,74,YEL,al='c'),g.text('HIDDEN HERE',192,162,48,'#ffffff',al='c'))),ds=False)
        if op>.05:P_box(r,W@T(0,.16,.122),.84,.48,.01,'#ff2f5a',flags=UNLIT|NOSHADOW)
        # the syringe: out of the hatch on a spring, a look at the target, jab, empty itself, home
        S_=np.array([-.645,1.255,.325])+B[:3,3];h0=xf(W,(0,.16,.12));aim=np.array([-.86,-.42,-.27]);aim/=np.linalg.norm(aim);out=eo(pr(t,395.98,.42));wind=eio(pr(t,396.62,.20));hit=ei(pr(t,396.82,.10));back_=eio(pr(t,397.62,.46))
        gap=lerp(lerp(.34,.50,wind),-.045,hit);T1=S_-aim*gap+np.array([0,.02*math.sin(t*9),0])*(1-hit);k=out*(1-back_)
        if k>.01:
            tip=h0+(T1-h0)*k+np.array([.10,.38,.16])*math.sin(k*math.pi);dr=np.array([-.15,.98,.10])*(1-k)+aim*k;sc=lerp(.18,1,k);X=look(tip,tip+dr)@S(sc);f=1-eio(pr(t,396.96,.46));bk=xf(X,(syringe(r,X,f),0,0));ax=bk-h0;L_=np.linalg.norm(ax)+1e-6;n1=np.cross(ax/L_,(.3,.2,1));n1/=np.linalg.norm(n1);n2=np.cross(ax/L_,n1);n=40;side=np.array([.30,.10,.22])*k
            pts=[h0+ax*(i/n)+side*math.sin(i/n*math.pi)+.046*(math.cos(i*.785)*n1+math.sin(i*.785)*n2) for i in range(n+1)];[r.tube(pts[j:j+9],.013,'#d5dbe6',id=93) for j in range(0,40,8)]
        r.cam(spline(t,[(393.7,(-1.15,2.35,1.75)),(395.3,(-.66,2.0,1.02)),(395.75,(-.60,1.95,1.20)),(396.4,(-.05,1.92,2.55)),(397.2,(.02,1.72,2.45)),(398.5,(.10,1.70,2.75))]),spline(t,[(393.7,(-.05,1.20,0)),(395.3,(-.22,1.26,0)),(395.75,(-.28,1.30,.05)),(396.4,(-.32,1.48,.08)),(397.2,(-.36,1.45,.10)),(398.5,(-.22,1.40,.05))]),44,roll=.02*math.sin(t*2)+.05*math.exp(-max(0,u)*6)*math.sin(max(0,u)*40)*(u>0))
    def over(s,t,g,r):
        u=t-s.HIT
        if 0<=u<.22:g.speed(*r.project((-.645,1.255,.325))[:2],t,40,'#ffffff',.85,260)
        if t>396.2:   # the world gets excited; his pulse does not
            k=eo5(pr(t,396.2,.3))
            with g.at(300-(1-k)*600,760):
                g.rect(-230,-110,460,220,INK,1,20,0,sh=0);g.rect(-218,-98,436,196,'#12305a',1,14);P=[]
                for i in range(44):
                    x=-205+i*5.6;q=(i*.045+t*1.1)%1;P.append((x,30-(70*math.exp(-((q-.5)/.05)**2)-30*math.exp(-((q-.60)/.04)**2))))
                g.stroke(P,'#7dff9a',7,smooth=False);g.text('PULSE',-200,-50,40,'#ffffff','bar9');g.text('52',205,52,118,'#7dff9a',al='r')
        if t>397.35:g.slab('SURVIVED',1440,215,120,GREEN,min(1.4,stampk(t,397.35)),-5)
for c_ in [(395.56,'click',-2),(396.0,'spring',-6),(396.94,'steam',-6)]:cue(*c_)

# ============================================================ 21. THE WALK  398.4 - 405.7
def sheep(r,M,wool='#fff8ee',z=0.):
    r.draw(mesh('a2_sheep',lambda b:([b.sphere(q,T(x,y,zz),'A',MATTE,9,6) for x,y,zz,q in [(0,.62,0,.40),(.28,.66,.12,.28),(.28,.66,-.12,.28),(-.3,.64,.12,.30),(-.3,.64,-.12,.30),(0,.88,0,.26),(0,.62,.24,.28),(0,.62,-.24,.28)]],[b.cyl(.055,.36,T(x,.18,zz),'B',0,7) for x in(-.26,.26) for zz in(-.16,.16)])),M,wool,'#2f2a38');H=M@T(.55,.78-.16*z,0)@RZ(-.5*z);r.draw(mesh('a2_sheeph',lambda b:(b.sphere(.17,S(1.35,1,.9),'B',0,12,8),b.sphere(.13,T(-.08,.13,0),'A',MATTE,9,6),[b.sphere(.07,T(-.06,.03,q)@S(.6,.5,1.6),'B',0,8,6) for q in(-.2,.2)],[b.box(.02,.016,.07,T(.13,.05,q),'#ffffff') for q in(-.08,.08)])),H,wool,'#2f2a38')
@scene(398.4,405.7)
class Walk:
    """one carpet, casino to grid"""
    V=1.95
    def world(s,t,r):
        u=t-398.4;x=-6.4+u*s.V;dw=ss(pr(t,399.5,5.4));top=mixc(mixc('#2a1a90','#6a4fe0',cl(dw*2)),'#38b6ff',cl(dw*2-1));hor=mixc(mixc('#c23fb8','#ff7a5c',cl(dw*2)),'#ffe08a',cl(dw*2-1));sy=lerp(-.05,.30,dw);sund=(.55,sy,-.8)
        r.skyc(top,hor,sun=True,sund=sund,sunsize=.13,sunc='#fff2b0');r.light(sun=(.25,.75,.62),sunc=tuple(lerp(a,b,dw) for a,b in zip((.98,.90,1.10),(1.08,1.0,.90))),shade=(.55,.44,.80),rim=.12,rimc=(1,.8,.4),center=(x,1,0),radius=8);r.fog(hor,120,.65)
        # ---- casino (x<2)
        P_box(r,T(-9,-.06,0),22,.1,12,'#5b1f9e',id=250);P_box(r,T(-9,2.6,-4.6),22,.25,.3,'#ffcf3a')
        for i in range(-9,2):
            xx=i*2.0+.0;P_box(r,T(xx,2.6,-4.6),.5,5.4,.34,'#ffcf3a');P_box(r,T(xx+1,.55,-4.6),1.5,1.2,.24,'#d12a6a');P_box(r,T(xx+1,4.75,-4.6),1.5,1.0,.24,'#d12a6a')
        P_box(r,T(-9,5.35,-4.6),22,.3,.5,'#ffcf3a')
        for i in range(5):  # chandeliers
            cx=-16+i*4.4;P_cyl(r,T(cx,4.6,-2.4),.02,1.2,'#ffcf3a');r.draw(mesh('a2_chand',lambda b:(b.torus(.62,.05,None,'A',GLOSS,20,6),b.torus(.34,.04,T(0,.24,0),'A',GLOSS,16,6),[b.sphere(.09,RY(k*.785)@T(.62,.12,0),'B',EMIS,8,6) for k in range(8)])),T(cx,4.5,-2.4)@RY(t*.2),'#ffcf3a','#fff3c0')
        # gamblers, asleep on their tables
        for i,xx in enumerate((-9.2,-5.6,-2.2)):
            P_cyl(r,T(xx,0,-2.75),.75,.80,'#0fae9e');P_cyl(r,T(xx,.80,-2.75),.82,.07,'#ffcf3a')
            for sg in(-1,1):b=.02*math.sin(t*2+i+sg);fig(r,T(xx+sg*1.12,0,-2.75)@RY(0 if sg<0 else math.pi),outfit='tux' if sg>0 else 'suit',c1=['#2f7d6a','#5a3fb0',BLUE,'#c2410c',PINK,'#3b4a8a'][i*2+(sg>0)],c2=YEL,skin=(i*2+(sg>0))%5,hair=['side','long','bald','puff','short','side'][i*2+(sg>0)],mood='sleepy',**{**sit(.42),'lean':(.75+b,0,0)},hands=((.55,.93,-.3),(.55,.93,.3)),hr=(0,.1,.3));P_cyl(r,T(xx+sg*1.12,0,-2.75),.24,.42,'#d12a6a')
        # counting sheep gave up
        for i,xx in enumerate((-4.4,-.9)):sheep(r,T(xx,0,-1.75)@RY(.25*(1 if i else -1)+math.pi)@S(1.05),z=ss(pr(t,398.6+i*.8,.6)))
        # the arch, x=2
        P_box(r,T(2.0,2.7,-3.2),.8,5.6,3.0,'#ffcf3a');P_box(r,T(2.0,4.9,.2),.8,1.2,4.0,'#ffcf3a');P_screen(r,T(2.42,4.9,.0)@RY(math.pi/2),3.4,.7,sign('EXIT','#ffffff',RED,512,110),frame='#ffffff')
        # ---- the grid (x>2)
        # Z's hang over the sleepers only: they live in the room (behind him) and vanish when he crosses in front
        rpx=r.project((x,1.6,0))[0]
        for j,(xx,zz) in enumerate(((-8.1,-2.45),(-10.3,-2.45),(-4.5,-2.45),(-6.7,-2.45),(-1.1,-2.45),(-3.3,-2.45))):
            for i in range(3):
                q=(t*.55+i/3+j*.23)%1;P_=(xx+q*.35,1.30+q*1.15,zz);px_=r.project(P_)[0];z_=(.26+q*.34)*math.sin(q*math.pi)*ss((abs(px_-rpx)-190)/70)
                z_>.02 and P_board(r,T(*P_)@RZ(.2-q*.4),z_,z_,tex('a2_zed',128,128,lambda g:g.text('Z',64,112,136,'#ffffff','bang','c',ink=18)),ds=False)
        P_box(r,T(27,-.055,0),50,.1,60,'#6d6c84',id=251);P_box(r,T(27,-.03,-30),60,.1,24,'#17c3c8',id=252)
        for i in range(8):P_block(r,T(4+i*8,0,-24-rnd(i)*4),7,8+rnd(i,2)*9,5,['#ffd9a8','#ffc3a0','#fff0d0','#ffb7b0'][i%4],'#ffe97a' if dw<.6 else '#6ab7e8',lit=dw<.55,seed=i)
        for i in range(24):P_box(r,T(3+i*1.8,.45,-5.6),1.76,.9,.3,[RED,'#ffffff'][i%2])
        # the grid: car 16 on pole at the end of the carpet, everybody else behind it
        for gx,zz,tm,nm,dr in((13.6,0,'FER',16,None),(6.4,-4.1,'RBR',3,'VER'),(-99,0,'MER',12,'ANT')):
            if gx<0:continue
            for bz in(-1.25,1.25):P_box(r,T(gx+.6,.004,zz+bz),6.4,.01,.12,'#ffffff',flags=NOINKI|NOSHADOW,id=251)
            P_box(r,T(gx+3.75,.004,zz),.14,.01,2.6,'#ffffff',flags=NOINKI|NOSHADOW,id=251);car(r,T(gx,0,zz),tm,nm,driver=dr,tyre='soft')
        P_box(r,T(19.4,6.0,0),.5,.9,13,RED);[P_box(r,T(19.4,3.0,z),.5,6.0,.5,RED) for z in(-6.4,6.4)];[(P_box(r,T(19.1,5.0,-3.2+i*1.6),.35,1.2,1.0,INK),P_cyl(r,T(18.9,5.0,-3.2+i*1.6)@RZ(math.pi/2),.34,.06,'#ff3a30',flags=UNLIT)) for i in range(5)]
        PB=T(17.4,0,-2.3)@RY(-math.pi/4);r.draw(mesh('a2_p1',lambda b:(b.cyl(.05,2.0,T(0,1.0,0),'#24222b',0,8),b.cyl(.62,.06,T(0,2.3,0)@RX(math.pi/2),'A',0,26))),PB,YEL);P_board(r,PB@T(0,2.3,.045),1.1,1.1,tex('a2_p1t',256,256,lambda g:g.text('P1',128,176,140,INK,al='c')),ds=False)
        for i,(gx,gz) in enumerate(((11.4,-1.9),(15.6,-1.9),(9.6,-2.6),(16.9,1.9),(10.4,2.5))):
            sh=t>402.6+i*.35;fig(r,T(gx,0,gz)@RY(math.atan2(gz,x-gx) if abs(x-gx)>.4 else -math.pi/2),mood='shock' if sh else 'neutral',**dict(CREW,c1=[RED,RED,'#1b2350',RED,'#1b2350'][i],skin=i,hair=['short','puff','bald','side','long'][i]),headset='#24222b',hands=((.1,.72,-.34),(.24,1.52,.14)) if sh and i%2 else None)
        # carpet, unrolling ahead of him
        xe=min(x+2.7,10.0);P_box(r,T((-17+xe)/2,.012,0),xe+17,.03,2.0,'#e3202a',id=248)
        for sg in(-1,1):P_box(r,T((-17+xe)/2,.02,sg*.88),xe+17,.03,.10,'#ffcf3a',flags=NOINKI|NOSHADOW,id=248)
        rr=lerp(.46,.16,pr(x,-7,14));r.draw(mesh('a2_roll',lambda b:(b.cyl(1,2.0,RX(math.pi/2),'A',0,24),b.torus(.62,.05,T(0,0,1.0)@RX(math.pi/2),'B',seg=20,rs=5),b.torus(.3,.05,T(0,0,1.0)@RX(math.pi/2),'B',seg=16,rs=5))),T(xe,rr,0)@RZ(-xe/max(rr,.2))@S(rr,rr,1),'#e3202a','#ffcf3a')
        # Robert
        _,w=walk(u,s.V,.80);sw=x>4.55;w['hands']=(w['hands'][0],(.40,1.06+.012*math.sin(u*9),.20));o_=rob(r,T(x,.03,0),'race' if sw else 'tux',**w,hr=(0,0,0))
        # an espresso, held all night, steaming
        h=o_['handR'][:3,3];P_cup(r,T(h[0]+.08,h[1]+.03,h[2])@S(1.9));[P_smoke(r,(h[0]+.08-q*.30,h[1]+.24+q*.42,h[2]+.03*math.sin(q*9+i)),.045+.06*q*(1-q),'#ffffff',i) for i in range(3) for q in[(t*.8+i/3)%1]]
        # clothes rail between him and us
        rx=4.55
        for xx in(rx-1.0,rx+1.0):P_cyl(r,T(xx,0,1.35),.035,2.0,'#d5dbe6');P_box(r,T(xx,.03,1.35),.1,.06,.8,'#d5dbe6')
        P_box(r,T(rx,2.0,1.35),2.06,.06,.06,'#d5dbe6')
        for i in range(7):
            cx=rx-.84+i*.28;c=[PINK,TEAL,YEL,PURPLE,ORANGE,'#ffffff',BLUE][i];sg=.10*math.sin(t*3+i)*math.exp(-abs(x-cx))*2;r.draw(mesh('a2_garm',lambda b:(b.box(.24,.72,.62,T(0,-.56,0),'A',0,.08),b.box(.22,.62,.17,T(0,-.50,.36)@RX(-.10),'A',0,.05),b.box(.22,.62,.17,T(0,-.50,-.36)@RX(.10),'A',0,.05),b.box(.20,.75,.24,T(0,-1.25,.15),'B',0,.05),b.box(.20,.75,.24,T(0,-1.25,-.15),'B',0,.05),b.tube([(0,-.15,0),(0,.02,0)],.015,'#24222b'))),T(cx,1.98,1.35)@RZ(sg)@RY(.35),c,dark(c,.2))
        o=spline(t,[(398.2,(2.6,1.25,3.4)),(399.8,(1.5,1.7,4.5)),(402.0,(.7,1.6,4.7)),(403.7,(1.2,1.65,4.9)),(404.55,(1.0,1.65,4.7)),(405.15,(-.9,1.72,4.2)),(405.8,(-2.5,1.75,3.6))]);tg=spline(t,[(398.2,(0,1.25,0)),(399.8,(.2,1.45,-.4)),(402.0,(.4,1.5,-.4)),(403.7,(.9,1.45,-.4)),(404.55,(1.7,1.35,-.5)),(405.15,(3.3,1.2,-.6)),(405.8,(4.4,1.1,-.5))]);r.cam((x+o[0],o[1],o[2]),(x+tg[0],tg[1],tg[2]),46)
    def over(s,t,g,r):
        # one long night on a bedside clock
        k=back(pr(t,398.62,.25))*(1-pr(t,402.2,.2));m=int(lerp(60,420,cl((t-398.75)/2.85)))
        if k>0:
            with g.at(1590,190,k,3+(2*math.sin(t*40) if 401.6<t<402 else 0)):
                g.rect(-240,-104,480,208,'#e3202a',1,34,9,sh=12);g.rect(-208,-74,416,148,INK,1,18);g.text('88:88',0,48,150,'#2c2740','bar9','c');g.text(f'{m//60:02d}:{m%60:02d}',0,48,150,'#7dff9a','bar9','c')
trans(398.4,'whip',.3,dir=1)
cue(399.0,'cardboard',-10);cue(403.9,'zip',-1)
# ============================================================ 22. THREE TROPHIES, ONE YACHT  405.7 - 409.6
@scene(405.7,409.6)
class YachtSink:
    """pole, sprint, GP: every trophy puts the yacht lower in the water"""
    def world(s,t,r):
        H=[(407.56,'POLE',2.1,'#ffcf3a'),(408.28,'SPRINT',2.5,'#ffcf3a'),(409.08,'GP',3.1,'#ffcf3a')];r.skyc('#19b5ff','#ffeec0',sun=True,sund=(-.6,.32,-.8),sunsize=.10);r.light(sun=(-.35,.75,.6),shade=(.56,.52,.82),center=(3,1.5,0),radius=9);r.fog('#ffeec0',260,.7);r.toon(inkdist=90);P_box(r,T(0,-.55,0),900,1.0,900,'#12cfc8',flags=MATTEI,id=250)
        for i in range(16):P_block(r,T(-60+i*8.5,-1,-46-rnd(i)*16),8,10+rnd(i,2)*20,7,['#ffd9a8','#ffc3a0','#fff0d0','#ffb7b0'][i%4],'#5a9bd8',seed=i)
        for i in range(5):r.draw(mesh('a2_hill',lambda b:b.sphere(1,None,'A',0,12,8)),T(-90+i*45,-10,-120)@S(46,40+rnd(i)*20,30),'#54a873')
        for i in range(6):yacht(r,T(-26+i*11,-.35+.06*math.sin(t*1.6+i),-22-rnd(i)*8)@RY(.3*i)@S(.9+rnd(i,2)*.5))
        dep=0;tilt=0
        for t0,*_ in H:
            u=t-t0
            if u>0:dep+=.36*(1-math.exp(-u*5)*math.cos(u*13));tilt+=.040*(1-math.exp(-u*4)*math.cos(u*12))
        ps=pr(t,405.4,1.4);Y=T(lerp(-3.2,0,eo(ps)),-.22-dep+.04*math.sin(t*2),0)@RZ(-tilt+.01*math.sin(t*1.7))@S(1.7);yacht(r,Y,mast=False);D=Y@T(0,1.3,0)@S(1/1.7)
        rob(r,D@T(2.75,0,1.05)@RY(-.75)@RZ(0),'race',hands=((.06,.72,-.33),(.06,.72,.33)))
        for i,(t0,n,sc,c) in enumerate(H):
            if t<t0-.32:continue
            q=pr(t,t0-.32,.32);sq_=1-.25*math.sin(pr(t,t0,.22)*math.pi);xx=[2.95,4.15,5.62][i];zz=[-.55,-.70,-.55][i];M=D@T(xx,(1-q)*9,zz)@S(sc*(2-sq_),sc*sq_,sc*(2-sq_));P_troph(r,M,c);P_screen(r,M@T(0,.065,.185),.30,.085,sign(n,INK,'#ffffff',256,72),frame=INK,depth=.01);P_screen(r,M@T(.185,.065,0)@RY(math.pi/2),.30,.085,sign(n,INK,'#ffffff',256,72),frame=INK,depth=.01)
            u=t-t0
            if 0<u<1:
                # water off the hull: many small clear beads and a skirt of foam
                for k in range(54):
                    a=k*.1164+rnd(k,i)*.1;ca,sa=math.cos(a),math.sin(a);v=.55+.6*rnd(k,i+3);y=.05+(2.3+2.6*rnd(k,i+5))*u*v-6.2*u*u
                    y>-.05 and P_sphere(r,T(1.4+ca*(6.6+u*2.6*v),y,sa*(2.15+u*3.0*v)),(.05+.07*rnd(k,9))*(1-u*.4),['#ffffff','#d9f8ff','#aef0f6'][k%3],flags=NOSHADOW)
                for k in range(26):a=k*.2417;q=u*1.25;q<1 and P_sphere(r,T(1.4+math.cos(a)*(6.4+q*1.5),-.05,math.sin(a)*(2.1+q*1.7)),(.16+.24*rnd(k,2))*math.sin(min(1,q*1.1+.12)*math.pi),'#ffffff',flags=NOSHADOW)
        # guests at the stern go up as the bow goes down
        for i in range(4):
            jp=0
            for t0,*_ in H:u=t-t0;jp+=max(0,math.sin(pr(t,t0+.03*i,.35)*math.pi))*.35
            k=folk(i+21);fig(r,D@T(-4.0+i*.98,2.55+jp,.35-.5*(i%2))@RY(-.6),mood='happy' if t<407.5 else ['scream','worried','shock','scream'][i],**k,hands=((.2,1.6,-.36),(.2,1.6,.36)) if t>407.56 else ((.1,.72,-.34),(.34,1.2,.15)))
        r.cam(spline(t,[(405.5,(10.5,1.6,7.4)),(407.3,(9.6,2.3,6.6)),(408.6,(9.9,2.7,7.2)),(409.8,(10.4,2.7,8.2))]),spline(t,[(405.5,(1.0,3.0,0)),(407.3,(2.4,3.0,0)),(408.6,(3.1,2.7,0)),(409.8,(3.0,2.6,0))]),46)
    def over(s,t,g,r):
        g.standings(t,405.85,409.7,8,top=5,y=110,w=340,x=1530)
trans(405.7,'dots',.4)
for t0,g_ in((407.56,-3),(408.28,-1),(409.08,1)):cue(t0,'splash',g_)

# ============================================================ 23. HOW?  409.6 - 418.6
@scene(409.6,411.45)
class Hairpin:
    """the thing he is asking about: a hairpin, a harbour, an empty bed"""
    def world(s,t,r):
        R=9.0;u=t-409.4;a=math.radians(-160+u*50);x,z=R*math.cos(a),-R*math.sin(a);r.skyc('#19b5ff','#ffeec0');r.light(sun=(-.4,.75,.55),shade=(.56,.52,.82),center=(0,0,0),radius=17);r.fog('#ffeec0',240,.7);P_box(r,T(0,-.05,0),70,.1,34,ASPH,id=250);P_box(r,T(0,-.3,-60),400,.2,86,'#12cfc8',flags=MATTEI,id=251)
        r.draw(mesh('a2_hpk',lambda b:[b.tris([(5.6*math.cos(q0),.06,-5.6*math.sin(q0)),(6.5*math.cos(q0),.03,-6.5*math.sin(q0)),(6.5*math.cos(q1),.03,-6.5*math.sin(q1)),(5.6*math.cos(q1),.06,-5.6*math.sin(q1))],[(0,1,2),(0,2,3)],RED if i%2 else '#ffffff',MATTE) for i,(q0,q1) in enumerate(zip(np.linspace(0,2*math.pi,33)[:-1],np.linspace(0,2*math.pi,33)[1:]))]),I4,id=252);P_cyl(r,T(0,0,0),5.6,.10,'#4fc46a',id=253)
        for i in range(5):P_palm(r,T(2.3*math.cos(i*1.257-.6),.1,2.0*math.sin(i*1.257-.6)-1.2)@RY(i)@S(.8+.2*rnd(i)))
        P_rbox(r,T(0,.62,3.9)@RY(.0),4.4,1.04,.35,RED);P_board(r,T(0,.64,4.09),4.1,.80,tex('a2_hpn',1024,180,lambda g:g.text('MONACO',512,148,160,'#ffffff',al='c')),ds=False)
        for i in range(34):   # barrier all the way round
            q=math.radians(-20+i*7.0);P_box(r,T(14.6*math.cos(q),.5,-14.6*math.sin(q))@RY(q+math.pi/2),1.76,1.0,.3,[RED,'#ffffff'][i%2])
        for i in range(9):P_block(r,T(-34+i*8.5,-.2,-30-rnd(i)*6),7.5,10+rnd(i,2)*12,6,['#ffd9a8','#ffc3a0','#fff0d0','#ffb7b0'][i%4],'#5a9bd8',seed=i)
        for i in range(3):yacht(r,T(-18+i*17,-.1+.05*math.sin(t*2+i),-22)@RY(.2*i)@S(1.0))
        h=a+math.pi/2;M=T(x,.02,z)@RY(h+.34);car(r,M,'FER',16,dist=u*30,steer=-.42,driver='PAT',tyre='soft')
        for i in range(14):q=(t*1.9+i/14)%1;b_=a-.32-q*.60;P_smoke(r,(R*1.05*math.cos(b_)+(rnd(i)-.5)*q,.25+q*.7,-R*1.05*math.sin(b_)+(rnd(i,2)-.5)*q),.22+q*.62,'#ffffff',i)
        k=eio(pr(t,410.80,.60));H_=xf(M,(.02,1.0,0));c0=np.array([lerp(3.2,1.2,pr(t,409.6,1.8)),2.2,15.8]);c1=xf(M,(1.50,1.72,.62));c=c0*(1-k)+c1*k;tg=np.array([x*.75,.7,z*.75])*(1-k)+H_*k;r.cam(c,tg,lerp(44,30,k),roll=.05*(1-k))
    def over(s,t,g,r):
        if 409.72<t<411.2:g.bubble('HOW did he drive Monaco...',1310,210,66,back(pr(t,409.72,.2))*(1-pr(t,411.05,.12)),(590,-190),YEL,maxw=560)
def _vein(b):
    n=22
    for j in range(16):
        for i in range(n):
            a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;P=lambda a,k:((5.6+.45*math.sin(a*3+k*.8))*math.cos(a),(4.4+.4*math.cos(a*4+k*.7))*math.sin(a),-k*3.5);b.tris([P(a0,j),P(a1,j),P(a1,j+1),P(a0,j+1)],[(0,1,2),(0,2,3)],['#981b36','#b42844'][(j)%2],MATTE)
def vein(r,d):
    r.skyc('#ffd0a0','#ffd0a0');r.light(sun=(-.35,.5,.95),shade=(.74,.50,.66),center=(0,0,-2),radius=7,shadow=0.,rim=.35,rimc=(1,.8,.6));r.fog('#ffc48a',34,.9)
    for q in range(2):r.draw(mesh('a2_vein',_vein),T(0,0,7.5+d%7.0-q*56),flags=UNLIT|NOSHADOW,id=250)
def cell(r,F,i,sc=1.18,vis=0.):
    """a red blood cell wearing the helmet; F faces +x"""
    r.draw(mesh('a2_cell',lambda b:(b.torus(.62,.30,None,'A',GLOSS,24,12),b.lathe([(0,-.10),(.5,-.12),(.5,.12),(0,.10)],16,'B'))),F@S(sc)@RZ(-.30),'#ff2440','#d0142e',id=(i%20)+1);helmet(r,F@S(sc)@RZ(-.12)@T(-.02,.40,0)@RZ(.12-vis),scale=2.5,id=(i%20)+30)
def germ(r,M,mood,i=0,limp=0.):
    r.draw(mesh('a2_germ',lambda b:(b.sphere(.52,None,'A',GLOSS,16,11),[b.cyl(.09,.26,RY(k*1.05)@RZ(.35+.8*(k%2))@T(.60,0,0)@RZ(-math.pi/2),'B',0,7,.04) for k in range(1,6)],b.cyl(.09,.26,T(0,.60,0),'B',0,7,.04))),M,mixc('#49e03a','#a8b86a',limp),mixc('#1f9e3a','#6a7a3a',limp),id=200+i);r.draw(mesh('a2_gface',lambda b:b.patch([[(.545*math.cos(a)*math.cos(e),.545*math.sin(e),-.545*math.sin(a)*math.cos(e)) for a in np.radians(np.linspace(48,-48,9))] for e in np.radians(np.linspace(34,-34,7))])),M,tex=facetex(mood),flags=NOINKI|NOSHADOW,id=200+i)
def bouncer(r,M,t,point=0.,stare=0.):
    """white blood cell on the door"""
    b_=1+.02*math.sin(t*3);r.draw(mesh('a2_wbc',lambda b:(b.sphere(1.0,S(1,1.08,.92),'A',0,24,16),[b.sphere(.30,T(.80*math.cos(k*.9)*math.cos(.5*math.sin(k*2.1)),.62*math.sin(k*1.7),-.80*math.sin(k*.9))@S(1,.9,1),'A',0,12,8) for k in range(7)])),M@S(b_,2-b_,b_),'#fffdf5',id=190)
    G_=M@T(.90,.26,0)@RZ(-.02);r.draw(mesh('a2_shades',lambda b:([b.box(.10,.24,.44,T(.05,0,q),INK,GLOSS,.04) for q in(-.27,.27)],b.box(.06,.06,.2,T(.04,.05,0),INK),[b.box(.02,.05,.14,T(.106,.05,q-.08),'#7fe9ff') for q in(-.27,.27)],[b.tube([(.04,.05,q*1.7),(-.35,.08,q*2.35)],.03,INK,seg=6) for q in(-.27,.27)])),G_,id=191);P_box(r,M@T(1.0,-.14,0),.04,.05,.34,INK,id=192)
    r.tube([xf(M,(.35,.10,-.92)),xf(M,(.30,-.28,-1.02)),xf(M,(.55,-.60,-.85))],.02,'#24222b')
    a0=xf(M,(.25,-.30,.90));hand=xf(M,(lerp(.95,1.55,point),lerp(-.48,-.02,point),lerp(-.20,.75,point)));r.tube([a0,(a0+hand)/2+xf(M,(.25,-.22,.45))-xf(M,(0,0,0)),hand],[.24,.20,.17],'#fffdf5',id=190);r.tube([xf(M,(.25,-.32,-.90)),xf(M,(.92,-.62,-.62)),xf(M,(.98,-.55,.20))],[.24,.20,.17],'#fffdf5',id=190)
    P_board(r,M@T(1.30,-.42,-.30)@RZ(.10)@RY(math.pi/2),.9,.24,tex('a2_sec',384,102,lambda g:g.text('SECURITY',192,78,72,'#ffffff',al='c',maxw=350),INK),ds=False)
@scene(411.45,413.2)
class ZeroSleep:
    """a vein. The sleep gauge empties; the sheep are leaving"""
    def world(s,t,r):
        d=(t-409.6)*4.6;vein(r,d)
        for i in range(12):
            z=((-i*3.0+d+36)%36)-31;a=i*2.4;R_=2.9+rnd(i,4)*.6;x,y=R_*1.25*math.cos(a),R_*.85*math.sin(a)-.2
            if x<-.2 and z>-9:x=abs(x)+1.0
            cell(r,T(x,y+math.sin(t*2.2+i)*.12,z)@RY(-math.pi/2+(rnd(i,5)-.5)*1.2)@RZ(.25*math.sin(t*1.7+i)),i)
        for i in range(3):   # the casino sheep, drifting out feet up
            q=(t-411.3)*.62-i*.17;sheep(r,T(2.6-i*1.15+q*.8,-1.5+q*2.0+.3*i,-3.2+q*5.0)@RY(-.6+q*2)@RX(math.pi*.75+q*2.2)@S(.92),z=1.)
        # gauge, bolted in the vein
        lv=1-pr(t,411.72,.86);G_=T(-2.35,.15,-1.6)@RY(.34)@RZ(.03*math.sin(t*3));P_rbox(r,G_,1.75,3.55,.34,INK,.10);P_rbox(r,G_@T(0,1.92,0),.70,.30,.30,INK,.06);P_box(r,G_@T(0,0,.175),1.48,3.28,.012,'#3a2a52')
        n=int(math.ceil(lv*8-.001))
        for i in range(8):P_box(r,G_@T(0,-1.42+i*.405,.20),1.30,.33,.05,(GREEN if i>4 else YEL if i>1 else RED) if i<n else '#55447a',flags=UNLIT if i<n else 0)
        if t>412.56 and int(t*8)%2:P_box(r,G_@T(0,-1.42,.22),1.30,.33,.05,'#ff2f3a',flags=UNLIT)
        k=(t-411.45)/1.75;r.cam((lerp(.9,-.2,k),lerp(.5,.2,k),lerp(6.4,5.2,k)),(lerp(-.2,-.5,k),.1,-3),52,roll=lerp(-.10,.04,k))
    def over(s,t,g,r):
        lv=1-pr(t,411.72,.86);x,y,_=r.project((-2.35,2.55,-1.4));g.text('SLEEP',x+30,max(150,y+6),104,'#ffffff',al='c',ink=20,sh=(6,8))
        x,y,_=r.project((-1.05,-.9,-1.1));z=1+.35*(1-pr(t,412.58,.2)) if t>412.58 else 1
        with g.at(x+215,y+20,z,-4):g.text(f'{int(round(lv*100))}%',0,60,170,RED if t>412.56 else '#ffffff',al='c',ink=26,sh=(8,10))
@scene(413.2,415.5)
class Door:
    """a white blood cell checks ID"""
    def world(s,t,r):
        d=5.0+(t-413.2)*.5;vein(r,d);st=t>414.72;P_box(r,T(0,-2.35,-1.5),9,.16,6,'#c4163a',id=251);P_box(r,T(-.4,-2.26,-1.2),5.4,.03,1.5,'#ffcf3a',id=252)
        B=T(2.05,-1.05,-1.5)@RY(-math.pi/2-.62)@S(1.12);bouncer(r,B,t,point=eio(pr(t,414.62,.14))*(1-0))
        for x in(-.45,.62):P_cyl(r,T(x,-2.25,.35),.05,1.05,'#ffcf3a');P_sphere(r,T(x,-1.15,.35),.11,'#ffcf3a',flags=0);P_cyl(r,T(x,-2.25,.35),.22,.06,'#ffcf3a')
        r.tube([(-.45,-1.25,.35),(.09,-1.55,.35),(.62,-1.25,.35)],.055,'#7c4dff')
        kb=eo(pr(t,414.74,.35))
        for i in range(3):
            sx=[-1.30,-2.40,-3.4][i];z=[-.6,-1.1,-1.7][i];hop=abs(math.sin(t*5+i*1.1))*.12*(1-kb);x=sx-lerp(1.4,0,eo(pr(t,413.15+i*.10,.55)))-kb*(.55+.1*i);j=.03*math.sin(t*33+i)*kb
            germ(r,T(x+j,-1.72+hop+[0,.0,.0][i],z)@RY(-math.pi/2+.62-.12*i)@RZ(.22*kb)@S(1.05-.05*i),('smug' if i==0 else 'neutral') if not st else ['scream','shock','worried'][i],i)
        # ID card held up between them
        q=back(pr(t,413.62,.28));C=T(-.62,-.60+.05*math.sin(t*4),.05)@RY(.10)@RZ(.06*math.sin(t*3));q>0 and (P_rbox(r,C@S(q),1.62,1.02,.04,'#ffffff',.012),P_board(r,C@S(q)@T(0,0,.026),1.56,.96,tex('a2_id',624,384,lambda g:(g.rect(0,0,624,92,GREEN),g.text('ID CARD',312,70,64,'#ffffff',al='c'),g.rect(26,118,190,236,'#d5ffd0',1,14,6),g.circle(121,240,66,'#49e03a',1,7),g.circle(100,230,9,INK),g.circle(142,230,9,INK),g.stroke([(98,268),(121,280),(146,264)],INK,7),g.text('NAME',240,160,34,GREY,'bar9'),g.text('POISON',240,216,66,INK,maxw=360),g.text('AMOUNT',240,274,34,GREY,'bar9'),g.text('TRACE',240,336,72,'#1f9e3a',maxw=360)),'#fffdf5'),ds=False))
        if q>0:r.tube([(-1.10,-1.50,-.25),(-1.0,-1.25,.0),xf(C,(-.32,-.46,-.03))],[.07,.06,.05],'#1f9e3a')
        for i in range(8):z=-5-i*2.6;a=i*2.4;cell(r,T(3.3*math.cos(a),2.3*math.sin(a)+.6,z+((t*.6)%2.6))@RY(-math.pi/2),i)
        k=(t-413.2)/2.3;r.cam((lerp(-1.1,.35,ss(k)),lerp(-.1,-.55,k),lerp(5.4,4.35,k)),(lerp(-.2,.25,ss(k)),lerp(-.70,-.62,k),-.9),46,roll=.03*math.sin(t*2))
    def over(s,t,g,r):
        if t>414.70:
            x,y,_=r.project((-.62,-.62,.12));g.stamp('NOPE',x,y+10,128,RED,stampk(t,414.72),-13)
@scene(415.5,417.0)
class Guess1:
    """everyone in the vein stops and looks at whoever is asking"""
    def world(s,t,r):
        d0=26.;d=d0+(t-415.5)*.35;vein(r,d);st=eio(pr(t,415.56,.24))
        for i in range(20):
            z=((-i*1.8+d+36)%36)-32;a=i*2.4;R_=2.6+rnd(i,4)*.7;x,y=R_*1.2*math.cos(a),R_*.85*math.sin(a)-.2;cy=(1.5 if i%2 else -1.4)*(1-st)
            if z>3.4:continue
            cell(r,T(x,y,z)@RY(-math.pi/2+cy)@RZ(.25*math.sin(i)*(1-st)),i,1.2,.08*st)
        for i,(x,y,z) in enumerate(((-.95,-.55,-.6),(1.0,-.65,-1.5),(.1,.35,-3.0))):germ(r,T(x+.05*math.sin(t*31+i),y,z)@RY(-math.pi/2+.2*math.sin(i+1))@S(.82),'worried' if t<415.75 else 'shock',i)
        r.cam((0,.0,lerp(4.7,4.0,pr(t,415.5,1.5))),(0,-.12,-4),52)
    def over(s,t,g,r):
        g.slab('LET ME GUESS.',960,215,130,'#ffffff',min(1.5,stampk(t,415.66)),-4) if t>415.66 else None
@scene(417.0,418.6)
class Guess2:
    """...they already know: the entire bloodstream is meditating"""
    def world(s,t,r):
        d=27+(t-417)*1.2;vein(r,d);r.light(sun=(-.2,.6,.9),shade=(.78,.58,.60),center=(0,0,-2),radius=7,shadow=0.,rim=.45,rimc=(1,.9,.4))
        def yogi(M,i,b):
            cell(r,M,i,1.0,.05);
            for sg in(-1,1):r.tube([xf(M,(.10,-.30,sg*.42)),xf(M,(.52,-.62,sg*.86)),xf(M,(.86,-.74,sg*.18))],[.15,.14,.11],'#ff2440',id=(i%20)+1);r.draw(mesh('shoe'),M@T(.92,-.80,-sg*.10)@RY(sg*1.2)@S(1.6),'#17131c');r.tube([xf(M,(.02,.02,sg*.78)),xf(M,(.22,-.40,sg*1.12)),xf(M,(.50,-.34,sg*.98))],[.10,.085,.075],'#ff2440',id=(i%20)+1);P_sphere(r,T(*xf(M,(.54,-.31,sg*.97))),.10,'#1b1b20')
        k=pr(t,417.0,1.6)
        r.draw(mesh('a2_halo',lambda b:b.torus(1,.05,RX(math.pi/2),'A',EMIS,40,6)),T(0,.12,-1.0)@S(1.55+.06*math.sin(t*4)),'#ffd35c')
        for i,(x,y,z) in enumerate(((0,-.15,0),(-2.35,-.75,-1.5),(2.35,-.75,-1.5),(-1.75,1.35,-3.4),(1.75,1.35,-3.4),(-3.3,.6,-5),(3.3,.6,-5),(0,2.3,-6.5))):
            up_=eo(pr(t,417.0+i*.05,.45));b=.10*math.sin(t*2.6-i*.6);yogi(T(x,y-.9*(1-up_)+b,z)@RY(-math.pi/2)@S(1.0 if i else 1.12),i,b)
        for i in range(3):germ(r,T([-1.25,1.3,.35][i],-2.25+.03*math.sin(t*3+i),[.4,.2,1.0][i])@RY(-math.pi/2+[.4,-.4,.1][i])@RX([1.2,-1.1,.9][i])@S(.62),'dead',i,limp=.6)
        r.cam((lerp(.9,.0,k),lerp(-.3,.35,k),lerp(4.3,6.2,k)),(0,lerp(.0,-.05,k),-1.0),50,roll=lerp(-.06,0,k))
trans(409.6,'ink',.5);trans(411.45,'zoom',.34,col='#ff4a63')
nocap(415.6,417.0)
for c_ in [(412.58,'powerdown',-8),(414.72,'stamp',-1),(417.05,'gong',-6)]:cue(*c_)
# ============================================================ 24. LEVITATION  418.6 - 422.0
@scene(418.6,422.0)
class Levitate:
    """pole slot; nothing is touching the ground"""
    def world(s,t,r):
        r.skyc('#ff9a3c','#fff0b0',sun=True,sund=(.12,.23,-1),sunsize=.24,sunc='#fffbe0',pow=.8,glow=.2);r.light(sun=(-.3,.7,.75),shade=(.58,.42,.74),rim=.12,rimc=(1,.9,.5),center=(0,1.4,0),radius=8);r.fog('#ffd98a',200,.6);P_box(r,T(0,-.05,0),200,.1,60,'#7a6fa0',id=250);P_box(r,T(0,-.3,-60),400,.5,80,'#19c9c4',id=251)
        for sg in(-1,1):
            for i in range(5):P_block(r,T(sg*(12+i*7),0,-26-i*3),7,9+rnd(i+sg)*12,6,['#ffd9a8','#ffb79a','#fff0d0'][i%3],'#8a5ad0',seed=i)
        for bz in(-1.35,1.35):P_box(r,T(bz,.004,.2),.12,.01,7,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        P_box(r,T(0,.004,3.75),2.82,.01,.14,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        up=eo(pr(t,418.4,1.6));cy=.62*up+.06*math.sin(t*2.1);car(r,T(0,cy,0)@RY(-math.pi/2)@RZ(.015*math.sin(t*1.7)),'FER',16,driver=None,tyre='soft')
        ly=cy+1.28*up+.10*math.sin(t*1.8);rob(r,T(0,ly-.10,.25)@RY(-math.pi/2),'race',hip=(0,.36,0),feet=((.36,.10,.26),(.36,.10,-.26)),knee=((.6,.1,-1.4),(.6,.1,1.4)),hands=((.36,.62,-.42),(.36,.62,.42)),elbow=((-.2,-.3,-1),(-.2,-.3,1)),shoe='#17131c')
        for i in range(8):
            a=i*.785+t*.7;P=(math.cos(a)*1.9,ly+.12+.15*math.sin(t*2+i),.25+math.sin(a)*1.3)
            if i%2:r.draw(mesh('wheelR',lambda b:kit._wheel(b,.42)),T(*P)@RY(a)@RX(t+i)@S(.42),'#fff','#30303a',RED)
            else:P_sphere(r,T(*P),.13,YEL)
        for i in range(8):
            sg=-1 if i%2 else 1;x=sg*(2.5+(i//2)*.95);z=1.5-(i//2)*.75;b=abs(math.sin(t*8+i))*.05*(i%3==0);kneel=i in(0,3)
            fig(r,T(x,b,z)@RY(math.pi-.25 if sg>0 else .25),mood=['shock','scream','worried','shock'][i%4],**dict(CREW,skin=i%5,hair=['short','puff','bald','side'][i%4]),headset='#24222b',hr=(0,.32,0),**(dict(hip=(0,.42,0),feet=((.30,0,-.13),(-.32,0,.13)),hands=((.42,1.0,-.06),(.42,1.0,.06))) if kneel else dict(hands=((.12,1.62,-.24),(.12,1.62,.24)) if i%2 else ((.55,1.35,-.15),(.1,.72,.34)))))
        r.cam(spline(t,[(418.4,(-2.6,.7,7.6)),(420.2,(-.6,.95,6.6)),(422.1,(.9,1.35,5.8))]),spline(t,[(418.4,(0,1.4,0)),(420.2,(0,1.85,0)),(422.1,(0,2.05,0))]),44)
    def over(s,t,g,r):g.monk(t,419.45,2,1530,290,dur=2.35)
trans(418.6,'flash',.3,col='#fff3c0')
cue(419.82,'stamp',1);
# ============================================================ 25. LEFT LUNG CLOCKS OFF  422.0 - 426.15
@scene(422.0,426.15)
class Lung:
    def lung(s,g,x,y,z,flip,t,off,hat=True,work=1.):
        """a lung with a face and a job. flip=-1 mirrors the outline"""
        br=1+.05*math.sin(t*(7 if work>1 else 4.2))*(0 if off else 1)*work
        with g.at(x,y,z*br,0):
            P=[(0,-190),(70,-150),(118,-30),(132,110),(96,196),(10,170),(-50,150),(-66,40),(-46,-110)];c='#9aa7c4' if off else '#ff7f9a';g.poly(g.smooth([(a*flip,b) for a,b in P],True),c,ink=11);g.stroke([(a*flip,b) for a,b in [(22,-140),(70,-60),(86,40)]],light(c,.4),12);ex=26*flip
            for sg in(-1,1):
                g.circle(ex+sg*34,10,25,'#ffffff',1,6)
                if off:g.rect(ex+sg*34-27,-18,54,26,c,1,8);g.line(ex+sg*34-25,9,ex+sg*34+25,9,INK,6)
                else:g.circle(ex+sg*34+(5 if work<=1 else 6*math.sin(t*14)),14,10,INK)
            if off:g.stroke([(ex-24,66),(ex,78),(ex+24,64)],INK,8)
            elif work>1:g.poly(g.smooth([(ex-30,62),(ex,48),(ex+30,62),(ex+22,96),(ex-22,96)],True),'#7a1f2b',ink=7)
            else:g.stroke([(ex-26,62),(ex,76),(ex+26,62)],INK,8)
            if hat:
                with g.at(ex-4*flip,-66,1,-4*flip):g.poly(g.smooth([(-72,0),(-60,-50),(0,-78),(60,-50),(72,0)],False),YEL,ink=9);g.rect(-92,-8,184,20,YEL,1,10,8)
    def over(s,t,g,r):
        g.fill('#063b6e');g.dots(0,0,1920,1080,'#0a5a96',36,.7,.25)
        for i in range(12):g.line(i*175,0,i*175,1080,'#0c4c84',3)
        for i in range(7):g.line(0,i*175,1920,i*175,'#0c4c84',3)
        z=spline(t,[(421.9,(1.12,960,590)),(423.0,(1.22,960,600)),(424.0,(1.12,960,585)),(425.2,(1.10,960,585)),(426.2,(1.14,960,590))]);X='#bdf0ff'
        with g.at(960,540,z[0],0):
            with g.at(-z[1],-z[2]):
                # torso, ribs, helmet
                B=[(610,1200),(560,760),(600,480),(740,380),(860,350),(1060,350),(1180,380),(1320,480),(1360,760),(1310,1200)];g.poly(g.smooth(B),'#1c7fc0',.55);g.stroke(B,X,8,a=.8);g.rect(905,300,110,90,'#1c7fc0',.7,20);g.circle(960,170,168,'#0b0d18',1,10,X);g.poly(g.smooth([(845,120),(960,100),(1075,120),(1085,180),(1060,222),(960,232),(860,222),(835,180)],True),'#7fe9ff',ink=9);g.poly([(1000,122),(1050,128),(1040,196),(990,204)],'#ffffff',.55)
                for i in range(6):g.rect(938,395+i*96,44,70,X,.75,12)
                off=t>422.82;wk=2. if t>423.4 else 1.;lx=eio(pr(t,423.95,1.2));bob=abs(math.sin(t*9))*16*(0<lx<1)
                for i in range(5):
                    y=470+i*94
                    for sg in(-1,1):g.stroke([(960+sg*30,y),(960+sg*190,y-34+i*6),(960+sg*330,y+40),(960+sg*345,y+92)],X,17,a=.36)
                # wind pipe
                g.stroke([(960,372),(960,430),(840,500)],'#ff9ab0',26);g.stroke([(960,430),(1080,500)],'#ff9ab0' if not off else '#7787a8',26)
                s.lung(g,800,680,1.1,-1,t,False,True,wk)
                if wk>1:
                    for i in range(6):
                        q=(t*1.7+i/6)%1;a=-2.6+i*.42;x,y=780+math.cos(a)*(150+q*110),560+math.sin(a)*(120+q*90)+q*q*90
                        with g.at(x,y,.8*(1-q*.5),0):g.poly(g.smooth([(0,-26),(17,6),(0,22),(-17,6)],True),'#7fe9ff',ink=5)
                # the empty hook and the sign
                if off:
                    k=back(pr(t,423.0,.35));sw=math.sin((t-423.0)*6)*9*math.exp(-(t-423.0)*1.1) if t>423 else 0
                    if lx<.02 or 1:
                        with g.at(1110,520,k,sw):g.line(0,0,-120,86,INK,8);g.line(0,0,120,86,INK,8);g.circle(0,0,13,YEL,1,6);g.rect(-172,84,344,214,'#fffdf5',1,14,9,sh=9);g.text('OUT TO LUNCH',0,154,46,RED,al='c',maxw=310);g.text('BACK IN',0,202,36,INK,al='c');g.text('20 MIN',0,266,64,INK,al='c')
                # the lung walks out, past the time clock
                if lx<=0:s.lung(g,1120,680 if not off else 690,1.1,1,t,off,not off) if t<423.0 else None
                if t>=423.0:
                    xx=lerp(1120,1690,lx) if lx>0 else 1120
                    if lx<=0:pass
        # time clock on the wall, staff counter
        k0=eo5(pr(t,421.9,.45))
        with g.at(1690+(1-k0)*400,330):
            g.rect(-120,-190,240,430,'#ffb52e',1,22,9,sh=11);g.circle(0,-80,82,CREAM,1,8);q=(t-422)*1.2;g.line(0,-80,52*math.sin(q),-80-52*math.cos(q),INK,9);g.line(0,-80,-34,-62,INK,9);g.text('CLOCK OFF',0,64,40,INK,'bar9','c');g.rect(-74,92,148,26,INK,1,8);pk=pr(t,423.75,.25)*(1-pr(t,424.75,.2))
            if pk>0:g.rect(-56,104+60*(1-pk),112,92,'#ffffff',1,6,6);g.text('L. LUNG',0,166+60*(1-pk),30,RED,'bar9','c')
        with g.at(270-(1-k0)*500,700):
            g.rect(-170,-120,340,250,CREAM,1,18,8,sh=11);g.text('LUNGS ON DUTY',0,-66,40,INK,'bar9','c');n2=t>422.82;kk=1+.35*(1-pr(t,422.82,.25))*n2
            with g.at(0,42,kk):g.text('1' if n2 else '2',0,54,150,RED if n2 else GREEN,al='c')
        # foreground: lung on its way out (outside the ribcage), lunchbox in hand
        if t>=423.0:
            k=eio(pr(t,423.0,.6));out=eio(pr(t,424.9,1.0));x=lerp(1120,1430,k)+out*760;y=lerp(700,660,k)-abs(math.sin(t*8.5))*22*(k>0)*(k<1 or out>0);cz=lerp(1.2,1.25,k)
            for sg in(-1,1):a=math.sin(t*8.5+sg*1.57)*34*((k<1) or out>0);g.stroke([(x+sg*34,y+205),(x+sg*36+a*.4,y+262),(x+sg*38+a,y+300)],INK,17);g.poly(g.smooth([(x+sg*38+a-24,y+288),(x+sg*38+a+44,y+290),(x+sg*38+a+48,y+314),(x+sg*38+a-24,y+314)],True),RED,ink=7)
            s.lung(g,x,y,cz,1,t,False,False);g.stroke([(x+130,y+30),(x+190,y+110),(x+196,y+170)],INK,16);g.rect(x+120,y+170,160,104,TEAL,1,14,8);g.stroke([(x+165,y+170),(x+170,y+142),(x+228,y+142),(x+233,y+170)],INK,9);g.text('LUNCH',x+200,y+238,40,'#ffffff','bar9','c')
        if 424.12<t:
            k=back(pr(t,424.12,.25));w=g
            with g.at(300,330,k,-3):
                g.circle(9,11,150,INK);g.circle(0,0,148,CREAM,1,11);a=pr(t,424.2,1.8)*120*math.pi/180*1.0;P=[(0,0)]+[(122*math.sin(q),-122*math.cos(q)) for q in np.linspace(0,a,20)];g.poly(P,RED,.85);[g.line(118*math.sin(i*.5236),-118*math.cos(i*.5236),134*math.sin(i*.5236),-134*math.cos(i*.5236),INK,8) for i in range(12)];g.line(0,0,112*math.sin(a),-112*math.cos(a),INK,13);g.circle(0,0,14,INK);g.text(f'{int(round(a/(2*math.pi)*60))} MIN',0,222,70,'#ffffff',al='c',ink=14)
        if t>425.1:
            for i in range(14):
                q=(t-425.1)*1.0-i*.05
                if 0<q<1.4:x=893+math.sin(i*2.1+t*3)*12+(i%3-1)*16;y=900-q*640;g.circle(x,y,(14+i%4*4)*(1-q*.4),'#59ea45',1,6)
trans(422.0,'panels',.4)
cue(422.85,'powerdown',-2);
# ============================================================ 26. FORMATION LAP  426.15 - 427.8
@scene(426.15,427.85)
class Formation:
    """the toxins leave by the exhaust"""
    def world(s,t,r):
        r.skyc('#ff8f3c','#fff2b8',sun=True,sund=(-.6,.25,-.9),sunsize=.12);r.light(sun=(-.5,.7,.45),shade=(.62,.46,.74),center=(-4,0,0),radius=15);r.fog('#ffe2a0',200,.6);d=(t-426)*17;P_box(r,T(0,-.05,0),300,.1,11,'#6d6888',id=250);P_box(r,T(0,-.4,-40),600,.5,68,'#17c9c6',id=251);P_box(r,T(0,-.2,30),300,.2,48,'#e9c58a',id=251)
        for i in range(-16,16):x=i*3-(d%6);[P_box(r,T(x,.45,sg*5.7),2.96,.9,.3,[RED,'#ffffff'][i%2]) for sg in(-1,1)]
        for i in range(12):x=((i*11-d)%132)-80;P_block(r,T(x,-.2,-22-rnd(i)*6),8,8+rnd(i,2)*12,6,['#ffd9a8','#ffb79a','#fff0d0'][i%3],'#6ab7e8',seed=i);i%2 or P_palm(r,T(x+4,0,-7.5)@S(1.1))
        for i in range(8):x=((i*7-d)%56)-34;P_box(r,T(x,.004,0),2.6,.01,.16,'#ffffff',flags=NOINKI|NOSHADOW,id=250)
        sw=lambda q:1.5*math.sin(t*2.6-q*.8);ps=pr(t,425.8,2.2);X=[3.2,-7.2,-15.2,-23.2]
        for i,(tm,n,dr) in enumerate((('FER',16,'PAT'),('RBR',3,'VER'),('MER',12,'ANT'),('MCL',4,'BEA'))):
            zz=sw(i) if i else .9*math.sin(t*2.2);car(r,T(X[i],0,zz)@RY((-.16 if i==0 else -.22)*math.cos(t*2.4-i*.8)+ (0 if i==0 else .06*math.sin(t*19+i))),tm,n,dist=d*2,driver=dr if i<3 else 'BEA',tyre='soft')
        z0=.9*math.sin(t*2.2)
        for i in range(30):
            q=(t*1.25+i/30)%1;x=.3-q*21;P_smoke(r,(x,.55+q*1.9+.3*math.sin(i*2),z0*(1-q)+(rnd(i)-.5)*q*5.5),(.22+q*1.35)*min(1,q*7+.3)*(1-max(0,q-.8)*3.5),['#7dff4a','#4fdc38','#b4ff7a'][i%3],i)
        for i in range(3):  # tiny skulls of toxin
            q=(t*.9+i/3)%1;P_board(r,T(-1.5-q*9,1.6+q*1.8,z0+.4+q)@RZ(.2*math.sin(t*5+i)),.9*math.sin(q*math.pi)+.01,.9*math.sin(q*math.pi)+.01,tex('a2_skull',128,128,lambda g:(g.circle(64,54,44,'#ffffff',1,7),g.rect(40,78,48,34,'#ffffff',1,8,7),[g.circle(x,56,12,INK) for x in(47,81)],[g.line(x,90,x,110,INK,5) for x in(54,64,74)])))
        r.cam(spline(t,[(426.0,(8.6,1.3,4.6)),(427.0,(6.8,2.1,5.6)),(428.0,(4.6,3.0,6.6))]),spline(t,[(426.0,(0,.9,0)),(427.0,(-2.2,1.2,0)),(428.0,(-4.5,1.3,0))]),46)
trans(426.15,'whip',.26)
cue(426.3,'steam',-1)
# ============================================================ 27. "I HATE THIS SCRIPT"  427.85 - 431.0
class Crumple:
    """textured sheet that crushes into a ball: M placed, k 0 flat .. 1 ball"""
    NX,NY=26,34
    def __init__(s,W=4.6,H=6.0):
        nx,ny=s.NX,s.NY;u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny));s.uv=np.stack([u,v],-1).reshape(-1,2).astype(np.float32);x=(s.uv[:,0]-.5)*W;y=(.5-s.uv[:,1])*H;s.P=np.c_[x,y,np.zeros(len(x))].astype(float)
        rs=np.random.RandomState(7);s.n1=rs.rand(len(x),3)-.5
        def field(cx,cy,sd):
            g=np.random.RandomState(sd).rand(cy+1,cx+1);a=s.uv[:,0]*cx;b=s.uv[:,1]*cy;i=np.minimum(a.astype(int),cx-1);j=np.minimum(b.astype(int),cy-1);fa,fb=a-i,b-j;return (g[j,i]*(1-fa)+g[j,i+1]*fa)*(1-fb)+(g[j+1,i]*(1-fa)+g[j+1,i+1]*fa)*fb
        s.f=[field(5,7,1)-.5,field(9,12,2)-.5,field(6,5,3)-.5,field(8,9,4)-.5]
        a=(s.uv[:,0]-.5)*2*math.pi*1.02+1.3*s.f[0];e=(.5-s.uv[:,1])*math.pi*1.0+.9*s.f[2];rad=1.12+.62*s.f[1]+.42*s.f[3];s.B=np.c_[rad*np.sin(a)*np.cos(e),rad*np.sin(e),rad*np.cos(a)*np.cos(e)]
        F=[]
        for j in range(ny-1):
            for i in range(nx-1):
                a0=j*nx+i;q=[(a0,a0+nx,a0+nx+1),(a0,a0+nx+1,a0+1)] if (i+j)%2 else [(a0,a0+nx,a0+1),(a0+1,a0+nx,a0+nx+1)];F+=q
        s.F=np.array(F,np.int32);nf=len(F);s.V3=s.F.reshape(-1);s.uv3=s.uv[s.V3];F3=np.arange(nf*3,dtype=np.int32).reshape(-1,3);z=np.zeros((nf*3,3),np.float32)
        s.m=kit.L.t_mesh(nf*3,z,z,np.ascontiguousarray(s.uv3),nf,np.ascontiguousarray(F3),np.full(nf,0xffffffff,np.uint32),np.full(nf,TEX,np.uint8))
    def update(s,k):
        z=(s.f[1]*1.5+s.f[0]*1.8)*math.sin(min(1,k*1.25)*math.pi)**1*.9;Q=s.P*(1-k)**1.0+s.B*k;Q[:,2]+=z*(1-k*.6);sh=1-.35*math.sin(k*math.pi);Q[:,:2]*=sh;V=Q[s.V3];e1=V[1::3]-V[0::3];e2=V[2::3]-V[0::3];N=np.cross(e1,e2);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N=np.repeat(N,3,0);kit.L.t_mesh_update(s.m,np.ascontiguousarray(V.astype(np.float32)),np.ascontiguousarray(N.astype(np.float32)));return s.m
@scene(427.85,431.0)
class Script:
    """the page itself gets crumpled and thrown at us"""
    LINES=['PAGE 112','He voluntarily stopped his','left lung for 20 minutes to','flush the toxins out during','the formation lap.','HELMET','(says nothing)','ENGINEER','Is that... allowed?','HELMET','(still says nothing)']
    YS=[84,158,210,262,314,404,456,534,586,664,716]
    def __init__(s):s.c=Crumple()
    def page(s,t):
        def f(g):
            g.fill('#fffdf3');[g.circle(40,120+i*190,17,'#ffb52e',1,5) for i in range(5)];g.line(84,0,84,1024,'#ff9a9a',4)
            for i,l in enumerate(s.LINES):
                c=l.isupper() or l[0]=='(' or l[:2]=='Is';g.text(l,404 if c else 112,s.YS[i],38,INK,'mono','c' if c else 'l')
            k=pr(t,427.95,.5);g.stroke([(100,132),(700,158),(120,186),(705,212),(110,240),(700,262),(120,296),(560,318)],RED,17,cl(k*1.6));k2=pr(t,428.2,.3)
            if k2>0:
                with g.at(400,905,back(k2),-6):g.text('NO!!!',0,40,190,RED,'bang','c')
        return texlive('a2_page',768,1024,f)
    def world(s,t,r):
        r.skyc('#ffb52e','#ffd76a');r.light(sun=(-.45,.65,.75),shade=(.72,.56,.66),center=(0,0,0),radius=7);P_box(r,T(0,0,-3.2),40,30,.2,'#ff9f2e',id=250)
        for i in range(-9,10):P_box(r,T(i*2.2,0,-3.08),1.1,30,.02,'#ffb04a',flags=NOINKI|NOSHADOW,id=250)
        P_box(r,T(0,-3.4,0),40,.3,8,'#8a4f2a',id=251)
        # bin already full of earlier drafts
        P_cyl(r,T(-4.3,-3.25,-.8),1.05,2.1,'#2f5bff');tx=s.page(t)
        for i in range(9):a=i*2.4;P_smoke(r,(-4.3+math.cos(a)*.55*(i%3>0),-1.0+.25*(i%3),-.8+math.sin(a)*.5*(i%3>0)),.52,'#fffdf3',i+3)
        for i in range(4):P_smoke(r,([-2.4,3.4,4.6,-6.2][i],-2.85,[.5,-.4,.8,.7][i]),.44,'#fffdf3',i+20)
        k=eio(pr(t,428.40,.62));wob=math.sin(t*46)*.05*(0<k<1);an=pr(t,429.05,.40);th=pr(t,429.52,.36);z=.0+(-1.3*math.sin(an*math.pi/2) if th<=0 else -1.3+ei(th)*0+th*th*9.6);y=.15+.45*math.sin(an*math.pi)*1.3-.1*th;x=0
        if th<.88:M=T(x+wob,y,z)@RY(.25*(1-k)*math.sin(t*2)-.2*(1-k)+(t-428.4)*2.6*(t>429.0)*(t-429.0))@RX(-.08+(t-429.0)*2.2*(t>429.0))@S(lerp(1.0,1.12,k)*(1-.14*math.sin(an*math.pi)));r.draw(s.c.update(k),M,tex=tx,flags=TWOSIDE)
        r.cam((.25*math.sin(t*1.1),.2,8.3),(0,.05,0),46,roll=.02*math.sin(t*1.3))
        s.last=th
    def over(s,t,g,r):
        if 427.9<t<429.5:g.bubble('I HATE this script.',1525,240,70,back(pr(t,427.92,.2))*(1-pr(t,429.4,.1)),(380,-170),YEL,maxw=430)
        if t>=429.836:
            u=t-429.836;sl=max(0,u-.28);y=540+3100*sl*sl;q=1+.10*math.sin(min(u,.25)*24)*math.exp(-u*7)
            with g.at(960,y,q,0,sy=q*(1-.0)):
                P=[]
                for i in range(34):a=i/34*2*math.pi;R_=(1140 if i%2 else 1010)*(1+.07*rnd(i,3));P.append((R_*math.cos(a)*1.02,R_*math.sin(a)*.74))
                g.c.save();g.c.translate(16,24);g.poly(P,INK);g.c.restore();g.poly(P,'#fffaea',ink=14)
                # facets and creases
                for i in range(26):
                    a=rnd(i,5)*6.283;b=a+.5+rnd(i,6)*.8;R1=200+rnd(i,7)*700;A=(R1*math.cos(a),R1*.72*math.sin(a));B_=((R1+240)*math.cos(b),(R1+240)*.72*math.sin(b));C=(R1*.45*math.cos((a+b)/2),R1*.45*.72*math.sin((a+b)/2));g.poly([A,B_,C],['#e9dfc8','#ffffff','#d9cdb4','#f3ead6'][i%4]);g.stroke([A,B_,C],INK,5,smooth=False)
                for i,(l,x,yy,ro) in enumerate((('stopped his left',-420,-250,-14),('(says nothing)',360,-120,11),('formation lap',-330,190,8),('ENGINEER',430,250,-17))):
                    with g.at(x,yy,1,ro):g.text(l,0,0,70,INK,'mono','c')
                with g.at(-20,40,1,-12):g.text('NO!!!',0,40,300,RED,'bang','c')
            if u<.4:
                k=back(pr(t,429.88,.12))
                with g.at(1420,300,k,10):g.star(0,0,150,270,12,YEL,0,11,1,.2);g.text('BAP!',0,42,150,RED,'bang','c')
trans(427.85,'tear',.3)
for c_ in [(428.42,'paper',2),(429.88,'bonk',0)]:cue(*c_)
