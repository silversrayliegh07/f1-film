// toon.c - small CPU cel-shading renderer: scanline g-buffer, shadow map, deferred toon + ink, transparent pass
#include <immintrin.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <time.h>
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e3+t.tv_nsec*1e-6;}
int t_prof=0;
#define ALN __attribute__((aligned(64)))
static inline float clampf(float x,float a,float b){return x<a?a:(x>b?b:x);}
typedef struct{int nv,nt;float*v,*n,*uv;int*idx;uint32_t*fc;uint8_t*fm;float c[3],r;}Mesh;
#define MAXM 4096
static Mesh ms[MAXM];static int nms=0;
typedef struct{int w,h,lv;uint32_t*d[12];}Tex;
#define MAXT 2048
static Tex tx[MAXT];static int ntx=0;
static int W,H;static float *zb;static uint32_t *nb,*ab;static uint32_t *out;static uint8_t*gl;
#define SMN 2048
static float *sm;
// face material bits
#define F_EMIS 1
#define F_GLOSS 2
#define F_TEX 4
#define F_NOINK 8
#define F_MATTE 16
static void*al(size_t n){void*p;if(posix_memalign(&p,64,n))return 0;return p;}
int t_init(int w,int h){if(zb&&W==w&&H==h)return 0;if(zb){free(zb);free(nb);free(ab);free(out);free(gl);}W=w;H=h;size_t n=(size_t)w*h+64;zb=al(n*4);nb=al(n*4);ab=al(n*4);out=al(n*4);gl=al(n);if(!sm)sm=al((size_t)SMN*SMN*4+64);return 0;}
static int fillmesh(Mesh*m,int nv,const float*v,const float*n,const float*uv,int nt,const int*idx,const uint32_t*fc,const uint8_t*fm){
  m->nv=nv;m->nt=nt;m->v=malloc(nv*12);memcpy(m->v,v,nv*12);m->n=malloc(nv*12);memcpy(m->n,n,nv*12);
  m->uv=calloc(nv*2,4);if(uv)memcpy(m->uv,uv,nv*8);m->idx=malloc(nt*12);memcpy(m->idx,idx,nt*12);m->fc=malloc(nt*4);memcpy(m->fc,fc,nt*4);m->fm=malloc(nt);memcpy(m->fm,fm,nt);
  float lo[3]={1e30,1e30,1e30},hi[3]={-1e30,-1e30,-1e30};for(int i=0;i<nv;i++)for(int k=0;k<3;k++){float q=v[i*3+k];if(q<lo[k])lo[k]=q;if(q>hi[k])hi[k]=q;}
  float r=0;for(int k=0;k<3;k++)m->c[k]=(lo[k]+hi[k])/2;for(int i=0;i<nv;i++){float d=0;for(int k=0;k<3;k++){float q=v[i*3+k]-m->c[k];d+=q*q;}if(d>r)r=d;}m->r=sqrtf(r);return 0;}
int t_mesh(int nv,const float*v,const float*n,const float*uv,int nt,const int*idx,const uint32_t*fc,const uint8_t*fm){if(nms>=MAXM)return -1;fillmesh(&ms[nms],nv,v,n,uv,nt,idx,fc,fm);return nms++;}
int t_mesh_update(int id,const float*v,const float*n){Mesh*m=&ms[id];memcpy(m->v,v,m->nv*12);memcpy(m->n,n,m->nv*12);float lo[3]={1e30,1e30,1e30},hi[3]={-1e30,-1e30,-1e30};for(int i=0;i<m->nv;i++)for(int k=0;k<3;k++){float q=v[i*3+k];if(q<lo[k])lo[k]=q;if(q>hi[k])hi[k]=q;}float r=0;for(int k=0;k<3;k++){m->c[k]=(lo[k]+hi[k])/2;float q=(hi[k]-lo[k])/2;r+=q*q;}m->r=sqrtf(r);return 0;}
static void texset(Tex*t,int w,int h,const uint32_t*d){for(int i=0;i<t->lv;i++)free(t->d[i]);t->w=w;t->h=h;t->lv=0;t->d[0]=malloc((size_t)w*h*4);memcpy(t->d[0],d,(size_t)w*h*4);t->lv=1;
  int cw=w,ch=h;while(cw>4&&ch>4&&t->lv<10&&!(cw&1)&&!(ch&1)){uint32_t*s=t->d[t->lv-1];int nw=cw/2,nh=ch/2;uint32_t*q=malloc((size_t)nw*nh*4);
    for(int y=0;y<nh;y++)for(int x=0;x<nw;x++){uint32_t a=s[y*2*cw+x*2],b=s[y*2*cw+x*2+1],c=s[(y*2+1)*cw+x*2],e=s[(y*2+1)*cw+x*2+1];uint32_t r=0;for(int k=0;k<32;k+=8)r|=((((a>>k)&255)+((b>>k)&255)+((c>>k)&255)+((e>>k)&255)+2)>>2)<<k;q[y*nw+x]=r;}
    t->d[t->lv++]=q;cw=nw;ch=nh;}}
