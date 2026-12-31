"""sol_foret2.py : le sol des deux bois et des couloirs. seme(K, HF, bs) = foret/sol.py applique a plan_douce/ (+ couloirs) et plan_monts/, ecrits par pose_foret2.pose. A appeler juste apres foret/sol.seme (nom different de sol.py expres : __import__ rendrait celui de foret)."""
import os,importlib.util
D=os.path.dirname(os.path.abspath(__file__))
def seme(K,HF,bs):
    for n in('douce','monts'): sp=importlib.util.spec_from_file_location('sol_'+n,D+'/../foret/sol.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);m.D=D+'/plan_'+n;m.seme(K,HF,bs)
    return K
