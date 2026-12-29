"""Matieres propres a BRAISE-NOIRE : quatre peintures, charbon, eau, pochoirs. Le reste vient du temoin (tf_*) et du chantier (bf_*)."""
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
_t=open(S+'temoin/donnees/matieres31.py',encoding='utf8').read();_a,_b=_t.split('# --- the yard');_p=_b[_b.index('# --- four paints'):_b.index('# --- wood')];_s=_b[_b.index('# --- our stencils'):]
exec(_a.replace('equipes/temoin/','equipes/braise29/'));t=1024
_p=_p.replace("dict(bleu=(46,108,164),orange=(214,112,44),vert=(80,134,80),creme=(214,202,170))","dict(jaune=(232,176,44),ciel=(120,172,196),rouge=(186,66,48),blanc=(222,218,206))").replace("if nom=='bleu'","if 0").replace("'tf_'+nom","'br_'+nom").replace('import os;os.unlink','0 and (lambda *a:0)');_p=_p.replace("-.70)*22","-.76)*22").replace("np.array([.30,.52,.66])","np.array([.16,.27,.34])");exec(_p)
a=ton(im('tftole_col',t),(186,184,174),.4,.8);v=bruit(t,3,220);w=np.clip((np.repeat(bruit(t,24,221)[:1],t,0)*.6+bruit(t,5,222)*.6-.62)*3,0,1);a*=(.86+.28*v)[...,None];a=a*(1-w[...,None]*.38)+np.array([.50,.36,.25])*w[...,None]*.38;sav('br_tole_col',a,76)
a=ton(im('bfgravier_col',t),(62,60,62),.35,1.1);a*=(.75+.5*bruit(t,5,201))[...,None];paquet('br_charbon',a,'bfgravier',t,q=74,fort=1.5)
for s,q in(('nor',76),('arm',66)): p=O+'br_charbon_'+s+'.webp';Image.open(p).resize((512,512),Image.LANCZOS).save(p,quality=q,method=5)
b=bruit(512,3,210);f=np.clip((bruit(512,10,211)-.60)*6,0,1);a=np.array([.30,.47,.45])*(.82+.36*b)[...,None];a=a*(1-.35*f[...,None])+np.array([.55,.62,.42])*.35*f[...,None];sav('br_eau_col',a,78)
for x,y in(('BRUMAL FRET','OSTRAL'),("'NORDAL'","'RAFFINERIE'"),("'TF 07'","'BN 07'"),("'TF 12'","'BN 12'"),("'QUAI 3'","'LIGNE 3'"),("'QUAI 4'","'LIGNE 5'"),('TÔLE-FROIDE','BRAISE-NOIRE'),("'ATELIER'","'POMPES'"),("'22G1'","'820 m3'"),("'2,6 t'","'35 bar'"),('ATELIERS MARNAC','FONDERIE OSTRAL'),('tf_signes_col','br_signes_col'),("O+'tf_*","O+'br_*")): _s=_s.replace(x,y)
exec(_s)
