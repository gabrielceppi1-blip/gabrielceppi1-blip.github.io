// Marks that follow the look (generator, stands, quests, telephone…): when two would lie one on the other, the later one moves up or down. Everybody passes here.
let L=[];
/** Once a picture, before the first mark. */
export function nouveau(){L.length=0}
/** Puts a mark at X, Y (in % of the screen) and hides it when out is asked. */
export function pose(e,X,Y,h=8.5,w=5){let y=Y;for(let k=1;k<9&&L.some(o=>Math.abs(o[0]-X)<w&&Math.abs(o[1]-y)<h);k++)y=Y+(k&1?1:-1)*Math.ceil(k/2)*h;y=Math.max(12,Math.min(X<30||X>70?68:78,y));L.push([X,y]);e.style.left=X+'%';e.style.top=y+'%';return y}
