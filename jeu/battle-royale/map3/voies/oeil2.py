import json,numpy as np
g=np.load('rail_gare.npy');print('gare',len(g),g[:6].round(1).tolist(),g[-5:].round(1).tolist())
w=[w for w in json.load(open('neuf.json')) if w['nom']=='RAIL'][0];p=np.array(w['pts']);print(p[-22:].round(1).tolist())
