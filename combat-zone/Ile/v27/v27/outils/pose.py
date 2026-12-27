"""pose.py <lien garde> <dossier du vrai lien> : rend le second pareil au premier, a l'octet : copie ce qui manque ou differe, enleve ce qui n'y est plus, puis relit tout. Les deux doivent etre des liens du jeu (index.html, jeu.js, f/liste.json)."""
import os,shutil,sys,filecmp
A,B=map(os.path.abspath,sys.argv[1:3])
for d in(A,B):
    for f in("index.html","jeu.js","f/liste.json"): assert os.path.isfile(d+"/"+f),d+" n'est pas un lien du jeu : "+f
lis=lambda d:{os.path.relpath(os.path.join(a,f),d) for a,_,F in os.walk(d) for f in F}
a,b=lis(A),lis(B);n=o=0
# l'index en dernier : tant qu'il n'est pas change, l'ancien jeu est entier
for f in sorted(a,key=lambda f:(f=="index.html",f=="f/liste.json",f)):
    if f in b and filecmp.cmp(A+"/"+f,B+"/"+f,shallow=False): continue
    os.makedirs(os.path.dirname(B+"/"+f),exist_ok=True);shutil.copyfile(A+"/"+f,B+"/"+f+".neuf");os.replace(B+"/"+f+".neuf",B+"/"+f);n+=1;o+=os.path.getsize(A+"/"+f)
for f in b-a: os.unlink(B+"/"+f)
assert lis(B)==a and all(filecmp.cmp(A+"/"+f,B+"/"+f,shallow=False) for f in a)
print("pose :",n,"fichiers copies",round(o/1e6,1),"Mo,",len(b-a),"enleves ; pareil a l'octet ;",round(sum(os.path.getsize(B+"/"+f) for f in a)/1e6,1),"Mo")
