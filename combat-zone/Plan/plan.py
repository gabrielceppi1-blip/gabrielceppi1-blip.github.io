"""Clean plan of the map drawn by the player. 1 px = 0.3 m (450 m wide)."""
import json,math,random,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
src,out,data=sys.argv[1:4]
A=np.asarray(Image.open(src).convert('RGB').resize((1500,1500))).astype(int)
def rects(rgb,tol,low):
    m=(abs(A-np.array(rgb)).sum(2)<tol);seen=np.zeros_like(m);r=[]
    for y,x in zip(*np.nonzero(m)):
        if seen[y,x]:continue
        st=[(y,x)];seen[y,x]=1;b=[x,y,x,y]
        while st:
            j,i=st.pop();b=[min(b[0],i),min(b[1],j),max(b[2],i),max(b[3],j)]
            for u,v in((j+1,i),(j-1,i),(j,i+1),(j,i-1)):
                if 0<=u<1500 and 0<=v<1500 and m[u,v] and not seen[u,v]:seen[u,v]=1;st.append((u,v))
        if (b[2]-b[0]+1)*(b[3]-b[1]+1)>=low:r.append([int(v) for v in b])
    return r
B=[b for b in rects((181,69,47),60,150) if b[2]-b[0]>7 and b[3]-b[1]>7]
B=[b for b in B if not(290<b[0]<340 and 495<b[1]<560)]+[[282,503,324,561]]
B=[[768,968,793,1005] if b[0]==716 else b for b in B]
coast=[(690,78),(650,63),(587,65),(543,88),(520,120),(498,146),(416,146),(364,154),(302,176),(266,201),(248,228),(241,265),(245,325),(222,410),(201,467),(183,512),(154,597),(110,690),(89,752),(85,783),(133,822),(207,870),(245,924),(254,960),(263,1017),(263,1042),(247,1093),(205,1176),(197,1247),(205,1273),(230,1297),(288,1326),(397,1361),(482,1370),(538,1397),(620,1420),(730,1452),(830,1481),(942,1492),(976,1457),(1035,1417),(1070,1388),(1085,1356),(1084,1322),(1054,1262),(1038,1220),(1038,1165),(1048,1152),(1076,1149),(1112,1157),(1175,1186),(1226,1202),(1251,1202),(1309,1155),(1345,1103),(1366,1020),(1366,957),(1352,858),(1323,780),(1283,735),(1230,675),(1210,616),(1222,590),(1280,537),(1322,460),(1322,407),(1304,347),(1257,293),(1192,270),(1100,266),(1050,267),(985,255),(890,214),(790,168),(752,137),(715,92)]
river=[[(440,-10),(470,30),(505,75),(556,112),(592,178),(618,235)],[(605,262),(560,300),(500,345),(430,420),(370,495),(345,540)],[(620,240),(700,275),(780,325)],[(618,250),(619,330),(624,390),(600,440),(594,500)],[(565,800),(594,850),(645,912),(716,975),(792,1035),(842,1100),(860,1180),(842,1290),(828,1380),(810,1475),(808,1510)],[(842,1290),(905,1335),(960,1360),(1045,1408),(1095,1445),(1150,1490)]]
width=[30,44,50,32,28,28]
lake=[(575,495),(590,508),(583,620),(574,700),(567,790),(566,824),(550,815),(528,775),(511,730),(505,640),(514,585),(538,540)]
road=[[(490,105),(526,175),(562,240),(592,305),(598,385),(605,480),(612,540),(610,640),(597,740),(592,810),(580,890),(562,960),(545,1060),(540,1080),(490,1112),(430,1155),(410,1195),(385,1260),(360,1330),(335,1367)],[(985,268),(910,313),(780,370),(700,415),(650,430),(600,460),(535,510),(490,590),(480,630),(489,735)],[(222,540),(290,580),(420,685),(520,800),(580,890),(640,985),(718,1062),(768,1118),(782,1155),(780,1240)],[(580,890),(625,880),(670,835),(715,803),(810,763),(905,727),(960,713),(1035,709),(1080,730),(1110,745),(1222,755),(1262,769),(1330,769),(1510,747)]]
path=[[(800,342),(830,357)],[(450,450),(512,488)],[(490,495),(420,570),(340,683),(305,648)],[(435,538),(365,585),(340,638)],[(330,727),(355,790),(407,815)],[(515,507),(610,470),(690,440),(770,420),(800,426)],[(610,490),(645,508),(673,539)],[(718,540),(733,578),(760,613)],[(728,632),(770,652),(795,655)],[(932,470),(985,530),(999,556)],[(985,587),(1030,635),(1038,660)],[(1043,703),(1075,790),(1082,840),(1072,889)],[(1038,853),(1150,885),(1240,930),(1280,958)],[(1297,825),(1293,895),(1270,1015),(1240,1110),(1210,1188)],[(980,765),(1022,842)],[(780,790),(800,875),(819,853)],[(620,898),(730,892)],[(391,1016),(465,1016),(491,1001)],[(515,1204),(570,1218),(616,1239)],[(882,1259),(960,1263)],[(293,1075),(288,1090)],[(905,690),(952,720)],[(884,735),(884,765)],[(350,387),(373,399)]]
tree=[[(418,358),(456,326)],[(500,385),(535,397)],[(677,375),(777,432)],[(748,462),(772,464)],[(545,465),(561,458)],[(625,443),(632,458)],[(638,527),(638,556)],[(641,638),(647,685)],[(657,776),(659,805)],[(893,530),(944,576)],[(868,573),(870,596)],[(1028,685),(1048,790)],[(880,768),(886,820)],[(957,828),(998,864)],[(350,902),(361,924)],[(774,1003),(797,987)],[(953,986),(995,1040)],[(914,1077),(912,1096)],[(495,1103),(506,1119)],[(645,1130),(651,1127)],[(511,1236),(543,1192)],[(714,1251),(718,1251)],[(888,1178),(874,1238)],[(1077,1249),(1073,1275)],[(562,1339),(598,1342)],[(938,1398),(946,1398)]]
wall=[[(362,688),(362,714)],[(732,690),(732,745)],[(778,634),(778,679)],[(818,572),(890,572)],[(963,637),(963,660)],[(841,788),(841,870)],[(790,852),(814,852)],[(822,1067),(822,1105)]]
ship=dict(at=[1146,1345],turn=90,long=215,wide=46)
json.dump(dict(metres_par_pixel=.3,cote=coast,lac=lake,riviere=[dict(l=w,p=p) for w,p in zip(width,river)],route=road,chemin=path,arbres=tree,mur=wall,batiments=B,bateau=ship),open(data,'w'),separators=(',',':'))
K=2;N=1500*K;rnd=np.random.default_rng(3);R=random.Random(4)
def smooth(p,closed=False):
    q=[];n=len(p)
    for i in range(n if closed else n-1):
        a,b,c,d=[p[k%n] if closed else p[min(max(k,0),n-1)] for k in(i-1,i,i+1,i+2)]
        for t in np.linspace(0,1,10,endpoint=False):q.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return q+([] if closed else [p[-1]])
