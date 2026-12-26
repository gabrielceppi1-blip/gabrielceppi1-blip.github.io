from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/';T=S+'v27/dedans/telecharge/'
o=Image.new('RGB',(1600,1200),(120,140,170))
def pose(im,al,x,y):
    im=im.convert('RGBA')
    if al: im.putalpha(al.convert('L').resize(im.size))
    im=im.resize((800,600)) if 0 else im; im.thumbnail((800,600)); o.paste(im,(x,y),im)
pose(Image.open(T+'fir_sapling_medium/twigs_diff_2k.png'),Image.open(T+'fir_sapling_medium/twigs_alpha_2k.png'),0,0)
pose(Image.open(T+'pine_sapling_small/twig_diff_2k.png'),Image.open(T+'pine_sapling_small/twig_alpha_2k.png'),800,0)
a=Image.open(S+'plus18n/sapin_n1_feuilles.webp');print(a.size,a.mode);pose(a,None,0,600)
a=Image.open(S+'plus18n/sapin_n1_loin.webp');print(a.size);pose(a,None,800,600)
for n in('n_ecorce_sapin','sapin_n2_loin','sapin_n3_loin'): print(n,Image.open(S+'plus18n/%s.webp'%n).size)
o.save(S+'v27/dedans/essai/m1.jpg')
