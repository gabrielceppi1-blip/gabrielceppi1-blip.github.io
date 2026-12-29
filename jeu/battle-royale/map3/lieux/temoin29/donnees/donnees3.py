# COPIE de v27/v27/outils/donnees_m2.py : tout (lecture et ecriture) reste dans CZ_PRET et CZ_DATA (l'original ecrivait les placements dans v27/v27/data)
"""donnees_m2.py [PRET=dossier] : tout/data/ = les fichiers de la map 2 pour le lien, a partir de la carte (copie locale tout/pret).
m2_modeles.json (fiches de tous les modeles qui ne sont pas deja dans le lien, matieres comprises), un paquet par maison (m2_objets est coupe), m2_placements.json, m2_plan.webp ; fichiers.json : [nom, chemin, octets]."""
import json,os,sys,shutil,subprocess
import os as _q;_q.environ.setdefault('CZ_PRET','/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/essai/pret/');_q.environ.setdefault('CZ_DATA','/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/essai/data/');PLJ='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/essai/travail/plan_jeu.json'
g_=json.load(open(_q.environ['CZ_PRET']+'m2_jeu.json'));json.dump(dict(quartiers=g_['quartiers'],rail=dict(croisements=[dict(x=a,y=b,genre='passage') for a,b in g_['rail'].get('passages',[])]),zone=dict(etapes=[])),open(PLJ,'w'),ensure_ascii=False)
S='/tmp/claude-0/s/676820219990/scratchpad/';M=S+'v27/v27/';import os as _o;P=_o.environ.get('CZ_PRET',M+'pret/');D=_o.environ.get('CZ_DATA',M+'data/')
os.makedirs(D+'p',exist_ok=True)
for f in os.listdir(D+'p'): os.unlink(D+'p/'+f)
C=json.load(open(P+'m2_carte.json'));PQ=json.load(open(P+'m2_paquets.json'));LJ=json.load(open(S+'web/lien26/f/liste.json'))['f'];LIEN={e[0] for e in LJ}
DE=M+'dedans/';DIRS=[P,DE+'modeles/',DE+'images/',S+'v27/lieux2/modeles/',S+'v27/lieux/modeles/',S+'v26/maisons/pret/',S+'v26/lieux/modeles/',S+'v26/saut/data/',S+'plus26/',S+'plus25/',S+'v27/lieux2/images/',S+'v15/donnees/beau/',S+'v15/donnees/petit/']
def ou(n):
    for d in DIRS:
        if os.path.exists(d+n): return d+n
RS=json.load(open(P+'m2_reseau.json'));rail=[w for w in RS['W'] if w.get('rail')][0]['P']
def voie(x,y,r):  # P : [x, z du moteur]
    return any(abs(a[0]-x)<r and abs(a[1]+y)<r and ((a[0]-x)**2+(a[1]+y)**2)**.5<r for a in rail)
otes=0
for n in C['inst']:
    if n.startswith(('rocher','arbre','sapin','buisson','souche','auto2','caisse','tonneaux','palettes','feu_passage','barriere_levante')):
        r=3.4 if n.startswith('rocher') else 2.6;L=[m for m in C['inst'][n] if not voie(m[0],m[1],r+(m[4] if n.startswith('rocher') else 0))];otes+=len(C['inst'][n])-len(L);C['inst'][n]=L
