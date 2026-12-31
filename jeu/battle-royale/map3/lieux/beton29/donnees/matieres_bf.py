"""Matieres du chantier BETON-FRAIS : photos CC0 de Poly Haven, eclaircies et reprises ; ecrit pret/bf_*.webp. Se sert des fonctions de matieres31.py."""
import re
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/donnees/matieres31.py',encoding='utf8').read();_a,_b=_t.split('# --- the yard');_s=_b[_b.index('# --- our stencils'):]
exec(_a.replace('equipes/temoin/','equipes/beton29/'))
def leger(n):   # normales et rugosite a 512 : personne ne voit la difference, le poids est divise par trois
    for s,q in(('nor',80),('arm',70)): p=O+n+'_'+s+'.webp';Image.open(p).resize((640,640) if s=='nor' else (512,512),Image.LANCZOS).save(p,quality=q,method=5)
t=1024;yy,xx=np.mgrid[0:t,0:t]/t
# beton coffre, clair : 3 m de cote, panneaux de 1,5 m, joints, trous de banche, coulures
a=ton(im('tfmur_col',t),(206,199,184),.55,.8);b=ton(im('tfcour_col',t),(196,190,176),.5);m=np.clip((bruit(t,3,105)-.4)*3,0,1)[...,None];a=a*(1-m*.45)+b*m*.45
j=np.zeros((t,t),'f4')
for c in(0,t//2): j[:, [(c+k)%t for k in(-1,0,1,2)]]=.75
for c in(0,int(t*.42),int(t*.84)): j[[(c+k)%t for k in(-1,0,1)],:]=np.maximum(j[[(c+k)%t for k in(-1,0,1)],:],.55)
tr=np.zeros((t,t),'f4')
for u in(.12,.38,.62,.88):
    for v in(.16,.60): d=np.hypot((xx-u),(yy-v))*3;tr=np.maximum(tr,np.clip((.034-d)*70,0,1))
f=fissures(t,2,111,.8)*.7;teinte=1+((xx*2).astype(int)%2*2-1)*.022;co=np.zeros((t,t),'f4')
for u in(.12,.38,.62,.88): co=np.maximum(co,np.clip(1-np.abs(xx-u)*46,0,1)*np.clip((((yy-.17)%1)*-2.2+1),0,1)*.35)
a*=teinte[...,None];a*=(1-.42*j)[...,None]*(1-.78*tr)[...,None]*(1-.5*f)[...,None]*(1-co*.45)[...,None]*(.88+.24*bruit(t,3,112))[...,None];a=a*(1-co[...,None]*.12)+np.array([.42,.27,.15])*co[...,None]*.12
paquet('bf_banche',a,'tfmur',t,np.clip(j*.8+tr+f,0,1),q=80);leger('bf_banche')
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/donnees/sol_bf.py',encoding='utf8').read())
a=ton(im('bfbloc_col',t),(188,184,174),.55,.75);a*=(.86+.28*bruit(t,4,120))[...,None];paquet('bf_bloc',a,'bfbloc',t,q=80,fort=1.2);leger('bf_bloc')
a=ton(im('bfargile_col',t),(204,120,76),1.25,.85);a*=(.86+.28*bruit(t,4,121))[...,None];paquet('bf_argile',a,'bfargile',t,q=80,fort=1.2);leger('bf_argile')
a=ton(im('bfply_col',t),(214,170,104),1.1,.8);h=np.clip((bruit(t,5,122)-.62)*6,0,1)[...,None];a=a*(1-h*.4)+np.array([.62,.60,.55])*h*.4;paquet('bf_ply',a,'bfply',t,q=78);leger('bf_ply')
a=ton(im('bfterre_col',t),(158,126,88),.8,.8);a*=(.85+.3*bruit(t,3,123))[...,None];paquet('bf_terre',a,'bfterre',t,q=80,fort=1.3);leger('bf_terre')
a=ton(im('bfsable_col',t),(216,186,136),.8,.8);paquet('bf_sable',a,'bfsable',t,q=76);leger('bf_sable')
# bache bleue, 2,4 m : trame fine, plis verticaux, lisiere a oeillets, poussiere en bas
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/donnees/bache_bf.py',encoding='utf8').read())
# nos pochoirs : meme feuille que le kit temoin, nos mots
for x,y in(('BRUMAL FRET','BÉTON-FRAIS'),("'NORDAL'","'GRAND CHANTIER'"),("'TF 07'","'BF 07'"),("'TF 12'","'BF 12'"),("'QUAI 3'","'NIVEAU 2'"),("'QUAI 4'","'NIVEAU 3'"),('TÔLE-FROIDE','BÉTON-FRAIS'),("'ATELIER'","'BUREAU'"),('ATELIERS MARNAC','COFFRAGES ODELAN'),('tf_signes_col','bf_signes_col'),("O+'tf_*","O+'bf_*")): assert x in _s,x;_s=_s.replace(x,y)
exec(_s)
