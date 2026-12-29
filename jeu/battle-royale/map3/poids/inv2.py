import pickle,collections,re
R=pickle.load(open('inv.pkl','rb'));G=collections.defaultdict(lambda:[0,0,0])
def suf(n):
    m=re.search(r'_(nor|n|arm|rm|r|a|orm|col|c|e|ao|rugo|relief)(_tel)?\.webp$',n);return m[1] if m else '-'
for n,z,s,w,h,p in R: g=G[(suf(n),s)];g[0]+=z/1e6;g[1]+=1;g[2]+=w*h/1e6
for k,v in sorted(G.items(),key=lambda x:-x[1][0])[:16]: print(k,round(v[0],1),v[1],'octets/pixel',round(v[0]/v[2],2))
F=collections.defaultdict(lambda:[0,0,0])
for n,z,s,w,h,p in R: g=F[(n.split('_')[0].rstrip('0123456789'),suf(n),s,max(w,h))];g[0]+=z/1e6;g[1]+=1;g[2]+=w*h/1e6
for k,v in sorted(F.items(),key=lambda x:-x[1][0])[:42]: print(*k,round(v[0],1),v[1],'o/px',round(v[0]/v[2],2),end=' | ')
print();print(sorted([(z//1000,n,s,w) for n,z,s,w,h,p in R],reverse=True)[:30])
