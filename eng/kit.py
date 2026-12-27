"""kit.py - 3D side: math, mesh building, renderer wrapper, F1 car, toy figures, tracks, props.
World: metres, y up, right handed. Cars face +x at heading 0; +z is the car's RIGHT. heading h rotates about y (ccw seen from above): forward=(cos h,0,-sin h)."""
import ctypes, math, json, os, numpy as np
import mapbox_earcut as earcut
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
L=ctypes.CDLL(os.path.join(HERE,'libtoon.so'))
fp=np.ctypeslib.ndpointer(np.float32,flags='C'); ip=np.ctypeslib.ndpointer(np.int32,flags='C'); up=np.ctypeslib.ndpointer(np.uint32,flags='C'); bp=np.ctypeslib.ndpointer(np.uint8,flags='C')
L.t_mesh.argtypes=[ctypes.c_int,fp,fp,fp,ctypes.c_int,ip,up,bp]; L.t_mesh_update.argtypes=[ctypes.c_int,fp,fp]
L.t_tex.argtypes=[ctypes.c_int,ctypes.c_int,up]; L.t_tex_update.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int,up]
L.t_render.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
INST=np.dtype([('mesh','i4'),('tex','i4'),('flags','i4'),('id','i4'),('ta','u4'),('tb','u4'),('tc','u4'),('alpha','f4'),('M','f4',(12,))])
VIEW=np.dtype([('cam','f4',3),('rx','f4',3),('ry','f4',3),('rz','f4',3),('fx','f4'),('fy','f4'),('cx','f4'),('cy','f4'),('nearz','f4'),('sun','f4',3),('sunc','f4',3),('shadec','f4',3),('rimc','f4',3),('rim','f4'),('fogc','f4',3),('fogd','f4'),('fogp','f4'),('skyt','f4',3),('skyh','f4',3),('skyb','f4',3),('sunpos_on','f4'),('sund','f4',3),('sunsz','f4'),('sundc','f4',3),('ink','f4',3),('inkd','f4'),('inkr','f4'),('ht','f4'),('htcell','f4'),('sc','f4',3),('sr','f4'),('shadow','f4'),('skyimg','f4'),('spec','f4'),('skypow','f4'),('nlo','f4'),('nhi','f4'),('pad','f4',4)])
# ---------- palette ----------
INK='#17131c';CREAM='#fff4df';RED='#e8252b';YEL='#ffc21a';BLUE='#2f5bff';TEAL='#12c6b4';ORANGE='#ff7a1a';PINK='#ff5d8f';PURPLE='#7c4dff';NAVY='#161a3a';GREEN='#38b45a';SKYB='#7fd3ff';WHITE='#ffffff';GREY='#8b8f99';ASPH='#5a5b69'
def _h6(c):
    c=c.lstrip('#');return ''.join(q*2 for q in c) if len(c)==3 else c
def rgb(c):
    c=_h6(c);return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def u32(c,a=255):
    if isinstance(c,(int,np.integer)):return int(c)
    c=_h6(c);return (a<<24)|int(c[:6],16)
def mixc(a,b,k):
    A,B=rgb(a),rgb(b);return '#%02x%02x%02x'%tuple(int(round((x+(y-x)*k)*255)) for x,y in zip(A,B))
def dark(c,k=.25):return mixc(c,'#1a1030',k)
def light(c,k=.25):return mixc(c,'#ffffff',k)
# ---------- easing ----------
def cl(x,a=0.,b=1.):return a if x<a else b if x>b else x
def pr(t,a,d):return cl((t-a)/d) if d>0 else float(t>=a)
def lerp(a,b,k):return a+(b-a)*k
def ss(x):x=cl(x);return x*x*(3-2*x)
def eo(x):return 1-(1-cl(x))**3
def eo5(x):return 1-(1-cl(x))**5
def ei(x):return cl(x)**3
def eio(x):x=cl(x);return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,s=1.7):x=cl(x);return 1+(s+1)*(x-1)**3+s*(x-1)**2
def elastic(x):
    x=cl(x);return x if x in(0,1) else 2**(-10*x)*math.sin((x*10-.75)*2*math.pi/3)+1
def bounce(x):
    x=cl(x);n,d=7.5625,2.75
    if x<1/d:return n*x*x
    if x<2/d:x-=1.5/d;return n*x*x+.75
    if x<2.5/d:x-=2.25/d;return n*x*x+.9375
    x-=2.625/d;return n*x*x+.984375
def pop(t,t0,d=.4):return 0. if t<t0 else back(pr(t,t0,d))
def rnd(i,s=0):
    x=math.sin(i*127.1+s*311.7+1.3)*43758.5453;return x-math.floor(x)
def noise(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);return (rnd(i,s)*(1-f)+rnd(i+1,s)*f)*2-1
def keys(t,ks,ease=ss):
    """ks=[(t,val)...] val number or tuple; eased interpolation"""
    if t<=ks[0][0]:return ks[0][1]
    for (a,va),(b,vb) in zip(ks,ks[1:]):
        if t<=b:
            k=ease((t-a)/(b-a)) if b>a else 1
            return tuple(lerp(x,y,k) for x,y in zip(va,vb)) if isinstance(va,(tuple,list)) else lerp(va,vb,k)
    return ks[-1][1]
def spline(t,ks):
    """smooth Catmull-Rom through (t,tuple) keys: use for flying cameras (no stop at each key)"""
    if t<=ks[0][0]:return ks[0][1]
    if t>=ks[-1][0]:return ks[-1][1]
    i=max(j for j in range(len(ks)-1) if ks[j][0]<=t);t0,t1=ks[i][0],ks[i+1][0];u=(t-t0)/(t1-t0);h=t1-t0
    P1,P2=np.array(ks[i][1],float),np.array(ks[i+1][1],float)
    m1=(P2-np.array(ks[i-1][1],float))/(t1-ks[i-1][0]) if i>0 else np.zeros_like(P1)
    m2=(np.array(ks[i+2][1],float)-P1)/(ks[i+2][0]-t0) if i+2<len(ks) else np.zeros_like(P1)
    return tuple((2*u**3-3*u**2+1)*P1+(u**3-2*u**2+u)*h*m1+(-2*u**3+3*u**2)*P2+(u**3-u**2)*h*m2)
# ---------- matrices (4x4 float64, column vectors) ----------
I4=np.eye(4)
def T(x,y=0,z=0):
    m=np.eye(4);m[:3,3]=(x,y,z);return m
def S(x,y=None,z=None):
    if y is None:y=z=x
    return np.diag([x,y,z,1.])
