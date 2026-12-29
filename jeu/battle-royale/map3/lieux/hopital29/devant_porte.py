"""devant_porte.py : controle ; liste les meubles gardes a moins de 1,3 m d une porte de dehors ou d un battant (29 dec. : aucun). A relancer si choisit.py change"""
import sys,json,math,pickle
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pylib')
import plan_sf as PB,numpy as np
PO=PB.portes();M=json.load(open('meubles_pose.json'));T=json.load(open('../mod/meubles.json'));O=[];print('portes',len(PO),PO[0]);J=json.load(open('larg.json'));print({k[13:]:str(v)[:70] for k,v in list(J.items())[:3]})
for e,L in M.items():
    b=PB.BAT[e[13:]] if e[13:] in PB.BAT else None
    j=json.load(open('../pret/'+e+'.json'));BA=[(q['x'],q['y'],q['z']) for q in j['assets'][e].get('battants',[])]
    for o,x,y,z,a,k in L:
        t=T[o];r=max(t[3],t[4])*k;lo=[]
        if b and z<1.: lo+=[math.dist(PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0],(q[0],q[1])) for q in PO]
        lo+=[math.dist((x,y),q[:2]) for q in BA if abs(q[2]-z)<.6]
        if lo and min(lo)<.75+min(r,.7) and o!='clim': O.append([e[13:],o,x,y,z]);print(e[13:],o,x,y,z,round(min(lo),2))
