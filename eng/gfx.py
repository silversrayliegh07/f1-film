"""gfx.py - 2D side (Skia). G wraps a canvas over a 1920x1080 BGRA numpy image."""
import skia, numpy as np, math, json
from contextlib import contextmanager
from kit import *
from kit import _cache
FN={'black':'archivo-black-latin-400-normal','bar':'barlow-condensed-latin-800-normal','bar9':'barlow-condensed-latin-900-normal','bar6':'barlow-condensed-latin-600-normal','bang':'bangers-latin-400-normal','inter':'inter-latin-600-normal','inter8':'inter-latin-800-normal','mono':'jetbrains-mono-latin-600-normal'}
_tf={k:skia.Typeface.MakeFromFile(f'{ROOT}/fonts/{v}.ttf') for k,v in FN.items()};_ft={}
def font(n,size):
    k=(n,round(size,1))
    if k not in _ft:
        if len(_ft)>4000:_ft.clear()
        f=skia.Font(_tf[n],k[1]);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);_ft[k]=f
    return _ft[k]
def skc(c,a=1.):r,g,b=rgb(c);return skia.Color(int(r*255),int(g*255),int(b*255),int(max(0,min(1,a))*255))
def paint(c,a=1.,w=0,cap=True,blur=0):
    p=skia.Paint(Color=skc(c,a),AntiAlias=True)
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join);cap and p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
class G:
    W,H=1920,1080
    def __init__(s,arr):s.arr=arr;s.sf=skia.Surface(arr,colorType=skia.kBGRA_8888_ColorType);s.c=s.sf.getCanvas();s.h,s.w=arr.shape[:2]
    # --- state
    @contextmanager
    def at(s,x=0,y=0,sc=1.,rot=0.,alpha=1.,sy=None,skew=0.):
        """with g.at(x,y,scale,degrees,alpha): draw around the new origin"""
        s.c.save() if alpha>=1 else s.c.saveLayerAlpha(None,int(max(0,alpha)*255));s.c.translate(x,y);s.c.rotate(rot);s.c.scale(max(sc,1e-4),max(sc if sy is None else sy,1e-4));skew and s.c.skew(skew,0)
        try:yield s
        finally:s.c.restore()
    @contextmanager
    def clip(s,path):
        s.c.save();s.c.clipPath(path if isinstance(path,skia.Path) else s.path(path),skia.ClipOp.kIntersect,True)
        try:yield s
        finally:s.c.restore()
    # --- shapes
    def path(s,pts,close=True):
        p=skia.Path();p.moveTo(*map(float,pts[0]));[p.lineTo(float(q[0]),float(q[1])) for q in pts[1:]];close and p.close();return p
    def smooth(s,pts,close=False):
        """smooth curve path through pts"""
        P=[np.array(q,float) for q in pts];n=len(P);p=skia.Path();p.moveTo(*P[0]);R=range(n if close else n-1)
        for i in R:
            a=P[(i-1)%n] if (close or i>0) else P[i];b=P[i];c=P[(i+1)%n];d=P[(i+2)%n] if (close or i+2<n) else c;u=b+(c-a)/6;v=c-(d-b)/6;p.cubicTo(*u,*v,*c)
        close and p.close();return p
    def fill(s,c,a=1.):s.c.drawRect(skia.Rect.MakeXYWH(-4000,-4000,9000,9000),paint(c,a))
    def grad(s,c1,c2,x=0,y=0,w=1920,h=1080,horiz=False):p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x,y),(x+w,y) if horiz else (x,y+h)],[skc(c1),skc(c2)]));s.c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),p)
    def rect(s,x,y,w,h,c,a=1.,r=0,ink=0,inkc=INK,sh=0,shc=INK):
        """filled (rounded) rect; ink=outline width; sh=hard offset shadow px"""
        R=skia.Rect.MakeXYWH(x,y,w,h)
        if sh:s.c.drawRoundRect(R.makeOffset(sh,sh),r,r,paint(shc,a))
        if c:s.c.drawRoundRect(R,r,r,paint(c,a))
        if ink:s.c.drawRoundRect(R,r,r,paint(inkc,a,ink))
    def circle(s,x,y,r,c,a=1.,ink=0,inkc=INK):
        if c:s.c.drawCircle(x,y,r,paint(c,a))
        if ink:s.c.drawCircle(x,y,r,paint(inkc,a,ink))
    def line(s,x0,y0,x1,y1,c=INK,w=6,a=1.):s.c.drawLine(x0,y0,x1,y1,paint(c,a,w))
    def poly(s,pts,c,a=1.,ink=0,inkc=INK,close=True):
        p=pts if isinstance(pts,skia.Path) else s.path(pts,close)
        if c:s.c.drawPath(p,paint(c,a))
        if ink:s.c.drawPath(p,paint(inkc,a,ink))
    def stroke(s,pts,c=INK,w=8,k=1.,a=1.,dash=None,smooth=True):
        """draw a line through pts, k=0..1 draws it on"""
        p=pts if isinstance(pts,skia.Path) else (s.smooth(pts) if smooth and len(pts)>2 else s.path(pts,False));q=paint(c,a,w)
        if k<1:
            if k<=0:return
            m=skia.PathMeasure(p,False);o=skia.Path();m.getSegment(0,m.getLength()*k,o,True);p=o
        if dash:q.setPathEffect(skia.DashPathEffect.Make(dash,0))
        s.c.drawPath(p,q)
    def along(s,pts,k,smooth=True):
        """(x,y,angle_deg) at fraction k of the curve"""
        p=pts if isinstance(pts,skia.Path) else (s.smooth(pts) if smooth and len(pts)>2 else s.path(pts,False));m=skia.PathMeasure(p,False);a,b=m.getPosTan(m.getLength()*cl(k));return a.x(),a.y(),math.degrees(math.atan2(b.y(),b.x()))
    def star(s,x,y,r1,r2,n,c,rot=0,ink=0,a=1.,jag=0.,seed=0):
        """comic burst"""
        P=[]
        for i in range(2*n):
            q=(r1 if i%2 else r2)*(1+jag*(rnd(i,seed)-.5));t=rot+math.pi*i/n;P.append((x+q*math.cos(t),y+q*math.sin(t)))
        s.poly(P,c,a,ink)
    def rays(s,x,y,c,n=16,rot=0.,a=.25,R=2400):
        for i in range(n):t=rot+2*math.pi*i/n;d=math.pi/n/1.0*.5*2*.5;s.poly([(x,y),(x+R*math.cos(t-d),y+R*math.sin(t-d)),(x+R*math.cos(t+d),y+R*math.sin(t+d))],c,a)
    def dots(s,x,y,w,h,c,pitch=22,k0=0.,k1=1.,a=1.,ang='v',r=.72):
        """halftone gradient: dot size k0 at start to k1 at end; ang v|h"""
        p=paint(c,a);j=0;yy=y
        while yy<y+h+pitch:
            xx=x+(pitch/2 if j%2 else 0)
            while xx<x+w+pitch:
                f=(yy-y)/h if ang=='v' else (xx-x)/w;q=lerp(k0,k1,cl(f))*pitch*r
                if q>.6:s.c.drawCircle(xx,yy,q,p)
                xx+=pitch
            yy+=pitch*.5;j+=1
    def speed(s,cx=960,cy=540,t=0.,n=46,c='#ffffff',a=.8,inner=430,w=9,seed=0,fps=12):
        """radial comic speed lines, re-drawn at fps"""
        f=int(t*fps)
        for i in range(n):
            t_=2*math.pi*(i+rnd(i,f+seed))/n;r0=inner*(1+.6*rnd(i,f+seed+9));W=w*(.3+rnd(i,f+5));R=1300;s.poly([(cx+r0*math.cos(t_)*1.25,cy+r0*math.sin(t_)),(cx+R*math.cos(t_-W/900)*1.3,cy+R*math.sin(t_-W/900)),(cx+R*math.cos(t_+W/900)*1.3,cy+R*math.sin(t_+W/900))],c,a)
    # --- text
    def tw(s,t,size,f='black',track=0):return font(f,size).measureText(t)+track*max(0,len(t)-1)
    def text(s,t,x,y,size=60,c=INK,f='black',al='l',ink=0,inkc=INK,sh=None,shc=INK,a=1.,track=0,maxw=None):
        """baseline text. al l|c|r. ink=outline width (drawn behind). sh=(dx,dy) hard extruded shadow. maxw shrinks to fit"""
        t=str(t)
        if maxw:
            w=s.tw(t,size,f,track)
            if w>maxw:size*=maxw/w
        F=font(f,size);w=s.tw(t,size,f,track);x-=w*{'l':0,'c':.5,'r':1}[al]
        def go(dx,dy,p):
            if track:
                xx=x
                for ch in t:s.c.drawString(ch,xx+dx,y+dy,F,p);xx+=F.measureText(ch)+track
            else:s.c.drawString(t,x+dx,y+dy,F,p)
        if sh:
            n=max(1,int(max(abs(sh[0]),abs(sh[1]))/3));p=paint(shc,a,ink) if ink else None;q=paint(shc,a)
            for i in range(1,n+1):
                k=i/n;p and go(sh[0]*k,sh[1]*k,p);go(sh[0]*k,sh[1]*k,q)
        if ink:go(0,0,paint(inkc,a,ink))
        go(0,0,paint(c,a));return w
    def slab(s,t,x,y,size,c=YEL,k=1.,rot=-3,f='black',ink=14,depth=(9,11),al='c',a=1.):
        """big comic slab type centred on x, y=vertical middle. k = pop scale (use pop()/slam)"""
        if k<=0:return
        if al=='c' and k>1.001:   # slamming in: never let the frame edge cut the word
            w=s.tw(t,size,f)+ink*2+depth[0];k=min(k,max(1.,1860/w));m=w*k/2+18;x0=x;x=min(max(x,m),1920-m) if m<960 else 960
            if x0<w/2 or x0>1920-w/2:x=x0
        with s.at(x,y,k,rot):s.text(t,0,size*.36,size,c,f,al,ink=ink,sh=depth,a=a)
    def para(s,t,x,y,w,size=34,c=INK,f='inter',lh=1.25,al='l',a=1.):
        """wrapped text; y=first baseline; returns bottom y"""
        out='';L_=[]
        for wd in t.split():
            q=(out+' '+wd).strip()
            if s.tw(q,size,f)>w and out:L_.append(out);out=wd
            else:out=q
        L_.append(out)
        for i,l in enumerate(L_):s.text(l,x if al=='l' else x+w/2,y+i*size*lh,size,c,f,al,a=a)
        return y+(len(L_)-1)*size*lh
    # --- composites
    def card(s,x,y,w,h,c=CREAM,k=1.,rot=0,r=18,ink=6,sh=12,a=1.):
        """use as: with g.card(...) : draw relative to card top-left. k=pop scale"""
        return s._card(x,y,w,h,c,k,rot,r,ink,sh,a)
    @contextmanager
    def _card(s,x,y,w,h,c,k,rot,r,ink,sh,a):
        s.c.save();s.c.translate(x+w/2,y+h/2);s.c.rotate(rot);s.c.scale(max(k,1e-4),max(k,1e-4));s.c.translate(-w/2,-h/2)
        if k>.01:s.rect(0,0,w,h,c,a,r,ink,sh=sh)
        try:yield s
        finally:s.c.restore()
    def name(s,t,t0,t1,name,role,x=90,y=800,c=RED,al='l'):
        """name card, slides in at t0, out at t1"""
        if t<t0 or t>t1+.25:return
        k=eo5(pr(t,t0,.35))*(1-ei(pr(t,t1,.25)));w=max(s.tw(name,58),s.tw(role,30,'bar'))+64;x0=x if al=='l' else x-w;dx=(-1 if al=='l' else 1)*(1-k)*(w+300)
        with s.at(x0+dx,y,1,-1.5):s.rect(0,0,w,122,CREAM,1,4,6,sh=10);s.rect(0,0,14,122,c);s.text(name,38,62,58);s.text(role.upper(),39,102,30,c if c not in(YEL,CREAM) else '#9a6a00','bar',track=1.2)
    def bubble(s,t,x,y,size=40,k=1.,tail=(0,90),c='#ffffff',tc=INK,f='bar',maxw=520,pad=34,al='c',rot=0):
        """speech bubble centred at x,y with tail towards offset"""
        if k<=.01:return
        L_=[];o=''
        for wd in t.split():
            q=(o+' '+wd).strip()
            if s.tw(q,size,f)>maxw and o:L_.append(o);o=wd
            else:o=q
        L_.append(o);w=max(s.tw(l,size,f) for l in L_)+2*pad;h=len(L_)*size*1.08+1.4*pad
        with s.at(x,y,k,rot):
            p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),min(h/2,46),min(h/2,46))
            if tail:
                tx,ty=tail;L=math.hypot(tx,ty)+1e-6;nx,ny=-ty/L*24,tx/L*24;q=skia.Path();bx=max(-w/2+50,min(w/2-50,tx*.35));by=max(-h/2+16,min(h/2-16,ty*.35));q.moveTo(bx+nx,by+ny);q.lineTo(tx+math.copysign(w/2 if abs(tx)>w/2 else 0,tx)*0,ty+math.copysign(h/2,ty));q.lineTo(bx-nx,by-ny);q.close();p=skia.Op(p,q,skia.PathOp.kUnion_PathOp) or p
            s.c.save();s.c.translate(7,9);s.c.drawPath(p,paint(INK));s.c.restore();s.c.drawPath(p,paint(c));s.c.drawPath(p,paint(INK,1,6))
            for i,l in enumerate(L_):s.text(l,0,-h/2+pad*.7+size*(.86+i*1.08),size,tc,f,'c')
    def stamp(s,t,x,y,size=90,c=RED,k=1.,rot=-9,a=.95,box=True):
        """rubber stamp; pass k from stampk(t,t0)"""
        if k<=0:return
        w=s.tw(t,size)
        with s.at(x,y,k,rot,a):
            box and s.rect(-w/2-26,-size*.68,w+52,size*1.32,CREAM,.88,10);box and s.rect(-w/2-26,-size*.68,w+52,size*1.32,None,1,10,9,c);s.text(t,0,size*.35,size,c,al='c')
    def lower(s,t,t0,t1,a,b,tag='LIVE',c=RED):
        """TV lower third"""
        if t<t0 or t>t1+.2:return
        k=eo5(pr(t,t0,.4))*(1-pr(t,t1,.2));w=1100
        with s.at(410,798+(1-k)*344):s.rect(0,0,w,118,CREAM,1,4,6,sh=10);s.rect(0,0,170,118,c,1,4,6);s.text(tag,85,76,46,'#ffffff',al='c');s.text(a,200,60,50,maxw=870);s.text(b,202,101,30,GREY,'bar',track=1,maxw=870)
    def monk(s,t,t0,n,x=1560,y=250,dur=3.2):
        """monk-technique loyalty card: n-th punch lands at t0+.35 (n=1..5)"""
        if t<t0-.05 or t>t0+dur+.3:return
        k=back(pr(t,t0-.05,.35))*(1-ei(pr(t,t0+dur,.3)));hit=pr(t,t0+.35,.12);j=math.sin(pr(t,t0+.4,.35)*20)*3*(1-pr(t,t0+.4,.35))
        with s.at(x,y,k*(1+.05*(1-abs(hit*2-1))),-5+j):
            s.rect(-270,-150,540,300,'#ffb52e',1,22,7,sh=13);s.dots(-262,30,520,112,'#ff8a1f',18,0,.8);s.text('MONK TECHNIQUE',0,-92,44,al='c');s.text('4 STAMPS = 1 WORLD TITLE',0,-58,26,'#8a3d00','bar',al='c',track=1)
            for i in range(4):
                q=(i-1.5)*112;s.circle(q,22,38,CREAM,1,6)
                if i+1<n or (i+1==n and hit>0):
                    z=1 if i+1<n else lerp(2.2,1,hit)
                    with s.at(q,22,z,-12+i*7):s.star(0,0,17,33,8,RED);s.circle(0,0,9,CREAM)
            s.text(f'{min(n,n-1+int(hit>=1))} / 4' if n<4 or hit<1 else 'REDEEMED!',0,118,40,INK if n<4 else RED,'black','c')
    def standings(s,t,t0,t1,rnd_no,top=5,x=1500,y=130,w=350,sprint=False,title=None):
        """championship tower from season.json: animates from previous round's order/points to round rnd_no's between t0+.5 and t0+1.5"""
        if t<t0 or t>t1+.3:return
        Rn=SEASON['rounds'];cur=Rn[rnd_no-1];prv=Rn[rnd_no-2] if rnd_no>1 else None;k=eo5(pr(t,t0,.45))*(1-ei(pr(t,t1,.3)));m=eio(pr(t,t0+.35,.6));pa=(prv or cur)['posAfter'];pb=cur['posAfter'];qa=prv['ptsAfter'] if prv else {}
        with s.at(x+(1-k)*(1960-x),y):
            s.rect(0,-26,w,90,INK,1,6);s.text('CHAMPIONSHIP POINTS',18,12,33,YEL,'bar9',maxw=w-36,track=.5);s.text(title or f"AFTER ROUND {rnd_no} · {cur['name'].upper().replace(' GRAND PRIX',' GP')}",18,48,25,'#ffffff','bar',maxw=w-36,track=.5)
            rows=[c for c in set(pa[:top])|set(pb[:top])]
            with s.clip(skia.Path().addRect(skia.Rect.MakeXYWH(-20,64,w+60,top*66+18))):
                for c in sorted(rows,key=lambda c:-pb.index(c)):
                    r=lerp(pa.index(c),pb.index(c),m);yy=72+r*66;d=DRV[c];up_=pb.index(c)<pa.index(c);P=c=='PAT';s.rect(0,yy,w,60,(YEL if P else CREAM),1,6,5,sh=5);s.rect(0,yy,12,60,d['teamColorHex']);s.text(str(int(round(r))+1),40,yy+43,34,al='c');s.text(c,66,yy+43,38);s.text(str(int(round(lerp(qa.get(c,0),cur['ptsAfter'].get(c,0),m)))),w-20,yy+43,38,al='r')
                    if up_ and 0<m<1:s.poly([(w-150,yy+40),(w-136,yy+18),(w-122,yy+40)],GREEN)
