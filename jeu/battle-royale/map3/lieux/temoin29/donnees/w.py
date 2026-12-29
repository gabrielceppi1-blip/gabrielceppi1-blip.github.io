"""w.py "nom|u,v|u2,v2,dz[|z local]" ... : vues en repere local (altitudes locales de plan31) -> chaine VUES"""
import sys,json,math
l=next(l for l in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if l['nom']=='TÔLE-FROIDE');c,s=math.cos(math.radians(l['tour'])),math.sin(math.radians(l['tour']));DZ=l['z']-7.2
W=lambda u,v:(l['x']+u*c-v*s,l['y']+u*s+v*c)
if __name__=='__main__':
    o=[]
    for a in sys.argv[1:]:
        n,p,q,*z=a.split('|');x,y=W(*map(float,p.split(',')));b=list(map(float,q.split(',')));X,Y=W(b[0],b[1]);o.append('%s|11|clair|%.2f,%.2f|%.2f,%.2f,%.2f%s'%(n,x,y,X,Y,b[2] if len(b)>2 else 1.5,('|%.2f'%(float(z[0])+DZ)) if z else ''))
    print(';'.join(o))
