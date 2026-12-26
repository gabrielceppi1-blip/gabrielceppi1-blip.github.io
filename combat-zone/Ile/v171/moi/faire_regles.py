# Writes corr_regles.json: who killed whom, on the left, in words; the match of the Battle Royale goes on behind the menu.
import json
S='/tmp/claude-0/s/676820219990/scratchpad/v171/';L=[]
def ed(f,o,n):
    t=open(S+'Base/'+f,encoding='utf8').read();assert t.count(o)==1,(f,t.count(o),o[:90]);L.append([f,o,n])
R='regles.js';t=open(S+'Base/'+R,encoding='utf8').read();i=t.index("function feed(a,b,head,ua,ub){");j=t.index("\n",i)
ed(R,t[i:j],'''/** When nobody did it: what the others read, what the dead man reads. */
const SEUL=[[/chute|tomb/i,'est mort de dégâts de chute','es mort de dégâts de chute'],[/zone|gaz/i,'est mort dans la zone','es mort dans la zone'],[/noy/i,'s’est noyé','t’es noyé'],[/train|bus/i,'a été renversé','as été renversé'],[/accident/i,'est mort dans un accident','es mort dans un accident'],[/explos|véhicule/i,'a sauté dans une explosion','as sauté dans une explosion']];
/** Who killed whom, with what. ua, ub: on our side or not; by: the one who did it; why: the reason of a death without a killer. */
function feed(a,b,head,ua,ub,by,why){const net=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])),N=(t,u)=>`<b class="${u===true?'nous':u===false?'eux':''}">${net(t)}</b>`,moi=b==='Toi',q=AI.S.cause??'';let h;
 if(a&&a!==b){const v=q==='vehicule'?'écrasé':AI.S.boum?'fait exploser':'tué',w=v==='tué'?by?.player?ARMS[held()?.a]?.n:by?.arm?.n:'';h=(a==='Toi'?`<b class="moi">Tu</b> as ${v} ${N(b,ub)}`:moi?`${N(a,ua)} <b class="moi">t’a ${v}</b>`:`${N(a,ua)} a ${v} ${N(b,ub)}`)+(w?` <i>${net(w)}</i>`:'')+(head?' <u>tête</u>':'')}
 else{const s=SEUL.find(k=>k[0].test(why||q||(AI.S.boum?'explosion':'')));h=moi?`<b class="moi">Tu ${s?s[2]:'es mort'}</b>`:`${N(b,ub)} ${s?s[1]:'est mort'}`}
 const e=document.createElement('div');e.innerHTML=h;$('morts').append(e);while($('morts').children.length>6)$('morts').firstChild.remove();setTimeout(()=>e.style.opacity=0,6400);setTimeout(()=>e.remove(),7000)}''')
ed(R,"feed(by?.player?'Toi':by?.name??'',a.name,head,by?.team===0,a.ally);","feed(by?.player?'Toi':by?.name??'',a.name,head,by?.team===0,a.ally,by);")
ed(R,"feed(by?.player?'Toi':by?.name??'La zone',a.name,head);","feed(by?.player?'Toi':by?.name??'',a.name,head,by?.ally||undefined,a.ally||undefined,by);")
ed(R,"feed(why.replace('Éliminé par ',''),'Toi');","feed(by?.name??'','Toi',0,undefined,undefined,by,why);")
ed(R,"feed(by?.name??'','Toi');","feed(by?.name??'','Toi',0,undefined,undefined,by,why);")
ed('modes.js',"by?rec(by)?.team===0:0,a.team===0);","by?rec(by)?.team===0:0,a.team===0,by);")
ed('modes.js','"Toi",0,by?.team===0,true);','"Toi",0,by?.team===0,true,by,why);')
ed('ia.js',"a.hp-=d;if(a.hp<=0)kill(a,null)}}","a.hp-=d;if(a.hp<=0){S.cause='zone';kill(a,null);S.cause=''}}}")
# a soldier who falls from high up gets hurt too (never a friend: he follows)
ed('ia.js',"}else{a.vy=0;a.y+=(g-a.y)*Mat","}else{if(near&&a.vy<-13&&!a.ally&&!a.brain&&!a.puppet&&!a.remote&&a.team!=='z'&&!a.nage){a.hp-=(-a.vy-12)*11;if(a.hp<=0){S.cause='chute';kill(a,null);S.cause=''}}a.vy=0;a.y+=(g-a.y)*Mat")
ed('jeu.js',"AI.damage(a,Math.abs(ride.v)*11,AI.player);","AI.S.cause='vehicule';AI.damage(a,Math.abs(ride.v)*11,AI.player);AI.S.cause='';")
# on the left, under the map
ed('hud.js',"#morts{right:48u;top:96u;font-size:22u;font-weight:600}","#morts{left:40u;right:auto;top:486u;text-align:left;font-size:24u;line-height:1.25;font-weight:600}#morts i{font-style:normal;opacity:.62;margin-left:6u}#morts u{text-decoration:none;color:var(--ac);margin-left:6u}")
ed('hud.js',"#morts div{padding:4u 14u;margin-bottom:4u;background:rgba(8,11,13,.58);border-right:4u solid var(--li)}","#morts div{padding:4u 14u;margin:0 0 4u;background:rgba(8,11,13,.58);border-left:4u solid var(--li);transition:opacity .55s}")
# the match goes on behind the menu
J='jeu.js'
ed(J,"let last=performance.now(),seen=0,shown=0;","/** This match waits for nobody: with friends, and in the Battle Royale. */\nconst court=()=>NET.on||BR.G.on&&!BR.G.survie&&!BR.G.arene&&!SC.hold;\nlet last=performance.now(),seen=0,shown=0;")
ed(J,"if(++seen>4){calme();if(NET.on)tick(real);return}","if(++seen>4){calme();if(court())tick(real);return}")
ed(J,"function tick(dt){if(!on()&&!NET.on||mode==='menu')return;","function tick(dt){if(!on()&&!court()||mode==='menu')return;")
ed(J,"if(document.hidden&&NET.on&&!cz.manual){","if(document.hidden&&started&&court()&&!cz.manual){")
ed('menu.js',"</small><h1>PAUSE</h1><p>Ta partie est gardée. ${c.net?.on?'Tes amis continuent de jouer.':'Rien ne bouge tant que tu es ici.'}</p>","</small><h1>${s.br&&!s.survie&&!s.arene?'MENU':'PAUSE'}</h1><p>${s.br&&!s.survie&&!s.arene?'La partie continue sans toi : reviens vite, on peut te tuer pendant ce temps.':'Ta partie est gardée. '+(c.net?.on&&c.net.others.length?'Tes amis continuent de jouer.':'Rien ne bouge tant que tu es ici.')}</p>")
json.dump(L,open(S+'moi/corr_regles.json','w'),ensure_ascii=False,indent=1);print(len(L),'corrections regles')
