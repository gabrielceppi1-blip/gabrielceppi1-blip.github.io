"""cas.py <kind> : cases of the sheets"""
import json,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v26/poignees/';k=sys.argv[1]
N=['M4A1','AK-47','M2010','M9','Desert Eagle','Magnum 357','Vector','M870','M249','MP5','UMP45','L96A1','SCAR-L','AUG A3','M1014','MGL','FAMAS','HK416','G36C','FN FAL','M16A4','AK-12','MP9','Scorpion EVO','SVD','Ballista','VKS','PKM','M60','RPK-74M','Glock 19','M1911','CZ 75 Auto','KS7','SPAS-12','Saiga-12','Five-seveN','USP45','M14','VSS Vintorez','MG42','Thompson','AKS-74U']
if len(sys.argv)>2:N=sys.argv[2].split(',')
P={'M9','Desert Eagle','Magnum 357','Glock 19','M1911','CZ 75 Auto','Five-seveN','USP45'}
T=json.load(open(S+'log/montures.json'))['OUT'];L=[]
for n in N:
    m=T.get(n,{});d=m.get('d') or m.get('l') or {'x':.2};p=n in P;o=m.get('o') or {'x':0};x=(d['x']+o['x'])/2 if not p else .02
    if k=='droite':L.append(dict(n=n,set=dict(optique='opt_point' if p else 'opt_holo',dessous='poignee',laser='laser',museau='silencieux'),az=62,el=-14,m=[0,-.03 if not p else -.02,-x],w=.62 if not p else .34))
    if k=='gauche':L.append(dict(n=n,set=dict(optique='opt_mini' if p else 'opt_x4',dessous='poignee_angle',laser='laser',museau='compensateur'),az=-62,el=-14,m=[0,-.03 if not p else -.02,-x],w=.62 if not p else .34))
    if k=='bipied':L.append(dict(n=n,set=dict(optique='opt_x6',dessous='bipied',museau='frein'),az=62,el=-10,m=[0,-.05,-x-.03],w=.72))
json.dump(L,open(S+f'log/cas_{k}.json','w'));print(len(L))
