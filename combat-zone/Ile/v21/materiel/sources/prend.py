import json,sys,os,urllib.request,time
H={'User-Agent':'curl/8'};J='sources.json';d=json.load(open(J)) if os.path.exists(J) else {}
for i in sys.argv[1:]:
    time.sleep(0 if os.path.exists(f'dl/{i}.mp3') else 3)
    if i in d and os.path.exists(f'dl/{i}.mp3'):continue
    for k in range(4):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://freesound.org/apiv2/sounds/{i}/?fields=id,name,username,license,url,duration,previews',headers=H),timeout=30))
            p=r.pop('previews')['preview-hq-mp3'];open(f'dl/{i}.mp3','wb').write(urllib.request.urlopen(urllib.request.Request(p,headers=H),timeout=60).read());d[i]=r;print(i,r['name'],r['license'],round(r['duration'],1),flush=True);break
        except Exception as e:print(i,'ERR',str(e)[:60]);time.sleep(12)
json.dump(d,open(J,'w'),indent=1,ensure_ascii=False)
