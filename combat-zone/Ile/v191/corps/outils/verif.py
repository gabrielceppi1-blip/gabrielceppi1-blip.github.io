import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
A=np.frombuffer(open(CO+'f/anim.bin','rb').read(),'<f2').reshape(-1,23,3,4).astype(float); R=[]
for f in (3,60,200,345,900,1040): m=np.zeros((33,3,4)); m[:23]=A[f]; R.append(tors_mat(m).reshape(-1).tolist())
json.dump({'f':[3,60,200,345,900,1040],'m':R,'in':[A[f].reshape(-1).tolist() for f in (3,60,200,345,900,1040)]},open(CO+'sortie/verif.json','w'))
