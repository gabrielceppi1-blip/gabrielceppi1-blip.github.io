// The time of day and the weather: one number from 0 to 24 and five from 0 to 1 give all the light of a place. Nothing here jumps: every value is drawn between two moments, and the sun has gone out before the moon comes on.
const mix=(a,b,t)=>typeof a==='number'?a+(b-a)*t:a.map((x,i)=>x+(b[i]-x)*t),lisse=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},borne=(x,a,b)=>Math.min(b,Math.max(a,x));
export const LEVER=6,COUCHER=19.6;
/** h; zen: top of the sky; hor: its foot; halo: around the sun; sol: colour of the light, force; amb: the light of the sky on things; bru: colour of the haze, cha: what the light adds to it; expo, sat: the print; nua: colour of the clouds in the light, omb: in their shade. All in linear light. Never black: the night is blue and clear. */
const M=[
 {h:0,zen:[.030,.058,.150],hor:[.075,.125,.235],halo:[.05,.07,.12],sol:[.60,.76,1],force:1.55,amb:1.55,bru:[.085,.130,.230],cha:[.05,.07,.12],expo:1.62,sat:1.10,nua:[.17,.22,.34],omb:[.055,.080,.150]},
 {h:4.6,zen:[.034,.064,.160],hor:[.095,.140,.245],halo:[.07,.07,.10],sol:[.60,.76,1],force:1.35,amb:1.55,bru:[.095,.138,.235],cha:[.06,.07,.11],expo:1.60,sat:1.10,nua:[.18,.22,.33],omb:[.060,.085,.150]},
 {h:5.7,zen:[.095,.165,.36],hor:[.62,.44,.36],halo:[1.0,.42,.17],sol:[1,.52,.28],force:.15,amb:1.75,bru:[.36,.33,.38],cha:[.50,.26,.14],expo:1.46,sat:1.12,nua:[.95,.55,.40],omb:[.20,.20,.30]},
 {h:6.8,zen:[.150,.300,.64],hor:[.98,.72,.50],halo:[1.7,.86,.36],sol:[1,.68,.40],force:4.6,amb:1.80,bru:[.58,.54,.55],cha:[.95,.56,.27],expo:1.26,sat:1.13,nua:[1.55,1.08,.76],omb:[.36,.36,.46]},
 {h:9,zen:[.140,.330,.80],hor:[.66,.82,1.02],halo:[1.2,1.0,.72],sol:[1,.87,.68],force:7.4,amb:1.85,bru:[.50,.62,.78],cha:[.70,.56,.36],expo:1.16,sat:1.12,nua:[1.75,1.62,1.46],omb:[.50,.58,.72]},
 {h:12.8,zen:[.125,.310,.82],hor:[.60,.80,1.06],halo:[1.0,.98,.86],sol:[1,.93,.80],force:8.4,amb:1.90,bru:[.50,.64,.84],cha:[.50,.46,.36],expo:1.10,sat:1.12,nua:[1.80,1.76,1.70],omb:[.54,.63,.78]},
 {h:16,zen:[.130,.310,.78],hor:[.70,.80,.94],halo:[1.3,1.02,.66],sol:[1,.84,.60],force:7.6,amb:1.85,bru:[.54,.60,.72],cha:[.80,.58,.33],expo:1.15,sat:1.13,nua:[1.80,1.58,1.32],omb:[.50,.56,.70]},
 {h:18.2,zen:[.145,.285,.62],hor:[1.02,.74,.46],halo:[1.9,.92,.34],sol:[1,.66,.36],force:6.0,amb:1.80,bru:[.62,.52,.48],cha:[1.10,.60,.25],expo:1.20,sat:1.15,nua:[1.70,1.12,.72],omb:[.42,.38,.48]},
 {h:19.3,zen:[.130,.200,.44],hor:[1.10,.50,.25],halo:[1.9,.62,.16],sol:[1,.45,.19],force:2.2,amb:1.85,bru:[.52,.37,.38],cha:[1.05,.40,.14],expo:1.36,sat:1.16,nua:[1.50,.68,.42],omb:[.30,.24,.36]},
 {h:20.3,zen:[.070,.125,.32],hor:[.46,.27,.29],halo:[.70,.25,.14],sol:[.62,.70,1],force:.10,amb:1.80,bru:[.20,.21,.32],cha:[.22,.12,.10],expo:1.56,sat:1.12,nua:[.44,.29,.34],omb:[.12,.13,.23]},
 {h:21.6,zen:[.034,.066,.170],hor:[.095,.145,.265],halo:[.06,.08,.13],sol:[.60,.76,1],force:1.35,amb:1.60,bru:[.095,.140,.245],cha:[.05,.07,.12],expo:1.62,sat:1.10,nua:[.19,.24,.36],omb:[.060,.088,.160]},
 {h:24}];M[M.length-1]={...M[0],h:24};