def pres(s): return any(((a[0]-(s[0]+s[2])/2)**2+(a[1]-(s[1]+s[3])/2)**2)**.5<1.5 for a in rail)
s0=RS['solides'];RS['solides']=[s for s in s0 if not pres(s)];print('otes de la voie :',otes,'objets,',len(s0)-len(RS['solides']),'murs',[s for s in s0 if pres(s)][:4])
maisons={b['n'] for b in C['bat']};utiles=set(C['inst'])|maisons|{e['n'] for e in C['etages']}
A={};MATS={};ORD={};manque=[]
CH=dict(p=lambda p:p['n']*8,r=lambda p:p['n']*4,u=lambda p:p['n']*8,x=lambda p:p['i']*(4 if p['w'] else 2),c=lambda p:p['n']*4,l=lambda p:p['n']*8,k=lambda p:p['n']*4)
def extrait(b,a,OUT):
    a=json.loads(json.dumps(a))
    def cop(o,s):
        while len(OUT)%4: OUT.append(0)
        r=len(OUT);OUT.extend(b[o:o+s]);return r
    for L in a['parts'].values():
        for p in L:
            for k,f in CH.items():
                if k in p and isinstance(p[k],int): p[k]=cop(p[k],f(p))
    c=a.get('col')
    if isinstance(c,dict) and c.get('n') and 'p' in c: c['p']=cop(c['p'],c['n']*36)
    g=a.get('garni')
    if isinstance(g,dict) and isinstance(g.get('k'),int): g['k']=cop(g['k'],3*sum(p['n'] for it in g['l'] if it[0] in ME for p in ME[it[0]]['parts']['near']))
    return a
ME={}
for e in LJ:
    if e[0].endswith('.json') and os.path.exists(S+'plus26/'+e[0]):
        try: ME.update(json.load(open(S+'plus26/'+e[0])).get('assets') or {})
        except Exception: pass
par={};FI=json.load(open(S+'v27/carte/data/fiches.json'))['fiches'];ORIG={};VU_={}
def dedans(f,n):  # les modeles faits par la carte (enseignes changees) ne sont que dans m2_objets
    if f not in VU_: VU_[f]=set(json.load(open(S+f+'.json'))['assets'])
    return n in VU_[f]
for n in sorted(utiles):
    if n in PQ and PQ[n][0] in('m2_objets','m2_nature') and n in FI and os.path.exists(S+FI[n]['f']+'.json') and dedans(FI[n]['f'],n): ORIG[FI[n]['f']]=1;par.setdefault(FI[n]['f'],[]).append(n)
    elif n in PQ: par.setdefault(PQ[n][0],[]).append(n)
    else: manque.append(n)
F=[];paq={};SORTIE={}
for pk,L in sorted(par.items()):
    j=None;src,bin_=(S+pk+'.json',S+pk+'.bin') if pk in ORIG else (ou(pk+'.json'),ou(pk+'.bin'))
    if not src or not bin_: print('absent',pk);manque+=L;continue
    j=json.load(open(src));B=None
    dans=(os.path.basename(pk)+'.bin') in LIEN and os.path.dirname(src)+'/' in(S+'plus26/',S+'plus25/')
    tout=len(j['assets']);portes={q['m'] for n in L for q in j['assets'][n].get('battants') or [] if q['m'] in j['assets']}
    if dans and tout<=len(L)+len(portes)+1:  # deja dans le lien, rien que lui : on le prend la
        for n in L: paq[n]=os.path.basename(pk)
        continue
    b=open(bin_,'rb').read()
    # une maison = un paquet ; les petites choses ensemble
    for n in list(L)+sorted(portes):
        nom=('m2p_'+n) if n in maisons or n in {e['n'] for e in C['etages']} else 'm2p_nature' if n.startswith(('sapin','arbre','buisson','souche','rocher')) else 'm2p_objets'
        O=SORTIE.setdefault(nom,[bytearray(),{}])
        if n in O[1]: continue
        sj=json.load(open(DE+'modeles/sapins27.json'))['assets'] if n.startswith('sapin_n') and os.path.exists(DE+'modeles/sapins27.json') else {}
        O[1][n]=extrait(open(DE+'modeles/sapins27.bin','rb').read(),sj[n],O[0]) if n in sj else extrait(b,j['assets'][n],O[0]);paq[n]=nom
        for Q in O[1][n]['parts'].values():
            for p in Q:
                m=j['mats'].get(p['m'])
                if m: MATS.setdefault(p['m'],m)
                else: manque.append('matiere '+n+' '+p['m'])
connues={}
for e in LJ:
    if e[0].endswith('.json') and not e[0].startswith('m2_'):
        f=S+'plus26/'+e[0]
        if os.path.exists(f):
            try:
                x=json.load(open(f))
                if isinstance(x,dict) and 'mats' in x: connues.update(x['mats'])
            except Exception: pass