def RX(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def look(p,q,up_=(0,1,0)):
    """matrix whose +x axis points from p to q, origin p"""
    p,q=np.array(p,float),np.array(q,float);f=q-p;f/=np.linalg.norm(f)+1e-12;r=np.cross(f,up_)
    if np.linalg.norm(r)<1e-6:r=np.cross(f,(1,0,0))
    r/=np.linalg.norm(r);u=np.cross(r,f);m=np.eye(4);m[:3,0]=f;m[:3,1]=u;m[:3,2]=r;m[:3,3]=p;return m
def xf(M,p):return (M@np.array([p[0],p[1],p[2],1.]))[:3]
# ---------- mesh builder ----------
EMIS,GLOSS,TEX,NOINK,MATTE=1,2,4,8,16
SLOT={'A':0,'B':1<<24,'C':2<<24}
def _col(c):return SLOT[c] if c in SLOT else u32(c)
class MB:
    """Mesh builder. Every add_* takes M (matrix), col ('#hex' or slot 'A','B','C' filled per instance), mat (EMIS|GLOSS|TEX|NOINK|MATTE)."""
    def __init__(s,crease=40):s.V=[];s.F=[];s.C=[];s.K=[];s.UV=[];s.n=0;s.crease=crease
    def tris(s,v,f,col='A',mat=0,M=None,uv=None,flip=False):
        v=np.asarray(v,float).reshape(-1,3);f=np.asarray(f,int).reshape(-1,3)
        if M is not None:
            v=v@M[:3,:3].T+M[:3,3]
            if np.linalg.det(M[:3,:3])<0:flip=not flip
        if flip:f=f[:,::-1]
        s.V.append(v);s.F.append(f+s.n);s.n+=len(v)
        c=[_col(q) for q in col] if isinstance(col,(list,tuple,np.ndarray)) else [_col(col)]*len(f)
        s.C+=c;s.K+=[mat]*len(f) if not isinstance(mat,(list,tuple)) else list(mat);s.UV.append(np.zeros((len(v),2)) if uv is None else np.asarray(uv,float).reshape(-1,2));return s
    def box(s,sx,sy,sz,M=None,col='A',mat=0,bev=0.):
        x,y,z=sx/2,sy/2,sz/2
        if bev<=0:
            v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)];f=[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]
            return s.tris(v,f,col,mat,M)
        b=min(bev,x*.99,y*.99,z*.99);secs=[]
        def ring(hx,hy,zz):
            c=b*.6;return [(hx,-hy+c,zz),(hx,hy-c,zz),(hx-c,hy,zz),(-hx+c,hy,zz),(-hx,hy-c,zz),(-hx,-hy+c,zz),(-hx+c,-hy,zz),(hx-c,-hy,zz)]
        secs=[ring(x-b,y-b,-z),ring(x,y,-z+b),ring(x,y,z-b),ring(x-b,y-b,z)]
        return s.loft(secs,col,mat,M)
    def loft(s,secs,col='A',mat=0,M=None,caps=(1,1),closed=True,flip=False,uv=False):
        """secs: list of rings (same point count), ring order ccw looking against the loft direction (+). Colours: single, or function(i,j)->col"""
        secs=np.asarray(secs,float);n,m=secs.shape[:2];v=secs.reshape(-1,3);f=[];cc=[]
        for i in range(n-1):
            for j in range(m if closed else m-1):
                a,b=i*m+j,i*m+(j+1)%m;c,d=a+m,b+m;f+=[(a,b,d),(a,d,c)]
                if callable(col):q=col(i,j);cc+=[q,q]
        U=None
        if uv:U=np.array([[j/(m if closed else m-1),i/(n-1)] for i in range(n) for j in range(m)])
        s.tris(v,f,cc if callable(col) else col,mat,M,U,flip)
        for k,(e,ok) in enumerate(((0,caps[0]),(n-1,caps[1]))):
            if ok and closed:
                r=secs[e];ce=r.mean(0);vv=np.vstack([r,ce]);ff=[(m,(j+1)%m,j) if k==0 else (m,j,(j+1)%m) for j in range(m)]
                s.tris(vv,ff,col(0 if k==0 else n-2,0) if callable(col) else col,mat,M,None,flip)
        return s
    def lathe(s,prof,seg=24,col='A',mat=0,M=None):
        """prof [(r,y)...] bottom to top, about y. col may be list per band"""
        P=np.array(prof,float);n=len(P);a=np.arange(seg)*2*math.pi/seg;v=np.stack([np.outer(P[:,0],np.cos(a)),np.repeat(P[:,1:2],seg,1),-np.outer(P[:,0],np.sin(a))],-1).reshape(-1,3);f=[];cc=[]
        for i in range(n-1):
            for j in range(seg):
                p,q=i*seg+j,i*seg+(j+1)%seg;r,t=p+seg,q+seg;c=col[i] if isinstance(col,(list,tuple)) else col
                if P[i,0]>1e-6:f.append((p,q,t));cc.append(c)
                if P[i+1,0]>1e-6:f.append((p,t,r));cc.append(c)
        return s.tris(v,f,cc,mat,M)
    def cyl(s,r,h,M=None,col='A',mat=0,seg=20,r2=None):
        r2=r if r2 is None else r2;return s.lathe([(0,-h/2),(r,-h/2),(r2,h/2),(0,h/2)],seg,col,mat,M)
    def sphere(s,r,M=None,col='A',mat=0,seg=20,rings=12):
        return s.lathe([(r*math.sin(math.pi*i/rings) if 0<i<rings else 0,-r*math.cos(math.pi*i/rings)) for i in range(rings+1)],seg,col,mat,M)
    def torus(s,R,r,M=None,col='A',mat=0,seg=28,rs=10,arc=2*math.pi):
        n=seg+1 if arc<6.28 else seg;secs=[]
        for i in range(n):
            a=arc*i/seg;ca,sa=math.cos(a),math.sin(a);secs.append([((R+r*math.cos(b))*ca,r*math.sin(b),-(R+r*math.cos(b))*sa) for b in [2*math.pi*j/rs for j in range(rs)]])
        if arc>=6.28:secs.append(secs[0])
        return s.loft(secs,col,mat,M,caps=(0,0) if arc>=6.28 else (1,1))
    def tube(s,pts,r,col='A',mat=0,M=None,seg=8):
        P=np.array(pts,float);R=[r]*len(P) if np.isscalar(r) else r;secs=[];u=None
        for i in range(len(P)):
            d=P[min(i+1,len(P)-1)]-P[max(i-1,0)];d/=np.linalg.norm(d)+1e-9
            if u is None:
                u=np.cross(d,(0,1,0));u=u if np.linalg.norm(u)>1e-3 else np.cross(d,(1,0,0))
            u=u-d*np.dot(u,d);u/=np.linalg.norm(u)+1e-9;w=np.cross(d,u);secs.append([P[i]+R[i]*(math.cos(a)*u+math.sin(a)*w) for a in [2*math.pi*j/seg for j in range(seg)]])
        return s.loft(secs,col,mat,M)
    def extrude(s,poly,h,M=None,col='A',mat=0,holes=(),side=None):
        """poly [(x,y)] ccw, extruded along +z from 0 to h"""
        rings=[np.array(poly,float)]+[np.array(q,float) for q in holes];pts=np.vstack(rings);ends=np.cumsum([len(r) for r in rings]).astype(np.uint32)
        tri=earcut.triangulate_float64(pts,ends).reshape(-1,3).astype(int);p2=pts
        a=p2[tri[:,1]]-p2[tri[:,0]];b=p2[tri[:,2]]-p2[tri[:,0]];sg=a[:,0]*b[:,1]-a[:,1]*b[:,0];tri[sg<0]=tri[sg<0][:,::-1]
        s.tris(np.c_[pts,np.full(len(pts),h)],tri,col,mat,M);s.tris(np.c_[pts,np.zeros(len(pts))],tri[:,::-1],col,mat,M)
        for k,r in enumerate(rings):
            ar=np.sum(r[:,0]*np.roll(r[:,1],-1)-np.roll(r[:,0],-1)*r[:,1]);r=r if (ar>0)==(k==0) else r[::-1];m=len(r);v=np.vstack([np.c_[r,np.zeros(m)],np.c_[r,np.full(m,h)]]);f=[]
            for j in range(m):q=(j+1)%m;f+=[(j,q,q+m),(j,q+m,j+m)]
            s.tris(v,f,side or col,mat,M)
        return s
    def quad(s,w,h,M=None,col='#ffffff',mat=TEX,ds=False):
        """upright quad in the x-y plane, centre origin, facing +z, uv upright"""
        v=[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)];s.tris(v,[(0,1,2),(0,2,3)],col,mat,M,[(0,1),(1,1),(1,0),(0,0)])
        if ds:s.tris(v,[(0,2,1),(0,3,2)],col,mat,M,[(1,1),(0,1),(0,0),(1,0)])
        return s
    def patch(s,grid,col='#ffffff',mat=TEX,M=None):
        """grid (rows,cols,3) of points, row 0 = top, col 0 = left as seen from outside; textured"""
        g=np.asarray(grid,float);r,c=g.shape[:2];f=[]
        for i in range(r-1):
            for j in range(c-1):a=i*c+j;f+=[(a,a+c+1,a+c),(a,a+1,a+c+1)]
        uv=[[j/(c-1),i/(r-1)] for i in range(r) for j in range(c)];return s.tris(g.reshape(-1,3),f,col,mat,M,uv)
    def build(s):
        V=np.vstack(s.V);F=np.vstack(s.F);UV=np.vstack(s.UV);e1=V[F[:,1]]-V[F[:,0]];e2=V[F[:,2]]-V[F[:,0]];N=np.cross(e1,e2);A=np.linalg.norm(N,axis=1);ok=A>1e-12;F=F[ok];N=N[ok];A=A[ok];C=np.array(s.C,np.uint32)[ok];K=np.array(s.K,np.uint8)[ok];U=N/A[:,None]
        # auto smooth by position + crease
        key=np.round(V*2e4).astype(np.int64);_,pid=np.unique(key,axis=0,return_inverse=True);pid=pid.reshape(-1);cp=pid[F].reshape(-1);cf=np.repeat(np.arange(len(F)),3);order=np.argsort(cp,kind='stable');cps=cp[order];st=np.r_[0,np.flatnonzero(np.diff(cps))+1,len(cps)];cn=np.zeros((len(cp),3));cc=math.cos(math.radians(s.crease))
        for a,b in zip(st[:-1],st[1:]):
            ii=order[a:b];ff=cf[ii];u=U[ff];w=N[ff];m=(u@u.T)>=cc;q=m@w;cn[ii]=q
        cn/=np.linalg.norm(cn,axis=1,keepdims=True)+1e-20
        cv=F.reshape(-1);kk=np.c_[cv,np.round(cn*200).astype(int)];_,first,inv=np.unique(kk,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1)
        v=V[cv[first]].astype(np.float32);n=cn[first].astype(np.float32);uv=UV[cv[first]].astype(np.float32);idx=inv.reshape(-1,3).astype(np.int32)
        return L.t_mesh(len(v),np.ascontiguousarray(v),np.ascontiguousarray(n),np.ascontiguousarray(uv),len(idx),np.ascontiguousarray(idx),np.ascontiguousarray(C),np.ascontiguousarray(K))
_cache={}
def mesh(name,fn=None):
    """cached mesh: mesh('cone',lambda b:b.cyl(...))"""
    if name not in _cache:b=MB();fn(b);_cache[name]=b.build()
    return _cache[name]
def tex_from(arr):
    """BGRA uint8 HxWx4 -> texture id"""
    a=np.ascontiguousarray(arr);return L.t_tex(a.shape[1],a.shape[0],np.ascontiguousarray(a.view(np.uint32).reshape(a.shape[0],a.shape[1])))
def tex_update(i,arr):
    a=np.ascontiguousarray(arr);L.t_tex_update(i,a.shape[1],a.shape[0],np.ascontiguousarray(a.view(np.uint32).reshape(a.shape[0],a.shape[1])))
