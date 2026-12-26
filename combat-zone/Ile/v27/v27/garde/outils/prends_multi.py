"""prends_multi.py : reprend la derniere version de v27/multi (g2, lieux, lots, matieres, numero, corr.json, retouches de rendu.js) et fond ses changements de foule.js dans le notre (trois sources : moteur = depart commun, tout = le notre, multi = le leur)."""
import json,os,shutil,subprocess,tempfile
S="/tmp/claude-0/s/676820219990/scratchpad/v27/";M=S+"v27/"
for f in("g2","lieux_g2","lots","matieres_g2","numero"): shutil.copyfile(S+"multi/neuf/%s.js"%f,M+"multi_neuf/%s.js"%f)
shutil.copyfile(S+"multi/corr.json",M+"corr_multi_src.json");shutil.copyfile(S+"multi/rendu_retouches.json",M+"rendu_retouches.json")
d=tempfile.mkdtemp(dir=M+"log")
def plie(p,q): open(q,"w",encoding="utf8").write(open(p,encoding="utf8").read().replace("\n","\x01").replace(";",";\n").replace("{","{\n"))
for f in("foule","kit","horloge","pieces","eau"):
    for n,p in(("a",S+"tout/neuf/"),("o",S+"moteur/neuf/"),("b",S+"multi/neuf/")): plie(p+f+".js",d+"/"+n)
    r=subprocess.run(["git","merge-file","-p",d+"/a",d+"/o",d+"/b"],capture_output=True,text=True)
    if r.returncode: print("CONFLIT",f,r.returncode);continue
    t=r.stdout.replace("\n","").replace("\x01","\n");a=open(S+"tout/neuf/"+f+".js",encoding="utf8").read()
    if t!=a: print(f,"fondu",len(a),"->",len(t));open(M+"neuf/"+f+".js","w",encoding="utf8").write(t)
shutil.rmtree(d)
