// The press: pictures squeezed into the blocks of the graphics card. Our own code. clang --target=wasm32 -O3 -msimd128
#include <stdint.h>
#ifdef __wasm_simd128__
#include <wasm_simd128.h>
#endif
typedef float f4 __attribute__((vector_size(16)));typedef int32_t i4 __attribute__((vector_size(16)));typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;
extern u8 __heap_base;
__attribute__((export_name("base"))) u32 base(){return ((u32)&__heap_base+63)&~63u;}
static float lin_[256];static u8 enc_[4097];
__attribute__((export_name("pt"))) u32 pt(int i){return i?(u32)enc_:(u32)lin_;}
#define SP(x) ((f4){x,x,x,x})
static inline f4 mn(f4 a,f4 b){i4 m=a<b;return (f4)(((i4)a&m)|((i4)b&~m));}
static inline f4 mx(f4 a,f4 b){i4 m=a>b;return (f4)(((i4)a&m)|((i4)b&~m));}
static inline float sum(f4 a){f4 b=a+__builtin_shufflevector(a,a,2,3,0,1);return b[0]+b[1];}
/* four sums at once */
static inline f4 som4(f4 a,f4 b,f4 c,f4 d){f4 e=__builtin_shufflevector(a,b,0,4,1,5)+__builtin_shufflevector(a,b,2,6,3,7),f=__builtin_shufflevector(c,d,0,4,1,5)+__builtin_shufflevector(c,d,2,6,3,7);return __builtin_shufflevector(e,f,0,1,4,5)+__builtin_shufflevector(e,f,2,3,6,7);}
static inline float hmn(f4 a){float x=a[0]<a[1]?a[0]:a[1],y=a[2]<a[3]?a[2]:a[3];return x<y?x:y;}
static inline float hmx(f4 a){float x=a[0]>a[1]?a[0]:a[1],y=a[2]>a[3]?a[2]:a[3];return x>y?x:y;}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ab(float x){return x<0?-x:x;}
// ---- 16 bytes a block, one line of colours, 16 steps (mode 6) ----
typedef struct{f4 c[4][4];f4 al[4];}Bl;
/* the weights of the 16 steps, out of 64: (273 i + 32) >> 6 */
typedef struct{int q[2][4],p[2];float e[2][4];}Q;
static inline void quant(const float e[2][4],Q*o,int nc,int plein){const f4 pd=nc==4?(f4){1,1,1,1}:(f4){1,1,1,0};for(int k=0;k<2;k++){f4 v=(f4)wasm_v128_load(e[k]),q0=mn(mx((f4)wasm_f32x4_floor((v128_t)(v*SP(.5f)+SP(.5f))),SP(0.f)),SP(127.f)),q1=mn(mx((f4)wasm_f32x4_floor((v128_t)(v*SP(.5f))),SP(0.f)),SP(127.f)),a=q0*SP(2.f),b=q1*SP(2.f)+SP(1.f),da=(v-a)*(v-a)*pd,db=(v-b)*(v-b)*pd;int p=(nc==4&&plein)||sum(db)<sum(da);f4 q=p?q1:q0;if(nc<4)q[3]=127;o->p[k]=p;wasm_v128_store(o->q[k],wasm_i32x4_trunc_sat_f32x4((v128_t)q));wasm_v128_store(o->e[k],(v128_t)(p?b:a));if(nc<4)o->e[k][3]=254+p;}}
/* the nearest of the 16 steps for each point, and the error; w: the true weights (out of 64) */
static inline float pas_(const Bl*b,const Q*q,int nc,i4 ix[4]){float d[4],L=0;for(int c=0;c<nc;c++){d[c]=q->e[1][c]-q->e[0][c];L+=d[c]*d[c];}f4 E_=SP(0.f);if(L<1e-6f){for(int j=0;j<4;j++){ix[j]=(i4){0,0,0,0};for(int c=0;c<nc;c++){f4 r=b->c[c][j]-SP(q->e[0][c]);E_+=r*r;}}return sum(E_);}
 float k=15.f/L;for(int j=0;j<4;j++){f4 t=SP(.5f);for(int c=0;c<nc;c++)t+=(b->c[c][j]-SP(q->e[0][c]))*SP(d[c]*k);t=mn(mx(t,SP(0.f)),SP(15.f));i4 i=__builtin_convertvector(t,i4);ix[j]=i;f4 w=__builtin_convertvector((i*(i4){273,273,273,273}+(i4){32,32,32,32})>>6,f4)*SP(1.f/64.f);for(int c=0;c<nc;c++){f4 r=b->c[c][j]-(SP(q->e[0][c])+w*SP(d[c]));E_+=r*r;}}return sum(E_);}
