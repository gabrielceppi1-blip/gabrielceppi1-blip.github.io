import os,subprocess,sys;from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';S=D+'../'
N=['vd_ligne','vd_biplan','vd_ancien','vd_avion1','vd_avion2','vd_helico','vd_pompier','vd_bagages','vd_tracteur','vd_citerne','vd_portail','vd_grille','vd_manche'];M=[];V=[];W=dict(vd_ligne=26,vd_ancien=16,vd_citerne=22,vd_portail=13,vd_grille=8,vd_tracteur=6,vd_pompier=9)
for i,n in enumerate(N): x=i*60;M.append(f'vd_kit:{n}:near,in:{x},0,0,0');w=W.get(n,12);V.append(f'{x+w*.62},{-w*.62},{w*.30+1}>{x},0,1.4,52')
V+=['-1,16,4>-3,0,2.4,40','-3.3,0,2.9>8,.1,2.4,75']
e=dict(os.environ,DOS=','.join([D+'pret',S+'batir/pret',S+'batir/vue/img',S+'vertige/pret',S+'fort/pret',S+'vertige/essai/pret']));r=subprocess.run(['bash',S+'place.sh','node',S+'place_cm/essai/vue/photo.cjs',D+'essai/k.jpg',';'.join(M),';'.join(V),'800','500','-0.29,-0.80,0.52'],env=e,capture_output=True,text=True);print(r.stdout[-400:],r.stderr[:900])
o=Image.new('RGB',(2000,1560),(30,30,30))
for i in range(len(V)): o.paste(Image.open(D+f'essai/k_{i}.jpg').resize((400,250)),(i%5*400,i//5*250))
for i,n in enumerate(['ligne','biplan','ancien','avion1','avion2','helico','pompier','bagages','tracteur','citerne']): o.paste(Image.open(D+f'pret/vd_{n}_col.webp').convert('RGB').resize((400,400) if n=='ligne' else (390,390)),(i%5*400,760+i//5*400))
o.save(D+'essai/kit.jpg',quality=85)
