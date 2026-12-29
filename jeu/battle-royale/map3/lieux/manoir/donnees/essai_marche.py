import sys
sys.argv=['x',sys.argv[1]];src=open('verifie_ml.py').read().split('\ndef niv(')[0];exec(src)
def prof(n,x0,x1,y,zp,m=26,larg=(0,)):
    b=PB.BAT[n];zb=LB.ZB[n]
    print(n)
    for i in range(m+1):
        x=x0+(x1-x0)*i/m;o=[]
        for dy in larg:
            u,v=PB.tourne([(x,y+dy)],*[b[k] for k in 'uva'])[0];a,c=int((u-U0)/E),int((v-V0)/E);z=zb+zp(x);d=int((z-Z0)/E)
            o.append(''.join(('*' if vu[a,c,k] else 'x' if cor[a,c,k] else '#' if V[a,c,k] else '.') for k in range(d-2,d+9)))
        print('%6.2f z %.2f '%(x,zp(x)),'  '.join(o))
prof('ecuries',2.2,-4.2,3.35,lambda x:.15+3.75*min(1,max(0,(1.3-x)/4.6)),26,(-.3,0,.3))
prof('jardinier',.5,-4.9,2.3,lambda x:.2+3.*min(1,max(0,(-.37-x)/3.7)),22,(-.3,0,.3))
prof('orangerie',-4.6,-12.4,3.12,lambda x:.3+4.6*min(1,max(0,(-5.4-x)/6.)),30,(-.3,0,.3))
