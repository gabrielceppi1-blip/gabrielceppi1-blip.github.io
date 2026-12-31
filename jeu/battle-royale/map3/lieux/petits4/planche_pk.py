from PIL import Image
import os,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits4/';n=sys.argv[1] if len(sys.argv)>1 else 'v3';w,h=900,534;o=Image.new('RGB',(2*w+8,4*(h+8)-8),(255,255,255))
for c,(q,L) in enumerate((('cs',(0,1,2,3)),('tg',(0,1,3,4)))): [o.paste(Image.open(D+'essai/%s_%s_%d.jpg'%(n,q,i)).resize((w,h),Image.LANCZOS),(c*(w+8),k*(h+8))) for k,i in enumerate(L)]
o.save(D+'planche.jpg',quality=88)
