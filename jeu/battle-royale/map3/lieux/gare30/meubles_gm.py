"""meubles_gm.py : les vrais meubles de la gare. Leurs places sont calculees par dedans_gm.py pendant la fabrication (donnees/meubles/<batiment>.json, repere du batiment) ; objets() les donne dans le repere du lieu."""
import json,math,os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
KITS={'ml_kit_meubles':'manoir','sf_meubles':'hopital','er_kit':'ecole','tv_kit':'transport'}
def kit(n): return 'ml_kit_meubles' if n.startswith('ml_mb') else 'sf_meubles' if n.startswith('sf_m') else 'er_kit' if n.startswith('er_') else 'tv_kit' if n in('gm_banc','tf_palette') else None
def gene(q): return q[0]=='gm_banc' and len(q)>4 and (abs(q[1])<9.1 and 1.3<q[2]<21 or abs(q[1])<37 and 1.3<q[2]<13)      # les vieux bancs semes dans le hall
def objets():
    import plan_gm as P
    o=[]
    for f in sorted(glob.glob(D+'donnees/meubles/*.json')):
        b=P.BAT.get(os.path.basename(f)[:-5])
        if not b: continue
        g=math.radians(b['a']);c,s=math.cos(g),math.sin(g)
        for n,x,y,z,a in json.load(open(f)): o.append([n,round(b['u']+x*c-y*s,3),round(b['v']+x*s+y*c,3),round(z+b['zf'],3),round((a+b['a'])%360,2)])
    return o