int t_tex(int w,int h,const uint32_t*d){if(ntx>=MAXT)return -1;tx[ntx].lv=0;texset(&tx[ntx],w,h,d);return ntx++;}
int t_tex_update(int id,int w,int h,const uint32_t*d){texset(&tx[id],w,h,d);return 0;}
typedef struct{int mesh,tex,flags,id;uint32_t ta,tb,tc;float alpha;float M[12];}Inst; // flags: 1 no shadow cast,2 no ink,4 unlit/emissive,8 transparent,16 double sided,32 matte (no halftone)
typedef struct{ // view params
  float cam[3],rx[3],ry[3],rz[3]; // right, up, forward
  float fx,fy,cx,cy,nearz;
  float sun[3];float sunc[3];float shadec[3];float rimc[3];float rim;
  float fogc[3];float fogd;float fogp;
  float skyt[3],skyh[3],skyb[3];float sunpos_on;float sund[3];float sunsz;float sundc[3];
  float ink[3];float inkd;float inkr;float ht;float htcell;
  float sc[3];float sr;float shadow;float skyimg;float spec;float skypow;float nlo,nhi;float pad[4];
}View;
static View V;static float Lx[3],Ly[3],Lz[3];
static inline float dot3(const float*a,const float*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void norm3(float*a){float l=1.f/sqrtf(dot3(a,a)+1e-20f);a[0]*=l;a[1]*=l;a[2]*=l;}
static void cross3(const float*a,const float*b,float*o){o[0]=a[1]*b[2]-a[2]*b[1];o[1]=a[2]*b[0]-a[0]*b[2];o[2]=a[0]*b[1]-a[1]*b[0];}
// ---- vertex: x,y,iw, nx,ny,nz, u*iw,v*iw
typedef struct{float x,y,w;float n[3];float u,v;}Vt;
static float*tvx;static int tvcap=0;static ALN uint32_t dummy[16];
static inline int spanx(const Vt*a,const Vt*b,float yc,double*x){(void)a;*x=(double)a->x+((double)yc-a->y)*((double)b->x-a->x)/((double)b->y-a->y);return 0;}
typedef struct{uint32_t col;uint32_t nflag;int smooth;const Tex*t;int trans;float alpha;uint32_t idb;int glow;}Fs;
static inline uint32_t packn(float x,float y,float z){return (uint32_t)(int)(x*127.f+128.f)|((uint32_t)(int)(y*127.f+128.f)<<8)|((uint32_t)(int)(z*127.f+128.f)<<16);}
static inline uint32_t samp(const Tex*t,int lv,float u,float v){int w=t->w>>lv,h=t->h>>lv;float fx=u*w-.5f,fy=v*h-.5f;int x0=(int)floorf(fx),y0=(int)floorf(fy);int ax=(int)((fx-x0)*256),ay=(int)((fy-y0)*256);
  int x1=x0+1,y1=y0+1;x0%=w;if(x0<0)x0+=w;x1%=w;if(x1<0)x1+=w;y0%=h;if(y0<0)y0+=h;y1%=h;if(y1<0)y1+=h;const uint32_t*d=t->d[lv];uint32_t a=d[y0*w+x0],b=d[y0*w+x1],c=d[y1*w+x0],e=d[y1*w+x1];
  if(a==b&&c==e&&a==c)return a;uint32_t r=0;for(int k=0;k<32;k+=8){int p=((a>>k)&255)*(256-ax)+((b>>k)&255)*ax,q=((c>>k)&255)*(256-ax)+((e>>k)&255)*ax;r|=(uint32_t)((p*(256-ay)+q*ay)>>16)<<k;}return r;}
static void rtri(Vt a,Vt b,Vt c,const Fs*f){
  Vt*p[3]={&a,&b,&c};Vt*t;
  if(p[0]->y>p[1]->y){t=p[0];p[0]=p[1];p[1]=t;}if(p[1]->y>p[2]->y){t=p[1];p[1]=p[2];p[2]=t;}if(p[0]->y>p[1]->y){t=p[0];p[0]=p[1];p[1]=t;}
  float ymin=p[0]->y,ymax=p[2]->y;int y0=(int)ceilf(ymin-.5f),y1=(int)ceilf(ymax-.5f);if(y0<0)y0=0;if(y1>H)y1=H;if(y0>=y1)return;
  double ar=((double)b.x-a.x)*((double)c.y-a.y)-((double)c.x-a.x)*((double)b.y-a.y);if(fabs(ar)<1e-9)return;double ia=1.0/ar;
#define GRAD(F,gx,gy) double gx=(((double)b.F-a.F)*((double)c.y-a.y)-((double)c.F-a.F)*((double)b.y-a.y))*ia, gy=(((double)c.F-a.F)*((double)b.x-a.x)-((double)b.F-a.F)*((double)c.x-a.x))*ia;
  GRAD(w,wx,wy)
  double nx[3],ny[3];if(f->smooth)for(int k=0;k<3;k++){GRAD(n[k],q,r)nx[k]=q;ny[k]=r;}
  double ux=0,uy=0,vx=0,vy=0;int lv=0;if(f->t){GRAD(u,q,r)ux=q;uy=r;GRAD(v,q2,r2)vx=q2;vy=r2;
    // mip from uv-area/pixel area
    double U0=a.u/a.w,V0=a.v/a.w,U1=b.u/b.w,V1=b.v/b.w,U2=c.u/c.w,V2=c.v/c.w;double ta=fabs((U1-U0)*(V2-V0)-(U2-U0)*(V1-V0))*f->t->w*f->t->h;double rr=ta/(fabs(ar)+1e-9);lv=(int)(0.5*log2(rr+1e-9)+0.3);if(lv<0)lv=0;if(lv>=f->t->lv)lv=f->t->lv-1;}
  int wind=ar>0;(void)wind;
  for(int y=y0;y<y1;y++){float yc=y+.5f;double xl,xr;spanx(p[0],p[2],yc,&xl);if(yc<p[1]->y)spanx(p[0],p[1],yc,&xr);else spanx(p[1],p[2],yc,&xr);if(xl>xr){double q=xl;xl=xr;xr=q;}
    if(xr<0||xl>W)continue;int x0=(int)ceil(xl-.5),x1=(int)ceil(xr-.5);if(x0<0)x0=0;if(x1>W)x1=W;if(x0>=x1)continue;
    size_t o=(size_t)y*W;double dx=x0+.5-a.x,dy=yc-a.y;float w0=(float)(a.w+wx*dx+wy*dy),dw=(float)wx;
    float*z=zb+o;
    if(f->trans){
      float al=f->alpha;uint32_t cc=f->col;
      for(int x=x0;x<x1;x++){float w=w0+dw*(x-x0);if(w<=z[x])continue;uint32_t c1=cc;float aa=al;if(f->t){double ddx=x+.5-a.x;float iw=1.f/w;uint32_t s=samp(f->t,lv,(float)(a.u+ux*ddx+uy*dy)*iw,(float)(a.v+vx*ddx+vy*dy)*iw);aa*=(s>>24)/255.f;if(aa<.004f)continue;uint32_t r=0;for(int k=0;k<24;k+=8)r|=((((s>>k)&255)*((cc>>k)&255))/255)<<k;c1=r;}
        uint32_t d=out[o+x];int A=(int)(aa*256);uint32_t r=0;for(int k=0;k<24;k+=8)r|=(uint32_t)((((c1>>k)&255)*A+((d>>k)&255)*(256-A))>>8)<<k;out[o+x]=r|(d&0xff000000u);if(f->glow){int g=gl[o+x]+(int)(A*f->glow/256);gl[o+x]=g>255?255:g;}}
      continue;}
    if(f->t){for(int x=x0;x<x1;x++){float w=w0+dw*(x-x0);if(w<=z[x])continue;double ddx=x+.5-a.x;float iw=1.f/w;uint32_t s=samp(f->t,lv,(float)(a.u+ux*ddx+uy*dy)*iw,(float)(a.v+vx*ddx+vy*dy)*iw);if((s>>24)<128)continue;
        uint32_t cc=f->col,r=0;if((cc&0xffffff)==0xffffff)r=s&0xffffff;else for(int k=0;k<24;k+=8)r|=((((s>>k)&255)*((cc>>k)&255))/255)<<k;z[x]=w;ab[o+x]=r|f->idb;nb[o+x]=f->smooth?(packn((float)(a.n[0]+nx[0]*ddx+ny[0]*dy),(float)(a.n[1]+nx[1]*ddx+ny[1]*dy),(float)(a.n[2]+nx[2]*ddx+ny[2]*dy))|(f->nflag&0xff000000u)):f->nflag;}
      continue;}
    // AVX2 span
    const __m256 inc=_mm256_setr_ps(0,1,2,3,4,5,6,7);__m256 vdw=_mm256_set1_ps(dw);__m256i vc=_mm256_set1_epi32((int)(f->col&0xffffff)|(int)f->idb);
    __m256i vnf=_mm256_set1_epi32((int)f->nflag);
    float n0[3]={0},dn[3]={0};if(f->smooth)for(int k=0;k<3;k++){n0[k]=(float)(a.n[k]+nx[k]*dx+ny[k]*dy);dn[k]=(float)nx[k];}
    for(int x=x0;x<x1;x+=8){int m=x1-x;__m256 fi=_mm256_add_ps(_mm256_set1_ps((float)(x-x0)),inc);__m256 w=_mm256_fmadd_ps(vdw,fi,_mm256_set1_ps(w0));__m256 zz=_mm256_loadu_ps(z+x);__m256 ma=_mm256_cmp_ps(w,zz,_CMP_GT_OQ);
      if(m<8){static const int mk[16]={-1,-1,-1,-1,-1,-1,-1,-1,0,0,0,0,0,0,0,0};ma=_mm256_and_ps(ma,_mm256_castsi256_ps(_mm256_loadu_si256((const __m256i*)(mk+8-m))));}
      if(_mm256_testz_ps(ma,ma))continue;__m256i mi=_mm256_castps_si256(ma);_mm256_maskstore_ps(z+x,mi,w);_mm256_maskstore_epi32((int*)ab+o+x,mi,vc);
      if(f->smooth){__m256i pk=_mm256_and_si256(vnf,_mm256_set1_epi32((int)0xff000000));for(int k=0;k<3;k++){__m256 q=_mm256_fmadd_ps(_mm256_set1_ps(dn[k]),fi,_mm256_set1_ps(n0[k]));__m256i qi=_mm256_cvttps_epi32(_mm256_fmadd_ps(q,_mm256_set1_ps(126.f),_mm256_set1_ps(128.f)));qi=_mm256_min_epi32(_mm256_max_epi32(qi,_mm256_setzero_si256()),_mm256_set1_epi32(255));pk=_mm256_or_si256(pk,_mm256_slli_epi32(qi,k*8));}_mm256_maskstore_epi32((int*)nb+o+x,mi,pk);}
      else _mm256_maskstore_epi32((int*)nb+o+x,mi,vnf);}
  }}
static void stri(const float*a,const float*b,const float*c){ // shadow: x,y in texels, z larger=closer to sun
  const float*p[3]={a,b,c};const float*t;if(p[0][1]>p[1][1]){t=p[0];p[0]=p[1];p[1]=t;}if(p[1][1]>p[2][1]){t=p[1];p[1]=p[2];p[2]=t;}if(p[0][1]>p[1][1]){t=p[0];p[0]=p[1];p[1]=t;}
  int y0=(int)ceilf(p[0][1]-.5f),y1=(int)ceilf(p[2][1]-.5f);if(y0<0)y0=0;if(y1>SMN)y1=SMN;if(y0>=y1)return;double ar=((double)b[0]-a[0])*((double)c[1]-a[1])-((double)c[0]-a[0])*((double)b[1]-a[1]);if(fabs(ar)<1e-9)return;double ia=1/ar;
  double zx=(((double)b[2]-a[2])*(c[1]-a[1])-((double)c[2]-a[2])*(b[1]-a[1]))*ia,zy=(((double)c[2]-a[2])*(b[0]-a[0])-((double)b[2]-a[2])*(c[0]-a[0]))*ia;
  for(int y=y0;y<y1;y++){double yc=y+.5;double xl=p[0][0]+(yc-p[0][1])*((double)p[2][0]-p[0][0])/((double)p[2][1]-p[0][1]),xr;if(yc<p[1][1])xr=p[0][0]+(yc-p[0][1])*((double)p[1][0]-p[0][0])/((double)p[1][1]-p[0][1]);else xr=p[1][0]+(yc-p[1][1])*((double)p[2][0]-p[1][0])/((double)p[2][1]-p[1][1]);
    if(xl>xr){double q=xl;xl=xr;xr=q;}if(xr<0||xl>SMN)continue;int x0=(int)ceil(xl-.5),x1=(int)ceil(xr-.5);if(x0<0)x0=0;if(x1>SMN)x1=SMN;float z=(float)(a[2]+zx*(x0+.5-a[0])+zy*(yc-a[1])),dz=(float)zx;float*s=sm+(size_t)y*SMN;for(int x=x0;x<x1;x++){float q=z+dz*(x-x0);s[x]=q>s[x]?q:s[x];}}}
static void needtv(int n){if(n>tvcap){free(tvx);tvcap=n*2+1024;tvx=malloc((size_t)tvcap*9*4);}}
static uint32_t resolve(uint32_t fc,const Inst*I){uint32_t a=fc>>24;return a==255?fc:(a==0?I->ta:(a==1?I->tb:I->tc));}
static void drawinst(const Inst*I,int trans){
  Mesh*m=&ms[I->mesh];const float*M=I->M;float sx=sqrtf(M[0]*M[0]+M[4]*M[4]+M[8]*M[8]),sy=sqrtf(M[1]*M[1]+M[5]*M[5]+M[9]*M[9]),sz=sqrtf(M[2]*M[2]+M[6]*M[6]+M[10]*M[10]);float smax=fmaxf(sx,fmaxf(sy,sz));
  float cw[3];for(int k=0;k<3;k++)cw[k]=M[k*4]*m->c[0]+M[k*4+1]*m->c[1]+M[k*4+2]*m->c[2]+M[k*4+3]-V.cam[k];float R=m->r*smax;float vz=dot3(cw,V.rz);if(vz<-R)return;
  if(vz>R*1.0f+0.01f){float vx=dot3(cw,V.rx),vy=dot3(cw,V.ry);float tx_=(W*.5f+fabsf(V.cx-W*.5f))/V.fx,ty=(H*.5f+fabsf(V.cy-H*.5f))/V.fy;if(fabsf(vx)>vz*tx_+R*sqrtf(1+tx_*tx_))return;if(fabsf(vy)>vz*ty+R*sqrtf(1+ty*ty))return;if(R*V.fx/vz<0.35f)return;}
  needtv(m->nv);
  // view matrix * model
  float A[12];for(int c=0;c<4;c++){float q[3]={M[c],M[4+c],M[8+c]};if(c==3)for(int k=0;k<3;k++)q[k]-=V.cam[k];A[c]=dot3(V.rx,q);A[4+c]=dot3(V.ry,q);A[8+c]=dot3(V.rz,q);}
  // normal matrix = cofactor (handles nonuniform scale)
  float Nm[9]={M[5]*M[10]-M[6]*M[9],M[6]*M[8]-M[4]*M[10],M[4]*M[9]-M[5]*M[8],M[2]*M[9]-M[1]*M[10],M[0]*M[10]-M[2]*M[8],M[1]*M[8]-M[0]*M[9],M[1]*M[6]-M[2]*M[5],M[2]*M[4]-M[0]*M[6],M[0]*M[5]-M[1]*M[4]};
  float det=M[0]*Nm[0]+M[1]*Nm[1]+M[2]*Nm[2];float ds=det<0?-1.f:1.f;
  float*o=tvx;for(int i=0;i<m->nv;i++,o+=9){const float*v=m->v+i*3,*n=m->n+i*3;o[0]=A[0]*v[0]+A[1]*v[1]+A[2]*v[2]+A[3];o[1]=A[4]*v[0]+A[5]*v[1]+A[6]*v[2]+A[7];o[2]=A[8]*v[0]+A[9]*v[1]+A[10]*v[2]+A[11];
    float a=Nm[0]*n[0]+Nm[1]*n[1]+Nm[2]*n[2],b=Nm[3]*n[0]+Nm[4]*n[1]+Nm[5]*n[2],c=Nm[6]*n[0]+Nm[7]*n[1]+Nm[8]*n[2];float l=ds/sqrtf(a*a+b*b+c*c+1e-30f);o[3]=a*l;o[4]=b*l;o[5]=c*l;}
  const Tex*T=(I->tex>=0&&I->tex<ntx)?&tx[I->tex]:0;
  for(int i=0;i<m->nt;i++){const int*ix=m->idx+i*3;const float*a=tvx+ix[0]*9,*b=tvx+ix[1]*9,*c=tvx+ix[2]*9;float nz=V.nearz;if(a[2]<nz&&b[2]<nz&&c[2]<nz)continue;
    // backface in view space
    float e1[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]},e2[3]={c[0]-a[0],c[1]-a[1],c[2]-a[2]},fn[3];cross3(e1,e2,fn);float fs=dot3(fn,a)*ds;int back=fs<0; // y up, z forward => left-handed view: see python winding (ccw outward)
    int flip=0;if(back){if(I->flags&16)flip=1;else continue;}
    uint8_t fm=m->fm[i];Fs f;uint32_t col=resolve(m->fc[i],I);f.col=col;f.t=((fm&F_TEX)&&T)?T:0;f.trans=trans;f.alpha=I->alpha;f.glow=((I->flags&4)||(fm&F_EMIS))?(int)(clampf(V.pad[0]>0?V.pad[0]:1.f,0,1)*255):0;
    uint32_t mb=0;if((fm&F_EMIS)||(I->flags&4))mb|=1;if(fm&F_GLOSS)mb|=2;if((fm&F_NOINK)||(I->flags&2))mb|=4;if((fm&F_MATTE)||(I->flags&32))mb|=8;
    const float*na=a+3,*nb_=b+3,*nc=c+3;f.smooth=!(na[0]==nb_[0]&&na[1]==nb_[1]&&na[2]==nb_[2]&&na[0]==nc[0]&&na[1]==nc[1]&&na[2]==nc[2]);float s=flip?-1.f:1.f;
    f.nflag=packn(na[0]*s,na[1]*s,na[2]*s)|(mb<<24);f.idb=((uint32_t)(I->id&255))<<24;
    // clip near
    const float*P[3]={a,b,c};Vt q[4];int nq=0;for(int k=0;k<3;k++){const float*p=P[k],*r=P[(k+1)%3];const float*uvp=m->uv+ix[k]*2,*uvr=m->uv+ix[(k+1)%3]*2;
      int ip=p[2]>=nz,ir=r[2]>=nz;if(ip){float iw=1.f/p[2];Vt*u=&q[nq++];u->x=V.cx+V.fx*p[0]*iw;u->y=V.cy-V.fy*p[1]*iw;u->w=iw;for(int j=0;j<3;j++)u->n[j]=p[3+j]*s;u->u=uvp[0]*iw;u->v=uvp[1]*iw;}
      if(ip!=ir){float t=(nz-p[2])/(r[2]-p[2]);float iw=1.f/nz;Vt*u=&q[nq++];u->x=V.cx+V.fx*(p[0]+(r[0]-p[0])*t)*iw;u->y=V.cy-V.fy*(p[1]+(r[1]-p[1])*t)*iw;u->w=iw;for(int j=0;j<3;j++)u->n[j]=(p[3+j]+(r[3+j]-p[3+j])*t)*s;u->u=(uvp[0]+(uvr[0]-uvp[0])*t)*iw;u->v=(uvp[1]+(uvr[1]-uvp[1])*t)*iw;}}
    if(nq>=3)rtri(q[0],q[1],q[2],&f);if(nq==4)rtri(q[0],q[2],q[3],&f);}}
