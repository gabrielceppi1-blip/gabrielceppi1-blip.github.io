"""distrib6.py : facade du distributeur modelisee et rendue de face (Blender) -> images/f6_distrib_{col,nor,arm}.webp. A gauche 640x960 la facade (1,2 x 1,8 m) ; a droite le flanc BRUMAL et la grille du dos. Marques inventees du jeu."""
import bpy,math,os;os.makedirs(os.path.dirname(os.path.realpath(__file__))+"/img",exist_ok=True);import numpy as np;from PIL import Image,ImageDraw,ImageFont;from mathutils import Vector
I_=os.path.dirname(os.path.realpath(__file__))+'/';T=I_+'img/';FO='/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf';f=lambda k,t:ImageFont.truetype(FO%k,t);r=np.random.default_rng(3)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;MT={}
def mat(n,c=(1,1,1),ro=.5,me=0,im=None,em=0):
    if n in MT: return MT[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me
    if em: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if im: i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(im);t.links.new(i.outputs[0],b.inputs['Base Color'])
    MT[n]=m;return m
def boite(x0,x1,z0,z1,y0,y1,m,bi=.006):      # y0 devant (vers la camera), y1 derriere
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(scale=True,location=False);o.data.materials.append(m)
    if bi: b=o.modifiers.new('b','BEVEL');b.width=bi;b.segments=3
    return o
def tour(P,m,x,y,z,n=36):      # piece tournee : profil (rayon, hauteur) ; l'image fait le tour, son milieu regarde la camera
    h=P[-1][1];V=[];F=[];U=[]
    for q,(R,w) in enumerate(P):
        for i in range(n+1): a=2*math.pi*(i/n);V.append((R*-math.sin(a),R*math.cos(a),w));U.append((i/n,w/h))
    for q in range(len(P)-1):
        for i in range(n): a=q*(n+1)+i;F.append((a+1,a,a+n+1,a+n+2))
    me=bpy.data.meshes.new('t');me.from_pydata(V,[],F);l=me.uv_layers.new();[setattr(l.data[k],'uv',U[v]) for k,v in enumerate(v for f_ in F for v in f_)];me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));return me
def etiq(n,fond,bandes,nom,sous,enc,haut=None,bas=None):      # etiquette 512x384 : fond, bandes de couleur, nom en grand au milieu
    A=Image.new('RGB',(512,384),fond);D=ImageDraw.Draw(A)
    for a,b,c in bandes: D.rectangle((0,a,512,b),fill=c)
    D.ellipse((178,120,334,276),outline=enc,width=5);k=f('BoldItalic',50);w=D.textlength(nom,font=k);k=f('BoldItalic',int(min(50,50*170/w)));D.rectangle((160,172,352,228),fill=bandes[-1][2] if bandes else fond);D.text((256,200),nom,font=k,fill=enc,anchor='mm');D.text((256,250),sous,font=f('Bold',21),fill=enc,anchor='mm')
    if haut: D.rectangle((0,0,512,haut[0]),fill=haut[1])
    if bas: D.rectangle((0,384-bas[0],512,384),fill=bas[1])
    A.save(T+n+'.png');return T+n+'.png'
AL=(196,200,204);CAN=[(.027,0),(.033,.008),(.033,.106),(.026,.117),(.026,.12)];BOU=[(.031,0),(.035,.008),(.035,.075),(.032,.09),(.035,.105),(.035,.135),(.028,.16),(.0145,.183),(.0145,.19),(.0165,.191),(.0165,.21)]
W_=(248,248,244);can=lambda n,*a:(CAN,mat(n,ro=.28,me=.45,im=etiq(n,*a,haut=(26,AL),bas=(16,AL))));bou=lambda n,cap,*a:(BOU,mat(n,ro=.22,im=etiq(n,*a,haut=(36,cap))))
P=[can('c0',(20,92,170),[(40,70,W_),(165,235,(20,92,170))],'BRUMAL','COLA',W_),can('c1',(186,24,32),[(60,86,W_),(165,235,(186,24,32))],'BRUMAL','CHERRY',W_),can('c2',(26,28,32),[(300,330,(150,220,30)),(165,235,(26,28,32))],'VELTORN','ENERGY',(150,220,30)),can('c3',(240,132,20),[(290,330,W_),(165,235,(240,132,20))],'BRUMAL','ORANGE',W_),can('c4',(36,132,66),[(56,84,(246,210,40)),(165,235,(36,132,66))],'BRUMAL','LEMON',W_),can('c5',(92,58,36),[(290,340,(226,200,160)),(165,235,(92,58,36))],'KOLMARN','COFFEE',(240,222,190)),
   bou('b0',(30,110,200),(176,214,234),[(120,300,(24,96,186)),(165,235,(24,96,186))],'OSTREVAL','WATER',W_),bou('b1',(226,60,40),(196,112,36),[(120,300,W_),(165,235,W_)],'BRUMAL','PEACH TEA',(196,60,30)),bou('b2',(40,140,70),(206,226,140),[(120,300,(34,120,64)),(165,235,(34,120,64))],'BRUMAL','LIME',W_),bou('b3',(20,20,24),(60,30,22),[(120,300,(186,24,32)),(165,235,(186,24,32))],'BRUMAL','COLA',W_)]
