"""fab_s4.py : les modeles des secrets 4 -> kit/pret/s4_kit. Meme atelier que le metro (fab_mt) : faience, beton, rails, voutes.
station : x le long du quai, y=0 axe de la voute, tunnel du metro a y=+8.15, z=0 dalle des rails. labo : centre de la salle, z=0 sol de la cave."""
import sys,os,json,math
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'remplit/metro');sys.path.insert(0,S+'quetes/donnees')
from fab_mt import *
import fab_mt as M;from bat_qt import _m,BO_,PI_,RO_,PL_
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=S+'remplit/secrets4/kit/';ET=S+'final/etat/pret/'
SI4='ind_signes_s4';MATL[SI4]=dict(couleur='s4_signes_col.webp',rugosite=.75,metal=0.,verre=False);COTE[SI4]=1.
MATL['ind_s4_rame']=dict(couleur='s4_rame_col.webp',rugosite=.85,metal=.1,verre=False);COTE['ind_s4_rame']=1.
CEL=dict(minuit=(0,0,1024,160),interdit=(0,160,512,176),disj=(512,160,512,176),graf=(0,336,1024,176))
def images():
    G=__import__('glob').glob;f=G(S+'batir/polices/Bebas*.ttf')[0];F_=lambda n:ImageFont.truetype(f,n);m=Image.new('RGB',(1024,512),(214,208,192));d=ImageDraw.Draw(m)
    d.rectangle((0,0,1023,159),fill=(26,54,92));d.rectangle((8,8,1015,151),outline=(232,226,208),width=5);d.text((512,84),'MINUIT',(238,232,216),F_(132),anchor='mm')
    d.rectangle((0,160,511,335),fill=(196,150,38));d.rectangle((10,170,501,325),outline=(24,22,20),width=6);d.text((256,222),'ACCÈS INTERDIT',(24,22,20),F_(72),anchor='mm');d.text((256,290),'LIGNE FERMÉE',(24,22,20),F_(46),anchor='mm')
    d.rectangle((512,160,1023,335),fill=(150,34,26));d.text((768,222),'DISJONCTEUR',(240,234,220),F_(84),anchor='mm');d.text((768,292),'PORTE DE SERVICE',(240,234,220),F_(48),anchor='mm')
    d.text((40,424),'ELLE EXISTE ENCORE',(150,30,24),F_(104),anchor='lm');d.line((800,424,960,424),fill=(150,30,24),width=16);d.line((960,424,905,380),fill=(150,30,24),width=16);d.line((960,424,905,468),fill=(150,30,24),width=16)
    r=np.random.default_rng(5);n=np.asarray(Image.fromarray(r.random((40,80)).astype('f4')).resize((1024,512),Image.BICUBIC));t=np.clip((n-.72)/.2,0,1)[...,None]*.6;a=np.asarray(m,float)
    Image.fromarray((a*(.8+.2*n[...,None])*(1-t)+np.array([92,62,38])*t).clip(0,255).astype('u1')).save(K+'pret/s4_signes_col.webp',quality=88)
    a=np.asarray(Image.open(S+'remplit/metro/kit/pret/mt_rame_col.webp').convert('RGB'),float);h,w=a.shape[:2];n=sum(np.asarray(Image.fromarray(r.random((k,k)).astype('f4')).resize((w,h),Image.BICUBIC))*p for k,p in((24,.5),(70,.3),(200,.2)));t=np.clip((n-.42)/.22,0,1)[...,None]*.78;g=a.mean(-1,keepdims=True)
    Image.fromarray(((a*.45+g*.35)*(1-t)+np.array([112,60,32])*(.5+g/255)*t).clip(0,255).astype('u1')).save(K+'pret/s4_rame_col.webp',quality=82)
