"""ajoute.py [ecrire] : tous les CREDITS_AJOUT.txt des equipes -> combat-zone/CREDITS.md et jeu/menus/code/credits.js (ne met que ce qui manque ; relancable)."""
import re,glob,sys,html
R='/home/user/gabrielceppi1-blip.github.io/';Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
M=open(R+'combat-zone/CREDITS.md').read();J=open(R+'jeu/menus/code/credits.js').read()
NOM={'mobilier':'Mobilier de rue','campagne':'Campagne','details':'Détails et murets','guerre':'Traces de guerre','hopital29':'Hôpital','fete29':'Fête foraine','petits4':'Casse et terrain vague','plage':'Plage','routes':'Routes','modeles':'Remplissage de la map','idees':'Grands repères','modeles2':'Chantiers, rues, toits et intérieurs','metro':'Métro','rues':'Rues','chantiers':'Chantiers'}
id_=lambda u:u.rstrip('/ ;').split('-')[-1] if 'sketchfab' in u else u.rstrip('/ ;')
T=[];douteux=[]
for f in sorted(glob.glob(Q+'*/CREDITS_AJOUT.txt')+glob.glob(Q+'*/donnees/CREDITS_AJOUT.txt')+glob.glob(Q+'remplit/*/CREDITS_AJOUT.txt')):
    eq=f[len(Q):].replace('remplit/','').split('/')[0]
    if eq not in NOM: continue
    for l in open(f,encoding='utf8'):
        u=re.search(r'https://(?:sketchfab\.com/3d-models|polyhaven\.com/a|www\.loc\.gov/item)/[^\s|;),]+',l)
        if not u: continue
        u=u[0];g=re.search(r'« (.+?) » (?:par|de) (.+?)(?: \||,| CC)',l)
        if 'loc.gov' in u: t,a=(re.search(r'«\s*(.+?)\s*» http',l) or re.search(r'^\s*(.+?) \| http',l))[1],'WPA (Library of Congress)'
        elif g: t,a=g[1],g[2]
        elif l.count('|')>=3 and '« ' not in l: q=[x.strip() for x in l.split('|')];a,t=q[0],q[1]
        elif l.count(' - ')>=3: q=l.strip().split(' - ');k=next(i for i,x in enumerate(q) if x.startswith('CC'));a=q[k-1];t=' - '.join(q[:k-1])
        else: douteux.append((eq,l.strip()[:140]));continue
        li='domaine public' if 'loc.gov' in u else 'CC0' if 'CC0 ' in l.split('http')[-1]+l.split(u)[0][-25:] or 'polyhaven' in u else 'CC Attribution'
        if re.search('NonCommercial|NoDeriv|ShareAlike|-NC|-ND|-SA',l): sys.exit('LICENCE INTERDITE : '+l)
        T.append((eq,re.sub(r'\s+',' ',t),a.strip(' ;|'),li,u))
vu=set();P={}
for eq,t,a,li,u in T:
    if id_(u) in vu or id_(u) in M: continue
    vu.add(id_(u));P.setdefault(eq,[]).append((t,a,li,u))
print(len(T),'lignes lues ; nouveaux :',{k:len(v) for k,v in P.items()},'; pas compris :',douteux)
jm=[(t,a) for eq,t,a,li,u in T if li=='CC Attribution' and html.escape(a,quote=False) not in J and a not in J]
print('auteurs absents du menu :',sorted({a for _,a in jm}))
if 'ecrire' in sys.argv:
    for eq,L in P.items(): M+='\n## %s (29 décembre)\n'%NOM[eq]+''.join('- « %s » par %s, %s, %s\n'%q for q in L)
    if 'ambientcg.com' in ''.join(open(f).read() for f in glob.glob(Q+'routes/CREDITS_AJOUT.txt')) and 'Asphalt027C' not in M: M+='\n## Bitume, plaques d’égout (29 décembre)\n- ambientCG : Asphalt015, Asphalt027C, ManholeCover004, Grate001, CC0, https://ambientcg.com\n'
    if P:
        S=''
        for eq,L in P.items():
            mo=[q for q in L if 'loc.gov' not in q[3]]
            if mo: S+='<br><br><b>%s</b><br>Modèles 3D (Sketchfab, licence Creative Commons Attribution 4.0, sauf mention CC0), allégés et recolorés pour ce jeu : '%NOM[eq]+', '.join('« %s » : %s%s'%(html.escape(t,quote=False),html.escape(a,quote=False),' (CC0)' if li=='CC0' else '') for t,a,li,u in mo)
        if 'loc.gov' in str(P) and 'Library of Congress' not in J: S+='<br><br><b>Affiches anciennes</b><br>WPA Posters, Library of Congress, domaine public'
        assert '`' not in S and '${' not in S;i=J.rindex('`;');J=J[:i]+S+J[i:]
    open(R+'combat-zone/CREDITS.md','w').write(M);open(R+'jeu/menus/code/credits.js','w').write(J);open(Q+'final/jeu/menus/code/credits.js','w').write(J);print('ecrit')
