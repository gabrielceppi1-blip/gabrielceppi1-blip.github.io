#!/bin/bash
# planche.sh : les 8 vues de planche.jpg (1 du ciel, 5 a pied, 2 dedans)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/donnees;rm -f ../essai/_w*
OFF=1.2 python3 vue_gm.py ../essai/a.jpg "1,45,1.7>1,18,8.5,80" "64,46,1.7>76,20,6,74" > /dev/null 2>&1;rm -f ../essai/_w*
OFF=0 python3 vue_gm.py ../essai/b.jpg "-58,62,38>4,-2,3,60" "-60,-12,1.9>-28,3,7.5,76" "-72,-64,1.8>-85,-44,4.4,72" "84,-31,1.8>73,-18,4,66" "3.6,18.6,2.9>-2,2,5.6,86" "30,4,6.9>14,6.5,6.6,84" > /dev/null 2>&1
python3 -c "
from PIL import Image
a,b=[Image.open('../essai/%s.jpg'%k) for k in 'ab'];h=a.height;q=Image.new('RGB',(a.width,h+b.height));q.paste(b.crop((0,0,b.width,h)),(0,0));q.paste(a,(0,h));q.paste(b.crop((0,h,b.width,b.height)),(0,2*h));q.save('../planche.jpg',quality=86)"