jaune=mat('jaune',(.79,.47,.09),.42);blanc=mat('blanc',(.80,.81,.80),.4);gr=mat('gris',(.36,.38,.40),.45,.3);noir=mat('noir',(.02,.021,.024),.5);acier=mat('acier',(.56,.57,.58),.3,.9);bleu=mat('bleu',(.02,.13,.42),.4)
wx0,wx1,wz0,wz1=-.53,.30,.47,1.69
boite(-.6,.6,1.69,1.8,0,.3,jaune);boite(-.6,wx0,wz0,wz1,0,.3,jaune);boite(wx1,.6,wz0,wz1,0,.3,jaune);boite(-.6,.6,0,wz0,0,.3,jaune)
for a in((wx0-.012,wx1+.012,wz1-.022,wz1+.012),(wx0-.012,wx1+.012,wz0-.012,wz0+.02),(wx0-.012,wx0+.018,wz0+.02,wz1-.022),(wx1-.018,wx1+.012,wz0+.02,wz1-.022)): boite(*a,-.012,.05,blanc)
boite(wx0,wx1,wz0,wz1,.30,.32,blanc,0);RG=6;pas=(wz1-wz0-.03)/RG
for q in range(RG):
    z=wz0+.03+q*pas;boite(wx0,wx1,z-.012,z,.03,.3,gr,.002);boite(wx0,wx1,z-.026,z+.004,.018,.034,blanc,.003);n=9;ty=[6,7,8,9,6,8,9,7,6] if q in(0,3) else r.permutation([0,1,2,3,4,5,0,2,1])
    me={}
    for i in range(n):
        p,m=P[ty[i]] if q in(0,3) else P[int(ty[i])];k=int(ty[i]);me.setdefault(k,tour(p,m,0,0,0));x=wx0+.045+i*(wx1-wx0-.09)/(n-1)
        for y in(.075,.155,.235): o=bpy.data.objects.new('p',me[k]);o.location=(x,y,z);o.rotation_euler[2]=float(r.normal(0,.10));o.scale=(1.08,1.08,1.08) if q not in(0,3) else (1,1,.86);s.collection.objects.link(o)
boite(wx0+.03,wx1-.03,wz1-.035,wz1-.024,.05,.075,mat('led',(.95,.98,1),em=9),.002)
boite(.32,.555,.47,1.69,-.012,.05,blanc,.01);boite(.335,.541,.788,1.457,-.0165,.0,mat('module',(.52,.54,.55),.4),.003);boite(.345,.53,1.47,1.58,-.018,.02,noir,.006);boite(.352,.523,1.482,1.568,-.0195,.0,mat('ecran',(.01,.03,.03),.12),.002)
for i in range(4):
    for j in range(3): boite(.352+j*.061,.352+j*.061+.049,1.40-i*.056,1.40-i*.056+.044,-.024,.0,mat('t%d'%(i==3),(.62,.64,.66) if i<3 else (.10,.34,.16),.4),.006)
boite(.35,.525,1.03,1.16,-.022,.0,noir,.008);boite(.365,.51,1.05,1.075,-.034,.0,acier,.004);boite(.35,.43,.87,.99,-.02,.0,acier,.006);boite(.383,.395,.90,.96,-.021,-.015,noir,0);boite(.45,.525,.87,.99,-.02,.0,acier,.006);boite(.463,.512,.895,.915,-.021,-.015,noir,0)
boite(.35,.525,.59,.765,-.02,.0,mat('tpe',(.05,.055,.065),.35),.01);boite(.368,.507,.665,.75,-.0215,.0,mat('ec2',(.12,.24,.36),.15),.003);boite(.375,.50,.49,.565,-.016,.0,noir,.012);boite(.387,.488,.498,.55,-.011,.0,gr,.006)
boite(-.43,.17,.10,.37,-.012,.02,gr,.012);boite(-.405,.145,.125,.345,-.0135,.0,noir,.004);boite(-.395,.135,.135,.33,-.018,.0,mat('volet',(.10,.105,.115),.35),.012)
DX=.042      # la vraie forme porte un boitier en relief : x 0,377 a 0,583, z 0,888 a 1,557 ; le dessin s'y cale
for o_ in bpy.data.objects:
    if o_.location.x>.33 and o_.location.z>.48 and o_.dimensions.x<.25: o_.location.x+=DX
