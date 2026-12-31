import json,vue
CH=json.load(open('choix.json'))
def trace(d,px,nom,x0,y0):
    for c in CH: d.line([px(*q) for q in c['pts'] if abs(q[0]-x0)<40 and abs(q[1]-y0)<40] or [(0,0)],fill=(255,0,220),width=3);d.ellipse([v+o for o in(-5,5) for v in px(*c['pts'][0])],outline=(255,0,0),width=2)
vue.planche(vue.dessins(vue.S+'final/etat/pret',vue.LX,30,480,trace=trace),'plan.png')