/* the two ends that suit these steps best */
static inline int droite(const Bl*b,const i4 ix[4],int nc,float e[2][4]){f4 A=SP(0.f),B=SP(0.f),C=SP(0.f),X[4]={A,A,A,A},Y[4]={A,A,A,A};for(int j=0;j<4;j++){f4 w=__builtin_convertvector(ix[j],f4)*SP(1.f/15.f),v=SP(1.f)-w;A+=v*v;B+=v*w;C+=w*w;for(int c=0;c<nc;c++){X[c]+=v*b->c[c][j];Y[c]+=w*b->c[c][j];}}
 f4 q=som4(A,B,C,C);float a=q[0],h=q[1],g=q[2],D=a*g-h*h;if(ab(D)<1e-4f)return 0;D=1.f/D;f4 x=som4(X[0],X[1],X[2],X[3]),y=som4(Y[0],Y[1],Y[2],Y[3]),z=SP(0.f),t=SP(255.f),u=mn(mx((x*SP(g)-y*SP(h))*SP(D),z),t),w=mn(mx((y*SP(a)-x*SP(h))*SP(D),z),t);if(nc<4)u[3]=w[3]=255;wasm_v128_store(e[0],(v128_t)u);wasm_v128_store(e[1],(v128_t)w);return 1;}
