"""images.py : the folder of pictures of the workshop: everything of V2.5, plus the WHOLE pictures (not the 96-point ones) of what the two maps show. Hard links, nothing is written in place."""
import json,glob,os,re,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v26/deux_maps/';F=D+'atelier/f/';B=S+'v15/donnees/beau/';P=S+'v15/donnees/petit/'
al={};As={}
for d in(B,S+'plus25/'):
    for f in glob.glob(d+'*.json'):
        try:j=json.load(open(f))
        except Exception:continue
        if isinstance(j,dict):
            for k,v in(j.get('mats') or {}).items():
                if isinstance(v,dict):al.setdefault(k,v)
            for k,a in(j.get('assets') or {}).items():As[k]=a
js=open(D+'neuf/deux_pose.js',encoding='utf8').read()+open(D+'sauve/neuf/deux_pose.js',encoding='utf8').read();data=open(D+'neuf/deux_data.js',encoding='utf8').read()
M=set(re.findall(r"\w+:\['([A-Z][^']*)',\[",js));ob=set(re.findall(r'"o":\s*"([^"]*)"',data));ob={x.split()[0] for o in ob for x in o.split(';') if x.strip()}|set(re.findall(r'\["([a-z][a-z_0-9]+)",-?[\d.]+,-?[\d.]+,-?[\d.]+,-?[\d.]+,[\d.]+,[\d.]+,[\d.]+\]',data.split('"modeles":')[-1]+data.split('"modeles":')[1] if '"modeles":' in data else ''))
for o in ob:
    for L in(As.get(o,{}).get('parts') or {}).values():
        for p in L:M.add(p['m'])
want={v for m in M for c in('couleur','relief','rugosite_metal') if(v:=al.get(m,{}).get(c))}|{f for f in os.listdir(B) if f.startswith(('ciel_kloof','ciel_belfast'))}
# the pictures of what the two maps never show (weapons of the menu, houses of the big maps…) are given small: the page must fit in the memory that is left; what is seen is whole
from PIL import Image
R=D+'atelier/reduit/';os.makedirs(R,exist_ok=True)
for o in(os.environ.get('CAT') or '').split(','):
    for L in(As.get(o,{}).get('parts') or {}).values():
        for q in L:
            for c in('couleur','relief','rugosite_metal'):
                v=al.get(q['m'],{}).get(c)
                if v:want.add(v)
garde=re.compile(r'^(ciel_|nat_|n_|esct_lierre|horizon|carte_|lum_)');shutil.rmtree(F[:-1],ignore_errors=True);os.makedirs(F);petits=0
for f in os.listdir(S+'plus25'):
    a=S+'plus25/'+f
    if f.endswith('.webp') and f not in want and not garde.match(f) and os.path.getsize(a)>24000:
        M_=512 if f.startswith('p_') else 256
        if not os.path.exists(R+f):
            i=Image.open(a)
            if max(i.size)>M_:i=i.convert('RGBA' if 'A' in i.getbands() else 'RGB');i.thumbnail((M_,M_));i.save(R+f,quality=80,method=2)
            else:shutil.copy(a,R+f)
        os.link(R+f,F+f);petits+=1
    else:os.link(a,F+f)
print('images rendues petites (jamais vues sur ces maps) :',petits)
n=0;t=0
for f in want:
    if not os.path.exists(F+f) and os.path.exists(B+f):os.link(B+f,F+f);n+=1;t+=os.path.getsize(B+f)
print(len(M),'matières,',n,'images entières,',t//1000000,'Mo ; objets',sorted(ob)[:40]);print('sans image',[m for m in M if m not in al])