/** Where the sun stands [east, up, south], long as one; the moon does the same half a day later. */
export function astre(h,nuit){const d=nuit?((h+24-COUCHER-1.1)%24)/(24-(COUCHER-LEVER)-2.2):(h-LEVER)/(COUCHER-LEVER),a=Math.PI*(1-d),e=Math.sin(Math.PI*borne(d,-.15,1.15))*(nuit?.78:.86);const c=Math.cos(a),s=.46+.30*Math.sin(Math.PI*borne(d,0,1)),l=Math.hypot(c,e,s);return[c/l,e/l,s/l]}
export const TEMPS_CLAIR={nuages:.32,brume:0,pluie:0,neige:0,mouille:0,flaques:0};
/** Everything for an hour h and a weather w. */
export function etat(h,w=TEMPS_CLAIR){h=((h%24)+24)%24;let i=0;while(i<M.length-2&&M[i+1].h<=h)i++;const a=M[i],b=M[i+1],t=(h-a.h)/(b.h-a.h),E={};for(const k in a)if(k!=='h')E[k]=mix(a[k],b[k],t);
 const nuit=h<LEVER-.35||h>COUCHER+.55,cap=astre(h,nuit);E.cap=cap;E.h=h;E.nuit=h<12?1-lisse(4.9,6.3,h):lisse(19.5,21.1,h);E.lune=astre(h,true);E.soleil=astre(h,false);E.jour=1-E.nuit;
 /* the light goes out near the horizon: the sun and the moon change places in the dark */const bas=lisse(.015,.10,cap[1]);E.force*=bas;
 const n=lisse(.35,1,w.nuages??0),p=w.pluie??0,gris=v=>{const l=v[0]*.3+v[1]*.55+v[2]*.15;return v.map((x,k)=>x+(l*[.93,1,1.10][k]-x)*.72*n)};
 E.force*=1-.80*n;E.sol=mix(E.sol,[.86,.93,1],.5*n);for(const k of['zen','hor','halo','bru','nua','omb'])E[k]=gris(E[k]);E.zen=mix(E.zen,E.hor.map(x=>x*.82),.55*n);E.halo=E.halo.map(x=>x*(1-.7*n));E.cha=E.cha.map(x=>x*(1-.75*n));E.amb*=1+.30*n;E.expo*=1+.10*n;
 E.nuages=w.nuages??0;E.dens=.0011+.0075*(w.brume??0)+.0022*p+.0030*(w.neige??0);E.bru=mix(E.bru,mix(E.hor,E.bru,.4),.6*(w.brume??0));E.pluie=p;E.neige=w.neige??0;E.mouille=Math.max(w.mouille??0,p*.9);E.flaques=w.flaques??0;E.lampes=Math.max(h<12?1-lisse(6.0,7.1,h):lisse(18.6,19.7,h),.75*n*lisse(.5,1,p));/* the lamps are lit in the evening, and in heavy rain */
 E.film={expo:E.expo,sat:E.sat,ct:.20,pied:.20,froid:mix([-.004,.001,.012],[-.004,.002,.020],E.nuit),chaud:mix([1.045,1,.925],[1.02,1,.98],Math.max(E.nuit,.6*n))};return E}
// ---------- a match: when it begins, how fast the day goes, what the sky does; the same for all who know the number ----------
const de=g=>()=>{g|=0;g=g+0x6D2B79F5|0;let t=Math.imul(g^g>>>15,1|g);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
/** graine: a number drawn by who makes the match; o: {duree: seconds a match lasts, avance: hours that go by in it, neige: the place has snow}. Gives a(t): {h, w} at t seconds, for whoever arrives in the middle too. */
export function tirage(graine,o={}){const r=de(graine),k=r(),dur=o.duree??900,av=o.avance??(3+2*r()),h0=k<.17?20.2+r()*3.2/* night */:k<.33?17.2+r()*.9/* the sun goes down */:k<.47?6.3+r()*1.2/* morning */:k<.58?15.6+r()*1.2/* it will be night at the end */:8.5+r()*6,v=av/dur,q=r(),L=[];
 if(q<.17){const a=dur*(r()*.6-.15),d=dur*(.35+.4*r());L.push({g:'pluie',a,b:a+d,f:.55+.45*r()})}else if(q<.40)L.push({g:'nuages',a:-1e9,b:1e9,f:.62+.25*r()});else if(q<.55)L.push({g:'brume',a:-1e9,b:dur*(.4+.5*r()),f:.35+.4*r()});const nu=.18+.30*r();
 return{graine,h0,v,meteo:L,a(t){const w={...TEMPS_CLAIR,nuages:nu};for(const m of L){const f=m.f*lisse(m.a,m.a+70,t)*(1-lisse(m.b-60,m.b,t));if(m.g==='pluie'){w.nuages=Math.max(w.nuages,.95*lisse(m.a-60,m.a+20,t)*(1-lisse(m.b,m.b+90,t)));w.pluie=f;/* the ground gets wet, then dries slowly */w.mouille=lisse(m.a,m.a+45,t)*(1-lisse(m.b,m.b+240,t));w.flaques=lisse(m.a+30,m.a+170,t)*(1-lisse(m.b+30,m.b+420,t))}else w[m.g]=Math.max(w[m.g]??0,f)}return{h:(h0+v*t)%24,w}}}}
/** How far one sees: the bots use the same number as the eye. 1 by a clear day. */
export const portee=E=>borne(1-.42*lisse(.002,.009,E.dens)-.22*E.nuit*(1-.4*E.lampes*.5)-.10*E.pluie,.45,1);