# ---------- renderer ----------
NOSHADOW,NOINKI,UNLIT,TRANS,TWOSIDE,MATTEI=1,2,4,8,16,32
class R3:
    """Per-frame 3D renderer. Order: r.begin(); r.cam(...); r.light(...)/r.env(name); r.draw(...); r.render() -> BGRA"""
    TR,TS=14,10
    def __init__(s,ss=2,w=1920,h=1080):
        s.ss=ss;s.w=w;s.h=h;L.t_init(w*ss,h*ss);s.buf=np.zeros((h,w,4),np.uint8);s.glow=np.zeros((h,w),np.uint8);s.v=np.zeros(1,VIEW);s.pool=[];s.inst=np.zeros(20000,INST);s.begin()
        a=np.arange(s.TS)*2*math.pi/s.TS;s.ca,s.sa=np.cos(a),np.sin(a)
    def begin(s):
        s.n=0;s.tubes=0;s.oid=1;s.sky=None;s._env();s.cam((6,3,6),(0,1,0));s.used=False
    def _env(s):s.light();s.skyc();s.fog();s.toon()
    def cam(s,pos,tgt,fov=40,roll=0.,cx=0.,cy=0.):
        """fov is vertical degrees. cx,cy shift the picture in pixels (lens shift)."""
        p=np.array(pos,float);f=np.array(tgt,float)-p;f/=np.linalg.norm(f)+1e-12;r=np.cross(f,(0,1,0));r=r if np.linalg.norm(r)>1e-5 else np.array([1.,0,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
        if roll:c,q=math.cos(roll),math.sin(roll);r,u=r*c+u*q,u*c-r*q
        v=s.v[0];v['cam']=p;v['rx']=r;v['ry']=u;v['rz']=f;F=s.h*s.ss/2/math.tan(math.radians(fov)/2);v['fx']=v['fy']=F;v['cx']=(s.w/2+cx)*s.ss;v['cy']=(s.h/2+cy)*s.ss;v['nearz']=.05;s.campos=p;s.camf=f;s._auto=(p+f*min(12,np.linalg.norm(np.array(tgt,float)-p)));s.fov=fov
        if not getattr(s,'_sc',False):v['sc']=s._auto
    def project(s,p):
        """world point -> (x,y,depth) in 1920x1080 pixels (depth<=0 means behind camera)"""
        v=s.v[0];q=np.array(p,float)-v['cam'];z=float(q@v['rz']);zz=z if abs(z)>1e-6 else 1e-6
        return (float(v['cx']+v['fx']*(q@v['rx'])/zz)/s.ss,float(v['cy']-v['fy']*(q@v['ry'])/zz)/s.ss,z)
    def light(s,sun=(-.5,.8,.45),sunc=(1.04,1.0,.94),shade=(.52,.47,.70),rim=.0,rimc=(1,1,1),shadow=1.,center=None,radius=14.,spec=.75):
        """sun=direction TO the sun. shade=multiplier in shadow. center/radius=area covered by crisp shadows (default: around the camera target)."""
        v=s.v[0];v['sun']=np.array(sun)/np.linalg.norm(sun);v['sunc']=sunc;v['shadec']=shade;v['rim']=rim;v['rimc']=rimc;v['shadow']=shadow;v['sr']=radius;v['spec']=spec;s._sc=center is not None
        if center is not None:v['sc']=center
        elif hasattr(s,'_auto'):v['sc']=s._auto
    def skyc(s,top='#3aa0ff',hor='#ffe9c2',bot=None,sun=False,sund=(-.5,.25,-.8),sunsize=.09,sunc='#fff6cf',pow=.55,glow=.4):
        v=s.v[0];v['skyt']=rgb(top);v['skyh']=rgb(hor);v['skyb']=rgb(bot or hor);v['sunpos_on']=float(sun);v['sund']=np.array(sund)/np.linalg.norm(sund);v['sunsz']=sunsize;v['sundc']=rgb(sunc);v['skypow']=pow;v['pad'][1]=glow
    def fog(s,col='#ffe9c2',dist=400.,amt=1.):v=s.v[0];v['fogc']=rgb(col);v['fogd']=1/dist;v['fogp']=amt
    def toon(s,ink=INK,inkdist=60.,inkw=1.3,ht=1.,cell=7,lo=-.02,hi=.42):
        """inkw: line half-width px; inkdist: ink fades with distance; ht=0 disables halftone; cell = dot pitch px"""
        v=s.v[0];v['ink']=rgb(ink);v['inkd']=inkdist;v['inkr']=inkw*s.ss*.75;v['ht']=ht;v['htcell']=cell*s.ss;v['nlo']=lo;v['nhi']=hi
    def draw(s,m,M=I4,a='#ffffff',b='#222222',c='#ffffff',tex=-1,flags=0,alpha=1.,id=None):
        """a,b,c fill the mesh's 'A','B','C' colour slots. id: same id = no outline between parts"""
        if s.n>=len(s.inst):s.inst=np.concatenate([s.inst,np.zeros(20000,INST)])
        q=s.inst[s.n];q['mesh']=m;q['tex']=tex;q['flags']=flags|(TRANS|NOSHADOW if alpha<1 else 0);q['ta']=u32(a);q['tb']=u32(b);q['tc']=u32(c);q['alpha']=alpha;q['M']=np.asarray(M)[:3,:4].reshape(-1)
        if id is None:s.oid=s.oid%254+1;id=s.oid
        q['id']=id;s.n+=1;s.used=True
    def tube(s,pts,r,col,M=None,id=None,flags=0,alpha=1.,round_=True):
        """smooth limb/rope/ribbon of smoke through pts (list of xyz), r scalar or per-point radii"""
        P=np.array(pts,float);Rr=np.full(len(P),float(r)) if np.isscalar(r) else np.array(r,float);n=s.TR-4 if round_ else s.TR
        if M is not None:P=P@M[:3,:3].T+M[:3,3]
        if len(P)==2:q=np.linspace(0,1,n)[:,None];C=P[0]+(P[1]-P[0])*q;rr=Rr[0]+(Rr[1]-Rr[0])*q[:,0]
        else:
            seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)+1e-9)];x=np.linspace(0,seg[-1],n);k=np.clip(np.searchsorted(seg,x,side='right')-1,0,len(P)-2);h=(seg[k+1]-seg[k])[:,None];u=((x-seg[k])[:,None])/h
            mm=np.zeros_like(P);mm[1:-1]=(P[2:]-P[:-2])/(seg[2:]-seg[:-2])[:,None];mm[0]=(P[1]-P[0])/(seg[1]-seg[0]);mm[-1]=(P[-1]-P[-2])/(seg[-1]-seg[-2])
            C=(2*u**3-3*u**2+1)*P[k]+(u**3-2*u**2+u)*h*mm[k]+(-2*u**3+3*u**2)*P[k+1]+(u**3-u**2)*h*mm[k+1];rr=np.interp(x,seg,Rr)
        D=np.gradient(C,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9
        if round_:
            C=np.vstack([C[0]-D[0]*rr[0]*.95,C[0]-D[0]*rr[0]*.6,C,C[-1]+D[-1]*rr[-1]*.6,C[-1]+D[-1]*rr[-1]*.95]);rr=np.r_[rr[0]*.2,rr[0]*.78,rr,rr[-1]*.78,rr[-1]*.2];D=np.vstack([D[0],D[0],D,D[-1],D[-1]])
        ref=np.array([0,1,0.]) if abs(D[len(D)//2][1])<.9 else np.array([1.,0,0]);U=np.cross(D,ref);U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9;Wv=np.cross(D,U)
        N=U[:,None]*s.ca[None,:,None]+Wv[:,None]*s.sa[None,:,None];Vv=C[:,None]+N*rr[:,None,None];n=s.TR
        if s.tubes>=len(s.pool):
            f=[]
            for i in range(n-1):
                for j in range(s.TS):a,b=i*s.TS+j,i*s.TS+(j+1)%s.TS;f+=[(a,b,b+s.TS),(a,b+s.TS,a+s.TS)]
            for j in range(1,s.TS-1):f.append((0,j+1,j));o=(n-1)*s.TS;f.append((o,o+j,o+j+1))
            f=np.array(f,np.int32);z=np.zeros((n*s.TS,3),np.float32);s.pool.append(L.t_mesh(n*s.TS,z,z,np.zeros((n*s.TS,2),np.float32),len(f),f,np.zeros(len(f),np.uint32),np.zeros(len(f),np.uint8)))
        m=s.pool[s.tubes];s.tubes+=1;L.t_mesh_update(m,np.ascontiguousarray(Vv.reshape(-1,3).astype(np.float32)),np.ascontiguousarray(N.reshape(-1,3).astype(np.float32)));s.draw(m,I4,col,flags=flags,alpha=alpha,id=id)
    def render(s,bloom=.9):
        sky=None
        if s.sky is not None:s._sky=np.ascontiguousarray(s.sky);sky=s._sky.ctypes.data
        s.v[0]['pad'][0]=1.
        L.t_render(s.v.ctypes.data,s.n,s.inst.ctypes.data,sky,s.buf.ctypes.data,s.glow.ctypes.data,s.ss)
        if bloom>0 and s.glow.any():
            import cv2
            q=cv2.resize(s.buf,(s.w//4,s.h//4),interpolation=cv2.INTER_AREA);g=cv2.resize(s.glow,(s.w//4,s.h//4),interpolation=cv2.INTER_AREA);q=cv2.multiply(q,cv2.merge([g,g,g,g]),scale=1/255)
            b=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),5),.75,cv2.GaussianBlur(q,(0,0),18),.85,0);b=cv2.resize(b,(s.w,s.h),interpolation=cv2.INTER_LINEAR);cv2.addWeighted(s.buf,1,b,bloom,0,dst=s.buf);s.buf[...,3]=255
        return s.buf
# ================= F1 CAR =================
def _ring(w,yb,yt,top=1.,bot=1.,x=0.,z=0.,n=3.,k=20):
    o=[]
    for j in range(k):
        a=2*math.pi*j/k;c,s_=math.cos(a),math.sin(a);yy=(math.copysign(abs(s_)**(2/n),s_)+1)/2;tw=lerp(bot,top,yy);o.append((x,yb+(yt-yb)*yy,z-w*tw*math.copysign(abs(c)**(2/n),c)))
    return o
def _car_body(b):
    st=[(3.02,.05,.22,.30,.9,1),(2.95,.12,.18,.34,.9,1),(2.6,.17,.17,.42,.85,1),(2.1,.22,.17,.52,.8,1),(1.5,.29,.17,.62,.75,1),(1.0,.36,.16,.70,.72,1),(.72,.42,.15,.74,.74,1)]
    b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],lambda i,j:'A' if i>0 or 1 else 'B',GLOSS,caps=(0,1))
    st=[(.72,.42,.15,.74,.74,1),(.3,.46,.15,.72,.8,1),(-.15,.47,.15,.74,.8,1),(-.42,.46,.15,.80,.7,1)]
    b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],'A',GLOSS,caps=(0,0))
    st=[(-.42,.46,.15,1.12,.34,1),(-.75,.46,.15,1.14,.28,1),(-1.2,.42,.15,1.02,.2,1),(-1.7,.33,.16,.84,.18,1),(-2.2,.22,.18,.62,.3,1),(-2.55,.12,.2,.46,.5,1)]
    b.loft([_ring(w,yb,yt,tp,bt,x) for x,w,yb,yt,tp,bt in st][::-1],lambda i,j:'B' if i<2 else 'A',GLOSS)
    # shark fin
    b.extrude([(-.8,1.05),(-1.5,1.1),(-2.35,1.0),(-2.35,.55),(-1.4,.8)][::-1],.03,T(0,0,-.015),'B',GLOSS)
    # airbox mouth + cockpit hole
    b.lathe([(0,0),(.13,0),(.105,.01),(0,.012)],16,'#0d0b12',MATTE,T(-.415,1.0,0)@RZ(-math.pi/2)@S(1,1,.9))
    b.loft([[(x,.755+.012*(x<-.1),z) for x,z in [(q*.42+.12,p*.27) for q,p in [(math.cos(a),math.sin(a)) for a in [2*math.pi*j/20 for j in range(20)]]]],[(x,.70,z) for x,z in [(q*.42+.12,p*.25) for q,p in [(math.cos(a),math.sin(a)) for a in [2*math.pi*j/20 for j in range(20)]]]]][::-1],'#0d0b12',MATTE)
    # sidepods
    for sgn in(-1,1):
        st=[(.52,.16,.40,.60,1,.9,.60),(.45,.24,.30,.66,1,.75,.62),(.1,.29,.22,.66,.95,.6,.63),(-.5,.28,.19,.60,.9,.62,.60),(-1.1,.22,.17,.46,.85,.8,.50),(-1.7,.13,.16,.32,.8,1,.38)]
        rr=[_ring(w,yb,yt,tp,bt,x,sgn*z) for x,w,yb,yt,tp,bt,z in st][::-1]
        b.loft(rr,lambda i,j:'B' if i<1 else 'A',GLOSS);b.loft([_ring(.20,.36,.62,1,.8,.505,sgn*.61),_ring(.20,.36,.62,1,.8,.515,sgn*.61)],'#0d0b12',MATTE)
        b.box(1.25,.05,.02,T(-.25,.56,sgn*.905)@RZ(.05),'C')
        # mirrors
        b.box(.07,.09,.2,T(.52,.86,sgn*.55),'B',GLOSS,.02);b.tube([(.5,.83,sgn*.48),(.45,.70,sgn*.33)],.012,'#17131c')
        # suspension
        for (x0,y0,x1,y1) in [(1.55,.5,1.72,.55),(1.95,.42,1.86,.5),(1.55,.27,1.72,.32),(1.95,.25,1.86,.32)]:b.tube([(x0,y0,sgn*.2),(x1,y1,sgn*.72)],.022,'#23202a',seg=6)
        for (x0,y0,x1,y1) in [(-1.35,.5,-1.72,.55),(-2.0,.42,-1.86,.5),(-1.35,.27,-1.72,.32),(-2.0,.25,-1.86,.32)]:b.tube([(x0,y0,sgn*.2),(x1,y1,sgn*.68)],.026,'#23202a',seg=6)
        # front wing endplate, rear endplate
        b.extrude([(2.62,.07),(3.12,.07),(3.12,.17),(2.9,.36),(2.58,.38)],.03,T(0,0,sgn*.93-.015),'B',GLOSS)
        b.extrude([(-2.98,.52),(-2.42,.52),(-2.36,.78),(-2.4,1.12),(-2.98,1.16)],.04,T(0,0,sgn*.62-.02),'B',GLOSS)
        b.box(.5,.04,.02,T(-2.7,1.02,sgn*.645),'C')
    # floor
    fl=[(1.0,-.38),(.75,-.72),(-1.35,-.78),(-1.45,-.55),(-2.3,-.5),(-2.3,.5),(-1.45,.55),(-1.35,.78),(.75,.72),(1.0,.38)]
    b.extrude([(x,-z) for x,z in fl][::-1],.05,T(0,.08,0)@RX(-math.pi/2),'#17151d',MATTE)
    b.box(.45,.18,.7,T(-2.42,.2,0),'#17151d',MATTE)
    # front wing elements
    for k,(x,y,c,ang,sp) in enumerate([(2.95,.10,.30,-.06,1.84),(2.78,.16,.2,-.28,1.8),(2.66,.24,.17,-.5,1.76)]):b.box(c,.025,sp,T(x,y,0)@RZ(ang),['#17151d','A','C'][k],GLOSS)
    # rear wing
    b.box(.34,.035,1.22,T(-2.62,1.0,0)@RZ(-.14),'B',GLOSS);b.box(.2,.03,1.22,T(-2.84,1.09,0)@RZ(-.5),'C',GLOSS);b.box(.22,.03,1.2,T(-2.62,.6,0)@RZ(-.2),'#17151d')
    b.box(.12,.45,.05,T(-2.6,.76,0),'#23202a');b.box(.1,.1,.14,T(-2.66,.36,0),'#2b0d10')
    # halo
    h=[(-.36,.92,-.29),(-.1,1.0,-.30),(.25,1.03,-.26),(.52,1.02,-.12),(.60,1.02,0),(.52,1.02,.12),(.25,1.03,.26),(-.1,1.0,.30),(-.36,.92,.29)];b.tube(h,.036,'#17151d',GLOSS,seg=8);b.tube([(.6,1.02,0),(.74,.72,0)],.028,'#17151d',GLOSS)
    b.box(.12,.05,.1,T(-.55,1.19,0),'C')