S=lambda p:[(x*K,y*K) for x,y in p]
def mask(f):
    m=Image.new('L',(N,N));f(ImageDraw.Draw(m));return m
def line(d,p,w):
    p=S(smooth(p));d.line(p,fill=255,width=int(w*K),joint='curve')
    for x,y in p:r=w*K/2;d.ellipse([x-r,y-r,x+r,y+r],fill=255)
def cloud(n):
    a=0
    for o in range(5):a=a+np.asarray(Image.fromarray(rnd.random((n<<o,n<<o),np.float32)).resize((N,N),Image.BICUBIC))/(1<<o)
    return a/1.94
land=mask(lambda d:d.polygon(S(smooth(coast,True)),fill=255));beach=land.filter(ImageFilter.GaussianBlur(22*K))
def wf(d):
    d.polygon(S(smooth(lake,True)),fill=255)
    for p,w in zip(river,width):line(d,p,w)
water=mask(wf);f=lambda m:np.asarray(m,np.float32)[...,None]/255
n1,n2=cloud(5)[...,None],cloud(40)[...,None];L=f(land)
sea=np.array([46,84,104])*(.9+.2*n1)+np.array([40,45,38])*f(beach)*1.2
grass=np.array([104,112,72])*(.62+.5*n1+.28*n2);dry=np.array([150,136,98])*(.75+.4*n2);k=np.clip((n1-.52)*5,0,1)*.6;grass=grass*(1-k)+dry*k
b=np.clip((.86-f(beach))*3.5,0,1);g=grass*(1-b)+np.array([196,180,140])*(.85+.25*n2)*b;im=sea*(1-L)+g*L
bank=f(water.filter(ImageFilter.GaussianBlur(5*K)));im=im*(1-.45*np.clip(bank*1.6,0,1)*L);w=f(water);im=im*(1-w)+(np.array([52,94,108])*(.9+.2*n1))*w
pm=mask(lambda d:[line(d,p,8) for p in path]).filter(ImageFilter.GaussianBlur(2));im=im*(1-.85*f(pm))+np.array([164,136,96])*(.8+.3*n2)*.85*f(pm)
def rf(w):return mask(lambda d:[line(d,p,w) for p in road])
e,r=f(rf(27)),f(rf(22));over=(w>.5)|(L<.5)
im=im*(1-e)+np.where(over,np.array([205,200,188]),np.array([128,120,104]))*e;im=im*(1-r)+np.where(over,np.array([112,112,112]),np.array([78,78,78]))*(.9+.2*n2)*r
I=Image.fromarray(np.clip(im,0,255).astype(np.uint8));D=ImageDraw.Draw(I)
for p in road:
    q=S(smooth(p));
    for i in range(0,len(q)-3,6):D.line(q[i:i+3],fill=(205,200,185),width=3)
