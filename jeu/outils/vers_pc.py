"""vers_pc.py [DOSSIER=jeu/sortie] : prépare l'essai d'un programme sur le PC du joueur (dossier « test combat zone », Remote Control). Range dans essais/ (compressé) m2.js et tout ce que publier.py a préparé dans sortie/lien, pousse sur la branche et donne le numéro à mettre dans mission.json ("version"). Le PC prend ces fichiers tout seul (essai.mjs) ; le reste vient du jeu en ligne. Faire d'abord : construire.sh puis publier.py --normal [--liste …] (à blanc)."""
import gzip,hashlib,json,os,shutil,subprocess,sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));S=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else R+'/jeu/sortie');E=R+'/essais'
if os.path.isdir(E): shutil.rmtree(os.path.normpath(E))
os.makedirs(E);L=[]
F={'m2.js':S+'/m2.js','index.html':S+'/lien/index.html'}
for d,_,N in os.walk(S+'/lien'):
    for n in N: F[os.path.relpath(d+'/'+n,S+'/lien')]=d+'/'+n
F['m2.js']=S+'/m2.js'
for p,f in sorted(F.items()):
    b=open(f,'rb').read();h=hashlib.sha1(b).hexdigest()[:12];z=gzip.compress(b,6);open(E+'/'+h,'wb').write(z);L.append([p,h,len(b)])
json.dump(L,open(E+'/liste.json','w'));g=lambda *c:subprocess.run(['git','-C',R,*c],check=True,capture_output=True,text=True).stdout.strip()
g('add','-A','essais');g('commit','-q','-m','Essai sur le PC du joueur\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01EBc86qQGF9on7F62rrVUPi');g('push','-q','origin','claude/nice-goldberg-sjvjoy')
print('version',g('rev-parse','HEAD'),len(L),'fichiers',round(sum(os.path.getsize(E+'/'+h) for _,h,_ in L)/1e6,1),'Mo')
