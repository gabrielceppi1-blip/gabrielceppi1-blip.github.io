import json,subprocess,os,time
U='c30a07d2f8bc4f0a843f1629c5ef78c4 a8f00773d9c84741bddfb390f43a69fb aebc9bae5a4d459494d1e5de76658d5a 4b765920f7c34676acda91c0bfd87abd e783d6d64f8c453ab534bdde715b210d fe9bd6617f924ac096cb37e2157c4d2a 6b2862c241754f5d81690e8664e41091 9e194868da754d55afc876127dc8f74b 3350f81025974c53808a2efd2b31d4fd 132a8ee2af3a40d39d270fbed3d3666c 6043c99592764c54b42f0af4a5d89f0c 0aabe78df5be407ea48e7ed70afd16a0 8e13a866ee184bed95bb5b59ddee62cd 92b360994a7f432091e3ad95b865c54c a3c221e5504d40a8ba019f8f1bf5ab0e 9b8ceb6bc94745b69b822cdeccb3a6d2 d488e4e4966340219fbd62d7ad022e5a 36b73510064943d2b7a08918339dfb99 d1473f5f384a411f979b99214de9f2a9 9fbc30ba31a546fe9370e6de2dcc0707 90e8651994e54ea2ab6afa442962595e f7125e65dd004381aa3e9882ef74e963 a7e1164cca004a65ab53ce0e8553586c e5b01c717dbd4244b861168eddd67375 7154a82dc7844075996c65aeb508bfd5'.split()
C=[]
for u in U:
    m=json.loads(subprocess.run(['curl','-s','-m','25','https://api.sketchfab.com/v3/models/'+u],capture_output=True).stdout);C.append(f"{m['name'].strip()} — {m['user']['displayName']} — https://sketchfab.com/3d-models/{u} — CC Attribution 4.0");p=f'sk/{u[:8]}.glb'
    if not os.path.exists(p):
        for t in range(3):
            d=json.loads(subprocess.run(['curl','-s','-m','40',f'https://api.sketchfab.com/v3/models/{u}/download'],capture_output=True).stdout or b'{}');g=d.get('glb') or d.get('gltf')
            if g: subprocess.run(['curl','-sL','-m','170',g['url'],'-o',p]);print(u[:8],m['name'][:30],'glb' in d,os.path.getsize(p)//1000,'ko',flush=True);break
            print(u[:8],str(d)[:120],flush=True);time.sleep(4)
open('credits_sk.txt','w').write('\n'.join(C)+'\n')