static float bloc6(const Bl*b,int nc,int plein,u64*out){float m[4],V[4][4];f4 r[4][4];const f4 Z=SP(0.f);{f4 q=som4(b->c[0][0]+b->c[0][1]+b->c[0][2]+b->c[0][3],b->c[1][0]+b->c[1][1]+b->c[1][2]+b->c[1][3],b->c[2][0]+b->c[2][1]+b->c[2][2]+b->c[2][3],nc==4?b->c[3][0]+b->c[3][1]+b->c[3][2]+b->c[3][3]:SP(1020.f))*SP(1.f/16);wasm_v128_store(m,(v128_t)q);}
 for(int c=0;c<nc;c++)for(int j=0;j<4;j++)r[c][j]=b->c[c][j]-SP(m[c]);
 #define CV(i,k) (r[i][0]*r[k][0]+r[i][1]*r[k][1]+r[i][2]*r[k][2]+r[i][3]*r[k][3])
 {f4 q=som4(CV(0,0),CV(0,1),CV(0,2),CV(1,1)),w=nc==4?som4(CV(1,2),CV(2,2),CV(0,3),CV(1,3)):som4(CV(1,2),CV(2,2),Z,Z);V[0][0]=q[0];V[0][1]=V[1][0]=q[1];V[0][2]=V[2][0]=q[2];V[1][1]=q[3];V[1][2]=V[2][1]=w[0];V[2][2]=w[1];V[0][3]=V[3][0]=w[2];V[1][3]=V[3][1]=w[3];if(nc==4){f4 y=som4(CV(2,3),CV(3,3),Z,Z);V[2][3]=V[3][2]=y[0];V[3][3]=y[1];}}
 int g=0;for(int i=1;i<nc;i++)if(V[i][i]>V[g][g])g=i;float a[4]={0,0,0,0};for(int i=0;i<nc;i++)a[i]=V[g][i];float e[2][4]={{m[0],m[1],m[2],m[3]},{m[0],m[1],m[2],m[3]}};
 if(V[g][g]>.01f){for(int n=0;n<3;n++){float t[4],M=0;for(int i=0;i<nc;i++){t[i]=0;for(int k=0;k<nc;k++)t[i]+=V[i][k]*a[k];if(ab(t[i])>M)M=ab(t[i]);}if(M<1e-9f)break;for(int i=0;i<nc;i++)a[i]=t[i]/M;}
  float L=0;for(int i=0;i<nc;i++)L+=a[i]*a[i];L=1.f/__builtin_sqrtf(L);f4 lo=SP(1e9f),hi=SP(-1e9f);for(int j=0;j<4;j++){f4 t=SP(0.f);for(int i=0;i<nc;i++)t+=r[i][j]*SP(a[i]*L);lo=mn(lo,t);hi=mx(hi,t);}float l=hmn(lo),h=hmx(hi);for(int i=0;i<nc;i++){e[0][i]=cl(m[i]+a[i]*L*l,0,255);e[1][i]=cl(m[i]+a[i]*L*h,0,255);}}
 Q q,z;i4 ix[4],iz[4];quant(e,&q,nc,plein);float er=pas_(b,&q,nc,ix);for(int n=0;n<2&&er>(n?400.f:24.f);n++){if(!droite(b,ix,nc,e))break;quant(e,&z,nc,plein);float f=pas_(b,&z,nc,iz);if(f>=er)break;er=f;q=z;for(int j=0;j<4;j++)ix[j]=iz[j];}
 v128_t v=wasm_u8x16_narrow_i16x8(wasm_i16x8_narrow_i32x4((v128_t)ix[0],(v128_t)ix[1]),wasm_i16x8_narrow_i32x4((v128_t)ix[2],(v128_t)ix[3]));int s=(wasm_u8x16_extract_lane(v,0)&8)?1:0;if(s)v=wasm_i8x16_sub(wasm_i8x16_splat(15),v);
 v=wasm_v128_or(wasm_v128_and(v,wasm_i16x8_splat(255)),wasm_i16x8_shl(wasm_u16x8_shr(v,8),4));u64 N=(u64)wasm_i64x2_extract_lane(wasm_u8x16_narrow_i16x8(v,v),0),A=64;int o=7;for(int c=0;c<4;c++){A|=(u64)q.q[s][c]<<o;o+=7;A|=(u64)q.q[1^s][c]<<o;o+=7;}A|=(u64)q.p[s]<<63;out[0]=A;out[1]=(u64)q.p[1^s]|(N&7)<<1|(N&~(u64)15);return er;}
