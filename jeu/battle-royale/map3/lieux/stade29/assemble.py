from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade29/';s=Image.new('RGB',(1920,840+420+560),(255,255,255));s.paste(Image.open(D+'essai/v0.jpg').resize((1920,840)),(0,0))
[s.paste(Image.open(D+'essai/v%d.jpg'%i).resize((640,420)),(k*640,840)) for k,i in enumerate((1,2,3))];[s.paste(Image.open(D+'essai/v%d.jpg'%i).resize((480,315)),(k*480,1260)) for k,i in enumerate((4,5,6,8))];s=s.crop((0,0,1920,1575));s.save(D+'planche.jpg',quality=88)
