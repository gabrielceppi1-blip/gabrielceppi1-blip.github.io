p='/tmp/claude-0/s/676820219990/scratchpad/v191/pause/neuf/halte.js'; t=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r("import {AFFICHE_CSS,grand,lien,mots} from './affiche.js';","import {lien,mots} from './affiche.js';")
# the look
i=t.index("const RAW=`"); j=t.index("`;\n/** X: what menu.js lends")
t=t[:i]+r"""const RAW=`
${A}.ha-ombre{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(18,9,23,.90),rgba(18,9,23,.62) 22%,rgba(18,9,23,.10) 46%,transparent 60%),linear-gradient(0deg,rgba(14,7,17,.80),transparent 22%)}
${A}.ha-noir{position:absolute;inset:0;pointer-events:none;background:linear-gradient(rgba(16,8,20,.90),rgba(16,8,20,.74) 14%,rgba(16,8,20,.74) 74%,rgba(14,7,17,.92))}
${A}.ha-col{position:absolute;z-index:3;left:96u;top:112u;width:660u}${A}.ha-col .a-mots{position:static}${A}.ha-dit{margin:26u 0 0;max-width:560u;font:500 24u/1.4 Affiche;color:var(--os);text-shadow:0 0 12u rgba(18,8,20,.85)}
${A}.ha-pied{justify-content:flex-start;gap:90u}${A}.ha-pied .a-moyen{font:700 40u/1.15 Affiche;font-stretch:78%;letter-spacing:-.012em;font-variant-numeric:tabular-nums}${A}.ha-pied .ha-mot{align-self:flex-end;margin-left:auto}${A}.ha-pied .ha-mot p{font-weight:600;color:var(--braise)}
${A}:is(.ha-haut,.ha-rang,.ha-mot2){position:absolute;z-index:3;left:50%;width:min(calc(100vw - 192u),2160u);transform:translateX(-50%)}
${A}.ha-haut{top:46u;display:flex;align-items:baseline;gap:34u;white-space:nowrap;color:var(--mauve);text-shadow:0 0 12u rgba(18,8,20,.8)}${A}.ha-haut .ha-suite{margin-left:auto;margin-right:16u}
${A}.ha-rang{top:116u;height:846u;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-template-rows:repeat(8,auto) 1fr;gap:0 36u}
${A}.ha-cl{position:relative;grid-row:1/span 9;display:grid;grid-template-rows:subgrid;justify-items:start;align-items:start;min-width:0;height:100%;padding:0;color:#e0d2d6;font:500 24u/1.25 Affiche;text-align:left;text-shadow:0 0 12u rgba(18,8,20,.8),0 1u 3u rgba(18,8,20,.5)}${A}.ha-cl>*{position:relative;max-width:100%}
${A}.ha-cl .ha-n{color:var(--mauve);font-size:22u;line-height:1.3}${A}.ha-cl.ici .ha-n{color:var(--braise);font-weight:700}
${A}.ha-cl .ha-nom{display:block;width:100%;margin:2u 0 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:40u;line-height:1.3;color:#f3e9e2}${A}.ha-cl.ici .ha-nom{color:#fff8ee}
${A}.ha-cl .ha-im{position:relative;display:grid;place-items:center;width:100%;height:228u}${A}.ha-cl .ha-im img{position:relative;width:100%;height:100%;object-fit:contain;transform:scale(var(--g,1.18));filter:brightness(1.38) drop-shadow(0 10u 12u rgba(10,4,12,.65));transition:transform .2s}${A}.ha-cl .ha-im.deux{height:152u;margin-top:12u}${A}.ha-cl .ha-im.deux img{width:78%}${A}.ha-cl:is(:hover,.ici) .ha-im img{--g:1.25}
${A}.ha-cl::before{content:"";position:absolute;left:-40u;right:-34u;top:29u;height:56u;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .22s cubic-bezier(.2,.7,.2,1)}${A}.ha-cl.ici::before{clip-path:inset(0)}${A}.ha-cl:not(.ici):hover::before,${J}.ha-cl:not(.ici):focus::before{clip-path:inset(0);opacity:.55}${J}.ha-cl.ici:focus::before{filter:brightness(1.3)}${A}.ha-cl:is(:hover,:focus){color:#fff}
${A}.ha-cl b{display:block;font-weight:700;font-size:27u;color:var(--os);line-height:1.2}${A}.ha-cl em{display:block;font:500 20u/1.26 Affiche;font-style:normal;color:#cbb8c5}${A}.ha-cl.plein em{font-size:18u}
${A}.ha-cl .ha-at{display:grid;gap:4u;align-self:end}${A}.ha-cl .ha-at span{display:flex;align-items:center;gap:10u;font-size:22u;line-height:1.25;white-space:nowrap}${A}.ha-cl .ha-at svg{flex:none;width:25u;height:25u;color:var(--braise)}
${A}.ha-mot2{bottom:40u;margin:0;font:500 24u/1.35 Affiche;color:var(--os);text-shadow:0 0 12u rgba(18,8,20,.8)}${A}.ha-mot2 span{color:var(--mauve)}
${A}.ha-quitte{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:max-content;text-shadow:0 0 12u rgba(18,8,20,.8)}${A}.fen .ha-quitte p{margin:0;color:var(--mauve)}${A}.fen .ha-quitte .ha-q{margin:0 0 6u;font:700 40u/1.2 Affiche;font-stretch:80%;color:var(--os)}${A}.ha-quitte div{display:flex;align-items:center;gap:34u;margin-top:30u}
@media(max-height:480px){${A}.ha-col{left:44u;top:70u}${A}.ha-rang{width:calc(100vw - 88u);top:60u;height:520u;gap:0 22u}${A}.ha-haut{width:calc(100vw - 88u);top:16u}${A}.ha-cl .ha-im{height:96u}${A}.ha-cl .ha-im.deux{height:64u}${A}.ha-cl em{display:none}${A}.ha-mot2{display:none}${A}.ha-pied{gap:50u}}
"""+t[j:]
r("return`<div class=\"at-ombre\"></div><section class=\"at-pause\">","return`<div class=\"ha-ombre\"></div><section class=\"at-pause\">")
r("${mots([['Reprendre'","<div class=\"ha-col\">${mots([['Reprendre'")
r("${grand(libre?'Menu':'Pause',{l:1010,max:380})}<p class=\"at-dit\">","<p class=\"ha-dit\">")
r("'Rien ne bouge tant que tu es ici.')}</p>","'Rien ne bouge tant que tu es ici.')}</p></div>")
i=t.index("<div class=\"ha-mot2\">"); j=t.index("</p></div></section>`}",i)
t=t[:i]+"<p class=\"ha-mot2\">Choisis la tienne : tu la prends ${quand(s)}. <span>Pour les modifier, passe par l’arsenal, hors d’une partie.</span></p></section>`}"+t[j+len("</p></div></section>`}"):]
r("camo:w.camo},420,170)","camo:w.camo},600,243)")
open(p,'w',encoding='utf8').write(t)
q='/tmp/claude-0/s/676820219990/scratchpad/v191/pause/fais_corr.py'; t=open(q,encoding='utf8').read()
i=t.index("\"return fen(grand('Quitter le jeu ?'"); j=t.index(";\")",i)
t=t[:i]+"\"return fen('<div class=\\\"ha-quitte\\\"><p class=\\\"ha-q\\\">Quitter le jeu ?</p><p>Ta progression est enregistrée.</p><div>'+action('Rester','data-win=\\\"\\\"')+lien('Quitter','data-ferme=\\\"1\\\"')+'</div></div>',{sans:true})"+t[j:]
open(q,'w',encoding='utf8').write(t)
