import pose_foret as F;from pose_foret import *
X=Map(D+'/essai/pret',D+'/essai/data');lieu=np.load(S+'remplit/routes/lieu.npz')['L']
for nm,Z in(('F',ZF),('B',ZB)):
    o=zone(X,Z,lieu);ok=(o['voie']>3.2)&(o['dur']>4)&(o['eau']>2)&(o['pente']<.8)&(o['lieu']>2)&(o['cercle']>-14);jeu=o['cercle']>2;b2=o['bot']>1.7
    print(nm,'ok',(ok&jeu).sum(),'hors bots',(ok&jeu&b2).sum(),'hors cercle',(ok&~jeu).sum());T=arbres_la(X,Z);dT=np.full(ok.shape,99.)
    yy,xx=np.mgrid[:ok.shape[0],:ok.shape[1]];dT=cKDTree(T).query(np.stack([xx+Z[0],Z[3]-yy],-1).reshape(-1,2))[0].reshape(ok.shape)
    d=edt(ok&jeu);q=np.minimum(d,np.minimum(o['bot']+4,dT+3));q[o['pente']>.22]=0;q[d<11]=0;out=[]
    for i in range(22):
        k=np.unravel_index(q.argmax(),q.shape);r=q[k]
        if r<8: break
        x,y=int(Z[0]+k[1]),int(Z[3]-k[0]);out.append((x,y,round(float(r),1),'d%.0f bot%.0f arbre%.0f h%.0f'%(d[k],o['bot'][k],dT[k],o['H'][k])));q[np.hypot(xx-k[1],yy-k[0])<25]=0
    for a in out: print(*a)
    s=8
    for i in range(0,ok.shape[0]-s,s): print('%4d '%(Z[3]-i)+''.join('=' if (o['voie'][i:i+s,j:j+s]<=0).any() else 'L' if (o['lieu'][i:i+s,j:j+s]<2).mean()>.5 else '#' if (o['dur'][i:i+s,j:j+s]<4).mean()>.5 else '-' if not jeu[i,j] else 'b' if (ok&b2)[i:i+s,j:j+s].mean()<.4 else '%d'%min(9,(o['H'][i,j]-28)//5) for j in range(0,ok.shape[1]-s,s)))
