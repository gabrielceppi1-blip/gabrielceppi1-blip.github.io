"""w.py "nom|u,v|u2,v2,dz[|z]" ... : vues en repere local -> chaine VUES"""
import sys,plan_vt as PB
o=[]
for a in sys.argv[1:]:
    n,p,q,*z=a.split('|');x,y=PB.W(*map(float,p.split(',')));b=list(map(float,q.split(',')));X,Y=PB.W(b[0],b[1]);o.append('%s|11|clair|%.2f,%.2f|%.2f,%.2f,%.2f%s'%(n,x,y,X,Y,b[2] if len(b)>2 else 1.5,('|'+z[0]) if z else ''))
print(';'.join(o))