static inline void ligne(v128_t p,Bl*b,int j){v128_t r=wasm_i8x16_shuffle(p,p,0,4,8,12,1,5,9,13,2,6,10,14,3,7,11,15),lo=wasm_u16x8_extend_low_u8x16(r),hi=wasm_u16x8_extend_high_u8x16(r);b->c[0][j]=(f4)wasm_f32x4_convert_i32x4(wasm_u32x4_extend_low_u16x8(lo));b->c[1][j]=(f4)wasm_f32x4_convert_i32x4(wasm_u32x4_extend_high_u16x8(lo));b->c[2][j]=(f4)wasm_f32x4_convert_i32x4(wasm_u32x4_extend_low_u16x8(hi));b->c[3][j]=(f4)wasm_f32x4_convert_i32x4(wasm_u32x4_extend_high_u16x8(hi));}
static inline void prend(const u8*s,int W,int H,int x,int y,Bl*b){for(int j=0;j<4;j++){int yy=y+j<H?y+j:H-1;const u8*r=s+yy*W*4;if(x+4<=W)ligne(wasm_v128_load(r+x*4),b,j);else{u32 q[4];for(int i=0;i<4;i++)q[i]=((const u32*)r)[x+i<W?x+i:W-1];ligne(wasm_v128_load(q),b,j);}}}
__attribute__((export_name("bc7"))) float bc7(const u8*s,int W,int H,u64*out,int alpha){float er=0;Bl b;for(int y=0;y<H;y+=4)for(int x=0;x<W;x+=4){prend(s,W,H,x,y,&b);int nc=3,plein=0;if(alpha){float l=255;for(int j=0;j<4;j++){float v=hmn(b.c[3][j]);if(v<l)l=v;}if(l<255)nc=4;else plein=1;if(l<16){/* what is cut out has no colour of its own: it takes the one of its neighbours, and leaves them the whole line */float n=0,m[3]={0,0,0};for(int j=0;j<4;j++)for(int i=0;i<4;i++)if(b.c[3][j][i]>=16){n+=1;for(int c=0;c<3;c++)m[c]+=b.c[c][j][i];}if(n>0)for(int j=0;j<4;j++)for(int i=0;i<4;i++)if(b.c[3][j][i]<16)for(int c=0;c<3;c++)b.c[c][j][i]=m[c]/n;}}/* a full block beside holes stays full */if(plein){for(int j=0;j<4;j++)b.c[3][j]=SP(255.f);nc=4;}er+=bloc6(&b,nc,plein,out);out+=2;}return er;}
// ---- one number for each point, 8 bytes: two ends and six steps between them ----
static inline u64 val(const u8*p,int st){int lo=255,hi=0;for(int i=0;i<16;i++){int v=p[i*st];if(v<lo)lo=v;if(v>hi)hi=v;}u64 o=(u64)hi|(u64)lo<<8;if(hi==lo)return o;float f=7.f/(hi-lo);for(int i=0;i<16;i++){int s=(int)((hi-p[i*st])*f+.5f),c=s==0?0:s==7?1:s+1;o|=(u64)c<<(16+i*3);}return o;}
/* the same, its two ends moved to where the points are best served */
static inline float val_(const float*v,int hi,int lo,int*ix){float er=0,d=(float)(lo-hi),k=d!=0?7.f/d:0;for(int i=0;i<16;i++){float t=(v[i]-hi)*k+.5f;int s=(int)(t<0?0:t>7?7:t);ix[i]=s;float e=v[i]-(hi+d*s*(1.f/7));er+=e*e;}return er;}
static u64 fin(const u8*p,int st){float v[16];int lo=255,hi=0,ix[16],iy[16];for(int i=0;i<16;i++){int q=p[i*st];v[i]=q;if(q<lo)lo=q;if(q>hi)hi=q;}u64 o=(u64)hi|(u64)lo<<8;if(hi==lo)return o;float er=val_(v,hi,lo,ix);
 for(int n=0;n<3&&er>.3f;n++){float a=0,b=0,c=0,x=0,y=0;for(int i=0;i<16;i++){float w=ix[i]*(1.f/7),u=1-w;a+=u*u;b+=u*w;c+=w*w;x+=u*v[i];y+=w*v[i];}float D=a*c-b*b;if(ab(D)<1e-4f)break;int h=(int)(cl((x*c-y*b)/D,0,255)+.5f),l=(int)(cl((y*a-x*b)/D,0,255)+.5f);if(h<=l||(h==hi&&l==lo))break;float e=val_(v,h,l,iy);if(e>=er)break;er=e;hi=h;lo=l;for(int i=0;i<16;i++)ix[i]=iy[i];}
 o=(u64)hi|(u64)lo<<8;for(int i=0;i<16;i++){int s=ix[i],c=s==0?0:s==7?1:s+1;o|=(u64)c<<(16+i*3);}return o;}
