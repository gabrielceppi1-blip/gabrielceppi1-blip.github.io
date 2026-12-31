#!/bin/bash
# planche.sh : planche.jpg (1 du ciel, 3 dehors, 4 dedans) et essai/planche_vue.jpg (les memes + dortoir + grenier)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/donnees;rm -f ../essai/_w* ../essai/a.jpg ../essai/b.jpg
OFF=1.2 timeout -k 5 ${TA:-200} python3 vue_gm.py ../essai/a.jpg "1,45,1.7>1,18,8.5,80" "64,46,1.7>76,20,6,74" 2>&1 | tail -1 | cut -c1-200;rm -f ../essai/_w*
OFF=0 timeout -k 5 ${TB:-330} python3 vue_gm.py ../essai/b.jpg "-58,62,38>4,-2,3,60" "-60,-12,1.9>-28,3,7.5,76" "0.2,20.2,2.95>-0.3,4,4.9,88" "1.2,8.6,2.9>-7.6,14.6,3.3,80" "21.2,4.6,2.9>12.4,12.2,2.6,82" "-20.2,7.2,2.95>-11.2,3.2,2.5,86" "92.4,18.6,8.0>101.5,26.6,7.3,84" "56.9,22.9,10.1>67.1,20.2,9.2,86" 2>&1 | tail -1 | cut -c1-200
python3 -c "
from PIL import Image
a,b=[Image.open('../essai/%s.jpg'%k) for k in 'ab'];w,h=a.width//2,a.height;c=lambda i,k:i.crop((k%2*w,k//2*h,k%2*w+w,k//2*h+h));V=[c(b,0),c(b,1),c(a,0),c(a,1)]+[c(b,k) for k in range(2,8)]
for n,L in(('../planche.jpg',V[:8]),('../essai/planche_vue.jpg',V)):
    q=Image.new('RGB',(2*w,h*(len(L)//2)));[q.paste(v,(i%2*w,i//2*h)) for i,v in enumerate(L)];q.save(n,quality=86)"
