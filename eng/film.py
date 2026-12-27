"""film.py - scene registry, captions, transitions, rendering."""
import sys,os,json,math,time,importlib,subprocess,numpy as np
sys.path[:0]=[os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/timing"]
from gfx import *
SC=[];TRS=[];CUES=[]
def scene(t0,t1,name=''):
    """class decorator. The class may define world(self,t,r) [3D] and over(self,t,g,r) [2D on top; alone it must fill the frame]. t is absolute film time."""
    def d(c):SC.append(dict(t0=t0,t1=t1,name=name or c.__name__,cls=c,o=None));return c
    return d
def trans(t,kind='dots',dur=.5,**k):
    """transition centred on a cut at time t. kinds: dots iris slide ink tear flash zoom panels whip"""
    TRS.append((t,kind,dur,k))
def cue(t,name,gain=0.,**k):
    """sound effect cue (gain in dB relative to its normal level)"""
    CUES.append((t,name,gain,k))
def _obj(s):
    if s['o'] is None:s['o']=s['cls']()
    return s['o']
def find(t):
    b=None
    for s in SC:
        if s['t0']<=t<s['t1']:b=s
    if b is None:b=min(SC,key=lambda s:min(abs(s['t0']-t),abs(s['t1']-t)))
    return b
def draw_scene(s,t,r):
    o=_obj(s)
    if hasattr(o,'world'):
        r.begin();o.world(t,r);a=r.render().copy()
    else:a=np.zeros((1080,1920,4),np.uint8);a[...,3]=255
    if hasattr(o,'over'):g=G(a);o.over(t,g,r);g.c.flush() if hasattr(g.c,'flush') else None;g.sf.flushAndSubmit() if hasattr(g.sf,'flushAndSubmit') else None
    return a
def _img(a):return skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=False)
def compose(A,B,kind,k,o):
    out=A.copy();g=G(out);ib=_img(B);e=eio(k);c=o.get('col',YEL)
    def blit(p):
        g.c.save();g.c.clipPath(p,skia.ClipOp.kIntersect,True);g.c.drawImage(ib,0,0);g.c.restore()
    if kind=='dots':
        P=skia.Path();pc=90
        for j in range(26):
            for i in range(24):
                x=i*pc+(pc/2 if j%2 else 0);y=j*pc*.5;q=cl(k*2.2-(x/1920)*1.0)*pc*.80
                if q>1:P.addCircle(x,y,q)
        blit(P)
    elif kind=='iris':
        x,y=o.get('x',960),o.get('y',540);R=1250
        if k<.5:
            q=R*(1-eo(k*2));P=skia.Path();P.addCircle(x,y,max(q,.1));out[:]=0;g.fill(INK);ia=_img(A);g.c.save();g.c.clipPath(P,skia.ClipOp.kIntersect,True);g.c.drawImage(ia,0,0);g.c.restore();g.circle(x,y,max(q,.1),None,1,16,c)
        else:
            x,y=o.get('x2',x),o.get('y2',y);q=R*ei(k*2-1);P=skia.Path();P.addCircle(x,y,max(q,.1));g.fill(INK);blit(P);g.circle(x,y,max(q,.1),None,1,16,c)
    elif kind=='slide':
        d=o.get('dir','l');dx={'l':-1,'r':1}.get(d,0);dy={'u':-1,'d':1}.get(d,0);ia=_img(A);g.fill(INK);g.c.drawImage(ia,dx*1920*e,dy*1080*e);g.c.drawImage(ib,dx*1920*(e-1),dy*1080*(e-1))
        if dx:x=1920*(1-e) if dx<0 else 1920*e;g.rect(x-10,-10,20,1100,INK)
        else:y=1080*(1-e) if dy<0 else 1080*e;g.rect(-10,y-10,1940,20,INK)
    elif kind=='ink':
        P=skia.Path()
        for i in range(16):
            x,y=rnd(i,3)*1920,rnd(i,4)*1080;q=cl(k*1.7-rnd(i,5)*.6)**2*900
            if q>1:P.addPath(g.smooth([(x+q*(1+.16*math.sin(j*2.3+i))*math.cos(j*math.pi/6),y+q*(1+.16*math.sin(j*2.3+i))*math.sin(j*math.pi/6)) for j in range(12)],True))
        g.c.drawPath(P,paint(INK,1,34));blit(P)
    elif kind=='tear':
        x=lerp(-160,2080,e);L=[(x+70*(rnd(i,1)-.5)+(i-9)*26,i*60-10) for i in range(20)];blit(g.path([(-300,-20)]+L+[(-300,1200)]));g.stroke(L,'#ffffff',30,smooth=False);g.stroke([(a+16,b) for a,b in L],INK,5,smooth=False)
    elif kind=='flash':
        if k>=.35:g.c.drawImage(ib,0,0)
        g.fill(o.get('col','#ffffff'),1-abs(k-.35)/.65 if k>.35 else k/.35)
    elif kind=='zoom':
        x,y=o.get('x',960),o.get('y',540)
        if k<.5:q=1+7*ei(k*2);ia=_img(A);g.c.save();g.c.translate(x,y);g.c.scale(q,q);g.c.translate(-x,-y);g.c.drawImage(ia,0,0);g.c.restore();g.fill(o.get('col',INK),ei(k*2))
        else:q=1.5-.5*eo(k*2-1);g.c.save();g.c.translate(960,540);g.c.scale(q,q);g.c.translate(-960,-540);g.c.drawImage(ib,0,0);g.c.restore();g.fill(o.get('col',INK),1-eo(k*2-1))
    elif kind=='panels':
        n=5
        for i in range(n):
            q=eio(cl(k*1.8-i*.2));w=1920/n;h=1080*q
            if q>0:y=0 if i%2 else 1080-h;P=skia.Path();P.addRect(skia.Rect.MakeXYWH(i*w,y,w+1,h));blit(P);q<1 and g.rect(i*w,y,w,h,None,1,0,12)
    elif kind=='whip':
        import cv2
        d=o.get('dir',-1);src=A if k<.5 else B;q=(ei(k*2) if k<.5 else -(1-eo(k*2-1)));sh=int(1920*.8*q*d);amt=int(240*(1-abs(k*2-1)))|1;a=np.roll(src,sh,1);out[:]=cv2.blur(a,(max(1,amt),1))
    return out
