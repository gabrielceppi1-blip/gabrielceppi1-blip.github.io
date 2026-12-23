# The choice of the fire button (V1.7): « tirer seulement » or « viser et tirer », and the long rifles that fire when the button is let go.
import os,sys
R=os.environ.get('R') or sys.argv[1]
if not R.endswith('/'): R+='/'
def ed(p,L):
    t=open(p,encoding='utf8').read()
    for o,n in L:
        if t.count(o)!=1: print('A REPRENDRE A LA MAIN',os.path.basename(p),t.count(o),o[:90]);continue
        t=t.replace(o,n)
    open(p,'w',encoding='utf8').write(t)
ed(R+'compte.js',[("invY:0,basVise:0,","invY:0,basVise:0,tir:0,tirLong:0,")])
ed(R+'jeu.js',[
("function tick(dt){if(!on()&&!NET.on||mode==='menu')return;TEST.tick(dt);","""/** The fire button can aim as well; with a long rifle it can also hold the shot until it is let go. */
let tirT=0,pret_=0;const longue=a=>a.scope>=4&&!a.auto&&!a.two&&!a.spin&&!a.obus,viseTir=()=>tirT>0||!!(keys.M0||pad.fire)&&!!(opt.tir||opt.tirLong&&longue(arm));
function detente(dt){const b=!!(keys.M0||pad.fire),a=arm;tirT=Math.max(0,tirT-dt);if(mode!=='sol'||a.none||a.two||a.spin||BR.G.shop||BR.G.pin){pret_=tirT=0;return b}if(opt.tir&&b)tirT=.3;if(!longue(a)||!opt.tir&&!opt.tirLong)return b;if(reload>0||swap>0){pret_=0;return b}
 if(b){if(!pret_&&!held)pret_=1;if(opt.tirLong)return false;return pret_===1&&aim<.86?false:(pret_=2,true)}const go=pret_===1;pret_=0;if(go)tirT=.24;return go}
function tick(dt){if(!on()&&!NET.on||mode==='menu')return;TEST.tick(dt);"""),
("const fire=keys.M0||pad.fire;if(reload>0){","const fire=detente(dt);if(reload>0){"),
("&&!a0.spin&&(keys.M2||pad.aim)&&reload<=0","&&!a0.spin&&(keys.M2||pad.aim||viseTir())&&reload<=0"),
])
ed(R+'menu.js',[
("+O.c('basCourt','Courir',","+O.c('tir','Bouton de tir',[[0,'Tirer seulement'],[1,'Viser et tirer']])+O.c('tirLong','Fusils à lunette',[[0,'Tir au clic'],[1,'Tir en relâchant']])+O.c('basCourt','Courir',"),
("auto:['Qualité automatique',","tir:['Bouton de tir','« Viser et tirer » : ton arme vise toute seule pendant que tu tires.'],tirLong:['Fusils à lunette','« Tir en relâchant » : garde le bouton de tir appuyé pour regarder dans la lunette. La balle part quand tu relâches.'],auto:['Qualité automatique',"),
("'balance','basVise',","'balance','basVise','tir','tirLong',"),
])
