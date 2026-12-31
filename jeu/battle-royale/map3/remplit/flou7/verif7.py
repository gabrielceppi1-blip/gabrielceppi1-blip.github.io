"""verif7.py [pret d'avant] : pose_flou7.sh sur des copies neuves (depuis avant/pret, l'etat apres flou6) : normale, relancee, formes changees, modele absent, voisin retire ; formes ecrites ; couleur moyenne de pres et de loin, avant et apres"""
import json,os,shutil,subprocess,sys,tempfile,hashlib;import numpy as np
ICI=os.path.dirname(os.path.realpath(__file__))+'/';AV=(sys.argv[1] if len(sys.argv)>1 else ICI+'avant/pret').rstrip('/')+'/';K=('rpm_kit','gu_kit','num_kit','vd_kit','tv_kit');PH='/home/user/gabrielceppi1-blip.github.io/fichiers/photos/batiments/';M=tuple(json.load(open(ICI+'avant.json')))
lit=lambda f:json.load(open(f,encoding='utf8'));met=lambda f,j:json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def pose(d): r=subprocess.run([ICI+'pose_flou7.sh',d+'/pret',d+'/data'],capture_output=True,text=True);assert r.returncode==0,r.stderr;return r.stdout
def tout(d): return {f:hashlib.md5(open(d+'/pret/'+f,'rb').read()).hexdigest() for f in sorted(os.listdir(d+'/pret'))}
def cas(nom,change,juge):
    with tempfile.TemporaryDirectory(dir=ICI) as t:
        d=t+'/m';os.makedirs(d+'/pret');os.makedirs(d+'/data');[shutil.copyfile(AV+f,d+'/pret/'+f) for f in [k+e for k in K for e in('.json','.bin')]+['m2_paquets.json']+[x for x in os.listdir(AV) if x.endswith('.webp') and not x.startswith('f7_')]]
        change(d);o=pose(d);juge(d,o);print('OK',nom,'| REFUS :',o.count('REFUS'),'| deja :',o.count('deja'))
TA={'p':('<u2',4),'r':('i1',4),'u':('<f4',2),'c':('u1',4)}
def formes(d,o):
    assert 'REFUS' not in o;a=tout(d);pose(d);assert tout(d)==a,'2e passage different';pq=lit(AV+'m2_paquets.json')
    for n in M:
        k=pq[n][0];j,j0=lit(d+'/pret/'+k+'.json'),lit(AV+k+'.json');B,B0=(open(q+k+'.bin','rb').read() for q in(d+'/pret/',AV));assert B[:len(B0)]==B0,'octets des autres modeles touches';a,b=j['assets'],j0['assets'];assert list(a)==list(b) and all(a[x]==b[x] for x in a if x not in M) and {x:v for x,v in a[n].items() if x!='parts'}=={x:v for x,v in b[n].items() if x!='parts'},'autre modele ou solides changes'
        T=a[n]['taille']
        for co,L in a[n]['parts'].items():
            s=0
            for q in L:
                g={c:np.frombuffer(B,t,q['n']*l,q[c]).reshape(-1,l) for c,(t,l) in TA.items()};I=np.frombuffer(B,'<u4' if q['w'] else '<u2',q['i'],q['x']);p=g['p'][:,:3]/65535.*np.array(q['sz'])+q['mn'];assert I.max()<q['n'] and np.isfinite(g['u']).all() and np.abs(g['u']).max()<60,(n,co,q['m']);v=p[I].reshape(-1,3,3)
                if co!='far': assert (p.min(0)>np.array(T[:3])-1.2).all() and (p.max(0)<np.array(T[3:])+1.2).all(),(n,co,q['m'],p.min(0),p.max(0))
                w=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(w,axis=1);s+=l.sum()/2;m=j['mats'][q['m']];sens=((w/np.maximum(l,1e-12)[:,None]*(g['r'][I][:,:3]/127.).reshape(-1,3,3).mean(1)).sum(1)*l).sum()/l.sum()
                if q['m'].endswith(('_signes','_lettres','_loin')) or '_f7_cont' in q['m']: assert sens>.5,(n,co,'plaque a l envers',sens)
                for c in('couleur','relief','rugosite_metal'): assert not m.get(c) or os.path.exists(d+'/pret/'+m[c]) or os.path.exists(AV+m[c]) or os.path.exists(PH+m[c]),m[c]
            print('  ',n,co,len(L),'morceaux',sum(q['i'] for q in L)//3,'triangles %.0f m2'%s)
def teinte_moyenne(P_,n,co):      # couleur moyenne de la surface (images du modele, 16 points par triangle), en valeurs d'ecran
    k_=PQ[n][0];j=lit(P_+k_+'.json');B=np.memmap(P_+k_+'.bin',np.uint8,'r');S=np.zeros(3);A=0
    for k in j['assets'][n]['parts'][co]:
        I=uv.rangs(B,k);t=uv.place(B,k)[I];a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;m=j['mats'][k['m']];f=next((x+m['couleur'] for x in(P_,AV,PH) if os.path.exists(x+m['couleur'])));c=uv.couleurs(B,k,I,IM.setdefault(f,uv.lin(np.asarray(Image.open(f).convert('RGB'))/255.)))*np.array(m.get('teinte') or [1,1,1]);S+=(c*a[:,None]).sum(0);A+=a.sum()
    return (S/A)**(1/2.2)*255
sys.path[:0]=[ICI+'../dessin4'];sys.argv=['x',AV,'/x'];import uv;from PIL import Image;IM={};PQ=lit(AV+'m2_paquets.json')
def couleurs(d,o):
    formes(d,o)
    for n in M: a,b=[np.linalg.norm(teinte_moyenne(p,n,'near')-teinte_moyenne(p,n,'far')) for p in(AV,d+'/pret/')];print('   ecart de couleur pres / loin',n,'avant %.0f apres %.0f'%(a,b));assert b<max(a+1,26),n
def formes_changees(d): f=d+'/pret/rpm_kit.json';k=lit(f)['assets']['rp_camion_bache']['parts']['near'][0];B=bytearray(open(d+'/pret/rpm_kit.bin','rb').read());B[k['p']]^=255;open(d+'/pret/rpm_kit.bin','wb').write(B)
def absent(d): j=lit(d+'/pret/m2_paquets.json');del j['nu_distrib'];met(d+'/pret/m2_paquets.json',j)
def voisin(d): f=d+'/pret/num_kit.json';j=lit(f);j['assets'].pop('nu_algeco',None);met(f,j)
cas('normale puis relancee',lambda d:None,couleurs)
def un(n):
    def g(d,o): assert o.count('REFUS')==1 and 'REFUS '+n in o and o.count(': de loin 1 morceau')+o.count(': flancs neufs')==len(M)-1,o
    return g
cas('formes du camion bache changees',formes_changees,un('rp_camion_bache'));cas('distributeur absent',absent,un('nu_distrib'))
def bon(d,o): assert 'REFUS' not in o,o
cas('voisin retire du paquet',voisin,bon)
print('images ajoutees :',sum(os.path.getsize(ICI+'images/'+f) for f in os.listdir(ICI+'images'))//1024,'Ko')
