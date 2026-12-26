"""fais_corr.py: the small hooks of the finishers in the sources of v21/Final; each old text is there exactly once, and still there after the corrections of the other teams (both orders)."""
import json,glob,os
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v25/executions/';B=S+'v21/Final/';L=[]
def r(f,a,b): L.append([f,a,b])
# --- mouvement.js: the last picture of each finisher joins the big picture of the movements
r('mouvement.js',"export function glissade(raw,D){const V=","export function glissade(raw,D){raw=finsExe(raw,D);const V=")
r('mouvement.js',"export function mouvement(","import {finsExe} from './executions.js';\nexport function mouvement(")
# --- squelette.js: the bones of somebody in a finisher, at any distance
r('squelette.js',"const mode=libre?2:1;","const mode=a.exe&&S.exe?3:libre?2:1;")
r('squelette.js',"if(mode===2)mouvement(a);else soldat(a,st,dt);","if(mode===3){W.brut=1;S.exe(a,R,X,W,OUT)}else if(mode===2)mouvement(a);else soldat(a,st,dt);")
r('squelette.js',"const LQ=Q(),Rs=V();","const LQ=Q(),Rs=V(),OUT={K,LK,bras,jambe};")
r('squelette.js',"if(a.hidden||a.gene||!kinds[a.kind]?.hum||a.alive===false&&a.t>.999/*","if(a.hidden||a.gene&&!a.exe||!a.exe&&(!kinds[a.kind]?.hum||a.alive===false&&a.t>.999)/*")
r('squelette.js',"if(d>far*(was?1.12:1))continue;","if(d>far*(was?1.12:1)&&!a.exe)continue;")
r('squelette.js',"a.sqd=(was?d*.8:d)*(a.alive===false?1.6:1);","a.sqd=a.exe?-1:(was?d*.8:d)*(a.alive===false?1.6:1);")
# --- perso.js
r('perso.js',"for(const m of W.single(p,'far').children)","for(const m of p.children??W.single(p,'far').children)")
r('perso.js',"if(!phone)SQ.choisit(list,cam,f,zoom);","if(!phone||list.some(a=>a.exe))SQ.choisit(phone?list.filter(a=>a.exe):list,cam,f,zoom);")
r('perso.js',"push(K.lod[i],a,a.tint,K.ech);","if(!a.sans)push(K.lod[i],a,a.tint,K.ech);")
r('perso.js',"function chute(a,by,head,boum){","function chute(a,by,head,boum){if(a.exe?.V===a&&a.exe.t>=a.exe.c.tue-.35)return'mort_x'+Object.keys(EXES).indexOf(a.exe.n);")
r('perso.js',"import {vif,atelier} from './eclats.js';","import {vif,atelier} from './eclats.js';\nimport {EXES} from './executions.js';")
r('perso.js',"kinds:Object.keys(kinds),","kinds:Object.keys(kinds),outil:gun,")
# --- vue3.js: the body of the player
r('vue3.js',"if(etat==='sol'&&s.climb)etat='grimpe';","if(etat==='sol'&&s.climb)etat='grimpe';if(etat==='sol'&&s.exe)etat='exe';")
r('vue3.js',"const POSES={","const POSES={\n /** A finisher (executions.js). */\n exe(){c.EXE.corps(R,X)},")
r('vue3.js',"if(y&&a.alive&&!a.hidden){","if(y&&a.alive&&!a.hidden&&!a.exe){")
# --- ia.js: nobody thinks meanwhile
r('ia.js',"const a=actors[i];if(!a)continue;if(ETG)ETG.S.Y=a.y;try{","const a=actors[i];if(!a)continue;if(ETG)ETG.S.Y=a.y;try{if(a.exe){a.sqdt=(a.sqdt??0)+dt;a.flash=Math.max(0,(a.flash??0)-dt*7);a.noise=Math.max(0,(a.noise??0)-dt);if(!a.alive)a.dead+=dt;continue}")
# --- regles.js: the list of the fallen
r('regles.js',"moi=b==='Toi',q=AI.S.cause??'';let h;","moi=b==='Toi',ex=c.EXE?.cause(b,by)??'',q=AI.S.cause??'';let h;")
r('regles.js',"const v=q==='vehicule'?'écrasé':AI.S.boum?'fait exploser':'tué',w=v==='tué'?","const v=ex?'exécuté':q==='vehicule'?'écrasé':AI.S.boum?'fait exploser':'tué',w=ex?ex:v==='tué'?")
# --- menu.js: the key
r('menu.js',"['KeyG','Lancer une grenade'],","['KeyF','Exécuter par-derrière (garder appuyé)'],['KeyG','Lancer une grenade'],")
r('menu.js',"for(const a of['KeyH','KeyJ','KeyQ'])if(!T[a])","for(const a of['KeyH','KeyJ','KeyQ','KeyF'])if(!T[a])")
# --- jeu.js
r('jeu.js',"import {cinema} from './cinema.js';","import {cinema} from './cinema.js';\nimport {executions} from './executions.js';")
r('jeu.js',"await souffle();const V3=vue3({W,PP,","let EXE=null;await souffle();const V3=vue3({get EXE(){return EXE},W,PP,")
r('jeu.js',"pin:!!BR.G.pin,shop:!!BR.G.shop,corde:","pin:!!BR.G.pin,exe:!!EXE?.moi,shop:!!BR.G.shop,corde:")
r('jeu.js',"V3.oeil(dt);light+=","V3.oeil(dt);EXE?.oeil(dt);light+=")
r('jeu.js',"BR=rules({roule:(n,v,r)=>bed(n,v,r),","BR=rules({get EXE(){return EXE},roule:(n,v,r)=>bed(n,v,r),")
r('jeu.js',"propre:()=>SANG.clear(),","propre:()=>{SANG.clear();EXE?.vide()},")
r('jeu.js',"SANG.mort(a);if(b&&b!==a","if(!a.exe)SANG.mort(a);if(b&&b!==a")
r('jeu.js',"sauf('ia',()=>AI.tick(dt));","sauf('ia',()=>AI.tick(dt));sauf('exécution',()=>EXE?.tick(dt));")
r('jeu.js',"if(mode==='sol')walk(d);else if(mode==='chute'","if(mode==='sol'){if(!EXE?.moi)walk(d)}else if(mode==='chute'")
r('jeu.js',"go=mode==='sol'&&!BR.G.shop&&!BR.G.pin&&!BR.tenu&&","go=mode==='sol'&&!BR.G.shop&&!BR.G.pin&&!EXE?.moi&&!BR.tenu&&")
r('jeu.js',"const look=(x,y)=>{if(CINE.on)return;","const look=(x,y)=>{if(CINE.on||EXE?.moi)return;")
r('jeu.js',"function press(c){if(BR.AM.X.MA.presse(c))return;","function press(c){if(EXE?.presse(c)||BR.AM.X.MA.presse(c))return;")
r('jeu.js',"pad.plaque=g.buttons[5].pressed?1:0;","pad.plaque=g.buttons[5].pressed?1:0;pad.exe=g.buttons[11]?.pressed?1:0;")
r('jeu.js',"if(CINE.on&&BR.EX.S.monte)for(const a of NET.others??[])a.hidden=true;AI.draw(","if(CINE.on&&BR.EX.S.monte)for(const a of NET.others??[])a.hidden=true;const plus_=AI.S.plus,figs_=EXE?.figures();if(figs_)AI.S.plus=[...(plus_??[]),...figs_];AI.draw(")
r('jeu.js',"LIFE.draw(now/1000,dt,e);DUSK.draw(","AI.S.plus=plus_;LIFE.draw(now/1000,dt,e);DUSK.draw(")
r('jeu.js',"const cz=window.cz={menu:true,","""EXE=executions({W,AI,PP,V3,BR,NET,C,opt,body,camera,scene,phone,$,keys,pad,ARMS,get net(){return NET},get mode(){return mode},get ground(){return ground},get padIn(){return padIn},get film(){return CINE.on||!!RL?.vu},get eau(){return NAGE.on||wet},at:(...a)=>at(...a),use:()=>use(),tic:()=>click(1450),touche:k=>MENU.keyName(k),arme:()=>arm,peau:a=>EC.peau?.(a)??'',outils:()=>PP.SQ.OUT,
 /* both hands are taken: nothing goes on by itself */lache(){reload=0;aim=0;swap=0;bolt=0;pad.low=0;if(opt.basAccroupi)keys.KeyC=0;keys.M0=keys.M2=0;BR.G.busy=null;speed.set(0,0,0);climb=null;tall=TALL},place(x,y,z,a){tall=TALL;setBody(x,y+.01,z);speed.set(0,0,0);yaw=a;pitch*=.8},fini(a){yaw=a;pitch=0;speed.set(0,0,0);swap=.35},prime(t){if(BR.G.arene)MENU.gain?.(40);else if(!BR.G.survie)BR.pay(50,'Exécution')}});PP.SQ.exe=EXE.os;
const cz=window.cz={menu:true,get EXE(){return EXE},""")
r('squelette.js',"S.os=(a,b,M,part)=>{","S.OUT=OUT;S.os=(a,b,M,part)=>{")
r('menu.js',"way:k=>way[k]??k,keyName:a=>keyName(keyOf(a)),","way:k=>way[k]??k,gain,keyName:a=>keyName(keyOf(a)),")
def pose(T,C,qui,souple=False):
    n=0
    for f,a,b in C:
        if f not in T:
            if not os.path.exists(B+f): continue
            T[f]=open(B+f,encoding='utf8').read()
        k=T[f].count(a)
        if k!=1:
            n+=1
            if not souple: print('!!',qui,f,k,a[:100])
            continue
        T[f]=T[f].replace(a,b)
    return n
autres=[]
for p in sorted(glob.glob(S+'v22/pret/**/*corr*.json',recursive=True))+sorted(glob.glob(S+'v25/pret/**/*corr*.json',recursive=True))+[S+'v25/corps/corr.json']:
    if '/executions/' in p: continue
    try: j=json.load(open(p,encoding='utf8'))
    except Exception: continue
    if isinstance(j,list) and j and isinstance(j[0],list) and len(j[0])==3: autres.append((p.replace(S,''),j))
assert pose({},L,'seul')==0
T={}
for q,j in autres: pose(T,j,q,True)
print('après les autres :',pose(T,L,'après'),'manques')
T={};pose(T,L,'avant')
for q,j in autres:
    U={};a=pose(U,j,q,True);T2=dict(T);b=pose(T2,j,q,True)
    if b>a: print('!! mes textes en cassent',b-a,'de',q)
json.dump(L,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(len(L),'textes')
