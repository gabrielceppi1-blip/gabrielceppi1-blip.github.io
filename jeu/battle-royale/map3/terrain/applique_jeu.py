"""applique_jeu.py <dossier jeu> : mes trois retouches du programme, a poser sur la copie du moment (une retouche deja posee est sautee)"""
import sys,os
J=sys.argv[1].rstrip('/')+'/'
def r(f,L):
    p=J+f;t=open(p).read()
    for a,b in L:
        if b in t: print('deja',f);continue
        assert a in t,(f,a[:60]);t=t.replace(a,b,1);print('pose',f)
    open(p,'w').write(t)
r('en-attente/code/ile27.js',[("if(/^kit_/.test(n))return mur2(await lire(n,c.tex),n,{chute:.3});","if(n==='kit_beton'){/* viaducs : le beton deja dans le jeu */const m=await lire('ind_beton',c.tex);m.name=n;const r=mur2(m,'kit_crepi',{chute:.3});r.color.setRGB(.90,.94,1);return r}if(/^kit_/.test(n))return mur2(await lire(n,c.tex),n,{chute:.3});"),
 ("socle:700,","socle:900,pylone:1400,cable:800,'ballast viaduc':420,"),("/^(acier|maconnerie|taille|","/^(acier|pylone|maconnerie|taille|")])
# plus de flaques par temps sec : les plaques lisses gris-bleu dans l'herbe
r('en-attente/code/horloge.js',[("humide.value=.42+.34*e.mouille","humide.value=.16+.60*e.mouille")]);r('graphismes/code/nature.js',[("uMasque.value=t;humide.value=.42;return t}const M=","uMasque.value=t;humide.value=.16;return t}const M=")])
