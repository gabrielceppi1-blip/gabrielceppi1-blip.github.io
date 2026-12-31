"""garde.py : attend qu'une equipe depasse 35 etapes ou 230 000 de memoire, ou 9 min ; imprime les compteurs"""
import time,sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit');from conso import lire
deja=set(sys.argv[1:]);t=time.time()
while time.time()-t<540:
    L=lire();X=[a for a in L if (a[1]>=35 or a[2]>=200) and a[0][:6] not in deja]
    if X: print('A COUPER',X);break
    time.sleep(15)
print(lire())
