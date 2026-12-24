p='/tmp/claude-0/s/676820219990/scratchpad/v191/pause/neuf/halte.js'; t=open(p,encoding='utf8').read()
def r(a,b):
    global t; assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
# one row up to five, two rows above
r("${A}.ha-rang{top:124u;height:822u;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-template-rows:repeat(8,auto) 1fr;gap:0 36u}",
  "${A}.ha-rang{top:124u;height:822u;display:grid;grid-template-columns:repeat(var(--n),minmax(0,400u));grid-template-rows:repeat(8,auto) 1fr;gap:0 36u}")
r("${A}.ha-mot2{bottom:40u;", """${A}.ha-rang.deux{top:104u;height:878u;grid-template-rows:repeat(2,repeat(7,auto) 1fr)}${A}.ha-rang.deux .ha-cl{grid-row:1/span 8;height:426u}${A}.ha-rang.deux .ha-cl.bas{grid-row:9/span 8;margin-top:22u}
${A}.ha-rang.deux .ha-n{font-size:20u;line-height:1.25}${A}.ha-rang.deux .ha-nom{margin:0;font-size:33u;line-height:1.25}${A}.ha-rang.deux .ha-cl::before{top:22u;height:46u}${A}.ha-rang.deux .ha-im{height:104u;margin-top:4u}${A}.ha-rang.deux b{font-size:22u}${A}.ha-rang.deux em,${A}.ha-rang.deux .plein em{font-size:17u;line-height:1.24}
${A}.ha-rang.deux .ha-im.deux{height:56u;margin-top:8u;justify-items:start}${A}.ha-rang.deux .ha-im.deux img{width:46%;transform:none}${A}.ha-rang.deux .ha-at{display:block;font-size:17u;line-height:1.25;color:#e0d2d6;padding-top:6u;align-self:end}
${A}.ha-mot2{bottom:40u;""")
r("${A}.ha-cl.plein em{font-size:18u}", "${A}.ha-cl.plein em{font-size:18u}")
# the picture: lit, never a dark shape
r("filter:brightness(1.38) drop-shadow(0 10u 12u rgba(10,4,12,.65));", "filter:brightness(1.55) contrast(.86) saturate(1.2) drop-shadow(0 0 1u rgba(255,236,220,.55)) drop-shadow(0 10u 14u rgba(10,4,12,.6));")
r("${A}.ha-cl .ha-im{position:relative;", "${A}.ha-cl .ha-im::before{content:\"\";position:absolute;inset:-6% -4%;background:radial-gradient(ellipse 52% 50% at 50% 52%,rgba(226,196,186,.30),rgba(200,160,160,.12) 58%,transparent)}${A}.ha-cl .ha-im{position:relative;")
# texts bounded: nothing is cut by the box
i=t.index("const ligneAcc=w=>"); j=t.index("function classes(s)")
t=t[:i]+"""/** The accessories in words; in the small boxes the list stops before the box does. */
const ligneAcc=(w,max=1e9)=>{const L=acces(w.n,w.set);if(!L.length)return'Sans accessoire';let h=L[0],i=1;for(;i<L.length;i++){const m=h+', '+L[i][0].toLowerCase()+L[i].slice(1);if(m.length>max-(i<L.length-1?12:0))break;h=m}return esc(h)+(i<L.length?` et ${L.length-i} autre${L.length-i>1?'s':''}`:'')};
/** The key that takes the class i: 1 to 9, then 0. */
const cle=i=>i<9?i+1:i===9?0:'';
"""+t[j:]
i=t.index("function classes(s){"); j=t.index("/** Their pictures are made one by one")
t=t[:i]+"""function classes(s){const neuve=X.neuve(),N=me.classes.length,deux=N>5,n=deux?Math.ceil(N/2):N;
 return`<div class="ha-noir"></div><section class="at-pause"><div class="ha-haut">${lien('Retour','data-retour="1"')}<span class="ha-vif"></span>${lien('Reprendre la partie','data-go=""','ha-suite')}</div><div class="ha-rang${deux?' deux':''}" style="--n:${n}">${me.classes.map((k,i)=>{const la=i===me.choix,W=armesDe(k),m=W.reduce((m,w)=>Math.max(m,acces(w.n,w.set).length),0),A=k.atouts.filter(a=>ATOUTS[a]),mot=[c.phone||cle(i)===''?'':'Touche '+cle(i),la&&(neuve?s.arene==='rd'?'à la prochaine manche':'au prochain retour':'en main')].filter(Boolean).join(', ');return`<button class="ha-cl${la?' ici':''}${m>5?' plein':''}${i>=n?' bas':''}" data-prends="${i}" aria-label="Classe ${esc(k.nom)}"><span class="ha-n">${mot||'&nbsp;'}</span><span class="ha-nom a-moyen">${esc(k.nom)}</span>${W.map((w,j)=>`<span class="ha-im${j?' deux':''}"><img src="${image(w)}" alt=""></span><b>${w.n}</b>${deux&&j?`<em hidden></em>`:`<em>${ligneAcc(w,deux?104:1e9)}</em>`}`).join('')}<span class="ha-at">${deux?A.map(a=>ATOUTS[a].t).join(', '):A.map(a=>`<span>${signe(a,24)}${ATOUTS[a].t}</span>`).join('')}</span></button>`}).join('')}</div><p class="ha-mot2">Choisis la tienne : tu la prends ${quand(s)}. <span>Pour les modifier, passe par l’arsenal, hors d’une partie.</span></p></section>`}
"""+t[j:]
# ready before the page opens: during the countdown, one at a time
r("file=setTimeout(un,70)};file=setTimeout(un,250)}", "file=setTimeout(un,60)};file=setTimeout(un,120)}")
r("let avant='';function vif(){if(!c.started()||root.style.display==='none'){avant='';return}", "let avant='',pretes=0;function vif(){if(!c.started()){avant='';pretes=0;return}if(!pretes&&c.state().tenu){pretes=1;if(siennes(c.state()))chauffe()}if(root.style.display==='none'){avant='';return}")
i=t.index(" /** Keys of the page of the classes: 1 to 5. */"); 
t=t[:i]+""" /** Keys of the page of the classes: 1 to 9, then 0 for the tenth. */
 touche(e){const n=/^(?:Digit|Numpad)([0-9])$/.exec(e.code)?.[1];if(n===undefined||e.repeat||e.ctrlKey||e.altKey||e.metaKey)return false;return prends(n==='0'?9:n-1)}}}
"""
open(p,'w',encoding='utf8').write(t)
