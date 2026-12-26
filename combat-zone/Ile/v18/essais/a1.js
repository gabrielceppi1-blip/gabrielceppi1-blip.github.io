const A=cz.C.a,o={};o.choix=A.choix;o.cls=A.classes.map(c=>[c.nom,c.armes.join('+'),JSON.stringify(c.sets),c.atouts.join()]);o.classe=A.classe;
const LA=cz.BR.LA,G=cz.BR.G;o.zone=LA.zone;o.phase=G.phase;o.mode=cz.mode;
return JSON.stringify(o)
