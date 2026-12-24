exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/cartes_poids.py').read().split("for g in ['multi17'")[0])
esc={k:sum(T[n][0] for n in T if re.match(rf'plus_esc_{k}\.|esc_{k}_',n)) for k,v in j.items() if v['esc']}
t={}
for k,v in j.items():
    A=set(v['A'])|set(v['G']); 
    for h,w in j.items():
        if h!=k: A-=set(w['A'])|set(w['G'])
    A-=ens['montambre']; A={n for n in A if n in last and not re.search(r"['\"`]"+n+r"['\"`]",code)}
    t[k]=(v['t'],sum(zpoids(n) for n in A)/1e6,T.get(f'carte_{k}.webp',[0])[0]/1e6,esc.get(k,0)/1e6,sorted(A)[:6])
for k,(n,a,b,c,L) in t.items(): print(f'{n}: {a+b+c:.2f} Mo (formes {a:.2f}, vignette {b:.2f}, lieu {c:.2f})',' '.join(L))
g=[k for k,v in j.items() if not v['zom'] and not v['esc']]; print('17 vignettes',sum(T[f'carte_{k}.webp'][0] for k in g)/1e6)
