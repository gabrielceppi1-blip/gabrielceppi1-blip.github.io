"""Publication simulée : rien n'est envoyé. Écrit essai/f et essai/liste.json."""
import copy,os,shutil,sys,time
from base import *
import retire
shutil.rmtree(D+'essai',ignore_errors=True);os.makedirs(D+'essai/f');neufs={}
def pose(p,b): open(D+'essai/'+p,'wb').write(b);neufs[p]=len(b)
def lit(h):
    q=D+'essai/f/'+h;return open(q,'rb').read() if os.path.exists(q) else blob(h)
j=copy.deepcopy(J);print('avant',retire.poids(j));t=time.time();N=retire.passe(j,lit,pose);json.dump(j,open(D+'essai/liste.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(N,open(D+'essai/paquets.json','w'))
print('neufs',len(neufs),round(sum(neufs.values())/1e6,1),'Mo ;',round(time.time()-t),'s')
a=json.dumps(j);k=len(neufs);retire.passe(j,lit,pose,lambda *x:0);print('relancé : même liste',json.dumps(j)==a,'; fichiers en plus',len(neufs)-k)
