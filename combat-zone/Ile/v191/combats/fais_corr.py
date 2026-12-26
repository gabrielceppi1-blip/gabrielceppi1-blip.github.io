"""Builds corr.json: the small hooks in ia.js. Each old text is found exactly once in Base with the earlier changes applied."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); L = [
# Whom he takes: humains.js decides, among those he really sees.
["ia.js", "function watch(a){let best=null,bd=1e9;const L=S.list;", "function watch(a){let best=null,bd=1e9;const L=a.hu?[]:S.list;if(a.hu)[best,bd]=H.choix(a);"],
["ia.js", "a.alarm=null;if(best&&!sight(a,best))best=null;", "a.alarm=null;if(best&&!a.hu&&!sight(a,best))best=null;"],
["ia.js", "wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,c,actors});", "wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,sight,travel,c,actors});"],
# Between themselves their bullets weigh what they weigh: the rhythm of the match no longer waters them down.
["ia.js", ".62*Math.max(S.pace,Math.hypot(a.x-body.start.x,a.z-body.start.z)<60?.45:0)", "(a.hu&&t.hu?.92:.62*S.pace)"],
["ia.js", "(S.arene?(a.ally?.88:t.ally?.60:.72)", "(S.arene?a.hu&&t.hu?a.ally?.84:t.ally?.74:.80:(a.ally?.88:t.ally?.60:.72)"],
# A bullet stopped in front of him: he counts them, and aims at the head that shows.
["ia.js", "t.y+(t.eye??1.5)*.8+R(-m,m)*.7", "t.y+(t.eye??1.5)*(a.h_mur>0?.97:.8)+R(-m,m)*(a.h_mur>0?.25:.7)"],
["ia.js", "a.mouille=1-(D-w.distance)/2;else hit=false}", "a.mouille=1-(D-w.distance)/2;else{hit=false;a.h_mur=(a.h_mur??0)+1}}else a.h_mur=0;"],
# A dressing is used up: two on the island, one on the small maps.
["ia.js", "if(a.hp<70&&a.sit>3){", "if(a.hp<70&&a.sit>3&&(!a.hu||a.h_kits-->0)){"],
["ia.js", "a.deaf=R(2.5,7);if(Math.random()>(S.arene?.75:.45))return;", "a.deaf=R(2.5,7);if(Math.random()>(S.arene?.75:a.hu?.45*Math.min(1,.12+S.pace):.45))return;"],
["ia.js", "if(follow(a,3.6,dt)&&a.path===null", "if(follow(a,a.h_vite??3.6,dt)&&a.path===null"],
]
T = {}
for f, o, n in L:
    if f not in T: T[f] = open(D + '/../Base/' + f, encoding='utf8').read()
    k = T[f].count(o); assert k == 1, (f, k, o[:100]); T[f] = T[f].replace(o, n)
open(D + '/corr.json.n', 'w', encoding='utf8').write(json.dumps(L, ensure_ascii=False, indent=0)); os.rename(D + '/corr.json.n', D + '/corr.json'); print('corr.json', len(L))
