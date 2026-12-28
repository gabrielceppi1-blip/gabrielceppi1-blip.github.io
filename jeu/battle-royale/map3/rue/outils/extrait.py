"""extrait.py : les 7 immeubles de la rue -> mod/<nom>.npz (n0 pres, n1 milieu ; par matiere) et images pret/vt_ru_*.webp ; mod/mats.json"""
import sys,os,json,numpy as np,bpy;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/outils')
import imp_ as I
from PIL import Image
R='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/';J={}
# nom : source, garde, sauf, boite, tour, echelle, triangles pres / milieu, {matiere: (court, cote de l'image)}
M=dict(r1=('eu6',None,None,(-14.5,-1,.6,9),0,1.4,3600,900),r2=('facade2','FlatFacade_9_C_',None,None,0,1.,4300,1300),r3=('facade2','FlatFacade_5_',None,None,0,1.,4000,1300),r4=('immeuble5',None,'SIGNS',None,0,1.,4000,1300),
 r5=('facade2','FlatFacade_3_',None,None,0,1.,4000,1300),r6=('usine5',None,None,None,0,5.5,4000,1300),r7=('ville5',None,None,None,0,1.05,4000,1300))
C={'Brownstone_Facade_Flr_1':('br1',2048),'Brownstone_Facade_Flr_5':('br5',2048),'Brownstone_Facade_FLR_7':('rdc7',2048),'BuildingsHouseOld0202_L':('eu',2048),'BuildingsHouseOld0202_wind':('euv',512),'roof':('toit',512),'material_0':('sov',2048),'Brownstone_Facade_Flr_3':('br3',2048),'Brownstone_Firstfloor_1':('rdc',2048),'Brownstone_Maskedstuff_1':('masq',512),'standardSurface1':('tour',2048),
 'Brownstone_Facade_Flr_3_Di':('br3b',2048),'Brownstone_Firstfloor_1_di':('rdcb',1024),'Building':('graf',2048),'Windows':('grafv',512),'Material':('usine',2048),'Material.001':('usineb',1024)}
def court(k): c=[(len(a),a) for a in C if k.startswith(a)];return C[max(c)[1]] if c else (''.join(x for x in k.lower() if x.isalnum())[:12],512)
def image(im,f,c,mode=None):
    w,h=im.size;P=np.empty(w*h*4,'f4');im.pixels.foreach_get(P);P=(np.clip(P.reshape(h,w,4)[::-1],0,1)*255).astype('u1')
    if mode=='arm': P=P.copy();P[...,0]=255
    a=P[...,3].min()<200 and mode is None;Image.fromarray(P if a else P[...,:3]).resize((min(c,w),min(c,h)),Image.LANCZOS).save(f,quality=82 if mode is None else 78,method=5);return bool(a),P[...,:3].reshape(-1,3).mean(0).round().tolist()
for n in(sys.argv[1:] or M):
    src,ga,sa,bo,to,ec,n0,n1=M[n];I.ouvre(src);O=I.choisis(ga,sa,bo);T=I.tout(O);F=I.repere(T,to,ec);tot=sum(map(len,T.values()))
    if tot>n0*1.05:
        for o in O: m=o.modifiers.new('p','DECIMATE');m.decimate_type='DISSOLVE';m.angle_limit=.035;m.delimit={'NORMAL','MATERIAL','SEAM','SHARP','UV'}
        # I.tout enleve les DECIMATE : on fige d'abord
        dg=bpy.context.evaluated_depsgraph_get();N=[(o,bpy.data.meshes.new_from_object(o.evaluated_get(dg))) for o in O]
        for o,m in N: o.modifiers.clear();o.data=m
        print('G plat',n,tot,'->',sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in O))
    A0=I.applique(I.tout(O,n0),F);A1=I.applique(I.tout(O,n1),F);out={}
    for lv,A in(('n0',A0),('n1',A1)):
        for k,v in A.items(): out[lv+'|'+court(k)[0]]=v.astype('f4')
    for k in A0:
        c,cote=court(k);m=bpy.data.materials[k];q=J.setdefault(c,{});im={}
        for x in m.node_tree.nodes:
            if x.type=='TEX_IMAGE' and x.image:
                s=x.image.name.lower();im['nor' if 'normal' in s else 'arm' if 'rough' in s else 'spec' if 'spec' in s or 'emis' in s else 'col']=x.image
        for t in('col','nor','arm'):
            if t in im: f='vt_ru_%s_%s.webp'%(c,t);al,mo=image(im[t],R+'pret/'+f,cote if t=='col' else min(1024 if cote>1024 else 512,cote),t if t!='col' else None);q[t]=f;t=='col' and q.update(alpha=al,moyen=mo,Ko=os.path.getsize(R+'pret/'+f)//1024)
        if 'col' not in im: q['teinte']=[round(float(v),3) for v in next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value[:3]]
        q['mode']=getattr(m,'surface_render_method','')
    np.savez_compressed(R+'mod/'+n+'.npz',**out);json.dump(J,open(R+'mod/mats_%s.json'%('_'.join(sys.argv[1:]) or 'tout'),'w'));P=np.concatenate([a[...,:3].reshape(-1,3) for a in A0.values()]);up=np.concatenate(list(A0.values()));nn=np.cross(up[:,1,:3]-up[:,0,:3],up[:,2,:3]-up[:,0,:3]);z=up[...,2].mean(1);h=nn[:,2]>.9*np.linalg.norm(nn,axis=1);hh,e=np.histogram(z[h],bins=np.arange(0,30,.2),weights=nn[h,2]/2);b=np.argsort(-hh)[:3]
    print('G',n,{k:(len(A0[k]),len(A1.get(k,()))) for k in A0},'taille',np.ptp(P,axis=0).round(1).tolist(),'toits z',[(round(float(e[i]),1),round(float(hh[i]))) for i in b],flush=True)
print('G mats',json.dumps(J))
