// What the builder and the page share about the ground of MONTAMBRE 2: 1 point a metre, N a side (M2_COTE: read in m2_carte.json by publier.py and said by the page before the game; 1537 without it), the middle at 0. x to the east, z to the south (y north = -z).
export const N=(globalThis.M2_COTE|0)||1537,R=(N-1)/2,HORS=R+400/* from there on: open sea (the ship of the duels) */;export const min=Math.min,max=Math.max,abs=Math.abs,hyp=Math.hypot,borne=(x,a,b)=>min(b,max(a,x)),lisse=(a,b,x)=>{x=borne((x-a)/(b-a),0,1);return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
export const de=(x,y,k=0)=>{let h=Math.imul(Math.round(x*64),374761393)+Math.imul(Math.round(y*64),668265263)+Math.imul(k*997+13,1274126177)|0;h=Math.imul(h^h>>>13,1103515245);h^=h>>>16;h=Math.imul(h,1540483477);h^=h>>>15;return(h>>>0)/4294967296};
export const grain=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return(de(i,j)*(1-u)+de(i+1,j)*u)*(1-v)+(de(i,j+1)*(1-u)+de(i+1,j+1)*u)*v};
export const lit=(H,x,z)=>{if(x>HORS||x<-HORS||z>HORS||z<-HORS)return -15;const c=borne(x+R,0,N-1.001),r=borne(z+R,0,N-1.001),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(H[k]*(1-b)+H[k+1]*b)*(1-a)+(H[k+N]*(1-b)+H[k+N+1]*b)*a};
/** Inside a line of points that closes. */
export const dedans=(P,x,y)=>{let k=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[c,d]=P[j];if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)k=!k}return k};

