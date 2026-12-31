import subprocess,os,json
from PIL import Image
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'details/';J=json.load(open(D+'pret/dt_kit.json'))['assets'];m=['planche:dt_solp:near:0,0,0,0','planche:dt_fond:near:0,7,0,0'];pl=lambda n,x,y,z=0,a=0:m.append('dt_kit:%s:near:%.2f,%.2f,%.2f,%.1f'%(n,x,y,z,a)) if n in J else print('manque',n)
x=-9.
for n,k in(('p',''),('b',''),('c',''),('w',''),('p','_g'),('b','_g'),('w','_h'),('b','_h')): pl('dt_pil_'+n,x-1.15,3.6);pl('dt_mur_'+n+k,x+.1,3.6);pl('dt_herbe',x+.1,3.6);x+=2.55
R=[n for n in J if not n.startswith(('dt_mur','dt_pil','dt_herbe','dt_lierre','dt_desc','dt_boitier','dt_bac','dt_feuilles','dt_marelle'))];x=-9.;y=.6
for n in R:
    w=J[n]['taille'];L=w[3]-w[0]
    if x+L>9: x=-8.;y-=2.3
    pl(n,x-w[0],y);x+=L+.45
m.append('planche:dt_perso:near:-9.6,-1.5,0,0');m.append('planche:dt_perso:near:7.5,1.7,0,0');[pl(n,x,6.99,z) for n,x,z in(('dt_descente',-5,0),('dt_boitier',-3.4,0),('dt_lierre',-.6,0),('dt_bac',2.,1.),('dt_clim',3.6,2.2),('dt_cadre',5,1.5))];pl('dt_feuilles',-7.5,-6);pl('dt_marelle',0,-5.4)
V='-4.6,-6.2,4.2>-4.6,1.2,0.4,62;4.6,-6.2,4.2>4.6,1.2,0.4,62;-1,1.2,1.9>-1,7,1.5,80'
r=subprocess.run(['node',Q+'batir/vue/photo.cjs',D+'essai/_p.jpg',';'.join(m),V,'1000','660','-0.55,-0.7,0.6'],env=dict(os.environ,DOS=','.join([D+'essai',D+'pret',D+'essai/pret',Q+'batir/vue/img'])),capture_output=True,text=True);print((r.stdout+r.stderr)[-300:])
I=[Image.open(D+'essai/_p_%d.jpg'%k) for k in range(3)];O=Image.new('RGB',(1000,1980));[O.paste(i,(0,660*k)) for k,i in enumerate(I)];O.save(D+'planche.jpg',quality=88)
