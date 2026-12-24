"""remplace.json (same form as S/v22/maisons/remplace.json), ajouts.json"""
import json,math,os
S="/tmp/claude-0/s/676820219990/scratchpad/";I=S+"v25/industrie/";P=json.load(open(S+"plus21/placements_2.json"));T=dict(
entrepot=[1,2,1,2,3],depot=[1,2,2],quai=[1,2],jetee=0,grue_quai=0,conteneur_a="conteneur_ind_a",conteneur_b="conteneur_ind_b",conteneur_c="conteneur_ind_c",conteneur_ouvert=0,prefa=[1,2,2,2,1,1],prefa_double=[1,2,3,3,2],
hangar=[1],caserne=[1],baraque=[1,2,3,1,3,2],bunker=[1,2,1,1,2,2,1,2,2],guet=0,mirador=0,poste_radar=0,heliport=0,tente=[1,2,1,2,2,1,1],gabions=0,sacs_sable=0,herissons=0,
usine=0,hall_acier=0,silo=[1,2,3,4],cheminee=0,citerne=[1,2,3],tuyaux_haut=0,halle_peage=0,halle_scierie=0,controle=0,barrage=0,grue_basse=0,grue_haute=0,concasseur=0,cargo=0,chalutier=[1,2,1])
OUV=set("entrepot depot conteneur_ouvert prefa prefa_double hangar caserne baraque bunker poste_radar tente usine hall_acier halle_peage halle_scierie controle cargo".split());O=[]
def lieu(x,y): return min(P["noms"],key=lambda n:math.hypot(n[1]-x,n[2]-y))[0]
for k,v in T.items():
    for i,q in enumerate(P["inst"][k]):
        n=v if isinstance(v,str) else f"{k}_ind" if v==0 else f"{k}_ind_{v[i%len(v)]}";O.append(dict(vieux=k,i=i,neuf=n,dx=0,dz=0,tour=0,x=q[0],y=q[1],lieu=lieu(q[0],q[1]),ouvert=int(k in OUV),pres=0))
N=sorted({o["neuf"] for o in O});M=[n for n in N if not os.path.exists(I+f"sortie/{n}.json")];json.dump(O,open(I+"remplace.json","w"),ensure_ascii=False);A=json.load(open(I+"ajouts.json"))
A=[a for a in A if not a["neuf"].startswith("cour_")]+json.load(open(I+"cours.json"));json.dump(A,open(I+"ajouts.json","w"),ensure_ascii=False,indent=0);print(len(O),"places,",len(N),"pieces, not built yet:",M,"; added",len(A))
