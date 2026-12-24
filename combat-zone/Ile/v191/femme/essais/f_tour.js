// The woman everywhere: kinds of the bots in several modes, the player as Louve seen from behind, her outfits, the shop.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),B=cz.BR,G=B.G,AI=cz.AI,o={};
const compte=()=>{const n={};for(const a of AI.actors){const k=a.kind+(a.team===0?' ami':'');n[k]=(n[k]??0)+1}return n};
const entre=async(m,carte,s)=>{if(G.on)B.quit();await zz(500);calm(0);cz.begin(m,undefined,carte);for(let i=0;i<250&&!G.on;i++)await zz(200);for(let i=0;i<80&&document.getElementById('charge').style.display!=='none';i++)await zz(200);calm(1);go(s);return compte()};
o.tenues=cz.C.a.tenues.join(' ');cz.C.a.tenue='louve';cz.C.save();
for(const[m,c,s]of A.L)try{o[m]=await entre(m,c,s)}catch(e){o[m]='RATE '+e.message+' '+(e.stack??'').split('\n')[1]}
return JSON.stringify(o,null,1)
