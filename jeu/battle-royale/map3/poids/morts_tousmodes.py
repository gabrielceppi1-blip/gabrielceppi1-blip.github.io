"""Fait plus/a_retirer.json : modèles que plus rien ne pose ni ne nomme, et images que plus rien ne cite. Au moindre doute : gardé."""
import pickle,re,collections
from base import *
from graphe import SRC,mots
import motifs
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'));CODE='\n'.join(t for q,t in SRC.items() if q!='toits27_data.js');INDEX=open(D+'index.html').read()
MOT=set(re.findall(r'[A-Za-z_$][\w$]*',CODE));TABLES={'json:m2_murs.json','json:butin_2.json','json:portes_2.json','code:toits27_data.js','cle:toits27_data.js'}
mort={n for n in A if not set(U.get(n,()))-TABLES and n not in MOT and not motifs.par(n) and not DE[n].startswith('m2') and 'arme' not in DE[n] and '?' not in n}
# un modèle qui garde le nom d'un autre fichier (écrasé par un plus récent) ne compte pas ; ce qu'un modèle vivant nomme reste
pile=[n for n in A if n not in mort]
while pile:
    n=pile.pop();X=set();mots({k:v for k,v in A[n].items() if k not in('parts','col')},X)
    for q in X&mort: mort.discard(q);pile.append(q)
per=collections.defaultdict(list)
for n in A: per[DE[n]].append(n)
# portes d'une maison vivante : gardées (prises par leur numéro)
for n in list(mort):
    m=re.match(r'porte_(.+?)_(\d+|service|coulisse_[gd])$',n)
    if m and m[1] in A and m[1] not in mort: mort.discard(n)
fich={};mod={};rec={}
for b,L in per.items():
    if b+'.bin' not in E or b.startswith('m2'): continue
    tous=list(json.loads(lire(b+'.json'))['assets']);m=[k for k in tous if k in mort and DE[k]==b]
    if m and len(m)==len(tous): mod[b]=tous;fich[b+'.bin']=fich[b+'.json']='modèles posés sur aucune map (29 déc.)'
    elif len(m)>2 and b!='plus_vehicules': rec[b]=m
for n in mort:
    if 'lum_%s.webp'%n in E: fich['lum_%s.webp'%n]='lumière d’un modèle posé sur aucune map (29 déc.)'
viv=[n for n in A if not(n in mort and (DE[n] in mod or n in rec.get(DE[n],())))]
MJ={};AJ={}  # chaque .json de modèles, lu seul : une matière peut exister dans plusieurs fichiers
for n in E:
    if n.endswith('.json') and n not in JS and n not in fich:
        X=json.loads(lire(n));MJ[n]=X.get('mats',{});b=n[:-5]
        AJ[n]=[a for D_ in(X['paquets'].values() if 'paquets' in X else [X]) for k,a in D_['assets'].items() if k not in rec.get(b,())]
J1=set().union(*JS.values());utiles={p['m'] for L in AJ.values() for a in L for P in a['parts'].values() for p in P}
def tenu(n):
    """Un nom que le programme fabrique. Un motif qui n'a que la fin (x+'_nor.webp') ne tient que si le début est un mot du programme ou des données (règle du 28 déc.)."""
    for q,s in motifs.par(n):
        if not s.startswith('+'): return True
        d=n[:-len(s)+1]
        if d.rstrip('_') in MOT or d in J1 or d.split('_')[0]=='sol': return True
    return False
nomme=lambda m: m in MOT or m in J1 or re.search(r"['\"`]"+re.escape(m)+r"['\"`]",CODE) or tenu(m)
toutes={m for X in MJ.values() for m in X};mats_morts=sorted(m for m in toutes-utiles if not nomme(m));mm=set(mats_morts);garde=toutes-mm
im=lambda f_:{X[m][k] for X in MJ.values() for m in X if f_(m) for k in('couleur','relief','rugosite_metal') if X[m].get(k)}
g=im(lambda m:m not in mm);DOUTE=re.compile(r'^(plus_armes|nat_|butin|portes|lum_|montre_|pack|menu|carte)')
def libre(n):
    b=n[:-5];return n.endswith('.webp') and n not in g and n not in CODE and n not in INDEX and not re.search(r'(?<![\w])'+re.escape(b)+r'(?![\w])',CODE+INDEX) and n not in J1 and b not in J1 and not DOUTE.match(n) and not tenu(n) and not tenu(b)
img=sorted(n for n in E if libre(n));z=lambda n:E[n][1]+(E[n][7] if len(E[n])>8 else 0)
json.dump({'fichiers':fich,'modeles':mod,'recoupe':rec,'images':img,'garde_mats':sorted(garde),'mats_morts':mats_morts},open(D+'plus/a_retirer.json','w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
    print('modèles morts',len(mort),'fichiers',len(fich),round(sum(map(z,fich))/1e6,2),sorted(mod));print('recoupés',{b:len(m) for b,m in rec.items()});print('images',len(img),round(sum(map(z,img))/1e6,2),[(n,z(n)//1000) for n in sorted(img,key=z,reverse=True)[:25]])
    d=[n for n in im(lambda m:m in mm) if n in E and n not in g and n not in img];print('matières mortes',len(mm),'sur',len(toutes),'; images mortes gardées par doute',len(d),round(sum(map(z,d))/1e6,1),[(n,z(n)//1000,motifs.par(n)[:1]) for n in sorted(d,key=z,reverse=True)[:6]])
