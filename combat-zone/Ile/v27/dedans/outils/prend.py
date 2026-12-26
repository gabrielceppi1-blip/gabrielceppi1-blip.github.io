import json,sys,urllib.request,os,subprocess
D='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/telecharge/'
def get(u,f):
    if not os.path.exists(f): subprocess.run(['curl','-sf','-m','300',u,'-o',f],check=True)
    print(os.path.basename(f),os.path.getsize(f)//1000,'ko')
def j(a):
    o=subprocess.run(['curl','-sf','-m','30','https://api.polyhaven.com/files/'+a],capture_output=True,check=True).stdout; return json.loads(o)
if __name__=='__main__':
    for a in sys.argv[1:]:
        d=j(a); os.makedirs(D+a+'/textures',exist_ok=True); g=d['gltf']['1k']['gltf']; get(g['url'],D+a+'/m.gltf')
        for f,v in g['include'].items():
            assert '..' not in f; get(v['url'],D+a+'/'+f)
        for k in d:
            if k.endswith(('twigs_alpha','twig_alpha','twigs_diff','twig_diff')): q=d[k]['2k']; e='png' if 'png' in q else 'jpg'; get(q[e]['url'],D+a+'/'+k+'_2k.'+e)
