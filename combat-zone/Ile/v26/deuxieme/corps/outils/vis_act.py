import pickle
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'
J=[dict(out=C+f'rendus/visage_act_{s}.png',w=768,h=760,sujets=[(pickle.load(open(C+f'sortie/act_{s}.pkl','rb')),0,0,-.38)],de=(0,-1.7,y),vise=(0,0,y-.02),champ=14.5,samples=16) for s,y in(('h',1.70),('f',1.60))]
pickle.dump(J,open(C+'sortie/va.pkl','wb'))
