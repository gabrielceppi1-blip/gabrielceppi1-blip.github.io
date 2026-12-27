"""prends_dedans.py [dossier des pieces] : copie vraie (pas de liens) du dernier etat prouve de v27/dedans : pieces, images, dedans_neuf/, corr_dedans.json. Ensuite : effacer data/m2_murs.*, donnees_m2.py, monte.py, lien.py, murs, donnees_m2.py."""
import json,os,shutil,sys
S="/tmp/claude-0/s/676820219990/scratchpad/v27/";M=S+"v27/";D=S+"dedans/";E=sys.argv[1] if len(sys.argv)>1 else D+"modeles"
for d,s in(("dedans/modeles",E),("dedans/images",D+"images"),("dedans_neuf",D+"neuf")):
    o=M+d;os.makedirs(o,exist_ok=True);L=[f for f in os.listdir(s) if os.path.isfile(s+"/"+f)]
    for f in os.listdir(o):
        if f not in L: os.unlink(o+"/"+f)
    n=0
    for f in L:
        r=os.path.realpath(s+"/"+f)
        if d=="dedans/modeles" and "/lieux" in r:  # une piece d'ailleurs : donnees_m2 la trouve deja
            if os.path.exists(o+"/"+f): os.unlink(o+"/"+f)
            continue
        shutil.copyfile(r,o+"/"+f);n+=1
    print(d,n)
if not os.path.exists(M+"dedans/modeles/sapins27.bin"):
    for x in("json","bin"): shutil.copyfile(D+"modeles/sapins27."+x,M+"dedans/modeles/sapins27."+x)
shutil.copyfile(D+"corr.json",M+"corr_dedans.json");print("retouches",len(json.load(open(D+"corr.json",encoding="utf8"))))
