import json,sys,urllib.request,urllib.parse,time
H={'User-Agent':'curl/8'}
for a in sys.argv[1:]:
    t=a.split(':');q,lo,hi=t[0],t[1],t[2]
    for lic in('"Creative Commons 0"','"Attribution"'):
        u='https://freesound.org/apiv2/search/text/?'+urllib.parse.urlencode({'query':q,'filter':f'license:{lic} duration:[{lo} TO {hi}]','fields':'id,name,username,license,duration,num_downloads','sort':'downloads_desc','page_size':int(t[3]) if len(t)>3 else 7})
        for k in range(2):
            try:
                for x in json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20))['results']:print(q[:16],x['id'],x['name'][:62],x['username'][:16],'0' if 'zero' in x['license'] else 'BY',round(x['duration'],1),x['num_downloads'],sep='|')
                break
            except Exception as e:
                time.sleep(8)
                if k==3:print('ERR',q,str(e)[:60])
        time.sleep(2.5)