static void shadowinst(const Inst*I){Mesh*m=&ms[I->mesh];const float*M=I->M;float A[12];float k=SMN/(2*V.sr);for(int c=0;c<4;c++){float q[3]={M[c],M[4+c],M[8+c]};if(c==3)for(int j=0;j<3;j++)q[j]-=V.sc[j];A[c]=dot3(Lx,q)*k;A[4+c]=dot3(Ly,q)*k;A[8+c]=dot3(Lz,q);}A[3]+=SMN*.5f;A[7]+=SMN*.5f;
  float cx=A[0]*m->c[0]+A[1]*m->c[1]+A[2]*m->c[2]+A[3],cy=A[4]*m->c[0]+A[5]*m->c[1]+A[6]*m->c[2]+A[7];float sc=0;for(int c=0;c<3;c++){float l=sqrtf(M[c]*M[c]+M[4+c]*M[4+c]+M[8+c]*M[8+c]);if(l>sc)sc=l;}float R=m->r*sc*k;if(cx+R<0||cy+R<0||cx-R>SMN||cy-R>SMN||R<0.4f)return;
  needtv(m->nv);float*o=tvx;for(int i=0;i<m->nv;i++,o+=3){const float*v=m->v+i*3;o[0]=A[0]*v[0]+A[1]*v[1]+A[2]*v[2]+A[3];o[1]=A[4]*v[0]+A[5]*v[1]+A[6]*v[2]+A[7];o[2]=A[8]*v[0]+A[9]*v[1]+A[10]*v[2]+A[11];}
  for(int i=0;i<m->nt;i++)stri(tvx+m->idx[i*3]*3,tvx+m->idx[i*3+1]*3,tvx+m->idx[i*3+2]*3);}
