"""conso.py : etapes et memoire de chaque equipe (lit seulement les compteurs, jamais le texte)"""
import json,glob,os,time
D='/tmp/claude-0/-home-user-gabrielceppi1-blip-github-io/da990838-a54a-54ca-9449-267c5b5602b5/tasks/'
def lire():
    o=[]
    for f in glob.glob(D+'a*.output'):
        if time.time()-os.path.getmtime(os.path.realpath(f))>1500: continue
        n=0;m=0;t='';vu=set()
        for l in open(f,encoding='utf8',errors='ignore'):
            try: d=json.loads(l)
            except Exception: continue
            g=d.get('message') or {}
            if not t and d.get('type')=='user': c=g.get('content');t=(c if isinstance(c,str) else str(c))[:0]
            if d.get('type')=='assistant':
                u=g.get('usage') or {};m=max(m,u.get('input_tokens',0)+u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0))
                for c in g.get('content') or []:
                    if isinstance(c,dict) and c.get('type')=='tool_use' and c.get('id') not in vu: vu.add(c.get('id'));n+=1
        o.append((os.path.basename(f)[:-7],n,m//1000))
    return o
if __name__=='__main__': print([(a[:6],'%d etapes'%n,'%dk'%m) for a,n,m in lire()])
