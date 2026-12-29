import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D={w['nom']:w for w in json.load(open(S+'final/etat/pret/m2_reseau.json'))['W']}
for n in ['p24','p2','p71','p9','passage','p59','hopital','p47','entree_19_1']:
    w=D[n];p=np.array(w['P'])*[1,-1];h=np.array(w['h']);k=max(1,int(6/w['ds']));s=(h[k:]-h[:-k])/(k*w['ds']);i=int(np.abs(s).argmax())
    print(n,w['genre'],w['l'],'L',round(len(p)*w['ds']),'de',p[0].round().tolist(),round(h[0],1),'a',p[-1].round().tolist(),round(h[-1],1),'moy %.0f%%'%(100*abs(h[-1]-h[0])/(len(p)*w['ds'])),'max6m %.0f%%'%(100*abs(s[i])),'en',p[i].round().tolist(),'cumul',round(np.abs(np.diff(h)).sum(),1))