static inline void octets(const u8*s,int W,int H,int x,int y,u32*p){for(int j=0;j<4;j++){int yy=y+j<H?y+j:H-1;const u32*r=(const u32*)s+yy*W;for(int i=0;i<4;i++)p[j*4+i]=r[x+i<W?x+i:W-1];}}
__attribute__((export_name("bc5"))) void bc5(const u8*s,int W,int H,u64*out){u32 p[16];for(int y=0;y<H;y+=4)for(int x=0;x<W;x+=4){octets(s,W,H,x,y,p);*out++=val((u8*)p,4);*out++=val((u8*)p+1,4);}}
/* q 0: x and y of a relief; 1: the third number alone (8 bytes) */
__attribute__((export_name("bcf"))) void bcf(const u8*s,int W,int H,u64*out,int q){u32 p[16];for(int y=0;y<H;y+=4)for(int x=0;x<W;x+=4){octets(s,W,H,x,y,p);if(q)*out++=fin((u8*)p+2,4);else{*out++=fin((u8*)p,4);*out++=fin((u8*)p+1,4);}}}
// ---- 8 bytes: two colours and two between them (the same sums as before, faster) ----
static inline u64 coul(const u32*p32){Bl bl;for(int j=0;j<4;j++)ligne(wasm_v128_load(p32+j*4),&bl,j);const f4*R=bl.c[0],*G=bl.c[1],*B=bl.c[2];
 float r=sum(R[0]+R[1]+R[2]+R[3])/16,g=sum(G[0]+G[1]+G[2]+G[3])/16,b=sum(B[0]+B[1]+B[2]+B[3])/16;f4 a=SP(0.f),c=a,d=a,e=a,f=a,h=a;for(int j=0;j<4;j++){f4 x=R[j]-SP(r),y=G[j]-SP(g),z=B[j]-SP(b);a+=x*x;c+=x*y;d+=x*z;e+=y*y;f+=y*z;h+=z*z;}float xx=sum(a),xy=sum(c),xz=sum(d),yy=sum(e),yz=sum(f),zz=sum(h);
 float u=.6f,v=.7f,q=.4f;if(xx>yy&&xx>zz){u=xx;v=xy;q=xz;}else if(yy>zz){u=xy;v=yy;q=yz;}else if(zz>0){u=xz;v=yz;q=zz;}for(int i=0;i<3;i++){float A=xx*u+xy*v+xz*q,C=xy*u+yy*v+yz*q,D=xz*u+yz*v+zz*q,m=ab(A);if(ab(C)>m)m=ab(C);if(ab(D)>m)m=ab(D);if(m<1e-6f)break;u=A/m;v=C/m;q=D/m;}
 float n=__builtin_sqrtf(u*u+v*v+q*q);if(!(n>0))n=1;u/=n;v/=n;q/=n;f4 lo=SP(1e9f),hi=SP(-1e9f);for(int j=0;j<4;j++){f4 t=(R[j]-SP(r))*SP(u)+(G[j]-SP(g))*SP(v)+(B[j]-SP(b))*SP(q);lo=mn(lo,t);hi=mx(hi,t);}float l=hmn(lo),k=hmx(hi),s=(k-l)/24;l+=s;k-=s;
 #define F5(x) ((int)(cl(x,0,255)*(31.f/255.f)+.5f))
 #define F6(x) ((int)(cl(x,0,255)*(63.f/255.f)+.5f))
 u32 A=F5(r+u*k)<<11|F6(g+v*k)<<5|F5(b+q*k),D=F5(r+u*l)<<11|F6(g+v*l)<<5|F5(b+q*l);if(A<D){u32 t=A;A=D;D=t;}
 float R0=(A>>11)*(255.f/31),G0=(A>>5&63)*(255.f/63),B0=(A&31)*(255.f/31),dr=(D>>11)*(255.f/31)-R0,dg=(D>>5&63)*(255.f/63)-G0,db=(D&31)*(255.f/31)-B0,L=dr*dr+dg*dg+db*db;u64 o=A|(u64)D<<16;if(L>0){L=1/L;u32 bits=0;for(int j=0;j<4;j++){f4 t=((R[j]-SP(R0))*SP(dr)+(G[j]-SP(G0))*SP(dg)+(B[j]-SP(B0))*SP(db))*SP(L);i4 a=t>=SP(1.f/6),b=t>=SP(.5f),c=t>=SP(5.f/6),k=(i4)((a&~b&2)|(b&~c&3)|(c&1));bits|=(u32)(k[0]|k[1]<<2|k[2]<<4|k[3]<<6)<<(j*8);}o|=(u64)bits<<32;}return o;}