for nom,(O,a) in SORTIE.items():
    open(D+'p/'+nom+'.bin','wb').write(O);F.append([nom+'.bin',D+'p/'+nom+'.bin'])
differ=[m for m in MATS if m in connues and {k:v for k,v in connues[m].items() if k in('couleur','teinte')}!={k:v for k,v in MATS[m].items() if k in('couleur','teinte')}]
json.dump({'paquets':{nom:{'assets':a,'mats':{}} for nom,(O,a) in SORTIE.items()},'mats':{m:v for m,v in MATS.items() if m not in connues},'ou':paq},open(D+'m2_modeles.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
# images et lumieres qui ne sont pas dans le lien
im={v for m in MATS.values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')}|{'lum_%s.webp'%n for O in SORTIE.values() for n,a in O[1].items() if a['parts'].get('in')}
im|={'sol_%s_%s.webp'%(n,s) for n in('boue','gravier') for s in('col','nor','arm')}
im|={f for f in os.listdir(DE+'images') if f.startswith(('dd_','sapin27_'))}
for n in sorted(im):
    if n in LIEN: continue
    f=ou(n) or ou('plus_'+n)
    if f: F.append([n,f])
    else: manque.append(n)
json.dump(RS,open(D+'m2_reseau.json','w'),separators=(',',':'));F.append(['m2_reseau.json',D+'m2_reseau.json'])
for n in('m2_sol.bin.gz','m2_voies.json','m2_voies.bin.gz','m2_loin.json','m2_loin.bin.gz'): F.append([n,P+n])
c2=dict(C);c2.pop('inst');json.dump(c2,open(D+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));F.append(['m2_carte.json',D+'m2_carte.json']);F.append(['m2_modeles.json',D+'m2_modeles.json'])
# placements : jeu/outils/donnees.py, avec les etages
t=open(S+'v27/jeu/outils/donnees.py',encoding='utf8').read().replace("J=S+'v27/jeu/'","J='"+D.rstrip('/')[:-4]+"'").replace("P=S+'v27/carte/pret/'","P='"+P+"'").replace("h.tofile(J+'data/m2_hauteur.bin')","").replace("inst=C['inst']","inst=ETG(C)").replace("C=json.load(open(P+'m2_carte.json'))","C=CARTE_").replace("S+'v27/plan/plan27.json'","'"+PLJ+"'").replace("bord=768","bord=g['demi'],petits=g['petits']").replace("mouettes=[[330,-290],[-560,-40],[0,470],[640,-320]]","mouettes=[[-420,470],[-760,300],[60,960],[-980,-60]]")
exec(compile("def ETG(C):\n    I=dict(C['inst'])\n    for e in C['etages']: I.setdefault(e['n'],[]).append([e['x'],e['y'],e['z'],e['tour'],1,0])\n    return I\n"+t,'donnees','exec'),{'__file__':M+'outils/x.py','CARTE_':C})
F+=[['m2_placements.json',D+'m2_placements.json'],['m2_plan.webp',D+'m2_plan.webp']]
if os.path.exists(D+'m2_signes_col.webp'): F.append(['m2_signes_col.webp',D+'m2_signes_col.webp'])
if not os.path.exists(D+'m2_plan.webp'): shutil.copyfile(S+'v27/jeu/data/m2_plan.webp',D+'m2_plan.webp')
if os.path.exists(D+'m2_murs.bin'): F+=[['m2_murs.bin',D+'m2_murs.bin'],['m2_murs.json',D+'m2_murs.json']]
json.dump([[n,p,os.path.getsize(p)] for n,p in F],open(D+'fichiers.json','w'),indent=0)
print(len(SORTIE),'paquets neufs',round(sum(len(O) for O,a in SORTIE.values())/1e6,1),'Mo bruts ;',len(set(paq.values())-set(SORTIE)),'deja dans le lien ;',len(F),'fichiers',round(sum(os.path.getsize(p) for n,p in F)/1e6,1),'Mo')
print('manque',len(manque),manque[:30]);print('matieres differentes',differ[:12]);print([(k,round(len(v[0])/1e6,1)) for k,v in sorted(SORTIE.items(),key=lambda e:-len(e[1][0]))[:14]])
