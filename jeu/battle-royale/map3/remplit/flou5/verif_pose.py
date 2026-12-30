"""verif_pose.py : pose_flou.sh sur de petites copies neuves de avant/ : normale, relancee, puis map changee (image, modele absent, formes coupees, toile deplacee, gares et secrets en plus)"""
import json,os,shutil,subprocess,tempfile
ICI=os.path.dirname(os.path.realpath(__file__))+'/';C='entrepot_gf_cirque'
def lit(f): return json.load(open(f,encoding='utf8'))
def met(f,j): json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def pose(d): r=subprocess.run([ICI+'pose_flou.sh',d+'/pret',d+'/data'],capture_output=True,text=True);assert r.returncode==0,r.stderr;return r.stdout
def tout(d): return {p+f:open(d+p+f,'rb').read() for p in('/pret/','/data/') for f in sorted(os.listdir(d+p))}
def cas(nom,change=lambda d:None,juge=lambda d,o:None):
    with tempfile.TemporaryDirectory(dir=ICI) as t:
        d=t+'/m';shutil.copytree(ICI+'avant',d);change(d);o=pose(d);juge(d,o);print('OK',nom,'|',' / '.join(l[:95] for l in o.splitlines()))
def deux(d,o): a=tout(d);assert 'REFUS' not in o;pose(d);assert tout(d)==a,'2e passage different'
def im(d): shutil.copyfile(d+'/pret/pk_ep_brun_col.webp',d+'/pret/pk_ep_bleu_col.webp');os.remove(d+'/pret/bf_bull_col.webp')
def absent(d): j=lit(d+'/pret/m2_paquets.json');del j[C];met(d+'/pret/m2_paquets.json',j)
def coupe(d): os.truncate(d+f'/pret/{C}.bin',120000)
def toile(d):
    f=d+f'/pret/{C}.json';j=lit(f)
    for L in j['assets'][C]['parts'].values():
        for k in L:
            if k['m']=='ind_toile': k['sz'][2]*=3
    met(f,j)
PLUS={'g4_quai':[[1,2,3,0,1,0]],'s4_cle':[[-100,-548,19,0,1,0]]}
def gares(d):
    for f in(d+'/pret/m2_carte.json',d+'/data/m2_placements.json'): j=lit(f);j['inst'].update(PLUS);met(f,j)
def garde(d,o): i=lit(d+'/pret/m2_carte.json')['inst'];assert 'REFUS' not in o and all(i[n]==v for n,v in PLUS.items())
def intact(d,o): assert 'REFUS chapiteau' in o and not os.path.exists(d+f'/pret/{C}.bin.tmp') and 'plantes otees' in o
cas('normale puis relancee',juge=deux)
cas('image changee, image absente',im,lambda d,o:exec("assert o.count('REFUS image')==2 and 'plus fines : 7' in o"))
cas('modele absent',absent,intact);cas('formes coupees',coupe,intact);cas('toile changee',toile,intact);cas('gares et secrets en plus',gares,garde)
