"""python3 v26/lien26.py : the link of V2.6, S/web/lien26, with the very program of V2.5 (v25/lien25.py; v25/lien25.charge.py while the part « charge » is not in lien25.py yet) and the paths of V2.6.
Same content as lien25 = the same file on the disk (hard links); what was packed for V2.5 is not packed again. lots26.json: the files of the new places, asked for only when one goes there."""
import os,sys,json,re
S='/tmp/claude-0/s/676820219990/scratchpad/';V=S+'v26/';SRC=V+'Final26';DATA=S+'plus26';JS=S+'ile/jeu26.min.js';OUT=S+'web/lien26';VIEUX=S+'web/lien25';
if os.environ.get('LANCE'):SRC,JS,OUT,VIEUX=V+'lancement/Code',V+'lancement/jeu.min.js',S+'web/lienlance',S+'web/lien26' # the workshop of « lancement »
P25=S+'plus25/'
charge='charge' in open(V+'rapport26.txt',encoding='utf8').read().split('parties : ')[1].split('|')[0].split()
t=open(S+'v25/lien25.py',encoding='utf8').read();js25='lien25.js'
if charge and 'charge_lots' not in t:t=open(S+'v25/lien25.charge.py',encoding='utf8').read();js25='lien25.charge.js'
if 'charge_lots' not in t:print('ATTENTION : pas de lots, tout est lu avant la première partie')
def met(a,b):
    global t
    if t.count(a)!=1:sys.exit(f'lien26 : « {a[:80]} » trouvé {t.count(a)} fois dans le lien de la V2.5')
    t=t.replace(a,b)
# the memory of V2.5 counts for the files that are the same on the disk
met("mem = json.load(open(MEM)) if os.path.exists(MEM) else {}; la = set(os.listdir(OUT + \"/f\"))","mem = memoire(F, clef, MEM); la = set(os.listdir(OUT + \"/f\"))")
met('def pose(d): h = hashlib.sha1(d).hexdigest()[:14]; p = f"{OUT}/f/{h}"; os.path.exists(p) or open(p, "wb").write(d); return h','def pose(d): h = hashlib.sha1(d).hexdigest()[:14]; p = f"{OUT}/f/{h}"; os.path.exists(p) or lie(h) or open(p, "wb").write(d); return h')
if 'charge_lots' in t:met('VAL, LIEUX = set(LOTS["vallee"]), set(LOTS["lieux"]);','N6 = json.load(open(S + "v26/lots26.json")); VAL, LIEUX = (set(LOTS["vallee"]) | set(N6["vallee"])) - set(N6["demande"]), set(LOTS["lieux"]) - set(N6["demande"]); LOTS["personne"] += N6["demande"];')
# --- V2.6 « lancement »: the menu alone first, bundles. The files one by one stay in OUT.f (never sent), OUT/f holds what is sent
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import paquets as PQ
t=t.replace('OUT + "/f"','OUT + ".f"').replace('{OUT}/f/','{OUT}.f/')
met('print(len(L), "fichiers ; PC :"','print(len(L), "fichiers ; avant le menu", w(lambda x: x[4] == 1 and x[0] != "film_tel.webm"), "Mo, sa 3D", w(lambda x: x[4] == 2), "; PC :"')
met('js = open(JS, "rb").read(); l = json.dumps(L,','L = PQ.ordre(L); P = PQ.paquets(L, OUT, PQ.groupe); PQ.publie(L, P, OUT); js = open(JS, "rb").read(); l = json.dumps({"f": L, "p": [q[:2] for q in P]},')
met('open(OUT + "/f/liste.json", "wb").write(l)','open(OUT + "/f/liste.json", "wb").write(l)')if 0 else None
t=t.replace('open(OUT + ".f/liste.json", "wb").write(l)','open(OUT + "/f/liste.json", "wb").write(l)')
met('tail.replace("</script>", "", 1))','tail.replace("</script>", "", 1)); PQ.entete(OUT, L, P, l, js)')
met('S + "v25/'+js25+'"','"'+os.path.dirname(os.path.abspath(__file__))+'/lien26.js"')
os.makedirs(OUT+'/f',exist_ok=True);os.makedirs(OUT+'.f',exist_ok=True)
# lien25.py writes these in place: another folder may hold the same file (hard link), it keeps the old one
for n in('index.html','jeu.js','f/liste.json'):
    if os.path.exists(f'{OUT}/{n}') and os.stat(f'{OUT}/{n}').st_nlink>1:os.remove(f'{OUT}/{n}')
# the first time: the files one by one were in OUT/f, nothing is packed again
if not os.listdir(OUT+'.f'):
    for h in os.listdir(OUT+'/f'):h=='liste.json' or os.link(f'{OUT}/f/{h}',f'{OUT}.f/{h}')
if os.environ.get('LANCE'):LANCE_DATA=V+'lancement/data/';met('F = fichiers();','F = fichiers(); F.update({n: "'+LANCE_DATA+'" + n for n in os.listdir("'+LANCE_DATA+'")});')
def lie(h):
    for d in(VIEUX+'.f',VIEUX+'/f'):
        try:os.link(f'{d}/{h}',f'{OUT}.f/{h}');return True
        except OSError:pass
    return os.path.exists(f'{OUT}.f/{h}')
def memoire(F,clef,MEM):
    m=json.load(open(MEM)) if os.path.exists(MEM) else {}
    try:v=json.load(open(VIEUX+'.json'))
    except Exception:v={}
    la=set(os.listdir(OUT+'.f'))
    for n,p in F.items():
        k=clef(p)
        if k in m and set(m[k][3::2])<=la:continue
        r=v.get(k);q=P25+n
        if not r and os.path.realpath(p).startswith(DATA+'/') and os.path.exists(q) and os.path.samefile(p,q):r=v.get(clef(q))
        if r and r[0]==n and all(lie(h) for h in r[3::2]):m[k]=r
    return m
sys.argv=['lien26',SRC,DATA,JS,OUT];g={'__name__':'__main__','__file__':S+'v25/lien25.py','lie':lie,'memoire':memoire};sys.modules['__main__'].__dict__.update(lie=lie,memoire=memoire)
# run as the main program itself: the packing processes (fork) find un() there
exec(compile(t,'lien25.py','exec'),sys.modules['__main__'].__dict__)
