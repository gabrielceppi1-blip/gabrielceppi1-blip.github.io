"""Do my texts still fit with those of the other teams? Both orders. Nothing is written but in amis/mele/."""
import json,os,shutil
B='/tmp/claude-0/s/676820219990/scratchpad/v25/';A=['amis_corr.json'];O=['tir_corr.json','charge_corr.json','menu_corr.json']
for ordre in (A+O,O+A):
    D=B+'amis/mele/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D);T={}
    for f in os.listdir(B+'Final25'):
        if f.endswith(('.js','.html','.py')):T[f]=open(B+'Final25/'+f,encoding='utf8').read()
    for c in ordre:
        if not os.path.exists(B+c):print(c,'absent');continue
        L=json.load(open(B+c,encoding='utf8'));mal=deja=0
        for e in L:
            f,o,n=e[:3]
            if f not in T:print(c,'fichier inconnu',f);continue
            k=T[f].count(o)
            if k!=1:
                if n in T[f]:deja+=1;continue
                mal+=1;print('  ',c,f,k,o[:90].replace('\n','¶'));continue
            T[f]=T[f].replace(o,n)
        print(c,len(L),'textes, qui ne passent pas',mal,'déjà mis',deja)
    for f,t in T.items():open(D+f,'w',encoding='utf8').write(t)
    print('--')