def stampk(t,t0,d=.16):return 0. if t<t0 else lerp(2.6,1.,eo(pr(t,t0,d)))
SEASON=json.load(open(ROOT+'/data/season.json'));DRV={d['code']:d for d in SEASON['drivers']}
def tex(key,w,h,fn,bg=None):
    """cached texture for 3D surfaces (screens, papers, signs): tex('sign',1024,256,lambda g: ...). Use power-of-two sizes. Transparent where undrawn if bg None"""
    k=('tx',key)
    if k not in _cache:
        a=np.zeros((h,w,4),np.uint8);g=G(a);bg and g.fill(bg);fn(g);_cache[k]=tex_from(a)
    return _cache[k]
def texlive(key,w,h,fn,bg=None):
    """texture redrawn every frame (animated screens)"""
    k=('txl',key);a=np.zeros((h,w,4),np.uint8);g=G(a);bg and g.fill(bg);fn(g)
    if k in _cache:tex_update(_cache[k],a)
    else:_cache[k]=tex_from(a)
    return _cache[k]
def sign(text,c='#ffffff',bg=INK,w=1024,h=256,f='black'):
    """texture with one line of centred text"""
    return tex(('sign',text,c,bg,w,h,f),w,h,lambda g:g.text(text,w/2,h*.5+h*.24,h*.66,c,f,'c',maxw=w*.92),bg)
