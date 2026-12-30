"""deja.py : places de ce que l'ancienne pose_gares4 a mis dans final/etat -> gares4/essai/deja.json"""
import sys,os;R='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/';sys.path[:0]=[R+'gares5/sauve',R+'gares4',R]
from outil import *;import importlib.util as iu
s=open(R+'gares5/sauve/pose_gares4.py').read().replace("os.path.dirname(os.path.abspath(__file__))+'/'",repr(R+'gares4/')).replace("json.dump(J.co,open(ICI+'coffres.json','w'),ensure_ascii=False)","pass").replace("if os.path.exists(X.P+'m2_voies.bin.gz'): pr.ecrit(X.P,F)","pass")
G={'__name__':'vieux'};exec(compile(s,'vieux','exec'),G);X=Map(S+'final/etat/pret',S+'final/etat/data');avant={'%s %.1f %.1f'%(n,q[0],q[1]) for n,l in X.C['inst'].items() for q in l}
J=G['pose'](X);D=[k for k in('%s %.1f %.1f'%(p[0],p[1],p[2]) for p in J.P) if k in avant];json.dump(D,open(R+'gares4/essai/deja.json','w'));print(len(J.P),'poses, retrouves dans final/etat',len(D),J.rap)
