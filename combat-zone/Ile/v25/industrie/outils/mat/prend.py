import sys,os,json,subprocess,concurrent.futures as cf,zipfile
M=sys.argv[1]
PH='factory_wall worn_corrugated_iron concrete_wall_006 dirty_concrete garage_floor metal_plate concrete_floor_worn_001'.split()
CG='PaintedMetal012 CorrugatedSteel007A MetalPlates013 Fabric030 Concrete031'.split()
jobs=[]
for i in PH:
    d=f'{M}/dl/ph_{i}';os.makedirs(d,exist_ok=True)
    J=json.loads(subprocess.run(['curl','-s','-m','25','https://api.polyhaven.com/files/'+i],capture_output=True).stdout)
    for k,o in(('Diffuse','col'),('nor_gl','nor'),('arm','arm'),('Displacement','haut'),('AO','ao'),('Rough','rug')):
        if k in('AO','Rough') and 'arm' in J:continue
        if k not in J:print('manque',i,k,list(J)[:12]);continue
        jobs.append((J[k]['2k']['jpg' if 'jpg' in J[k]['2k'] else 'png']['url'],f'{d}/{o}'+('.jpg' if 'jpg' in J[k]['2k'] else '.png')))
for c in CG:
    d=f'{M}/dl/cg_{c}';os.makedirs(d,exist_ok=True);jobs.append((f'https://ambientcg.com/get?file={c}_2K-JPG.zip',d+'/a.zip'))
def g(j):
    if os.path.exists(j[1]) and os.path.getsize(j[1])>5000:return
    r=subprocess.run(['curl','-sL','--fail','-m','110','-o',j[1],j[0]])
    if r.returncode:print('RATE',j)
with cf.ThreadPoolExecutor(10) as e:list(e.map(g,jobs))
for c in CG:
    d=f'{M}/dl/cg_{c}'
    try:
        z=zipfile.ZipFile(d+'/a.zip')
        for n in z.namelist():
            if '/' in n or '..' in n or not n.endswith(('.jpg','.png')):continue
            open(d+'/'+n,'wb').write(z.read(n))
        print(c,[n for n in z.namelist()]);os.remove(d+'/a.zip')
    except Exception as e:print('RATE',c,e)
