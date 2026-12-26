"""The trial ground: monde.js reads the 1537 x 1537 heights; every building that has no model in the link becomes a plain box of its true size (m2_loin.json). The map team replaces all this by its own ground (ile27.js)."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/'
SOL=[
['monde.js',"bytes('hauteur.bin').buffer),N=897;","bytes('hauteur.bin').buffer),N=COTE;"],
['monde.js',"const c=Math.min(Math.max(x+448,0),895.99),r=Math.min(Math.max(z+448,0),895.99),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(H[k]","const c=Math.min(Math.max(x+DEMI,0),COTE-1.01),r=Math.min(Math.max(z+DEMI,0),COTE-1.01),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(H[k]"],
['monde.js',"P.push(c-448,h-drop,r-448)","P.push(c-DEMI,h-drop,r-DEMI)"],
['monde.js',"relief(0,14)","relief(0,DEMI/32)"],
['monde.js',"if(ILE===2&&F['sol_paves_col.webp']){SM=","if(!PL.m2&&ILE===2&&F['sol_paves_col.webp']){SM="],
['monde.js',"await villages({","if(!PL.m2)await villages({"],
['monde.js',"batie=true;ratee=false;","A.boite27={name:'boite27',vue:null,parts:{near:[]},col:{n:0}};for(const n in PL.boites??{}){const[a,b,c,d,e,f]=PL.boites[n],g=new T.BoxGeometry(d,f,e).translate(a+d/2,c+f/2,-(b+e/2)).toNonIndexed(),bb=new T.Box3().setFromBufferAttribute(g.attributes.position),so={o:new Solid(new Float32Array(g.attributes.position.array),true)};for(const[x,y,z,t,s]of PL.boites_ou[n]){const k=t*Math.PI/180;nail({o:so.o,x,y:z,z:-y,c:Math.cos(k),s:Math.sin(k),k:s,r:Math.hypot(Math.max(-a,a+d),Math.max(-b,b+e))*s,R:Math.hypot(d,e,f)*s,lo:z+c*s,hi:z+(c+f)*s,n:'boite27',b:bb},true);const m=new T.Mesh(g,window.M_BOITE??=new T.MeshStandardMaterial({color:0xb9ada0}));m.position.set(x,z,-y);m.rotation.y=k;m.scale.setScalar(s);fixed.add(m)}}batie=true;ratee=false;"],
]
if __name__=='__main__':
    t=open(S+'v26/Final26/monde.js',encoding='utf8').read()
    for f,a,b in SOL: print(t.count(a),a[:70])
    print('Solid import', "from './solide.js'" in t)
