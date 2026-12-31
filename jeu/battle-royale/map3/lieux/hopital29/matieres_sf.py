"""matieres_sf.py : matieres et panneaux de l'hopital. Images sf_*.webp ; briques et beton : photos CC0 du temoin recolorees, le reste dessine."""
import re,sys,math,json
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
_t=open(S+'temoin/donnees/matieres31.py',encoding='utf8').read().split('# --- the yard')[0]
exec(_t.replace("O=D+'pret/'","O='%shopital29/pret/'"%S))
O=S+'hopital29/pret/'
def petit(a,t): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((t,t),Image.LANCZOS),'f4')/255
t=768;yy,xx=np.mgrid[0:t,0:t]/t
def sv(n,a,q=76): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(O+n+'.webp',quality=q,method=5)
# panneaux emailles : 2 x 2 panneaux, joints fins, coulures pales, grain
j=lambda k,l:np.clip(1.4-np.abs((xx*k+.5)%1-.5)/l/k,0,1),lambda k,l:np.clip(1.4-np.abs((yy*k+.5)%1-.5)/l/k,0,1)
jo=np.maximum(j[0](2,.0022),j[1](2,.0022));st=np.asarray(Image.fromarray((np.random.default_rng(5).random((6,t))*255).astype('u1')).resize((t,t),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)),'f4')/255
gr=np.random.default_rng(6).random((t,t));q0=np.asarray(Image.fromarray((gr*255).astype("u1")).filter(ImageFilter.GaussianBlur(.8)),"f4")/255;B1,B2=bruit(t,4,501),bruit(t,24,502)
for n,c in dict(blanc=(244,244,238),menthe=(158,205,184),ciel=(156,196,216),creme=(238,224,196),corail=(232,150,122),jaune=(240,200,110)).items():
    c=np.array(c,'f4')/255;p=((xx*2).astype(int)+(yy*2).astype(int)*2);v=np.array([1.,.975,.985,1.012])[p];a=c*(v*(.945+.11*B1)*(.975+.05*B2)*(.96+.08*q0)*(1-.025*np.clip(st*2.2-1,0,1))*(1-.45*jo))[...,None];sv('sf_'+n+'_col',petit(a,448),78)
h=-jo+.05*B2;gx=np.roll(h,1,1)-np.roll(h,-1,1);gy=np.roll(h,1,0)-np.roll(h,-1,0);N=np.dstack([gx*1.6,-gy*1.6,np.ones_like(h)]);N/=np.linalg.norm(N,axis=2,keepdims=True);sv('sf_lisse_nor',petit(N*.5+.5,448),76);sv('sf_lisse_arm',petit(np.dstack([1-.4*jo,.50+.22*B1,np.zeros_like(h)]),256),70)
# dedans : enduit lisse peint, uni ; un grain tres leger
sv('sf_enduit_col',petit(np.array([.955,.955,.935])*(.985+.02*B1+.012*(q0-.5))[...,None],320),80)
# sol de garage : beton clair lisse, un joint par dalle
u_=np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy));sv('sf_sol_col',petit(np.array([.74,.745,.73])*((.94+.08*B1)*(.975+.05*B2)*(1-.38*np.clip(1.5-u_/.0022,0,1)))[...,None],512),78)
# brique claire
b=np.asarray(Image.open(S+'temoin/pret/tf_brique_col.webp').convert('RGB').resize((t,t)),'f4')/255;L_=b@np.array([.2126,.7152,.0722],'f4');L_=L_/L_.mean();sv('sf_brique_col',petit(np.array([.86,.765,.62])*(L_**.62)[...,None]*(.93+.13*B1)[...,None],640),76)
# mosaique : petits carreaux menthe, blanc, quelques ciel ; lino moucheté ; faux plafond
def grille_(n,l): fx,fy=xx*n%1,yy*n%1;e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));return np.clip(1.4-e/l,0,1),((xx*n).astype(int)*31+(yy*n).astype(int)*17)
g,i=grille_(24,.07);T=np.array([(214,230,220),(196,222,208),(226,234,226),(176,212,198),(190,214,222)],'f4')/255;R=np.random.default_rng(8).integers(0,5,1200);sv('sf_mosaique_col',petit(T[R[i%1200]]*(1-.16*g+.0*g)[...,None]*(.97+.05*B1)[...,None],640),78)
q=np.asarray(Image.fromarray((gr*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.1)),'f4')/255;mo=np.clip((q-.60)*14,0,1);mn=np.clip((.40-q)*14,0,1);g4,_=grille_(4,.006)
for n,c in dict(lino=(206,214,204),lino2=(222,208,182)).items(): sv('sf_'+n+'_col',petit(np.array(c)/255*(1+.07*mo-.10*mn)[...,None]*(.96+.07*B1)[...,None]*(1-.16*g4)[...,None],512),76)
g,i=grille_(4,.028);tr=((np.hypot((xx*88)%1-.5,(yy*88)%1-.5)<.17)&(g<.1)).astype('f4');sv('sf_plafond_col',petit(np.ones((t,t,3))*np.array([.93,.93,.90])*(1-.09*g-.05*tr)[...,None]*(np.array([1,.985,.99,1.])[i%4])[...,None],640),76)