# ---------- captions ----------
CAP=json.load(open(ROOT+'/data/captions.json')) if os.path.exists(ROOT+'/data/captions.json') else []
NOCAP=[]
def nocap(a,b):
    """hide captions between a and b (when the scene letters the words itself)"""
    NOCAP.append((a,b))
def captions(g,t):
    for c in CAP:
        if c['a']-.06<=t<c['b']:
            W=c['w'];who=c['who'];sz=54;f='bar9';full=' '.join(w[0] for w in W);w=g.tw(full,sz,f);
            if w>1500:sz*=1500/w;w=1500
            x=960-w/2;y=1026;col='#fff8ea' if who=='n' else YEL;sp=g.tw(' ',sz,f)
            if who=='h':x+=0
            for wd,ta in W:
                k=eo(pr(t,ta-.05,.12));ww=g.tw(wd,sz,f)
                if k>0:
                    with g.at(x+ww/2,y+(1-k)*10,1+.10*(1-k),-2 if who=='h' else 0,1.):g.text(wd,0,0,sz,col,f,'c',ink=13,a=1 if k>.3 else k*3)
                x+=ww+sp
            return
def furniture(g,t):
    g.text('SILVER SECTOR',44,56,24,'#ffffff','bar9',ink=7,track=1.5);g.text('FICTIONAL PARODY',44,84,20,YEL,'bar9',ink=6,track=1.2)
