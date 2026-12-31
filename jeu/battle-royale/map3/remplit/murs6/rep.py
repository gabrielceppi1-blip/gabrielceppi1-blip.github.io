"""rep.py SORT noms... : repare.py de chasse4 sur ces modeles seulement ; base/ = sans retailles, essai/ = avec col/ ; ecrit col/retailles.json (rien si deja bon)"""
import sys,os,json,glob
S=sys.argv[1];Q=set(sys.argv[2:]);W=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[W+'../chasse4',W+'../chasse3'];sys.argv=sys.argv[:1]
os.environ.update(SORT=S,PRET=W+'essai/pret',CARTE=W+'essai/pret',DATA=W+'essai/data')
import repare as R;R.ORIG=W+'base/pret/';R.F_RT=W+'col/retailles.json'
RT=json.load(open(R.F_RT));import numpy as np;b_=R.base;AU=[json.load(open(W+'col/'+f+'.json')) for f in('cols','ajouts','baies')]
def base(n):      # modele que seules les retailles touchent : son solide d'origine est « col_avant »
    f,j=R.KIT[n];c=j['assets'][n].get('col_avant')
    return b_(n) if not c or n in AU[0] or n in AU[2] or (AU[1].get(n) or {}).get('boites') or (AU[1].get(n) or {}).get('ote') else np.frombuffer(np.memmap(f[:-5]+'.bin',np.uint8,'r')[c['p']:c['p']+c['n']*36].tobytes(),'<f4').reshape(-1,3,3).astype(float)
R.base=base
for n in Q:      # retaille devenue fausse (le modele a change) : on repart de zero
    if n in RT and RT[n]['n0']!=len(R.base(n)): print('perimee',n,RT[n]['n0'],len(R.base(n)));RT.pop(n)
json.dump(RT,open(R.F_RT,'w'),separators=(',',':'))
tr=[r for f in sorted(glob.glob(R.S_+'trav_*.json')) for r in json.load(open(f))]
vraies=R.KIT;R.KIT={n:v for n,v in vraies.items() if n in Q};r0=R.vis
R.S_=W+'tmp_rep/';os.makedirs(R.S_,exist_ok=True)
for f in glob.glob(S+'/*'): d=R.S_+os.path.basename(f);os.path.lexists(d) or os.symlink(os.path.abspath(f),d)
for f in glob.glob(R.S_+'trav_*.json'): os.remove(f)
json.dump([r for r in tr if r[1] in Q],open(R.S_+'trav_0.json','w'))
R.fait_(0,1);o=json.load(open(R.S_+'ret_0.json'))
for n,v in o.items(): print(n,'n0',v['n0'],'ote',len(v['ote']),'plus',len(v['plus']))
RT.update(o);json.dump(RT,open(R.F_RT,'w'),separators=(',',':'));os.remove(R.S_+'ret_0.json')
