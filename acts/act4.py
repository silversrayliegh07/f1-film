from film import *
from kit import _ring,_wheel,_hand,_car_body
mesh('wheelF',lambda b:_wheel(b,.34));mesh('wheelR',lambda b:_wheel(b,.42));mesh('hand',_hand);mesh('carbody',_car_body)
import skia,cv2
# =====================================================================  helpers
class ATrack(Track):
    """own road builder: the kit's Track strips are wound face-down (culled), so the road never shows. Immune to a later kit fix."""
    def _chunk(s,i,road,kerb,line,grass,wall):
        a=i*100.;w=s.w/2;b=MB(20);n=21;qs=[a+5.*j for j in range(n)]
        def strip(l0,l1,y0,y1,col,mat=0):
            v=np.array([[s.P(q-s.off,l0,y0),s.P(q-s.off,l1,y1)] for q in qs]).reshape(-1,3);f=[];cc=[]
            for j in range(n-1):p=j*2;f+=[(p,p+1,p+3),(p,p+3,p+2)];c=col(j) if callable(col) else col;cc+=[c,c]
            b.tris(v,f,cc,mat)
        g0=lambda j:grass if (j//5+i)%2 else mixc(grass,'#ffffff',.12)
        strip(-60,-w-1.2,-.10,-.05,g0,MATTE);strip(w+1.2,60,-.05,-.10,g0,MATTE);strip(-w,w,0,0,lambda j:road if (j//5+i)%2 else mixc(road,'#ffffff',.05),MATTE)
        for l in(-2.6,2.6):strip(l-.55,l+.55,.006,.006,dark(road,.20),MATTE|NOINK)
        for l in(-w,w-.28):strip(l,l+.28,.014,.014,line,NOINK)
        for j in range(0,n-1,2):
            v=[s.P(qs[j]-s.off+k*2.6,l,.014) for k in(0,1) for l in(-.09,.09)];b.tris(v,[(0,1,3),(0,3,2)],line,NOINK)
        kc=lambda j:kerb[j%2]
        strip(-w-1.2,-w,.08,.02,kc);strip(w,w+1.2,.02,.08,kc)
        if wall:
            for sg in(-1,1):
                x0=sg*(w+wall[0]);strip(x0-.18,x0+.18,wall[1],wall[1],wall[3])
                for l,fl in((x0-.18,0),(x0+.18,1)):
                    v=[];f=[];cc=[]
                    for q in qs:v+=[s.P(q-s.off,l,-.1),s.P(q-s.off,l,wall[1])]
                    for j in range(n-1):p=j*2;f+=[(p,p+1,p+3),(p,p+3,p+2)];c=wall[2][(j//4)%len(wall[2])];cc+=[c,c]
                    b.tris(v,f,cc,0,flip=bool(fl))
        return b.build()
TK=ATrack('ae-2009',width=14)
PAL=[dict(top='#ff7d3a',hor='#ffe58f',gr='#ffb866',grass='#ffa85c',road='#7d6486',shade=(.66,.44,.62),sunc=(1.10,1.0,.86),rim=.25,rimc=(1,.85,.5),fog='#ffe0a0'),
     dict(top='#ff4f6a',hor='#ffcf7d',gr='#ff8f6e',grass='#f7785f',road='#74538a',shade=(.60,.38,.66),sunc=(1.12,.96,.86),rim=.45,rimc=(1,.75,.4),fog='#ffb98a'),
     dict(top='#8a2fb8',hor='#ff8a9c',gr='#a04cb4',grass='#9a45b8',road='#63479a',shade=(.52,.36,.76),sunc=(1.12,.96,1.0),rim=.6,rimc=(1,.6,.5),fog='#ff8aa8'),
     dict(top='#4a22b0',hor='#e65fc8',gr='#5a37b8',grass='#5230b8',road='#6a5cb4',shade=(.46,.36,.84),sunc=(1.10,1.0,1.08),rim=.45,rimc=(.3,.7,1),fog='#c85fd8'),
     dict(top='#1d0f96',hor='#a04dff',gr='#3a24ae',grass='#3d27b8',road='#7a72cc',shade=(.44,.40,.86),sunc=(1.10,1.08,1.12),rim=.42,rimc=(.15,.75,1),fog='#8a4cf0')]
def env(r,p,center=None,radius=16,sun=(-.4,.75,.55),disc=None,size=.1,fogd=520,gr=True):
    """sunset-to-night look, p=0 gold .. 4 indigo (float). disc = world direction of a visible sun"""
    p=cl(p,0,4);i=min(3,int(p));k=p-i;A,B=PAL[i],PAL[i+1];m=lambda q:mixc(A[q],B[q],k);n=lambda q:tuple(lerp(x,y,k) for x,y in zip(A[q],B[q])) if isinstance(A[q],tuple) else lerp(A[q],B[q],k)
    r.skyc(m('top'),m('hor'),m('hor'),sun=disc is not None,sund=disc if disc is not None else (0,1,0),sunsize=size,sunc='#fff3b8');r.light(sun=sun,sunc=n('sunc'),shade=n('shade'),rim=n('rim'),rimc=n('rimc'),center=center,radius=radius);r.fog(m('fog'),fogd,.85)
    if gr:ground(r,m('gr'),-.12)
    return PAL[int(round(p))]
def road(r,q,p,ahead=420,behind=120,wall=True,tk=TK):
    P=PAL[int(round(cl(p,0,4)))];tk.draw(r,q,ahead,behind,road=P['road'],grass=P['grass'],kerb=('#12b8d8','#ffffff'),line='#ffffff',wall=(8,1.0,['#12c6b4','#ffffff','#2f7bff','#ffffff'],'#ffffff') if wall else None)
def rel(M,d):v=M[:3,:3]@np.array(d,float);return tuple(v)
def lights(r,q,n=8,step=45,on=99,lane=19,tk=TK,h=13):
    """floodlight masts both sides from q on; the first `on` are lit"""
    for i in range(n):
        for sg in(-1,1):P_light(r,tk.M(q+i*step,sg*lane)@RY(sg*math.pi/2),on=i<on,h=h,col='#dff6ff')
def _contours(txt,fn='black'):
    F=skia.Font(_TF[fn],1000);x=0;out=[]
    for g_,w in zip(F.textToGlyphs(txt),F.getWidths(F.textToGlyphs(txt))):
        P=F.getPath(g_);cs=[];cur=None
        if P is None:x+=w;continue
        for vb,pts in P:
            q=[(p.x()+x,-p.y()) for p in pts]
            if vb==skia.Path.kMove_Verb:cur=[q[0]];cs.append(cur)
            elif vb==skia.Path.kLine_Verb:cur.append(q[-1])
            elif vb==skia.Path.kQuad_Verb:
                a,b,c=map(np.array,q[-3:]);cur+=[tuple((1-u)**2*a+2*u*(1-u)*b+u*u*c) for u in(.25,.5,.75,1)]
            elif vb==skia.Path.kConic_Verb:cur+=q[-2:]
            elif vb==skia.Path.kCubic_Verb:cur+=q[-2:]
        out+=cs;x+=w
    return out,x
import gfx as _g
_TF=_g._tf
def _area(c):c=np.array(c);return .5*np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1])
def _inside(p,c):
    r_=False;n=len(c)
    for i in range(n):
        a,b=c[i],c[i-1]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:r_=not r_
    return r_
def word3(txt,depth=.28,fn='black'):
    """extruded lettering, cap height 1, centred on x, base y=0, faces +z. slots A face, B sides"""
    def f(b):
        cs,w=_contours(txt,fn);cs=[[p for i,p in enumerate(c) if i==0 or math.dist(p,c[i-1])>1] for c in cs];cs=[c[:-1] if math.dist(c[0],c[-1])<1 else c for c in cs];cs=[[((x-w/2)/700,y/700) for x,y in c] for c in cs if len(c)>2]
        big=max(cs,key=lambda c:abs(_area(c)));s0=_area(big)>0;outs=[c for c in cs if (_area(c)>0)==s0];hol=[c for c in cs if (_area(c)>0)!=s0]
        for o in outs:
            hs=[h if _area(h)<0 else h[::-1] for h in hol if _inside(h[0],o)];b.extrude(o if _area(o)>0 else o[::-1],depth,T(0,0,-depth/2),'A',0,hs,'B')
    return mesh(f'a4_w_{fn}_{txt}_{depth}',f)
def letters(r,txt,M,c=YEL,side=INK,depth=.28,flags=0):r.draw(word3(txt,depth),M,c,side,flags=flags)
# ------------------------------------------------------- the red pen
_GL={'A':'0,6 2,0 4,6;1,4 3,4','B':'0,0 0,6 3,6 4,4.6 3,3 0,3;0,0 2.6,0 3.4,1.5 2.8,3','C':'4,1 2.6,0 1,.4 0,3 1,5.6 2.6,6 4,5','D':'0,0 0,6 2.4,5.6 4,3 2.4,.3 0,0','E':'4,0 0,0 0,6 4,6;0,3 3,3','F':'4,0 0,0 0,6;0,3 3,3','G':'4,1 2.4,0 .6,1 0,3 .8,5.4 2.6,6 4,5 4,3.2 2.4,3.2','H':'0,0 0,6;4,0 4,6;0,3 4,3','I':'2,0 2,6','J':'3.4,0 3.4,4.6 2,6 .3,5','K':'0,0 0,6;4,0 0,3.4 4,6','L':'0,0 0,6 4,6','M':'0,6 .4,0 2,3.6 3.6,0 4,6','N':'0,6 0,0 4,6 4,0','O':'2,0 .4,1.2 0,3 .5,5 2,6 3.6,5 4,3 3.5,1 2,0','P':'0,6 0,0 3,.2 4,1.7 3,3.3 0,3.4','Q':'2,0 .3,1.4 .3,4.6 2,6 3.7,4.6 3.7,1.4 2,0;2.6,4.2 4.2,6.4','R':'0,6 0,0 3,.2 4,1.7 3,3.2 0,3.3;1.8,3.3 4,6','S':'4,.9 2.4,0 .5,.7 .6,2.3 3.5,3.6 3.7,5.2 2,6 0,5','T':'0,0 4,0;2,0 2,6','U':'0,0 .2,4.8 2,6 3.8,4.8 4,0','V':'0,0 2,6 4,0','W':'0,0 1,6 2,2 3,6 4,0','X':'0,0 4,6;4,0 0,6','Y':'0,0 2,3;4,0 2,3 2,6','Z':'0,0 4,0 0,6 4,6','0':'2,0 .4,1.2 .1,3 .5,5 2,6 3.5,5 3.9,3 3.5,1 2,0','1':'.8,1.4 2.2,0 2.2,6','2':'.2,1.4 2,0 3.8,1.2 3.4,2.8 0,6 4,6','3':'.2,.8 2,0 3.7,1.2 2,2.9 3.8,4.4 2,6 0,5.2','4':'3,6 3,0 0,4 4,4','5':'3.8,0 .6,0 .3,2.7 2.6,2.4 3.9,4 2.4,6 0,5.3','6':'3.4,0 .8,2.4 .2,4.6 2,6 3.8,4.6 2.2,3 .4,4','7':'0,0 4,0 1.4,6','8':'2,2.9 .5,1.6 2,0 3.5,1.6 2,2.9 .2,4.5 2,6 3.8,4.5 2,2.9','9':'3.6,2.4 2,3.2 .3,1.7 2,0 3.7,1.4 3.4,3.6 1.4,6','?':'.2,1.4 2,0 3.8,1.4 2.2,3 2,4.2;2,5.7 2,6','!':'2,0 2,4.2;2,5.7 2,6','-':'.6,3 3.4,3','=':'.3,2 3.7,2;.3,4 3.7,4','.':'1.8,5.8 2,6','(':'3,-.5 1.6,3 3,6.5',')':'1,-.5 2.4,3 1,6.5','~':'0,3.4 1.2,2.4 2.6,3.8 4,2.8',"'":'2,0 1.8,1.4',',':'2,5.4 1.4,7','+':'2,1.4 2,4.6;.4,3 3.6,3',':':'2,1.6 2,1.9;2,4.6 2,4.9','%':'4,0 0,6;.9,.4 .3,1.3 1,2 1.7,1.2 .9,.4;3.2,4 2.5,5 3.2,5.8 3.9,4.9 3.2,4'}
def pstrokes(txt,x,y,size,al='l',sp=1.55,seed=0):
    """single-line handwriting strokes; (x,y)=baseline"""
    s=size/6;w=0;o=[];adv=[(2.6 if ch in"I'.,!:" else 2.4 if ch==' ' else 4)+sp for ch in txt];tot=(sum(adv)-sp)*s;x-=tot*{'l':0,'c':.5,'r':1}[al];cx=0
    for k,ch in enumerate(txt.upper()):
        off=-1. if ch in"I'.,!:" else 0
        for st in _GL.get(ch,'').split(';'):
            if st:o.append([(x+(cx+off+float(a)+(rnd(k*9+i,seed)-.5)*.35)*s,y+(float(b)-6+(rnd(k*7+i,seed+3)-.5)*.35+(rnd(k,seed+5)-.5)*.5)*s) for i,(a,b) in enumerate(p.split(',') for p in st.split())])
        cx+=adv[k]
    return o
def pen(g,x,y,ang=-52,sc=1.,snap=0.):
    """fat red felt tip, nib exactly on x,y"""
    with g.at(x+16,y+22,sc,ang,.28):g.rect(40,-34,560,68,INK,1,30)
    with g.at(x,y,sc,ang):penbody(g)
def penbody(g):
    g.poly([(0,0),(34,-11),(34,11)],'#7a0f14',1,5);g.poly([(30,-12),(78,-28),(78,28),(30,12)],CREAM,1,7);g.rect(76,-36,470,72,RED,1,16,8);g.rect(92,-27,430,16,'#ff7a70',1,8);g.rect(92,16,430,12,'#a8141a',1,6);g.rect(300,-36,150,72,CREAM,1,0,7);g.text('FACTS',375,17,44,RED,al='c');g.rect(540,-26,44,52,'#8f1218',1,12,7)
def pendraw(g,t,t0,dur,strokes,c=RED,w=15,halo='#ffffff',show=True,ang=-52,out=.28,hold=99,sc=1.):
    """the pen writes the strokes one after the other between t0 and t0+dur. halo = outline colour behind the ink"""
    if t<t0-.3 or t>t0+dur+hold:return
    L=[max(1,sum(math.dist(a,b) for a,b in zip(s,s[1:]))) for s in strokes];tot=sum(L);u=cl((t-t0)/dur)*tot;ps=[g.smooth(s) if len(s)>2 else g.path(s,False) for s in strokes];tip=strokes[0][0];acc=0;done=[]
    for s,p,l in zip(strokes,ps,L):
        k=cl((u-acc)/l) if t>=t0 else 0
        if k>0:done.append((p,k));a=g.along(p,k,False);tip=a[:2]
        acc+=l
    if halo:
        for p,k in done:g.stroke(p,halo,w+13,k)
    for p,k in done:g.stroke(p,c,w,k)
    if show and t<t0+dur+out:
        i=eo(pr(t,t0-.3,.28));o=ei(pr(t,t0+dur+.04,out-.04));q=(1-i)+o;pen(g,tip[0]+q*900,tip[1]-q*1000,ang+4*math.sin(t*26)*(t0<t<t0+dur),sc)
def penwrite(g,t,t0,dur,txt,x,y,size,w=None,al='l',**k):pendraw(g,t,t0,dur,pstrokes(txt,x,y,size,al),w=w or size*.16,**k)
def strike(x0,y0,x1,y1,n=2):return [[(lerp(x0,x1,j/6),lerp(y0,y1,j/6)+(rnd(i*9+j,4)-.5)*26+i*22-(n-1)*11) for j in (range(7) if i%2==0 else range(6,-1,-1))] for i in range(n)]
def ring2(x,y,rx,ry,n=1.6,seed=0):return [[(x+rx*(1+.06*rnd(i,seed))*math.cos(-2+i*.42),y+ry*(1+.08*rnd(i,seed+1))*math.sin(-2+i*.42)) for i in range(int(n*15))]]
def arrow2(x0,y0,x1,y1,bend=60,h=52):
    d=math.atan2(y1-y0,x1-x0);mx,my=(x0+x1)/2-math.sin(d)*bend,(y0+y1)/2+math.cos(d)*bend;e=math.atan2(y1-my,x1-mx);return [[(x0,y0),(mx,my),(x1,y1)],[(x1-h*math.cos(e-.5),y1-h*math.sin(e-.5)),(x1,y1),(x1-h*math.cos(e+.5),y1-h*math.sin(e+.5))]]
def scrib(x,y,w,h,n=16,seed=0):return [[(x+(-1 if i%2 else 1)*w*(.35+.15*rnd(i,seed)),y-h/2+h*i/n+rnd(i,seed+2)*h*.1) for i in range(n+1)]]
# ------------------------------------------------------- car in pieces (same geometry as the kit car, so it can explode)
def _parts():
    D={}
    def nose(b):
        st=[(3.02,.05,.22,.30,.9,1),(2.95,.12,.18,.34,.9,1),(2.6,.17,.17,.42,.85,1),(2.1,.22,.17,.52,.8,1),(1.5,.29,.17,.62,.75,1)];b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],'A',GLOSS,caps=(1,1))
    def mono(b):
        st=[(1.5,.29,.17,.62,.75,1),(1.0,.36,.16,.70,.72,1),(.72,.42,.15,.74,.74,1),(.3,.46,.15,.72,.8,1),(-.15,.47,.15,.74,.8,1),(-.42,.46,.15,.80,.7,1)];b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],'A',GLOSS)
    def cover(b):
        st=[(-.42,.46,.15,1.12,.34,1),(-.75,.46,.15,1.14,.28,1),(-1.2,.42,.15,1.02,.2,1),(-1.7,.33,.16,.84,.18,1),(-2.2,.22,.18,.62,.3,1),(-2.55,.12,.2,.46,.5,1)];b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],lambda i,j:'B' if i<2 else 'A',GLOSS);b.extrude([(-.8,1.05),(-1.5,1.1),(-2.35,1.0),(-2.35,.55),(-1.4,.8)][::-1],.03,T(0,0,-.015),'B',GLOSS)
    def pod(sgn):
        def f(b):
            st=[(.52,.16,.40,.60,1,.9,.60),(.45,.24,.30,.66,1,.75,.62),(.1,.29,.22,.66,.95,.6,.63),(-.5,.28,.19,.60,.9,.62,.60),(-1.1,.22,.17,.46,.85,.8,.50),(-1.7,.13,.16,.32,.8,1,.38)];b.loft([_ring(w,yb,yt,tp,bt,x,sgn*z) for x,w,yb,yt,tp,bt,z in st][::-1],lambda i,j:'B' if i<1 else 'A',GLOSS);b.box(1.25,.05,.02,T(-.25,.56,sgn*.905)@RZ(.05),'C')
        return f
    def fw(b):
        for k,(x,y,c,ang,sp) in enumerate([(2.95,.10,.30,-.06,1.84),(2.78,.16,.2,-.28,1.8),(2.66,.24,.17,-.5,1.76)]):b.box(c,.025,sp,T(x,y,0)@RZ(ang),['#17151d','A','C'][k],GLOSS)
        for sgn in(-1,1):b.extrude([(2.62,.07),(3.12,.07),(3.12,.17),(2.9,.36),(2.58,.38)],.03,T(0,0,sgn*.93-.015),'B',GLOSS)
    def rw(b):
        b.box(.34,.035,1.22,T(-2.62,1.0,0)@RZ(-.14),'B',GLOSS);b.box(.2,.03,1.22,T(-2.84,1.09,0)@RZ(-.5),'C',GLOSS);b.box(.22,.03,1.2,T(-2.62,.6,0)@RZ(-.2),'#17151d')
        for sgn in(-1,1):b.extrude([(-2.98,.52),(-2.42,.52),(-2.36,.78),(-2.4,1.12),(-2.98,1.16)],.04,T(0,0,sgn*.62-.02),'B',GLOSS)
    def halo(b):
        h=[(-.36,.92,-.29),(-.1,1.0,-.30),(.25,1.03,-.26),(.52,1.02,-.12),(.60,1.02,0),(.52,1.02,.12),(.25,1.03,.26),(-.1,1.0,.30),(-.36,.92,.29)];b.tube(h,.036,'#17151d',GLOSS,seg=8);b.tube([(.6,1.02,0),(.74,.72,0)],.028,'#17151d',GLOSS)
    def floor(b):
        fl=[(1.0,-.38),(.75,-.72),(-1.35,-.78),(-1.45,-.55),(-2.3,-.5),(-2.3,.5),(-1.45,.55),(-1.35,.78),(.75,.72),(1.0,.38)];b.extrude([(x,-z) for x,z in fl][::-1],.05,T(0,.08,0)@RX(-math.pi/2),'#17151d',MATTE);b.box(.45,.18,.7,T(-2.42,.2,0),'#17151d',MATTE)
    def susp(b):
        for sgn in(-1,1):
            b.box(.07,.09,.2,T(.52,.86,sgn*.55),'B',GLOSS,.02);b.tube([(.5,.83,sgn*.48),(.45,.70,sgn*.33)],.012,'#17131c')
            for (x0,y0,x1,y1) in [(1.55,.5,1.72,.55),(1.95,.42,1.86,.5),(1.55,.27,1.72,.32),(1.95,.25,1.86,.32)]:b.tube([(x0,y0,sgn*.2),(x1,y1,sgn*.72)],.022,'#23202a',seg=6)
            for (x0,y0,x1,y1) in [(-1.35,.5,-1.72,.55),(-2.0,.42,-1.86,.5),(-1.35,.27,-1.72,.32),(-2.0,.25,-1.86,.32)]:b.tube([(x0,y0,sgn*.2),(x1,y1,sgn*.68)],.026,'#23202a',seg=6)
    D['susp']=(susp,(0,.5,0))
    D.update(nose=(nose,(2.2,.35,0)),mono=(mono,(.4,.45,0)),cover=(cover,(-1.4,.65,0)),podL=(pod(-1),(-.4,.4,-.6)),podR=(pod(1),(-.4,.4,.6)),fw=(fw,(2.85,.2,0)),rw=(rw,(-2.7,.85,0)),halo=(halo,(.1,1,0)),floor=(floor,(-.8,.1,0)));return D
PARTS=_parts()
def part(r,n,M,X=I4,team='FER',**kw):
    """piece n of the car; X moves it around its own middle"""
    f,c=PARTS[n];r.draw(mesh('a4_p_'+n,f),M@T(0,.03,0)@T(*c)@X@T(-c[0],-c[1],-c[2]),*TEAMS[team],**kw)
def halo2(b):b.tube([(-.36,.90,-.31),(-.1,.96,-.32),(.25,.97,-.28),(.52,.95,-.13),(.60,.94,0),(.52,.95,.13),(.25,.97,.28),(-.1,.96,.32),(-.36,.90,.31)],.021,'A',GLOSS,seg=8);b.tube([(.6,.94,0),(.74,.72,0)],.018,'A',GLOSS)
def carh(r,M,num=16,dist=0.,tyre='hard'):
    """the Ferrari with a slim cream halo, for close-ups on the helmet (the kit's black halo hides a black helmet)"""
    n=0
    for n in PARTS:
        if n!='halo':part(r,n,M)
    r.draw(mesh('a4_halo2',halo2),M@T(0,.03,0),'#fff4df')
    for (x,z,re) in((1.8,.80,0),(1.8,-.80,0),(-1.8,.76,1),(-1.8,-.76,1)):wheel(r,M@T(x,.43,z)@RZ(-dist/.43),bool(re),tyre)
def wheel(r,M,rear=False,tyre='soft',rim='#30303a'):r.draw(mesh('wheelR' if rear else 'wheelF',(lambda b:_wheel(b,.42)) if rear else (lambda b:_wheel(b,.34))),M,'#ffffff',rim,TYRE[tyre])
def shard(r,M,s=.3,c='#2b2933'):r.draw(mesh('a4_shard',lambda b:b.extrude([(-.5,-.28),(.12,-.42),(.52,.05),(.1,.4),(-.38,.24)],.06,None,'A',GLOSS,(),'B')),M@S(s),c,'#6fd8ee' if c in('#2b2933',INK) else CREAM)
SHC=['#2b2933','#2b2933','#2b2933',RED,'#1b2350',YEL]
def burst(r,t,t0,p,n=22,v=7.,seed=0,life=1.3,s=.3,drift=(0,0,0),cols=SHC):
    u=t-t0
    if not 0<=u<life:return
    for i in range(n):
        a=rnd(i,seed)*6.28;e=.25+rnd(i,seed+1)*1.1;w=v*(.35+rnd(i,seed+2)*.75);q=(p[0]+math.cos(a)*math.cos(e)*w*u+drift[0]*u,max(.05,p[1]+math.sin(e)*w*u-6.5*u*u),p[2]+math.sin(a)*math.cos(e)*w*u+drift[2]*u);shard(r,T(*q)@RX(u*9*rnd(i,3)+i)@RY(i+u*7),s*(.5+rnd(i,seed+4))*(1-ei(u/life)),cols[i%len(cols)])
def sparks(r,t,p,back_,n=16,seed=0,col=YEL,s=1.):
    for i in range(n):
        ph=(t*3.3+rnd(i,seed))%1;f=int(t*3.3+rnd(i,seed));d=np.array(back_)*(1.2+rnd(i,f)*3.2)*ph;q=np.array(p)+d+np.array([(rnd(i,f+1)-.5)*1.1*ph,(.2+rnd(i,f+2)*1.6)*ph-1.6*ph*ph,(rnd(i,f+3)-.5)*1.1*ph])*s
        r.draw(mesh('a4_spk',lambda b:b.box(1,1,1,None,'A',EMIS|NOINK)),look(q,q+d+np.array([0,.02,0]))@S(.30*s*(1-ph)+.03,.035,.035),col,flags=NOSHADOW)
VERK=dict(outfit='race',c1='#24308a',c2=YEL,legs='#24308a',glove='#f4f4f4');ANTK=dict(outfit='race',c1='#dfe5ea',c2='#12c6b4',legs='#dfe5ea',glove='#1b1b20')
CREW=dict(outfit='race',c1=RED,c2='#fff4df',legs='#c4161d',glove='#17131c')
CH=dict(shell=RED,trim='#17151d',stripe='#fff4df',visor='#2a2a36',glint='#7fe9ff')
def tower(g,t,t0,t1,x=1500,y=130,lap=None,order=('VER','ANT','PAT'),hi=None,soft=()):
    """live timing tower: order never changes in this act. soft = codes on red-walled softs (everybody else shows the white hard dot)"""
    lit=lambda c:'#ff2b2b' if c in soft else '#ffffff'
    if t<t0 or t>t1+.25:return
    k=eo5(pr(t,t0,.4))*(1-ei(pr(t,t1,.25)))
    with g.at(x+(1-k)*(1960-x),y):
        g.rect(0,0,330,62,INK,1,6)
        if lap is not None:g.text('LAP',18,45,34,'#ffffff','bar9');g.text(f'{lap}',150,46,44,YEL,al='c');g.text('/58',196,45,34,'#ffffff','bar9')
        else:g.text('LIVE',18,45,34,YEL,'bar9')
        for i,c in enumerate(order):
            yy=70+i*70;P=c==hi;g.rect(0,yy,330,64,YEL if P else CREAM,1,6,5,sh=5);g.rect(0,yy,14,64,DRV[c]['teamColorHex'] if c!='ANT' else TEAL);g.text(str(i+1),44,yy+46,38,al='c');g.text(c,78,yy+46,42);g.circle(290,yy+32,17,'#24222b');g.circle(290,yy+32,12,None,1,5 if c not in soft else 7,lit(c))
def desat(g,k,cx=None,cy=None,R=None,tint=(1.10,.93,.98)):
    """drain colour (k 0..1); inside circle R around cx,cy the colour is back"""
    if k<=0:return
    a=g.arr;y=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY);q=cv2.merge([cv2.convertScaleAbs(y,alpha=c*.92,beta=48) for c in tint]+[np.full_like(y,255)]);o=cv2.addWeighted(a,1-k,q,k,0)
    if R is not None and R>0:m=np.zeros(y.shape,np.uint8);cv2.circle(m,(int(cx),int(cy)),int(R),255,-1);o[m>0]=a[m>0]
    a[:]=o
