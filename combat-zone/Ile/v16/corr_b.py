# Corrections of the reading « monde_et_corps » in the files of their makers (once). python3 corr_b.py
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
S='/tmp/claude-0/s/676820219990/scratchpad/v16/'
ed(S+'persos/neuf/sang.js',[
("if(!(h>-50)||Math.abs(h-y)>1.2)return;","if(!(h>-50)||Math.abs(h-y)>1.2)return;ray.origin.set(x,y+.7,z);ray.direction.set(0,-1,0);const so=W.shot(ray,1.9,null,true);if(so&&W.movers.includes(so.e)&&y+.7-so.distance>h-.06)return;"),
("||h.distance>far)return false;","||h.distance>far||W.movers.includes(h.e))return false;")])
ed(S+'persos/neuf/perso.js',[("if(boum)return n[6];","if(a.kind==='gonfle')return boum||Math.random()<.5?'z_mort7':'z_mort1';if(boum)return n[6];")])
print('fait')
