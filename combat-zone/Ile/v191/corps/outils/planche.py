from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/vues/'; f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
a,b,c=(Image.open(D+x) for x in('s1.jpg','s2.jpg','s3.jpg')); B=Image.open(D+'bustes1.jpg'); W=1920; hb=int(B.height*W/B.width); S=Image.new('RGB',(W,64+700+540+540+hb+34),(16,19,22)); d=ImageDraw.Draw(S); d.text((24,16),"LE SOLDAT : un seul homme, un vrai squelette, toutes les tenues",font=f(28),fill=(236,226,196)); y=64
for im,t,h in((a,('Garrigue','Hermine','Ombre','Sanglier'),700),(b,('Cagoule, jumelles relevées','Un vrai visage','Vieux loup','La montre au poignet'),540),(c,('En joue','Les doigts sur la poignée','Le poignet droit','Accroupi'),540)):
    im=im.crop((0,20,1920,20+h)); S.paste(im,(0,y))
    for i,x in enumerate(t): w=d.textlength(x,font=f(18)); d.rectangle((i*480,y+h-32,i*480+w+20,y+h),fill=(16,19,22)); d.text((i*480+10,y+h-28),x,font=f(18),fill=(236,226,196))
    y+=h
for i in(1,2,3): d.line((i*480,64,i*480,y),fill=(16,19,22),width=3)
S.paste(B.resize((W,hb),Image.LANCZOS),(0,y+34)); d.text((10,y+7),"Les 21 tenues des menus et de la boutique",font=f(18),fill=(236,226,196)); S.save(D+'bases.jpg',quality=90); print(S.size)