def warp(g,k,cx=960,cy=480):
    """breathe: k>0 sucks the whole frame towards cx,cy; k<0 blows it out"""
    if abs(k)<.003:return
    if not hasattr(warp,'g'):warp.g=np.mgrid[0:270,0:480].astype(np.float32)*4+1.5
    yy,xx=warp.g;dx=xx-cx;dy=yy-cy;d=np.sqrt(dx*dx+dy*dy)/900;f=1+k*np.exp(-d*d*2.2);mx=cv2.resize(cx+dx*f,(1920,1080)).astype(np.float32);my=cv2.resize(cy+dy*f,(1920,1080)).astype(np.float32);g.arr[:]=cv2.remap(g.arr.copy(),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def bolt(r,a,b,t,w=.03,seed=0,col='#fff7a8',n=9,amp=.14,k=1.):
    """crackling lightning between two points, new shape 15x a second"""
    f=int(t*15)+seed*77;a,b=np.array(a,float),np.array(b,float);P=[a+(b-a)*(i/n)*k+(np.array([rnd(i,f)-.5,rnd(i,f+1)-.5,rnd(i,f+2)-.5])*2*amp if 0<i<n else 0) for i in range(n+1)]
    for p,q in zip(P,P[1:]):
        L_=math.dist(p,q)
        if L_>1e-4:r.draw(mesh('a4_bolt',lambda b:b.box(1,1,1,T(.5,0,0),'A',EMIS|NOINK)),look(p,q)@S(L_*1.05,w,w),col,flags=NOSHADOW)
# ------------------------------------------------------- hotel over the track (own design): lit grid shell, two hulls, a bridge
def _shell(b):
    nu,nv=17,8
    def P(u,v):a=math.pi*(.06+.88*u/nu);w=1+.07*math.sin(v*1.3+u*.5);return np.array([(v-nv/2)*4.6,19*math.sin(a)*w-.3,35*math.cos(a)])
    for i in range(nu):
        for j in range(nv):
            for o in(0,.5):
                u,v=i+o,j+o
                if u>nu-1:continue
                q=[P(u,v+.5),P(u+.5,v),P(u+1,v+.5),P(u+.5,v+1)];c=sum(q)/4;q=[c+(p-c)*.70 for p in q];cc='ABC'[int(rnd(i*3+int(o*2),j)*3)];b.tris(q,[(0,1,2),(0,2,3)],cc,EMIS|NOINK);b.tris(q,[(0,2,1),(0,3,2)],cc,EMIS|NOINK)
    for v in(-.35,nv+.35):b.tube([P(u,v) for u in np.linspace(0,nu,15)],.45,'#ffffff',seg=6)
def _hull(b):
    for f in range(4):
        n=22;E=lambda k,y:[(math.copysign(abs(math.cos(a))**.6,math.cos(a))*17*k,y,-math.copysign(abs(math.sin(a))**.8,math.sin(a))*6.2*k) for a in [2*math.pi*j/n for j in range(n)]];z=1-.05*f
        b.loft([E(z,f*3.1),E(z,f*3.1+1.0)],'#ffffff');b.loft([E(z*.94,f*3.1+1.0),E(z*.94,f*3.1+3.1)],lambda i,j:'A' if (j*5+f*3)%7 else 'B',0)
    b.loft([[(p[0],12.4,p[2]) for p in E(.86,0)],[(p[0],13.2,p[2]) for p in E(.80,0)]],'#ffffff')
def hotel(r,q,t,n=3,step=37,tk=TK,sway=0.):
    cs=['#ff4fd0','#22d8ff','#ffd21a','#7c5cff'];f=int(t*1.6)
    for i in range(n):
        M=tk.M(q+i*step);c=[cs[(f+i+k)%4] for k in range(3)];r.draw(mesh('a4_shell',_shell),M,*c,flags=NOSHADOW)
        for sg in(-1,1):r.draw(mesh('a4_hull',_hull),M@T(0,0,sg*21.5),'#ffe89a','#ff9a5c')
        r.draw(mesh('a4_bridge',lambda b:(b.box(7,1,31,T(0,8.2,0),'#ffffff'),b.box(6.4,2.4,31,T(0,9.9,0),'A',EMIS),b.box(7,.7,31,T(0,11.4,0),'#ffffff'),[b.box(6.6,2.4,.3,T(0,9.9,z),'#ffffff') for z in range(-14,15,4)])),M,'#8ff0ff') if i==1 else None
# ------------------------------------------------------- the reconstruction table
def _mat(g):
    for i in range(33):g.rect(i*64-1,0,3 if i%4 else 6,1024,'#5fe0cf',.55 if i%4 else .9)
    for i in range(17):g.rect(0,i*64-1,2048,3 if i%4 else 6,'#5fe0cf',.55 if i%4 else .9)
    g.rect(24,24,2000,976,None,1,8,8,'#c8fff4')
def table(r,p=0.,rad=9,center=(0,0,0)):
    r.light(sun=(-.5,.78,.4),sunc=(1.08,1.0,.9),shade=(.56,.48,.74),center=center,radius=rad);r.skyc('#ffcf7a','#ff9a5c');r.fog('#ffcf7a',900,.3)
    P_box(r,T(0,-.42,0),60,.6,40,'#c9743a',id=250,flags=MATTEI);P_box(r,T(0,-.06,0),22.4,.12,11.4,'#0f8f86',id=249,flags=MATTEI);r.draw(mesh('a4_matq',lambda b:b.quad(22,11,RX(-math.pi/2))),T(0,.006,0),tex=tex('a4_mat',2048,1024,_mat,'#12b0a2'),flags=NOINKI|MATTEI,id=249)
def toy(r,M,team,num,drv,sc=.34,t=0.,tyre='soft'):
    """wind-up toy car"""
    M=M@S(sc);car(r,M,team,num,driver=drv,dist=t*4,tyre=tyre);r.draw(mesh('a4_key',lambda b:(b.cyl(.07,.7,T(0,.35,0),'A',0,10),b.torus(.27,.09,T(.27,.95,0)@RX(math.pi/2),'A',seg=16,rs=6),b.torus(.27,.09,T(-.27,.95,0)@RX(math.pi/2),'A',seg=16,rs=6))),M@T(-1.0,1.0,0)@RY(t*7),YEL)
def note(r,M,txt,c=YEL,w=1.5,sz=64,al=None):P_board(r,M,w,w*.62,tex('a4_n'+txt+c,512,320,lambda g:[g.text(l,256,(150 if len(txt.split('|'))==1 else 118)+40*(len(txt.split('|'))==1)+i*108,96,INK,'bang','c',maxw=440) for i,l in enumerate(txt.split('|'))],c))
def colander(r,M,t=0.):
    def f(b):
        b.lathe([(2.55,0),(2.75,.06),(2.6,.16)],32,'A',GLOSS);st=[(2.6,.16),(2.5,.75),(2.15,1.35),(1.5,1.9),(.7,2.2),(0,2.28)];b.lathe(st,32,'A',GLOSS);b.lathe([(a-.05,b_) for a,b_ in st[::-1] if a>0],32,'B')
        for k,(R,y,e) in enumerate([(2.56,.46,.16),(2.36,1.05,.52),(1.86,1.64,.80),(1.14,2.07,1.2)]):
            n=[20,18,14,9][k]
            for i in range(n):b.cyl(.13,.05,RY((i+.5*(k%2))*2*math.pi/n)@T(R,y,0)@RZ(-math.pi/2+e),'C',EMIS|NOINK,8)
        for s_ in(-1,1):b.torus(.42,.09,T(s_*2.75,.1,0)@RY(math.pi/2 if s_<0 else -math.pi/2)@RY(math.pi/2*0),'B',seg=12,rs=6)
    r.draw(mesh('a4_col',f),M,'#dfe6f2','#8f9ab8',['#22d8ff','#ff4fd0','#ffd21a'][int(t*2)%3])
# =====================================================================  1 SATURDAY, AS HE REMEMBERS IT
def toyroad(r,z=1.2,w=2.0,x0=-11,x1=11):
    P_box(r,T((x0+x1)/2,.012,z),x1-x0,.02,w,'#6a5f86',flags=NOSHADOW|MATTEI,id=248)
    for i in range(int((x1-x0)/1.0)):P_box(r,T(x0+.5+i,.026,z),.5,.01,.07,'#ffffff',flags=NOSHADOW|NOINKI|MATTEI,id=248)
    for s_ in(-1,1):
        for i in range(int((x1-x0)/.6)):P_box(r,T(x0+.3+i*.6,.03,z+s_*(w/2+.08)),.6,.05,.16,[RED,'#ffffff'][i%2],flags=NOSHADOW|NOINKI,id=247)
def hotel_toy(r,x,z,t,note_=True):
    for s_ in(-1,1):
        for k,(c,o) in enumerate([(PURPLE,.05),(YEL,-.08),(PINK,.04)]):P_box(r,T(x+o,.02+.22+k*.42,z+s_*2.15)@RY(o),2.3,.40,1.0,c);P_box(r,T(x+o,.02+.22+k*.42,z+s_*2.15)@RY(o)@T(.02,0,0),2.31,.28,.96,'#fff4df')
    colander(r,T(x,1.32,z),t)
    if note_:note(r,T(x-.2,3.95,z+.9)@RY(.1)@RX(-.35),'HOTEL|(trust me)',YEL,1.75)
trans(605.6,'panels',.5)
def pentip(g,st,k):
    """where the nib is after fraction k of all strokes"""
    L=[max(1,sum(math.dist(a,b) for a,b in zip(q,q[1:]))) for q in st];u=cl(k)*sum(L)
    for q,l in zip(st,L):
        if u<=l:return g.along(q,u/l)[:2]
        u-=l
    return st[-1][-1]
@scene(605.6,611.2)
class SatBox:
    """a shoebox of toy cars is tipped out: pure chaos, all right?"""
    TM=['FER','RBR','MER','MCL','AST','ALP','WIL','RBU','HAA','AUD','CAD','MER','FER']
    def __init__(s):s.lb=tex('a4_boxl',512,256,lambda g:(g.text('SATURDAY',256,118,96,INK,'bang','c'),g.text('(as I remember it)',256,196,54,RED,'bang','c')),'#e8b878')
    def world(s,t,r):
        table(r,rad=8,center=(-1,0,0));toyroad(r);hotel_toy(r,6.0,1.2,t);tp=eio(pr(t,605.75,.5));B=T(-8.2,.02,-.6)@T(1.5,0,0)@T(0,1.3*tp+math.sin(pr(t,606.2,.9)*22)*.06,0)@RZ(-2.0*tp)@T(-1.5,0,0);s.dc={}
        for a in [((0,.06,0),(3.2,.12,3.6)),((0,1.0,1.75),(3.2,2,.1)),((0,1.0,-1.75),(3.2,2,.1)),((-1.55,1.0,0),(.1,2,3.6)),((1.55,1.0,0),(.1,2,3.6))]:P_box(r,B@T(*a[0]),*a[1],'#e0a860')
        P_board(r,B@T(0,1.0,1.83),2.9,1.45,s.lb)
        for i in range(13):
            x=-4.6+(i%5)*2.35+(i//5)*.5;z=[-3.6,3.9,-1.35][i//5]+(rnd(i)-.5)*.4
            if i==9:x,z=5.0,5.7
            if i==11:x,z=1.6,1.2
            if i==12:x,z=-1.4,1.2
            t0=606.12+i*.075;k=pr(t,t0,.72);p0=xf(B,(-.4+rnd(i)*.7,.9,-1.1+rnd(i,2)*2.2));y=lerp(p0[1],.03,k)+3.4*k*(1-k)*2.0;b=t-t0-.72;y+=abs(math.sin(b*11))*.5*math.exp(-b*4) if b>0 else 0;c=max(0,t-607.92);R=(.35 if i<11 else 0)*ss(pr(t,607.92,.5));a=c*(5.5 if i%2 else -5.5)+i;xx=lerp(p0[0],x,k)+4*k*(1-k)*max(0,.2-x)*.75+R*math.cos(a);zz=lerp(p0[2],z,ss((k-.42)/.58))+R*math.sin(a);s.dc[i]=(x,z)
            h=a+(math.pi/2*(-1 if i%2 else 1)) if c>0 and i<11 else i*2.1*k
            if i==11:h=0;xx+=c*.10+9*max(0,t-610.2)**2
            if i==12:h=0;xx+=c*.25
            if t<t0:continue
            hd=-(a+math.pi/2*(1 if i%2 else -1)) if c>0 and i<11 else (i*2.1+(1-k)*7 if i<11 else (1-k)*6);hd=lerp(i*2.1,hd,1) if i<11 else hd
            toy(r,T(xx,y,zz)@RY(hd)@RX((1-k)*8+(0 if k<1 else 0))@RZ((1-k)*5),s.TM[i] if i<11 else ('RBR','FER')[i-11],[44,33,63,4,14,10,23,30,31,5,77,3,16][i],['HAM','VER','ANT','LEC','BEA','LEC','BEA','VER','HAM','BEA','LEC','VER','PAT'][i],t=c)
            if c>0 and i<11 and i%2:
                for j in range(2):q=(c*1.6+j*.5+i*.13)%1;P_smoke(r,(xx-R*.9*math.cos(a)*(q),.12+q*.4,zz-R*.9*math.sin(a)*q),.10+.22*q*(1-q)*2,'#fff1d6',i+j)
        c=spline(t,[(605.4,(-6.2,4.6,7.8)),(606.6,(-3.2,3.3,6.6)),(608.2,(-1.2,5.6,8.8)),(609.6,(-2.2,3.6,7.6)),(610.55,(-1.5,1.1,2.6)),(611.4,(4.6,.75,1.2))]);g_=spline(t,[(605.4,(-7.6,1.2,0)),(606.6,(-3.6,.6,.2)),(608.2,(.2,.3,.3)),(609.6,(1.4,.5,.6)),(610.55,(5,.9,1.2)),(611.4,(9,.7,1.2))]);r.cam(c,g_,44)
    def over(s,t,g,r):
        # a paper label carries the word, so the dome behind it never eats a letter; the arrows are tied to two spinning toys
        if 607.7<t<610.9:
            k=back(pr(t,607.72,.24));out=ei(pr(t,610.55,.3));ar=[]
            for j,(i,x0,b_) in enumerate(((7,800,30),(8,1130,-30))):x,z=s.dc[i];ar.append((x0,r.project((x,.55,z)),b_,pr(t,608.98+j*.3,.26)*(1-pr(t,609.72,.14))))
            for x0,p,b_,q in ar:
                if q>0:
                    st=arrow2(x0,265,p[0],p[1]-18,b_,50)
                    for w_,c_ in((30,'#ffffff'),(16,RED)):
                        g.stroke(st[0],c_,w_,min(1,q*1.5))
                        if q>.66:g.stroke(st[1],c_,w_,(q-.66)*3)
            with g.at(930,162-out*420,k,-2):
                g.rect(-430,-118,860,236,CREAM,1,14,8,sh=12);g.rect(-60,-140,120,44,'#ffd66b',.95,3,4)
                for w_,c_ in((44,None),):
                    pendraw(g,t,607.95,.75,pstrokes('CHAOS',0,72,158,'c'),w=28,halo=None,show=False)
                pendraw(g,t,610.0,.26,strike(-330,100,330,92,1),w=14,halo=None,show=False)
            if t<610.4:  # the pen itself: writes, points the two arrows out, underlines, leaves
                ps=pstrokes('CHAOS',930,234,158,'c');tip=s.tip(g,ps,pr(t,607.95,.75));x,y=tip
                if t>608.7:
                    A=[g.along(arrow2(x0,265,p[0],p[1]-18,b_,50)[0],min(1,pr(t,608.98+j*.3,.26)*1.1))[:2] for j,(x0,p,b_,_) in enumerate(ar)];e=ss(pr(t,608.74,.22));f=ss(pr(t,609.24,.05));q=[lerp(m,n,f) for m,n in zip(*A)];x,y=lerp(x,q[0],e),lerp(y,q[1],e)
                if t>609.8:e=ss(pr(t,609.8,.18));x,y=lerp(x,600,e),lerp(y,262,e)
                if t>610.0:x,y=lerp(600,1262,pr(t,610.0,.26)),lerp(262,250,pr(t,610.0,.26))
                i_=1-eo(pr(t,607.62,.3));o=ei(pr(t,610.26,.2));pen(g,x+(i_+o)*900,y-(i_+o)*1000,-52)
    def tip(s,g,st,k):
        L=[max(1,sum(math.dist(a,b) for a,b in zip(q,q[1:]))) for q in st];u=k*sum(L)
        for q,l in zip(st,L):
            if u<=l:return g.along(q,u/l)[:2]
            u-=l
        return st[-1][-1]
cue(606.2,'cardboard',0)
# =====================================================================  2 CARBON CONFETTI UNDER THE HOTEL
trans(611.2,'zoom',.36,x=1160,y=470,col='#22d8ff')
HITS=[612.38,612.98,613.36,614.06]
def gapf(t):
    """half distance between the two cars: wheels touch (.985) exactly on each hit"""
    g_=1.75
    for h in HITS:g_=min(g_,.985+abs(t-h)*3.6 if abs(t-h)<.4 else 9)
    return g_
@scene(611.2,615.05)
class HotelBang:
    def world(s,t,r):
        u=t-611.2;q=1640+u*44;M=TK.M(q);P=env(r,.55+u*.03,sun=rel(M,(.5,.7,.6)),disc=rel(M,(-.9,.16,-.42)),size=.13,radius=13);road(r,q,.4,420,180);hotel(r,1660,t,5);lights(r,1500,3)
        g_=gapf(t);k=max(0,1-min(abs(t-h) for h in HITS)*5);sw=math.sin(u*2.4)*.7;MV=TK.M(q+.5+math.sin(u*1.7)*.8,sw-g_,yaw=-.008*k+.012);MP=TK.M(q-.3-math.sin(u*1.7)*.8,sw+g_,yaw=.008*k-.012)
        car(r,MV@T(0,.10*k,0)@RX(-.10*k),'RBR',3,driver='VER',dist=q,tyre='med',steer=-.12*k);car(r,MP@T(0,.10*k,0)@RX(.10*k),'FER',16,driver='PAT',dist=q,tyre='med',steer=.12*k)
        ct=TK.P(q+1.9,sw,.45)
        for i,h in enumerate(HITS):
            burst(r,t,h,TK.P(q+1.6,sw,.7),30,7.5,seed=i*5,life=.95,s=.42,drift=rel(M,(-9,1.2,0)))
        if k>.05:sparks(r,t,ct,rel(M,(-1.6,0,0)),int(26*k),1)
        for i in range(46):  # confetti that hangs in the air, streaming past
            z=-8+rnd(i,1)*16;x=34-((u*44+rnd(i,2)*70)%70);y=.4+rnd(i,3)*6+math.sin(t*3+i)*.3
            if t>612.4 and x<16:shard(r,M@T(x,y,z)@RX(t*5+i)@RY(i+t*3),.16+.2*rnd(i,4),SHC[i%6])
        cx=spline(t,[(611,(11,1.1,3.2)),(612.4,(7.0,.75,2.2)),(613.4,(6.4,1.0,-2.6)),(614.2,(8.4,2.6,-1.0)),(615.2,(13,4.4,1.5))]);sh=.09*k*math.sin(t*90);r.cam(xf(M,(cx[0],cx[1]+sh,cx[2])),xf(M,(-1.0,lerp(.9,2.2,pr(t,613.8,1.2)),sw)),48,roll=.10*math.sin(u*1.8)+.04*k)
    def over(s,t,g,r):
        for i,h in enumerate(HITS):
            if h<=t<h+.42:
                k=back(pr(t,h,.12));x,y=[(560,232),(1500,226),(420,250),(1470,226)][i]
                with g.at(x,y,.78*k*(1-ei(pr(t,h+.3,.12))),-9+i*6):g.star(0,0,170,290,12,[YEL,'#ffffff',ORANGE,YEL][i],ink=11,jag=.25,seed=i);g.text(['BANG','CRACK','CRUNCH','BONK'][i],0,52,[165,140,128,170][i],RED,'bang','c')
        if t>614.72:g.fill('#ffffff',.0)
for h in(612.38,614.06):cue(h,'clank',-2)
cue(611.35,'engine_pass',-3)
# =====================================================================  3 THE BRAKING CONTEST
class PTrack(ATrack):
    """a road along any heading function h(q): lets us draw a real chicane"""
    def __init__(s,name,hf,length,width=13.):
        n=int(length/2)+1;s.c=np.arange(n)*2.;s.h=np.array([hf(q) for q in s.c]);d=np.c_[np.cos(s.h),-np.sin(s.h)]*2.;s.C=np.vstack([[0,0],np.cumsum((d[1:]+d[:-1])/2,0)]);s.len=length;s.w=width;s.elev=0;s.key=name;s.off=0.;s.k=np.gradient(s.h,s.c);s.ch={}
    def _chunk(s,i,road,kerb,line,grass,wall):
        a=i*100.;w=s.w/2;b=MB(20);n=51;qs=[min(s.len-.01,a+2.*j) for j in range(n)]
        def strip(l0,l1,y0,y1,col,mat=0):
            v=np.array([[s.P(q,l0,y0),s.P(q,l1,y1)] for q in qs]).reshape(-1,3);f=[];cc=[]
            for j in range(n-1):p=j*2;f+=[(p,p+1,p+3),(p,p+3,p+2)];c=col(j) if callable(col) else col;cc+=[c,c]
            b.tris(v,f,cc,mat)
        strip(-w-4.0,-w-1.5,-.06,-.03,grass,MATTE);strip(w+1.5,w+4.0,-.03,-.06,grass,MATTE);strip(-w,w,0,0,lambda j:road if (j//5+i)%2 else mixc(road,'#ffffff',.05),MATTE)
        for l in(-w,w-.28):strip(l,l+.28,.014,.014,line,NOINK)
        kc=lambda j:kerb[j%2];strip(-w-1.5,-w,.10,.02,kc);strip(w,w+1.5,.02,.10,kc)
        for sg in(-1,1):
            x0=sg*(w+4.2);strip(x0-.2,x0+.2,1.05,1.05,'#ffffff')
            for l,fl in((x0-.2,0),(x0+.2,1)):
                v=[];f=[];cc=[]
                for q in qs:v+=[s.P(q,l,-.1),s.P(q,l,1.05)]
                for j in range(n-1):p=j*2;f+=[(p,p+1,p+3),(p,p+3,p+2)];c=wall[(j//4)%len(wall)];cc+=[c,c]
                b.tris(v,f,cc,0,flip=bool(fl))
        return b.build()
CHI=PTrack('a4_chi',lambda q:1.0*(ss((q-300)/17)-ss((q-323)/17)),700,12.)
@scene(615.05,618.6)
class OutBraked:
    """boards 100, 50, 0, TOO LATE: Max brakes at 100, Robert reads them all, then dives up the inside of a real left-right"""
    BD=[(212,'100',INK,'#ffffff'),(250,'50',INK,'#ffffff'),(279,'0','#ffffff',RED),(296,'TOO LATE','#ffffff',PURPLE)]
    CUT=616.75
    def pq(s,t):return spline(t,[(614.8,172),(615.6,217),(616.3,257),(616.95,292),(617.35,308.5),(617.8,325),(618.3,346),(618.8,372)])[0] if 0 else float(np.interp(t,[614.8,616.95,617.15,617.4,617.8,618.3,618.8],[172,292,300,308.5,320,337,360]))
    def vq(s,t):return float(np.interp(t,[614.8,615.45,616.0,616.6,617.2,617.8,618.8],[181,218,243,264,283,296,322]))
    def pl(s,q):return keys(q,[(150,-1.7),(284,-1.7),(298,-3.3),(309,-4.2),(320,0),(332,4.0),(346,3.0),(366,0)])
    def vl(s,q):return keys(q,[(150,1.9),(288,1.9),(309,-3.0),(321,0),(332,3)])
    def mat(s,q,lf):l=lf(q);dl=(lf(q+1)-lf(q-1))/2;return CHI.M(q,l,yaw=-math.atan(dl))
    def world(s,t,r):
        qp,qv=s.pq(t),s.vq(t);B2=t>=s.CUT;MP,MV=s.mat(qp,s.pl),s.mat(qv,s.vl);M=CHI.M(qp)
        cen=CHI.P(312,0) if B2 else CHI.P(qp,0);env(r,.8,sun=(.15,.8,-.55),disc=(-.72,.13,.60) if not B2 else None,size=.12,radius=26 if B2 else 14,center=tuple(cen));CHI.draw(r,qp,260,170,road='#7a5a8c',grass='#ff9a6a',kerb=(RED,'#ffffff'),wall=('#12c6b4','#ffffff','#2f7bff','#ffffff'))
        for q,tx,c,b in s.BD:
            w=2.3 if len(tx)<4 else 5.0;B=CHI.M(q,8.6)@RY(-.45);P_box(r,B@T(0,1.0,.14),.16,2.0,.1,'#7d8094');tt=sign(tx,c,b,512 if w<3 else 1024,384 if w<3 else 256);P_screen(r,B@RY(math.pi)@T(0,2.6,0),w,1.9,tt,frame='#17131c');P_screen(r,B@T(0,2.6,.26),w,1.9,tt,frame='#17131c')
        for i in range(3):P_stand(r,CHI.M(180+i*36,17)@RY(math.pi),w=32,t=t,seed=i,roof='#ff7ab0')
        for i in range(4):P_stand(r,T(196+i*33,0,-19),w=30,t=t,seed=i+5,roof=['#ffe08a','#ff9ac8'][i%2])
        for i in range(6):P_palm(r,T(236+i*12,0,-14.2-(i%2)*.8)@RY(i)@S(.9),'#2fae7a','#9a5a50')
        G_=CHI.M(284);[P_box(r,G_@T(0,3.2,z),.6,6.4,.6,'#ffffff') for z in(-8.6,8.6)];P_box(r,G_@T(0,7.0,0),.9,2.2,18.6,RED)
        for sg in(-1,1):P_screen(r,G_@T(sg*.47,7.0,0)@RY(sg*math.pi/2),17.4,1.8,sign('FINAL CHICANE','#ffffff',RED,1024,112),frame=RED,depth=.02)
        for q,l,sg in((317,7.6,1),(340,-8.4,-1)):  # chevron walls on the outside of both bends
            tx=tex('a4_chev'+str(sg),512,128,lambda g,sg=sg:[g.stroke([(40+i*88+(30 if sg<0 else 34),16),(40+i*88+(64 if sg<0 else 0),64),(40+i*88+(30 if sg<0 else 34),112)],INK,24,smooth=False) for i in range(5)],YEL)
            Cv=CHI.M(q,l)@T(0,1.9 if sg<0 else .62,0);[P_screen(r,Cv@RY(0 if f>0 else math.pi)@T(0,0,.13),6.0,1.5 if sg<0 else 1.0,tx,frame=INK) for f in(1,-1)];sg<0 and [P_box(r,Cv@T(x,-1.3,0),.14,1.3,.14,'#7d8094') for x in(-2.4,2.4)]
        bv=pr(t,615.42,.15);bp=pr(t,616.98,.12)*(1-pr(t,617.75,.2));car(r,MV@RZ(-.03*bv),'RBR',3,driver='VER',dist=qv*(1-.9*bv) if qv<283 else qv,brake=bv,tyre='med');st=CHI.curv(qp+2)*4.2;car(r,MP@RZ(-.035*bp)@RX(.05*np.clip(CHI.curv(qp)*20,-1,1)),'FER',16,driver='PAT',dist=qp,brake=bp,tyre='med',steer=st)
        for (qf,lf,b,t0,t1) in((s.vq,s.vl,bv,615.42,617.3),(s.pq,s.pl,bp,616.98,617.95)):
            for i in range(14):
                ph=(t*2.0+i/14)%1;tt=t-ph*.5
                if t0<tt<t1:p=xf(s.mat(qf(tt),lf),(1.4,.25,.85 if i%2 else -.85));P_smoke(r,(p[0],p[1]+ph*.9,p[2]),(.25+ph*.75)*(1-ph*.45),'#fff1e6',i)
        if bp>0:sparks(r,t,xf(MP,(-2.2,.15,0)),rel(MP,(-1.2,0,0)),18,3,ORANGE)
        if not B2:r.cam(xf(M,spline(t,[(614.8,(11.5,1.25,-6.4)),(616.0,(7.8,.95,-5.6)),(616.9,(7.6,1.1,-4.6))])),xf(M,(1.6,1.1,.9)),44)
        else:
            c=spline(t,[(616.5,(334,10.5,11)),(617.2,(331,7.6,7.5)),(617.8,(336,5.0,-2)),(618.8,(349,3.0,-13))]);p=CHI.P(qp,0);k=ss(pr(t,616.75,.9));tg=np.array([300,.5,-1.])*(1-k)+np.array([p[0]-1,.7,p[2]])*k;r.cam(c,tuple(tg),lerp(42,33,k))
        s.hp=r.project(xf(MP,(.0,1.5,0)));s.hv=r.project(xf(MV,(.0,1.5,0)))
    def over(s,t,g,r):
        if 616.06<t<s.CUT:g.speed(1000,520,t,34,'#ffffff',.55,600)
        x,y,z=s.hv
        if 615.5<t<616.36 and z>0:g.bubble('BRAKING!',max(330,min(1500,x)),max(170,y-130),56,back(pr(t,615.5,.2))*(1-ei(pr(t,616.24,.12))),(-20,70))
        x,y,z=s.hp
        if t>617.02 and z>0:g.bubble('fine.',max(330,min(1600,x-190)),max(170,y-150),58,back(pr(t,617.02,.2)),(110,70))
cue(617.0,'screech',-2)
# =====================================================================  4 0.1 s ...ish
trans(618.6,'flash',.26)
@scene(618.6,621.72)
class Tenth:
    """photo finish seen from above; the broken carbon lands as the winning margin"""
    def __init__(s):
        a=np.zeros((300,560,4),np.uint8);g=G(a);g.text('0.1',280,268,330,'#ffffff',al='c');m=a[...,0]>128;s.p=[]
        for j,y in enumerate(np.arange(8,300,15.5)):
            for i,x in enumerate(np.arange(8,560,15.5)):
                xx,yy=int(x+(rnd(i,j)-.5)*5),int(y+(rnd(j,i)-.5)*5)
                if 0<=yy<300 and 0<=xx<560 and m[yy,xx]:s.p.append(((xx-280)*.0176+4.75,(yy-150)*.0176-1.5))
        s.ch=tex('a4_cheq',128,1024,lambda g:[g.rect(i*32,j*32,32,32,'#ffffff' if (i+j)%2 else INK) for i in range(4) for j in range(32)])
    def world(s,t,r):
        env(r,1,center=(3,0,0),radius=13,sun=(-.5,.8,.35),gr=False);P_box(r,T(0,-.05,0),90,.1,60,'#ff8f6e',id=250,flags=NOSHADOW);P_box(r,T(0,-.035,.4),90,.1,15,'#74538a',id=249,flags=MATTEI);r.draw(mesh('a4_fl',lambda b:b.quad(1.6,14.4,RX(-math.pi/2))),T(-.8,.022,.4),tex=s.ch,flags=NOINKI|NOSHADOW|MATTEI,id=249)
        for s_ in(-1,1):
            for i in range(40):P_box(r,T(-40+i*2,.0,.4+s_*7.9),2,.12,.9,['#12b8d8','#ffffff'][i%2])
        k=eo(pr(t,618.4,.55));x=lerp(-34,0,k)+max(0,t-618.95)*.10;car(r,T(x-3.02,.02,2.55),'FER',16,driver='PAT',dist=x,tyre='med');car(r,T(x-3.02-1.45,.02,-2.6),'RBR',3,driver='VER',dist=x,tyre='med')
        for i,(px,pz) in enumerate(s.p):
            t0=618.75+rnd(i,3)*.75;q=pr(t,t0,.62);a=rnd(i,1)*6.28;e=eo(q);sx,sz=-2+math.cos(a)*3,.6+math.sin(a)*3;y=(1-q)*5.5*(.4+rnd(i,5))+.07;w=(1-q)
            if t<t0:continue
            shard(r,T(lerp(sx,px,e),y,lerp(sz,pz,e))@RY(i*1.3)@RX(-math.pi/2+w*9)@RY(w*7),.42,['#fff4df',YEL,'#fff4df','#8ff0ff'][i%4])
        c=spline(t,[(618.3,(-6,7,9)),(619.4,(1.6,13.5,3.2)),(621.9,(2.6,14.2,1.4))]);r.cam(c,(lerp(-1.5,2.7,eo(pr(t,618.4,1.0))),0,.35),42);s.sp=r.project((9.95,.1,.62));s.ip=r.project((5.0,.1,3.15))
    def over(s,t,g,r):
        if t>619.9:g.text('s',s.sp[0],s.sp[1],170,CREAM,ink=22,sh=(7,9),a=pr(t,619.95,.1))
# =====================================================================  5 THROUGH SUNDAY, THEN THE STAKES
@scene(621.72,623.72)
class Sunday:
    """he drives into Sunday. literally."""
    def __init__(s):
        def f(g):g.rect(0,0,1024,150,RED);[g.circle(130+i*191,40,22,INK) for i in range(5)];g.text('12 DECEMBER',512,126,76,'#ffffff',al='c');g.text('SUNDAY',512,362,214,INK,al='c',maxw=960);g.text('GRAND PRIX DAY',512,466,72,RED,al='c');g.rect(0,0,1024,512,None,1,0,18)
        s.pg=tex('a4_sun',1024,512,f,'#fffdf5');s.w=[]
        O=(.02,-.10);R_=[(-.5,-.5),(-.17,-.5),(.14,-.5),(.5,-.5),(.5,-.1),(.5,.24),(.5,.5),(.2,.5),(-.1,.5),(-.5,.5),(-.5,.15),(-.5,-.2)]
        for i in range(12):
            a,b=R_[i],R_[(i+1)%12];v=[(O[0],O[1],0),(a[0],a[1],0),(b[0],b[1],0)];uv=[(p[0]+.5,.5-p[1]) for p in v];s.w.append((mesh(f'a4_sw{i}',lambda q:(q.tris(v,[(0,1,2)],'#ffffff',TEX,None,uv),q.tris(v,[(0,2,1)],'#ffffff',TEX,None,uv))),math.atan2(a[1]+b[1]+.2,a[0]+b[0])))
    def world(s,t,r):
        u=t-622.28;env(r,.9,center=(0,1,0),radius=12,sun=(.6,.7,.4),disc=(-.9,.14,-.25),size=.16);P_box(r,T(0,-.06,0),120,.1,13,'#74538a',id=249,flags=MATTEI)
        for s_ in(-1,1):
            for i in range(30):P_box(r,T(-50+i*3.4,.02,s_*6.8),3.4,.14,.9,['#12b8d8','#ffffff'][i%2])
        for s_ in(-1,1):P_box(r,T(-.2,3.1,s_*6.3),.5,6.2,.5,RED)
        P_box(r,T(-.2,6.3,0),.6,.5,13.2,RED);W_,H_=12.0,6.0
        for i,(m,a) in enumerate(s.w):
            k=max(0,u);f=T(k*(9+rnd(i)*7),math.sin(a)*k*5-2.5*k*k+3.1-0,-math.cos(a)*k*7)@RY(math.pi/2)@RZ(k*(rnd(i,2)-.5)*5)@RX(k*(rnd(i,3)-.4)*6);r.draw(m,f@S(W_,H_,1),tex=s.pg)
        x=lerp(-14,-3.05,cl((t-621.72)/.56)) if u<0 else -3.05+u*13;bump=.0
        if t>622.0:car(r,T(x,.0,0)@RZ(.05*max(0,1-u*3)*(u>0)),'FER',16,driver='PAT',dist=x*2,tyre='med')
        if u>0:
            for i in range(26):
                a=rnd(i,1)*6.28;w=3+rnd(i,2)*7;P_board(r,T(u*(6+rnd(i,3)*8),1.4+math.sin(a)*w*u-2.5*u*u,math.cos(a)*w*u)@RX(t*6+i)@RY(i+t*4),.4,.32,tex('a4_scrap',64,64,lambda g:g.fill('#fffdf5')))
        r.cam(spline(t,[(621.5,(10.5,1.5,1.8)),(622.3,(8.8,1.3,1.4)),(623.9,(15.5,1.0,4.4))]),spline(t,[(621.5,(0,3.0,0)),(622.3,(0,2.7,0)),(623.2,(6,1.4,0)),(623.9,(14,1.0,0))]),50)
    def over(s,t,g,r):
        if 622.28<t<622.4:g.fill('#ffffff',.7*(1-pr(t,622.28,.12)))
        if 622.3<t<623.1:g.speed(960,520,t,44,'#ffffff',.7,520)
cue(622.28,'paper_rip',2)
trans(623.72,'slide',.3,dir='u')
def jumper(t,T_=.60,hop=.34,ph=0.):
    """a real two-foot jump: crouch, push, tucked flight, landing squash. returns (height, fig kwargs)"""
    q=((t/T_)+ph)%1;g_=.42
    if q<g_:c=math.sin(q/g_*math.pi);return 0.,dict(hip=(0,.74-.15*c,0),sq=1-.05*c,lean=(.16*c,0,0))
    u=(q-g_)/(1-g_);tk=math.sin(u*math.pi);return hop*4*u*(1-u),dict(hip=(0,.74+.0*tk,0),feet=((-.05*tk,.16*tk,-.12),(-.05*tk,.16*tk,.12)),sq=1+.06*tk)
@scene(623.72,628.15)
class Stakes:
    """whoever finishes ahead takes the whole world. it is lowered in on a hook."""
    def __init__(s):
        S_=SEASON['rounds'];p=S_[22]['ptsAfter'];sp=S_[23]['sprintOrder'];s.pt={c:p[c]+(SEASON['pointsSprint'][sp.index(c)] if c in sp[:8] else 0) for c in('PAT','VER','ANT')}
        def globe(b):
            b.sphere(1,None,'A',GLOSS,24,14)
            for i,(la,lo,sz) in enumerate([(.7,.2,.5),(.2,.5,.42),(-.4,.7,.36),(.6,1.7,.55),(.1,2.2,.34),(-.5,2.6,.3),(.6,3.4,.5),(-.1,3.9,.45),(.7,4.7,.6),(-.5,5.0,.34),(.1,5.5,.3)]):b.sphere(sz,RY(lo)@RZ(la)@T(.97,0,0)@S(.13,1,1),'B',0,10,6)
        s.gl=mesh('a4_globe',globe)
    def world(s,t,r):
        env(r,1.1,center=(0,2,0),radius=11,sun=(-.35,.75,.65),disc=(-.02,.20,-1),size=.30,gr=False);P_box(r,T(0,-.06,0),120,.1,80,'#ff6f6a',id=250,flags=MATTEI);r.skyc('#ff5a6a','#ffd08a','#ffd08a')
        [P_cyl(r,T(-1.2,7.6,-30-i*.3)@RX(math.pi/2),R,.05,c,flags=NOSHADOW|NOINKI|MATTEI,id=240) for i,(R,c) in enumerate(((7.2,'#fff0b0'),(9.0,'#ffd98a'),(11.2,'#ffb978')))]
        d=eo(pr(t,626.2,.55));gy=lerp(11,4.95,d)+.05*math.sin(t*2.2);gr_=lerp(1.0,1.42,back(pr(t,626.98,.35)))*(1+.02*math.sin(t*5));sw=.18*math.sin((t-626.2)*3)*math.exp(-(t-626.2)*.6) if t>626.2 else 0;G_=T(0,14,0)@RZ(sw)@T(0,gy-14,0)
        if t>626.1:
            P_cyl(r,G_@T(0,gr_*1.02+.35,0),.05,12,'#17131c');r.draw(mesh('a4_hook',lambda b:(b.torus(.24,.07,RX(math.pi/2),'A',seg=16,rs=6),b.cyl(.13,.3,T(0,-.32,0),'A',0,10))),G_@T(0,gr_+.42,0),YEL);r.draw(s.gl,G_@S(gr_)@RY(t*1.3),'#2f8bff','#3fd46a')
        rz=ss(pr(t,626.0,.4))
        for i,(c,x) in enumerate([('VER',-3.5),('PAT',0),('ANT',3.5)]):
            k=back(pr(t,623.75+i*.12,.35));n=str(s.pt[c]);h=.95+[.16,.26,0][i];col=[('#3454e8'),RED,TEAL][i];P_rbox(r,T(x,h/2,.1),2.7,h,1.8,['#24308a',RED,'#0fa596'][i],.08);letters(r,n,T(x,.10,1.14)@S(.95*max(k,.01),.72*max(k,.01),1),CREAM,INK,.22)
            j,kw=jumper(t-626.1,.62,.40,.0 if c=='VER' else .5) if t>626.1+(.31 if c=='ANT' else 0) and c!='PAT' else (0,{})
            if kw:up_=min(1,(t-626.1)/.3);kw.update(hands=((lerp(.06,.25+.08*math.sin(t*11),up_),lerp(.70,1.72,up_),-.31),(lerp(.06,.25-.08*math.sin(t*11),up_),lerp(.70,1.72,up_),.31)),hr=(0,.5*up_,0))
            if c=='PAT':rob(r,T(x,h,.05)@RY(-math.pi/2)@S(1.12),'race',hands=((.08,.72,-.33),(.08,.72,.33)))
            else:fig(r,T(x,h+j,.05)@RY(-math.pi/2+(0 if rz<.1 else (-.5 if x<0 else .5)*.6))@S(1.12),head=c,**(VERK if c=='VER' else ANTK),**kw)
        r.cam(spline(t,[(623.5,(-2.4,1.4,9.9)),(625.4,(-.6,1.5,9.0)),(626.6,(.5,1.25,10.8)),(628.3,(.9,1.1,10.6))]),spline(t,[(623.5,(-.05,2.4,0)),(625.6,(0,2.45,0)),(626.7,(0,2.85,0)),(628.3,(0,2.85,0))]),44)
    def over(s,t,g,r):
        o=1-ei(pr(t,626.1,.28))
        for c,x,h,col in(('VER',-3.5,1.11,'#24308a'),('PAT',0,1.21,RED),('ANT',3.5,.95,'#0fa596')):
            p=r.project((x+.62,h+1.75,.2));k=back(pr(t,624.0,.3))
            with g.at(p[0]+58,p[1],max(k,.001),-3):g.rect(-52,-30,104,56,CREAM,1,8,5,sh=6);g.text(c,0,16,38,col,al='c')
        if t<626.4:
            # printed line on top, the red corrections underneath it: both live inside the sign, so they leave with it
            with g.at(1085,176-(1-o)*460,1,-1.5):
                g.rect(-760,-126,1520,252,CREAM,1,16,8,sh=13);g.text('FINISHED',-390,-20,96,INK,al='c',maxw=620);g.text('AHEAD',-390,92,104,RED,al='c');g.text('=',0,34,110,INK,al='c');g.text('WORLD',390,-20,96,INK,al='c');g.text('CHAMPION',390,92,96,RED,al='c',maxw=620)
        for i,(w,x,t0) in enumerate((('WHOLE',345,626.66),('WORLD',1580,626.98))):g.slab(w,x,215,146,YEL,stampk(t,t0),-5+i*9)
cue(626.98,'balloon',-3)

# =====================================================================  6 THE PEN MOVES THE SUN
@scene(628.15,631.95)
class SunDrag:
    """the race started at... noon? the pen drags the sun down to where it belongs"""
    GRID=[('RBR',3,'VER',0,3.2),('MER',12,'ANT',-9,-3.2),('FER',16,'PAT',-18,3.2),('FER',44,'HAM',-27,-3.2),('MCL',4,'LEC',-36,3.2),('MER',63,'BEA',-45,-3.2),('RBR',6,'VER',-54,3.2),('HAA',87,'BEA',-63,-3.2)]
    def sund(s,t):
        e=lerp(.40,.045,eio(pr(t,629.62,.72)))+.004*math.sin(t*3);return rel(TK.M(1700),(-math.cos(e),math.sin(e),.10))
    def world(s,t,r):
        k=eio(pr(t,629.62,.72));M=TK.M(1700);env(r,1.1,radius=20,center=xf(M,(-8,0,0)),sun=rel(M,(-.35,lerp(.95,.42,k),.7)),disc=s.sund(t),size=lerp(.10,.17,k));B=PAL[1]
        r.skyc(mixc('#1f9bff',B['top'],k),mixc('#c4efff',B['hor'],k),mixc('#c4efff',B['hor'],k),sun=True,sund=s.sund(t),sunsize=lerp(.10,.17,k),sunc='#fff3b8');r.fog(mixc('#c4efff',B['fog'],k),520,.85);road(r,1700,1,260,420)
        for i in range(4):
            for sg in(-1,1):P_stand(r,TK.M(1690-i*36,sg*27)@RY(math.pi if sg>0 else 0),t=t,seed=i+sg,roof='#ffffff')
        u=max(0,t-630.98)
        for i,(tm,n,d,x,z) in enumerate(s.GRID):
            v=max(0,u-i*.045);dx=11.5*v*v+1.5*v;r.draw(mesh('a4_slot',lambda b:(b.box(.18,.02,2.6,T(3.5,.02,0),'A'),b.box(1.5,.02,.16,T(2.8,.02,1.25),'A'),b.box(1.5,.02,.16,T(2.8,.02,-1.25),'A'))),M@T(x,0,z),'#ffffff',flags=NOSHADOW);car(r,M@T(x+dx,.0,z*(1-.1*min(v,1)))@T(0,.012*math.sin(t*46+i),0),tm,n,driver=d,dist=dx,tyre='med')
            if v>0:
                for j in range(6):q=(t*2.2+j/6)%1;P_smoke(r,xf(M,(x+dx-2.2-q*3,.25+q*.7,z+(.8 if j%2 else -.8))),(.2+q*.6)*(1-q*.4),'#ffe9dc',j)
        cx=spline(t,[(627.9,(10.5,1.5,-3.0)),(629.6,(9.4,.8,-1.2)),(631.0,(8.8,.62,-.2)),(632.0,(13.5,.7,-.4))]);r.cam(xf(M,cx),xf(M,(-10,lerp(4.4,1.9,ss(pr(t,628.6,2.0))),2.2)),46)
    def over(s,t,g,r):
        d=np.array(s.sund(t));x,y,z=r.project(r.campos+d*900);out=pr(t,630.92,.3);inn=eo(pr(t,629.05,.4));w_=ss(pr(t,630.24,.2))
        if w_>0:q=pentip(g,pstrokes('I THINK',420,458,92,'c'),pr(t,630.46,.42));x,y=lerp(x,q[0],w_),lerp(y,q[1],w_)
        if inn>0 and out<1:pen(g,x+(1-inn)*700+ei(out)*900,y-(1-inn)*700-ei(out)*800,-50,1.15)
        k=back(pr(t,628.55,.25))
        if t>628.55 and t<631.6:
            with g.at(420,250-ei(pr(t,631.2,.25))*560,k,-5):g.rect(-300,-100,600,190,CREAM,1,16,8,sh=12);g.text('RACE START',0,-32,52,RED,al='c');g.text('12:00' if t<629.75 else 'SUNSET',0,64,100,INK,al='c')
            if 629.55<t<629.8:g.star(420,280,140,260,12,YEL,ink=10,jag=.2)
        if 630.4<t<631.6:  # the same pen now signs the card: he is not sure either
            st=pstrokes('I THINK',420,458,92,'c');dy=-ei(pr(t,631.2,.25))*560
            with g.at(0,dy):pendraw(g,t,630.46,.42,st,w=19,show=False)
        if t>630.98:g.speed(960,560,t,34,'#ffffff',.5*pr(t,630.98,.3),620)
cue(631.0,'engine_rev',-2)
# =====================================================================  7 P1 LOCKED, P2, P3 STUCK (one flight down the train)
def padlock(r,M,op):
    r.draw(mesh('a4_plk',lambda b:(b.box(1.0,.85,.34,T(0,-.42,0),'A',GLOSS,.10),b.cyl(.13,.05,T(0,-.36,.18)@RX(math.pi/2),'B',0,14),b.box(.09,.26,.05,T(0,-.52,.18),'B'))),M,YEL,INK);r.draw(mesh('a4_shk',lambda b:(b.torus(.30,.075,RX(math.pi/2),'A',seg=18,rs=8,arc=math.pi),b.cyl(.075,.42,T(-.30,-.2,0),'A',0,10),b.cyl(.075,.42,T(.30,-.2,0),'A',0,10))),M@T(0,.16+.34*op,0)@T(-.3,0,0)@RY(op*1.1)@T(.3,0,0),'#c9d0e0')
trans(631.95,'whip',.3)
@scene(631.95,639.3)
class Train:
    def __init__(s):s.bg=tex('a4_bag',256,256,lambda g:(g.text('THE',128,104,82,RED,al='c'),g.text('BAG',128,190,96,RED,al='c')),'#d9a86c')
    def world(s,t,r):
        u=t-631.95;q=1560+u*40;p=1.15+u*.07;M=TK.M(q,.4);env(r,p,radius=15,sun=rel(M,(.25,.62,-.75)),disc=rel(M,(-.75,.13,.62)),size=.13);road(r,q,1,420,240)
        for i in range(12):P_stand(r,TK.M(1420+i*44,30)@RY(math.pi),t=t,seed=i,roof=['#ff9ac8','#ffe08a'][i%2])
        for i in range(10):P_palm(r,TK.M(1440+i*52,17.5)@RY(i)@S(1.25),'#2fae7a','#9a5a50')
        car(r,M,'RBR',3,driver='VER',dist=q,tyre='hard')
        A=TK.M(q-12,.4+.10*math.sin(t*2));car(r,A,'MER',12,driver='ANT',dist=q,tyre='hard')
        # stuck: he swerves left and right to shake the number off. it is glued to the car.
        w=ss(pr(t,636.40,.25));lat=.4+w*1.35*math.sin((t-636.40)*7.4);yaw=-w*.12*math.cos((t-636.40)*7.4);C=TK.M(q-22.4,lat,yaw=yaw);car(r,C,'FER',16,driver='PAT',dist=q,tyre='hard',steer=-yaw)
        lk=pr(t,632.38,.10);jolt=.18*math.exp(-(t-632.48)*7)*math.sin((t-632.48)*40) if t>632.48 else 0
        fl=lambda X,h=0:X@T(-1.0,1.62+h,0)@RY(math.pi)@RY(-.35)
        letters(r,'P1',fl(M,.16+jolt)@S(1.75),YEL,INK,.34)
        pk=pr(t,631.9,.42);padlock(r,fl(M)@T(0,lerp(4.2,1.05,ei(pk))+jolt,.62)@S(1.15),1-lk)
        if False:  # a paper bag drops over the lot
            y=lerp(6.5,1.42,bounce(pr(t,634.12,.55)));Bm=fl(M)@T(0,y-1.62,.18);r.draw(mesh('a4_bagm',lambda b:(b.box(3.7,2.9,1.7,T(0,1.45,0),'A',0,.05),[b.box(.36,.36,1.72,T(-1.62+i*.36,2.9,0)@RZ(math.pi/4),'A') for i in range(10)])),Bm,'#d9a86c');P_board(r,Bm@T(0,1.45,.875),2.5,2.5,s.bg,ds=False)
        letters(r,'P2',fl(A,.2)@S(1.75*max(.01,back(pr(t,633.70,.35)))),'#8ff5e6',INK,.34)
        gl=pr(t,635.64,.7);sg_=.10*w*math.cos((t-636.40)*7.4);Lm=fl(C,lerp(.2,-.42,eio(pr(t,635.30,.22))))@RZ(sg_);letters(r,'P3',Lm@S(1.75*max(.01,back(pr(t,634.80,.3)))),'#ff6a5e',INK,.34)
        if t>635.10:  # the glue bottle tips over the number
            i_=eo(pr(t,635.15,.35));o=ei(pr(t,636.72,.35));Bt=fl(C,0)@T(1.30,3.62+(1-i_)*4+o*5,.1)@RZ(lerp(.5,2.62,eio(pr(t,635.38,.26))))@S(1.12);sq=1-.16*math.sin(pr(t,635.60,.7)*math.pi)
            r.draw(mesh('a4_glue',lambda b:(b.lathe([(0,0),(.50,0),(.56,.06),(.56,1.25),(.44,1.48),(.20,1.58)],26,'A',GLOSS),b.lathe([(.20,1.58),(.24,1.60),(.24,1.74),(.10,2.16),(.05,2.22),(0,2.22)],18,'B',GLOSS))),Bt@S(sq,1,sq),'#ffffff',ORANGE)
            lb=tex('a4_gluel',512,320,lambda g:(g.c.rotate(180,256,160),g.rect(0,0,512,320,'#2f5bff'),g.rect(0,240,512,80,YEL),g.text('GLUE',256,196,176,'#ffffff',al='c',ink=18,maxw=470),g.text('STRONG STUFF',256,298,48,INK,'bar9','c')))
            for a in(0,math.pi):r.draw(mesh('a4_gluep',lambda b:b.patch([[(.575*math.sin(x),y,.575*math.cos(x)) for x in np.linspace(-1.05,1.05,9)] for y in(1.16,.20)])),Bt@S(sq,1,sq)@RY(a),tex=lb,flags=NOINKI|TWOSIDE)
            if gl>0:  # white glue: stream, blobs on the letters, long drips onto the car
                n=xf(Bt,(0,2.2,0))
                if t<636.72:x_=.42*math.sin(t*9);e=xf(Lm,(x_,1.78,0));r.tube([n,(np.array(n)+e)/2+np.array([0,.12,0]),e],[.07,.10,.13],'#ffffff')
                for i in range(7):
                    x_=-1.2+i*.40;k=ss(pr(t,635.70+abs(i-3)*.07,.28));dl=(.10+.62*rnd(i,3)**2)*ss(pr(t,635.80+abs(i-3)*.07,1.0))
                    if k<=0 or i==99:continue
                    top=1.70;r.tube([xf(Lm,(x_,top,-.05)),xf(Lm,(x_,top+.10*k,.12)),xf(Lm,(x_,top-.05,.25)),xf(Lm,(x_,top-.12-dl,.25))],[.10*k+.01,.17*k+.01,.13*k+.01,.10*k+.01],'#ffffff')
                k=ss(pr(t,636.00,.45))
                if k>0:
                    for i in range(7):x_=-1.1+i*.37;P_sphere(r,Lm@T(x_,-.02,.05)@S(1.25,.55,1.0),(.20+.09*rnd(i))*k+.01,'#ffffff')
        X=spline(t,[(631.6,(6.4,1.1,-4.0)),(633.2,(4.6,1.5,-6.4)),(633.6,(3.2,1.7,-7.2)),(634.6,(-7.4,1.4,-6.6)),(635.6,(-17.8,1.6,-8.4)),(637.5,(-18.8,1.6,-7.0))]);Y=spline(t,[(631.6,(-.6,1.7,0)),(633.2,(-.6,1.9,0)),(633.6,(-1.2,2.0,0)),(634.6,(-12.6,1.8,0)),(635.6,(-23.0,2.25,0)),(637.5,(-23.4,1.9,0))]);r.cam(xf(M,X),xf(M,Y),46)
    def over(s,t,g,r):
        lap=int(lerp(1,50,pr(t,632.0,6.9)));tower(g,t,632.3,633.7,1540,140,lap);tower(g,t,635.72,637.25,1540,140,lap,hi='PAT')
cue(632.42,'clank',0);cue(634.4,'paper',0)
# =====================================================================  8 DIRTY AIR AND BITTEN TYRES
def _bitten(n):
    B=[(1.05,.52),(1.72,.46),(.42,.44),(2.45,.44),(5.6,.4)][:n]
    def f(b):
        R=.43;P=[]
        for i in range(90):
            a=2*math.pi*i/90;x,y=R*math.cos(a),R*math.sin(a);rr=R
            for (c,s_) in B:
                cx,cy=(R+.02)*math.cos(c),(R+.02)*math.sin(c);h=.20*s_/.45
                # radius where the ray enters the bite circle, scalloped like teeth
                h*=1+.10*abs(math.sin(i*1.4));dt=cx*math.cos(a)+cy*math.sin(a);q=cx*cx+cy*cy-dt*dt
                if q<h*h and dt>0:rr=min(rr,dt-math.sqrt(h*h-q))
            P.append((max(rr,.262)*math.cos(a),max(rr,.262)*math.sin(a)))
        H=[(.25*math.cos(2*math.pi*i/28),.25*math.sin(2*math.pi*i/28)) for i in range(28)];b.extrude(P,.34,T(0,0,-.17),'#2a2833',0,[H]);b.torus(.31,.012,T(0,0,-.175)@RX(math.pi/2),'C',NOINK,seg=30,rs=5) if n==0 else None
        for s_ in(-1,1):
            for k in range(5):b.box(.06,.25,.02,RZ(k*2*math.pi/5)@T(0,.13,s_*.14),'#d9dbe2')
            b.cyl(.06,.03,T(0,0,s_*.15)@RX(math.pi/2),'#d9dbe2',seg=8)
        b.cyl(.245,.2,RX(math.pi/2),'B',0,24)
    return mesh(f'a4_bit{n}',f)
def facing(r,p,sc=1.,off=0.,roll=0.):
    """matrix of a board at p that looks at the camera, pushed `off` metres towards it"""
    p=np.array(p,float);z=r.campos-p;z/=np.linalg.norm(z)+1e-9;x=np.cross((0,1,0),z);x/=np.linalg.norm(x)+1e-9;y=np.cross(z,x);m=np.eye(4);m[:3,0]=x;m[:3,1]=y;m[:3,2]=z;m[:3,3]=p+z*off;return m@RZ(roll)@S(sc)
def _grump(kind):
    def f(g):
        if kind=='swirl':
            g.stroke([(128+a*5.4*math.cos(a),128+a*5.4*math.sin(a)) for a in np.linspace(.6,15,44)],'#6f8a4e',15);return
        for x in(82,174):
            g.circle(x,104,31,'#fffbe8',1,8);g.circle(x+(10 if x<128 else -10),110,12,INK)
        g.poly([(30,44),(120,82),(120,104),(26,66)],INK);g.poly([(226,44),(136,82),(136,104),(230,66)],INK)
        if kind=='grump':g.stroke([(84,196),(106,170),(128,164),(150,170),(172,196)],INK,14);g.stroke([(196,140),(214,152)],'#6f8a4e',8)
        else:
            g.poly(g.smooth([(60,170),(128,146),(196,170),(186,226),(128,244),(70,226)],True),'#7a1f2b',ink=9)
            for i in range(5):g.poly([(74+i*22,163-6*math.sin((i+.5)/5*3.14)),(96+i*22,163-6*math.sin((i+.5)/5*3.14)),(85+i*22,188)],'#ffffff',ink=4)
            for i in range(4):g.poly([(84+i*22,234),(106+i*22,234),(95+i*22,212)],'#ffffff',ink=4)
    return tex('a4_gr_'+kind,256,256,f)
GRUB=['#c9d6a4','#b9ca93','#d6dcb0','#abc08a']
def gpuff(r,p,rad,i,kind='grump',spin=0.):
    """one grubby puff of dirty air with a bad mood"""
    def f(b):
        b.sphere(.82,T(0,0,.04),'A',MATTE,24,16)
        for k in range(7):a=.3+k*2*math.pi/7;b.sphere(.40+.07*(k%2),T(.60*math.cos(a),.56*math.sin(a),-.16),'A',MATTE,18,12)
    M=facing(r,p,rad,0,spin);r.draw(mesh('a4_grub',f),M,GRUB[i%4],flags=MATTEI);r.draw(mesh('uquad'),facing(r,p,rad*1.42,rad*.93,.18*math.sin(i*2.1+spin*3)),tex=_grump(kind),flags=NOSHADOW|NOINKI)
def curl(r,p,rad,roll,a=.9):r.draw(mesh('uquad'),facing(r,p,rad*2,0,roll),tex=_grump('swirl'),flags=NOSHADOW|NOINKI)
def litter(r,p,i,t):
    M=T(*p)@RY(t*3+i)@RX(t*2.3+i*2)
    if i%4==0:P_board(r,M,.46,.36,tex('a4_news',128,96,lambda g:(g.rect(10,10,108,18,INK),[g.rect(10,38+k*13,48 if k<3 else 108,6,'#8b8f99') for k in range(4)],g.rect(66,38,52,32,'#8b8f99')),'#fffdf5'))
    elif i%4==1:P_cyl(r,M@T(0,-.14,0),.085,.28,RED);P_cyl(r,M@T(0,.14,0),.075,.02,'#d5dbe6');P_cyl(r,M@T(0,-.04,0),.088,.08,CREAM)
    elif i%4==2:
        r.draw(mesh('a4_fishb',lambda b:(b.box(.62,.035,.03,None,'A'),[b.box(.03,.24-.04*k,.025,T(-.13+k*.11,0,0)@RZ(.35),'A') for k in range(4)],b.sphere(.10,T(-.33,0,0)@S(1.2,1,.5),'A',0,10,6),b.extrude([(.28,0),(.42,.13),(.42,-.13)],.03,T(0,0,-.015),'A'))),M,'#fff4df')
    else:
        r.draw(mesh('a4_banana',lambda b:[(b.tube([(0,.10,0),(.12*math.cos(a),.06,.12*math.sin(a)),(.26*math.cos(a),-.10,.26*math.sin(a))],[.05,.045,.012],'A',seg=6)) for a in(0,1.57,3.14,4.71)]),M,YEL)
CHEW=[(641.46,71,'CHOMP'),(641.88,46,'NOM'),(642.3,24,'NOM'),(642.86,9,'')]
def tyrebar(g,t,t0,x=1330,y=120,upto=99e9):
    """health bar for the front tyre"""
    if t<t0:return
    k=back(pr(t,t0,.25));v=100.;hit=0
    for h,p,_ in CHEW:
        if t>=h and h<upto:v=lerp(v,p,eo(pr(t,h,.18)));hit=max(hit,1-pr(t,h,.22))
    c='#38d060' if v>60 else YEL if v>30 else RED
    with g.at(x+240+hit*9*math.sin(t*90),y+75,k,-2):
        g.rect(-250,-78,500,156,CREAM,1,14,8,sh=12);g.text('FRONT TYRE',-222,-24,40,INK);g.text(f'{v:.0f}%',226,-22,46,c if v>60 else RED,al='r');g.rect(-224,2,448,52,INK,1,10);g.rect(-216,10,432*v/100,36,c,1,6);[g.rect(-216+432*q/4-3,10,6,36,INK) for q in(1,2,3)]
@scene(639.3,643.8)
class DirtyAir:
    """a stream of grubby, grumpy puffs and litter rolls off Kimi's car straight into Robert, then starts eating his front tyre"""
    A2,A3=641.24,642.66
    def wake(s,i,t,d,dense=1.):
        """puff i at time t in Robert's frame: a widening corkscrew that splits around his nose. returns (pos,size,phase)"""
        sp=.62+.22*rnd(i,3);ph=(t*sp+rnd(i,4))%1;x=lerp(d-3.3,-4.2,ph);a=rnd(i,1)*6.28+t*2.6+ph*5;R=.12+.75*min(1,ph*2.2);y=.95+R*.75*math.sin(a);z=R*math.cos(a);side=[-1,1,0][i%3];w=ss((4.9-x)/2.0)
        if side:z=lerp(z,side*(1.75+.25*rnd(i,6)),w);y=lerp(y,.85+.5*rnd(i,7),w)
        else:y=lerp(y,2.15+.35*rnd(i,7),w)
        rad=(.24+.24*rnd(i,5))*min(1,ph*6)*min(1,(1-ph)*5);return (x,y,z),rad,ph
    def world(s,t,r):
        u=t-639.3;q=2860+u*38;M=TK.M(q,0);sh=0 if t<s.A2 else 1 if t<s.A3 else 2;env(r,1.7,radius=9 if sh<2 else 13,sun=rel(M,(-.4,.75,-.55)),disc=rel(M,(-.88,.15,.45)) if sh==0 else rel(M,(.93,.16,.30)) if sh==1 else None,size=.13,center=xf(M,(3 if sh<2 else 4.5,0,0)));road(r,q,2,420,120);lights(r,2960,6,44,0)
        for i in range(6):P_stand(r,TK.M(2840+i*44,29)@RY(math.pi),t=t,seed=i,roof=['#ff9ac8','#ffe08a'][i%2])
        d=9.4;A=TK.M(q+d,.12*math.sin(t*2));car(r,A,'MER',12,driver='ANT',dist=q,tyre='hard')
        jz=.05*math.sin(t*23)+.03*math.sin(t*37);C=M@T(0,0,0)@RX(.5*jz);n=sum(t>=h for h,_,_ in CHEW);car(r,C,'FER',16,driver='PAT',dist=q*.3,tyre='hard',wheels=(1,0,1,1),steer=.25*jz)
        # camera first: the puffs look at it
        if sh==0:r.cam(xf(M,spline(t,[(639.0,(9.0,1.5,-5.0)),(640.3,(7.4,1.45,-4.4)),(641.4,(6.3,1.35,-3.7))])),xf(M,spline(t,[(639.0,(2.4,1.0,.3)),(641.4,(.9,1.0,0))])),46)
        elif sh==1:r.cam(xf(M,spline(t,[(641.1,(1.2,.95,-3.9)),(642.0,(.9,.80,-3.3)),(642.8,(1.2,.75,-3.5))])),xf(M,(2.25,.75,-.55)),46)
        else:r.cam(xf(M,spline(t,[(642.5,(1.6,2.2,-10.8)),(643.9,(3.6,2.9,-11.4))])),xf(M,(3.7,1.75,0)),44)
        spin=-(t*2.1)%6.283;r.draw(_bitten(n),C@T(1.8,.43,-.80)@RZ(spin),'#ffffff','#30303a','#ffffff')
        N=22 if sh<2 else 34
        for i in range(N):
            p,rad,ph=s.wake(i,t,d)
            if sh==1 and p[2]<-.9 and p[0]<4.3:continue        # leave the tyre to the biters
            if sh==2:
                rad*=1.35
                if p[2]<.4:p=(p[0],lerp(p[1],2.35+.7*rnd(i,8),ss((4.6-p[0])/1.6)),lerp(p[2],-.2,ss((4.6-p[0])/1.6)))
            if rad>.03:gpuff(r,xf(M,p),rad,i,'grump',.25*math.sin(t*3+i))
        for i in range(12):
            p,rad,ph=s.wake(i+50,t,d)
            if .05<ph<.95 and not(sh==1 and p[2]<-.9 and p[0]<4.3):litter(r,xf(M,p),i,t)
        for i in range(10):
            p,rad,ph=s.wake(i+80,t,d)
            if .08<ph<.9 and not(sh==1 and p[2]<-.9):curl(r,xf(M,(p[0],p[1]+.25,p[2])),.30+.2*ph,-t*6+i)
        if sh==0:  # one can and one banana skin bounce off the helmet. nothing.
            for i,(h,kd) in enumerate(((640.40,1),(640.86,3))):
                v=t-h
                if -.45<v<.8:p=(.30-v*7.2,1.36+.0*v,.0) if v<0 else (.30-v*1.5,1.40+3.0*v-6*v*v,-.6*v-(.9*v));litter(r,xf(M,p),kd,t)
        if sh==1:  # the biters
            for i,(h,_,w) in enumerate(CHEW[:3]):
                a=[1.9,.75,2.6][i];v=t-h;P=np.array([1.8+.72*math.cos(a),.43+.72*math.sin(a),-1.12]);frm=np.array([4.6,1.6,-1.9]);aw=np.array([-.9-.5*i,1.7,-2.0-.2*i])
                if v<0:k=pr(t,h-.42,.42);p=frm+(P-frm)*eio(k);p[1]+=.5*math.sin(k*math.pi);sz=.44*min(1,k*4)
                else:k=pr(v,.16,.5);p=P+(aw-P)*eo(k);sz=.44*(1+.18*math.sin(min(1,v/.16)*math.pi)-.0*k)*(1-ei(pr(v,.5,.25)))
                if -.42<v<.75:
                    kind='bite' if v<0 or int(v*18)%2==0 else 'grump';gpuff(r,xf(M,p),max(.01,sz),i,kind,.12*math.sin(t*40)*(v>0))
                if 0<v<.7:
                    for j in range(8):
                        x_=(1.8+.45*math.cos(a)+v*(rnd(j,i)-.3)*3.2,max(.06,.43+.45*math.sin(a)+v*(1.4+rnd(j,i+3)*1.8)-5.5*v*v),-1.05-v*(.4+rnd(j,i+5)*1.2));P_rbox(r,T(*xf(M,x_))@RY(j+v*9)@RX(v*11+j),.13,.07,.10,'#2a2833',.02)
    def over(s,t,g,r):
        tyrebar(g,t,641.24)
        for i,(h,p,w) in enumerate(CHEW[:3]):
            if h<=t<h+.4:
                with g.at([620,470,700][i],[300,380,250][i],back(pr(t,h,.12))*(1-ei(pr(t,h+.28,.12))),[-10,8,-4][i]):g.text(w,0,0,[190,150,150][i],YEL,'bang','c',ink=26,sh=(8,10))
        for w,x,t0 in(('DIRTY',455,642.86),('AIR',985,643.42)):g.slab(w,x,190,165,'#c9d98f',min(1.45,stampk(t,t0)),-3)
cue(641.46,'crunch' if 0 else 'cardboard',-3)
# =====================================================================  9 LAP 52, FLOODLIGHTS COME ON
trans(643.8,'ink',.44)
@scene(643.8,648.65)
class Lap52:
    """he tries left, he tries right; three cameras: nose to nose with Kimi, helicopter, then the chase into a very large LAP 52"""
    LT=[644.62,645.06,645.38,645.80,646.16,646.6,647.0]
    B,C=645.40,646.45
    def world(s,t,r):
        u=t-643.8;q=1560+u*46;p=1.9+u*.22;M=TK.M(q);on=sum(t>=x for x in s.LT);sh=0 if t<s.B else 1 if t<s.C else 2;env(r,p,radius=[13,17,24][sh],center=xf(M,(-14,0,0)) if sh<2 else None,sun=rel(M,(-.45,.72,.5)) if sh else rel(M,(.45,.72,-.4)),disc=rel(M,(.96,.05,-.40)) if sh else rel(M,(-.9,.10,.42)),size=.16,fogd=620);road(r,q,2,460,160)
        for i in range(-5,8):
            for sg in(-1,1):
                l=i<on+1;P_light(r,TK.M(1640+i*34,sg*17)@RY(sg*math.pi/2),on=l,h=12.5,col='#e6fbff')
                if l and sh==2:r.draw(mesh('a4_cone',lambda b:b.cyl(1,1,T(0,.5,0),'A',NOINK,18,.10)),TK.M(1640+i*34,sg*17)@T(0,0,-sg*8)@S(1)@np.array([[7,0,0,0],[0,12.2,0,0],[0,sg*7.6,6,0],[0,0,0,1.]]),'#dff8ff',flags=NOSHADOW|NOINKI|UNLIT,alpha=.05)
        for i in range(-2,6):P_stand(r,TK.M(1600+i*60,31)@RY(math.pi),t=t,seed=i,roof='#ff7ab0');P_stand(r,TK.M(1600+i*60,-31),t=t,seed=i+3,roof='#ffd98a')
        hotel(r,2010,t,2)
        lp=keys(t,[(643.6,.5),(644.40,.5),(644.80,3.5),(645.3,3.4),(645.72,-3.6),(646.15,-3.6),(646.6,.5),(649,.6)]);la=keys(t,[(643.6,-.4),(644.62,-.4),(644.98,3.1),(645.42,3.0),(645.86,-3.3),(646.25,-3.3),(646.8,-.4),(649,-.4)]);op=keys(t,[(643.6,-19.5),(644.7,-18.2),(645.1,-17.0),(645.5,-18.2),(645.85,-17.0),(646.4,-18.5),(649,-18.5)])
        for tm,n,d,o,l in(('RBR',3,'VER',0,.8),('MER',12,'ANT',-9.5,la),('FER',16,'PAT',op,lp)):
            car(r,TK.M(q+o,l),tm,n,driver=d,dist=q,tyre='hard',brake=float(d=='PAT' and (645.1<t<645.45 or 645.9<t<646.35)))
        r.toon(inkdist=260);k=pr(t,647.02,.34);L=TK.M(1796);y=lerp(26,4.6,ei(k))+(.7*math.exp(-(t-647.36)*6)*abs(math.sin((t-647.36)*14)) if t>647.36 else 0)
        if t>646.9:
            letters(r,'LAP 52',L@T(0,y,0)@RY(-math.pi/2)@S(9.4,9.4,6),YEL,'#e0262b',.42);[P_cyl(r,L@T(1.4,0,z),.35,y+.6,'#ffffff') for z in(-12.5,12.5)]
        if sh==0:r.cam(xf(M,spline(t,[(643.6,(-2.6,1.9,-4.6)),(644.6,(-4.4,1.6,-3.9)),(645.5,(-5.0,1.5,-3.2))])),xf(M,spline(t,[(643.6,(-11,.9,.6)),(645.5,(-12.6,.9,1.7))])),46)
        elif sh==1:r.cam(xf(M,spline(t,[(645.3,(-26,16.5,5.5)),(646.6,(-24,15.5,-3.5))])),xf(M,(-15.6,0,-.4)),42)
        else:r.cam(xf(M,spline(t,[(646.2,(-29,3.4,2.6)),(647.1,(-30,3.4,2.6)),(648.8,(-25.5,1.5,2.6))])),xf(M,spline(t,[(646.2,(2,2.2,0)),(647.1,(6,4.0,0)),(648.8,(20,6.4,0))])),50)
        s.hk=r.project(TK.P(q-9.5,la,1.45))
    def over(s,t,g,r):
        tower(g,t,644.0,646.3,1540,140,lap=51 if t<646.16 else 52)
        x,y,_=s.hk
        for t0,w,dx,dy in((644.90,'NOPE',-250,-150),(645.82,'STILL NOPE',300,-130)):
            if t0<t<t0+.62 and (t<s.B if t0<645 else True):g.bubble(w,max(330,min(1500,x+dx)),max(170,y+dy),80,back(pr(t,t0,.16))*(1-ei(pr(t,t0+.5,.12))),(-dx*.55,90))
cue(Lap52.LT[0],'click',-2)
cue(647.36,'boom',-3)

# =====================================================================  10 THE WILLIAMS IS BINNED
@scene(648.65,651.15)
class Binned:
    """it spins, and parks itself tail first in an actual bin. nobody is hurt, three marshals score it"""
    def world(s,t,r):
        u=t-648.65;env(r,2.4,center=(3,0,0),radius=15,sun=(-.45,.75,.55),disc=(-.5,.12,-1),size=.2,gr=False);P_box(r,T(0,-.06,0),260,.1,200,'#9a45b8',id=250,flags=MATTEI);P_box(r,T(0,-.03,2),200,.1,16,'#63479a',id=249,flags=MATTEI)
        for i in range(26):P_box(r,T(-40+i*3,.04,-6.4),3,.12,1.0,['#12b8d8','#ffffff'][i%2])
        for i in range(24):P_rbox(r,T(-32+i*2.8,.6,-9.4),2.7,1.2,.9,[RED,'#ffffff'][i%2],.12)
        for i in range(3):P_stand(r,T(-24+i*31,0,-15),t=t,seed=i,roof='#ff7ab0')
        for i in range(4):P_light(r,T(-24+i*17,0,-12.2)@RY(-math.pi/2),h=11,col='#e6fbff')
        B=T(8.8,0,-2.2)@RY(.32);KF=lambda q:1-(1-pr(q,648.5,1.7))**1.55;k=KF(t);hit=t-650.2;sq=.10*math.exp(-hit*8)*math.sin(hit*34) if hit>0 else 0
        D=B@T(sq,0,0);W_,H_,Ln=3.3,2.35,6.6;c='#1fa86a'
        for sg in(-1,1):P_box(r,D@T(Ln/2,H_/2+.35,sg*W_/2),Ln,H_,.14,c);P_screen(r,D@T(Ln/2,H_/2+.4,sg*(W_/2+.09))@RY(0 if sg>0 else math.pi),3.6,1.15,sign('BIN','#ffffff','#157a4c',512,160),frame='#157a4c',depth=.02)
        P_box(r,D@T(Ln,H_/2+.35,0),.14,H_,W_,c);P_box(r,D@T(Ln/2,.30,0),Ln,.12,W_,dark(c,.2));P_box(r,D@T(Ln/2,H_+.38,0),Ln,.14,W_+.1,c)
        for x in(.7,5.9):
            for z in(-1.4,1.4):P_cyl(r,D@T(x,.17,z)@RX(math.pi/2)@T(0,-.1,0),.17,.2,'#24222b')
        fl=bounce(pr(t,650.16,.42));P_box(r,D@T(0,H_+.42,0)@RZ(lerp(-1.9,.86,fl))@T(-1.05,0,0),2.1,.12,W_+.3,'#26c57d')
        kx=pr(t,648.5,1.7);ang=lerp(-2.6*math.pi,0,1-(1-pr(t,648.5,.98))**1.35);x=lerp(-26,2.1,kx**.92);z=lerp(1.2,0,ss(pr(t,648.5,1.0)));M=B@T(x,.36 if x>1.0 else lerp(0,.36,cl((x+2.2)/3.2)),z)@RY(math.pi+ang)@T(0,0,0);wb=.05*math.exp(-hit*6)*math.sin(hit*30) if hit>0 else 0
        car(r,M@RZ(wb),'WIL',23,driver=None,dist=u*9*(1-k),tyre='med');helmet(r,M@RZ(wb)@T(.02,1.01,0),shell='#ffffff',trim='#2347d8',stripe='#2347d8',visor='#20202a',glint='#7fd3ff',scale=1.02)
        for i in range(22):
            ph=(t*1.25+i/22)%1;tt=t-ph*.8
            if tt<650.15:kk=pr(tt,648.5,1.7);a=lerp(-2.6*math.pi,0,1-(1-pr(tt,648.5,.98))**1.35);p=xf(B@T(lerp(-26,2.1,kk**.92),0,lerp(1.2,0,ss(pr(tt,648.5,1.0))))@RY(math.pi+a),(-1.8,.2,.8 if i%2 else -.8));P_smoke(r,(p[0],p[1]+ph*.7,p[2]-ph*1.5),(.22+ph*.45)*(1-ph*.6),'#fff0fa',i)
        burst(r,t,650.2,xf(B,(-.6,.8,0)),16,4,3,.8,.22)
        for i,sc in enumerate(('10','9.5','10')):
            up=back(pr(t,650.28+i*.07,.22));x=6.2+i*1.25;o=fig(r,T(x-4.2,0,-5.6+.0*i)@RY(-math.pi/2+.35),'race','#ff8a1f',YEL,legs='#ff8a1f',skin=i+1,hair=['short','puff','bald'][i],mood='happy' if t>650.2 else 'shock',hands=((.3,lerp(.8,1.86,up),-.17),(.3,lerp(.8,1.86,up),.17)))
            if up>.05:P_board(r,T(x-4.2+.12,2.32,-5.15)@RY(.1)@S(max(.01,up)),1.0,.74,sign(sc,INK,'#fffdf5',256,192))
        r.cam(spline(t,[(648.4,(-9.5,1.3,9.6)),(649.5,(-2.2,1.2,8.4)),(650.3,(1.7,1.5,6.0)),(651.3,(2.3,1.6,5.0))]),spline(t,[(648.4,(-10,1.0,2)),(649.5,(1.5,1.1,.5)),(650.3,(6.0,1.5,-2.4)),(651.3,(6.0,1.5,-2.8))]),46)
    def over(s,t,g,r):
        if 650.2<t<650.75:
            with g.at(1420,250,back(pr(t,650.2,.12)),8):g.star(0,0,170,280,12,YEL,ink=11,jag=.22);g.text('THUD',0,40,130,RED,'bang','c')
cue(648.8,'screech',-3);cue(650.2,'thud',2)
# =====================================================================  11 TURN 14, OR SOMETHING
TURNS=[(1,270),(2,500),(3,700),(4,930),(5,1320),(6,2490),(7,2575),(8,2750),(9,3560),(10,3930),(11,4070),(12,4215),(13,4325),(14,4450),(15,4725),(16,4965)]
def mapmesh():
    C=TK.C[:-1];mn,mx=C.min(0),C.max(0);k=10.6/(mx[1]-mn[1]);mid=(mn+mx)/2;P=np.c_[(C[:,1]-mid[1])*k*1.42,-(C[:,0]-mid[0])*k*1.42];return P
@scene(651.15,654.05)
class Turn14:
    HOPS=[(651.40,14),(652.84,9),(653.10,5),(653.36,1)]
    def __init__(s):
        s.P=mapmesh();P=s.P;D=np.roll(P,-1,0)-np.roll(P,1,0);D/=np.linalg.norm(D,axis=1)[:,None];N=np.c_[-D[:,1],D[:,0]];n=len(P)
        def f(b):
            for w,y,c in((.44,.02,'#ffffff'),(.33,.035,'#2b2350')):
                v=np.vstack([np.c_[(P-N*w)[:,0],np.full(n,y),(P-N*w)[:,1]],np.c_[(P+N*w)[:,0],np.full(n,y),(P+N*w)[:,1]]]);F=[]
                for i in range(n):j=(i+1)%n;F+=[(i,i+n,j+n),(i,j+n,j)]
                b.tris(v,F,c,MATTE|NOINK);b.tris(v,F,c,MATTE|NOINK,flip=True)
        s.m=mesh('a4_map',f);s.c=P.mean(0);s.N=N
    def tp(s,n,o=0.):
        q=dict(TURNS)[n];i=int(q/TK.len*len(s.P))%len(s.P);p=s.P[i];a,b=p+s.N[i]*.86,p-s.N[i]*.86;w=s.P
        e=max((a,b),key=lambda z:np.min(np.linalg.norm(w-z,axis=1)));return p,e
    def pin(s,t):
        pos=np.array([*s.tp(14)[0]]);y=max(0,1-pr(t,651.28,.14))*6
        for (h,n),(h0,n0) in zip(s.HOPS[1:],s.HOPS[:-1]):
            if t>=h-.14:k=pr(t,h-.14,.17);a,b=s.tp(n0)[0],s.tp(n)[0];pos=a+(b-a)*ss(k);y=math.sin(k*math.pi)*1.4 if k<1 else 0
        k=pr(t,653.6,.2)
        if k>0:pos=pos+(np.array([4.3,3.6])-pos)*ss(k);y=max(y,math.sin(k*math.pi)*1.6+.0*k)
        return pos,y
    def world(s,t,r):
        table(r,rad=10);P_box(r,T(0,.0,0),17.5,.03,10.8,'#fff4df',id=248,flags=NOSHADOW);r.draw(s.m,I4,id=247)
        for n,_ in TURNS:
            p,e=s.tp(n);hot=any(h<=t<h+.45 and k==n for h,k in s.HOPS);sc=1.35 if hot else 1;P_cyl(r,T(e[0],.03,e[1]),.34*sc,.09+.1*hot,YEL if hot else RED);r.draw(word3(str(n),.10),T(e[0],.14+.1*hot,e[1]+.17*sc)@RX(-math.pi/2)@S(.30*sc),INK if hot else '#ffffff',INK)
        (x,z),y=s.pin(t)[0],s.pin(t)[1];M=T(x,y,z)@RZ(.12*math.sin(t*20)*(y>0));r.draw(mesh('a4_pin',lambda b:(b.cyl(.0,1.5,T(0,.75,0),'#c9d0e0',GLOSS,8,.06),b.lathe([(0,1.4),(.36,1.42),(.30,1.55),(.20,1.75),(.22,2.1),(.40,2.3),(.42,2.42),(0,2.5)],20,'A',GLOSS))),M,RED);car(r,M@T(0,2.5,0)@RY(.5+t*.6)@S(.27),'WIL',23,driver=None)
        for i in range(5):P_cyl(r,T(-8.2+i*.1,.0+i*.28,4.2+rnd(i)*.1),.62,.26,[YEL,PINK,TEAL,'#ffffff',BLUE][i])
        P_cyl(r,T(4.3+2.2,.02,3.6),1.0,1.5,'#ffffff');P_cyl(r,T(6.5,1.42,3.6),.86,.12,'#5a2d17')
        q=s.pin(max(t,651.5)-.0)[0];w=spline(t,[(651.0,(1.4,5.2,6.6)),(652.4,(2.2,4.4,5.6)),(653.4,(.6,6.8,7.4)),(654.2,(2.6,5.4,8.0))]);k=ss(pr(t,652.7,.7));T1=(s.tp(14)[0][0],.7,s.tp(14)[0][1]);r.cam(w,(lerp(T1[0],.8,k),.7,lerp(T1[2],.4,k)),46,cy=-64)
    def over(s,t,g,r):
        (x,z),y=s.pin(t);p=r.project((x,y+2.55,z))
        if t<652.8:g.slab('TURN 14',420,195,124,YEL,stampk(t,651.4),-4)
        elif t>652.95:
            g.slab('TURN 14',420,195,124,'#d9cfc0',1,-4)
        if t>652.7:  # one pen: strikes the number out, then writes the correction under it. the pin hops about on its own
            a,b=strike(130,222,715,178,2),pstrokes('SOMEWHERE',545,400,100,'c');pendraw(g,t,652.98,.2,a,show=False,w=17);pendraw(g,t,653.28,.42,b,show=False,w=20);x_,y_=pentip(g,a,pr(t,652.98,.2));e=ss(pr(t,653.18,.1));q_=pentip(g,b,pr(t,653.28,.42));f=1-eo(pr(t,652.72,.26))+ei(pr(t,653.74,.22));f<1.2 and pen(g,lerp(x_,q_[0],e)+f*900,lerp(y_,q_[1],e)-f*1000,-52)

# =====================================================================  12 ANOTHER SAFETY CAR
trans(654.05,'slide',.28,dir='l')
@scene(654.05,655.7)
class SCar:
    def __init__(s):s.bd=tex('a4_scb',512,256,lambda g:g.text('SC',256,212,236,INK,al='c'),YEL)
    def world(s,t,r):
        u=t-654.05;q=2900+u*26;M=TK.M(q);env(r,2.9,radius=14,sun=rel(M,(.6,.75,-.4)));r.light(sun=rel(M,(.6,.75,-.4)),sunc=(1.05,1,1.05),shade=(.5,.4,.8),rim=.25,rimc=(1,.6,.3),radius=14);road(r,q,3,200,300);lights(r,2700,8,40)
        car_x=lerp(-16,0,eo(u/.55));r_=.03*math.sin(t*9);SM=M@T(car_x,0,.3)@RX(r_);safety_car(r,SM,dist=q,t=t);P_rbox(r,SM@T(2.24,.42,0),.12,.2,1.0,'#17131c',.03);[r.draw(mesh('a4_hl',lambda b:b.box(.12,.12,.34,None,'A',EMIS,.03)),SM@T(2.13,.62,z),'#fffbe0') for z in(-.62,.62)]
        # an LED board on the roof, clear of the bodywork: he knows he has been here before
        [P_cyl(r,SM@T(-.75,1.30,z),.03,.40,'#24222b') for z in(-.5,.5)];P_screen(r,SM@T(-.72,1.98,0)@RY(math.pi/2),1.75,.56,sign('ME AGAIN','#ffc21a','#17131c',512,164),frame='#24222b',depth=.08,glow=True)
        for i,(tm,n,d) in enumerate((('RBR',3,'VER'),('MER',12,'ANT'),('FER',16,'PAT'),('FER',44,'HAM'))):car(r,TK.M(q-9.5-i*8.2+car_x,(-1.2 if i%2 else 1.7)+.8*math.sin(t*3+i)),tm,n,driver=d,dist=q,tyre='hard')
        for i in range(8):
            for s_ in(-1,1):on=(int(t*6)+i)%2;l=TK.M(q-34+i*13-(q%13),s_*14.3);P_screen(r,l@RY(-math.pi/2+math.pi)@T(0,2.2,0)@RY(math.pi),2.6,1.3,s.bd if on else tex('a4_scb2',64,32,lambda g:g.fill('#8a5a10')),glow=True)
        r.cam(xf(M,spline(t,[(653.9,(7.5,.75,-2.6)),(654.9,(6.2,.62,-1.6)),(655.9,(7.2,1.0,1.6))])),xf(M,(-2.5,1.62,.35)),48,roll=.05)
        s.on=int(t*5)%2
    def over(s,t,g,r):
        g.fill('#ff8a1f',.10*s.on);k=stampk(t,654.7);g.slab('SAFETY CAR',960,285,150,YEL,k,-3)
        st=pstrokes('ANOTHER',960,186,104,'c')
        if t>654.8:pendraw(g,t,654.94,.40,st,w=21,show=False);a=pentip(g,st,pr(t,654.94,.40));f=1-eo(pr(t,654.66,.28))+ei(pr(t,655.38,.2));f<1.2 and pen(g,a[0]+f*900,a[1]-f*1000,-52)
cue(654.15,'siren',-5)
# =====================================================================  13 EVERYONE LOOKS AT EVERYONE
@scene(655.7,658.05)
class Dread:
    """no word is spoken. the heads turn."""
    P=[('team','#2347d8','#7fd3ff'),('race',RED,'#fff4df'),('suit','#2b2f45',YEL),('team','#24308a',YEL),('team','#dfe5ea','#12c6b4'),('team','#ff7a1a',INK),('race','#24308a',YEL),('team','#0f6b5c','#c8f04a')]
    def world(s,t,r):
        env(r,3.2,center=(0,1,0),radius=8,sun=(-.4,.65,.8),gr=False);P_box(r,T(0,-.05,0),60,.1,40,'#6a4cc0',id=250,flags=MATTEI);P_box(r,T(0,3,-4.2),60,6,.3,'#5a35c0',id=251,flags=MATTEI)
        for i in range(7):
            x=-13.5+i*4.5;P_box(r,T(x,1.6,-4.0),3.7,3.2,.1,'#ff9a3a',flags=MATTEI);P_box(r,T(x,3.5,-3.95),4.1,.35,.2,['#ff4fd0','#22d8ff'][i%2],flags=UNLIT)
        a=eio(pr(t,656.02,.5));b=eio(pr(t,656.78,.45));c=eio(pr(t,657.22,.5))
        for i,(o,c1,c2) in enumerate(s.P):
            x=(i-3.5)*1.16;pair=1 if i%2==0 else -1;pair2=-1 if i%2==0 else 1
            if i in(0,7):pair2=0
            y=pair*1.15*a;y=lerp(y,pair2*1.15,b);y=lerp(y,0,c);md='neutral' if t<656.3 else 'worried' if t<657.35 else 'shock'
            fig(r,T(x,0,.35*(i%2))@RY(-math.pi/2+y*.28),o,c1,c2,legs=dark(c1,.3) if o!='race' else None,skin=i%5,hair=['short','puff','short','bald','short','puff','puff','bald'][i],hairc=['#3a2618','#a06a3a','#1d1a20','#777','#7a3b1e'][i%5],mood=md,hr=(y*.62,-.03,0),headset=['#24222b',False,False,YEL,'#24222b',RED,False,'#24222b'][i],hands=((.13,.74,-.33),(.13,.74,.33)))
        r.cam(spline(t,[(655.5,(-2.6,1.6,4.0)),(656.8,(-.2,1.55,3.7)),(658.2,(.35,1.5,2.75))]),spline(t,[(655.5,(-1.9,1.42,0)),(656.8,(0,1.42,0)),(658.2,(.35,1.42,0))]),42)
    def over(s,t,g,r):
        if t>657.3:g.slab('oh no',960,175,170,YEL,back(pr(t,657.3,.2)),-3,f='bang')
cue(657.3,'gasp',-2)
# =====================================================================  14 THE TAPE
YR=['2017','2018','2019','2020','2021','2022','2023','2024']
def tape(r,M,yr,big=False):
    P_rbox(r,M,2.1,.42,1.2,'#24222b',.05);P_screen(r,M@T(0,0,.615),1.8,.30,sign('ABU DHABI '+yr,INK,CREAM if yr!='2021' else '#ff5a4a',1024,176),frame='#24222b',depth=.01)
    if big:P_screen(r,M@RX(-math.pi/2)@T(0,0,.22),1.75,.86,tex('a4_tl',512,256,lambda g:(g.rect(0,0,512,70,RED),g.text('ABU DHABI',256,54,52,'#ffffff',al='c'),g.text('2021',256,200,136,INK,al='c'),g.text('DO NOT PLAY',256,244,32,RED,'bar9','c')),CREAM),frame='#24222b',depth=.01)
@scene(658.05,661.45)
class Tape:
    """the one tape nobody wanted slides out by itself, and the VCR eats it"""
    def world(s,t,r):
        r.skyc('#ff6fa0','#ffb26b');r.light(sun=(-.4,.65,.8),sunc=(1.08,.98,.95),shade=(.50,.36,.70),rim=.5,rimc=(1,.8,.4),center=(0,2,0),radius=7);P_box(r,T(0,3,-1.6),30,14,.3,'#ff6fa0',id=250,flags=MATTEI)
        for i in range(14):P_box(r,T(-13+i*2,3,-1.42),.9,14,.04,'#ff86b0',id=250,flags=NOSHADOW)
        for y in(1.42,4.62):P_rbox(r,T(0,y,-.35),11,.22,2.1,'#7a3fb8',.05)
        for x in(-5.4,5.4):P_box(r,T(x,2.2,-.35),.24,7,2.1,'#6a33a4')
        sl=eo(pr(t,658.16,.5));fl=eio(pr(t,658.62,.4));ins=eio(pr(t,660.0,.42));wob=.05*math.sin(t*40)*(1-pr(t,658.1,.4))
        ks=[(-2.4,0),(-2.4,1),(-2.4,2),(0,0),(0,2),(2.4,0),(2.4,1),(2.4,2)]
        slots=[(-2.35,0,'2017'),(-2.35,1,'2018'),(-2.35,2,'2019'),(0,0,'2020'),(0,1,'2021'),(0,2,'2022'),(2.35,0,'2023'),(2.35,1,'2024')]
        for x,k,y in slots:
            if y=='2021':continue
            away=.18*sl*(1 if x>0 else -1 if x<0 else 0);up_=(.10*sl-.55*bounce(pr(t,658.46,.36))) if (x==0 and k==2) else 0;tape(r,T(x+away,1.76+k*.45+up_,-.25)@RZ(.04*(rnd(k,x)-.5)+away*.15),y)
        # VCR on the lower deck
        V=T(0,.62,.05);P_rbox(r,V,5.6,1.3,1.9,'#30304a',.08);P_box(r,V@T(0,.18,.94),2.4,.52,.06,'#0d0b16');P_box(r,V@T(2.05,.2,.96),1.0,.42,.05,'#0d0b16');P_screen(r,V@T(2.05,.2,1.0),.9,.34,sign('PLAY' if t>660.42 and int(t*4)%2 else '--:--','#3dff9a','#0d2018',256,96),glow=True,depth=.02)
        for i in range(4):P_cyl(r,V@T(-2.4+i*.42,-.36,.95)@RX(math.pi/2),.12,.08,[RED,CREAM,CREAM,YEL][i])
        z=lerp(-.25,1.9,sl);y=lerp(1.76+.45,2.35,sl);tilt=fl*1.25;y=lerp(y,.80,ss(pr(t,659.72,.3)));z=lerp(z,1.9,1)-ins*2.55;tilt*=1-ss(pr(t,659.72,.3));sc=1.0
        M=T(0,y+wob*.2+.04*math.sin(t*3)*fl*(t<659.7),z)@RX(tilt)@RZ(wob)
        if ins<1:tape(r,M,'2021',True)
        for i in range(16):  # dust
            q=pr(t,658.15+rnd(i)*.25,.7)
            if 0<q<1:P_smoke(r,((rnd(i,1)-.5)*2.6*(1+q),2.15+q*(.8+rnd(i,2)),.5+rnd(i,3)*1.2+q*1.0),(.12+.32*q)*(1-q)*1.6,'#e8d6e0',i)
        for i in range(2):  # two mechanics hide behind the furniture, peeking
            x=[-4.35,4.35][i];h=eo(pr(t,658.9+i*.2,.4));fig(r,T(x,lerp(-2.2,-.75,h),1.3)@RY(-math.pi/2+(-.55 if i==0 else .55)),mood='worried' if t<660.4 else 'scream',**dict(CREW,c1=[RED,'#24308a'][i],legs=[RED,'#24308a'][i]),skin=i*2,hair=['short','puff'][i],hands=((.3,1.45,-.12),(.3,1.45,.12)))
        r.cam(spline(t,[(657.9,(-.9,2.7,6.0)),(659.2,(.2,2.7,5.4)),(660.0,(0,1.9,6.2)),(661.5,(0,1.2,3.8))]),spline(t,[(657.9,(0,2.15,0)),(659.2,(0,2.2,0)),(660.0,(0,1.45,0)),(661.5,(0,.85,0))]),44)
    def over(s,t,g,r):
        if t>660.3:  # tracking noise
            k=pr(t,660.3,.2);a=g.arr;f=int(t*24)
            for i in range(9):
                y=int(rnd(i,f)*1000);h=int(8+rnd(i,f+1)*46);a[y:y+h]=np.roll(a[y:y+h],int((rnd(i,f+2)-.5)*260*k),1)
            for i in range(60):x=rnd(i,f+3)*1920;y=(rnd(i%5,f+4)*1080+rnd(i,f)*26);g.rect(x,y,20+rnd(i,f+5)*110,4,'#ffffff',.8*k)
            g.rect(1462,48,420,130,INK,.92,10);g.text('PLAY',1500,150,110,'#ffffff','mono',ink=14);g.poly([(1790,72),(1790,148),(1856,110)],'#ffffff',ink=8)
            if t>660.62:g.text('ALL OVER AGAIN',1020,900,96,YEL,'mono',ink=16)
cue(660.35,'static',-4)

# =====================================================================  15 TWO DOORS
@scene(661.45,664.1)
class Doors:
    def __init__(s):s.a=sign('TRACK','#ffffff','#0a8fc4',512,160);s.b=sign('PIT',INK,'#ffb01f',512,160)
    def world(s,t,r):
        M=TK.M(1700);C=lambda x,y,z:xf(M,(x,y,z));env(r,3.4,center=C(0,0,0),radius=13,sun=rel(M,(-.5,.75,.45)));road(r,1700,3,320,120);lights(r,1716,6,30,lane=17)
        for z,tx,c,g_ in((-3.1,s.a,'#22b8ff','#7fe9ff'),(3.1,s.b,ORANGE,'#ffd66b')):
            for sg in(-1,1):P_rbox(r,M@T(0,2.0,z+sg*1.95),.5,4.0,.5,c)
            P_rbox(r,M@T(0,4.2,z),.6,.5,4.4,c);P_screen(r,M@T(-.32,5.0,z)@RY(-math.pi/2),3.9,1.2,tx,frame=INK);r.draw(mesh('a4_neon',lambda b:(b.box(.08,.10,3.5,T(0,3.9,0),'A',EMIS),[b.box(.08,3.8,.10,T(0,1.95,w),'A',EMIS) for w in(-1.68,1.68)])),M@T(-.27,0,z),g_)
            for sg in(-1,1):
                a=0
                if z<0:
                    for h in(661.86,662.92):
                        v=t-h
                        if v>0:a+=1.75*min(1,v/.16)*math.exp(-max(0,v-.45)*2.6)*(math.cos(max(0,v-.45)*8))
                else:a=.10*math.sin(t*3+sg)
                P_rbox(r,M@T(0,1.55,z+sg*1.62)@RY(sg*a)@T(0,0,-sg*.79),.12,2.3,1.52,mixc(c,'#ffffff',.25),.04)
        for k,(tm,n,d,h) in enumerate((('RBR',3,'VER',661.98),('MER',12,'ANT',663.04))):
            x=(t-h)*21+0-.0
            if -34<x<90:car(r,M@T(x,0,-3.1),tm,n,driver=d,dist=x,tyre='hard')
        x=lerp(-26,-7.6,eo(pr(t,662.9,1.1)));car(r,M@T(x,0,.0),'FER',16,driver=None,dist=x,tyre='hard',brake=pr(t,663.5,.1));helmet(r,M@T(x+.02,1.01,0)@RY(-.55*eio(pr(t,663.7,.3))),scale=1.02)
        for i in range(2):fig(r,M@T(1.6,0,5.9+i*.95-.0)@RY(math.pi*.93),**CREW,head=CH,hands=((.35,1.5+.2*math.sin(t*9+i),-.3),(.35,1.5+.2*math.sin(t*9+i+1),.3)))
        r.cam(C(*spline(t,[(661.2,(-10.5,1.5,-6.8)),(662.4,(-11.6,1.7,-2.4)),(664.2,(-15.8,3.3,2.6))])),C(*spline(t,[(661.2,(0,2.0,-2.4)),(662.4,(0,2.3,-.7)),(664.2,(0,1.5,.3))])),50)
    def over(s,t,g,r):
        tower(g,t,662.0,664.3,1540,140,53)
cue(661.88,'creak',-3)
# =====================================================================  16 DO NOT BOX
ENG=dict(CREW,outfit='team',legs='#3a3a4a',glove=None,hair='short',hairc='#5a3420',skin=0)
trans(664.1,'whip',.3)
@scene(664.1,667.65)
class Engineer:
    """a calm man with a headset. for three seconds."""
    def __init__(s):s.sc=[tex(f'a4_es{i}',512,288,lambda g,i=i:(g.fill('#2412a0'),[g.line(0,y,512,y,'#3a2ad8',3) for y in(72,144,216)],g.stroke([(16+j*24,150+80*math.sin(j*.8+i*2)*rnd(j,i+4)) for j in range(21)],['#22d8ff',YEL][i],10),g.text(['TYRES','FEELINGS'][i],24,56,48,'#ffffff','bar9'))) for i in range(2)]
    def world(s,t,r):
        env(r,3.3,center=(0,1,0),radius=7,sun=(-.45,.7,.75),gr=False);r.skyc('#ff3f7a','#ff9a5c');P_box(r,T(0,-.05,0),60,.1,40,'#c02a6a',id=250,flags=MATTEI)
        rays=eo(pr(t,667.0,.15));sh=(.03*math.sin(t*85),.03*math.sin(t*71)) if t>667.0 else (0,0)
        P_rbox(r,T(0,.5,.62),6.2,1.0,.7,RED,.06);P_box(r,T(0,.80,.98),6.2,.12,.03,'#fff4df')
        L_=[('HEART RATE: 60','#3dff9a'),('HEART RATE: 90','#ffd21a'),('HEART RATE: 160','#ff9a1a'),('HEART RATE: YES','#ff3a2a')][sum(t>=h for h in(665.95,666.4,666.98))]
        P_screen(r,T(0,2.42,-1.5),3.3,.62,sign(L_[0],L_[1],'#17131c',1024,192),frame='#24222b',glow=True)
        for i in range(2):P_screen(r,T((-1,1)[i]*2.95,2.36,-1.35)@RY((.22,-.22)[i]),2.1,1.15,s.sc[i],frame='#24222b')
        for x in(-2.95,0,2.95):P_box(r,T(x,.95,-1.75),.12,2.3,.12,'#8a1f4a')
        for i,x in enumerate((-1.36,0,1.36)):
            if x:
                y=eio(pr(t,667.05,.22));fig(r,T(x*(1+.12*y),0,-.15)@RY(-math.pi/2+(.5 if x>0 else -.5)*0),mood='neutral' if t<666.9 else 'scream',**dict(ENG,hair=['side','x','puff'][i],hairc=['#c98a4a','','#1d1a20'][i],skin=[3,0,2][i],headset='#24222b'),lean=(0,(-.28 if x<0 else .28)*-y*1,0),hr=(0,0,0),hands=((.42,1.06,-.2),(.42,1.06,.2)) if y<.3 else ((.05,1.62,-.24),(.05,1.62,.24)))
        k=pr(t,667.0,.12);press=eo(pr(t,666.35,.2));fig(r,T(sh[0],sh[1],-.15)@RY(-math.pi/2)@S(1+.12*back(k)),mood='neutral' if t<665.9 else 'sweat' if t<666.6 else 'angry' if t<667.0 else 'scream',**ENG,headset=YEL,hscale=1.42+.25*back(k),hr=(0,.05+.12*k,0),lean=(-.1*press+.32*k,0,0),hands=((.45,1.06,-.22),(lerp(.45,.16,press),lerp(1.06,1.62,press),lerp(.22,.27,press))))
        if k>0:
            for i in range(10):q=(t*3+i/10)%1;a=i*2.1;P_sphere(r,T(math.cos(a)*(.25+q*.9),1.85+math.sin(a)*(.15+q*.6),.5+q*2.2),.05*(1-q)+.015,'#8fdcff')
        z=lerp(3.35,2.75,ss((t-664.1)/2.8))-.75*k;r.cam((lerp(-1.0,.05,ss((t-664.1)/3)),1.55,z+.3),(0,lerp(1.34,1.50,k),0),42,roll=.02*sh[0]*20)
        # cameras shaking lamps
    def over(s,t,g,r):
        g.name(t,664.5,666.62,"ROBERT'S RACE ENGINEER",'calm (for now)',90,790)
        if t>667.0:
            j=int(t*12)%2
            for R_ in range(4):
                q=((t-667.0)*2.6+R_/4)%1;g.circle(960,430,180+q*900,None,(1-q)*.8,26*(1-q)+4,'#ffffff')
            with g.at(960,858,1.0+.05*j,-1.5+2.5*j):g.text('AAAAAAAAAA!',0,40,170,YEL,'bang','c',ink=34,sh=(10,12))
cue(666.45,'radio_on',0)
@scene(667.65,671.7)
class DoNotBox:
    """the scream has wind in it. the words are solid."""
    W=[('DO',668.80,2),('NOT',668.92,1),('BOX',669.20,0),('DO',670.30,2),('NOT',670.42,1),('BOX',670.74,0)]
    def world(s,t,r):
        env(r,3.5,center=(1,1,0),radius=10,sun=(-.5,.7,.6),gr=False);r.skyc('#ff2f6e','#ffa04a');P_box(r,T(0,-.05,0),90,.1,40,'#b0266a',id=250,flags=MATTEI);u=t-667.65;sh=.04*math.sin(t*80)*(t<669.6 or t>670.25)
        for i in range(9):P_box(r,T(-14+i*5.5-(t*0),2.6,-6.5),.35,5.2,.3,'#ff6aa0');P_box(r,T(-14+i*5.5,5.0,-6.4),5.6,.5,.4,RED)
        on=(1 if 668.4<t<669.6 or t>670.2 else .35);hot=pr(t,668.8,1.6);o=fig(r,T(-4.6,0,0)@S(1.35),mood='scream' if on>.5 or t<668.2 else 'angry',**dict(ENG,skin=mixc(SKIN[0],'#ff5a4a',.75*hot)),headset=YEL,hscale=1.75,lean=(.42*on,0,0),hr=(0,.02,.05*math.sin(t*30)*on),hands=((-.25,.95,-.42),(.05,1.55+sh,.33)),feet=((.28,0,-.14),(-.35,0,.14)))
        H=o['head']  # steam whistles straight up out of the top of his cap: a kettle, not a melting man
        if hot>0:
            for i in range(14):
                q=(t*1.7+i/14)%1;p=xf(H,(-.03,.24,(-1 if i%2 else 1)*.05));P_smoke(r,(p[0]-q*.35,p[1]+.05+q*1.55,p[2]+(-1 if i%2 else 1)*q*.42),(.07+q*.24)*hot*(1-q*.35),'#ffffff',i)
        for i,(x,z,yy) in enumerate(((3.55,-1.2,1.75),(5.3,-.4,1.35))):  # two colleagues flying like flags
            P_cyl(r,T(x,0,z),.09,2.9,'#d5dbe6');f=eo(pr(t,667.7+i*.1,.3))*(1 if on>.5 else .86);fl=math.sin(t*22+i*2)*.10*on
            Q=T(x+.12,yy+.55*(1-f)*0,z)@RZ(-(math.pi/2-.05)*f+fl*.6-.0)
            fig(r,Q@T(0,-1.45+0,0)@RY(math.pi) if f<.02 else T(x,yy,z)@RZ(math.pi/2*f*1.0+fl*.5-math.pi*0)@T(-.0,-1.62,0)@RY(math.pi),mood='scream',**dict(ENG,hair=['long','puff'][i],hairc=['#d9a23a','#1d1a20'][i],skin=[3,2][i],headset='#24222b'),hands=((.06,1.80,-.07),(.06,1.62,.07)),feet=((.12*math.sin(t*25+i),.0,-.12),(.12*math.sin(t*25+i+2),.0,.12)),hr=(0,.0,0))
        for i in range(24):
            q=(t*(.9+rnd(i))+rnd(i,2))%1;P_board(r,T(-4+q*16,.4+rnd(i,3)*3.4+math.sin(q*12+i)*.3,-2.4+rnd(i,4)*2.6-.4)@RY(t*8+i)@RX(t*6+i),.34,.44,tex('a4_scrap',64,64,lambda g:g.fill('#fffdf5')))
        for w,t0,row in s.W:
            if t<t0:continue
            v=t-t0;two=t0>670;cap=1.24 if two else 1.10;pitch=cap*1.13;hold=669.95 if not two else 672.2;e=eo(v/.28);x=lerp(-2.9,.35,e)+max(0,t-hold)*30;sc=lerp(.25,1.,e)*cap
            if x<16:letters(r,w,T(x+sh*2,lerp(1.5,(.12 if two else .30)+row*pitch,e),1.2)@RZ(.02*math.sin(t*50+row))@S(sc),'#ffffff' if w!='NOT' else YEL,RED,.40)
        r.cam(spline(t,[(667.5,(-2.4,1.9,4.2)),(668.45,(-1.9,1.9,5.4)),(669.0,(-.9,1.8,8.4)),(670.2,(-.6,1.7,8.8)),(671.8,(-.2,1.9,8.4))]),spline(t,[(667.5,(-3.2,1.9,0)),(668.45,(-2.4,1.9,0)),(669.0,(-.65,2.0,0)),(671.8,(-.4,2.05,0))]),42,roll=.012*math.sin(t*60)*(on>.5))
    def over(s,t,g,r):
        if t>668.5:g.speed(330,430,t,30,'#ffffff',.45,560)
cue(670.74,'boom',-2)
# =====================================================================  17 HOW A NORMAL PERSON WOULD DO IT
trans(671.7,'dots',.42)
@scene(671.7,674.62)
class NormalWay:
    PT=[(-7.0,1.2),(-3.4,1.2),(-1.2,2.7),(1.6,3.4),(4.6,3.4)]
    def world(s,t,r):
        table(r,rad=9);toyroad(r,1.2);P_box(r,T(1.2,.014,3.45),9.4,.02,1.7,'#e9b04a',flags=NOSHADOW,id=246);P_board(r,T(-3.2,.05,3.45)@RX(-math.pi/2),1.5,.62,sign('PIT',INK,'#ffd66b',256,112))
        k=ss(pr(t,672.15,2.0));G_=None;n=len(s.PT)-1;x=lerp(-7.0,3.1,k);z=lerp(1.2,3.45,ss((x+3.6)/3.4));h=-math.atan(2.25/3.4*6*cl((x+3.6)/3.4)*(1-cl((x+3.6)/3.4))*1.0);toy(r,T(x,.03+.02*abs(math.sin(t*20))*(k<1),z)@RY(h),'FER',16,'PAT',t=k*3,sc=.40)
        for i in range(2):toy(r,T(5.2+i*2.6+(t-671.7)*.3,.03,1.2),['MER','RBR'][i],[12,3][i],['ANT','VER'][i],t=t)
        j=pr(t,674.3,.3);P_trophy(r,T(4.9,.02+1.0*0+math.sin(j*math.pi)*.35,3.45)@S(1.9*(1+.12*math.sin(j*math.pi))),YEL)
        for i,(p,c) in enumerate((((-1.6,4.9),YEL),((1.0,4.9),TEAL),((3.4,-1.6),PINK))):P_box(r,T(p[0],.10,p[1])@RY(.3*i),1.2,.2,.5,c)
        if t>674.3:burst(r,t,674.3,(4.9,1.5,3.45),26,4,8,1.2,.2,cols=[YEL,PINK,TEAL,'#ffffff'])
        note(r,T(7.4,1.0,3.0)@RY(-.35)@RX(-.25),'FREE|TROPHY',YEL,1.7)
        r.cam(spline(t,[(671.5,(-2.8,4.6,9.4)),(673.0,(-.6,5.0,9.4)),(674.8,(2.9,3.2,8.2))]),spline(t,[(671.5,(-3.0,.2,1.8)),(673.0,(-.4,.3,1.9)),(674.8,(3.2,.8,2.6))]),42)
    def over(s,t,g,r):
        P=[r.project((x,.1,z))[:2] for x,z in s.PT];e=P[-1];a=arrow2(P[-2][0],P[-2][1],e[0],e[1],0,48);pendraw(g,t,671.95,.85,[P[1:]]+[a[1]],w=15);penwrite(g,t,672.95,.42,'EASY',620,250,170,28,al='c',show=t>672.8)
cue(674.34,'bell',-3)
@scene(674.62,677.62)
class NormalHuman:
    """museum piece"""
    def __init__(s):s.pl=tex('a4_plq',512,256,lambda g:(g.text('NORMAL',256,86,82,INK,al='c'),g.text('HUMAN BEING',256,156,62,INK,al='c'),g.text('NOT FOUND IN MOTORSPORT',256,216,38,RED,'bar9','c')),'#f4d58a')
    def world(s,t,r):
        r.skyc('#12a594','#5fe0c8');r.light(sun=(-.4,.85,.6),sunc=(1.08,1.04,.95),shade=(.46,.55,.72),rim=.4,rimc=(1,1,.8),center=(0,1,0),radius=6);P_box(r,T(0,-.05,0),40,.1,30,'#e8c98a',id=250,flags=MATTEI);P_box(r,T(0,4,-3.6),40,8,.3,'#12a594',id=251,flags=MATTEI);P_box(r,T(0,.25,-3.42),40,.5,.1,'#ffffff')
        for i,x in enumerate((-4.6,4.4)):P_rbox(r,T(x,2.3,-3.4),2.1,2.6,.12,YEL,.05);P_board(r,T(x,2.3,-3.32),1.8,2.3,tex(f'a4_art{i}',256,320,lambda g:(g.fill(['#ff8f6e','#7c4dff'][i]),g.star(128,160,60,120,9,[YEL,PINK][i],ink=8),g.circle(128,160,40,['#fff','#12c6b4'][i],1,8))))
        P_rbox(r,T(0,.42,-.3),1.9,.84,1.7,'#ffffff',.05);P_screen(r,T(0,.42,.57),1.55,.72,s.pl,frame='#8a5a20',depth=.03)
        w=math.sin(t*7)*.16*(t<676.9);fig(r,T(0,.86,-.3)@RY(-math.pi/2)@S(.98),'suit','#d8b98a','#7fb2d8',legs='#a08a68',shoe='#7a4a2b',mood='happy',hair='side',hairc='#8a6a4a',hands=((.12,.72,-.32),(.24,1.58,.36+w)),hr=(0,0,.06*math.sin(t*3.5)))
        for x in(-.92,.92):
            for z in(-1.12,.52):P_box(r,T(x,1.98,z),.05,2.26,.05,'#c9d0e0')
        P_rbox(r,T(0,3.14,-.3),1.95,.10,1.75,'#c9d0e0',.03) if 0 else P_box(r,T(0,3.14,-.3),1.95,.10,1.75,'#c9d0e0',flags=NOSHADOW);P_box(r,T(0,1.98,.52),1.8,2.2,.012,'#dff8ff',alpha=.16,flags=NOINKI|NOSHADOW);[P_box(r,T(-.45+i*.3,2.2,.535)@RZ(-.5),.07,1.3-.4*i,.004,'#ffffff',alpha=.5,flags=NOINKI|NOSHADOW) for i in range(2)]
        for sg in(-1,1):P_cyl(r,T(sg*1.75,0,1.0),.05,.95,YEL);P_sphere(r,T(sg*1.75,.98,1.0),.09,YEL)
        [r.tube([(sg*1.75,.88,1.0),(sg*2.9,.6,1.05),(sg*4.2,.88,1.0)],.045,RED) for sg in(-1,1)]
        # Robert studies the exhibit
        k=eo(pr(t,675.7,1.0));rob(r,T(lerp(6.5,2.05,k),0,1.55)@RY(math.pi*.72),'race',hr=(lerp(0,.18,ss(pr(t,676.7,.4))),.10,0),**(walk(t-675.7,2.2)[1] if t<676.55 else dict(hands=((.05,.72,-.33),(.05,.72,.33)))))
        r.cam(spline(t,[(674.4,(-.8,1.6,4.5)),(675.6,(.1,1.6,4.4)),(677.8,(.8,1.6,4.5))]),spline(t,[(674.4,(0,1.13,0)),(675.6,(.25,1.12,0)),(677.8,(.8,1.14,0))]),42)

# =====================================================================  18 THE STONE FACE
def tea(r,M,t,steam=True):
    r.draw(mesh('a4_sauc',lambda b:b.lathe([(0,0),(.07,0),(.13,.022),(.125,.03),(.06,.012),(0,.012)],20,'A',GLOSS)),M,'#ffffff');P_cup(r,M@T(0,.014,0)@S(.95))
    if steam:
        for i in range(2):r.tube([xf(M,(.03*math.sin(t*2+k*1.4+i*2),.13+k*.055,(i-.5)*.03+.02*math.cos(t*1.7+k))) for k in range(5)],[.004,.010,.012,.009,.002],'#ffffff',flags=NOSHADOW|NOINKI,alpha=.75)
def pigeon(r,M,t,peck=0.):
    r.draw(mesh('a4_pig',lambda b:(b.sphere(.105,T(0,.12,0)@RZ(.35)@S(1.35,.95,.9),'A',0,14,9),b.box(.16,.02,.09,T(-.17,.08,0)@RZ(.3),'B',0,.008),b.sphere(.085,T(-.02,.135,.055)@RZ(.3)@S(1.3,.7,.5),'B',0,10,7),b.sphere(.085,T(-.02,.135,-.055)@RZ(.3)@S(1.3,.7,.5),'B',0,10,7),[b.cyl(.008,.07,T(.01,.03,z),'#ff8a5c',0,6) for z in(-.03,.03)])),M,'#8f9fd0','#5f6fb0')
    H=M@T(.105,.235+.012*math.sin(t*9),0)@RY(.6*noise(t*2.2,3))@RZ(-peck);r.draw(mesh('a4_pigh',lambda b:(b.sphere(.055,None,'A',0,12,8),b.cyl(.016,.05,T(.062,-.005,0)@RZ(-math.pi/2),'#ffb02e',0,8,.002),[b.sphere(.013,T(.03,.018,z),'#ffffff',0,8,6) for z in(-.042,.042)],[b.sphere(.007,T(.036,.019,z),INK,0,6,4) for z in(-.051,.051)],b.torus(.045,.018,T(-.03,-.055,0)@RZ(.3),'#3fd0a0',seg=12,rs=6))),H,'#7f8fd0')
def cockarm(r,M,hand,sg=1,col=RED,glove='#1b1b20'):
    """forearm coming out of the cockpit. returns hand matrix"""
    h=np.array(hand,float);r.tube([xf(M,(-.12,.66,sg*.20)),xf(M,(.02,.84,sg*.34)),xf(M,tuple(h*.8+np.array([.0,.80,sg*.3])*.2)),xf(M,h)],[.075,.070,.058,.046],col);H=M@T(*h)@S(1.05);r.draw(mesh('hand'),H,glove);return H
trans(677.62,'iris',.5,x=1500,y=520,x2=960,y2=500)
def _hsurf(a,y,o=.004):
    """point on the helmet shell: a = angle from the front towards +z, y = height"""
    P=[(-.165,.10),(-.13,.135),(-.06,.155),(.02,.165),(.09,.155),(.145,.12),(.175,.06)];r_=float(np.interp(y,[p[0] for p in P],[p[1] for p in P]))+o;c,s_=math.cos(a),math.sin(a);f=1.18 if c>0 else 1.08;return (r_*c*f+.035*max(0,c)**2*(1 if y<-.02 else .3),y,r_*s_)
def stonehead(r,M,st):
    """the matte black helmet turned to rough grey stone: st 0..1. no gloss, speckles, chips, dark cracks and moss"""
    L=lambda a,b:mixc(a,b,st);r.draw(mesh('helmet'),M,L('#1b1b20','#a5a096'),L('#2b2b33','#8b867c'),L('#1b1b20','#a5a096'),id=231,flags=MATTEI)
    r.draw(mesh('visor'),M,L('#0c0c12','#77736a'),L('#7fe9ff','#77736a'),id=231,flags=MATTEI)
    if st<.35:return
    k=ss((st-.35)/.65)
    for i in range(34):  # speckle: flat grains of darker and lighter rock
        a=(rnd(i,1)-.5)*4.4+.7;y=-.13+.29*rnd(i,2)
        if -.05<y<.09 and abs(a)<1.40:continue
        P_sphere(r,xf_(M,_hsurf(a,y,-.004)),(.007+.009*rnd(i,3))*k,'#6f6a60' if i%3 else '#cfcabd',flags=NOSHADOW|NOINKI|MATTEI)
    for j,P in enumerate((((.62,.168),(.78,.13),(.60,.10),(.86,.085)),((1.9,.15),(1.62,.10),(1.78,.04),(1.50,-.02),(1.66,-.09)),((.35,-.055),(.52,-.09),(.38,-.13)),((-.3,.165),(-.12,.13),(-.28,.10)))):  # cracks open one after the other
        q=pr(st,.4+.12*j,.3)
        if q>0:
            pts=[xf(M,_hsurf(a,y,.003)) for a,y in P];n=max(2,int(math.ceil(q*(len(pts)-1)))+1);pts=pts[:n]
            for p0,p1 in zip(pts,pts[1:]):r.tube([p0,p1],.0065,'#2e2a26',flags=NOSHADOW|NOINKI)
    for i,(a,y,s_) in enumerate(((1.15,.166,.034),(1.6,.158,.040),(2.1,.150,.034),(.95,.150,.022),(1.35,.128,.020),(.9,-.12,.030),(1.25,-.135,.034),(1.6,-.125,.024),(1.9,.115,.018),(-.7,.150,.030),(-.4,.165,.024))):  # a little moss on top and under the chin
        q=back(pr(st,.55+.03*i,.2))
        if q>0:p=xf(M,_hsurf(a,y,-.006));P_sphere(r,T(*p)@S(1.15,.75,1.15),s_*q,['#6fae3c','#5a9a34','#86c24a'][i%3],flags=NOSHADOW|MATTEI,id=233)
@scene(677.62,682.9)
class StoneFace:
    """so still that a pigeon takes him for a statue"""
    def world(s,t,r):
        u=t-677.62;q=1560+u*24;M=TK.M(q);env(r,3.8,center=xf(M,(0,1,0)),radius=6,sun=rel(M,(.45,.75,.5)),fogd=420);road(r,q,4,420,140);lights(r,1500,14,26,lane=15);r.toon(cell=7)
        for i in range(8):P_stand(r,TK.M(1520+i*36,-28),t=t,seed=i,roof=['#22d8ff','#ff4fd0'][i%2])
        for i,(tm,n,d) in enumerate((('FER',44,'HAM'),('MER',63,'BEA'))):car(r,TK.M(q-11-i*9,1.2*math.sin(t*2+i)),tm,n,driver=d,dist=q,tyre='hard')
        st=ss(pr(t,679.15,.6));carh(r,M,dist=q)
        hm=M@T(.02,1.01,0);stonehead(r,hm@S(1.02),st)
        H=cockarm(r,M,(.46,1.09,-.50),-1);tea(r,M@T(.53,1.135,-.51),t)
        # radio words bounce off
        if t>679.72:
            k=eo(pr(t,679.72,.45));fly=pr(t,682.45,.4);p=lerp(1.6,0,k);f=abs(math.sin(t*30))*(1-k+fly);PM=hm@T(-.03+p*.8,.180+p*.8+fly*1.6,p*.5-fly*1.2)@RY(-1.15+.0*p);pigeon(r,PM,t,.5*max(0,math.sin((t-681.2)*8)) if 681.2<t<682.0 else 0)
            if t>680.62:
                k2=eo(pr(t,680.62,.42));f2=abs(math.sin(t*30+1))*(1-k2+fly);P2=M@T(.27+.9*(1-k2)+fly*.5,1.035+1.0*(1-k2)+fly*1.4,-.455-1.1*(1-k2)-fly*1.0)@RY(-1.9)@S(.82);pigeon(r,P2,t+3,.7*max(0,math.sin((t-681.0)*9)) if 681.3<t<682.3 else 0)
                if f2>.15:
                    for sg in(-1,1):r.draw(mesh('a4_wing',lambda b:b.extrude([(-.09,0),(.08,0),(.05,.20),(-.06,.24)],.012,T(0,0,-.006),'A')),P2@T(-.02,.17,sg*.06)@RX(sg*(1.2-1.6*f2)),'#5f6fb0')
            if f>.15:
                for sg in(-1,1):r.draw(mesh('a4_wing',lambda b:b.extrude([(-.09,0),(.08,0),(.05,.20),(-.06,.24)],.012,T(0,0,-.006),'A')),PM@T(-.02,.17,sg*.06)@RX(sg*(1.2-1.6*f)),'#5f6fb0')
        r.cam(xf(M,spline(t,[(677.4,(4.6,1.5,3.4)),(678.9,(2.2,1.55,1.75)),(680.4,(1.5,1.52,1.22)),(682.0,(1.7,1.5,1.0)),(683,(1.95,1.5,.8))])),xf(M,spline(t,[(677.4,(.3,.95,0)),(678.9,(.05,1.05,.08)),(680.4,(.03,1.12,.06)),(683,(.03,1.14,.02))])),38)
    def over(s,t,g,r):
        for i,(t0,w,y) in enumerate(((677.75,'ROBERT?!',250),(678.2,'HELLO??',420),(678.65,'RESPOND!!',300))):
            v=t-t0
            if 0<v<1.0:
                a=eo(v/.28);b=ei(pr(v,.34,.6));x=lerp(1950,1330,a)+b*760;yy=y+b*(420 if i%2 else -420)
                with g.at(x,yy,1,-8+b*140):g.bubble(w,0,0,62,1,(-170,60) if v<.36 else None,YEL)
                if .27<v<.42:g.star(1180,yy+60,36,90,9,'#ffffff',ink=6)
        if 681.7<t<682.5:g.bubble('?',1190,190,120,back(pr(t,681.7,.2))*(1-ei(pr(t,682.36,.12))),(-110,60))
        if t>681.26:
            q=back(pr(t,681.28,.25))
            with g.at(385,300,q,-4+1.2*math.sin(t*5)):g.rect(-265,-105,530,210,'#f4d58a',1,10,9,'#8a5a20',sh=12);g.text('STATUE',0,-8,96,INK,al='c');g.text('PLEASE DO NOT WAKE',0,62,50,RED,'bar9','c')
def xf_(M,p):return T(*xf(M,p))

# =====================================================================  19 VOLUME
@scene(682.9,685.6)
class Volume:
    """four needles. three are trying to leave the building."""
    N=[('CREW',ORANGE),('MAX','#5a7cff'),('CROWD',PINK),('ROBERT',RED)]
    def __init__(s):
        s.f=[tex('a4_vu'+n,512,384,lambda g:(g.dots(0,200,512,184,'#f0d49a',16,0,.8),[g.line(256+190*math.cos(math.radians(a)),330-190*math.sin(math.radians(a)),256+(222 if a%30==0 else 208)*math.cos(math.radians(a)),330-(222 if a%30==0 else 208)*math.sin(math.radians(a)),INK if a>50 else RED,9 if a%30==0 else 5) for a in range(30,151,10)],g.stroke([(256+244*math.cos(math.radians(a)),330-244*math.sin(math.radians(a))) for a in range(28,56,4)],RED,16),g.text(n,126 if n!='ROBERT' else 392,356,42,c,al='c',ink=0),g.text('0',70,190,40,INK),g.text('MAX',400,190,40,RED)),CREAM) for n,c in s.N]
    def world(s,t,r):
        r.skyc('#1f6bff','#59d0ff');r.light(sun=(-.35,.65,.85),sunc=(1.06,1.02,1.0),shade=(.50,.48,.86),rim=.5,rimc=(1,.9,.6),center=(0,1.6,0),radius=7);P_box(r,T(0,-.05,0),60,.1,40,'#2f4fd0',id=250,flags=MATTEI);P_box(r,T(0,4,-2.2),60,8,.3,'#2f7bff',id=251,flags=MATTEI)
        for i in range(24):P_box(r,T(-12+i*1.04,4,-2.02),.5,8,.04,'#4a90ff',flags=MATTEI|NOSHADOW,id=251)
        for i,(n,c) in enumerate(s.N):
            x=(i-1.5)*2.75;loud=i<3;j=(.035*math.sin(t*70+i)) if loud else 0;M=T(x,2.35+j,-.2)@RZ(j*.6);P_rbox(r,M,2.5,2.1,.8,c if loud else '#24222b',.10);P_screen(r,M@T(0,.05,.43),2.15,1.62,s.f[i],frame='#17131c',depth=.03)
            a=math.radians(150 if not loud else 30+14*abs(math.sin(t*31+i*2))-9*(i==0));p=M@T(0,-.52,.50);ln=.93
            if i==0 and t>684.1:pass
            else:r.draw(mesh('a4_ndl',lambda b:b.box(1,.045,.03,T(.5,0,0),'A')),p@RZ(a)@S(ln,1,1),RED if loud else INK)
            P_cyl(r,p@RX(math.pi/2)@T(0,-.05,0),.10,.10,INK);P_cyl(r,T(x,0,-.2),.12,1.35,'#c9d0e0')
        if t>684.1:  # first needle leaves
            v=t-684.1;r.draw(mesh('a4_ndl'),T(-4.1+v*1.5,1.85+5.5*v-6*v*v,.6+v*2.2)@RZ(1.0+v*13)@S(.93,1,1),RED)
            r.tube([(-4.12,1.86,.35),(-4.12+.2*math.sin(t*20),2.3,.6),(-4.12+.35*math.sin(t*20+1),2.9,.7)],.03,'#c9d0e0')
        r.tube([(3.1,1.62,.28),(3.45,2.0,.31),(3.9,2.45,.28)],.006,'#ffffff');r.tube([(3.1,1.9,.28),(3.4,2.05,.31),(3.42,1.62,.28)],.006,'#ffffff')
        tap=max(0,math.sin((t-683.8)*16))*(683.8<t<684.9);o=fig(r,T(5.15,0,1.05)@RY(math.pi*.80),mood='worried' if t<684.9 else 'dead',**dict(CREW,outfit='team'),skin=2,hair='puff',hairc='#1d1a20',headset='#24222b',hands=((.1,.72,-.34),(.42-.06*tap,1.62,.10)),hr=(0,.18,0))
        r.cam(spline(t,[(682.7,(-3.4,2.0,4.9)),(683.7,(.2,2.0,6.2)),(684.6,(3.2,1.95,4.9)),(685.8,(3.75,2.0,4.0))]),spline(t,[(682.7,(-2.4,2.2,0)),(683.7,(.4,2.0,0)),(684.6,(3.3,2.0,0)),(685.8,(4.1,2.05,0))]),44)
    def over(s,t,g,r):
        if t>684.85:g.bubble('is it plugged in?',1655,300,60,back(pr(t,684.85,.2)),(-90,170),maxw=330)
cue(684.1,'spring',-3)
# =====================================================================  20 CALM AS HELL
@scene(685.6,689.9)
class CalmAsHell:
    """the world burns exactly to the letter. 'Negative.' and even the fire stops."""
    def world(s,t,r):
        tf=t if t<688.80 else 688.80;u=tf-685.6;z=ss(pr(t,688.80,.10));M=I4;r.skyc(mixc('#ff2a1a','#2412a0',z),mixc('#ffb41f','#6a5cff',z));r.light(sun=(.5,.6,.65),sunc=(1.15,.95,.8) if z<.5 else (1.05,1.05,1.12),shade=(.55,.28,.42) if z<.5 else (.44,.42,.92),rim=.8 if z<.5 else .35,rimc=(1,.62,.1) if z<.5 else (.15,.75,1),center=(0,1,0),radius=9);r.fog(mixc('#ff8a1f','#6a5cff',z),160,.7)
        P_box(r,T(0,-.10,0),200,.1,120,mixc('#ff6a12','#4330c0',z),id=250,flags=MATTEI);P_box(r,T(0,-.045,0),200,.1,9,mixc('#8a1f38','#5650a8',z),id=249,flags=MATTEI)
        for i in range(30):x=-60+((i*4-u*30)%120);P_box(r,T(x,.01,0),2,.02,.2,'#ffd66b',flags=NOSHADOW,id=248)
        SH=[(-1.0,0),(1.0,0),(1.16,.55),(1.02,1.15),(.70,1.55),(.86,2.15),(.42,1.85),(.22,2.35),(.30,3.1),(-.16,2.55),(-.34,1.95),(-.62,2.3),(-.72,1.6),(-1.08,1.2),(-1.18,.55)]
        def flame(b):
            g_=[np.array(p,float) for p in SH];n=len(g_);P=[]
            for i in range(n):
                a,b0,c,d=g_[i-1],g_[i],g_[(i+1)%n],g_[(i+2)%n]
                for v in(0,.34,.67):P.append(tuple(.5*((2*b0)+(-a+c)*v+(2*a-5*b0+4*c-d)*v*v+(-a+3*b0-3*c+d)*v**3)) if i>0 else tuple(b0+(c-b0)*v))
            b.extrude(P,.05,None,'A',MATTE)
        m=mesh('a4_flm3',flame);cols=[('#ff2f12','#ff6a12','#ffb01f'),('#ff5a12','#ff9a1a','#ffe04a')]
        for lay,(zz,sc,n) in enumerate(((-12.5,2.3,13),(-8.6,1.25,17))):
            for i in range(n):
                sp=3.9 if lay==0 else 2.5;x=-26+((i*sp+lay*1.3-u*(9+lay*5))%(n*sp));w=6+rnd(i,lay)*4;h=.85+.22*math.sin(tf*w+i*2)+.12*math.sin(tf*w*1.7+i);sk=np.eye(4);sk[0,1]=.16*math.sin(tf*5.3+i*1.7)-.16;B=T(x,-.15,zz+rnd(i,lay)*1.0)@RY(.55)@sk
                for k_,(f,dz) in enumerate(((1,0),(.70,.10),(.40,.20))):hh=h*f*(1+.10*k_*math.sin(tf*9+i));r.draw(m,B@T(0,0,dz)@S(sc*f,sc*hh,1),mixc(cols[lay][k_],[('#3a2ad8','#2f7bff','#6fd8ff'),('#2f5bff','#4fb8ff','#d5f6ff')][lay][k_],z),flags=NOSHADOW|MATTEI,id=200+k_*3+lay)
        for i in range(30):
            q=(u*(.4+rnd(i)*.5)+rnd(i,1))%1;P_sphere(r,T(10-q*22,.3+q*5*rnd(i,2),-6+rnd(i,3)*4),.05*(1-q)+.01,mixc(YEL,'#ffffff',z),flags=UNLIT|NOSHADOW|NOINKI)
        carh(r,M,dist=u*30);sip=eio(pr(t,686.15,.5))*(1-eio(pr(t,687.3,.4)));helmet(r,T(.02,1.01,0)@RY(-.42*ss(pr(t,688.2,.4)))@RZ(.10*sip),scale=1.02)
        h=(lerp(.46,.34,sip),lerp(1.09,1.04,sip),lerp(-.50,-.22,sip));cockarm(r,M,h,-1);tea(r,T(h[0]+.06,h[1]+.045,h[2]-.01),t if t<688.8 else 688.8)
        r.cam(spline(t,[(685.4,(5.4,.9,5.2)),(686.8,(2.9,1.45,2.7)),(688.2,(1.85,1.5,1.65)),(690.1,(1.42,1.45,1.25))]),spline(t,[(685.4,(-.4,1.3,0)),(686.8,(.0,1.2,0)),(688.2,(.03,1.12,.05)),(690.1,(.03,1.10,.05))]),40)
    def over(s,t,g,r):
        if t>688.82:g.bubble('Negative.',1450,250,92,back(pr(t,688.82,.2)),(-330,130),maxw=700)
cue(685.65,'fire',-4);cue(686.8,'slurp',-1)
# =====================================================================  21 I AM THE TEAM PRINCIPAL
@scene(689.9,691.65)
class TeamPrincipal:
    def __init__(s):s.np=tex('a4_np',1024,192,lambda g:(g.rect(14,14,996,164,None,1,20,7,'#7a4a00'),g.text('TEAM PRINCIPAL',512,136,108,'#3a2200',al='c',maxw=930)),'#ffd25a')
    def world(s,t,r):
        env(r,4,center=(0,1,0),radius=6,sun=(.55,.7,.55),gr=False);r.skyc('#2b18b8','#7a5cff');P_box(r,T(0,-.05,0),90,.1,60,'#5650a8',id=250,flags=MATTEI)
        for i in range(7):P_light(r,T(-9,0,-9+i*3.2)@RY(0),h=5.2+(i%2)*1.2,col='#dff6ff')
        carh(r,I4);helmet(r,T(.02,1.01,0)@RY(-.0),scale=1.02)
        k=eo(pr(t,690.2,.22));hit=t-690.42;j=.05*math.exp(-hit*9)*math.sin(hit*50) if hit>0 else 0;N=T(1.16,lerp(1.62,.975,ei(pr(t,690.24,.18))),0)@RZ(-.12+j)@RY(math.pi/2)
        if t>690.1:
            P_rbox(r,N@T(0,.0,-.03),1.02,.21,.05,'#7a4a1a',.015);P_screen(r,N@T(0,.0,.0),.97,.17,s.np,frame='#b8801a',depth=.012)
            rt=eo(pr(t,690.62,.25))
            for sg in(1,):cockarm(r,I4,(lerp(1.10,.45,rt),lerp(lerp(1.78,1.13,ei(pr(t,690.24,.18))),.80,rt),lerp(.34,.34,rt)),sg)
        for i in range(4):  # the pit wall faints, far behind
            f=ei(pr(t,690.9+i*.09,.3));fig(r,T(-7.4,0,-3.6+i*2.4)@RZ(math.pi/2*f*.96),mood='shock' if f<.3 else 'dead',**dict(ENG,headset=YEL))
        r.cam(spline(t,[(689.7,(3.1,1.40,1.1)),(690.6,(2.8,1.42,.35)),(691.8,(2.65,1.42,.12))]),(.1,.93,0),38)
    def over(s,t,g,r):
        for w,t0,x,y,z in(('I AM',690.02,400,205,120),('THE',690.24,360,345,120)):
            if t>t0 and t<690.5:g.slab(w,x,y,z,'#ffffff',stampk(t,t0),-3)
cue(690.42,'clink',2)
# =====================================================================  22 BOX ME FOR SOFTS
def garage(r,p=4,w=13.):
    """bright pit garage: floor, back wall, side walls, light bars. open to +z"""
    P_box(r,T(0,-.05,0),80,.1,60,'#6a5cc8',id=250,flags=MATTEI);P_box(r,T(0,-.03,-2.6),w,.1,7.2,'#f2f0ff',id=249,flags=MATTEI);P_box(r,T(0,2.5,-6.2),w,5,.2,RED,id=251,flags=MATTEI);P_box(r,T(0,1.0,-6.06),w,.28,.05,'#ffffff')
    for sg in(-1,1):P_box(r,T(sg*(w/2+.15),2.5,-2.7),.3,5,7,'#c4161d',id=252);P_box(r,T(sg*(w/2+8.3),3.0,-2.7),16,6,6.8,'#4a35b0')
    P_box(r,T(0,5.3,.7),w+34,.9,.5,'#24188a');
    for i in range(5):r.draw(mesh('a4_lbar',lambda b:b.box(1.7,.10,.24,None,'A',EMIS)),T((i-2)*w/5.2,4.7,-1.4),'#f4fbff')
@scene(691.65,693.6)
class Softs:
    """the crew go from asleep to panic in one frame"""
    def world(s,t,r):
        env(r,3.9,center=(0,1,-1),radius=8,sun=(-.4,.75,.7),gr=False);garage(r);w=pr(t,691.95,.1);u=t-691.95
        P_screen(r,T(-3.7,3.0,-6.0),3.0,1.5,sign('ZZZ' if t<691.95 else 'BOX!',('#ffffff' if t<691.95 else INK),('#4a35b0' if t<691.95 else YEL),512,256),glow=True)
        for i in range(5):
            x=[-4.6,-2.6,2.5,4.5,-.2][i];z=[-2.2,-3.8,-3.9,-2.0,-4.6][i]
            if w<=0:kw=dict(**sit(.50),hands=((.2,.62,-.2),(.2,.62,.2)),hr=(0,-.5,.2*math.sin(i)));M=T(x,0,z)@RY(-math.pi/2+.2*(i-2));P_rbox(r,T(x,.24,z),.66,.48,.66,'#4a35b0',.05)
            else:
                P_rbox(r,T(x,.24,z),.66,.48,.66,'#4a35b0',.05);hop=max(0,.8*math.sin(min(1,u/.34)*math.pi)) if u<.34 else 0;dx=0 if u<.34 else (u-.34)*(3.6 if x<0 else -3.6)*(1 if i<4 else 0);_,wk=walk(u*1.6+i,3.4,.8);M=T(x*(1)+(-dx if i in(1,2) else dx)*.42,hop+.0,z+.85+.25*min(1,u*3))@RY((0 if (x<0)==(i in(0,3,4)) else math.pi) if u>.34 else -math.pi/2);kw=dict(feet=wk['feet'],hands=((.3,1.7+.12*math.sin(t*25+i),-.34),(.3,1.7-.12*math.sin(t*25+i),.34)))
            fig(r,M,head=CH,**CREW,**kw)
        # the reds
        k=pr(t,692.28,.32);y=lerp(5.4,1.36,bounce(pr(t,692.28,.5)));W=T(.35,y,1.25)@RY(.16+.06*math.sin(t*2))
        if t>692.2:
            wheel(r,W@RZ(-(t-692.2)*.5)@S(3.15),True,'soft','#30303a')
            for i in range(10):
                q=pr(t,692.42,.55);a=i*.63
                if 0<q<1:P_smoke(r,(.35+math.cos(a)*(1.0+q*2.2),.15+q*.3,1.25+math.sin(a)*(.6+q*1.4)),.42*(1-q)+.02,'#fff1e6',i)
        r.cam(spline(t,[(691.4,(-2.4,1.5,2.6)),(692.3,(-.7,1.35,6.4)),(693.8,(.2,1.2,5.9))]),spline(t,[(691.4,(-2.6,1.4,-3)),(692.3,(0,1.7,-1)),(693.8,(.25,1.55,0))]),44)
    def over(s,t,g,r):
        if t>692.56:g.slab('SOFTS',1560,300,150,'#ff4a3a',stampk(t,692.58),-6)
cue(692.5,'thud',-1)
# =====================================================================  23 WIDEN THE CAR
trans(693.6,'slide',.28,dir='r')
@scene(693.6,698.15)
class Widen:
    """'tell Lewis to widen the car behind me'. done."""
    def wd(s,t):
        k=1+.9*elastic(pr(t,694.86,.55))+1.15*elastic(pr(t,695.86,.55))+1.05*elastic(pr(t,696.14,.6));return k
    def world(s,t,r):
        u=t-693.6;q=1600+u*17;M=TK.M(q);env(r,3.9,center=xf(M,(-6,0,0)),radius=15,sun=rel(M,(.55,.72,.42)));road(r,q,4,300,260);lights(r,1480,10,30,lane=17)
        for i in range(7):P_stand(r,TK.M(1500+i*38,-29),t=t,seed=i,roof=['#22d8ff','#ff4fd0'][i%2])
        hotel(r,1470,t,2)
        for i in range(3):P_board(r,TK.M(1600+i*70,8.6)@RY(math.pi/2)@T(0,1.4,0),2.6,1.0,sign('PIT  >',INK,YEL,512,192))
        px=lerp(1.6,8.0,ss(pr(t,696.7,1.5)))+0;car(r,M@T(0+max(0,t-696.1)*7,0,lerp(1.6,6.0,ss(pr(t,696.0,1.1)))),'FER',16,driver='PAT',dist=q,tyre='hard')
        k=s.wd(t);H=M@T(-9.0,0,.2);A,B,C=TEAMS['FER'];r.draw(mesh('carbody'),H@T(0,.03,0)@S(1,1,k),A,B,C,id=77);t44=r
        for (x,z,re) in((1.8,.80,0),(1.8,-.80,0),(-1.8,.76,1),(-1.8,-.76,1)):wheel(r,H@T(x,.43,z*k+(.0))@RZ(-q/.43),bool(re),'hard')
        helmet(r,H@T(.02,1.01,0),**HELM['HAM'],scale=1.06)
        # accordion bellows on both flanks
        def bel(b):
            n=9
            for i in range(n):
                z0=i/n;z1=(i+.5)/n;z2=(i+1)/n
                for (a,b_,c1) in((z0,z1,'A'),(z1,z2,'B')):
                    h0,h1=(1.0,.74) if c1=='A' else (.74,1.0);b.loft([[(-.5*h0,0,a),(.5*h0,0,a),(.5*h0,h0,a),(-.5*h0,h0,a)],[(-.5*h1,0,b_),(.5*h1,0,b_),(.5*h1,h1,b_),(-.5*h1,h1,b_)]],c1,0,None,(1,1))
        if k>1.15:
            for sg in(-1,1):L_=(k-1)*.86;r.draw(mesh('a4_bel',bel),H@T(-.15,.16,sg*.46)@S(1.9,.62,sg*L_),'#e0202a','#fff4df',flags=TWOSIDE)
        for i,(tm,n,d,x,z) in enumerate((('MER',63,'BEA',-17.5,-3.2),('MCL',4,'LEC',-18.2,.4),('WIL',14,'BEA',-17.2,3.9),('HAA',87,'BEA',-25,-1.8),('AST',18,'LEC',-25.5,2.6))):
            zz=z+(0 if t<695 else .5*math.sin(t*5+i));car(r,M@T(x+(.5*math.sin(t*6+i) if t>695 else 0),0,zz),tm,n,driver=d,dist=q,tyre='hard')
        r.cam(xf(M,spline(t,[(693.4,(3.6,1.1,-3.6)),(694.7,(-1.2,1.3,-2.4)),(695.8,(1.2,1.9,.0)),(697.0,(2.4,2.5,.6)),(698.3,(3.6,2.4,-.6))])),xf(M,spline(t,[(693.4,(-3.5,1.0,1.2)),(694.7,(-9,.9,.2)),(695.8,(-9.5,.9,.2)),(697.0,(-9,1.2,.6)),(698.3,(-8,1.3,1.6))])),48)
    def over(s,t,g,r):
        if t>694.9:
            p=r.project(xf(TK.M(1600+(t-693.6)*17),(-9,1.6,0)));k=s.wd(t);w=min(820,150+130*k);y=max(230,min(330,p[1]-190));x=960
            for sg in(-1,1):
                a=arrow2(x+sg*190,y,x+sg*(190+w*.75),y,0,54)
                for st in a:g.stroke(st,INK,34,smooth=False);g.stroke(st,YEL,18,smooth=False)
            g.slab('WIDER' if t>695.86 else 'WIDE',x,y,100,'#ffffff',back(pr(t,695.86 if t>695.86 else 694.9,.2)),0)
        for i,(t0,w,cx_,cz_) in enumerate(((695.35,'HEY!',-17.5,-3.2),(696.5,'BEEP',-17.2,3.9),(697.1,'OI!',-17.5,-3.2))):
            if t0<t<t0+.8:
                p=r.project(xf(TK.M(1600+(t-693.6)*17),(cx_,1.25,cz_)));sd=1 if p[0]>960 else -1;x=max(190,min(1730,p[0]+sd*(330+40*s.wd(t))));y=max(390,p[1]-95);g.bubble(w,x,y,60,back(pr(t,t0,.15))*(1-ei(pr(t,t0+.65,.15))),((p[0]-x)*.80,max(20,(p[1]-y)*.35)))
cue(694.86,'balloon',0);cue(695.9,'balloon',2)
# =====================================================================  24 HE TAKES THE LEAD (SORT OF)
@scene(698.15,701.97)
class TakesLead:
    """pit lane next to the queue: for four seconds his nose is in front"""
    def world(s,t,r):
        u=t-698.15;q=5040+u*13;M=TK.M(q);env(r,4,center=xf(M,(0,0,3)),radius=17,sun=rel(M,(.3,.75,.6)));road(r,q,4,320,220,wall=False);lights(r,4980,9,30,lane=-18*0-15)
        X=lambda x,y,z:TK.M(5100)@T(x,y,z)
        P_box(r,X(-20,.02,13.0),260,.1,7.6,'#6f68c8',flags=MATTEI,id=249);P_box(r,X(-20,.55,8.7),260,1.1,.35,'#ffffff');[P_box(r,X(-120+i*8,.55,8.7),4,1.12,.37,'#12b8d8') for i in range(28)]
        P_box(r,X(-20,.08,10.0),260,.02,.18,YEL,flags=NOSHADOW|NOINKI,id=249);P_box(r,X(-20,.08,16.2),260,.02,.18,'#ffffff',flags=NOSHADOW|NOINKI,id=249)
        for i in range(12):
            c=[RED,'#24308a','#dfe5ea','#ff7a1a','#0f6b5c','#2347d8'][i%6];P_box(r,X(-104+i*15,3.0,20.5),14.6,6,6,c);P_box(r,X(-104+i*15,1.7,17.45),11,3.4,.1,'#ffe3a0',flags=UNLIT);P_box(r,X(-104+i*15,4.6,17.4),14.6,.5,.3,'#ffffff')
            fig(r,X(-108+i*15,.07,16.9)@RY(math.pi/2),'race',c,'#fff4df',head=dict(shell=c,visor='#20202a'),hands=((.3,1.5+.12*math.sin(t*9+i),-.3),(.3,1.5,.3)))
        P_x=lerp(-15.5,1.8,ss(pr(t,698.0,3.5)))
        car(r,M@T(P_x,.06,12.4),'FER',16,driver='PAT',dist=q+P_x,tyre='hard')
        safety_car(r,M@T(13.5,0,-.4),dist=q,t=t)
        for i,(tm,n,d,x,z) in enumerate((('RBR',3,'VER',.0,1.0),('MER',12,'ANT',-9,-.6))):car(r,M@T(x,0,z+.25*math.sin(t*3+i)),tm,n,driver=d,dist=q,tyre='hard')
        H=M@T(-19,0,0);car(r,H@T(0,0,0),'FER',44,driver='HAM',dist=q,tyre='hard')
        for i,(tm,n,d) in enumerate((('HAA',87,'BEA'),('AST',18,'LEC'),('ALP',10,'HAM'))):car(r,M@T(P_x-8.4-i*7.8+.25*math.sin(t*2+i),.06,12.4+.10*math.sin(t*3+i)),tm,n,driver=d,dist=q+P_x,tyre='hard')  # the queue he is leading
        c=spline(t,[(697.9,(5.2,1.0,14.8)),(699.6,(6.4,1.3,14.6)),(701.0,(8.0,2.2,11.2)),(702.2,(8.6,2.4,10.4))]);g_=spline(t,[(697.9,(-2,1.0,11.6)),(699.6,(-2,1.0,10.4)),(701.0,(-2,.8,8.4)),(702.2,(-2,.8,8.0))]);r.cam(xf(M,(P_x+c[0],c[1],c[2])),xf(M,(P_x+g_[0],g_[1],g_[2])),48)
        s.pp=r.project(xf(M,(P_x-.3,2.0,12.4)))
    def over(s,t,g,r):
        tower(g,t,698.3,702.3,1540,140,54,hi='PAT')
        if t>699.5:
            k=back(pr(t,699.56,.24));f=back(pr(t,700.62,.24))
            with g.at(840,210,k,-3):g.rect(-480,-92,960,184,YEL,1,14,8,sh=12);g.text('TAKES THE LEAD',-28,40,106,INK,al='c',maxw=850);g.text('*',442,32,120,RED,al='c')
            if f>0:
                with g.at(930,350,f,-3):g.rect(-335,-38,670,76,CREAM,1,10,6,sh=8);g.text('*of the pit lane queue',0,18,50,RED,'bar9','c')
cue(700.62,'stamp',-2)

# =====================================================================  25 THE STOP
CN=[(1.8,1),(1.8,-1),(-1.8,1),(-1.8,-1)]
def pitset(r):
    """our pit box: garage at -z, pit wall at +z"""
    P_box(r,T(0,-.05,0),160,.1,80,'#6f66cc',id=250,flags=MATTEI);P_box(r,T(0,.0,0),8.4,.02,4.6,'#857de0',id=249,flags=MATTEI)
    for z in(-2.3,2.3):P_box(r,T(0,.012,z),8.4,.02,.14,YEL,flags=NOSHADOW|NOINKI|MATTEI,id=249)
    for x in(-4.2,4.2):P_box(r,T(x,.012,0),.14,.02,4.7,YEL,flags=NOSHADOW|NOINKI|MATTEI,id=249)
    for i in range(-3,4):
        c=RED if abs(i)<1 else ['#24308a','#0fa596','#ff7a1a'][i%3];P_box(r,T(i*12,3.2,-8.6),11.7,6.4,5,c);P_box(r,T(i*12,1.75,-6.04),8.6,3.5,.1,'#fff0c0' if i==0 else '#ffcf7a',flags=UNLIT);P_box(r,T(i*12,4.7,-6.0),11.7,.7,.3,'#ffffff')
        P_box(r,T(i*12,.55,8.6),11.9,1.1,.4,['#ffffff','#12b8d8'][i%2])
    for i in range(6):P_light(r,T(-25+i*10,0,10.5)@RY(math.pi/2),h=8,col='#e6fbff')
    P_box(r,T(0,3.75,-5.95),4.6,.9,.1,INK);P_screen(r,T(0,3.75,-5.88),4.4,.75,sign('16','#ffffff',RED,512,96),frame=INK,depth=.02)
def crew(r,t,a,sweat=0.,sag=0.):
    """a = 0 waiting, 1 = working (perfect sync). sag = the big exhale"""
    P=[];kn=lambda:dict(hip=(0,.44,0),feet=((.24,0,-.14),(-.34,0,.15)));tr=.012*math.sin(t*38)*sweat
    for k,(x,sd) in enumerate(CN):
        f=RY(math.pi/2 if sd>0 else -math.pi/2);z=sd*1.92;P_=T(x+tr,0,z);g_=xf(P_@f,(.55,.50,0))
        fig(r,P_@f,head=CH,**CREW,**kn(),hands=((lerp(.38,.55,a),.50-.12*sag,-.07),(lerp(.38,.55,a),.50-.12*sag,.07)),lean=(.12+.25*sag,0,0),hr=(0,-.35*sag,0));P.append(T(x,1.35,z))
        P_cyl(r,T(x,.47,sd*1.42)@RX(-sd*math.pi/2),.055,.36,YEL);P_cyl(r,T(x,.47,sd*1.36)@RX(sd*math.pi/2),.03,.16,'#d5dbe6');r.tube([(x,.45,sd*1.74),(x+.2,.12,sd*2.3),(x+.6,.04,sd*2.6)],.022,'#24222b')
        # tyre man brings the red one, the other takes the white one away
        sx=1 if x>0 else -1;W0=(x+sx*1.25,.86,sd*2.15);W1=(x,.43,sd*.985);wk=eio(pr(a,.35,.4));new=tuple(lerp(p,q,wk) for p,q in zip(W0,W1));B=T(x+sx*lerp(1.95,1.05,wk),0,sd*lerp(2.15,1.45,wk))
        h=RY(math.pi if sx>0 else 0)@RY(0);dirn=math.atan2(-(new[2]-B[2,3]),new[0]-B[0,3]);BM=B@RY(dirn);inv=np.linalg.inv(BM);cN=xf(inv,new)
        if s_off(a):pass
        fig(r,BM,head=CH,**CREW,hip=(0,lerp(.70,.52,wk),0),feet=((.2,0,-.18),(-.22,0,.18)),hands=((cN[0]-.06,cN[1],-.34),(cN[0]-.06,cN[1],.34)),lean=(.15+.25*wk+.2*sag,0,0),hr=(0,-.3*sag,0));P.append(T(*B[:3,3])@T(0,1.75,0))
        wheel(r,T(*new),x<0,'soft');ol=eio(pr(a,.12,.3));o=(x-sx*lerp(0,1.15,ol),lerp(.43,.80,ol),sd*lerp(.98,2.05,ol))
        if ol>0:wheel(r,T(*o)@RY(.5*sx*sd*ol),x<0,'hard')
        X=T(x-sx*1.32,0,sd*2.5);oi=xf(np.linalg.inv(X@RY(math.atan2(-(o[2]-X[2,3]),o[0]-X[0,3]))),o);fig(r,X@RY(math.atan2(-(o[2]-X[2,3]),o[0]-X[0,3])),head=CH,**CREW,hands=((min(.5,oi[0]-.08),oi[1],-.33),(min(.5,oi[0]-.08),oi[1],.33)),lean=(.1+.3*sag,0,0),hr=(0,-.3*sag,0));P.append(X@T(0,1.95,0))
    for sg in(1,-1):  # jacks
        J=T(sg*3.95,0,0)@RY(math.pi if sg>0 else 0);fig(r,J@T(-.35,0,0),head=CH,**CREW,hands=((.55,lerp(1.15,.82,a),-.10),(.55,lerp(1.15,.82,a),.10)),lean=(.2*a+.25*sag,0,0),hr=(0,-.3*sag,0));r.tube([xf(J,(.22,lerp(1.15,.82,a),0)),xf(J,(.72,.14,0))],.035,YEL);P_box(r,J@T(.90,.10,0),.55,.10,.34,YEL);P.append(J@T(-.35,1.95,0))
    return P
def s_off(a):return False
class StopWorld:
    side=0;puff=True
    """one set, several cameras. ac(t) = action, dep(t) = departure distance"""
    def ac(s,t):return keys(t,[(703.35,0),(703.62,.62),(710.9,.70),(711.5,1.0)],lambda x:x)
    def stop(s,t,r):
        env(r,3.95,center=(0,0,0),radius=9,sun=(.35,.8,.5),gr=False,fogd=300);r.light(sun=(.35,.8,.5),sunc=(1.10,1.08,1.1),shade=(.64,.46,.84),rim=.35,rimc=(.2,.8,1),center=(0,0,0),radius=9);pitset(r);a=s.ac(t);arr=-34*(1-eo(pr(t,701.8,1.6)));dep=10*max(0,t-712.85)**2;x=arr+dep;lf=.10*(pr(a,.02,.1)-pr(a,.96,.04));sag=ss(pr(t,711.75,.35))*(1-ss(pr(t,713.2,.3)));sw=pr(t,703.6,.2)*(1-pr(t,711.5,.2))
        new=a>=.98;car(r,T(x,lf,0),'FER',16,driver='PAT',dist=x,tyre='soft' if new else 'hard',wheels=(1,1,1,1) if a<.12 or new else (0,0,0,0),brake=float(-6<arr<-.05))
        if new:
            bk=lerp(0,1.0,ss(pr(t,711.75,.5)))
            s.P=[]
            for k,(cx,sd) in enumerate(CN):
                if s.side and sd!=s.side:continue
                for j,(dx,z) in enumerate(((0,2.05+bk*.35),(1.3*(1 if cx>0 else -1),2.2+bk*.2),(-1.32*(1 if cx>0 else -1),2.5+bk*.1))):
                    y=-.05*sag;ex=ss(pr(t,711.75+.03*j,.4))*(1-ss(pr(t,712.6,.4)));M=T(cx+dx,0,sd*z)@RY(math.pi/2*sd);wave=pr(t,712.95,.3)
                    fig(r,M,head=CH,**CREW,hip=(0,.74-.16*ex,0),lean=(.55*ex-.1*wave,0,0),hr=(0,-.45*ex+.15*wave,0),hands=((lerp(.2,.12,ex),lerp(.80,.42,ex),-.26),(lerp(.2,.12,ex),lerp(.80,.42,ex)+.95*wave*(j==0),.26)))
                    if ex>.1 and s.puff:
                        for q in range(3):
                            v=(t-711.9-q*.12)/.9
                            if 0<v<1:P_smoke(r,xf(M,(.45+v*.8,1.25-.35*ex+v*.35,(q-1)*.1)),(.10+.26*v)*(1-v)*1.7,'#ffffff',q)
                    if j==2:wheel(r,T(cx+dx-.7*(1 if cx>0 else -1),.43,sd*(z+.25)),cx<0,'hard')
            for sg in(1,-1):fig(r,T(sg*4.3,0,(1.9*ss(pr(t,711.6,.6)) if sg>0 else 0))@RY(math.pi if sg>0 else 0),head=CH,**CREW,hip=(0,.74-.16*sag,0),lean=(.5*sag,0,0),hr=(0,-.4*sag,0))
        else:s.P=crew(r,t,a,sw)
        return x
trans(701.97,'whip',.26)
def tvman(r,O,t,go):
    """live TV cameraman with the camera on his right shoulder"""
    _,wk=walk(t-710.25,3.0,.7);fig(r,O,'team','#24308a',YEL,legs='#3a3a4a',hair='puff',hairc='#5a3420',mood='smug',headset='#24222b',feet=wk['feet'] if go else ((.10,0,-.15),(-.14,0,.15)),hands=((.46,1.40,.02),(.30,1.42,.30)),hr=(.05,0,.10),lean=(.06,0,0))
    K=O@T(.12,1.66,.31);P_rbox(r,K,.62,.30,.24,'#3a3848',.03);P_cyl(r,K@T(.30,0,0)@RZ(-math.pi/2),.10,.20,'#24222b');P_cyl(r,K@T(.48,0,0)@RZ(-math.pi/2),.13,.05,'#12c6b4');P_box(r,K@T(-.05,.20,0),.30,.07,.10,'#24222b');r.draw(mesh('a4_tl',lambda b:b.sphere(.045,None,'A',EMIS,10,8)),K@T(.20,.22,0),'#ff2a1a' if int(t*4)%2 else '#7a1010');P_screen(r,K@T(-.325,.0,0)@RY(-math.pi/2),.23,.25,sign('LIVE','#ffffff',RED,256,256),frame=INK,depth=.01);P_screen(r,K@T(0,.0,.13),.50,.22,sign('LIVE TV','#ffffff',RED,256,112),frame=INK,depth=.01)
@scene(701.97,705.2)
class StopIn(StopWorld):
    def world(s,t,r):
        x=s.stop(t,r);r.cam(spline(t,[(701.7,(8.8,.75,2.6)),(703.3,(7.4,1.0,2.9)),(704.2,(6.2,2.1,4.9)),(705.4,(4.6,2.6,6.2))]),spline(t,[(701.7,(-6,1.0,0)),(703.3,(-.4,.9,0)),(705.4,(0,.9,0))]),46)
    def over(s,t,g,r):
        if t<703.35:g.speed(1000,520,t,34,'#ffffff',.5*(1-pr(t,703.0,.3)),560)
        if t>703.4:
            v=1.9*pr(t,703.44,.62);k=back(pr(t,703.4,.2));z=1+.12*(1-pr(t,704.06,.2)) if t>704.06 else 1
            with g.at(960,190,k*z,-2):g.rect(-250,-105,500,200,INK,1,20,8,CREAM,sh=12);g.text(f'{v:.1f}',-20,58,170,YEL if v<1.9 else GREEN,'mono','c');g.text('s',190,58,100,CREAM,'mono','c')
cue(703.44,'impact_gun',0)
@scene(705.2,711.26)
class Frozen(StopWorld):
    """time has stopped. only the fear moves."""
    def world(s,t,r):
        s.stop(t,r);u=(t-705.2)/6.06
        for i in range(46):  # sweat and sparks hang in the air
            a=rnd(i)*6.28;R=1.6+rnd(i,1)*2.2;P_sphere(r,T(math.cos(a)*R*1.35,.6+rnd(i,2)*1.7+.015*math.sin(t*3+i),math.sin(a)*R)@S(1,1.35,1),.035+.02*rnd(i,3),'#8fe0ff',flags=NOSHADOW)
        for k,(x,sd) in enumerate(CN):
            for j in range(9):d=np.array([rnd(j,k)-.5,rnd(j,k+4)-.1,sd*(.2+rnd(j,k+8))]);q=np.array([x,.45,sd*1.02])+d*(.35+.5*rnd(j,2));r.draw(mesh('a4_spk',lambda b:b.box(1,1,1,None,'A',EMIS|NOINK)),look(q,q+d)@S(.16,.03,.03),YEL,flags=NOSHADOW)
        tv=eo(pr(t,710.3,.45))
        a=spline(t,[(705.0,(.75,8.0,2.9)),(706.6,(1.7,6.4,2.7)),(708.4,(3.6,6.2,3.1)),(710.0,(5.3,6.0,2.5)),(711.4,(6.15,6.6,1.9))]);cam=np.array([math.sin(a[0]+0)*a[1],a[2],math.cos(a[0])*a[1]*.95])
        r.cam(cam,(0,.95,0),48)
        if tv>0:  # a live TV cameraman hurries in from the right, camera on his shoulder
            z_=eo(pr(t,710.25,.6));O=T(lerp(3.8,.12,z_),0,lerp(4.5,3.75,z_))@RY(math.pi/2+lerp(.5,.10,z_));s.op=O;tvman(r,O,t,z_<.97)
        if 0:
            f=r.camf;rt=np.cross(f,(0,1,0));rt/=np.linalg.norm(rt);p=cam+np.array(f)*2.7+rt*lerp(3.6,1.12,tv)+np.array([0,-.38,0]);M=look(p,(0,1.0,0));P_rbox(r,M@T(-.15,.0,0),.62,.34,.28,'#24222b',.03);P_cyl(r,M@T(.16,0,0)@RZ(-math.pi/2),.12,.26,'#3a3848');P_cyl(r,M@T(.42,0,0)@RZ(-math.pi/2),.14,.04,'#12c6b4');P_box(r,M@T(-.2,.22,0),.34,.08,.16,'#24222b');r.draw(mesh('a4_tl',lambda b:b.sphere(.045,None,'A',EMIS,10,8)),M@T(.10,.24,0),'#ff2a1a' if int(t*4)%2 else '#7a1010');P_screen(r,M@T(-.475,.02,0)@RY(-math.pi/2),.25,.16,sign('LIVE','#ffffff',RED,256,160),frame=INK,depth=.01,glow=True)
    def over(s,t,g,r):
        L_=[];NM={1:'DAVE',10:'GIO',12:'PIT GUY 7',13:'LUCA'};fired=t>709.38;used=[(960,130,190,75)]
        if t>710.3 and hasattr(s,'op'):p=r.project(xf(s.op,(0,1.45,.1)));used.append((p[0],p[1],230,190))
        for i,M in enumerate(s.P):
            x,y,z=r.project(M[:3,3])
            if z>.5 and i in NM:L_.append((z,x,y,i))
        D_=[]
        for z,x,y,i in sorted(L_):  # nearest first: they claim their space, the others move up out of the way
            t0=706.95+(i*5%14)*.085
            if t<t0 or not(110<x<1810) or y<60:continue
            sc=max(.62,min(1.0,5.6/z));yy=y-62*sc-26+math.sin(t*3+i)*7;w,h=182*sc,62*sc
            for _ in range(6):
                c=[u_ for u_ in used if abs(u_[0]-x)<u_[2]+w and abs(u_[1]-yy)<u_[3]+h]
                if not c:break
                yy=min(u_[1]-u_[3] for u_ in c)-h-4
            if yy<h or (x<280+w and yy<104+h):continue
            used.append((x,yy,w,h));D_.append((x,yy,sc,i,back(pr(t,t0,.25))))
        for x,yy,sc,i,k in reversed(D_):
            with g.at(x,yy,sc*k,-2+i%4):
                e=130 if not fired else 158;g.poly([(-18,38),(18,38),(0,66)],INK);g.rect(-176,-42,352,84,CREAM,1,6,6,sh=8);g.rect(-176,-42,e,84,RED,1,6,6);g.text('LIVE' if not fired else 'FIRED?',-176+e/2,16,44 if not fired else 38,'#ffffff',al='c');g.text(NM[i],(-176+e+176)/2,17,50,INK,'bar9','c',maxw=352-e-22)
        with g.at(960,130,.62,-2):g.rect(-250,-105,500,200,INK,1,20,8,CREAM,sh=12);g.text('1.9',-20,58,170,GREEN,'mono','c');g.text('s',190,58,100,CREAM,'mono','c')
        if t<706.75:g.slab('(IT FELT LONGER)',960,265,70,'#ffffff',back(pr(t,705.95,.25)),-2)
cue(705.9,'heartbeat',0)
@scene(711.26,714.62)
class Exhale(StopWorld):
    def ac(s,t):return 1.        # the cut lands on the finished job: nobody snaps from crouching to standing on screen
    def world(s,t,r):
        x=s.stop(t,r);v=max(0,t-711.42)
        if v<1.:tvman(r,T(.12-v*2.2,0,3.75+v*2.4)@RY(lerp(math.pi/2+.1,math.pi*1.27,ss(v/.25))),t,v>0)
        k=max(0,t-713.0);r.cam(spline(t,[(711.0,(5.6,1.35,4.9)),(712.3,(5.0,1.25,4.4)),(713.3,(6.2,.95,3.9)),(714.8,(8.8,1.1,3.3))]),spline(t,[(711.0,(0,.95,.2)),(712.3,(.2,1.0,.3)),(713.3,(2.0,.8,0)),(714.0,(11,.7,0)),(714.8,(24,.7,0))]),46)
        if t>712.85:
            for j in range(12):q=((t-712.85)*1.7+j/12)%1;P_smoke(r,(x-2.2-q*3.4,.2+q*.9,(.8 if j%2 else -.8)),(.2+q*.7)*(1-q*.6),'#efe6ff',j)
            sparks(r,t,(x-2.4,.12,0),(-1.4,0,0),14,4,ORANGE)
    def over(s,t,g,r):
        if 711.85<t<713.0:
            with g.at(960,215,back(pr(t,711.85,.25))*(1-ei(pr(t,712.8,.2)))*(1+.05*math.sin(t*6)),-2):g.text('pheeeeew',0,40,170,'#ffffff','bang','c',ink=30,sh=(9,11))
        if t>713.5:
            with g.at(960,200,back(pr(t,713.5,.2)),-3):g.rect(-250,-105,500,200,INK,1,20,8,CREAM,sh=12);g.text('1.9',-20,58,170,GREEN,'mono','c');g.text('s',190,58,100,CREAM,'mono','c')
cue(711.85,'steam',-2);cue(712.95,'engine_pass',-3)
# =====================================================================  26 LAP 56: IT FALLS APART
def mower(r,M,t,rob_=True,sit_=1.,up_=0.):
    """ride-on lawnmower, faces +x, about 2.4 m long"""
    def f(b):
        b.box(1.05,.16,1.16,T(-.05,.27,0),'B',0,.05);b.loft([_ring(.34,.34,.70,.8,1,x,0,3) if x<1.1 else _ring(.30,.38,.62,.8,1,x,0,3) for x in(1.16,1.05,.62,.28)][::-1],'A',GLOSS);b.box(.05,.20,.40,T(1.17,.50,0),'#24222b',0,.01)
        [b.cyl(.055,.03,T(1.19,.60,z)@RZ(-math.pi/2),'#fff3b8',EMIS,10) for z in(-.20,.20)];b.tube([(.36,.60,0),(.20,.92,0)],.03,'#24222b');b.torus(.17,.022,T(.18,.95,0)@RZ(.35),'#24222b',seg=18,rs=6)
        b.box(.46,.10,.46,T(-.50,.60,0),'C',0,.04);b.box(.10,.42,.44,T(-.75,.83,0)@RZ(.15),'C',0,.04);b.box(.62,.20,.86,T(-.62,.44,0),'A',GLOSS,.06);b.tube([(.75,.66,.24),(.75,.92,.27),(.62,1.0,.27)],.03,'#8b8f99');b.box(.62,.5,.84,T(-1.28,.52,0),'C',0,.06)
    r.draw(mesh('a4_mow',f),M,RED,'#fff4df','#24222b')
    for x,z,q in((.78,.44,.20),(.78,-.44,.20),(-.62,.52,.28),(-.62,-.52,.28)):r.draw(mesh('wheelF'),M@T(x,q,z)@RZ(-t*5)@S(q/.43,q/.43,.62),'#ffffff','#30303a','#ffd21a')
    P_board(r,M@T(.72,.52,.358)@RY(0),.42,.26,sign('16',INK,'#d9a86c',128,80))
    if rob_:return rob(r,M@T(-.46,.13+up_,0),'race',**{**sit(.52),'feet':((.50,.24,-.18),(.50,.24,.18)),'hands':((.62,.80,-.15),(.62,.80,.15))})
def _susp2(b):
    for sgn in(-1,1):
        for (x0,y0,x1,y1) in [(1.55,.5,1.72,.55),(1.95,.42,1.86,.5),(1.55,.27,1.72,.32),(1.95,.25,1.86,.32)]:b.tube([(x0,y0,sgn*.17),(x1,y1,sgn*.72)],.022,'#4a4658',seg=6)
        for (x0,y0,x1,y1) in [(-1.35,.5,-1.72,.55),(-2.0,.42,-1.86,.5),(-1.35,.27,-1.72,.32),(-2.0,.25,-1.86,.32)]:b.tube([(x0,y0,sgn*.17),(x1,y1,sgn*.68)],.026,'#4a4658',seg=6)
def cells(r,Bm,p,t,screen=True):
    """the hybrid battery: a rack of eight glowing cells. p = percent"""
    c='#ff3a2a' if p<30 else YEL if p<62 else '#38e07a';n=int(math.ceil(p/100*8-.01))
    P_rbox(r,Bm@T(0,-.33,0),1.46,.08,.62,'#3a3650',.02);P_rbox(r,Bm@T(0,.33,0),1.46,.08,.62,'#3a3650',.02);[P_box(r,Bm@T(x,0,0),.07,.62,.60,'#3a3650') for x in(-.70,.70)]
    for i in range(8):P_rbox(r,Bm@T(.56-i*.16,0,0),.125,.54,.52,c if i<n else '#4a4668',.02,EMIS if i<n else 0)
def chassis(r,C,t,q,p=100.,batt=True,man=True,num=True,turn=0.,hands=None,spinq=None):
    """what is left when all the bodywork is gone: plank, wheels, seat, wheel, battery and one man who has not noticed"""
    part(r,'floor',C);r.draw(mesh('a4_sus2',_susp2),C@T(0,.03,0));P_rbox(r,C@T(.05,.20,0),3.9,.09,.40,'#3a3650',.02);P_rbox(r,C@T(1.75,.40,0),.52,.34,.36,'#3a3650',.03);P_rbox(r,C@T(-1.72,.36,0),.86,.26,.36,'#3a3650',.03);P_rbox(r,C@T(-2.36,.38,0),.42,.30,.34,'#2b2938',.03);r.draw(mesh('lamp',lambda b:b.box(.05,.09,.12,None,'A',EMIS)),C@T(-2.60,.40,0),'#ff2a1a')
    for (x,z,re) in((1.8,.80,0),(1.8,-.80,0),(-1.8,.76,1),(-1.8,-.76,1)):wheel(r,C@T(x,.43,z)@RY(turn*.5 if not re else 0)@RZ(-q/.43),bool(re),'soft')
    P_rbox(r,C@T(-.12,.29,0),.52,.09,.44,'#fff4df',.03);P_rbox(r,C@T(-.40,.62,0)@RZ(.13),.09,.70,.42,'#fff4df',.03);r.tube([xf(C,(.86,.26,0)),xf(C,(.56,.62,0)),xf(C,(.27,.86,0))],.028,'#8b8f99')
    if num:P_board(r,C@T(-.455,.72,0)@RZ(.13)@RY(-math.pi/2),.34,.24,sign('16',INK,'#fff4df',128,92))
    if batt:cells(r,C@T(-1.24,.62,0),p,t)
    W=C@T(.24,.88,0)@RZ(-.22)@RY(-math.pi/2)@RZ(turn);r.draw(mesh('a4_whm',Battery.wheelmesh),W,'#2b2938','#17131c')
    if man:
        gr=[np.linalg.inv(C@T(-.10,0,0)@S(.72))@np.array([*xf(W,(sg*.262,-.01,-.03)),1.]) for sg in(-1,1)];rob(r,C@T(-.10,0,0)@S(.72),'race',hip=(0,.56,0),feet=((.62,.36,-.15),(.62,.36,.15)),knee=((.3,1,-.1),(.3,1,.1)),hands=hands or tuple(tuple(h[:3]) for h in gr),lean=(-.06,0,0),hscale=1.42)
    return W
def _halftub(sg):
    def f(b):
        st=[(1.5,.29,.17,.62,.75,1),(1.0,.36,.16,.70,.72,1),(.72,.42,.15,.74,.74,1),(.3,.46,.15,.72,.8,1),(-.15,.47,.15,.74,.8,1),(-.42,.46,.15,.80,.7,1)];b.loft([[(x_,y_,max(0,z_) if sg>0 else min(0,z_)) for x_,y_,z_ in _ring(w,yb,yt,tp,bt,x)] for x,w,yb,yt,tp,bt in st][::-1],'A',GLOSS)
    return f
HALF=dict(PARTS,tubL=(_halftub(-1),(.4,.45,-.2)),tubR=(_halftub(1),(.4,.45,.2)))   # own table: PARTS itself stays as it was, others loop over it
def part2(r,n,M,X=I4):f,c=HALF[n];r.draw(mesh('a4_p_'+n,f),M@T(0,.03,0)@T(*c)@X@T(-c[0],-c[1],-c[2]),*TEAMS['FER'])
@scene(714.62,719.8)
class FallsApart:
    """one bolt goes ping. then every panel leaves. Robert keeps driving the skeleton."""
    ORD=[('fw',717.48,(3,2.2,-2.6)),('rw',717.62,(-7,4.6,.6)),('podR',717.78,(-3,2.6,5.0)),('podL',717.94,(-3,3.0,-5.0)),('cover',718.08,(-5,5.6,1.4)),('nose',718.28,(5.5,3.4,2.0)),('halo',718.44,(-3.4,6.8,-.9)),('tubL',718.62,(-1.0,2.6,-4.6)),('tubR',718.62,(-1.0,2.6,4.6))]
    def world(s,t,r):
        u=t-714.62;q=2850+u*26;M=TK.M(q);env(r,4,center=xf(M,(0,0,0)),radius=11,sun=rel(M,(.35,.8,-.5)));road(r,q,4,360,160);lights(r,2830,12,30,lane=15)
        for i in range(3):P_stand(r,TK.M(2880+i*46,28)@RY(math.pi),t=t,seed=i,roof='#ff4fd0')
        gapx=9.5+max(0,t-717.6)*5;car(r,TK.M(q+gapx,.3),'MER',12,driver='ANT',dist=q,tyre='hard');sh=.02*math.sin(t*66)*pr(t,716.36,.1);C=M@T(0,abs(sh),0)@RX(sh)
        if t<717.44:car(r,C,'FER',16,driver='PAT',dist=q,tyre='soft')
        else:
            chassis(r,C,t,q,100,batt=t>718.08,num=t>718.08)
            for n,t0,vv in s.ORD:
                k=t-t0
                if k<=0:part2(r,n,C)
                elif k<2.4:part2(r,n,M@T(vv[0]*k,max(-HALF[n][1][1]+.2,vv[1]*k-7.5*k*k),vv[2]*k),RX(k*vv[2]*1.3)@RZ(k*vv[0]*.9))
            for i in range(10):
                k=pr(t,718.60,.5);a=i*.63
                if 0<k<1:P_smoke(r,xf(M,(math.cos(a)*(1.5+k*2.6),.35+k*.7,math.sin(a)*(1.1+k*2.2))),.34*(1-k)+.02,'#efe6ff',i)
            if t>718.1:sparks(r,t,xf(M,(-2.2,.10,0)),rel(M,(-1.1,.1,0)),12,3,ORANGE)
        if 716.36<t<717.6:  # one small screw
            k=t-716.36;S_=xf(C,(1.0+k*1.1,.85+4.6*k-5.2*k*k,-.55-k*1.5));r.draw(mesh('a4_scr',lambda b:(b.cyl(.09,.05,None,'A',GLOSS,6),b.cyl(.04,.22,T(0,-.13,0),'A',GLOSS,8))),T(*S_)@RZ(k*17)@RX(k*11)@S(1.3),'#e6ebf5')
        r.cam(xf(M,spline(t,[(714.4,(6.8,1.2,-3.8)),(716.2,(3.9,1.35,-4.0)),(717.0,(4.4,1.7,-5.0)),(718.4,(4.6,1.5,-6.6)),(719.9,(3.0,1.35,-3.9))])),xf(M,spline(t,[(714.4,(-1,1.0,0)),(716.2,(.4,1.25,0)),(717.0,(.3,1.4,0)),(718.4,(-.3,1.35,0)),(719.9,(-.2,1.0,0))])),44);s.hp=r.project(xf(M,(0,1.35,0)))
    def over(s,t,g,r):
        tower(g,t,714.9,717.0,1540,140,56,hi='PAT',soft=('PAT',))
        x,y,_=s.hp
        if t<716.3:g.slab('LAP 56',620,200,170,YEL,back(pr(t,714.9,.25))*(1-ei(pr(t,716.16,.14))),-4)
        for w,a,b in(('all good.',715.62,716.34),('still good.',719.0,719.9)):
            if a<t<b:g.bubble(w,x+300,max(170,y-150),60,back(pr(t,a,.2))*(1-ei(pr(t,b-.1,.1))),(-190,80))
        if 716.36<t<717.3:g.slab('ping',760,250,140,'#ffffff',back(pr(t,716.36,.15)),8,f='bang')
cue(716.38,'clink',0);cue(717.5,'clank',-1);cue(718.62,'creak' if 0 else 'spring',0)
# =====================================================================  27 ZERO PERCENT
@scene(719.8,724.45)
class Battery:
    """the bare chassis: he drives on, the battery behind his seat goes out cell by cell"""
    A2,A3=721.14,723.16
    @staticmethod
    def wheelmesh(b):
        b.box(.40,.22,.05,None,'A',0,.02)
        for sg in(-1,1):b.tube([(sg*.17,.10,0),(sg*.245,.09,-.005),(sg*.265,.0,-.005),(sg*.235,-.11,0),(sg*.15,-.11,0)],.026,'B')
        for i,(x,y,c) in enumerate([(-.165,.07,RED),(-.165,.025,'#ffd21a'),(-.165,-.02,'#38b45a'),(.165,.07,'#2f7bff'),(.165,.025,'#ff7a1a'),(.165,-.02,'#ffffff')]):b.cyl(.014,.02,T(x,y,.03)@RX(math.pi/2),c,0,10)
        for x,c in((-.09,RED),(0,'#ffd21a'),(.09,'#12c6b4')):b.cyl(.024,.03,T(x,-.075,.03)@RX(math.pi/2),c,0,12)
    def pct(s,t):return 100*(1-ss(pr(t,720.9,1.52)))
    def scr(s,t):
        def f(g):
            if t<723.62:
                g.fill('#0a0a14')
                if int(t*5)%2:g.rect(126,72,230,110,None,1,14,10,'#ff3a2a');g.rect(360,104,16,46,'#ff3a2a',1,4);g.rect(140,86,16,82,'#ff3a2a')
            else:
                dn=724.22<t<724.4;g.fill(CREAM);g.rect(8,8,496,240,None,1,14,12,'#ff3a2a');g.text('0% POWER',256,88,76,RED,al='c');g.rect(84,122,344,100,'#ff7a1a' if dn else INK,1,18);g.text('USE BACKUP',256,192,60,'#ffffff','bar9','c')
        return texlive('a4_whl',512,256,f)
    def world(s,t,r):
        dead=t>722.42;sl=max(0,t-722.42);u=t-719.8;q=3010+u*13-1.6*sl*sl;M=TK.M(q);p=s.pct(t);sh=0 if t<s.A2 else 1 if t<s.A3 else 2;env(r,4,center=xf(M,(0,.6,0)),radius=7,sun=rel(M,(.35,.8,-.45)));road(r,q,4,360,120);lights(r,2960,10,30,on=99,lane=15)
        for i in range(4):P_stand(r,TK.M(2960+i*46,27)@RY(math.pi),t=t,seed=i,roof='#ff4fd0')
        car(r,TK.M(q+17+u*1.5+sl*sl*4,.5),'MER',12,driver='ANT',dist=q,tyre='hard');C=M@T(0,.004*math.sin(t*60)*(not dead),0);W=chassis(r,C,t,q,p,turn=.05*math.sin(t*2.1),hands=None,man=sh<2)
        if not dead and sh<2:
            for i in range(3):a=rnd(i,int(t*13))*6.28;(rnd(i,int(t*9))<.5) and bolt(r,xf(C,(-1.24+.6*math.cos(a),.98,.2*math.sin(a))),xf(C,(-1.24+.9*math.cos(a),1.18+.2*rnd(i,int(t*13)+2),.3*math.sin(a))),t,.010,i,'#8dffc0',amp=.05)
        if dead:
            for i in range(9):
                ph=(sl*.8+i/9)%1
                if sl*.8+i/9>=1 or sl>1.2:P_smoke(r,xf(C,(-1.24+(rnd(i)-.5)*.9-ph*.5,1.0+ph*1.3,(rnd(i,2)-.5)*.4)),(.06+.22*ph)*(1-ph*.7),'#6a6488' if i%2 else '#8f88b0',i)
        if sh==0:r.cam(xf(C,spline(t,[(719.6,(3.3,1.25,-2.6)),(721.3,(2.2,1.35,-3.3))])),xf(C,(-.35,.72,0)),42)
        elif sh==1:r.cam(xf(C,spline(t,[(721.0,(-3.0,1.75,-2.7)),(722.4,(-2.75,1.45,-2.15)),(723.3,(-2.9,1.5,-2.3))])),xf(C,(-.95,.78,0)),40)
        else:  # over the shoulder: no nose, no halo, just road under his feet
            P_screen(r,W@T(0,.030,.032),.25,.125,s.scr(t),frame='#0a0a10',glow=t<723.62,depth=.012)
            for i in range(11):r.draw(mesh('a4_led',lambda b:b.sphere(.0095,None,'A',EMIS,8,6)),W@T(-.125+i*.025,.108,.03),'#4a4668')
            for sg in(-1,1):
                tap=ei(pr(t,724.09,.13))*(1-pr(t,724.34,.2)) if sg>0 else 0;h=xf(W,(sg*(.262-.20*tap),-.01+.02*tap,.02+.045*tap));e=xf(C,(-.30,.62,sg*.40));r.tube([e,(np.array(e)+h)/2+np.array([0,-.03,0]),h],[.085,.068,.05],RED);HM=look(h,h+(np.array(h)-e));HM[:3,3]=h;r.draw(mesh('hand'),HM@S(1.05),'#1b1b20')
                r.tube([xf(C,(-.45,.40,sg*.12)),xf(C,(.12,.62,sg*.16)),xf(C,(.36,.36,sg*.13))],[.10,.085,.065],RED);r.draw(mesh('shoe'),C@T(.36,.27,sg*.13)@S(1.05),'#17131c')
            z=ss(pr(t,723.16,.9));r.cam(xf(C,(lerp(-.62,-.40,z),lerp(1.42,1.26,z),.0)),xf(C,(1.6,lerp(.10,.24,z),0)),lerp(60,50,z))
        s.bp=r.project(xf(C,(-1.24,1.05,0)))
    def over(s,t,g,r):
        if 722.42<=t<722.6:g.fill('#0a0a30',.6*(1-pr(t,722.42,.18)))
        if t>722.42:desat(g,.24*pr(t,722.42,.5))
        p=s.pct(t);c=GREEN if p>62 else '#d99a00' if p>30 else RED
        if 720.3<t<s.A3+.0:
            k=back(pr(t,720.36,.25));x=1530 if t<s.A2 else 1500;j=6*math.sin(t*80)*(p<30)*(p>0)
            with g.at(x+j,190,k*(1+.14*(1-pr(t,722.42,.2)) if t>722.42 else k),-3):
                g.rect(-300,-110,600,220,CREAM,1,14,8,sh=12);g.text('HYBRID BATTERY',0,-50,56,INK,'bar9','c');g.rect(-262,-28,360,96,None,1,14,9,INK);g.rect(102,-4,20,48,INK,1,5);p>0 and g.rect(-252,-18,340*p/100,76,c,1,7);g.text(f'{p:.0f}%',208,42,66 if p>=100 else 78,c,al='c',maxw=150)
                if p<=0:g.text('DEAD',-82,46,74,RED,al='c')
cue(720.95,'powerdown',-1)
# =====================================================================  28 BASICALLY A LAWNMOWER
def bike(r,M,t):
    def f(b):
        for x in(-.52,.52):b.torus(.33,.028,T(x,.34,0)@RX(math.pi/2),'#24222b',seg=22,rs=6);[b.box(.62,.010,.010,T(x,.34,0)@RZ(k*math.pi/4),'#c9d0e0') for k in range(4)]
        b.tube([(-.52,.34,0),(-.18,.80,0),(.36,.84,0),(.52,.34,0)],.026,'A');b.tube([(-.18,.80,0),(0,.34,0),(.36,.84,0)],.026,'A');b.tube([(.36,.84,0),(.33,1.05,0)],.022,'#24222b');b.tube([(.33,1.05,-.24),(.33,1.05,.24)],.02,'#24222b');b.box(.26,.06,.15,T(-.20,.88,0),'#24222b',0,.02);b.box(.30,.22,.30,T(.62,.98,0),'#d9a86c',0,.02)
    r.draw(mesh('a4_bike',f),M,TEAL);a=t*7;fig(r,M,'suit','#ff9ac8','#fff4df',legs='#5a3fb0',hair='puff',hairc='#d9d9e6',mood='happy',hip=(-.19,.93,0),lean=(.32,0,0),hands=((.33,1.06,-.22),(.33,1.06,.22)),feet=((.0+.15*math.cos(a),.24+.15*math.sin(a),-.12),(.0-.15*math.cos(a),.24-.15*math.sin(a),.12)),hr=(-.55*(1 if 0 else 1),.0,0))
def snail(r,M,t):
    st=1+.10*math.sin(t*9);r.draw(mesh('a4_sna',lambda b:(b.loft([_ring(w,0,h,.7,1,x,0,2.6) for x,w,h in((-.62,.05,.05),(-.35,.16,.13),(.1,.20,.18),(.42,.17,.20),(.60,.13,.34),(.70,.06,.36))],'A'),[b.tube([(.62,.32,z),(.72,.52,z*1.5)],.02,'A') for z in(-.05,.05)],[b.sphere(.045,T(.73,.55,z*1.5),'#ffffff',0,8,6) for z in(-.05,.05)],[b.sphere(.022,T(.765,.555,z*1.5),INK,0,6,4) for z in(-.05,.05)])),M@S(st,1/st,1),'#ffd98a');r.draw(mesh('a4_snb',lambda b:(b.sphere(.34,T(-.08,.44,0)@S(1,1,.62),'A',GLOSS,16,10),b.torus(.22,.07,T(-.08,.44,.13)@RX(math.pi/2),'B',seg=18,rs=6),b.torus(.22,.07,T(-.08,.44,-.13)@RX(math.pi/2),'B',seg=18,rs=6),b.sphere(.09,T(-.08,.44,.21),'B',0,10,6),b.sphere(.09,T(-.08,.44,-.21),'B',0,10,6))),M@T(.05*(st-1),0,0),'#ff5d8f','#7c4dff')
@scene(724.45,727.66)
class Lawnmower:
    """he keeps the racing line. he is overtaken by a pensioner, then by a snail"""
    def world(s,t,r):
        u=t-724.45;x0=u*1.5;env(r,3.9,center=(x0,0,0),radius=9,sun=(.45,.75,.55),gr=False);P_box(r,T(0,-.05,0),220,.1,14,'#7a72cc',id=250,flags=MATTEI);P_box(r,T(0,-.045,-28),220,.1,42,'#35c25a',id=249,flags=MATTEI);P_box(r,T(0,-.045,28),220,.1,42,'#35c25a',id=249,flags=MATTEI)
        for i in range(-14,24):
            P_box(r,T(i*2,.03,-7.4),2,.1,1.0,['#12b8d8','#ffffff'][i%2],flags=NOSHADOW);P_box(r,T(i*2,.03,7.4),2,.1,1.0,['#12b8d8','#ffffff'][i%2],flags=NOSHADOW)
            if i%2==0:P_box(r,T(i*2,.008,-2.6),2.2,.012,.14,'#ffffff',flags=NOSHADOW|NOINKI,id=250)
        for i in range(6):P_light(r,T(-26+i*11,0,-11)@RY(-math.pi/2),h=9,col='#e6fbff')
        for i in range(3):P_stand(r,T(-24+i*31,0,-17),t=0,seed=i,roof='#ff4fd0')
        for i in range(8):P_palm(r,T(-22+i*7.5,0,-10-rnd(i)*2)@S(.95),'#2fae7a','#a5704a')
        for i in range(3):P_box(r,T(0,.0,0),.01,.01,.01,'#7a72cc')
        P_box(r,T(x0-14,-.0,.0),27,.035,1.3,'#2fb052',flags=NOSHADOW,id=248)  # the stripe he has mown into the tarmac
        j=.03*abs(math.sin(t*31));mower(r,T(x0,.0+j,0)@RZ(.012*math.sin(t*31))@S(1.32),t)
        for i in range(30):
            q=(t*1.9+i/30)%1;a=rnd(i,int(t*1.9+i/30));P_box(r,T(x0-.3-q*2.6*(.4+a),.35+q*2.6*rnd(i,3)-2.4*q*q,.9+q*2.4*rnd(i,2))@RZ(i+t*12)@RX(i*2.+t*9),.16,.025,.05,['#38d060','#6fe07a','#25a04a'][i%3],flags=NOSHADOW)
        for i in range(6):q=(t*1.5+i/6)%1;P_smoke(r,(x0+.86+q*.35,1.36+q*1.0,.36),(.05+.15*q)*(1-q*.5),'#5b5470' if i%2 else '#8a80b0',i)
        for i in range(16):  # BACKUP engaged: the smoke clears and there it is
            k=pr(t,724.40,.75);a=i*.393
            if k<1:P_smoke(r,(x0+math.cos(a)*(.75+k*2.6),.45+(i%3)*.62+k*.9,math.sin(a)*(.65+k*1.8)+.25),(.95 if i%2 else .75)*(1-k)**.8+.01,'#ffffff' if i%3 else '#e2d8ff',i)
        bx=x0+lerp(-6.5,7.5,pr(t,724.7,2.5));bike(r,T(bx,.0,-2.15),t);s.bx=bx
        sx=x0+lerp(-2.6,2.9,ss(pr(t,725.6,1.9)));snail(r,T(sx,.0,2.0)@S(1.25),t)
        r.cam(spline(t,[(724.2,(x0+5.4,1.0,5.2)),(725.8,(x0+4.6,1.15,5.4)),(727.8,(x0+5.4,.8,4.8))]),(x0+.35,1.05,0),42)
    def over(s,t,g,r):
        if 725.78<t<726.72:p=r.project((s.bx-.1,1.95,-2.15));g.bubble('evening',min(1640,p[0]+150),max(170,p[1]-130),60,back(pr(t,725.78,.2))*(1-ei(pr(t,726.6,.12))),(-120,80))
        if t>726.06:g.slab('1 HP',420,250,170,YEL,min(1.35,stampk(t,726.1)),-5)
cue(724.5,'lawnmower',0);cue(725.7,'bell',-6)

# =====================================================================  29 EASY FIX: REWIND TO THE PIT BOX
trans(727.66,'flash',.2,col='#bfe6ff')
@scene(727.66,730.5)
class Rewind(StopWorld):
    """REWIND: every panel flies back on, then the tape runs on back to the pit box. he already fixed it."""
    A2,A3=728.52,728.98
    def world(s,t,r):
        if not hasattr(s,'fa'):s.fa=FallsApart()
        if t<s.A2:s.fa.world(lerp(719.5,717.2,pr(t,727.70,.80)),r);return
        tt=lerp(714.3,712.0,pr(t,s.A2,s.A3-s.A2));s.stop(tt,r);z=ss(pr(t,728.6,1.9));r.cam((lerp(8.2,3.9,z),lerp(1.3,3.3,z),lerp(3.6,3.9,z)),(lerp(2.4,.3,z),lerp(.8,.95,z),0),lerp(48,36,z))
    def over(s,t,g,r):
        if t<s.A3+.12:
            a=g.arr;f=int(t*24);k=1-pr(t,s.A3-.06,.18)
            for i in range(9):y=int(rnd(i,f)*1000);h=int(10+rnd(i,f+1)*50);a[y:y+h]=np.roll(a[y:y+h],int((rnd(i,f+2)-.5)*230*k),1)
            for i in range(50):g.rect(rnd(i,f+3)*1920,rnd(i%6,f+4)*1080+rnd(i,f)*22,20+rnd(i,f+5)*130,4,'#ffffff',.8*k)
            if t<s.A3:
                bl=1+.05*(int(t*6)%2)
                with g.at(960,190,bl*back(pr(t,727.70,.16)),0):
                    for i in range(2):g.poly([(-470+i*-120,-70),(-470+i*-120,70),(-580+i*-120,0)],YEL,ink=13)
                    g.text('REWIND',150,74,215,YEL,'mono','c',ink=26,sh=(9,11),maxw=1050)
        else:
            q=back(pr(t,729.0,.24))
            with g.at(790,232,q,-3):g.rect(-630,-112,1260,224,YEL,1,12,9,sh=14);g.text('HE ALREADY FIXED IT',0,14,104,INK,al='c',maxw=1190);g.text('EARLIER, IN THE PIT BOX',0,82,54,RED,'bar9','c',track=1)
cue(727.72,'static',-5)
def spiky(r,M,k,c):
    """static hair: cones standing on a bare head matrix"""
    for i in range(13):
        a=i*2.4;e=.35+.9*((i*7)%13)/13;d=np.array([math.cos(a)*math.cos(e),math.sin(e),math.sin(a)*math.cos(e)]);p=d*np.array([.13,.15,.13])+np.array([0,.02,0]);P_cone(r,M@look(p,p+d)@RZ(-math.pi/2),.032,.05+.24*k,c)
JUNK=[(1.6,.70,.02,0),(.55,.74,.40,1),(-.35,.80,.62,2),(-1.2,.92,.12,0),(2.2,.55,.05,3),(-.7,.64,.72,1),(.95,.76,-.2,2),(1.2,.62,.33,3),(-1.7,.86,.10,1)]
def junk(r,M,t,t0,every=.17):
    """loose things that the static pulls onto the car"""
    for i,(x,y,z,kd) in enumerate(JUNK):
        k=pr(t,t0+i*every,.38)
        if k<=0:continue
        e=ei(k);a=i*2.3;p=(lerp(x+math.cos(a)*5,x,e),lerp(2.6+rnd(i)*1.5,y,e),lerp(z+3.0+math.sin(a),z,e));Q=M@T(*p)@RY(a+(1-e)*8)@RX((1-e)*7+.12)
        if kd==0:P_board(r,Q@RX(-math.pi/2)@T(0,0,.02),.42,.30,tex('a4_scrap',64,64,lambda g:g.fill('#fffdf5')))
        elif kd==1:P_rbox(r,Q@T(0,.05,0),.30,.07,.13,YEL,.03);P_rbox(r,Q@T(.13,.12,0),.12,.20,.13,YEL,.03)
        elif kd==2:P_cup(r,Q@T(0,.02,0)@S(1.4),PINK,False)
        else:P_cyl(r,Q@T(0,.01,0),.11,.05,'#38b45a')
HAIRC=['#a0522d','#e0b040','#3a2618','#7a3b1e','#1d1a20','#c98a4a']
def zaphair(r,H,k,c,t=0.):
    """hair standing on end: k 0 = flat, 1 = a dandelion"""
    for i in range(24):
        a=i*2.4;e=.12+1.35*((i*7)%24)/24;d=np.array([math.cos(a)*math.cos(e)-.18,math.sin(e),math.sin(a)*math.cos(e)]);d=np.array(d)/np.linalg.norm(d)
        if d[0]>.45 and d[1]<.75:continue
        p=d*np.array([.150,.165,.150])+np.array([-.01,.03,0]);fl=np.array([-.4,-.7,d[2]*1.4]);q=d*(.35+.65*k)+fl*(1-k)*.5;q=q/np.linalg.norm(q);P_cone(r,H@look(p-q*.02,p+q)@RZ(-math.pi/2),.046,.10+.26*k*(.8+.4*rnd(i))+.012*k*math.sin(t*50+i),c)
def sock(r,M,i,k=1.):
    def f(b):
        P=[(0,.42,0),(0,.30,0),(0,.18,0),(.01,.09,0),(.07,.035,0),(.16,.03,0),(.24,.04,0)];R_=[.062,.060,.058,.062,.062,.058,.040]
        b.tube(P[:2],[R_[0]*1.08]*2,'B',seg=10);b.tube(P[1:3],[R_[1]*1.03,R_[2]*1.03],'A',seg=10);b.tube(P[2:],R_[2:],'A',seg=10);b.tube([(0,.27,0),(0,.235,0)],.068,'B',seg=10);b.tube([(0,.205,0),(0,.175,0)],.067,'B',seg=10);b.sphere(.052,T(.225,.04,0),'B',0,10,7)
    r.draw(mesh('a4_sock',f),M@S(.92*k,.92*k,.78*k),[YEL,'#12c6b4','#ff5d8f','#2f7bff'][i%4],[PURPLE,'#ffffff',INK,YEL][i%4])
CLING=[(-1.0,1.03,.0,'s',-.5),(-.10,.67,.62,'s',-.6),(-1.30,.86,.17,'p',.5),(-.25,.67,-.62,'s',.5),(-.52,.65,.70,'p',.3),(.24,.68,.66,'p',.5),(-1.0,.58,.62,'s',-.3),(-.66,1.0,.20,'p',.9)]
def cling(r,M,t,t0,every=.13):
    """static cling: socks and paper fly in and stick to the bodywork, standing up and shivering"""
    for i,(x,y,z,kd,a) in enumerate(CLING):
        k=pr(t,t0+i*every,.34)
        if k<=0:continue
        e=ei(k);s0=(x-2.8+math.cos(i*2.3)*.7,y+1.3+rnd(i)*.7,z+(.9 if z>=0 else -.9));p=tuple(lerp(m,n,e) for m,n in zip(s0,(x,y,z)));w=.10*math.sin(t*38+i*2)*(k>=1)
        if kd=='s':sock(r,M@T(*p)@RY(a+(1-e)*9)@RZ(w+(1-e)*5),i)
        else:P_board(r,M@T(*p)@RY(a+(1-e)*7)@RX((1-e)*6)@RZ(w*.6)@T(0,.15,0),.26,.34,tex('a4_note'+str(i%2),96,128,lambda g:(g.rect(12,14,72,14,[RED,INK][i%2]),[g.rect(12,42+q*16,[72,60,70,40][q],6,'#8b8f99') for q in range(4)]),'#fffdf5'))
def zapset(r,t,k,stare=(.1,1.2,0),P=((-2.1,-2.45),(-.75,-2.75),(.65,-2.6),(-3.6,-1.9),(-3.0,2.5),(-4.6,1.2)),suck=0.):
    """the pit box, frozen in the stop; helmets are off and every hair is standing up"""
    env(r,3.95,center=(0,0,0),radius=9,sun=(.35,.8,.5),gr=False,fogd=300);r.light(sun=(.35,.8,.5),sunc=(1.10,1.08,1.1),shade=(.64,.46,.84),rim=.35,rimc=(.2,.8,1),center=(0,0,0),radius=9);pitset(r)
    P_box(r,T(0,1.75,-5.93),8.7,3.5,.10,'#ff9a4a',flags=MATTEI);[P_box(r,T(x,1.2,-5.8),1.5,2.4,.16,c) for x,c in((-3.2,'#4a35b0'),(-1.5,'#12a594'),(1.5,'#4a35b0'),(3.2,'#12a594'))];[P_box(r,T(x,.5+j*.7,-5.70),1.3,.06,.06,'#ffffff') for x in(-3.2,-1.5,1.5,3.2) for j in range(3)]
    for i,(x,z) in enumerate(P):
        h=math.atan2(-(stare[2]-z),stare[0]-x);j=.02*math.sin(t*44+i)*k;o=fig(r,T(x,0,z)@RY(h),head=None,**dict(CREW,outfit='team' if i%2 else 'race'),hair='bald',hairc=HAIRC[i],skin=[0,3,2,1,4,0][i],mood='worried' if k<.5 else 'shock' if i%3 else 'scream',hands=((.30+.1*k,lerp(.85,1.45,k)+j,-.30-.12*k),(.30+.1*k,lerp(.85,1.45,k)-j,.30+.12*k)),lean=(.30*suck,0,0),hr=(0,.05,0));zaphair(r,o['head'],k,HAIRC[i],t)
@scene(730.5,733.22)
class Balloon(StopWorld):
    """sleeve, balloon, physics"""
    side=-1;puff=False
    def world(s,t,r):
        pw=pr(t,731.2,1.4);zapset(r,t,eo(pr(t,731.05,1.1)));carh(r,I4,tyre='soft');helmet(r,T(.02,1.0,0)@RY(.06*math.sin(t*15)),scale=1.0);ph=t*15;rub=.085*math.sin(ph);k=eo(pr(t,730.45,.35));bx=.03+rub;by=lerp(.95,1.475,k)
        B=T(bx,by,0)@RZ(-rub*2);P_sphere(r,B@S(1.08,1.0,1.02),.27*max(.05,k),YEL);P_cone(r,B@T(-.24,.12,0)@RZ(-1.1)@T(0,0,0),.05,.07,YEL);P_sphere(r,B@T(.15,.12,.15),.035,'#ffffff',flags=NOSHADOW)
        for sg in(-1,1):h=(bx+.03,by+.02,sg*.27);r.tube([(-.10,.66,sg*.20),(-.02,.92,sg*.47),(bx*.6+.02,by-.17,sg*.47),h],[.080,.076,.070,.052],RED);r.draw(mesh('hand'),T(*h)@S(1.1),'#1b1b20')
        for i in range(5):
            if rnd(i,int(t*12))<.25+.6*pw:a=rnd(i,int(t*15))*6.28;bolt(r,(bx+.27*math.cos(a),by+.25*abs(math.sin(a)),.10),(bx+(.45+.4*pw)*math.cos(a),by+(.45+.4*pw)*abs(math.sin(a)),.22),t,.016+.012*pw,i,amp=.07)
        cling(r,I4,t,731.45,.15)
        r.cam(spline(t,[(730.3,(2.9,1.75,2.2)),(731.6,(2.45,1.65,1.95)),(733.4,(2.15,1.55,2.15))]),(-.02,1.15,-.12),42)
    def over(s,t,g,r):
        if t>732.3:
            with g.at(1500,240,back(pr(t,732.36,.2)),6):g.star(0,0,190,300,13,'#ffffff',ink=11,jag=.25,seed=int(t*8));g.text('BZZZT',0,44,130,PURPLE,'bang','c')
cue(730.75,'balloon',2);cue(732.38,'sparks',-1)
@scene(733.22,737.42)
class Breath(StopWorld):
    """one finger on the wheel, one breath, and the whole picture goes with it"""
    puff=False
    def ink(s,t):return ss(pr(t,735.95,1.1))*(1-pr(t,737.18,.12))
    def world(s,t,r):
        k=s.ink(t);zapset(r,t,1.,suck=k)
        for n in PARTS:
            if n!='halo':part(r,n,I4)
        for (x,sd) in CN:wheel(r,T(x,.43,sd*(.80 if x>0 else .76)),x<0,'soft')
        W=T(.36,.86,0)@RZ(-.22)@RY(-math.pi/2);r.draw(mesh('a4_whm',Battery.wheelmesh),W,'#2b2938','#17131c')
        hs=1.02+.13*k;helmet(r,T(-.02-.05*k,1.03+.04*k,0)@RZ(.10*k),scale=hs)
        P_rbox(r,T(-.10,.74,0),.34+.10*k,.30+.05*k,.50+.14*k,RED,.10)
        f=eo(pr(t,733.75,.35))
        for sg in(-1,1):
            h=(lerp(.18,.38,f if sg>0 else 1),lerp(1.10,.90,f if sg>0 else 1),sg*.27);r.tube([(-.10,.82,sg*.26),(.06,.78,sg*.42),h],[.085,.072,.050],RED);r.draw(mesh('hand'),T(*h)@S(1.1),'#1b1b20')
        if t>734.05:
            for i in range(4):bolt(r,(.39,.93,.27),(.33+.02*i,.90-.03*i,.02+.05*i),t,.010,i,amp=.05)
            for i in range(3):a=rnd(i,int(t*13))*6.28;bolt(r,(.37,.88,.0),(.37+.4*math.cos(a),.98+.3*math.sin(a),.35*math.cos(a*2)),t,.010,i+9,'#a9f4ff',amp=.08)
        cling(r,I4,t,700)
        for i in range(26):  # the air itself goes into the helmet
            if k<=.02:break
            q=(t*1.6+rnd(i))%1;a=rnd(i,1)*6.28;R_=2.3*(1-q)**1.4;p=np.array([.24+1.6*(1-q)*1.2,1.02+R_*math.sin(a)*.55,R_*math.cos(a)*.8]);P_board(r,T(*p)@RY(t*9+i)@RX(t*7+i),.20*(1-q)*k+.01,.16*(1-q)*k+.01,tex('a4_scrap',64,64,lambda g:g.fill('#fffdf5')))
        r.cam(spline(t,[(733.0,(1.75,1.75,1.35)),(734.4,(1.35,1.52,1.00)),(735.6,(1.75,1.50,.55)),(737.5,(1.95,1.42,.0))]),spline(t,[(733.0,(.15,1.0,0)),(734.4,(.25,.96,.08)),(735.6,(.05,1.04,0)),(737.5,(0,1.05,0))]),42)
    def over(s,t,g,r):
        k=s.ink(t);p=r.project((.2,1.02,0));blow=pr(t,737.18,.1)*(1-pr(t,737.3,.12));warp(g,.42*k-.35*blow,p[0],p[1])
        if k>.05:
            f=int(t*14)
            for i in range(34):a=6.283*(i+rnd(i,f))/34;R0=lerp(1150,420,rnd(i,f+1));R1=R0-170*k-60;g.stroke([(p[0]+R0*1.2*math.cos(a),p[1]+R0*math.sin(a)),(p[0]+R1*1.2*math.cos(a),p[1]+R1*math.sin(a))],'#ffffff',5+5*rnd(i,3),a=.8*k,smooth=False)
        if 734.08<t<734.7:
            with g.at(560,300,back(pr(t,734.08,.12))*(1-ei(pr(t,734.55,.15))),-8):g.star(0,0,150,240,12,YEL,ink=10,jag=.2);g.text('ZAP',0,42,120,RED,'bang','c')
        g.monk(t,735.05,3,1540,250,2.0)
import kit as _k
_KC=_k._cache
class _NoCar:
    """renderer proxy that skips the kit car, so a scene can draw its own"""
    def __init__(s,r):s.r=r
    def __getattr__(s,n):return getattr(s.r,n)
    def __setattr__(s,n,v):
        if n=='r':object.__setattr__(s,n,v)
        else:setattr(s.r,n,v)
    def draw(s,m,*a,**k):
        i=k.get('id')
        if m==_KC.get('carbody') or (m in(_KC.get('helmet'),_KC.get('visor')) and s.nx) or m==_KC.get('numq'):return
        s.r.draw(m,*a,**k)
    nx=False
cue(735.4,'stamp',0);cue(736.0,'wind',-1)
# =====================================================================  30 JUMP START
@scene(737.42,741.96)
class JumpStart(StopWorld):
    """x-ray: glove, wheel, cable, battery. the colour comes back with the charge"""
    def pct(s,t):return keys(t,[(738.45,0),(739.0,14),(739.4,38),(739.85,55),(740.66,100),(741.2,104),(741.9,168),(742.9,250)],lambda x:x)
    def world(s,t,r):
        p=s.pct(t);env(r,3.95,center=(0,.5,0),radius=7,sun=(.35,.8,.6),gr=False);r.skyc('#2412b4','#ff5ac8');P_box(r,T(0,-.05,0),160,.1,80,'#7a6ce0',id=250,flags=MATTEI);o=max(0,p-100)/150
        for i in range(9):P_light(r,T(-20+i*5,0,-9)@RY(-math.pi/2),h=6.5+(i%2)*1.5,col='#e6fbff' if t>740.66 or rnd(i,int(t*12))>.6 else '#6a6a9a',on=True)
        for i in range(12):P_box(r,T(-33+i*6,.55,-6.5),6,1.1,.3,['#12b8d8','#ffffff',PINK][i%3])
        sh=.02*math.sin(t*70)*(t>737.5)+.035*o*math.sin(t*90);C=T(0,abs(sh),0)
        for n in PARTS:
            if n!='halo':part(r,n,C,alpha=.46 if n not in('susp','floor') else 1.)
        r.draw(mesh('a4_halo2',halo2),C@T(0,.03,0),'#fff4df')
        for (x,sd) in CN:wheel(r,C@T(x,.43,sd*(.80 if x>0 else .76)),x<0,'soft')
        helmet(r,C@T(.02,1.01,0),scale=1.02)
        cab=[(.36,.80,0),(.30,.56,.10),(.02,.40,.16),(-.36,.40,.12),(-.60,.50,0)];r.tube([xf(C,q) for q in cab],.035,mixc('#24222b',YEL,.5+.5*math.sin(t*40)) if t>737.9 else '#24222b')
        W=C@T(.36,.86,0)@RZ(-.22)@RY(-math.pi/2);r.draw(mesh('a4_whm',Battery.wheelmesh),W,'#2b2938','#17131c')
        for sg in(-1,1):h=xf(C,(.38,.88,sg*.27));r.tube([xf(C,(-.10,.78,sg*.24)),xf(C,(.08,.72,sg*.36)),h],[.08,.07,.05],RED);r.draw(mesh('hand'),T(*h)@S(1.1),'#1b1b20')
        # the battery
        sw=1+.10*o*(1+.5*math.sin(t*30));Bm=C@T(-1.28,.62,0)@S(sw*1.0,sw,sw);c='#ff3a2a' if p<30 else YEL if p<70 else '#38e07a' if p<=104 else '#5ff4ff'
        P_rbox(r,Bm@T(0,-.33,0),1.46,.08,.62,'#24222b',.02);P_rbox(r,Bm@T(0,.33,0),1.46,.08,.62,'#24222b',.02);[P_box(r,Bm@T(x,0,0),.07,.62,.60,'#24222b') for x in(-.70,.70)];P_rbox(r,Bm@T(.80,0,0),.12,.26,.26,'#24222b',.02)
        n=int(round(min(p,100)/100*8))
        for i in range(8):P_rbox(r,Bm@T(.56-i*.16,0,0),.125,.54,.52,c if i<n else '#3a3660',.02,EMIS if i<n else 0)
        if t>737.45:
            k=pr(t,737.45,.35);[bolt(r,xf(C,(.38,.90,.27)),xf(C,(.36,.86,0)),t,.014,i,amp=.06,k=k) for i in range(3)]
            if t>737.75:
                m=pr(t,737.75,.7)
                for j in range(4):
                    if m>j/4:[bolt(r,xf(C,cab[j]),xf(C,cab[j+1]),t,.016,j*3+i,amp=.07,k=cl(m*4-j)) for i in range(2)]
        if p>5:
            for i in range(3+int(9*o)):a=rnd(i,int(t*14))*6.28;b=rnd(i,int(t*14)+3)*1.4-.7;R_=.55+.35*rnd(i,int(t*14)+7)+1.1*o;bolt(r,xf(Bm,(b,.36*math.sin(a),.32*math.cos(a))),xf(Bm,(b*1.3,R_*math.sin(a)+.2,R_*math.cos(a)*.9)),t,.018+.012*o,i+20,'#ffffff' if i%2 else YEL,amp=.10)
        r.cam(spline(t,[(737.2,(1.9,1.35,2.6)),(738.4,(.5,1.45,3.6)),(739.6,(-1.0,1.4,3.7)),(740.7,(-.7,1.35,4.4)),(743.2,(.3,1.15,5.0))]),spline(t,[(737.2,(.35,.9,0)),(738.4,(-.1,.75,0)),(739.6,(-.95,.85,0)),(740.7,(-.7,1.05,0)),(743.2,(-.3,1.15,0))]),42)
        s.bp=r.project(xf(Bm,(0,0,0)))
    def over(s,t,g,r):
        p=min(100,s.pct(t));x,y,_=s.bp
        if t<741.5:desat(g,.55*pr(t,737.42,.15) if t<740.66 else .55,x,y,110+3.4*min(p,100)+eo(pr(t,740.66,.75))*1900 if p>0 else 1)
        if 740.66<t<741.4:
            q=eo(pr(t,740.66,.75));g.circle(x,y,450+q*1500,None,1-q*.5,46,'#ffffff');g.circle(x,y,400+q*1420,None,1-q*.5,26,YEL)
        if t>738.45:
            z=1.25-.25*pr(t,740.66,.25) if t>740.66 else 1;c='#ff5a4a' if p<30 else YEL if p<70 else '#5dff9a' if p<=104 else '#8ff6ff';j=6*max(0,p-104)/150;g.slab(f'{p:.0f}%',1390+j*math.sin(t*80),215+j*math.cos(t*67),200,c,z,-4)
@scene(741.96,743.02)
class BackTo56:
    """fast forward: lap 56 again, but the car is whole. the snail and the cyclist do not see it coming"""
    def world(s,t,r):
        u=t-741.96;Q=2890;M=TK.M(Q);env(r,4,center=xf(M,(0,0,0)),radius=13,sun=rel(M,(.35,.8,-.5)));road(r,Q,4,300,220);lights(r,2830,8,26,lane=15)
        for i in range(4):P_stand(r,TK.M(2830+i*46,28)@RY(math.pi),t=t,seed=i,roof='#ff4fd0')
        x=float(np.interp(t,[741.9,742.12,742.60,742.75,743.2],[-26,-6.0,.4,5,34]));C=M@T(x,.02*abs(math.sin(t*70)),-.9);car(r,C,'FER',16,driver='PAT',dist=x*4,tyre='soft')
        bike(r,M@T(-7.4+u*1.6,0,3.6),t);snail(r,M@T(.8+u*.5,0,2.2)@S(1.15),t)
        for i in range(7):a=rnd(i,int(t*15));bolt(r,xf(C,(-2.4+4.6*a,.62,.5*(1 if i%2 else -1))),xf(C,(-2.9+4.2*a,1.15+.5*rnd(i,int(t*15)+2),.9*(1 if i%2 else -1))),t,.022,i,'#a9f4ff' if i%2 else YEL,amp=.12)
        for i in range(14):q=(t*2.4+i/14)%1;P_smoke(r,xf(C,(-2.6-q*7,.25+q*.8,.8 if i%2 else -.8)),(.2+q*.55)*(1-q*.6),'#efe6ff',i)
        r.cam(xf(M,spline(t,[(741.8,(5.4,.9,-5.0)),(742.6,(5.0,1.15,-5.6)),(743.2,(4.4,1.2,-5.8))])),xf(M,(lerp(-2.4,.8,ss(pr(t,742.4,.6))),1.45,.0)),46)
    def over(s,t,g,r):
        if t<742.22:
            a=g.arr;f=int(t*24);k=1-pr(t,742.08,.14)
            for i in range(8):y=int(rnd(i,f)*1000);h=int(10+rnd(i,f+1)*50);a[y:y+h]=np.roll(a[y:y+h],int((rnd(i,f+2)-.5)*230*k),1)
        with g.at(900,180,back(pr(t,741.96,.14)),0):
            g.text('LAP 56',-110,74,205,YEL,'mono','c',ink=26,sh=(9,11))
            for i in range(2):g.poly([(330+i*120,-70),(330+i*120,70),(440+i*120,0)],YEL,ink=13)
        if t>742.2:g.slab('GOOD AS NEW',900,335,96,'#ffffff',back(pr(t,742.2,.18)),-3)
cue(737.5,'charge',0);cue(740.68,'boom',-1);cue(742.1,'engine_pass',-2)
# =====================================================================  31 THE PEN CANNOT TAKE IT ANY MORE
trans(743.02,'slide',.24,dir='u')
@scene(743.02,748.4)
class PenSnaps:
    """the whole story so far as one comic page. the red pen circles one panel, tries to cross it all out, and loses"""
    TH=[612.44,641.62,680.9,696.45,719.35,726.42]
    SN=746.86
    def __init__(s):s.th=None
    def thumbs(s,r):
        s.th=[]
        for t in s.TH:
            q=next(z for z in SC if z['t0']<=t<z['t1']);im=draw_scene(q,t,r);s.th.append(skia.Image.fromarray(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA).copy(),colorType=skia.kBGRA_8888_ColorType))
    def nib(s,g,t):
        """the pen's own to-do list: hover, ring the lawnmower, write HOW?!, four lunges stopped by four waits, then the big X"""
        K=[(743.0,(1380,520)),(743.45,(1240,470))];ring=ring2(1175,725,215,165,1.15,3);how=pstrokes('HOW?!',1674,734,94,'c',1.15);X=[[(150,215),(720,520),(1370,870)],[(1370,205),(1060,365),(745,540)]]
        L=[(743.55,.46,ring),(744.10,.46,how),(746.02,.24,[X[0]]),(746.34,.50,[X[1]])]
        p=np.array(keys(t,K));pv=None
        for t0,d,st in L:
            q=np.array(pentip(g,st,pr(t,t0,d)));p=p+(q-p)*ss(pr(t,t0-.12,.12))
        home=np.array([1000.,560.]);b=ss(pr(t,744.62,.16))*(1-ss(pr(t,745.88,.12)))
        if b>0:
            for h in(744.96,745.22,745.38,745.54):v=t-h;home+=np.array([-150,-60])*(math.exp(-((v+.05)/.05)**2))+np.array([8,8])*math.sin(t*90)*(abs(v)<.12)
            p=p+(home-p)*b
        return p,L
    def over(s,t,g,r):
        if s.th is None:s.thumbs(r)
        u=t-743.02;rage=1.2*pr(t,745.95,.8)*(t<s.SN);hit=t-s.SN;kick=math.exp(-hit*7)*math.sin(hit*60)*16 if hit>0 else 0;jx,jy=rage*8*math.sin(t*83)+kick,rage*6*math.sin(t*71)
        g.grad('#ff8a2a','#ff3f6a');g.dots(0,520,1920,560,'#c9184a',32,0,.9,.5);z=lerp(1.0,1.03,ss(u/5.3));p,L=s.nib(g,t)
        with g.at(745+jx,522+jy,z,-1.2+.4*math.sin(u*.7)):
            g.c.translate(-745,-522);g.rect(52,112,1386,816,CREAM,1,8,9,sh=18);g.text('WHAT DEFINITELY HAPPENED',745,178,54,INK,al='c')
            for i,im in enumerate(s.th):
                w,h=432,350;x=78+(i%3)*451;y=200+(i//3)*364;R_=skia.Rect.MakeXYWH(x,y,w,h);sw=w*540/h;cx=[470,440,500,480,470,470][i];g.c.drawImageRect(im,skia.Rect.MakeXYWH(max(0,min(960-sw,cx-sw/2)),0,sw,540),R_,skia.SamplingOptions(skia.FilterMode.kLinear));g.rect(x,y,w,h,None,1,0,9)
            g.rect(1462,592,424,196,'#ffe27a',1,4,7,sh=11);g.rect(1622,572,104,40,CREAM,.95,3,4)
            for j in(0,2,3):t0,d,st=L[j];pendraw(g,t,t0,d,st,w=[17,0,24,26][j],show=False)
            t0,d,st=L[1];pendraw(g,t,t0,d,st,w=20,halo=None,show=False)
        if t<s.SN:
            e=eo(pr(t,743.08,.3));b=pr(t,746.3,.55);pen(g,p[0]+(1-e)*900+jx,p[1]-(1-e)*900+jy,-52+(3+8*b)*math.sin(t*47)*(rage>0),1.28)
            for i in range(int(b*7)):a=i*1.1+t;g.stroke([(p[0]+230+math.cos(a)*90,p[1]-300+math.sin(a)*70),(p[0]+230+math.cos(a)*(150+30*b),p[1]-300+math.sin(a)*(130+30*b))],INK,9,smooth=False)
        else:
            v=hit;cx,cy=745,545;HOT='#ff2038';sp=eo(pr(t,s.SN,.22))
            # one clean splat of bright pen ink, right where the nib gave up
            P=[]
            for i in range(26):a=i*2*math.pi/26;q=(150+70*rnd(i,2)) if i%2==0 else 92;P.append((cx+q*sp*1.15*math.cos(a),cy+q*sp*.86*math.sin(a)))
            g.poly(g.smooth(P,True),HOT,ink=11);g.stroke([(cx-78*sp,cy-40*sp),(cx-30*sp,cy-66*sp),(cx+26*sp,cy-68*sp)],'#ffb3bb',15)
            for i in range(11):
                a=i*.571+.3;d=eo(pr(t,s.SN,.34))*(215+190*rnd(i));q=(9+17*rnd(i,4));x,y=cx+d*1.35*math.cos(a),cy+d*.80*math.sin(a);g.circle(x,y,q,HOT,ink=6);g.circle(x-q*.3,y-q*.35,q*.26,'#ffd5d9')
            if v<.13:g.star(900,340,200,380,14,'#ffffff',ink=12,jag=.25)
            J=[(262,-60),(282,-34),(252,-10),(286,14),(258,36),(272,60)];b1=bounce(pr(t,s.SN+.02,.72));tw=.7*math.sin(max(0,v-.8)*30)*math.exp(-max(0,v-.8)*5)
            # front half: nib, cone, a stump of red barrel
            with g.at(lerp(745,190,eo(v/.55)),lerp(540,842,b1),1.28,-52+eo(v/.72)*56+tw*4):
                with g.at(8,12,1,0,.28):g.rect(20,-34,246,68,INK,1,16)
                with g.clip([(-20,-80)]+J+[(-20,80)]):penbody(g)
                g.stroke(J,INK,9,smooth=False);g.circle(270,-8,15,HOT,ink=5)
                k=back(pr(t,747.62,.26))  # it surrenders
                if k>0:
                    w=math.sin(t*9);g.stroke([(176,-36),(190,-36-190*k)],INK,15,smooth=False);g.stroke([(176,-36),(190,-36-190*k)],'#c98a4a',7,smooth=False);g.poly(g.smooth([(190,-226*k),(250,-238*k+10*w),(330,-222*k-12*w),(322,-130*k-12*w),(248,-146*k+10*w),(184,-134*k)],True),'#ffffff',ink=8)
            # back half: barrel with the FACTS band
            with g.at(lerp(951,1470,eo(v/.6)),lerp(276,858,b1)-170*math.sin(cl(v/.5)*math.pi),1.28,-52+eo(v/.75)*62-tw*3):
                g.c.translate(-262,0)
                with g.at(8,12,1,0,.28):g.rect(272,-34,310,68,INK,1,16)
                with g.clip(J+[(640,60),(640,-60)]):penbody(g)
                g.stroke(J,INK,9,smooth=False)
            if v<1.0:  # the spring that was inside
                x0,y0=900+v*260,300-560*v+1300*v*v;g.stroke([(x0+i*9*math.cos(v*9)+(26 if i%2 else -26)*math.sin(v*9),y0+i*9*math.sin(v*9)+(26 if i%2 else -26)*math.cos(v*9)) for i in range(11)],INK,15);g.stroke([(x0+i*9*math.cos(v*9)+(26 if i%2 else -26)*math.sin(v*9),y0+i*9*math.sin(v*9)+(26 if i%2 else -26)*math.cos(v*9)) for i in range(11)],'#d5dbe6',7)
        H=lambda w,x,y,sz,a,b,tl,mw=330:g.bubble(w,x,y,sz,back(pr(t,a,.16))*(1-ei(pr(t,b,.14))),tl,YEL,maxw=mw) if a<=t<b+.15 else None
        H('Are you serious right now?!',1690,400,66,743.3,745.1,(230,60))
cue(743.5,'saw',-7);cue(746.86,'snap',3);