def sig4(B,r,k,x0,x1,y0,y1,dz=.03):
    a,b_,w,h=CEL[k];u0,v0,u1,v1=(a+2)/1024,(b_+2)/512,(a+w-2)/1024,(b_+h-2)/512;B.face(r,[(x0,y0,dz),(x1,y0,dz),(x1,y1,dz),(x0,y1,dz)],SI4,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
bb=lambda B,x0,x1,y0,y1,z0,z1,m,t=0,c=True:bx(B,SOL,x0,x1,y0,y1,z0,z1,m,'xXyYzZ',t,c)
# ---------------------------------------------------------------- la station MINUIT
XL,LV,ZQ,ZV,PO=14.,4.15,.9,3.3,(-.95,.95)
def minuit(B):
    # couloir depuis le tunnel : seuil, 5 marches, porte coulissante a y=7.15
    a,b_=PO;dalle(B,a,b_,6.55,8.2,0,BT);[bb(B,a,b_,6.55-.28*(i+1),6.55-.28*i,0,.18*(i+1),BT) for i in range(5)];dalle(B,a,b_,LV-.05,5.15,ZQ,BT)
    mur(B,(a,LV),(a,8.15),0,3.3,BQ);mur(B,(b_,8.15),(b_,LV),0,3.3,BQ);plafond(B,a,b_,6.6,8.2,2.35,BT);plafond(B,a,b_,LV-.05,6.6,3.25,BT);mur(B,(a,6.6),(b_,6.6),2.35,3.3,BT)
    # quai, fosse, murs, voute
    dalle(B,-XL,XL,-.35,LV,ZQ,SC);mur(B,(-XL,-.35),(XL,-.35),0,ZQ,BT);bb(B,-XL,XL,-.33,-.18,ZQ,ZQ+.012,PE,FA.T_CREME,False);dalle(B,-XL,XL,-LV,-.35,0,BT)
    pan(B,-XL,XL,LV,0,ZV,FI,[(a,b_,ZQ,3.2)]);pan(B,-XL,XL,-LV,0,ZV,FI);voute(B,-XL,XL,LV,ZV,1.9,8,BQ,3.5);mur(B,(-XL,-LV),(-XL,LV),0,5.25,BQ);mur(B,(XL,LV),(XL,-LV),0,5.25,BQ)
    if not B.loin:
        [bb(B,-XL,XL,y-.035,y+.035,.1,.24,PE,FA.T_ROUGE,False) for y in(-2.47,-1.03)];[bb(B,x-.12,x+.12,-3.05,-.5,0,.1,BO_,0,False) for x in np.arange(-13.4,13.5,.9 if B.pres else 1.8)]
        n=FA.repere((-XL,LV),(XL,LV))[0];s=FA.repere((XL,-LV),(-XL,-LV))[0];[sig4(B,n,'minuit',x-1.6,x+1.6,2.35,2.85) for x in(6.5,21.5)];[sig4(B,s,'minuit',x-1.6,x+1.6,2.2,2.7) for x in(5.,23.)]
        [bb(B,x-.17,x+.17,1.35,1.69,ZQ,4.95,FI) for x in(-9.,9.)]          # deux piliers du quai
    B.dedans+=[(-XL,-LV,XL,LV,-.1,5.2),(a,LV,b_,8.15,-.1,3.2)];[lampe(B,x,.6,4.95,1.25,9.,False) for x in(-9.5,0.,9.5)];lampe(B,0,5.8,3.2,1.1,5.,False)
def porte_fer(B):
    bb(B,0,1.9,-.04,.04,.02,2.3,PE,FA.T_VERT,False);[bb(B,x-.03,x+.03,-.07,.07,.02,2.3,RO_,0,False) for x in(.05,.62,1.28,1.85)] if B.pres else 0
    sig4(B,FA.repere((1.9,.045),(0,.045))[0],'interdit',.25,1.65,1.25,1.75)
def disjoncteur(B):
    """au mur, face vers y mini"""
    bb(B,-.3,.3,-.2,0,1.05,1.95,PE,FA.T_ACIER);r=FA.repere((-.3,-.2),(.3,-.2))[0];sig4(B,r,'disj',.04,.56,1.68,1.88,.012)
    if B.pres: bb(B,-.05,.05,-.34,-.2,1.32,1.4,PE,FA.T_ROUGE,False);B.tube([(0,-.33,1.36),(0,-.36,1.6)],.025,PE,6,FA.T_ROUGE);B.tube([(.2,-.05,1.95),(.2,-.05,2.6)],.02,PE,5,FA.T_NOIR)
# ---------------------------------------------------------------- le labo sous le manoir
YP=(-1.55,-.25);HB=4.12
def labo(B):
    a,b_=YP;x0,xe,h=-2.5,2.05,2.95
    mur(B,(x0-.1,2.7),(x0-.1,-2.7),0,HB,PI_,[(2.7-b_,2.7-a,0,2.2)]);mur(B,(x0+.1,-2.5),(x0+.1,2.5),0,h,FI,[(a+2.5,b_+2.5,0,2.2)])
    for y0,y1 in((a-.06,a),(b_,b_+.06)): bb(B,x0-.12,x0+.12,y0,y1,0,2.26,BO_,0,False)
    bb(B,x0-.12,x0+.12,a-.06,b_+.06,2.2,2.26,BO_,0,False)
    mur(B,(x0-.1,-2.7),(3.,-2.7),0,HB,PI_);mur(B,(xe,-2.5),(x0,-2.5),0,h,FI);mur(B,(3.,2.7),(x0-.1,2.7),0,HB,PI_);mur(B,(x0,2.5),(xe,2.5),0,h,FI);mur(B,(xe,2.5),(xe,-2.5),0,h,FI)
    dalle(B,x0-.1,xe,-2.5,2.5,.015,SC);plafond(B,x0,xe,-2.5,2.5,h,BT);bb(B,x0-.5,x0-.44,a-.1,1.55,0,.02,PE,FA.T_ACIER,False)       # le rail au sol, dehors : l'indice
    # paillasse le long du fond, evier, flacons ; armoire a pharmacie
    bb(B,1.5,xe,-2.3,2.3,0,.86,PL_);bb(B,1.46,xe,-2.35,2.35,.86,.91,PE,FA.T_CREME)
    if not B.loin:
        r=np.random.default_rng(3);C=[FA.T_VERT,FA.T_ROUGE,FA.T_CREME,FA.T_NOIR]
        for i,y in enumerate(np.arange(-2.1,2.2,.21 if B.pres else .6)):
            g,z=.035+.03*r.random(),.12+.16*r.random();B.tour((1.72+.2*r.random(),float(y),.91),[(g,0),(g,z*.7),(g*.35,z*.85),(g*.35,z)],PE,7,C[i%4])
        [bb(B,1.95,xe,-2.2,2.2,z,z+.03,BO_,0,False) for z in(1.45,1.85)];[B.tour((2.05,float(y),z+.03),[(.045,0),(.045,.16),(.02,.2)],PE,6,C[(i+k)%4]) for k,z in enumerate((1.45,1.85)) for i,y in enumerate(np.arange(-2.,2.1,.33))]
    B.dedans.append((x0,-2.5,xe,2.5,-.1,h));lampe(B,.5,0,2.85,1.6,7.,False);lampe(B,-1.7,-.9,2.85,1.,4.,False)
def casier(solide):
    """casier a bouteilles 1,5 x 0,34 x 2,33 : x 0..1.5, bouteilles vers y+"""
    def f(B):
        W_,d=1.5,.17;[bb(B,x-.03,x+.03,-d,d,.02,2.33,BO_,0,False) for x in((.03,.5,1.,W_-.03) if not B.loin else(.03,W_-.03))];Z=np.linspace(.05,2.3,8);[bb(B,0,W_,-d,d,z-.015,z+.015,BO_,0,False) for z in Z];bb(B,0,W_,-d,-d+.02,.02,2.33,BO_,0,False)
        if not B.loin: [(B.tube([(x,-.1,z+.075),(x,.12,z+.075)],.05,PE,6 if B.pres else 4,FA.T_VERT if (i*3+j)%5 else FA.T_NOIR),B.pres and B.tube([(x,.12,z+.075),(x,.21,z+.075)],.018,PE,5,FA.T_ROUGE)) for j,z in enumerate(Z[:-1]) for i,x in enumerate(np.linspace(.13,1.37,9)) if (i*7+j*5)%11]
        solide and B.bloc(SOL,0,W_,-d,d,0,2.33)
    return f
# ---------------------------------------------------------------- le tableau de la chapelle, le relais radio
def tableau(B):
    [bb(B,x-.04,x+.04,-.04,.04,0,2.25,BO_) for x in(-.86,.86)];bb(B,-.9,.9,-.03,.0,.92,2.18,PL_);[bb(B,-.94,.94,-.06,.02,z,z+.07,BO_,0,False) for z in(.88,2.14)];[bb(B,x-.04,x+.04,-.35,.35,0,.07,BO_,0,False) for x in(-.86,.86)]
def relais(B):
    bb(B,-.35,.35,-.2,.2,.25,1.35,PE,FA.T_VERT);bb(B,-.4,.4,-.26,.24,1.35,1.4,PE,FA.T_ACIER,False);[bb(B,x-.04,x+.04,-.04,.04,0,.25,PE,FA.T_NOIR,False) for x in(-.27,.27)];B.tube([(0,.1,1.4),(0,.1,3.6)],.03,PE,6,FA.T_ACIER)
    if not B.loin: [B.tube([(-l,.1,z),(l,.1,z)],.012,PE,4,FA.T_ACIER) for l,z in((.5,2.6),(.4,2.95),(.3,3.3))];bb(B,-.2,.2,-.215,-.2,.75,1.15,PE,FA.T_NOIR,False);B.tour((0,-.215,.6),[(.06,0),(.05,.05)],PE,10,FA.T_CREME)
MOD4={'entrepot_s4_station':minuit,'s4_porte_fer':porte_fer,'s4_disjoncteur':disjoncteur,'entrepot_s4_labo':labo,'s4_porte_casier':casier(0),'s4_casier':casier(1),'s4_tableau':tableau,'s4_relais':relais,'s4_rame':M.rame('a')}
BATT4={'entrepot_s4_station':[dict(x=-.95,y=7.15,z=0,a=0,w=1.9,h=2.3,s=1,o=0,gl=1.9,m='s4_porte_fer',t='metal',d=[0,7.15],v='n')],'entrepot_s4_labo':[dict(x=-2.8,y=-1.65,z=0,a=90,w=1.5,h=2.33,s=1,o=0,gl=1.6,m='s4_porte_casier',t='bois',d=[-2.8,-.9],v='n')]}
if __name__=='__main__':
    images();MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};P_=Paquet()
    for n,f in MOD4.items(): fab(P_,n,f,8)
    for n,q in P_.assets.items():
        q.pop('vieux',None)
        if n in BATT4: q['battants']=BATT4[n]
    P_.ecrit(K+'pret/s4_kit',MT);j=json.load(open(K+'pret/s4_kit.json'));[p.update(m='ind_s4_rame') for L in j['assets']['s4_rame']['parts'].values() for p in L if p['m']=='ind_mt_rame']
    u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats']={m:v for m,v in {**j['mats'],'ind_s4_rame':MATL['ind_s4_rame']}.items() if m in u};print('sans matiere',u-set(j['mats']))
    json.dump(j,open(K+'pret/s4_kit.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({n:[a['taille'][:3],a['taille'][3:],bool(a.get('col') and a['col'].get('n'))] for n,a in j['assets'].items()},open(K+'dims_s4.json','w'))
    im={v for m in j['mats'].values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')};print('images absentes',[f for f in im if not os.path.exists(ET+f) and not os.path.exists(K+'pret/'+f)])
    for n,a in j['assets'].items(): print(n,{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']},'col',(a.get('col') or {}).get('n'),[round(v,2) for v in a['taille']],len(a.get('lamps',[])))
    print(round(os.path.getsize(K+'pret/s4_kit.bin')/1e6,2),'Mo')
