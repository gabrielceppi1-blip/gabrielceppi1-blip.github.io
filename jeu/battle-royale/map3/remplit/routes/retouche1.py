f='pose_routes.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r("(h+1.35)/max(","(h+1.9)/max(")
r("w['h']+1.3)): return True","w['h']+1.9)): return True")
r("pt(kk,pas,w['h']+1.2)","pt(kk,pas,w['h']+1.9)")
r("pt(kk,c,w['h']+1.1)","pt(kk,c,w['h']+1.9)")
r("pt(kk,-cote,w['h']+1.2)","pt(kk,-cote,w['h']+1.9)")
r("L=s.bord(w,c,w['h']+1.5);o=[]","L=s.bord(w,c,w['h']+1.9);o=[]")
r("w['h']+1.0-vm+","w['h']+1.6-vm+")
# loin : les objets enleves (z=-500) ne comptent pas
r("for q in s.X.C['inst'].get(n,[])[:400])","for q in s.X.C['inst'].get(n,[])[:400] if q[2]>-100)")
# lampadaires : 18 m au moins entre deux, anciens compris
r("        if math.hypot(x-JX,y-JY)>JR-8: return None\n","        if math.hypot(x-JX,y-JY)>JR-8: return None\n        if n in LAMPES and any(math.hypot(a-x,b-y)<18 for a,b in s.lamp): return None\n")
r("if n in('mo_reverbere','mo_globes','mo_potence'): s.lampes+=1","if n in LAMPES: s.lampes+=1;s.lamp.append((x,y))")
r("s.sig=defaultdict(list)\n","s.sig=defaultdict(list);s.lamp=[(q[0],q[1]) for k,l in X.C['inst'].items() if k in LAMPES+('cm_lampe','gm_lampe','ht_lampe','ml_lampe','pr_lampe','gf_lampe','vt_lampadaire','dt_lampadaire') for q in l if q[2]>-100];s.blo=Counter()\n")
r("rad=math.radians;ang","LAMPES=('mo_reverbere','mo_globes','mo_potence')\nrad=math.radians;ang")
# qui touche un chemin de bot, par sorte
r("s.coupes+=bool((s.G[j,i]&LIEN).any());","cp=bool((s.G[j,i]&LIEN).any());s.coupes+=cp;s.blo[sorte]+=cp;")
r("'liens de bots touches',s.coupes","'liens de bots touches',s.coupes,dict(s.blo)")
# vitesse, bouches, poubelles : nombre voulu
r("if s.loin(sg,x,y,45) and s.met(","if len(s.quoi['mo_s_vitesse'])<18 and s.loin(sg,x,y,110) and s.met(")
r("if s.loin(f,x,y,40) and s.met(","if len(s.quoi[f])<26 and s.loin(f,x,y,40) and s.met(")
r("s.bu)>=10: break","s.bu)>=9: break")
open(f,'w').write(s)