__attribute__((export_name("bc1"))) void bc1(const u8*s,int W,int H,u64*out,int alpha){u32 p[16];for(int y=0;y<H;y+=4)for(int x=0;x<W;x+=4){octets(s,W,H,x,y,p);if(alpha)*out++=val((u8*)p+3,4);*out++=coul(p);}}
// ---- the smaller pictures ----
/* k 0: plain mean; 1: colours, the mean of the light; 2: a relief, whose arrows keep their length */
static inline void fleche(float x,float y,float z,u8*o){float l=x*x+y*y+z*z;if(l<1e-6f){o[0]=o[1]=128;o[2]=255;o[3]=255;return;}l=127.5f/__builtin_sqrtf(l);o[0]=(int)(x*l+128.f);o[1]=(int)(y*l+128.f);o[2]=(int)(z*l+128.f);o[3]=255;}
__attribute__((export_name("droit"))) void droit(u8*s,int n){for(int i=0;i<n;i++,s+=4)fleche(s[0]-127.5f,s[1]-127.5f,s[2]-127.5f,s);}
__attribute__((export_name("demi"))) void demi(const u8*s,int W,int H,u8*o,int k){int nw=W>1?W>>1:1,nh=H>1?H>>1:1,sx=W>1?4:0,sy=H>1?W*4:0;for(int y=0;y<nh;y++){const u8*r=s+(H>1?y*2:y)*W*4;for(int x=0;x<nw;x++,o+=4){const u8*a=r+(W>1?x*2:x)*4,*b=a+sx,*c=a+sy,*d=c+sx;
  if(k==2){fleche(a[0]+b[0]+c[0]+d[0]-510.f,a[1]+b[1]+c[1]+d[1]-510.f,a[2]+b[2]+c[2]+d[2]-510.f,o);continue;}if(k==1){for(int i=0;i<3;i++){float v=(lin_[a[i]]+lin_[b[i]]+lin_[c[i]]+lin_[d[i]])*1024.f;o[i]=enc_[(int)(__builtin_sqrtf(v/4096.f)*4096.f+.5f)];}o[3]=(a[3]+b[3]+c[3]+d[3]+2)>>2;}else for(int i=0;i<4;i++)o[i]=(a[i]+b[i]+c[i]+d[i]+2)>>2;}}}
__attribute__((export_name("moins"))) int moins(const u8*s,int n){for(int i=0;i<n;i++)if(s[i*4+3]<250)return 1;return 0;}
/* What would be lost without this size: the smaller one, spread as the card spreads it, against it. s: h lines (even) of W points; d: the lines of the smaller one, from the one before. o: a sum for each square of 16 by 16. n: how many numbers count */
__attribute__((export_name("perte"))) void perte(const u8*s,int W,int h,const u8*d,float*o,int n){int w=W>>1,bw=W>>4;for(int i=0;i<bw*(h>>4);i++)o[i]=0;for(int y=0;y<h;y++){const u8*p=d+((y>>1)+1)*w*4,*q=y&1?p+w*4:p-w*4;const u8*a=s+y*W*4;float*b=o+(y>>4)*bw;for(int x=0;x<W;x++,a+=4){int i=x>>1,j=x&1?(i+1<w?i+1:0):(i?i-1:w-1),e=0;for(int c=0;c<n;c++){int v=((9*p[i*4+c]+3*p[j*4+c]+3*q[i*4+c]+q[j*4+c]+8)>>4)-a[c];e+=v*v;}b[x>>4]+=e;}}}
