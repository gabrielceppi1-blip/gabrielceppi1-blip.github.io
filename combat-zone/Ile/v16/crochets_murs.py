# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'monde.js',[
 ("import {Capsule} from","import {US,usure,worn,wear,fires,hard,boxed,paned,pane,FOOT} from './murs.js';\nimport {decorate} from './decor.js';\nimport {Capsule} from"),
 # The two pictures of the wear, and the one of the posters, opened with the others.
 ("await step('Murs et matières…',22);\n","await step('Murs et matières…',22);await usure({bytes,picture,F,phone,LEGER});if(F['murs_decals.webp'])tex('murs_decals.webp',true,{clamp:1}).catch(()=>0);\n"),
 ("/** The same house in other clothes:","US.c.value=base['Brique rouge']?.map??US.c.value;for(const n of['Brique','Brique brune'])for(const k of['map','normalMap'])base[n]?.[k]?.repeat.set(1.8,1.8);const WORN=(n,k)=>worn(n,k,!!all[n]?.verre);\n/** The same house in other clothes:"),
 ("let head='',ao='';","let head='',ao='';if(WORN(n,kind))wear(s,n,phone||LEGER);else if(paned(n)&&!phone&&!LEGER)pane(s,n);"),
 ("if(kind==='air'&&/^(Crepi|Brique|Pierre|Enduit|Beton)/.test(n))ao+=","if(WORN(n,kind)&&kind!=='in'&&/^(Crepi|Brique|Pierre|Enduit|Beton)|^(maison|immeuble)/.test(n))ao+=FOOT;else if(!WORN(n,kind)&&kind==='air'&&/^(Crepi|Brique|Pierre|Enduit|Beton)/.test(n))ao+="),
 ("m.customProgramCacheKey=()=>kind+(","m.customProgramCacheKey=()=>(WORN(n,kind)?/^(maison|immeuble)/.test(n)?'U':'u':paned(n)?/^Vitrage/.test(n)?'v':'V':'')+kind+("),
 ("shapes[a.name+p.p]??=geometry(p,a.bin,b)","shapes[a.name+p.p]??=boxed(geometry(p,a.bin,b),p,a.name)"),
 (" const edge=(L,k,x,y)=>"," hard(asphalt,null,phone||LEGER);const edge=(L,k,x,y)=>"),
 ("m.customProgramCacheKey=()=>'dalle';","m.customProgramCacheKey=()=>'dalle';hard(m,kind==='beton'&&Math.min(w,h)<3.2?'trottoir':kind,phone||LEGER);"),
 ("const SLABS={beton:['Dalle',.16],pave:['Pierre de mur',.30]","const SLABS={beton:['Dalle',.16],pave:['Paves',.42]"),
 ("chunks=[];grid=new Map;solids=[];kinds=[];cells=new Map;cranes.length=0;","US.eau.value=m.K.eau??(m.K.zom?.7:.3);US.age.value=m.K.zom?1:.75;US.soir.value=m.K.soir?1:0;chunks=[];grid=new Map;solids=[];kinds=[];cells=new Map;cranes.length=0;"),
 ("if(!id){({H,chunks,","if(!id){US.eau.value=.12;US.age.value=.75;US.soir.value=0;fires();({H,chunks,"),
 ("await slab(d,extra,i);here=m;return m}","await slab(d,extra,i);fires(m.K.feux,terrain);await decorate({m,A,skinOf,terrain,road,build,tex,material,extra,shot});here=m;return m}"),
 ("set detail(d){D=d}","set detail(d){D=d},set finesse(q){US.fin.value=q}"),
])
ed(R+'jeu.js',[("W.detail=phone?[{","W.finesse=q;W.detail=phone?[{")])
ed(R+'cartes.js',[
 ("import VILLE from './carte_ville.js';","import VILLE from './carte_ville.js';\nimport {PLUS,PEU} from './decor_liste.js';"),
 ("push(k,...v.map(Number))});read(K.o);","push(k,...v.map(Number))});read(K.o);if(A.valise&&PLUS[id])read(PLUS[id].o.replace(/\\n/g,''));"),
 # Flat tyres: the cars left behind lie a little lower.
 ("(/^rocher_[123]/.test(k)?.25:0)","(/^rocher_[123]/.test(k)?.25:Z&&/^(auto_|break_|fourgon|camionnette|ambulance)/.test(k)?.05:0)"),
 ("for(const[k,m]of K.semis){const b=of(k);","for(const[k,m]of[...K.semis,...!A.valise?[]:PLUS[id]?.semis??PEU]){const b=of(k);"),
])
