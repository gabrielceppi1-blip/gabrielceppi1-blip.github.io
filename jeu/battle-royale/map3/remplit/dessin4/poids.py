"""poids.py : octets et morceaux que le jeu prendra (sommets, triangles) avant et apres, modeles poses seulement ; controle que tout morceau tient dans son .bin"""
import json,os
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def tot(R):
    q=json.load(open(R+'m2_paquets.json'));I=json.load(open(E+'final/etat/data/m2_placements.json'))['inst'];K={};n=t=o=m=bad=0
    for a in I:
        if a not in q or not os.path.exists(R+q[a][0]+'.json'): continue
        f=q[a][0]
        if f not in K: K[f]=(json.load(open(R+f+'.json')),os.path.getsize(R+f+'.bin'))
        j,z=K[f]
        for c,L in j['assets'].get(a,{'parts':{}})['parts'].items():
            for k in L:
                l=8*(k.get('l') is not None)+4*(k.get('k') is not None)+4*(k.get('c') is not None)+20;x=4 if k['w'] else 2;n+=k['n'];t+=k['i']//3;o+=k['n']*l+k['i']*x;m+=1;bad+=max(k['x']+k['i']*x,k['p']+k['n']*8,(k.get('u') or 0)+k['n']*8)>z or k['m'] not in j['mats'] and '_t' in k['m'][-3:]
    return dict(sommets=n,triangles=t,Mo=round(o/1e6,1),morceaux=m,mauvais=bad)
print(tot(E+'final/etat/pret/'));print(tot(E+'remplit/dessin4/essai/pret/'))
