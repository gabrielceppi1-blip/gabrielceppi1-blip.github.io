// shade of the corners: rays from each point towards the open air. gcc -O3 -march=native -shared -fPIC
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float lo[3],hi[3];int a,n;}N;static N*nd;static int nn;static float*T;static int*id;static float*ce;
static int cmpax;static int cmp(const void*x,const void*y){float a=ce[*(int*)x*3+cmpax],b=ce[*(int*)y*3+cmpax];return a<b?-1:a>b;}
static int build(int a,int n){int k=nn++;N q;for(int i=0;i<3;i++){q.lo[i]=1e9;q.hi[i]=-1e9;}float cl[3]={1e9,1e9,1e9},ch[3]={-1e9,-1e9,-1e9};for(int i=a;i<a+n;i++){float*t=T+id[i]*9;for(int v=0;v<3;v++)for(int c=0;c<3;c++){float x=t[v*3+c];if(x<q.lo[c])q.lo[c]=x;if(x>q.hi[c])q.hi[c]=x;}for(int c=0;c<3;c++){float x=ce[id[i]*3+c];if(x<cl[c])cl[c]=x;if(x>ch[c])ch[c]=x;}}
 if(n<=4){q.a=a;q.n=n;nd[k]=q;return k;}int ax=0;for(int c=1;c<3;c++)if(ch[c]-cl[c]>ch[ax]-cl[ax])ax=c;cmpax=ax;qsort(id+a,n,sizeof(int),cmp);int m=n/2;q.n=0;nd[k]=q;build(a,m);int r=build(a+m,n-m);nd[k].a=r;return k;}
static float ray(const float*o,const float*d,float tm){float iv[3]={1/(d[0]==0?1e-9f:d[0]),1/(d[1]==0?1e-9f:d[1]),1/(d[2]==0?1e-9f:d[2])};int st[64],s=0;st[s++]=0;float best=tm;while(s){N*q=nd+st[--s];float t0=0,t1=best;for(int c=0;c<3;c++){float a=(q->lo[c]-o[c])*iv[c],b=(q->hi[c]-o[c])*iv[c];if(a>b){float x=a;a=b;b=x;}if(a>t0)t0=a;if(b<t1)t1=b;}if(t0>t1)continue;
 if(q->n){for(int i=q->a;i<q->a+q->n;i++){float*t=T+id[i]*9,e1[3],e2[3],p[3],s0[3],u[3];for(int c=0;c<3;c++){e1[c]=t[3+c]-t[c];e2[c]=t[6+c]-t[c];s0[c]=o[c]-t[c];}p[0]=d[1]*e2[2]-d[2]*e2[1];p[1]=d[2]*e2[0]-d[0]*e2[2];p[2]=d[0]*e2[1]-d[1]*e2[0];float de=e1[0]*p[0]+e1[1]*p[1]+e1[2]*p[2];if(fabsf(de)<1e-12f)continue;float f=1/de,a=f*(s0[0]*p[0]+s0[1]*p[1]+s0[2]*p[2]);if(a<0||a>1)continue;u[0]=s0[1]*e1[2]-s0[2]*e1[1];u[1]=s0[2]*e1[0]-s0[0]*e1[2];u[2]=s0[0]*e1[1]-s0[1]*e1[0];float b=f*(d[0]*u[0]+d[1]*u[1]+d[2]*u[2]);if(b<0||a+b>1)continue;float h=f*(e2[0]*u[0]+e2[1]*u[1]+e2[2]*u[2]);if(h>1e-4f&&h<best)best=h;}}
 else{st[s++]=q->a;st[s++]=(int)(q-nd)+1;}}return best;}
void ombre(float*tri,int nt,float*P,float*M,int np,int nr,float porte,int sol,float*out){T=tri;id=malloc(nt*4);ce=malloc(nt*12);nd=malloc(sizeof(N)*(nt*2+4));nn=0;for(int i=0;i<nt;i++){id[i]=i;for(int c=0;c<3;c++)ce[i*3+c]=(tri[i*9+c]+tri[i*9+3+c]+tri[i*9+6+c])/3;}if(nt)build(0,nt);
 for(int i=0;i<np;i++){float*n=M+i*3,u[3],w[3],o[3];float a=fabsf(n[2])<.9f?0:1,z=fabsf(n[2])<.9f?1:0;u[0]=0*n[2]-z*n[1];u[1]=z*n[0]-a*n[2];u[2]=a*n[1];float l=sqrtf(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]);if(l<1e-6f){out[i]=0;continue;}for(int c=0;c<3;c++)u[c]/=l;w[0]=n[1]*u[2]-n[2]*u[1];w[1]=n[2]*u[0]-n[0]*u[2];w[2]=n[0]*u[1]-n[1]*u[0];for(int c=0;c<3;c++)o[c]=P[i*3+c]+n[c]*.012f;float s=0,rot=(float)((i*2654435761u)>>8)/16777216.f*6.2831853f;
  for(int k=0;k<nr;k++){float h=sqrtf((k+.5f)/nr),g=k*2.39996323f+rot,cx=cosf(g)*h,cy=sinf(g)*h,cz=sqrtf(1-h*h),d[3];for(int c=0;c<3;c++)d[c]=u[c]*cx+w[c]*cy+n[c]*cz;float t=nt?ray(o,d,porte):porte;if(sol&&d[2]<-1e-4f){float g_=-(o[2])/d[2];if(g_>=0&&g_<t)t=g_*1.f;if(o[2]<0)t=t<.2f?t:.2f;}if(t<porte)s+=1-t/porte*.85f;}out[i]=s/nr;}
 free(id);free(ce);free(nd);}

/* where rays meet: out = distance (tm when nothing), num = triangle */
void rayons(float*tri,int nt,float*O,float*D,int n,float tm,float*out){T=tri;id=malloc(nt*4);ce=malloc(nt*12);nd=malloc(sizeof(N)*(nt*2+4));nn=0;for(int i=0;i<nt;i++){id[i]=i;for(int c=0;c<3;c++)ce[i*3+c]=(tri[i*9+c]+tri[i*9+3+c]+tri[i*9+6+c])/3;}build(0,nt);for(int i=0;i<n;i++)out[i]=ray(O+i*3,D+i*3,tm);free(id);free(ce);free(nd);}
