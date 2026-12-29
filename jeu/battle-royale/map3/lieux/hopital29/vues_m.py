"""vues_m.py <planche.jpg> <vue>… : photos des salles meublees par la visionneuse (vraies matieres). vue = batiment/lettre de piece/numero, ou batiment@px,py,pz>tx,ty,tz ; cour = les urgences et leurs ambulances"""
import sys,json,math,os,pickle,subprocess
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/';sys.path.insert(0,D+'donnees');M=json.load(open(D+'donnees/meubles_pose.json'));S=pickle.load(open(D+'donnees/meubles_tous.pkl','rb'));V={}
for k,a in enumerate(sys.argv[2:]):
    if '@' in a: n,c=a.split('@');V.setdefault(n,[]).append((k,c+',72'))
    else:
        n,p,i=a.split('/');L=[r for r in S[n]['p'] if r[0]==p];_,cx,cy,w,d,g,z=L[int(i)%len(L)];ca,sa=math.cos(math.radians(g)),math.sin(math.radians(g));q=lambda x,y,h:'%.2f,%.2f,%.2f'%(cx+x*ca-y*sa,cy+x*sa+y*ca,z+h)
        V.setdefault(n,[]).append((k,q(-w/2+.45,-d/2+.45,1.65)+'>'+q(w/2-1.1,d/2-1.2,.75)+',78'))
from PIL import Image
im={}
for n,L in V.items():
    m=['entrepot_sf_%s:entrepot_sf_%s:near:0,0,0,0'%(n,n)]+['sf_meubles:sf_m_%s:near:%.3f,%.3f,%.3f,%.1f'%(o,x,y,z,t) for o,x,y,z,t,e in M['entrepot_sf_'+n]]
    if n=='urgences': m+=['sf_meubles:sf_ambulance:near:%s'%c for c in('-1.4,-10.4,0,90','1.4,-10.4,0,90')]
    r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_v.jpg',';'.join(m),';'.join(c for _,c in L),'960','620','-0.55,-0.7,0.5'],env=dict(os.environ,DOS=D+'pret,'+D+'../vertige/pret'),capture_output=True,text=True);print(n,len(m),'modeles',[l[:150] for l in(r.stdout+r.stderr).split('\n') if 'triangles' not in l and l][:4])
    for j,(k,_) in enumerate(L):
        if os.path.exists(D+'essai/_v_%d.jpg'%j): im[k]=Image.open(D+'essai/_v_%d.jpg'%j).copy();os.remove(D+'essai/_v_%d.jpg'%j)
N=len(sys.argv)-2;c=2 if N>1 else 1;P=Image.new('RGB',(960*c,620*-(-N//c)))
for k,i in im.items(): P.paste(i,(k%c*960,k//c*620))
P.save(sys.argv[1],quality=86)