static void shade(const uint32_t*sky){
  float hs[3];float r=V.inkr;int ir=(int)(r+.5f);if(ir<1)ir=1;float k=SMN/(2*V.sr);int cell=(int)V.htcell;if(cell<4)cell=4;
  float *hx=al(W*4+64),*hy=al(W*4+64);(void)hs;
  #define ROW(n) float*n=al(W*4+1024);
  ROW(R)ROW(G)ROW(B)ROW(PX)ROW(PY)ROW(PZ)ROW(NL)ROW(SH)ROW(DD)ROW(ED)ROW(HT)ROW(NX)ROW(NY)ROW(NZ)
  float h45=0.70710678f*2*(float)M_PI/cell;
  float sD[3]={V.sund[0],V.sund[1],V.sund[2]};float sunxs=0,sunys=0,sunvis=0;if(V.sunpos_on>0){float z=dot3(sD,V.rz);if(z>0.01f){sunvis=1;sunxs=V.cx+V.fx*dot3(sD,V.rx)/z;sunys=V.cy-V.fy*dot3(sD,V.ry)/z;}}
  float skp[1025];for(int i=0;i<1025;i++)skp[i]=powf(i/1023.f,V.skypow);
  for(int y=0;y<H;y++){size_t o=(size_t)y*W;const float*z=zb+o;const uint32_t*N=nb+o,*Al=ab+o;uint32_t*D=out+o;uint8_t*g=gl+o;float yy=-(y+.5f-V.cy)/V.fy;
    float ox=V.rz[0]+V.ry[0]*yy,oy=V.rz[1]+V.ry[1]*yy,oz=V.rz[2]+V.ry[2]*yy,ax=V.rx[0]/V.fx,ay=V.rx[1]/V.fx,az=V.rx[2]/V.fx;
    int any=0;for(int x=0;x<W;x++)any|=(z[x]>0);
    if(any){
    for(int x=0;x<W;x++){float xx=x+.5f-V.cx;float d=1.f/(z[x]+1e-12f);d=d>1e6f?1e6f:d;PX[x]=V.cam[0]+(ox+ax*xx)*d;PY[x]=V.cam[1]+(oy+ay*xx)*d;PZ[x]=V.cam[2]+(oz+az*xx)*d;DD[x]=d;
      uint32_t n=N[x];NX[x]=((float)(int)(n&255)-128.f)*(1/127.f);NY[x]=((float)(int)((n>>8)&255)-128.f)*(1/127.f);NZ[x]=((float)(int)((n>>16)&255)-128.f)*(1/127.f);NL[x]=NX[x]*V.sun[0]+NY[x]*V.sun[1]+NZ[x]*V.sun[2];}
    if(V.shadow>0){float bias=V.sr*0.0022f+0.012f;const float b15=bias*1.5f;float hs2=SMN*.5f-.5f;
      const __m256 one=_mm256_set1_ps(1.f),half=_mm256_set1_ps(.5f),vk=_mm256_set1_ps(k),vh=_mm256_set1_ps(hs2),vb=_mm256_set1_ps(b15),vbi=_mm256_set1_ps(bias),lim=_mm256_set1_ps(SMN-1.f),z0=_mm256_setzero_ps(),shv=_mm256_set1_ps(1.f-V.shadow);
      for(int x=0;x<W;x+=8){__m256 vz=_mm256_loadu_ps(z+x),nl=_mm256_loadu_ps(NL+x);__m256 need=_mm256_and_ps(_mm256_cmp_ps(vz,z0,_CMP_GT_OQ),_mm256_cmp_ps(nl,z0,_CMP_GT_OQ));if(_mm256_testz_ps(need,need)){_mm256_storeu_ps(SH+x,one);continue;}
        __m256 px=_mm256_sub_ps(_mm256_fmadd_ps(_mm256_loadu_ps(NX+x),vb,_mm256_loadu_ps(PX+x)),_mm256_set1_ps(V.sc[0])),py=_mm256_sub_ps(_mm256_fmadd_ps(_mm256_loadu_ps(NY+x),vb,_mm256_loadu_ps(PY+x)),_mm256_set1_ps(V.sc[1])),pz=_mm256_sub_ps(_mm256_fmadd_ps(_mm256_loadu_ps(NZ+x),vb,_mm256_loadu_ps(PZ+x)),_mm256_set1_ps(V.sc[2]));
#define DT(L) _mm256_fmadd_ps(px,_mm256_set1_ps(L[0]),_mm256_fmadd_ps(py,_mm256_set1_ps(L[1]),_mm256_mul_ps(pz,_mm256_set1_ps(L[2]))))
        __m256 lx=_mm256_fmadd_ps(DT(Lx),vk,vh),ly=_mm256_fmadd_ps(DT(Ly),vk,vh),lz=_mm256_add_ps(DT(Lz),vbi);
        __m256 in=_mm256_and_ps(_mm256_and_ps(_mm256_cmp_ps(lx,z0,_CMP_GT_OQ),_mm256_cmp_ps(ly,z0,_CMP_GT_OQ)),_mm256_and_ps(_mm256_cmp_ps(lx,lim,_CMP_LT_OQ),_mm256_cmp_ps(ly,lim,_CMP_LT_OQ)));need=_mm256_and_ps(need,in);
        if(_mm256_testz_ps(need,need)){_mm256_storeu_ps(SH+x,one);continue;}
        __m256 fx=_mm256_floor_ps(lx),fy=_mm256_floor_ps(ly);__m256 ax=_mm256_sub_ps(lx,fx),ay=_mm256_sub_ps(ly,fy);__m256i ix=_mm256_add_epi32(_mm256_cvttps_epi32(fx),_mm256_mullo_epi32(_mm256_cvttps_epi32(fy),_mm256_set1_epi32(SMN)));
#define TAP(o) _mm256_and_ps(_mm256_cmp_ps(_mm256_mask_i32gather_ps(z0,sm,_mm256_add_epi32(ix,_mm256_set1_epi32(o)),need,4),lz,_CMP_GT_OQ),one)
        __m256 t0=TAP(0),t1=TAP(1),t2=TAP(SMN),t3=TAP(SMN+1);__m256 u=_mm256_fmadd_ps(_mm256_sub_ps(t1,t0),ax,t0),w=_mm256_fmadd_ps(_mm256_sub_ps(t3,t2),ax,t2);__m256 q=_mm256_fmadd_ps(_mm256_sub_ps(w,u),ay,u);__m256 s_=_mm256_and_ps(_mm256_cmp_ps(q,half,_CMP_GT_OQ),need);_mm256_storeu_ps(SH+x,_mm256_blendv_ps(one,shv,s_));}
    }else for(int x=0;x<W;x++)SH[x]=1;
    // halftone field (rotated dots)
    {int u0=y%cell,v0=(cell*4096-y)%cell;float pat[128];for(int x=0;x<cell;x++){int u=(x+u0)%cell,v=(x+v0)%cell;float a=(float)(2*u-cell)/cell,b=(float)(2*v-cell)/cell;pat[x]=(a*a+b*b)*.5f;}for(int x=0;x<W;x+=cell)memcpy(HT+x,pat,cell*4);}
    // edges
    int yu=y>=ir?y-ir:0,yd=y+ir<H?y+ir:H-1;const float*zu=zb+(size_t)yu*W,*zd=zb+(size_t)yd*W;const uint32_t*nu=nb+(size_t)yu*W,*nd=nb+(size_t)yd*W,*au=ab+(size_t)yu*W,*ad=ab+(size_t)yd*W;
    for(int x=0;x<ir&&x<W;x++)ED[x]=0;for(int x=W-ir;x<W;x++)ED[x]=0;
    {const float inkd=V.inkd;const uint32_t*al0=Al-ir,*al1=Al+ir,*n0=N-ir,*n1_=N+ir;const float*zl=z-ir,*zr=z+ir;
#pragma GCC ivdep
    for(int x=ir;x<W-ir;x++){float w=z[x],l=zl[x],q=zr[x],u=zu[x],d=zd[x];float mx=fmaxf(fmaxf(l,q),fmaxf(u,fmaxf(d,w)));float e=fmaxf(fabsf(l+q-2*w),fabsf(u+d-2*w));float thr=mx*0.045f+1e-6f;
      uint32_t idd=((al0[x]^al1[x])|(au[x]^ad[x]))>>24;uint32_t fl=((N[x]|n0[x]|n1_[x]|nu[x]|nd[x])>>26)&1;
      int n1=n0[x],n2=n1_[x],n3=nu[x],n4=nd[x];int a0=(n1&255)-(n2&255),a1=((n1>>8)&255)-((n2>>8)&255),a2=((n1>>16)&255)-((n2>>16)&255);int b0=(n3&255)-(n4&255),b1=((n3>>8)&255)-((n4>>8)&255),b2=((n3>>16)&255)-((n4>>16)&255);int nn1=a0*a0+a1*a1+a2*a2,nn2=b0*b0+b1*b1+b2*b2;int nn=nn1>nn2?nn1:nn2;
      int on=(e>thr)|(idd!=0)|(nn>9500);float k2=inkd*mx;k2=k2>1?1:k2;ED[x]=(on&(fl==0))?k2:0.f;}}
    float rx=V.rim;
    {const float nlo=V.nlo,inl=1.f/(V.nhi-V.nlo),htoff=V.ht<=0?1.f:0.f;const float s0=V.shadec[0],s1=V.shadec[1],s2=V.shadec[2],u0=V.sunc[0],u1=V.sunc[1],u2=V.sunc[2];const float c0=V.cam[0],c1=V.cam[1],c2=V.cam[2],q0=V.sun[0],q1=V.sun[1],q2=V.sun[2],m0=V.rimc[0]*255,m1=V.rimc[1]*255,m2=V.rimc[2]*255,fd=V.fogd,fgp=V.fogp,f0=V.fogc[0]*255,f1=V.fogc[1]*255,f2=V.fogc[2]*255,i0=V.ink[0]*255,i1=V.ink[1]*255,i2=V.ink[2]*255,spec=V.spec;
#pragma GCC ivdep
    for(int x=0;x<W;x++){int a=(int)Al[x];float r0=(float)((a>>16)&255),g0=(float)((a>>8)&255),b0=(float)(a&255);int fl=(int)(N[x]>>24);float mat=(fl&8)?1.f:0.f,glo=(fl&2)?1.f:0.f,em=(fl&1)?1.f:0.f;float t=(NL[x]-nlo)*inl;t=t<0?0:(t>1?1:t);
      float th=(mat+htoff)>0?0.5f:HT[x];float lm=(t>th?1.f:0.f)*SH[x];float up=0.90f+0.16f*NY[x];float sr=s0*up,sg=s1*up,sb=s2*up;float mr=sr+(u0-sr)*lm,mg=sg+(u1-sg)*lm,mb=sb+(u2-sb)*lm;
      float vx=c0-PX[x],vy=c1-PY[x],vz=c2-PZ[x];float il=1.f/sqrtf(vx*vx+vy*vy+vz*vz+1e-9f);vx*=il;vy*=il;vz*=il;float ri=1.f-(NX[x]*vx+NY[x]*vy+NZ[x]*vz);float upk=NY[x]*.7f+.55f;upk=upk<0?0:(upk>1?1:upk);ri=(ri>0.62f?1.f:0.f)*(1.f-mat)*rx*upk;
      float hx_=vx+q0,hy_=vy+q1,hz_=vz+q2;float ih=1.f/sqrtf(hx_*hx_+hy_*hy_+hz_*hz_+1e-9f);float nh=(NX[x]*hx_+NY[x]*hy_+NZ[x]*hz_)*ih;float sp=(nh>0.955f?1.f:0.f)*glo*spec*SH[x];
      float cr=r0*mr+m0*ri,cg=g0*mg+m1*ri,cb=b0*mb+m2*ri;cr+=(255.f-cr)*sp;cg+=(255.f-cg)*sp;cb+=(255.f-cb)*sp;cr+=(r0-cr)*em;cg+=(g0-cg)*em;cb+=(b0-cb)*em;
      float dd=DD[x]*fd;float fg=1.f-1.f/(1.f+dd*dd*(1.f+dd));fg*=(1.f-em*.6f)*fgp;fg=fg<0?0:(fg>1?1:fg);cr+=(f0-cr)*fg;cg+=(f1-cg)*fg;cb+=(f2-cb)*fg;
      float e=ED[x]*(1.f-fg);cr+=(i0-cr)*e;cg+=(i1-cg)*e;cb+=(i2-cb)*e;cr=cr>255.f?255.f:cr;cg=cg>255.f?255.f:cg;cb=cb>255.f?255.f:cb;R[x]=cr<0?0:cr;G[x]=cg<0?0:cg;B[x]=cb<0?0:cb;HT[x]=em*(1.f-e)*(1.f-fg*.5f)*255.f;}
#pragma GCC ivdep
    for(int x=0;x<W;x++)D[x]=(uint32_t)(0xff000000u|((uint32_t)(int)R[x]<<16)|((uint32_t)(int)G[x]<<8)|(uint32_t)(int)B[x]);
    for(int x=0;x<W;x++)g[x]=(uint8_t)(int)HT[x];}
    }
    // sky per row
    {int need=0;for(int x=0;x<W;x+=1)need|=(z[x]<=0);if(need){
     if(sky){const uint32_t*sr_=sky+((size_t)(y*1080/H))*1920;if(W==3840){for(int x=0;x<W;x++)if(z[x]<=0){D[x]=0xff000000u|sr_[x>>1];g[x]=0;}}else for(int x=0;x<W;x++)if(z[x]<=0){D[x]=0xff000000u|sr_[x*1920/W];g[x]=0;}}
     else{ if(!(y&1)||y==0||1){
      for(int x4=0;x4<W;x4+=4){if(z[x4]>0&&z[x4+1]>0&&z[x4+2]>0&&z[x4+3]>0)continue;
       float xx=x4+2.f-V.cx;float dx=ox+ax*xx,dy=oy+ay*xx,dz=oz+az*xx;float el=dy/sqrtf(dx*dx+dy*dy+dz*dz);float c[3];if(el>=0){float t=skp[(int)(el*1023)];for(int j=0;j<3;j++)c[j]=V.skyh[j]+(V.skyt[j]-V.skyh[j])*t;}else{float t=clampf(-el*4,0,1);for(int j=0;j<3;j++)c[j]=V.skyh[j]+(V.skyb[j]-V.skyh[j])*t;}
       float dth=((y>>1)&1)*.4f/255.f;
       for(int x=x4;x<x4+4;x++){if(z[x]>0)continue;float cc[3]={c[0]+dth,c[1]+dth,c[2]+dth},gg=0;if(sunvis>0){float ddx=x-sunxs,ddy=y-sunys;float q2=ddx*ddx+ddy*ddy,rr=V.sunsz*V.fy;if(q2<rr*rr*6.76f){float q=sqrtf(q2)/rr;float m=q<1?1.f:q<1.7f?.35f:.16f;if(q<1)gg=V.pad[1];for(int j=0;j<3;j++)cc[j]+=(V.sundc[j]-cc[j])*m;}}
        D[x]=0xff000000u|((uint32_t)(clampf(cc[0],0,1)*255)<<16)|((uint32_t)(clampf(cc[1],0,1)*255)<<8)|(uint32_t)(clampf(cc[2],0,1)*255);g[x]=(uint8_t)(gg*255);}}}}
    }}
    // ink bleed into sky pixels at silhouettes
    if(any){for(int x=ir;x<W-ir;x++)if(z[x]<=0&&ED[x]>0){float e=ED[x]*0.9f;uint32_t d=D[x];float cr=(d>>16)&255,cg=(d>>8)&255,cb=d&255;D[x]=0xff000000u|((uint32_t)(cr+(V.ink[0]*255-cr)*e)<<16)|((uint32_t)(cg+(V.ink[1]*255-cg)*e)<<8)|(uint32_t)(cb+(V.ink[2]*255-cb)*e);}}
  }
  free(hx);free(hy);free(R);free(G);free(B);free(PX);free(PY);free(PZ);free(NL);free(SH);free(DD);free(ED);free(HT);free(NX);free(NY);free(NZ);}
