"""sols.py i n : les sols atteints A PIED depuis dehors, batiment par batiment -> sols/i.npz {rang: points x,y,z}. C'est l'inondation de butin3.py, telle quelle, coupee apres le calcul des sols."""
import sys,re,os
i,n=sys.argv[1:3];S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';s=open(S+'butin3/butin3.py',encoding='utf8').read()
sys.argv=['x',os.environ.get('VPR',S+'final/etat/pret'),os.environ.get('VDA',S+'final/etat/data'),i+'/'+n];__file__=S+'butin3/butin3.py'
a,b="    aire=(ici&(toit<13.9)).sum()*G*G;","t0=time.time();S=[];BA="
assert s.count(a)==1 and s.count(b)==1
exec(s.split(b)[0].replace(a,"    return P[ici]\n"+a))
S_='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/vie4/'+os.environ.get('VSO','sols')+'/%s.npz';t=time.time();O={}
for k,(m,q,_) in enumerate(json.load(open(S+'remplit/vie4/liste.json'))):
    if k%n_==i_:
        try: p=batiment(m,q)
        except Exception as e: print('RATE',m,repr(e)[:120]);continue
        O['%s|%.2f|%.2f'%(m,q[0],q[1])]=np.asarray(p,'f4').reshape(-1,3)
np.savez_compressed(S_%i_,**O);print(i_,len(O),'batiments',sum(len(p)>0 for p in O.values()),'ou on entre',round(time.time()-t),'s')
