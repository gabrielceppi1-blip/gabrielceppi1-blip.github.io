# The first page shows the soldier on the airfield: the three modes stand on the left, the challenges on the right.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'menu.js',[
("<b>Battle<br>royale</b><small>60 joueurs sautent. Un seul reste. L’Île, seul ou en équipe jusqu’à 4 joueurs.</small>","<b>Battle royale</b><small>60 joueurs sautent, un seul reste. Seul ou en équipe jusqu’à 4.</small>"),
("<small>Match à mort par équipe, mini-cartes 24/7, mêlée générale, bombe. 25 d’affilée et tu lâches la nuke.</small>","<small>Match à mort, 24/7, mêlée, bombe. 25 d’affilée et tu lâches la nuke.</small>"),
("<small>Deux cartes à eux. Tiens jusqu’à la manche 100, ou pars avant.</small></span></button></div>`+bas(","<small>Deux cartes à eux. Tiens jusqu’à la manche 100, ou pars avant.</small></span></button></div><div class=\"droit\">${bilan()}${jours()}</div>`+bas("),
("get plein(){return !C.isNew&&(tab==='jouer'||tab==='ligne')}","get plein(){return !C.isNew&&tab==='ligne'}"),
])
ed(R+'style.js',[
("#menu .trois{position:absolute;inset:var(--hh) 0 78u 0;display:grid;grid-template-columns:1fr 1.18fr 1fr;gap:4u;background:#07090a}","#menu .trois{position:absolute;left:var(--m);top:calc(var(--hh) + 34u);bottom:118u;width:600u;display:grid;grid-template-rows:repeat(3,1fr);gap:14u}"),
("#menu .trois button{position:relative;overflow:hidden;background:#0c1012}","#menu .trois button{position:relative;overflow:hidden;background:#0c1012;border:1px solid var(--li)}"),
("#menu .trois span{position:absolute;z-index:1;left:46u;right:46u;bottom:52u}","#menu .trois span{position:absolute;z-index:1;left:28u;right:24u;bottom:22u}"),
("#menu .trois b{display:block;font-weight:700;font-size:78u;line-height:.92;","#menu .trois b{display:block;font-weight:700;font-size:58u;line-height:.94;"),
("#menu .trois small{display:block;margin-top:14u;font:500 23u/1.4 var(--texte);color:#cfd6d6;max-width:25em}","#menu .trois small{display:block;margin-top:7u;font:500 20u/1.35 var(--texte);color:#dbe0e0}"),
("display:inline-block;margin-bottom:15u;padding:5u 12u;background:var(--ac);color:var(--acn);font-weight:700;font-size:20u;","display:inline-block;margin-bottom:9u;padding:3u 10u;background:var(--ac);color:var(--acn);font-weight:700;font-size:17u;"),
("#menu .trois{bottom:62u}#menu .trois b{font-size:60u}#menu .trois span{left:26u;right:20u;bottom:24u}#menu .trois small{font-size:20u;margin-top:8u}","#menu .trois{top:calc(var(--hh) + 10u);bottom:72u;width:430u;gap:7u}#menu .trois b{font-size:40u}#menu .trois span{left:16u;right:12u;bottom:10u}#menu .trois small{font-size:16u;margin-top:2u;line-height:1.2}#menu .trois u{font-size:13u;margin-bottom:4u}"),
])