typedef struct{float d;int i;}Ord;static int cmpa(const void*a,const void*b){float x=((Ord*)a)->d,y=((Ord*)b)->d;return x<y?-1:x>y;}
int t_render(const View*v,int n,const Inst*I,const uint32_t*sky,uint32_t*dst,uint8_t*dg,int ss){
  double T0=now();V=*v;norm3(V.sun);memset(zb,0,(size_t)W*H*4);memset(nb,0,(size_t)W*H*4);memset(ab,0,(size_t)W*H*4);
  memcpy(Lz,V.sun,12);float up[3]={0,1,0};if(fabsf(Lz[1])>.95f){up[0]=1;up[1]=0;}cross3(up,Lz,Lx);norm3(Lx);cross3(Lz,Lx,Ly);
  {float tx_=2*V.sr/SMN;float a=dot3(V.sc,Lx),b=dot3(V.sc,Ly),c=dot3(V.sc,Lz);a=floorf(a/tx_)*tx_;b=floorf(b/tx_)*tx_;for(int j=0;j<3;j++)V.sc[j]=Lx[j]*a+Ly[j]*b+Lz[j]*c;}
  if(V.shadow>0){for(size_t i=0;i<(size_t)SMN*SMN;i++)sm[i]=-1e9f;for(int i=0;i<n;i++)if(!(I[i].flags&(1|8)))shadowinst(&I[i]);}
  double T1=now();Ord*o=malloc(n*sizeof(Ord)+8);int no=0,nt=0;Ord*q=malloc(n*sizeof(Ord)+8);
  for(int i=0;i<n;i++){const float*M=I[i].M;const Mesh*m=&ms[I[i].mesh];float d=0;for(int k=0;k<3;k++){float c=M[k*4]*m->c[0]+M[k*4+1]*m->c[1]+M[k*4+2]*m->c[2]+M[k*4+3]-V.cam[k];d+=c*c;}if(I[i].flags&8){q[nt].d=-d;q[nt++].i=i;}else{float s=m->r;o[no].d=sqrtf(d)-(s<30?0:-1e5f);o[no++].i=i;}}
  qsort(o,no,sizeof(Ord),cmpa);for(int i=0;i<no;i++)drawinst(&I[o[i].i],0);
  double T2=now();shade(sky);double T3=now();qsort(q,nt,sizeof(Ord),cmpa);for(int i=0;i<nt;i++)drawinst(&I[q[i].i],1);free(o);free(q);
  int w=W/ss,h=H/ss;
  if(ss==1){memcpy(dst,out,(size_t)W*H*4);memcpy(dg,gl,(size_t)W*H);}
  else if(ss==2){for(int y=0;y<h;y++){const uint8_t*a=(uint8_t*)(out+(size_t)y*2*W),*b=(uint8_t*)(out+(size_t)(y*2+1)*W);uint8_t*d=(uint8_t*)(dst+(size_t)y*w);for(int x=0;x<w;x++)for(int k=0;k<4;k++)d[x*4+k]=(uint8_t)((a[x*8+k]+a[x*8+4+k]+b[x*8+k]+b[x*8+4+k]+2)>>2);
      const uint8_t*ga=gl+(size_t)y*2*W,*gb=gl+(size_t)(y*2+1)*W;uint8_t*gd=dg+(size_t)y*w;for(int x=0;x<w;x++)gd[x]=(uint8_t)((ga[x*2]+ga[x*2+1]+gb[x*2]+gb[x*2+1])>>2);}}
  if(t_prof)fprintf(stderr,"shadow %.1f gbuf %.1f shade %.1f rest %.1f\n",T1-T0,T2-T1,T3-T2,now()-T3);return 0;}
