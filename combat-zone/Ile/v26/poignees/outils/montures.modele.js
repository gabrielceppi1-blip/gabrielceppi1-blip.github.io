// Where the sights, the grips, the bipods and the lamps are fixed on each weapon, measured on the metal (V2.6). Most of our weapons have no rail where a piece goes: a small rail on a foot cut to the shape of the weapon is added there (pieces « mt_… », plus_armes_montures), and the piece closes on it.
// Each line: [place, height of the face of the rail, from, to (along the barrel), 1 when the rail is ours, height on the side]. Metres, axes of fusils.js. o: above, d: below, b: below for the bipod, l: lamp (at the side, or under a pistol).
const MONTE={
/*TABLE*/
};
/** How deep the rail goes into the jaws of each piece, and which part of it holds the rail (behind, ahead of its own origin). */
const FOND={opt_point:.0075,opt_holo:.0064,opt_x4:.0059,opt_x6:.0050,lampe:.0074},PIED={opt_point:[-.009,.045],opt_holo:[-.036,.043],opt_x4:[-.008,.074],opt_x6:[-.054,.054],poignee:[-.019,.019],mt_angle:[-.050,.050],mt_bipied:[-.020,.020],lampe:[-.009,.029]};
/** The place of the piece k (its model, its size s) on the weapon: [ahead, height], the side for a lamp; null when nothing was measured. m: name of the rail to show, if it is ours. */
export function tient(a,c,k,s=1){const m=MONTE[a.n]?.[c];if(!m)return null;const[f0,f1]=(PIED[k]??[0,0]).map(v=>v*s),lo=m[2]-f0,hi=m[3]-f1,x=lo<=hi?Math.min(hi,Math.max(lo,m[0])):(lo+hi)/2,f=(FOND[k]??0)*s;return{x,y:c==='o'?m[1]-f:c==='l'&&a.side[2]?m[5]:-m[1]+f,z:c==='l'&&a.side[2]?m[1]-f:0,m:m[4]?'mt_'+a.m+'_'+c:''}}
/** A longer or wider magazine grows below the weapon only, in the shop and on the ground as in the hand: its top stays in the well. */
export function allonge(o,b,sx,sy){const k=sx+'_'+sy;for(const m of o.children){if(!m.isMesh)continue;const g=m.userData.g0??=m.geometry;if(k==='1_1'){m.geometry=g;continue}const L=m.userData.L0??={};m.geometry=L[k]??=(()=>{const h=g.clone(),P=h.attributes.position=h.attributes.position.clone();let a=9,z=-9;for(let i=0;i<P.count;i++)if(Math.abs(P.getY(i)-b+.06)<.02){a=Math.min(a,P.getX(i));z=Math.max(z,P.getX(i))}const C=z>=a?(a+z)/2:0;for(let i=0;i<P.count;i++){const v=P.getY(i),t=Math.min(1,Math.max(0,(b-.004-v)/.030)),u=t*t*(3-2*t);if(v<b)P.setY(i,b+(v-b)*sy*(sy>1?1.12:1));P.setX(i,C+(P.getX(i)-C)*(1+(sx-1)*u))}h.computeBoundingSphere();h.computeBoundingBox();return h})()}o.scale.set(1,1,1)}
/** Where the barrel truly ends, when it is not the point of the flame: [ahead, height, aside]. */
export const BOUT={'MP5':[.2781,0,0],'L96A1':[.8600,-.0010,0],'AUG A3':[.3575,.0005,.0021],'SCAR-L':[.5865,0,-.0014],'Vector':[.2460,.0050,-.0016],'M9':[.1250,.0141,0]};
/** Loose bits of some models, brought back against the weapon: [box, way], in metres; 1 at the end: folded away inside. */
const COLLE={
/*COLLE*/
};
export function recolle(a){const R=COLLE[a.n];if(!R)return;a.o.updateMatrixWorld(true);a.o.traverse(m=>{const g=m.isMesh&&m.geometry;if(!g||g.userData.colle||m.userData.acc)return;g.userData.colle=1;const P=g.attributes.position;let v=0;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);for(const r of R)if(x>r[0]&&x<r[3]&&y>r[1]&&y<r[4]&&z>r[2]&&z<r[5]){r[9]?P.setXYZ(i,0,(r[1]+r[4])/2,(r[2]+r[5])/2):P.setXYZ(i,x+r[6],y+r[7],z+r[8]);v=1;break}}if(v)P.needsUpdate=true})}
/** In the hands of the others: the light shapes that had lost a barrel or a stock are replaced (plus_armes_loin26). */
const LOIN=new Set(['m4','m4_crosse','sa','lance6','m60','ballista','vss','vss_lunette','vss_crosse','ksr','mg42','pkm','ksr_lunette','bl_lunette','svd_lunette','ballista_lunette','vks_lunette']);
export const loin=L=>{for(const p of L)if(LOIN.has(p[0]))p[0]='lo_'+p[0];return L};