for i in range(8): boite(.25,.53,.115+i*.032,.115+i*.032+.017,-.010,.0,noir,.003);boite(.25,.53,.115+i*.032+.014,.115+i*.032+.022,-.014,.0,jaune,.002)
for x in(-.565,.575):
    for z in(.04,1.76)+((.9,) if x<0 else ()): bpy.ops.mesh.primitive_uv_sphere_add(radius=.010,location=(x,0,z));bpy.context.object.scale[1]=.5;bpy.context.object.data.materials.append(acier)
def feu(l,t,e,c=(1,1,1),vers=(0,0,.9)): d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=t;d.color=c;o=bpy.data.objects.new('a',d);o.location=l;o.rotation_euler=(Vector(vers)-Vector(l)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
feu((-1.2,-2.2,2.9),1.6,75,(1,.97,.92));feu((1.6,-2.6,1.2),2.2,28,(.92,.96,1))
for q in range(RG): feu((-.13,.045,wz0+.03+(q+1)*pas-.035),.25,.42,vers=(-.13,.2,wz0+.03+q*pas))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.8;co=bpy.data.objects.new('c',c);co.location=(0,-3,.9);co.rotation_euler=(math.pi/2,0,0);s.collection.objects.link(co);s.camera=co
s.render.engine='CYCLES';s.cycles.samples=int(os.environ.get('E','40'));s.cycles.max_bounces=4;s.cycles.use_denoising=True;s.view_settings.view_transform='Standard';s.render.threads_mode='FIXED';s.render.threads=6;s.render.resolution_x,s.render.resolution_y=1280,1920
def rend(n): s.render.filepath=T+n;bpy.ops.render.render(write_still=True);return Image.open(T+n).convert('RGB')
R=rend('fac.png')
m=bpy.data.materials.new('N');m.use_nodes=True;t=m.node_tree;t.nodes.clear();g=t.nodes.new('ShaderNodeNewGeometry');v=t.nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY_ADD';v.inputs[1].default_value=(.5,-.5,.5);v.inputs[2].default_value=(.5,.5,.5);e=t.nodes.new('ShaderNodeEmission');u=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(g.outputs['Normal'],v.inputs[0]);t.links.new(v.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],u.inputs[0]);bpy.context.view_layer.material_override=m;s.view_settings.view_transform='Raw';s.cycles.samples=16;s.cycles.max_bounces=0;s.cycles.use_denoising=False
Nn=np.asarray(rend('nrm.png').resize((640,960),Image.BOX)).astype('f4');Nn=Nn[...,[0,2,1]]      # repere du jeu : x a droite, z vers le haut, l'avant sort de l'image
px=lambda x,z:((x+(DX if x>.33 and .48<z<1.7 else 0)+.6)/1.2*1280,(1.8-z)/1.8*1920);D=ImageDraw.Draw(R);tx=lambda x,z,t_,k,c_:D.text(px(x,z),t_,font=k,fill=c_,anchor='mm')
tx(-.13,1.746,'BRUMAL',f('BoldItalic',86),(20,78,160));tx(.44,1.746,'24 H',f('Bold',58),(186,30,30));tx(.44,1.64,'ICE COLD',f('BoldItalic',36),(20,78,160));tx(.4375,1.525,'1.50',f('Bold',62),(120,240,190))
for i in range(4):
    for j in range(3): tx(.3765+j*.061,1.422-i*.056,['1','2','3','4','5','6','7','8','9','C','0','OK'][i*3+j],f('Bold',34 if i*3+j<11 else 26),(20,22,26) if i<3 else W_)
tx(.4375,1.13,'BANK NOTES',f('Bold',19),W_);tx(.4375,1.10,'5  10  20',f('Bold',20),(150,220,170));tx(.39,1.003,'COINS',f('Bold',17),(40,44,50));tx(.4875,1.003,'RETURN',f('Bold',17),(40,44,50));tx(.4375,.7075,'TAP CARD',f('Bold',24),W_);tx(.4375,.625,'VELTORN PAY',f('BoldItalic',20),(220,224,228));tx(-.13,.235,'PUSH',f('Bold',64),(200,204,208));tx(-.13,.42,'ICE COLD DRINKS',f('BoldItalic',52),(20,78,160))
for q in range(RG):
    for i in range(9): x=wx0+.045+i*(wx1-wx0-.09)/8;z=wz0+.03+q*pas-.011;a=px(x-.026,z+.0105);b=px(x+.026,z-.0105);D.rectangle((*a,*b),fill=(250,232,70));tx(x,z,'%d%d %s'%(q+1,i+1,['2.00','1.50'][q not in(0,3)]),f('Bold',14),(20,20,22))
A=Image.new('RGB',(1024,1024),(214,160,62));A.paste(R.resize((640,960),Image.LANCZOS),(0,0));D=ImageDraw.Draw(A)
F=Image.new('RGB',(768,1280),(20,84,168));d=ImageDraw.Draw(F)      # flanc : montagne de glace, nom en grand
for y in range(1280): k=y/1280;d.line((0,y,768,y),fill=(int(24+150*k),int(96+118*k),int(180+58*k)))
d.polygon([(-40,1010),(150,640),(250,760),(400,470),(560,740),(640,650),(820,980),(820,1280),(-40,1280)],fill=(236,244,250));d.polygon([(400,470),(560,740),(640,650),(820,980),(820,1280),(520,1280),(470,960),(430,820),(455,690)],fill=(150,192,224));d.polygon([(150,640),(250,760),(300,900),(230,1010),(190,860)],fill=(176,210,234));d.rectangle((0,1130,768,1280),fill=(20,78,160))
k=Image.new('L',(1180,260),0);ImageDraw.Draw(k).text((590,130),'BRUMAL',font=f('BoldItalic',250),fill=255,anchor='mm');k=k.resize((700,int(260*700/1180)));F.paste(Image.new('RGB',k.size,(255,255,255)),(34,150),k);d.text((384,345),'ICE COLD DRINKS',font=f('BoldItalic',62),fill=(250,214,50),anchor='mm');d.text((384,1205),'OPEN 24 H',font=f('Bold',84),fill=(255,255,255),anchor='mm')
for x,y in r.integers(0,(768,900),(70,2)): R_=int(r.integers(2,6));d.ellipse((x-R_,y-R_,x+R_,y+R_),fill=(240,248,255))
A.paste(F.resize((384,640),Image.LANCZOS),(640,0));D.rectangle((640,640,1023,1023),fill=(150,152,152))      # dos : grille, plaque
for y in range(652,960,14): D.rectangle((652,y,1011,y+8),fill=(26,27,29));D.line((652,y+9,1011,y+9),fill=(206,208,208))
for x in(770,892): D.rectangle((x,646,x+6,966),fill=(150,152,152))
D.rectangle((660,972,1003,1016),fill=(206,208,206));D.text((670,977),'VELTORN VENDING  230V 50Hz  620W',font=f('Bold',17),fill=(30,32,34));D.text((670,997),'R134a  0.28 kg   No 8817-V',font=f('Bold',15),fill=(30,32,34))
D.rectangle((0,960,639,1023),fill=(214,160,62))
a=np.asarray(A).astype('f4');g=r.standard_normal((1024,1024));from scipy.ndimage import gaussian_filter as G;sa=np.clip(G(g,18)*36-.6,0,1)*.10;a=a*(1-sa[...,None])+np.array([96,84,66])*sa[...,None]+(g*1.4)[...,None]
Nv=np.full((1024,1024,3),(128,128,255),'f4');v=Nn.copy();X_=lambda x:int((x+.6)/1.2*640);Z_=lambda z:int((1.8-z)/1.8*960);v[Z_(1.665):Z_(.492),X_(-.51):X_(wx1-.02)]=(128,128,255);Nv[:960,:640]=v
ru=np.full((1024,1024),.45,'f4');me=np.zeros((1024,1024),'f4');ru[Z_(1.665):Z_(.492),X_(-.51):X_(wx1-.02)]=.10;ru[Z_(1.568):Z_(1.482),X_(.394):X_(.565)]=.12;ru[640:,640:]=.55;ru+=G(g,3).astype('f4')*.25
for n,z,q in(('col',a,86),('nor',Nv,84),('arm',np.stack([ru*0+255,ru*255,me*255],-1),72)): Image.fromarray(np.clip(z,0,255).astype('u1')).save(I_+'images/f6_distrib_%s.webp'%n,quality=q,method=6);print(n,os.path.getsize(I_+'images/f6_distrib_%s.webp'%n)//1024,'Ko')
