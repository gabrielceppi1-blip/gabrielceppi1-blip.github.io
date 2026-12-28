exec(open('oeil_tf.py').read().split("r=np.random.default_rng(1)")[0]);R=[]
for nom,ci in(('quai',[(u,-13.4,5.8) for u in np.arange(-10,42,2.)]),('rampe',[(-15,v,6.) for v in np.arange(-40,-14,2.)])):
    B=[]
    for q in json.load(open(D+'donnees/bots_tf.json'))['points']:
        if q[2]>5 or q[0]<-15 or q[1]>-14: continue
        o=Vector((q[0],q[1],q[2]+1.62))
        for c in ci:
            v=Vector(c)-o;l=v.length
            if not 5<l<15: continue
            s=0
            for a in np.linspace(-.5,.5,11):
                for e in(-.12,0,.1):
                    w=Vector((v.x*math.cos(a)-v.y*math.sin(a),v.x*math.sin(a)+v.y*math.cos(a),v.z+e*l)).normalized();p,n,i,d=bv.ray_cast(o,w,60.);s+=(p is not None and M[i][0]=='entrepot_tf_sol_c' and M[i][1]=='ind_tf_beton')*1. + (d is not None and d<2)*-1.
            B.append((s,q,c))
    s,q,c=max(B,key=lambda t:t[0]);R.append('%.2f,%.2f,%.2f>%.2f,%.2f,%.2f,75'%(q[0],q[1],q[2]+1.62,*c))
print(' '.join(R))
