"""prends_autres.py : reprend les reparations des equipes robots et fluide (corr.json ; poses.json pose dans m2_placements.json)."""
import json,os,shutil
S="/tmp/claude-0/s/676820219990/scratchpad/v27/";M=S+"v27/"
for e in("robots","fluide"):
    f=S+e+"/corr.json"
    if os.path.exists(f):
        L=json.load(open(f,encoding="utf8"));shutil.copyfile(f,M+"corr_%s.json"%e);print(e,len(L),"retouches")
f=S+"robots/poses.json"
if os.path.exists(f): shutil.copyfile(f,M+"poses.json")
