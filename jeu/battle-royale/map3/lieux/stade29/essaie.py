"""essaie.py [noms] : dessine chaque modele sans l'ecrire, pour voir les fautes de programme (quelques secondes)"""
import sys,traceback;a=sys.argv[1:];sys.argv=sys.argv[:1]
import bat29 as M
for n,f in {**M.F29,**M.K29}.items():
    if a and n not in a: continue
    for lo,mo in((0,0),(0,1),(1,0)):
        try: B=M.Kit(3,bool(lo),bool(mo));f(B);print(n,'loin' if lo else 'moyen' if mo else 'pres',sum(sum(len(x) for x in v) for v in B.T.values()),end=' | ')
        except Exception: print('\nRATE',n,lo,mo,traceback.format_exc()[-420:]);break
    print()