def _wheel(b,w):
    r=.43;p=[(0,-w/2+.03),(.25,-w/2+.03),(.27,-w/2),(.33,-w/2),(.36,-w/2),(r-.03,-w/2+.01),(r,-w/2+.05),(r,w/2-.05),(r-.03,w/2-.01),(.36,w/2),(.33,w/2),(.27,w/2),(.25,w/2-.03),(0,w/2-.03)]
    c=['B','#2b2933','#1d1b24','C','#1d1b24','#1d1b24','#25232d','#1d1b24','#1d1b24','C','#1d1b24','#2b2933','B'];b.lathe(p,28,c,0,RX(math.pi/2))
    for s_ in(-1,1):
        for k in range(5):b.box(.05,.16,.02,RZ(k*2*math.pi/5)@T(0,.14,s_*(w/2-.025)),'#d9dbe2');
        b.cyl(.05,.03,T(0,0,s_*(w/2-.02))@RX(math.pi/2),'#d9dbe2',seg=8)
def _helmet(b):
    # centre origin, faces +x, radius ~.17 : shell A, visor strip separate, chin bar, vents, stripe B
    n=36;P=[]
    prof=[(0,-.16),(.10,-.165),(.135,-.13),(.155,-.06),(.165,.02),(.155,.09),(.12,.145),(.06,.175),(0,.18)]
    secs=[]
    for r,y in prof[1:-1]:
        ring=[]
        for j in range(n):
            a=2*math.pi*j/n;c,s_=math.cos(a),math.sin(a);fx=1.18 if c>0 else 1.08;chin=.035*max(0,c)**2*(1 if y<-.02 else .3);ring.append((r*c*fx+chin,y,-r*s_))
        secs.append(ring)
    def colr(i,j):
        a=(j+.5)/n*360;f=min(a,360-a);return 'C' if (i==3 or i==4) and 100<f<150 else 'A'
    b.loft(secs,colr,GLOSS,flip=False)
    b.box(.05,.035,.14,T(.2,-.10,0),'B',0,.01);b.box(.16,.02,.035,T(-.02,.178,0),'B',0,.006)
def _visor(b):
    n=26;secs=[]
    for y,r in [(-.035,.166),(.0,.171),(.04,.169),(.075,.163)]:
        ring=[]
        for j in range(n+1):
            a=math.radians(-78+156*j/n);c,s_=math.cos(a),math.sin(a);ring.append((r*c*1.18+.02*max(0,c)**2+.006,y,-r*s_*1.03))
        secs.append(ring)
    b.loft(secs,lambda i,j:'B' if (i==1 and 15<=j<=19) or (i==2 and 16<=j<=20) else 'A',0,caps=(0,0),closed=False);b.loft(secs,'A',GLOSS,caps=(0,0),closed=False,flip=True)
def helmet(r,M,shell='#1b1b20',trim='#2b2b33',stripe=None,visor='#0c0c12',glint='#7fe9ff',vopen=0.,id=None,scale=1.):
    """crash helmet facing +x, centre origin. Robert = defaults (matte black)."""
    M=M@S(scale);r.draw(mesh('helmet',_helmet),M,shell,trim,stripe or shell,id=id,flags=MATTEI if shell=='#1b1b20' else 0);r.draw(mesh('visor',_visor),M@T(0,.02,0)@RZ(vopen)@T(0,-.02,0),visor,glint,id=id)
TEAMS={'FER':('#e0202a','#17151d','#fff4df'),'MER':('#d3d9df','#1f2a2e','#12c6b4'),'RBR':('#1b2350','#e0303a','#ffc21a'),'MCL':('#ff7a1a','#17151d','#2ec4ff'),'AST':('#0f6b5c','#0a3d36','#c8f04a'),'ALP':('#2f7bff','#ff6fb1','#ffffff'),'WIL':('#2347d8','#0d1b4c','#7fd3ff'),'RBU':('#f2f4f8','#2036c9','#e0303a'),'HAA':('#f1f1f1','#24222b','#e0303a'),'AUD':('#c9ccd4','#1b1b20','#ff3b2f'),'CAD':('#23222b','#cfd3dc','#ffffff'),'SAF':('#ffffff','#17151d','#ffc21a')}
TYRE={'soft':'#ff2b2b','med':'#ffd21a','hard':'#ffffff','inter':'#2bd45a','wet':'#2f7bff','none':'#2b2933'}
HELM={'PAT':dict(),'VER':dict(shell='#f4f4f4',trim='#1b2350',stripe='#e0303a',visor='#20202a',glint='#ffc21a'),'ANT':dict(shell='#12c6b4',trim='#ffffff',stripe='#e8252b',visor='#20202a',glint='#ffffff'),'HAM':dict(shell='#ffd21a',trim='#7c4dff',stripe='#ffffff',visor='#20202a',glint='#ffffff'),'LEC':dict(shell='#ffffff',trim='#e8252b',stripe='#e8252b',visor='#20202a',glint='#ffffff'),'BEA':dict(shell='#7fd3ff',trim='#ffffff',stripe='#ff5d8f',visor='#20202a',glint='#ffffff')}
def _numtex(txt,fg,bg=None):
    k=('n',txt,fg)
    if k not in _cache:
        import skia
        a=np.zeros((256,512,4),np.uint8);c=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType).getCanvas();f=skia.Font(skia.Typeface.MakeFromFile(ROOT+'/fonts/archivo-black-latin-400-normal.ttf'),220);w=f.measureText(txt);f.setSize(220*min(1,480/w));w=f.measureText(txt);c.drawString(txt,256-w/2,128+80*min(1,480/w),f,skia.Paint(Color=skia.Color(*[int(x*255) for x in rgb(fg)]),AntiAlias=True));_cache[k]=tex_from(a)
    return _cache[k]
