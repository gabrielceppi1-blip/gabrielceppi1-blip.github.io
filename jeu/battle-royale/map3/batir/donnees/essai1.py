"""essai1.py : un immeuble d'essai -> pret/im_essai.json"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/donnees')
from lib_vt import *
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees')
import facade as FA
def im(B):
    Z=[0,4.3,7.6,10.8,14.,17.2];st=FA.STYLES['rouge'];P=[(-9,-7),(9,-7),(9,7),(-9,7)]
    tr=[(.3,8.4,0,4.0),(9.6,17.7,0,4.0)]
    r,_=FA.facade(B,P[0],P[1],Z,st,['......','ffffff','ffffff','ffffff','ffffff'],troue=tr,fer=(2,3),g=1,tuyaux=(.25,17.75))
    FA.boutique(B,r,.3,8.4,0,4.0,st,k=0,t=FA.T_VERT,porte=.2,sto=(FA.T_ROUGE,FA.T_CREME),num=(3,0));FA.boutique(B,r,9.6,17.7,0,4.0,st,k=1,t=FA.T_BLEU,porte=.8,num=(13,0))
    FA.facade(B,P[1],P[2],Z,st,['fwff','ffff','ffff','fwff','ffff'],g=2);FA.facade(B,P[2],P[3],Z,st,['ffmmff','ffffff','ffffff','ffffff','ffffff'],g=3,cor=False);FA.facade(B,P[3],P[0],Z,st,['ffff']*5,g=4);FA.toit(B,P,Z[-1],st);bx(B,SOL,-8.8,8.8,-6.8,6.8,Z[-1]-.1,Z[-1]+.02,TO_,'Z')
if __name__=='__main__':
    import time;t0=time.time();P_=Paquet();fab(P_,'im_essai',im,8);P_.ecrit('/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/pret/im_essai',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN});print(round(time.time()-t0),'s')
