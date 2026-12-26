import json,sys,glob
tot=[]
for f in sys.argv[1:]:
    if f=='-c':continue
    m0=''
    for l in open(f,encoding='utf8',errors='replace'):
        l=l.rstrip('\n')
        if l.startswith('=='):m0=l
        if l.startswith('{'):
            try:d=json.loads(l)
            except Exception as e:print('?? illisible',l[:200]);continue
            tot.append(d)
            if 'ECHEC' in d:print(d);continue
            print(f"## {f.split('/')[-1]} {d['m']} {d['seed']} {d['jeu']} en {d['vrai']} {d['ms']}ms t={d['G'][0]} tués={d['G'][1]} place={d['G'][2]} fini={d['fini']} mortsJ={d['mortsJ']} mines={d.get('mines')} film={d.get('film')} mem={d['mem']}")
            print('  ',d['vivants'],'| gaz',d['gazS'],d['causes'])
            if '-c' in sys.argv:
                print('     quand',d.get('quand'));print('     acq',d.get('acq'))
                for m in d['morts']:print('     mort',m)
                for x in d['immobiles'][:6]:print('     immo',x)
                for x in d['rond']:print('     rond',x)
                print('     ',d['evts'][:500]);print('     fin',d['film_'].get('ecran','')[:140])
            for c in d['console']:print('   CONSOLE',c)
            for k,v in d['notes'].items():
                if 'pas de chemin' in k and '-c' not in sys.argv:continue
                print('   note',k,v['n'],v['t'],v['ou'],str(v.get('o'))[:260])
        elif 'ERREURS' in l and l!='ERREURS 0' or 'RATE' in l or 'TROP LONG' in l:print(m0,l[:900])
