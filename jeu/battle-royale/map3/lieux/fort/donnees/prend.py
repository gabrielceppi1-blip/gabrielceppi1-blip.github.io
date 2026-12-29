import json,os,subprocess
os.chdir('/tmp/claude-0/s/676820219990/scratchpad/equipes/fort/mat')
g=lambda *a:subprocess.run(['curl','-s','-m','90',*a],capture_output=True).stdout
for k,a in dict(fspierre='sandstone_blocks_05',fsvieux='medieval_blocks_05',fspave='cobblestone_floor_04',fstuile='clay_roof_tiles_02').items():
    J=json.loads(g('https://api.polyhaven.com/files/'+a));q={x.lower():x for x in J};d=next(q[x] for x in('diffuse','diff','col_1','col','col_01') if x in q)
    for s,v in dict(col=J[d],nor=J.get('nor_gl') or J.get('Nor_gl') or J.get('nor_dx'),arm=J.get('arm') or J.get('ARM'),disp=J.get('Displacement')).items():
        fn=f'{k}_{s}.jpg'
        if v and not os.path.exists(fn): g('-o',fn,(v['2k'].get('jpg') or v['2k'].get('png'))['url'])
        print(fn,bool(v) and os.path.getsize(fn))
