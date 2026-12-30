"""reseau.py <pret> : retire de m2_reseau.json les murs fantomes (murs_fantomes.json : ni route, ni pont, ni objet a moins d'1 m). Relancable. pose(P) pour un autre script."""
import json,os,sys
def pose(P):
    f=os.path.join(P,'m2_reseau.json');J=json.load(open(f));cle=lambda s:tuple(round(v,1) for v in s)
    F={cle(s) for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'murs_fantomes.json')))};n=len(J['solides']);J['solides']=[s for s in J['solides'] if cle(s) not in F]
    with open(f+'.tmp','w') as h: json.dump(J,h,ensure_ascii=False,separators=(',',':'))
    os.replace(f+'.tmp',f);print('murs fantomes retires',n-len(J['solides']),'sur',len(F),'; restent',len(J['solides']))
if __name__=='__main__': pose(sys.argv[1])