def car(r,M,team='FER',num=None,dist=0.,steer=0.,tyre='soft',driver='PAT',brake=0.,body_only=False,cols=None,wheels=(1,1,1,1),numcol=None,lift=0.,flags=0):
    """F1 car, origin on the ground at its centre, ~6 m long, 1.9 wide, facing +x. dist (m travelled) spins wheels. driver key in HELM or None. cols overrides (body,secondary,accent)."""
    A,B,C=cols or TEAMS[team];r.oid=r.oid%200+1;i=r.oid+40;r.draw(mesh('carbody',_car_body),M@T(0,.03+lift,0),A,B,C,id=i,flags=flags)
    if brake>0:r.draw(mesh('lamp',lambda b:b.box(.05,.09,.12,None,'A',EMIS)),M@T(-2.73,.39+lift,0),mixc('#4a1010','#ff2a1a',brake),id=i)
    if num:
        t=_numtex(str(num),numcol or C)
        if 'numq' not in _cache:mesh('numq',lambda b:b.quad(1,.5))
        r.draw(_cache['numq'],M@T(1.55,.68+lift,0)@RY(math.pi/2)@RX(-math.pi/2+.13)@S(.62),tex=t,flags=NOSHADOW|NOINKI,id=i)
        for sg in(-1,1):r.draw(_cache['numq'],M@T(-1.45,.93+lift,sg*.022)@(I4 if sg>0 else RY(math.pi))@S(.62),tex=t,flags=NOSHADOW|NOINKI,id=i)
    tc=TYRE.get(tyre,tyre);rim=mixc(B,'#30303a',.5)
    for k,(x,z,w) in enumerate([(1.8,.80,.34),(1.8,-.80,.34),(-1.8,.76,.42),(-1.8,-.76,.42)]):
        if wheels[k]:r.draw(mesh('wheelF' if k<2 else 'wheelR',(lambda b:_wheel(b,.34)) if k<2 else (lambda b:_wheel(b,.42))),M@T(x,.43,z)@RY(steer if k<2 else 0)@RZ(-dist/.43),'#ffffff',rim,tc,id=i+1+k,flags=flags)
    if driver:helmet(r,M@T(.02,.98+lift,0),**HELM[driver],id=i+6,scale=1.02)
def safety_car(r,M,dist=0.,t=0.):
    def f(b):
        b.loft([_ring(w,yb,yt,tp,1,x,0,4) for x,w,yb,yt,tp in [(-2.3,.8,.3,.8,.9),(-2.1,.92,.22,.95,.9),(-.6,.95,.2,.98,.92),(.9,.95,.2,.92,.92),(1.9,.9,.22,.78,.9),(2.25,.75,.3,.62,.9)]],'A',GLOSS);b.loft([_ring(w,yb,yt,tp,1,x,0,3.4) for x,w,yb,yt,tp in [(-1.7,.7,.9,.96,.9),(-1.1,.8,.9,1.34,.78),(.0,.8,.9,1.38,.78),(.95,.76,.88,.94,.9)]],'#1b1b24',GLOSS);b.box(.2,.05,1.3,T(-2.2,1.12,0),'B');b.box(4.4,.1,.02,T(0,.55,.955),'C');b.box(4.4,.1,.02,T(0,.55,-.955),'C')
    r.draw(mesh('scar',f),M,'#ffffff','#17151d',YEL);r.draw(mesh('scbar',lambda b:b.box(.2,.12,.9,None,'#30303a',0,.03)),M@T(-.35,1.44,0))
    for k in(-1,1):on=(int(t*5)+(k>0))%2;r.draw(mesh('sclamp',lambda b:b.box(.22,.15,.36,None,'A',EMIS,.03)),M@T(-.35,1.47,k*.24),ORANGE if on else '#6b3a10')
    for x in(1.45,-1.45):
        for z in(.82,-.82):r.draw(mesh('wheelF'),M@T(x,.36,z)@S(.84)@RZ(-dist/.36),'#fff','#c9ccd4','#2b2933')
