"""vues32.py : photos aux endroits coupes de la V3.2 (entre deux lieux voisins) : du ciel et de la route."""
import json
src=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vues31.py').read().split("ciel('geantes_ciel'")[0];exec(src)
Q={q['nom']:np.array(q['contour']) for q in P['quartiers']+P['petits']};W=[np.array(w['P'])*[1,-1] for w in json.load(open(F+'pret/m2_reseau.json'))['W'] if not w['rail']];WP=np.concatenate(W);WT=np.concatenate([np.gradient(w,axis=0) for w in W])
def joint(a,b):
    A,B_=Q[a],Q[b];d=((A[:,None]-B_[None])**2).sum(-1);i,j=np.unravel_index(d.argmin(),d.shape);return (A[i]+B_[j])/2,math.sqrt(d.min()),math.degrees(math.atan2(*(B_[j]-A[i])[::-1]))
def coupe(nom,a,b,sol_):
    m,g,az=joint(a,b);print(nom,m.round(),'ecart',round(g),'m',file=sys.stderr)
    if not sol_: ciel(nom,m[0],m[1],95,48,az+90,2);return
    k=np.hypot(*(WP-m).T);c=np.flatnonzero((k>18)&(k<120));t=WT[c]/np.hypot(*WT[c].T)[:,None];v=(m-WP[c])/k[c][:,None];s=np.abs((t*v).sum(1));i=c[s.argmax()];p=WP[i];q=p+(m-p)*2.2;libre(nom,p[0],p[1],h(*p)+1.75,q[0],q[1],h(*q)+3)
coupe('c1_mortelune_beton','MORTE-LUNE','BÉTON-FRAIS',0);coupe('c2_centmarches_vertige','CENT-MARCHES','VERTIGE',0);coupe('c3_braise_vent','BRAISE-NOIRE','VENT-DEBOUT',0);coupe('c4_port_marche','PORT-ROUILLE','BONNE-AFFAIRE',0);coupe('c5_gare_tole','GARE-MINUIT','TÔLE-FROIDE',0);coupe('c6_haute_bois','HAUTE-TENSION','BOIS-DEBOUT',0)
coupe('r1_mortelune_beton','MORTE-LUNE','BÉTON-FRAIS',1);coupe('r2_sang_phare','SANG-FROID','PLEIN-PHARE',1);coupe('r3_braise_vent','BRAISE-NOIRE','VENT-DEBOUT',1);coupe('r4_haute_bois','HAUTE-TENSION','BOIS-DEBOUT',1);coupe('r5_rang_fete','DERNIER-RANG','GRAND-FRISSON',1);coupe('r6_franc_phare','COUP-FRANC','PLEIN-PHARE',1)
O.append('ile_ciel|11|clair|165,-760|165,70,0|430')
open('jeu/sortie/v32.vues','w').write(';'.join(O))
