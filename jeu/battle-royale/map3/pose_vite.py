"""pose_vite.py DOSSIER LIEU… : map nue + pose des lieux, dans final/vite/DOSSIER (pret, data), sans controle ni butin : pour regarder un lieu vu du ciel avec dessus.py."""
import subprocess,sys,shutil,os,time
DOS={'vertige':'rue29','port':'port29','gare':'gare30','braise':'braise29','temoin':'temoin29','beton':'beton29','stade':'stade29','hopital':'hopital29','place_cm':'place29','fete':'fete29'}   # 28 dec. : la rue d'essai (vrais modeles gratuits) a pris la place de l'ancien centre-ville
S='/tmp/claude-0/s/676820219990/scratchpad/';Q=S+'equipes/';E=Q+'final/vite/'+sys.argv[1]+'/';PYB=S+'blender/env/bin/python';t=time.time()
shutil.rmtree(E,ignore_errors=True);os.makedirs(E)
for a,b in(('pret3','pret'),('data3','data')):shutil.copytree(Q+'final/avant_lieux/'+a,E+b,symlinks=True)
sys.path.insert(0,Q+'final');import json,range_lieux as RL;_c=json.load(open(E+'pret/m2_carte.json'));json.dump(RL.nettoie_map(_c),open(E+'pret/m2_carte.json','w'),ensure_ascii=False,separators=(',',':'))
for e in sys.argv[2:]:
    r=subprocess.run([PYB if e in('beton','port','braise','vertige','stade','centrale','place_cm','hopital','manoir','fete','aerodrome','ecole','scierie','ferme','plage','lotissement','petits1','petits2','petits3','petits4','marche','phare','carriere','geantes','lac','campagne','mobilier','routes','details','quetes','guerre','vie') else sys.executable,Q+DOS.get(e,e)+'/donnees/pose.py',E+'pret/',E+'data/'],capture_output=True,text=True,cwd=Q+DOS.get(e,e)+'/donnees');print(e,r.returncode,(r.stdout[-260:]+r.stderr[-500:]).strip().replace('\n',' '),round(time.time()-t),'s',flush=True)
