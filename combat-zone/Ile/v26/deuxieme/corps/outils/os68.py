"""os68.py : OS68.json, the bones of sq.py -> the columns of the game (for the finishers of team X)"""
import sys,json;C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';sys.path.insert(0,C+'outils')
import mh
jeu=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]+['Arme','L Tors1','L Tors2','R Tors1','R Tors2','L Bras','R Bras','L Coude','R Coude','L Genou','R Genou']+[f'{s} {n}{i}' for s in 'LR' for n in('Pouce','Index','Majeur','Annulaire','Auriculaire') for i in(1,2,3)]+[f'{s} {n}' for n in('Epaule','Hanche','Cuisse') for s in 'LR']
assert len(jeu)==69;I={n:i for i,n in enumerate(jeu)};M={};mal=[]
base={'pelvis':'Pelvis','spine_01':'Spine','spine_02':'Spine1','spine_03':'Spine2','neck_01':'Neck','head':'Head'};mem={'clavicle':'Clavicle','upperarm':'UpperArm','lowerarm':'Forearm','hand':'Hand','thigh':'Thigh','calf':'Calf','foot':'Foot','ball':'Toe0'};doi={'thumb':'Pouce','index':'Index','middle':'Majeur','ring':'Annulaire','pinky':'Auriculaire'};ai={'epaule':'Epaule','bras':'Bras','coude':'Coude','tors1':'Tors1','tors2':'Tors2','hanche':'Hanche','cuisse':'Cuisse','genou':'Genou'}
for n in list(mh.OS)+[f'{k}_{s}' for s in 'lr' for k in ai]:
    a=n.split('_');s=a[-1].upper()
    if n in base: M[n]=I[base[n]]
    elif a[0] in mem and len(a)==2: M[n]=I[f'{s} {mem[a[0]]}']
    elif a[0] in doi: M[n]=I[f'{s} {doi[a[0]]}{int(a[1])}']
    elif a[0] in ai: M[n]=I[f'{s} {ai[a[0]]}']
    else: mal.append(n)
print('sans place',mal,'| places',len(M),'distinctes',len(set(M.values())))
if not mal: json.dump({'doc':'os de sq.py -> colonne du jeu (0 a 68) ; la colonne 22 est l arme','colonnes':jeu,'place':M},open(C+'OS68.json','w'),ensure_ascii=False,indent=0)