import tmap as TM
_last=[0]
def frame(T,r,cap=True):
    """T is new film time. scenes still live on the old clock, see tmap.py"""
    G_=TM.SEG;n=next((k for k,g in enumerate(G_) if g[1]<=T<g[2]),len(G_)-1)
    def sc(k,T):
        i,a,b,m=G_[k];e=TM.S[i];s=next(q for q in SC if q['t0']==e[0] and q['t1']==e[1]);return draw_scene(s,max(0.,m(T)),r)
    tr=None
    for k in(n,n+1):
        if 0<k<len(G_):
            t0=TM.S[G_[k][0]][0]
            for (tt,kd,du,o) in TRS:
                if abs(tt-t0)<.06:
                    du=min(du,1.1*(G_[k][2]-G_[k][1]),1.1*(G_[k-1][2]-G_[k-1][1]));Tb=G_[k][1]
                    if G_[k][0]==173:du=.62
                    if Tb-du/2<=T<Tb+du/2:tr=(k,kd,(T-Tb+du/2)/du,o)
    if tr:k,kd,q,o=tr;im=compose(sc(k-1,T),sc(k,T),kd,q,o)
    else:im=sc(n,T)
    if cap:
        g=G(im);t=G_[n][3](T)
        if not any(a<=t<b for a,b in NOCAP):captions(g,T)
        furniture(g,T)
    return im
ACTS=['act0','act1','act2','act3','act4','act5']
def load(names=None):
    for n in names or ACTS:importlib.import_module(n)
    SC.sort(key=lambda s:s['t0'])
    if names is None:[_obj(s) for s in SC]
def sheet(times,out,cols=4,w=640,ss=1,names=None,cap=True):
    """contact sheet of stills"""
    import cv2
    r=R3(ss);h=w*9//16;R=math.ceil(len(times)/cols);S_=np.zeros((R*h,cols*w,3),np.uint8);T0=time.time()
    for i,t in enumerate(times):
        try:im=frame(t,r,cap)[...,:3]
        except Exception:
            import traceback;print('ERROR at',t);print(''.join(traceback.format_exc().splitlines(True)[-7:]));im=np.zeros((1080,1920,3),np.uint8)
        im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{t:.2f}',(w-96,20),0,.55,(255,255,255),3);cv2.putText(im,f'{t:.2f}',(w-96,20),0,.55,(0,0,0),1);S_[(i//cols)*h:(i//cols+1)*h,(i%cols)*w:(i%cols+1)*w]=im
    cv2.imwrite(out,S_,[1,88]);print(f'{(time.time()-T0)/len(times):.2f}s/frame ->',out)
def render(a,b,out,fps=30,ss=2):
    r=R3(ss);n0,n1=round(a*fps),round(b*fps);tmp=out.replace('.mp4','.part.mp4')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-g','60','-x264-params','threads=1',tmp],stdin=subprocess.PIPE)
    for f in range(n0,n1):
        try:im=frame(f/fps,r)
        except Exception as e:
            import traceback;print('FRAME',f/fps,flush=True);traceback.print_exc();im=np.zeros((1080,1920,4),np.uint8)
        p.stdin.write(np.ascontiguousarray(im).tobytes())
    p.stdin.close();rc=p.wait()
    if rc==0:os.replace(tmp,out)
    print('OK' if rc==0 else 'FAIL',out,flush=True)
if __name__=='__main__':
    m=sys.modules['film']=sys.modules['__main__'];sys.path.insert(0,ROOT+'/acts')
    c=sys.argv[1]
    if c=='sheet':load([sys.argv[2]] if sys.argv[2]!='all' else None);sheet([float(x) for x in sys.argv[4:]],sys.argv[3])
    if c=='render':load(None if sys.argv[2]=='all' else [sys.argv[2]]);render(float(sys.argv[3]),float(sys.argv[4]),sys.argv[5])
