// Who is there: the kinds of the bots of a match, the body of the player, the outfits.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),B=cz.BR,G=B.G,AI=cz.AI;const o={};
o.tenues=cz.C.a.tenues.join(' ');o.tenue=cz.C.a.tenue;
if(A?.tenue){cz.C.a.tenue=A.tenue;cz.C.save()}
if(A?.m){calm(0);cz.begin(A.m,undefined,A.carte);for(let i=0;i<200&&!G.on;i++)await zz(200);for(let i=0;i<60&&document.getElementById('charge').style.display!=='none';i++)await zz(200);calm(1);go(A.s??5);const n={};for(const a of AI.actors)n[a.kind+(a.team!==undefined&&A.m!=='solo'?' '+a.team:'')]=(n[a.kind+(a.team!==undefined&&A.m!=='solo'?' '+a.team:'')]??0)+1;o.acteurs=n;o.total=AI.actors.length}
return JSON.stringify(o,null,1)