# ================= FIGURES =================
def _torso(b):
    # hip y=0 to neck y=.60, faces +x ; slot A jacket, B trousers band
    st=[(.0,.135,.17),(.08,.14,.175),(.2,.135,.165),(.34,.15,.19),(.46,.155,.215),(.54,.125,.19),(.59,.07,.10),(.62,.05,.06)]
    b.loft([[(dx*math.copysign(abs(math.cos(a))**.8,math.cos(a)),y,-dz*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in [2*math.pi*j/20 for j in range(20)]] for y,dx,dz in st],lambda i,j:'B' if i<1 else 'A')
def _bib(b):
    st=[(.075,.14,.175),(.2,.135,.165),(.34,.15,.19),(.46,.155,.215),(.54,.125,.19),(.585,.075,.105)];g=[]
    for y,dx,dz in st[::-1]:g.append([((dx+.006)*math.copysign(abs(math.cos(a))**.8,math.cos(a)),y,-(dz+.006)*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.radians(np.linspace(62,-62,13))][::-1])
    b.patch([row[::-1] for row in g])
def _back(b):
    st=[(.075,.14,.175),(.2,.135,.165),(.34,.15,.19),(.46,.155,.215),(.54,.125,.19)];g=[]
    for y,dx,dz in st[::-1]:g.append([((dx+.006)*math.copysign(abs(math.cos(a))**.8,math.cos(a)),y,-(dz+.006)*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.radians(np.linspace(180+58,180-58,13))])
    b.patch(g)
def _head(b):
    st=[(-.15,.05,.05),(-.13,.09,.085),(-.08,.125,.115),(0,.14,.132),(.08,.135,.13),(.14,.105,.10),(.175,.05,.05)]
    b.loft([[(dx*math.cos(a),y,-dz*math.sin(a)) for a in [2*math.pi*j/20 for j in range(20)]] for y,dx,dz in st],'A')
    for s_ in(-1,1):b.sphere(.03,T(-.01,-.01,s_*.135)@S(1,1.3,.6),'A',seg=10,rings=6)
def _face(b):
    g=[]
    for y in np.linspace(.12,-.13,9):
        dx=np.interp(y,[-.15,-.13,-.08,0,.08,.14],[.05,.09,.125,.14,.135,.105])+.004;dz=np.interp(y,[-.15,-.13,-.08,0,.08,.14],[.05,.085,.115,.132,.13,.10])+.004;g.append([(dx*math.cos(a),y,-dz*math.sin(a)) for a in np.radians(np.linspace(70,-70,13))])
    b.patch([row for row in g])
def _hair(kind):
    def f(b):
        cut={'short':.05,'bald':9,'side':.02,'long':-.06,'puff':.03}[kind]
        if kind=='bald':b.box(.001,.001,.001);return
        st=[(cut,.150,.143),(.09,.150,.146),(.15,.125,.12),(.19,.07,.07),(.2,.01,.01)];p=.02 if kind=='puff' else 0
        def ring(y,dx,dz):
            o=[]
            for a in [2*math.pi*j/20 for j in range(20)]:
                c=math.cos(a);front=max(0,c)**(1.1 if kind=='long' else 2);yy=y+(front*(.15 if kind=='long' else .07) if y<.09 else 0)-(max(0,-c)*.07 if y<.09 else 0);o.append(((dx+p)*c,yy+p,-(dz+p)*math.sin(a)))
            return o
        b.loft([ring(*q) for q in st],'A')
    return f
def _shoe(b):b.loft([[(x,y,z) for x,y,z in [(q*math.cos(a)*(1 if math.cos(a)<0 else 1.75),h,-w*math.sin(a)) for a in [2*math.pi*j/14 for j in range(14)]]] for h,q,w in [(0,.055,.05),(.03,.062,.056),(.07,.05,.045),(.09,.03,.03)]],'A',GLOSS)
def _hand(b):b.sphere(.052,S(1.15,.85,.75),'A',seg=12,rings=8);b.sphere(.022,T(.02,.035,.0)@S(1.3,.9,.9),'A',seg=8,rings=6)
FACES={}
def facetex(mood='neutral',brow=INK):
    """moods: neutral happy grin shock angry sad sweat smug sleepy scream worried dead"""
    k=('f',mood,brow)
    if k in _cache:return _cache[k]
    import skia
    a=np.zeros((256,384,4),np.uint8);c=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType).getCanvas();P=lambda col,w=0:skia.Paint(Color=skia.Color(*[int(x*255) for x in rgb(col)]),AntiAlias=True,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
    ex=[132,252];ey=112;big={'shock':26,'scream':26,'worried':20,'grin':18}.get(mood,15)
    for i,x in enumerate(ex):
        if mood=='happy' or mood=='sleepy':p=skia.Path();s_=-1 if mood=='happy' else 1;p.moveTo(x-20,ey);p.quadTo(x,ey+s_*22,x+20,ey);c.drawPath(p,P(INK,8))
        elif mood=='dead':c.drawLine(x-14,ey-14,x+14,ey+14,P(INK,8));c.drawLine(x-14,ey+14,x+14,ey-14,P(INK,8))
        else:
            if big>17:c.drawOval(skia.Rect.MakeXYWH(x-big,ey-big*1.15,2*big,2.3*big),P('#ffffff'));c.drawOval(skia.Rect.MakeXYWH(x-big,ey-big*1.15,2*big,2.3*big),P(INK,5));c.drawCircle(x,ey,8 if mood in('shock','scream') else 10,P(INK))
            else:c.drawOval(skia.Rect.MakeXYWH(x-10,ey-14,20,28),P(INK));c.drawCircle(x+3,ey-6,4,P('#ffffff'))
        by=ey-38-(12 if big>20 else 0);d={'angry':14,'smug':6,'sad':-13,'worried':-12,'sweat':-10,'shock':-3,'scream':-8}.get(mood,0);sg=1 if i==0 else -1;c.drawLine(x-20,by-sg*d*(1 if 1 else 0)*(1) ,x+20,by+sg*d,P(brow,10))
    m=skia.Path();mx,my=192,188
    if mood in('happy','smug','neutral'):o={'happy':26,'smug':12,'neutral':3}[mood];m.moveTo(mx-30,my);m.quadTo(mx+(14 if mood=='smug' else 0),my+o,mx+30,my-(8 if mood=='smug' else 0));c.drawPath(m,P(INK,8))
    elif mood=='grin':m.moveTo(mx-62,my-18);m.quadTo(mx,my+66,mx+62,my-18);m.close();c.drawPath(m,P('#ffffff'));c.drawPath(m,P(INK,7));c.drawLine(mx-50,my+2,mx+50,my+2,P(INK,4))
    elif mood in('shock',):c.drawOval(skia.Rect.MakeXYWH(mx-16,my-18,32,40),P('#7a1f2b'));c.drawOval(skia.Rect.MakeXYWH(mx-16,my-18,32,40),P(INK,6))
    elif mood=='scream':c.drawOval(skia.Rect.MakeXYWH(mx-36,my-34,72,78),P('#7a1f2b'));c.drawOval(skia.Rect.MakeXYWH(mx-36,my-34,72,78),P(INK,7));c.drawOval(skia.Rect.MakeXYWH(mx-20,my+16,40,22),P('#ff7a8a'))
    elif mood in('sweat','worried'):m.moveTo(mx-34,my+6);m.quadTo(mx-17,my-12,mx,my+4);m.quadTo(mx+17,my+18,mx+34,my+2);c.drawPath(m,P(INK,8))
    else:m.moveTo(mx-28,my+10);m.quadTo(mx,my-14,mx+28,my+10);c.drawPath(m,P(INK,8))
    if mood in('sweat','worried','scream'):
        for x,y in [(322,70),(64,88),(300,150)]:q=skia.Path();q.moveTo(x,y-18);q.cubicTo(x+16,y+4,x+10,y+16,x,y+16);q.cubicTo(x-10,y+16,x-16,y+4,x,y-18);c.drawPath(q,P('#7fd3ff'));c.drawPath(q,P(INK,3))
    _cache[k]=tex_from(a);return _cache[k]
def bibtex(kind,c1='#e8252b',c2='#ffffff'):
    """front-of-torso art: tux suit race team shirt"""
    k=('b',kind,c1,c2)
    if k in _cache:return _cache[k]
    import skia
    a=np.zeros((256,256,4),np.uint8);c=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType).getCanvas();P=lambda col,w=0:skia.Paint(Color=skia.Color(*[int(x*255) for x in rgb(col)]),AntiAlias=True,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
    def poly(pts,col,w=0):
        p=skia.Path();p.moveTo(*pts[0]);[p.lineTo(*q) for q in pts[1:]];p.close();c.drawPath(p,P(col,w))
    if kind in('tux','suit'):
        poly([(70,0),(186,0),(134,190),(122,190)],'#ffffff');poly([(70,0),(40,20),(60,60),(44,74),(122,196),(128,186)],mixc(c1,'#ffffff',.22 if kind=='tux' else .12));poly([(186,0),(216,20),(196,60),(212,74),(134,196),(128,186)],mixc(c1,'#ffffff',.22 if kind=='tux' else .12))
        c.drawPath((lambda p:(p.moveTo(70,0),p.lineTo(126,190),p.moveTo(186,0),p.lineTo(130,190),p)[-1])(skia.Path()),P(INK,4))
        if kind=='tux':poly([(128,20),(92,2),(92,40)],c2);poly([(128,20),(164,2),(164,40)],c2);c.drawCircle(128,21,9,P(c2));[c.drawCircle(128,y,5,P(INK)) for y in(70,104,138)]
        else:poly([(118,6),(138,6),(146,30),(138,150),(128,170),(118,150),(110,30)],c2)
        [c.drawCircle(128,y,6,P(mixc(c1,'#ffffff',.4))) for y in(212,)]
    elif kind=='race':
        poly([(96,0),(160,0),(150,26),(106,26)],INK);c.drawLine(128,26,128,256,P(INK,4));poly([(0,60),(0,100),(256,100),(256,60)],c2);poly([(30,114),(100,114),(100,140),(30,140)],'#ffffff');poly([(156,114),(226,114),(226,140),(156,140)],c1 if c1!='#e8252b' else YEL);c.drawRect(skia.Rect.MakeXYWH(0,232,256,24),P(INK))
    elif kind=='team':
        poly([(92,0),(164,0),(128,46)],mixc(c1,'#000000',.25));c.drawLine(128,40,128,120,P(INK,4));poly([(0,150),(0,170),(256,170),(256,150)],c2);poly([(150,84),(214,84),(214,112),(150,112)],'#ffffff')
    _cache[k]=tex_from(a);return _cache[k]
SKIN=['#f2c39b','#c98a5e','#8a5a3b','#ffd9bd','#e0a878']
def _ik(a,b,l1,l2,pole):
    a,b,p=np.array(a,float),np.array(b,float),np.array(pole,float);d=b-a;D=np.linalg.norm(d)+1e-9;m=min(D,(l1+l2)*.999);u=d/D;x=(l1*l1-l2*l2+m*m)/(2*m);h=math.sqrt(max(0,l1*l1-x*x));p=p-u*np.dot(p,u);n=np.linalg.norm(p);p=p/n if n>1e-6 else np.array([0,1.,0]);return a+u*x+p*h,a+u*m
def fig(r,M,outfit='suit',c1='#2b2f45',c2='#e8252b',legs=None,skin=0,hair='short',hairc='#3a2618',mood='neutral',head=None,hr=(0,0,0),lean=(0,0,0),hip=None,hands=None,feet=None,shoe='#17131c',headset=False,glove=None,elbow=None,knee=None,hscale=1.42,backtex=None,sq=1.):
    """Toy figure ~1.75 m, origin between the feet, facing +x (left hand side is -z).
    outfit tux|suit|race|team|None, c1 main colour, c2 accent. head=None -> face with `mood`; head='PAT' etc -> crash helmet from HELM, or dict of helmet() colours.
    hr=(yaw,pitch,roll) head turn in radians (yaw+ = its left, pitch+ = up). lean=(forward,side,twist) torso. hip=(x,y,z) default (0,.74,0).
    hands=((lx,ly,lz),(rx,ry,rz)) targets in local metres (left z<0, right z>0). feet same. sq squash/stretch. Returns dict of world matrices: head, handL, handR, torso."""
    r.oid=r.oid%150+1;i=r.oid+90;sk=SKIN[skin] if isinstance(skin,int) else skin;legs=legs or (dark(c1,.25) if outfit!='race' else c1);hx,hy,hz=hip or (0,.74,0);M=M@S(1/math.sqrt(sq),sq,1/math.sqrt(sq))
    TM=M@T(hx,hy,hz)@RY(lean[2])@RZ(-lean[0])@RX(lean[1]);r.draw(mesh('torso',_torso),TM,c1,legs,c2,id=i)
    if outfit:r.draw(mesh('bib',_bib),TM,tex=bibtex(outfit,c1,c2),flags=NOINKI|NOSHADOW,id=i)
    if backtex is not None:r.draw(mesh('back',_back),TM,tex=backtex,flags=NOINKI|NOSHADOW,id=i)
    inv=np.linalg.inv(M);loc=inv@TM;feet=feet or ((.0,0,-.11),(.0,0,.11));hands=hands or ((.06,.70,-.34),(.06,.70,.34));out={'torso':TM};glove=glove or sk
    for k,sg in((0,-1),(1,1)):
        h=loc@np.array([0,.02,sg*.085,1.]);f=np.array(feet[k],float);an=f+np.array([-.01,.09,0]);kn,an2=_ik(h[:3],an,.355,.355,knee[k] if knee else (1,.1,sg*.15));r.tube([h[:3],h[:3]*.5+kn*.5,kn,kn*.5+an2*.5,an2],[.10,.096,.082,.07,.062],legs,M,id=i+1);sm_=M@T(*(f-[.0,0,0]))@RY(sg*-.12)
        r.draw(mesh('shoe',_shoe),sm_@S(1.45),shoe,id=i+2)
    for k,sg in((0,-1),(1,1)):
        s0=(loc@np.array([0,.50,sg*.19,1.]))[:3];hd=np.array(hands[k],float);el,hn=_ik(s0,hd,.30,.29,elbow[k] if elbow else (-.5,-.8,sg*.6));r.tube([s0,s0*.5+el*.5,el,el*.5+hn*.5,hn],[.078,.072,.064,.056,.05],c1,M,id=i+3);d=hn-el;HM=M@look(hn+d/np.linalg.norm(d)*.045,hn+d/np.linalg.norm(d)*.1);r.draw(mesh('hand',_hand),HM@S(1.2)@(S(1,1,-1) if sg<0 else I4),glove,id=i+4);out['handL' if k==0 else 'handR']=HM
    NM=TM@T(.01,.63,0);r.draw(mesh('neck',lambda b:b.cyl(.05,.12)),NM@T(0,.02,0),sk if head is None else '#2b2b33',id=i+5)
    HM=NM@T(0,.225,0)@RY(hr[0])@RZ(hr[1])@RX(hr[2])@S(hscale);out['head']=HM
    if head is not None:helmet(r,HM@S(1.02),**(HELM[head] if isinstance(head,str) else head),id=i+6)
    else:
        r.draw(mesh('head',_head),HM,sk,id=i+6);r.draw(mesh('face',_face),HM,tex=facetex(mood,hairc if hair!='bald' else INK),flags=NOINKI|NOSHADOW,id=i+6);r.draw(mesh('hair_'+hair,_hair(hair)),HM,hairc,id=i+7)
    if headset:
        def hs(b):
            b.tube([(0,.21*math.sin(q)+.0,.172*math.cos(q)) for q in np.linspace(0,math.pi,15)],.015,'#24222b');[b.cyl(.058,.05,T(0,-.01,z)@RX(math.pi/2),'A',0,14) for z in(-.16,.16)];b.tube([(0,-.04,-.17),(.1,-.11,-.15),(.175,-.115,-.06)],.009,'#24222b');b.sphere(.02,T(.18,-.115,-.05),'#24222b',0,8,6)
        r.draw(mesh('headset',hs),HM,headset if isinstance(headset,str) else RED,id=i+8)
    return out
def rob(r,M,suit='tux',**k):
    """Robert: matte black helmet always. suit 'tux' (dinner jacket) or 'race' (red overalls)."""
    if suit=='tux':a=dict(outfit='tux',c1='#22222b',c2=RED,legs='#1b1b23',glove='#f4f0e6')
    else:a=dict(outfit='race',c1=RED,c2='#fff4df',legs=RED,glove='#1b1b20',shoe='#17131c')
    a.update(k);return fig(r,M,head='PAT',**a)
def walk(t,speed=1.4,stride=.62,bob=.03):
    """walk cycle kwargs for fig: returns (dist, dict(feet,hands,hip))"""
    d=t*speed;ph=d/stride*math.pi;f=[]
    for k in(0,1):
        a=ph+k*math.pi;x=math.cos(a)*stride*.5;y=max(0,math.sin(a))*.14;f.append((x,y,(-.1,.1)[k]))
    return d,dict(feet=f,hands=((math.cos(ph+math.pi)*.26+.04,.74,-.32),(math.cos(ph)*.26+.04,.74,.32)),hip=(0,.72+abs(math.sin(ph))*bob,0))
def sit(h=.48):
    """seated pose kwargs, seat height h"""
    return dict(hip=(0,h+.06,0),feet=((.42,0,-.14),(.42,0,.14)),knee=((.3,1,-.1),(.3,1,.1)))
# ================= TRACKS =================
class Track:
    """Real circuit outline (f1-circuits). t=Track('jp-1962'); t.at(s)->(x,z,heading), t.M(s,lane=0) car matrix (lane + = right of travel), t.len metres. draw(r,s,...) draws the stretch around s."""
    def __init__(s,key,width=13.,scale=1.,rev=False,elev=0.,origin=0.):
        g=json.load(open(ROOT+f'/f1-circuits/circuits/{key}.geojson'))['features'][0]['geometry']['coordinates'];P=np.array(g,float)[:,:2];la=math.radians(P[:,1].mean());X=(P[:,0]-P[:,0].mean())*111320*math.cos(la);Y=(P[:,1]-P[:,1].mean())*110540;Q=np.c_[X,-Y]*scale
        if np.allclose(Q[0],Q[-1],atol=1):Q=Q[:-1]
        if rev:Q=Q[::-1]
        n=len(Q);d=np.linalg.norm(np.roll(Q,-1,0)-Q,axis=1);c=np.r_[0,np.cumsum(d)];Le=c[-1];m=int(Le/4);x=np.arange(m)*Le/m;C=np.c_[np.interp(x,c,np.r_[Q[:,0],Q[0,0]]),np.interp(x,c,np.r_[Q[:,1],Q[0,1]])]
        for _ in range(3):k=np.hanning(9);k/=k.sum();C=np.stack([np.convolve(np.r_[C[-4:,j],C[:,j],C[:4,j]],k,'valid') for j in(0,1)],1)
        d=np.linalg.norm(np.roll(C,-1,0)-C,axis=1);s.c=np.r_[0,np.cumsum(d)];s.len=s.c[-1];s.C=np.vstack([C,C[0]]);s.w=width;s.elev=elev;s.key=key+str(rev)+str(width);s.off=origin
        D=np.roll(C,-1,0)-np.roll(C,1,0);h=np.unwrap(np.arctan2(-D[:,1],D[:,0]));s.h=np.r_[h,h[0]+round((h[-1]-h[0])/(2*math.pi))*2*math.pi];s.k=np.gradient(s.h,s.c);s.ch={}
    def y(s,q):return s.elev*math.sin(q/s.len*2*math.pi*3+1)*.5+s.elev*.5*math.sin(q/s.len*2*math.pi*7) if s.elev else 0.
    def at(s,q,lane=0.):
        q=(q+s.off)%s.len;x=np.interp(q,s.c,s.C[:,0]);z=np.interp(q,s.c,s.C[:,1]);h=np.interp(q,s.c,s.h);return x+math.sin(h)*lane,z+math.cos(h)*lane,h
    def curv(s,q):return float(np.interp((q+s.off)%s.len,s.c,s.k))
    def P(s,q,lane=0.,y=0.):x,z,_=s.at(q,lane);return np.array([x,s.y((q+s.off)%s.len)+y,z])
    def M(s,q,lane=0.,yaw=0.,y=0.):
        x,z,h=s.at(q,lane);sl=(s.y((q+s.off)%s.len+2)-s.y((q+s.off)%s.len-2))/4 if s.elev else 0;return T(x,s.y((q+s.off)%s.len)+y+.02,z)@RY(h+yaw)@RZ(math.atan(sl))
    def _chunk(s,i,road,kerb,line,grass,wall):
        CH=100.;a=i*CH;w=s.w/2;b=MB(20);n=26;qs=[a+CH*j/(n-1) for j in range(n)]
        def strip(l0,l1,y0,y1,col,mat=0):
            sec=[[s.P(q-s.off,l0,y0),s.P(q-s.off,l1,y1)] for q in qs];v=np.array(sec).reshape(-1,3);f=[]
            cc=[]
            for j in range(n-1):p=j*2;f+=[(p,p+1,p+3),(p,p+3,p+2)];c=col(j) if callable(col) else col;cc+=[c,c]
            b.tris(v,f,cc,mat)
        gr=(lambda j:grass if (j//6+i)%2 else mixc(grass,'#ffffff',.10)) if grass else None
        if grass:strip(-60,-w-1.2,-.10,-.05,gr,MATTE);strip(w+1.2,60,-.05,-.10,gr,MATTE)
        strip(-w,-1.6,0,0,road,MATTE);strip(-1.6,1.6,.0,.0,dark(road,.16),MATTE);strip(1.6,w,0,0,road,MATTE)
        strip(-w,-w+.25,.012,.012,line,NOINK);strip(w-.25,w,.012,.012,line,NOINK)
        kc=lambda j:kerb[0] if j%2 else kerb[1]
        strip(-w-1.2,-w,.07,.02,kc);strip(w,w+1.2,.02,.07,kc)
        if wall:
            for sg in(-1,1):
                x0=sg*(w+wall[0]);strip(*( (x0-.15,x0+.15) ),wall[1],wall[1],wall[3] if len(wall)>3 else '#ffffff')
                for (l,fl) in((x0-.15,1),(x0+.15,0)):
                    v=[];f=[];cc=[]
                    for q in qs:v+=[s.P(q-s.off,l,0),s.P(q-s.off,l,wall[1])]
                    for j in range(n-1):p=j*2;f+=[(p,p+2,p+3),(p,p+3,p+1)];c=wall[2][(j//4)%len(wall[2])];cc+=[c,c]
                    b.tris(v,f,cc,0,flip=bool(fl))
        return b.build()
    def draw(s,r,q,ahead=500,behind=100,road=ASPH,kerb=(RED,'#ffffff'),line='#ffffff',grass='#7ccf6a',wall=None):
        """draws the road around distance q. wall=(offset,height,[colours],topcolour) adds barriers both sides"""
        q=(q+s.off);i0=int(math.floor((q-behind)/100));i1=int(math.floor((q+ahead)/100));N=int(math.ceil(s.len/100))
        for i in range(i0,i1+1):
            k=(i%N,road,str(kerb),line,grass,str(wall))
            if k not in s.ch:s.ch[k]=s._chunk(i%N,road,kerb,line,grass,wall)
            r.draw(s.ch[k],I4,flags=NOSHADOW if 0 else 0,id=250)
def ground(r,col='#7ccf6a',y=-.12,size=3000):r.draw(mesh('ground',lambda b:b.tris([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,2,1),(0,3,2)],'A',MATTE|NOINK)),T(r.campos[0],y,r.campos[2])@S(size,1,size),col,flags=NOSHADOW,id=250)
# ================= PROPS (all origin on ground centre) =================
def P_tree(r,M,c='#2f9e55',trunk='#7a4a2b'):r.draw(mesh('tree',lambda b:(b.cyl(.14,1.2,T(0,.6,0),'B',0,8),b.sphere(1.1,T(0,2.0,0)@S(1,1.1,1),'A',0,12,8),b.sphere(.75,T(.5,2.8,.2),'A',0,10,7))),M,c,trunk)
def P_pine(r,M,c='#1f7a4d',trunk='#6b4326'):r.draw(mesh('pine',lambda b:(b.cyl(.16,1,T(0,.5,0),'B',0,8),b.cyl(1.4,1.8,T(0,1.7,0),'A',0,10,0),b.cyl(1.1,1.6,T(0,2.8,0),'A',0,10,0),b.cyl(.75,1.4,T(0,3.8,0),'A',0,10,0))),M,c,trunk)
def P_palm(r,M,c='#35b46a',trunk='#b07a45'):
    def f(b):
        b.tube([(0,0,0),(.15,2,0),(.05,4,0),(.35,5.6,0)],[.2,.16,.13,.11],'B')
        for k in range(8):
            a=k*math.pi/4;d=np.array([math.cos(a),0,math.sin(a)]);p=np.array([.35,5.6,0]);n=np.cross(d,(0,1,0));L_=[p,p+d*.9+[0,.35,0],p+d*1.9+[0,.1,0],p+d*2.6+[0,-.7,0]];v=[]
            for j,q in enumerate(L_):w=[.08,.34,.28,.02][j];v+=[q-n*w,q+[0,.07,0],q+n*w]
            fc=[]
            for j in range(3):o=j*3;fc+=[(o,o+3,o+4),(o,o+4,o+1),(o+1,o+4,o+5),(o+1,o+5,o+2)]
            b.tris(v,fc,'A');b.tris(v,fc,'A',flip=True)
    r.draw(mesh('palm',f),M,c,trunk)
def P_block(r,M,w=8,h=20,d=8,col='#e9c9a0',win='#5a6bd8',lit=False,rows=None,seed=0):
    """building with window grid; lit=True makes windows glow"""
    nx=max(2,int(w/2.2));ny=max(2,int(h/3)) if rows is None else rows;k=f'blk{nx}_{ny}_{int(lit)}_{seed%3}'
    def f(b):
        b.box(1,1,1,T(0,.5,0),'A')
        for s_ in range(4):
            for i in range(nx):
                for j in range(ny):
                    on=rnd(i*7+j*31+s_*101,seed%3)>(.45 if lit else 0);x=(i+.5)/nx-.5;b.tris([(x-.3/nx,(j+.25)/ny,.503),(x+.3/nx,(j+.25)/ny,.503),(x+.3/nx,(j+.8)/ny,.503),(x-.3/nx,(j+.8)/ny,.503)],[(0,1,2),(0,2,3)],'B' if on else 'C',(EMIS if (lit and on) else 0)|NOINK,RY(s_*math.pi/2))
    r.draw(mesh(k,f),M@S(w,h,d),col,win,dark(col,.45))
def P_stand(r,M,cols=(RED,YEL,CREAM,BLUE,TEAL),w=30.,roof='#ffffff',t=0.,seed=0):
    """grandstand facing +z with a crowd (static dots, two meshes that bounce out of phase when t advances)"""
    def base(b):
        for j in range(7):b.box(30,.9,1.4,T(0,.45+j*.8,-j*1.4),'#c9ccd8' if j%2 else '#b5b9c8')
        b.box(30.6,.25,11,T(0,9.2,-4.6)@RX(.06),'A');[b.cyl(.14,9,T(x,4.5,-9.4),'#6d7080',0,8) for x in(-14,-5,5,14)]
    def crowd(q):
        def f(b):
            for j in range(7):
                for i in range(44):
                    if (i+j)%2!=q:continue
                    c=cols[int(rnd(i*13+j*7+seed)*len(cols))];x=-14.6+i*.68+rnd(i+j*50)*.2;b.box(.4,.62,.3,T(x,1.2+j*.8,-j*1.4+.1),c);b.sphere(.17,T(x,1.7+j*.8,-j*1.4+.1),SKIN[int(rnd(i*3+j)*5)],0,6,4)
        return f
    k=str(cols)+str(seed);r.draw(mesh('standb',base),M@S(w/30,1,1),roof);[r.draw(mesh('crowd'+k+str(q),crowd(q)),M@S(w/30,1,1)@T(0,abs(math.sin(t*6+q*1.6))*.16 if t else 0,0)) for q in(0,1)]
def P_light(r,M,on=True,h=14,col='#fff6d8'):
    """floodlight mast, lamp panel facing +x"""
    r.draw(mesh('mast',lambda b:(b.cyl(.16,1,T(0,.5,0),'A',0,8),)),M@S(1,h,1),'#7d8094');r.draw(mesh('lampp',lambda b:(b.box(.2,1.6,3.2,None,'#4a4c5e',0,.05),[b.box(.06,.6,.8,T(.12,y,z),'A',EMIS if 1 else 0) for y in(-.4,.4) for z in(-1,0,1)])),M@T(0,h,0)@RZ(-.35),col if on else '#8a8a99')
def P_screen(r,M,w,h,tex,frame='#24222b',glow=False,depth=.12):
    """monitor/billboard: textured face looks along +z, centre origin"""
    r.draw(mesh('ubox',lambda b:b.box(1,1,1,None,'A')),M@T(0,0,-depth/2-.004)@S(w+.12,h+.12,depth),frame);r.draw(mesh('uquad',lambda b:b.quad(1,1)),M@S(w,h,1),tex=tex,flags=NOSHADOW|(UNLIT if glow else 0)|NOINKI)
def P_board(r,M,w,h,tex,ds=True):r.draw(mesh('uquad2',lambda b:b.quad(1,1,ds=True)),M@S(w,h,1),tex=tex,flags=0)
def P_box(r,M,sx,sy,sz,col='#ffffff',flags=0,alpha=1.,id=None):r.draw(mesh('ubox',lambda b:b.box(1,1,1,None,'A')),M@S(sx,sy,sz),col,flags=flags,alpha=alpha,id=id)
def P_rbox(r,M,sx,sy,sz,col='#ffffff',bev=.04,mat=0):
    k=f'rb{sx:.3f}_{sy:.3f}_{sz:.3f}_{bev}_{mat}';r.draw(mesh(k,lambda b:b.box(sx,sy,sz,None,'A',mat,bev)),M,col)
def P_sphere(r,M,rad=1.,col='#ffffff',flags=0,alpha=1.,id=None):r.draw(mesh('usph',lambda b:b.sphere(1,None,'A',0,20,14)),M@S(rad),col,flags=flags,alpha=alpha,id=id)
def P_cyl(r,M,rad,h,col='#ffffff',flags=0,alpha=1.,id=None):r.draw(mesh('ucyl',lambda b:b.cyl(1,1,T(0,.5,0),'A',0,28)),M@S(rad,h,rad),col,flags=flags,alpha=alpha,id=id)
def P_cone(r,M,rad,h,col='#ffffff',flags=0,alpha=1.):r.draw(mesh('ucone',lambda b:b.cyl(1,1,T(0,.5,0),'A',0,24,0)),M@S(rad,h,rad),col,flags=flags,alpha=alpha)
def P_trophy(r,M,col='#ffc21a',base='#24222b'):r.draw(mesh('trophy',lambda b:(b.box(.34,.12,.34,T(0,.06,0),'B',0,.02),b.lathe([(0,.12),(.12,.12),(.05,.18),(.035,.32),(.06,.38),(.17,.5),(.2,.72),(.215,.74),(.19,.74),(.15,.52),(0,.46)],24,'A',GLOSS),b.torus(.09,.018,T(.2,.6,0)@RX(math.pi/2)@RY(-math.pi/2),'A',GLOSS,arc=math.pi),b.torus(.09,.018,T(-.2,.6,0)@RX(math.pi/2)@RY(math.pi/2),'A',GLOSS,arc=math.pi))),M,col,base)
def P_chair(r,M,col=RED,frame='#24222b'):r.draw(mesh('chair',lambda b:(b.box(.56,.12,.56,T(0,.48,0),'A',0,.04),b.box(.12,.95,.54,T(-.27,1.0,0)@RZ(.1),'A',0,.05),b.cyl(.04,.4,T(0,.25,0),'B'),[b.box(.36,.05,.07,RY(k*2*math.pi/5)@T(.17,.06,0),'B') for k in range(5)],b.box(.4,.05,.07,T(-.02,.72,.31),'B',0,.02),b.box(.4,.05,.07,T(-.02,.72,-.31),'B',0,.02))),M,col,frame)
def P_desk(r,M,w=1.8,d=.8,h=.76,col='#d99a5b',leg='#24222b'):
    P_box(r,M@T(0,h-.03,0),d,.06,w,col);[P_box(r,M@T(x*(d/2-.06),(h-.06)/2,z*(w/2-.06)),.06,h-.06,.06,leg) for x in(-1,1) for z in(-1,1)]
def P_cup(r,M,col='#ffffff',coffee=True):r.draw(mesh('cup',lambda b:(b.lathe([(0,0),(.09,0),(.095,.012),(.03,.015),(.03,.02),(.045,.022),(.055,.1),(.048,.1),(.046,.085),(0,.085)],18,['A','A','A','A','A','A','A','A','B'],0),b.torus(.025,.007,T(.06,.062,0)@RX(math.pi/2),'A'))),M,col,'#4a2513' if coffee else col)
def P_cone_t(r,M):r.draw(mesh('tcone',lambda b:(b.box(.4,.04,.4,T(0,.02,0),'#e0531a'),b.lathe([(.15,.04),(.11,.2),(.085,.32),(.03,.55),(0,.55)],16,['A','#ffffff','A','A']))),M,ORANGE)
def P_smoke(r,p,rad,col='#ffffff',seed=0,alpha=1.):
    """one toon smoke puff (lumpy ball)"""
    def f(b):
        for k in range(7):
            u=np.array([rnd(k,1)-.5,rnd(k,2)-.35,rnd(k,3)-.5])*1.1;b.sphere(.5+rnd(k,4)*.28,T(*u),'A',0,10,7)
    r.draw(mesh('puff',f),T(*p)@RY(seed*1.7)@RZ(seed*.9)@S(rad),col,alpha=alpha,id=249,flags=MATTEI)
def P_cloud(r,M,col='#ffffff'):r.draw(mesh('cloud',lambda b:[b.sphere(q,T(x,y,z)@S(1,.8,1),'A',MATTE,12,8) for x,y,z,q in [(-1.6,0,0,.9),(-.5,.45,.1,1.25),(.8,.25,-.1,1.1),(1.8,-.05,0,.75),(.2,-.1,.5,1.0)]]),M,col,flags=NOSHADOW)
def P_gantry(r,M,cols=RED,screens=None,n=5):
    """pit wall: long desk with n seats/screens facing the track (+z). screens=list of tex ids"""
    r.draw(mesh('pwall',lambda b:(b.box(7,.9,.9,T(0,.75,0),'A',0,.06),b.box(7.4,.12,2.2,T(0,2.75,-.1),'A',0,.04),b.box(7.4,.25,.1,T(0,2.62,1.0),'B'),[b.cyl(.05,2.0,T(x,1.75,-.9),'#24222b',0,8) for x in(-3.4,0,3.4)],[b.box(.06,1.5,.06,T(x,1.95,.42),'#24222b') for x in(-3.4,3.4)])),M,cols,'#fff4df')
    for k in range(n):
        x=(k-(n-1)/2)*7/n
        if screens:P_screen(r,M@T(x,1.62,.3)@RY(math.pi)@RX(-.12),1.15,.62,screens[k%len(screens)],glow=True)
def P_podium(r,M,c=(YEL,'#c9ccd8','#d08a4a')):[P_rbox(r,M@T(0,h/2,z),1.6,h,1.7,col) for z,h,col in((0,1.2,c[0]),(-1.75,.85,c[1]),(1.75,.6,c[2]))]

for _n,_f in (('wheelF',lambda b:_wheel(b,.34)),('wheelR',lambda b:_wheel(b,.42)),('hand',_hand),('head',_head),('shoe',_shoe),('helmet',_helmet),('visor',_visor),('ubox',lambda b:b.box(1,1,1,None,'A')),('uquad',lambda b:b.quad(1,1)),('uquad2',lambda b:b.quad(1,1,ds=True)),('usph',lambda b:b.sphere(1,None,'A',0,20,14)),('ucyl',lambda b:b.cyl(1,1,T(0,.5,0),'A',0,28))):mesh(_n,_f)
