// The sheet of the woman: one picture for each frame, at its own size (20 dots more at the top: the title bar).
const o={},P=async(n,w,h,L)=>{o[n]=await fiche([['',...L]],1,w,h+20)};
await P('p_visage.jpg',860,996,['louve','attente',.5,[-.40,1.60,-.92],[.01,1.565,-.04],21,0]);
await P('p_louve.jpg',560,996,['louve','attente',.5,[-1.55,1.25,-3.9],[0,.87,0],26.5,0]);
await P('p_banquise.jpg',440,996,['banquise','attente',2.6,[-1.0,1.2,-4.1],[0,.87,0],26.5,0]);
await P('p_eclipse.jpg',440,996,['eclipse','attente',4.4,[1.2,1.2,-4.0],[0,.87,0],26.5,0]);
await P('p_dos.jpg',440,756,['louve','attente',.5,[1.5,1.45,2.9],[0,1.12,0],27,0]);
return o
