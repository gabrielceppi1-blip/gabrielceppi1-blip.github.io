# all the sounds asked for in one single question to the site, then the files themselves (slowly)
import json,sys,os,urllib.request,urllib.parse,time
H={'User-Agent':'curl/8'};J='sources.json';d=json.load(open(J));L=[i for i in sys.argv[1:] if not(i in d and os.path.exists(f'dl/{i}.mp3'))]
time.sleep(float(os.environ.get('ATTENDS','0')))
for k in range(5):
    try:
        u='https://freesound.org/apiv2/search/text/?'+urllib.parse.urlencode({'query':'','filter':'id:('+' OR '.join(L)+')','fields':'id,name,username,license,url,duration,previews','page_size':len(L)});R=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40))['results'];break
    except Exception as e:print('attend',str(e)[:60],flush=True);time.sleep(75)
for r in R:
    i=str(r['id']);p=r.pop('previews')['preview-hq-mp3']
    for k in range(3):
        try:open(f'dl/{i}.mp3','wb').write(urllib.request.urlopen(urllib.request.Request(p,headers=H),timeout=60).read());d[i]=r;print(i,r['name'],r['license'],round(r['duration'],1),flush=True);break
        except Exception as e:print(i,'ERR',str(e)[:60],flush=True);time.sleep(5)
json.dump(d,open(J,'w'),indent=1,ensure_ascii=False);print('FINI',[i for i in L if i not in d])
