"""python3 fais_corr.py : writes corr.json from the pieces below; every old text must be found once in the base with the earlier ones applied."""
import json, os
S = '/tmp/claude-0/s/676820219990/scratchpad/v2/'
L = []
def C(f, o, n): L.append([f, o, n])
# ---------- 3. More nervous: the player's legs (every mode) ----------
C('jeu.js', "k=1-Math.exp(-dt*(ground?18:wet?4:3));", "k=1-Math.exp(-dt*(ground?f||s?22:23:wet?4:3.6));/* full speed in a tenth of a second, a little less to stop */")
C('jeu.js', "?.18:1:0)-run)*Math.min(1,dt*9);", "?.18:1:0)-run)*Math.min(1,dt*(fast?10:keys.M0||pad.fire?30:14));")
C('jeu.js', "tall=Math.max(want,tall-dt*(MV.on?9:6.5));", "tall=Math.max(want,tall-dt*(MV.on?11:8));")
C('jeu.js', "if(!W.touch(ledge))tall=Math.min(want,tall+dt*6.5)}", "if(!W.touch(ledge))tall=Math.min(want,tall+dt*8.5)}")
# a jump asked for just before the ground is not lost
C('jeu.js', "jump=!held_&&(keys.Space||pad.jump),y0=p.y-R;", "J=!held_&&!!(keys.Space||pad.jump),jump=J||!held_&&sautT>0,y0=p.y-R;if(J&&!sautJ)sautT=.13;else sautT-=dt;sautJ=J;")
C('jeu.js', "let blocked=false,blocker=null,jammed=0;", "let blocked=false,blocker=null,jammed=0,/* the jump key, pressed a moment before the feet touch the ground */sautT=0,sautJ=false;")
C('jeu.js', "if(jump&&f>.2&&(climb=MV.prise(ground||wet))){", "if(jump&&f>.2&&(climb=MV.prise(ground||wet))){sautT=0;")
C('jeu.js', "if(ground&&jump&&!wet){speed.y=5.4;", "if(ground&&jump&&!wet){sautT=0;speed.y=5.4;")
C('mouvement.js', "fat=Math.max(0,fat-dt*.75);", "fat=Math.max(0,fat-dt*.95);")
C('mouvement.js', "/* the weapon comes down again before it shoots: a tenth of a second, a little more for a heavy one */if(sp>.6&&!fast&&c.feu)c.attends(.07+.10*clamp(1.3-(c.arme.mob??1),0,1));", "/* the weapon comes down at once for whoever shoots: the first bullet never waited, only the second one did */")
C('mouvement.js', "sp+=((y?1:0)-sp)*Math.min(1,dt*(y?8:14));", "sp+=((y?1:0)-sp)*Math.min(1,dt*(y?10:c.feu?32:18));")
C('mouvement.js', "l.T=clamp(.16+.10*(l.b.y-l.a.y),.2,.36);", "l.T=clamp(.14+.085*(l.b.y-l.a.y),.18,.31);")
# the hands: not among the dead, where nothing changes
C('jeu.js', "aim+=(wantAim-aim)*Math.min(1,dt*(7+9*arm.mob)*", "aim+=(wantAim-aim)*Math.min(1,dt*(BR.G.survie?1:1.2)*(7+9*arm.mob)*")
C('jeu.js', "swap=Math.max(0,swap-dt*(1.9+1.9*arm.mob)*", "swap=Math.max(0,swap-dt*(BR.G.survie?1:1.22)*(1.9+1.9*arm.mob)*")
C('jeu.js', "reload=plein=arm.load*(arm.ammo||arm.obus?1:1.2);", "reload=plein=arm.load*(arm.ammo||arm.obus?1:1.2)*(BR.G.survie?1:.9);")
# the mouse as it is, without what Windows adds
C('jeu.js', "function grabMouse(){", "/** The pointer: with « Souris directe », the browser gives the counts of the mouse as they are; where it cannot, the ordinary way. */\nlet brut=1;const prendS=()=>{const o=opt.direct&&brut;let q;try{q=gl.domElement.requestPointerLock(o?{unadjustedMovement:true}:undefined)}catch{}return o&&q?.catch?q.catch(e=>{if(e?.name==='NotSupportedError')brut=0;throw e}):q};\nfunction grabMouse(){")
C('jeu.js', "let q;try{q=gl.domElement.requestPointerLock()}catch{}if(q?.then)", "const q=prendS();if(q?.then)")
C('jeu.js', "try{gl.domElement.requestPointerLock()?.catch?.(()=>{})}catch{}};setTimeout(ask,1300)}", "prendS()?.catch?.(()=>{})};setTimeout(ask,1300)}")
C('compte.js', "x8:1,invY:0,", "x8:1,invY:0,direct:0,")
C('menu.js', "+O.c('invY','Inverser haut et bas',YN)", "+O.c('invY','Inverser haut et bas',YN)+O.c('direct','Souris directe',YN)")
C('menu.js', "touches:['sens','vise','x4','x8','invY'],", "touches:['sens','vise','x4','x8','invY','direct'],")
C('menu.js', "vise:['Vitesse en visant',", "direct:['Souris directe','Le jeu lit la souris telle quelle, sans l’accélération que Windows ajoute. Ta vitesse peut changer un peu : règle-la juste au-dessus. Compte dès que tu reviens en partie.'],vise:['Vitesse en visant',")
exec(open(S + 'multi/corr_suite.py', encoding='utf8').read()) if os.path.exists(S + 'multi/corr_suite.py') else 0
T = {}
for f, o, n in L:
    t = T.setdefault(f, open(S + 'Base/' + f, encoding='utf8').read()); assert t.count(o) == 1, (f, t.count(o), o[:100]); T[f] = t.replace(o, n)
json.dump(L, open(S + 'multi/corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(L), 'changements,', len(T), 'fichiers')
