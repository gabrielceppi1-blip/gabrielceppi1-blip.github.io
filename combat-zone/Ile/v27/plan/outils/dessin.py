from elements import *
from PIL import Image
import base64,io,subprocess,os,pickle
S_=2000/1280;YH,YB=694,-872;PW,PH=2000,round((YH-YB)*S_)
def X(x): return (x+640)*S_
def Y(y): return (YH-y)*S_
# ------ fond
px,py=np.meshgrid((np.arange(PW)+.5)/S_-640,YH-(np.arange(PH)+.5)/S_)
def ech(a,o=1): return map_coordinates(a,[np.clip(py-Y0,0,H_-1),np.clip(px-X0,0,W-1)],order=o,mode='nearest')
zz=ech(gf(z,.8),3);dist=ech(edt(~terre));dehors=np.maximum(np.abs(px)-640,np.maximum(py-600,-600-py)).clip(0);dist=dist+dehors
T=ech(terre.astype(float));dedans=ech(edt(terre));zs=ech(gf(np.where(terre,z,0),1.6),3)
gyy,gxx=np.gradient(zs*S_);gyy=-gyy;nx,ny=-gxx*1.7,-gyy*1.7;nl=np.sqrt(nx*nx+ny*ny+1);L=np.array([-.52,.55,.66]);L/=np.linalg.norm(L);om=(nx*L[0]+ny*L[1]+L[2])/nl/L[2]
large=ech(gf(np.where(terre,z,0),9),1);gy2,gx2=np.gradient(large*S_);om2=1+(gx2*.62+gy2*.62)*1.1*-1*-1
om2=1+(-gx2*-.5+gy2*.5)*0
pd=np.degrees(np.arctan(np.hypot(gxx,gyy)))
def mel(a,b,t): t=np.clip(t,0,1)[...,None];return a*(1-t)+b*t
C=lambda h_:np.array([int(h_[i:i+2],16) for i in(1,3,5)],float)
r=np.random.default_rng(5);def_=lambda s:(lambda a:(a-a.min())/(a.max()-a.min()))(gf(r.standard_normal((PH//4+1,PW//4+1)),s).repeat(4,0).repeat(4,1)[:PH,:PW])
n1,n2=gf(def_(14),2),gf(def_(4),2)
sol=mel(np.ones((PH,PW,3))*C('#8cc152'),C('#a9cf63'),n1*1.5-.25);sol=mel(sol,C('#6fae4a'),(n2-.5)*1.1);sol=mel(sol,C('#c3cf72'),np.clip((zs-24)/45,0,.6))
sol=mel(sol,C('#b39a6b'),(pd-31)/14);sol=mel(sol,C('#8f8472'),(pd-41)/16)
nv=neige(px,py);sol=mel(sol,mel(np.ones((PH,PW,3))*C('#f6fbff'),C('#a9bccb'),(pd-38)/18),nv*1.35-.15)
sab=np.clip(1-dedans/(9+7*n1),0,1)*(pd<30);sol=mel(sol,C('#f1dda2'),sab*2.2*(1-nv*.6))
# sol des quartiers
teinte={'buildings':'#d7d3c8','ville':'#e6dabd','gare':'#d9d2c0','fonderie':'#c9c0b0','entrepots':'#cfd2cf','port':'#d2d0c8','village':'#e8d5ad','residentiel':'#a5d671','fermes':'#b8cf6a','stade':'#cfd3bf','base':'#b9b487','manoir':'#8dba5a','chateau':'#a9ab84','lac':None,'neige':None}
for q in Q:
    k=teinte[q['g']]
    if not k: continue
    B=[b['poly'] for b in BAT if b['lieu']==q['id'] and not(b['mer'] and not b['n'].startswith('quai'))]
    u=unary_union([p.buffer(13) for p in B]).buffer(12).buffer(-17);m=gf(ech(masque(u).astype(float)),2.2)
    sol=mel(sol,C(k),m*.92)
hl=ech(gf(((z//5).astype(int)!=(np.roll(z,1,0)//5).astype(int)).astype(float)+((z//5)!=(np.roll(z,1,1)//5)).astype(float),.5));sol=mel(sol,sol.reshape(-1,3).mean(0)*.55,np.clip(hl,0,1)*.16*(pd<35)*(zs>4))
NU=bool(os.environ.get('NU'))
if not NU: sol*=np.clip(.30+.70*om,.55,1.26)[...,None]
ea=mel(np.ones((PH,PW,3))*C('#7fdbe0'),C('#3fb0d0'),dist/38);ea=mel(ea,C('#2c8fc0'),(dist-30)/110);ea=mel(ea,C('#2379ad'),(dist-120)/200);ea=mel(ea,C('#ffffff'),(1-np.abs(dist-3.2)/1.7)*.75);ea=mel(ea,C('#ffffff'),(1-np.abs(dist-9.5)/1.0)*.32);ea=mel(ea,C('#5cc3dc'),(n2-.55)*.8)
if NU:
    ea=mel(ea,C('#2f93c4'),np.clip(np.maximum(1-(np.minimum(640-np.abs(px),600-np.abs(py))-4)/55,(dist-45)/60),0,1))
img=mel(ea,sol,np.clip((T-.35)/.3,0,1))
Image.fromarray(img.clip(0,255).astype('u1')).save('fond.png',compress_level=3)
# ------ vecteurs
o=[];a=o.append
def ch(P,f=False): return 'M'+'L'.join(f"{X(p[0]):.1f} {Y(p[1]):.1f}" for p in P)+('Z' if f else '')
def pol(p,**k): return f'<path d="{ch(p.exterior.coords,True)}" '+' '.join(f'{i.replace("_","-")}="{v}"' for i,v in k.items())+'/>'
def lig(P,**k): return f'<path d="{ch(P)}" fill="none" stroke-linecap="round" stroke-linejoin="round" '+' '.join(f'{i.replace("_","-")}="{v}"' for i,v in k.items())+'/>'
# eau interieure
for i,(l,P) in enumerate(zip(LACS,LAC)):
    a(pol(P,fill='#e9f6fd' if l.get('gel') else '#4bb9d6',stroke='#f3e3b0' if not l.get('gel') else '#ffffff',stroke_width=7));
    if l.get('gel'):
        for w in ([(222,340),(262,372),(300,352)],[(262,372),(268,410)],[(262,372),(286,330)]): a(lig(w,stroke='#a9d2ea',stroke_width=3))
    else: a(pol(P.buffer(-14),fill='#2f9fc6'));a(pol(P.buffer(-34),fill='#2790ba'))
RV=[p for p in riv if cote.buffer(5).contains(Point(*p))];a(lig(RV,stroke='#f3e3b0',stroke_width=26));a(lig(RV,stroke='#4bb9d6',stroke_width=19));a(lig(RV,stroke='#9fe3ee',stroke_width=3,stroke_dasharray='14 26'))
a(pol(ILE,fill='#a9cf63',stroke='#f1dda2',stroke_width=8))
CH=[([(-150,432),(-84,450),(-86,486),(-150,476)],'ble'),([(-78,452),(-20,446),(-14,488),(-78,488)],'labour'),([(-10,444),(34,432),(60,480),(-8,494)],'vert'),([(-128,336),(-108,338),(-112,412),(-140,410)],'vert'),([(44,350),(62,352),(66,400),(46,396)],'labour'),([(-24,262),(2,256),(10,286),(-20,300)],'ble'),([(-60,-476),(20,-486),(30,-452),(-22,-444)],'vert')]
for P,g in CH: a(f'<path d="{ch(P,True)}" fill="url(#{g})" stroke="#7d8f3c" stroke-width="3"/>')
# chemins, routes
for v in VOIES:
    if v['g']=='chemin': a(lig(v['P'],stroke='#8d6f47',stroke_width=9,opacity=.55));a(lig(v['P'],stroke='#ecd2a0',stroke_width=6))
R_=[v for v in VOIES if v['g']!='chemin']
for v in R_: a(lig(v['P'],stroke='#5b5348',stroke_width=17 if v['l']>5 else 12))
for v in R_: a(lig(v['P'],stroke='#e9b99a' if v['g']=='paves' else '#fbf4e2',stroke_width=12 if v['l']>5 else 8))
for v in R_:
    if v['g']=='route' and v['l']>6: a(lig(v['P'],stroke='#cdbf9f',stroke_width=2,stroke_dasharray='14 14'))
def ponts(P,m,l):
    for i,j in troncons(m,P):
        i,j=max(i-3,0),min(j+3,len(P)-1);s=P[i:j+1];t=np.gradient(s,axis=0);t/=np.hypot(*t.T)[:,None];n=np.c_[-t[:,1],t[:,0]]
        for k in(1,-1): a(lig(s+n*k*l,stroke='#4a4038',stroke_width=5))
for v in R_: ponts(v['P'],v['pont'],v['l']/2+1.6)
# rails
bo=np.vstack([RP,RP[:1]]);hors=[i for i in range(len(RP)) if not TUN[i]]
seg=troncons(~TUN,RP)
if not TUN[0]: seg=[(seg[-1][0]-len(RP),seg[0][1])]+seg[1:-1] if len(seg)>1 else [(0,len(RP))]
for i,j in seg:
    P=np.array([RP[k%len(RP)] for k in range(i,j+1)]);a(lig(P,stroke='#fff8e6',stroke_width=15,opacity=.8).replace('round"','butt"',1));a(lig(P,stroke='#2f2a2b',stroke_width=9).replace('round"','butt"',1));a(lig(P,stroke='#ffffff',stroke_width=4,stroke_dasharray='11 11').replace('round"','butt"',1))
for i,j in troncons(TUN,RP):
    a(lig(RP[i:j+1],stroke='#2f2a2b',stroke_width=6,stroke_dasharray='4 13',opacity=.75))
    for k in(i,j): a(f'<circle cx="{X(RP[k][0]):.0f}" cy="{Y(RP[k][1]):.0f}" r="11" fill="#2f2a2b" stroke="#fff8e6" stroke-width="4"/>')
ponts(RP,PR,4)
if NU: ARBRES=[];ABRIS=[]
# arbres
ar=sorted(ARBRES,key=lambda t:-t[1])
for (x,y,g,k) in ar: a(f'<use href="#{"n" if g=="sapin" and neige(x,y)>.4 else g[0]}" transform="translate({X(x):.0f} {Y(y):.0f}) scale({k:.2f})"/>')
for (x,y,g,t) in ABRIS:
    c={'rocher':'#a9a49a','muret':'#cbbf9f','voiture':'#d9573c','bottes':'#efcb58','rondins':'#a06a3c'}[g];w,h_=(5.5,4) if g=='rocher' else (9,2.6) if g=='muret' else (6,3) if g=='voiture' else (4.5,3.2)
    a(f'<rect x="{-w/2*S_:.1f}" y="{-h_/2*S_:.1f}" width="{w*S_:.1f}" height="{h_*S_:.1f}" rx="{3 if g=="rocher" else 1}" fill="{c}" stroke="#4a4038" stroke-width="1" opacity=".7" transform="translate({X(x):.0f} {Y(y):.0f}) rotate({-t})"/>')
# batiments
TUILE=['#d9653f','#cf5a3c','#e07b4a','#c94f3a'];ARD=['#6f8196','#7f8fa3','#5f7288'];COULV=['#e9b44c','#d9653f','#5fa8a0','#e58f7b','#8fb0d0','#c65b3c','#f0d9a0']
def toitc(b,i):
    n,g=b['n'],next((q['g'] for q in Q if q['id']==b['lieu']),'')
    if 'conteneur' in n: return {'a':'#c8503a','b':'#3f86b5','c':'#e6b23c'}[n[-1]]
    if n.startswith('mitoyenne') or n.startswith('porche'): return COULV[i%7]
    if g in('entrepots','port','fonderie') or 'hangar' in n: return ['#9fb1bd','#8fa3b0','#b7c2c8','#a86b52'][i%4]
    if g=='base': return ['#7f8a5c','#8f9468','#6f7a52'][i%3]
    if g=='neige': return ['#8b5a3a','#a06a44','#7a4e34'][i%3]
    if g=='buildings': return ['#b9c4cc','#a7b4bf','#cfc6b8','#93a4b3'][i%4]
    if g in('chateau','manoir'): return '#8d929c' if g=='chateau' else '#5d6580'
    if 'serre' in n: return '#d6f3ee'
    return (ARD if i%4==3 else TUILE)[i%3]
SPE={'cour_acierie_ind':'#bdb6a8','cour_camp_ind':'#a8a57c','cour_port_ind':'#c4c3bb','quai_ind_1':'#bfc0b9','quai_ind_2':'#bfc0b9','aire_a_sol':'#f0b46a','aire_b_sol':'#f0b46a','stade_parking':'#8f959a','parc_man_21':'#86b85a'}
def rec(b,dx,dy,w,h_,**k): return f'<rect x="{dx*S_:.1f}" y="{-(dy+h_)*S_:.1f}" width="{w*S_:.1f}" height="{h_*S_:.1f}" '+' '.join(f'{i.replace("_","-")}="{v}"' for i,v in k.items())+f' transform="translate({X(b["x"]):.1f} {Y(b["y"]):.1f}) rotate({-b["tour"]})"/>'
def bx(b): c=(CAT.get(b['n']) or dict(b=NEUF[b['n']][0]))['b'];return c[0],c[1],c[2]-c[0],c[3]-c[1]
sols=[b for b in BAT if b['n'] in SOLS];mai=[b for b in BAT if b['n'] not in SOLS]
for b in sols:
    n=b['n'];x0,y0,w,h_=bx(b)
    if n=='cour_piste_ind':
        a(rec(b,x0,y0,w,h_,fill='#6d7278',stroke='#e8e4d2',stroke_width=3));a(rec(b,x0+10,-.8,w-20,1.6,fill='none',stroke='#ffffff',stroke_width=3,stroke_dasharray='22 16'))
    elif n=='stade_terrain':
        for i in range(10): a(rec(b,-40+i*8,-25,8,50,fill='#4fae4c' if i%2 else '#3f9a40'))
        for q_ in((-40,-25,80,50),(-40,-10,12,20),(28,-10,12,20)): a(rec(b,*q_,fill='none',stroke='#fff',stroke_width=2.5))
        a(rec(b,-.1,-25,.2,50,fill='#fff',stroke='#fff',stroke_width=2));a(f'<circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="13" fill="none" stroke="#fff" stroke-width="2.5"/>')
    elif n=='chateau_cour': a(rec(b,-30,-24,60,44,fill='#b7ad92',stroke='#7c7663',stroke_width=3,rx=20))
    elif n.startswith('cour_fer'): a(rec(b,x0,y0,w,h_,fill='#e2cf93',stroke='#8d6f47',stroke_width=3))
    elif n=='stade_lignes': pass
    else: a(rec(b,x0,y0,w,h_,fill=SPE.get(n,'#ccc'),stroke='#7d776a',stroke_width=2.5))
if NU: mai=[]
for b in mai:
    if b['mer'] and b['n'] not in('loge_ile','phare_pet') or b['n'] in('stade_est','stade_ouest'): continue
    d_=min(b['h'],40)*.42;a(pol(affinity.translate(b['poly'],d_*.75,-d_*.6).union(b['poly']).convex_hull,fill='#1d2a3a',opacity=.30))
def bateau(b,c,c2):
    x0,y0,w,h_=bx(b);cx=x0+w/2;w=min(w,14.5);P=[(cx-w/2,y0+2),(cx+w/2,y0+2),(cx+w/2,y0+h_*.78),(cx,y0+h_),(cx-w/2,y0+h_*.78)];d='M'+'L'.join(f"{p*S_:.1f} {-q*S_:.1f}" for p,q in P)+'Z'
    g=f'<g transform="translate({X(b["x"]):.1f} {Y(b["y"]):.1f}) rotate({-b["tour"]})"><path d="{d}" fill="{c}" stroke="#33201c" stroke-width="3"/>'
    if h_>30:
        g+=f'<rect x="{(cx-w/2+1.5)*S_}" y="{-(y0+13)*S_}" width="{(w-3)*S_}" height="{9*S_}" fill="#fff" stroke="#555" stroke-width="2"/>'
        for i in range(4):
            for j in range(2): g+=f'<rect x="{(cx-w/2+1.4+j*(w-2.8)/2)*S_}" y="{-(y0+22+i*6.6)*S_}" width="{(w-3.6)/2*S_}" height="{5.6*S_}" fill="{["#e6b23c","#3f86b5","#c8503a","#6fae6a"][(i*2+j*3)%4]}"/>'
    else: g+=f'<rect x="{(cx-1.4)*S_}" y="{-(y0+7)*S_}" width="{2.8*S_}" height="{3.4*S_}" fill="#fff"/>'
    return g+'</g>'
mai.sort(key=lambda b:-b['y'])
fonce=lambda c,k:'#'+''.join(f'{int(int(c[i:i+2],16)*k):02x}' for i in(1,3,5))
for i,b in enumerate(mai):
    n=b['n'];x0,y0,w,h_=bx(b)
    if b['h']>4.5 and not b['mer'] and not n.startswith(('grue','cheminee','citerne','silos','fontaine','heliport','barrage','tuyaux','concasseur','cimetiere','chateau','stade','grande_serre','serre','mat_','tente','hangar')):
        k=min(b['h'],50)*.36;q_=b['poly'].buffer(-.7);a(pol(q_.union(affinity.translate(q_,0,k)).convex_hull,fill=fonce(toitc(b,i),.62),stroke='#3d3330',stroke_width=2.2))
        if b['h']>18:
            c_=b['poly'].bounds
            for e in range(1,int(k/2.1)): a(f'<path d="M{X(c_[0]+1.6):.1f} {Y(c_[1]+e*2.1):.1f}H{X(c_[2]-1.6):.1f}" stroke="#ffe9a8" stroke-width="1.5" stroke-dasharray="4 3" opacity=".85"/>')
        b=dict(b,y=b['y']+k)
    if n in('cargo_ind','navire_quai') or 'chalutier' in n: a(bateau(b,'#b5482a' if n=='cargo_ind' else '#2d5f86' if n=='navire_quai' else '#e0574a',0));continue
    if n.startswith('grue_') or n=='grue_quai_ind':
        a(rec(b,x0,y0+h_/2-1.6 if w>h_ else y0,w if w>h_ else w,3.2 if w>h_ else h_,fill='none'))
        if w>h_: a(rec(b,x0,-1.4,w,2.8,fill='#ffc531',stroke='#5a4210',stroke_width=2));a(rec(b,-6,-6,12,12,fill='none',stroke='#ffc531',stroke_width=5))
        else: a(rec(b,-1.3,y0,2.6,h_,fill='#ffc531',stroke='#5a4210',stroke_width=2));a(rec(b,-3,-3,6,6,fill='#ffc531',stroke='#5a4210',stroke_width=2))
        continue
    if n in('stade_est','stade_ouest'):
        if n=='stade_est': a(f'<g transform="translate({X(b["x"]):.0f} {Y(b["y"]):.0f}) rotate({-b["tour"]})"><rect x="{-55*S_}" y="{-39*S_}" width="{110*S_}" height="{83*S_}" rx="26" fill="none" stroke="#f2f0e6" stroke-width="5"/>'+''.join(f'<rect x="{u*S_-7}" y="{w_*S_-7}" width="14" height="14" fill="#ffe07a" stroke="#3d3330" stroke-width="3"/>' for u in(-49,49) for w_ in(-31,35))+'</g>')
        continue
    if n.startswith('cheminee'): a(f'<circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="6" fill="#c45a3c" stroke="#3a2a24" stroke-width="3"/>');continue
    if n.startswith('citerne_ind'):
        for k in(-3.5,3.5): a(f'<circle cx="{X(b["x"]+k)}" cy="{Y(b["y"])}" r="7" fill="#e8ebec" stroke="#59636b" stroke-width="2.5"/>')
        continue
    if n=='silos_ferme':
        for k in(-2.4,2.6): a(f'<circle cx="{X(b["x"]+k)}" cy="{Y(b["y"]+k)}" r="6" fill="#e8ebec" stroke="#59636b" stroke-width="2.5"/>')
        continue
    if n=='fontaine_valcendre': a(f'<circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="7" fill="#5cc3dc" stroke="#fff" stroke-width="4"/>');continue
    if n=='phare_pet': a(f'<circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="17" fill="#f1dda2"/><circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="10" fill="#fff" stroke="#c8302a" stroke-width="5"/>');continue
    if n=='heliport_ind': a(rec(b,-8,-8,16,16,fill='#6d7278',stroke='#fff',stroke_width=2));a(f'<circle cx="{X(b["x"])}" cy="{Y(b["y"])}" r="8" fill="none" stroke="#ffc531" stroke-width="3"/>');continue
    if n=='barrage_malrive': a(rec(b,-46,-5,92,10,fill='#d9d6cc',stroke='#5f5b52',stroke_width=3));a(rec(b,-44,-1.8,88,3.6,fill='#fbf4e2'));a(rec(b,-9,-22,18,17,fill='#bfe9f2',stroke='#fff',stroke_width=3));continue
    if n=='tuyaux_haut_ind' or n=='concasseur_ind': a(rec(b,x0,y0,w,h_,fill='#a86b52',stroke='#4a3a34',stroke_width=2));continue
    c=toitc(b,i);m=.4 if n.startswith(('mitoyenne','porche','conteneur')) else .9 if n.startswith(('maison','pavillon','boutique')) else 0
    x0+=m;y0+=m;w-=2*m;h_-=2*m
    a(rec(b,x0,y0,w,h_,fill=c,stroke='#3d3330',stroke_width=1.2 if 'conteneur' in n else 2.2))
    if 'conteneur' in n or n.startswith(('tente','cimetiere')): 
        if n=='cimetiere':
            a(rec(b,x0,y0,w,h_,fill='#9bb07a',stroke='#59574f',stroke_width=3))
            for q_ in range(5):
                for s_ in range(4): a(rec(b,x0+3+q_*5.6,y0+3+s_*5.6,1.8,3,fill='#f1efe6',stroke='#59574f',stroke_width=1))
        continue
    if n.startswith('chateau') or n in('verriere_quais','grande_serre','serre_pet') or b['h']<4: 
        if 'serre' in n or 'verriere' in n:
            for q_ in range(1,6): a(rec(b,x0+(w*q_/6 if w>h_ else 0),y0+(0 if w>h_ else h_*q_/6),.01 if w>h_ else w,h_ if w>h_ else .01,stroke='#7fb8b0',stroke_width=1.6))
        continue
    if w>h_: a(rec(b,x0,y0,w,h_/2,fill='#000',opacity=.16))
    else: a(rec(b,x0+w/2,y0,w/2,h_,fill='#000',opacity=.16))
    if b['h']>=20 and w>8: a(rec(b,x0+1.6,y0+1.6,w-3.2,h_-3.2,fill=c,stroke='#fff',stroke_width=2,opacity=.9))
b=[b for b in BAT if b['n']=='chateau_cour'][0]
for (dx,dy,r_) in((-21,-18,5),(21,-18,5),(21,17,5),(-19,14,7.5),(-5,-20,3.6),(5,-20,3.6)):
    u,v=tourne(dx,dy,b['tour']);a(f'<circle cx="{X(b["x"]+u):.0f}" cy="{Y(b["y"]+v):.0f}" r="{r_*S_:.0f}" fill="#7a8090" stroke="#33363f" stroke-width="3"/><circle cx="{X(b["x"]+u):.0f}" cy="{Y(b["y"]+v):.0f}" r="{r_*S_*.45:.0f}" fill="#a3a9b6"/>')
# petit train
for dep in (18,int(len(RP)*.62)):
    for k in range(4):
        i=(dep+k*9)%len(RP);p=RP[(i+4)%len(RP)];t=RP[(i+7)%len(RP)]-RP[(i+1)%len(RP)];g=math.degrees(math.atan2(t[1],t[0]))
        a(f'<g transform="translate({X(p[0]):.1f} {Y(p[1]):.1f}) rotate({-g:.1f})"><rect x="-13" y="-8" width="26" height="16" rx="{7 if k in(0,3) else 3}" fill="{"#e23b2e" if k in(0,3) else "#ffd23f"}" stroke="#2b1c1a" stroke-width="3"/><rect x="-7" y="-3" width="14" height="6" fill="#fff"/></g>')
corps='\n'.join(o);o.clear()
# ------ icones et noms
def ico(x,y,i,s=1.0): return f'<use href="#i_{i}" transform="translate({x:.0f} {y:.0f}) scale({s})"/>'
for t in TYRO:
    if t['n'].startswith(('Belv','Voll')): e=''
    p,q_=t['de'],t['a']
    if t['n'].startswith(('Belv','Voll')): p,q_=[p[0],p[1]+15],[q_[0],q_[1]+12]
    a(f'<path d="M{X(p[0]):.0f} {Y(p[1]):.0f}L{X(q_[0]):.0f} {Y(q_[1]):.0f}" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M{X(p[0]):.0f} {Y(p[1]):.0f}L{X(q_[0]):.0f} {Y(q_[1]):.0f}" stroke="#e0218a" stroke-width="5" stroke-linecap="round" {"" if t["sens"]=="monte" else "stroke-dasharray=\'10 9\'"}/>')
POS={"Montée de l'Aiguille":(440,424),'Montée du Piton':(176,-296),'Saut du Piton':(150,-226),'Belvédère > Vollaire':(44,112),'Descente du Guet':(-362,-6),'Descente des Buses':(-248,265),'Plongeon du Barrage':(284,232)}
for n,(x,y) in POS.items(): a(ico(X(x),Y(y),'tyro',.92))
SP=dict(DX={}) 
DEC={"L'AIGUILLE":(8,20),'LE PITON':(12,8),'Toit du Belvédère':(-6,-20),'Le Barrage':(-4,14),'Donjon':(-12,14)}
for s in SNIPE: dx,dy=DEC.get(s['n'],(0,8));a(ico(X(s['x']+dx),Y(s['y']+dy),'snip',.92))
for b in BAT:
    if b['n'] in('grue_haute_ind','grue_basse_ind') : a(ico(X(b['x']-4),Y(b['y']-2),'grue',.92))
a(ico(X(467),Y(-428),'grue',.92))
for n,x,y in GARES: a(ico(X(x),Y(y)-4,'gare',1.0 if n.startswith('GARE') else .78))
for b in BAT:
    if b['n'] in('guet_ind','belvedere_bois','mirador_ind'):
        s=min((math.hypot(b['x']-k['x'],b['y']-k['y']) for k in SNIPE));
        if s>40: a(ico(X(b['x']),Y(b['y']),'tour',.8))
NOMS=[('CLAIR-ALLÉE',-52,-458,62,1),('VERTIGE',152,42,66,1),('GARE-MINUIT',-12,-136,58,1),('MIDI-PILE',-222,8,62,1),('COUDE-À-COUDE',-246,176,54,1),("BOTTE-D'OR",-54,416,62,1),('BRAISE-NOIRE',474,27,58,1),('TÔLE-FROIDE',242,-464,60,1),('PORT-ROUILLE',470,-549,60,1),('COUP-FRANC',412,-214,60,1),('FORT-SILENCE',-372,-508,62,1),('MORTE-|LUNE',-334,454,56,1),('NOIR-|CORBEAU',-522,262,56,1),('EAU-QUI-DORT',-414,-232,54,1),('CLAQUE-|DENTS',446,304,56,1)]
def nomme(t,x,y,s,c='#fff',b_='#17283b'):
    L_=t.split('|');return ''.join(f'<text x="{X(x):.0f}" y="{Y(y)+k*s*1.02:.0f}" font-size="{s}" class="nom" fill="{c}" stroke="{b_}" stroke-width="{s*.2:.0f}">{l}</text>' for k,l in enumerate(L_))
PET=[('Le Barrage',168,268),('Relais 13',58,-190),('La Scierie',-214,418),('Le Chantier',318,196),("L'Aiguille",486,520),('Le Piton',236,-222),('Le Phare',578,-428),('Lac gelé',268,360)]
for t,x,y in PET: a(f'<text x="{X(x):.0f}" y="{Y(y):.0f}" font-size="38" class="pet" stroke-width="8">{t}</text>')
for n in NOMS: a(nomme(*n[:4]))
haut='\n'.join(o);o.clear()
# ------ cartouche du bas
by=PH-470
a(f'<rect x="36" y="{by}" width="1928" height="434" rx="30" fill="#fdf6e3" stroke="#17283b" stroke-width="7"/>')
sc=350/1200;ox,oy=250,by+232
mi=lambda P:'M'+'L'.join(f"{ox+x*sc:.1f} {oy-(y-20)*sc:.1f}" for x,y in P)+'Z'
a(f'<path d="{mi(cote.exterior.coords)}" fill="#8cc152" stroke="#17283b" stroke-width="5"/>')
c_=434;a(f'<path d="{mi([(-c_,-c_+20),(c_,-c_+20),(c_,c_+20),(-c_,c_+20)])}" fill="#e23b2e" fill-opacity=".12" stroke="#e23b2e" stroke-width="7" stroke-dasharray="17 12"/>')
a(f'<text x="{ox}" y="{oy-2}" class="leg" text-anchor="middle" font-size="42" font-weight="700" style="fill:#b3201a">Montambre</text><text x="{ox}" y="{oy+42}" class="leg" text-anchor="middle" font-size="42" font-weight="700" style="fill:#b3201a">actuelle</text>')
pc=round((cote.area/868**2-1)*100)
LEG=[('snip','Sniper'),('tyro','Tyrolienne'),('grue','Grue'),('tour',"Tour d'observation"),('gare','Gare, arrêt du train'),('tunnel','Tunnel')]
for k,(i,t) in enumerate(LEG): x=520+(k%2)*445;y=by+88+(k//2)*92;a(ico(x,y,i,1.15));a(f'<text x="{x+52}" y="{y+16}" class="leg" font-size="45">{t}</text>')
a(f'<rect x="484" y="{by+334}" width="{200*S_:.0f}" height="15" fill="#17283b"/><rect x="{484+100*S_:.0f}" y="{by+337}" width="{100*S_-3:.0f}" height="9" fill="#fff"/><text x="484" y="{by+398}" class="leg" font-size="43">200 mètres = 40 secondes en courant</text>')
x=1400;a(f'<text x="{x}" y="{by+108}" class="gros" font-size="76">+{pc} % de terrain</text>')
for k,t in enumerate([f"15 quartiers",f"Train : boucle de {len(RP)*2/1000:.1f} km".replace('.',','),f"{len(SNIPE)} coins de sniper",f"{len(TYRO)} tyroliennes"]): a(f'<text x="{x}" y="{by+182+k*62}" class="leg" font-size="50" font-weight="600">{t}</text>')
cart='\n'.join(o)
DEF='''<pattern id="ble" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><rect width="12" height="12" fill="#f0cf5c"/><rect width="4" height="12" fill="#dcb53f"/></pattern><pattern id="labour" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(80)"><rect width="12" height="12" fill="#b98a58"/><rect width="5" height="12" fill="#9a6d42"/></pattern><pattern id="vert" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(5)"><rect width="14" height="14" fill="#9fcf5a"/><rect width="6" height="14" fill="#5f9e3e"/></pattern>
<g id="f"><ellipse cx="3" cy="3.5" rx="7" ry="6" fill="#1d3a22" opacity=".38"/><circle r="6.6" fill="#3f8f3c"/><circle cx="-1.6" cy="-1.8" r="4" fill="#69b84c"/></g><g id="s"><ellipse cx="3" cy="3.5" rx="6" ry="5" fill="#14301f" opacity=".42"/><path d="M0 -10L6.2 5L-6.2 5Z" fill="#256b47"/><path d="M0 -10L0 5L-6.2 5Z" fill="#378a5b"/></g><g id="n"><ellipse cx="3" cy="3.5" rx="6" ry="5" fill="#33506b" opacity=".4"/><path d="M0 -11L6.4 5L-6.4 5Z" fill="#2f6f5a"/><path d="M0 -11L3 -3.5L-1 -1L-4.2 -.6Z" fill="#fff"/><path d="M-6.4 5L-4.6 .6L0 3Z" fill="#fff"/></g>'''
IC=lambda i,c,g:f'<g id="i_{i}"><circle r="27" fill="{c}" stroke="#fff" stroke-width="6"/>{g}</g>'
DEF+=IC('snip','#c81e1e','<circle r="11" fill="none" stroke="#fff" stroke-width="4"/><path d="M0 -19V-6M0 19V6M-19 0H-6M19 0H6" stroke="#fff" stroke-width="4"/>')
DEF+=IC('tyro','#e0218a','<path d="M-19 -13L19 -3" stroke="#fff" stroke-width="4"/><circle cx="1" cy="-7" r="4" fill="#fff"/><path d="M1 -6V3M-5 16L1 3L7 16" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>')
DEF+=IC('grue','#f2a900','<path d="M-6 17V-15M-14 -13H17M12 -13V1M-6 -5L4 -13M-13 17H1" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round"/><rect x="8" y="1" width="8" height="7" fill="#fff"/>')
DEF+=IC('tour','#6a4a2f','<path d="M-9 17L-5 -5M9 17L5 -5M-7 7H7" stroke="#fff" stroke-width="4" /><rect x="-10" y="-13" width="20" height="9" fill="#fff"/><path d="M-13 -13L0 -20L13 -13Z" fill="#fff"/>')
DEF+=IC('gare','#1f4e8c','<rect x="-12" y="-16" width="24" height="25" rx="6" fill="#fff"/><rect x="-8" y="-11" width="16" height="9" fill="#1f4e8c"/><circle cx="-6" cy="4" r="2.6" fill="#1f4e8c"/><circle cx="6" cy="4" r="2.6" fill="#1f4e8c"/><path d="M-7 11L-12 17M7 11L12 17" stroke="#fff" stroke-width="4"/>')
DEF+='<g id="i_tunnel"><circle r="27" fill="#2f2a2b" stroke="#fff" stroke-width="6"/><path d="M-13 13V-1A13 13 0 0 1 13 -1V13Z" fill="#fff"/><path d="M-7 13V1A7 7 0 0 1 7 1V13Z" fill="#2f2a2b"/></g>'
f64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
FF=''.join(f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{f64('polices/package/files/'+f)})}}" for n,w,f in(('Anton',400,'anton-latin-400-normal.woff2'),('Oswald',400,'oswald-latin-400-normal.woff2'),('Oswald',600,'oswald-latin-600-normal.woff2'),('Oswald',700,'oswald-latin-700-normal.woff2')))
CSS=FF+".nom{font-family:Anton;text-anchor:middle;paint-order:stroke;stroke-linejoin:round;letter-spacing:1.5px}.pet{font-family:Oswald;font-weight:600;text-anchor:middle;paint-order:stroke;stroke:#17283b;fill:#fff3c4;stroke-linejoin:round}.leg{font-family:Oswald;fill:#17283b}.gros{font-family:Anton;fill:#17283b}body{margin:0}"
TITRE=f'<text x="60" y="150" class="nom" style="text-anchor:start" font-size="148" fill="#fff" stroke="#17283b" stroke-width="24">MONTAMBRE 2</text><g transform="translate(1880 120)"><path d="M0 -78L27 20L0 2L-27 20Z" fill="#fff" stroke="#17283b" stroke-width="7" stroke-linejoin="round"/><path d="M0 -78L0 2L-27 20Z" fill="#e23b2e"/><text y="86" class="nom" font-size="62" fill="#fff" stroke="#17283b" stroke-width="13">N</text></g>'
if NU: haut=TITRE=cart=''
open('plan.html','w').write(f'<meta charset="utf8"><style>{CSS}</style><svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}"><defs>{DEF}</defs><image href="fond.png" width="{PW}" height="{PH}"/>{corps}{haut}{TITRE}{cart}</svg>')
open('photo.cjs','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});const p=await b.newPage({{viewport:{{width:{PW},height:{PH}}}}});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({{path:process.argv[3]}});await b.close()}})()")
subprocess.run(['node','photo.cjs',D+'outils/plan.html',D+'outils/plan.png'],env=dict(os.environ,NODE_PATH='/opt/node-tools/node_modules'),check=True)
if NU: os.rename('plan.png','nu.png');sys.exit()
Image.open('plan.png').convert('RGB').save(D+'PLAN.jpg',quality=88);print(PW,PH,os.path.getsize(D+'PLAN.jpg')//1024,'Ko')