sh=Image.new('L',(N,N));sd=ImageDraw.Draw(sh)
for x0,y0,x1,y1 in B:sd.rectangle([x0*K+14,y0*K+14,x1*K+16,y1*K+16],fill=130)
trees=[]
for p in tree:
    a,c=p[0],p[-1];n=max(5,int(math.dist(a,c)/3.2))
    for _ in range(n):t=R.random();trees.append((a[0]+(c[0]-a[0])*t+R.gauss(0,7),a[1]+(c[1]-a[1])*t+R.gauss(0,7),R.uniform(6,11)))
for x,y,s in trees:sd.ellipse([(x-s+5)*K,(y-s+5)*K,(x+s+5)*K,(y+s+5)*K],fill=130)
t=math.radians(ship['turn']);C,Z=math.cos(t),math.sin(t);cx,cy=ship['at'];l,wd=ship['long']/2,ship['wide']/2
T=lambda q:[((cx+u*C-v*Z)*K,(cy+u*Z+v*C)*K) for u,v in q]
hull=[(-l,-wd*.8),(-l,wd*.8),(-l*.9,wd),(l*.55,wd),(l*.85,wd*.5),(l,0),(l*.85,-wd*.5),(l*.55,-wd),(-l*.9,-wd)]
sd.polygon([(x+16,y+16) for x,y in T(hull)],fill=130)
I=Image.composite(Image.new('RGB',(N,N),(12,14,14)),I,sh.filter(ImageFilter.GaussianBlur(5)));D=ImageDraw.Draw(I)
for a,c in wall:D.line(S([a,c]),fill=(200,196,186),width=9)
for i,(x0,y0,x1,y1) in enumerate(B):
    big=(x1-x0)*(y1-y0)>9000;c=(120,126,122) if big else [(140,82,62),(150,142,126),(112,104,96),(128,74,58)][i%4]
    D.rectangle([x0*K,y0*K,x1*K,y1*K],fill=c,outline=(40,36,32),width=4)
    if big:
        for x in range(x0+8,x1,8):D.line([x*K,y0*K+4,x*K,y1*K-4],fill=(104,110,106),width=2)
    else:
        q=(x0+x1)/2,(y0+y1)/2;D.line(S([(x0,q[1]),(x1,q[1])] if x1-x0>y1-y0 else [(q[0],y0),(q[0],y1)]),fill=(60,52,46),width=3)
D.polygon(T(hull),fill=(98,52,44),outline=(30,24,22));D.polygon(T([(u*.95,v*.86) for u,v in hull]),fill=(118,112,104))
for i in range(5):
    for j in range(3):u=-l*.42+i*23;v=-wd*.72+j*11.5;D.polygon(T([(u,v),(u+20,v),(u+20,v+9.5),(u,v+9.5)]),fill=[(150,72,50),(62,92,110),(90,104,70),(160,140,90)][R.randrange(4)],outline=(30,30,30))
D.polygon(T([(-l*.88,-wd*.7),(-l*.55,-wd*.7),(-l*.55,wd*.7),(-l*.88,wd*.7)]),fill=(222,220,212),outline=(40,40,40))
for x,y,s in sorted(trees,key=lambda a:a[1]):
    g=R.uniform(.8,1.2);D.ellipse(S([(x-s,y-s),(x+s,y+s)])[0]+S([(x-s,y-s),(x+s,y+s)])[1],fill=(int(56*g),int(74*g),int(40*g)));D.ellipse([(x-s*.7)*K,(y-s*.75)*K,(x+s*.3)*K,(y+s*.25)*K],fill=(int(76*g),int(96*g),int(52*g)))
def font(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s*K)
for n,x,y in((1,1160,660),(2,905,600),(3,540,650),(4,420,640),(5,1190,1262),(6,300,1230),(7,868,340),(8,735,1170),(9,600,215),(10,1420,712),(11,600,905)):
    D.ellipse([(x-19)*K,(y-19)*K,(x+19)*K,(y+19)*K],fill=(246,240,226),outline=(20,20,20),width=5);D.text((x*K,y*K),str(n),font=font(21),fill=(20,20,20),anchor='mm')
D.rectangle([28*K,1440*K,(28+167)*K,1448*K],fill=(246,240,226));D.text((28*K,1430*K),'50 mètres',font=font(18),fill=(246,240,226),anchor='ls')
I.resize((1500,1500),Image.LANCZOS).save(out,quality=92);print(len(B),B)
