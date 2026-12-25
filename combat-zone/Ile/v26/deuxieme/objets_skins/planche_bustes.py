from PIL import Image
W='/tmp/claude-0/s/676820219990/scratchpad/v25/objets/skins/vues/';o=Image.new('RGB',(8*300,380),(58,62,66))
for i,n in enumerate(['braise','escarbille','vasenoire','rivemorte','vieuxgivre','meresorbe','sable','ombre']):
    im=Image.open(W+f'buste_{n}.png').convert('RGBA').resize((300,380),3);o.paste(im,(300*i,0),im)
o.resize((2000,317),3).save(W+'bustes.jpg',quality=90)
