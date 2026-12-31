from PIL import Image
import os
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/';w,h=640,380;o=Image.new('RGB',(3*w+12,4*(h+6)-6),(255,255,255));n=0
for c,q in enumerate(('ci','an','tr')):
    L=[f for f in(D+'essai/v3_%s_%d.jpg'%(q,i) for i in range(20)) if os.path.exists(f)];n+=len(L);[o.paste(Image.open(f).resize((w,h),Image.LANCZOS),(c*(w+6),i*(h+6))) for i,f in enumerate(L[:4])]
o.save(D+'planche.jpg',quality=90);print(n,'vues')
