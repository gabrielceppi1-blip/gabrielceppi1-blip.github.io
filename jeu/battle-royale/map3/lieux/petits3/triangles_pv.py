"""triangles_pv.py : triangles de pres / milieu / loin, lieu par lieu, objets compris"""
import json,os,subprocess,sys
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
for q in('pont','potager','tuyaux'):
    o=json.loads(subprocess.run([sys.executable,'-c',"import json;import plan_pv29 as P;print(json.dumps([[k[0],P.BOX[k[0]][2]] for k in P.OBJ]+[['entrepot_pv_'+n,'entrepot_pv_'+n] for n in[*P.BAT,'sol_'+P.QUI]]))"],env=dict(os.environ,PV=q),capture_output=True,text=True).stdout);t={'near':0,'moyen':0,'far':0};D={}
    for n,k in o:
        a=json.load(open(next(E+d+'/pret/'+k+'.json' for d in('petits3','manoir','place_cm','beton') if os.path.exists(E+d+'/pret/'+k+'.json'))))['assets'][n]
        for c in t: s=sum(p['i'] for p in a['parts'].get(c,[]))//3;t[c]+=s;D[n]=max(D.get(n,0),s)
    print('triangles',q,t,{k:v for k,v in D.items() if not k.startswith('entrepot')})
