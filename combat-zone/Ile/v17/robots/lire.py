import json,sys
for l in open(sys.argv[1]):
    l=l.strip()
    if l.startswith('###'): print(l[:130])
    elif l.startswith('{'):
        try: d=json.loads(l)
        except Exception as x: print('  ILLISIBLE',l[-200:]);continue
        print('   ',{k:d.get(k) for k in('m','carte','jeu','vrai','ms par image','fini','resultat','manche','elimines','morts','achats','film') if d.get(k) is not None},'mem',d.get('memoire'))
        for k,v in (d.get('notes') or {}).items(): print('      !!',k,json.dumps(v,ensure_ascii=False)[:420])
    elif l and l!='ERREURS 0': print('   >>',l[:400])
