# monde.js : the ground comes to the roads before the villages are dug
c('monde.js',"SM=creuse(PL,H,N,A);","R26=relief(PL,H,N,A,pieds(PL,A,BATI));SM=creuse(PL,H,N,A);")
c('monde.js',"import {creuse,poseVilles,campagne,dalle,DALLES,peauQuai} from './sols_monts.js';","import {creuse,poseVilles,campagne,dalle,DALLES,peauQuai,pieds,BATI} from './sols_monts.js';\nimport {relief} from './routes26.js';\nlet R26=null;")
c('sols_monts.js',"/** Rectangles on the ground of what is built","export {pieds,BATI};\n/** Rectangles on the ground of what is built")
# a paved square stops where the ground goes up or down
c('sols_monts.js',"const[,x,y,w,h,d=0]=PL.dalles[i],a=d*Math.PI/180;return{i,f:(X,Z)=>{const u=X-x,v=-Z-y;return Math.min(","const[,x,y,w,h,d=0]=PL.dalles[i],a=d*Math.PI/180,ras=aplat([x,y,w,h,d],h0)??(()=>9);return{i,ras,f:(X,Z)=>{const u=X-x,v=-Z-y;return Math.min(ras(X,Z),")
c('sols_monts.js',"import {images} from './murs2.js';","import {images} from './murs2.js';\nimport {aplat} from './routes26.js';")
# a slab of concrete or tar too: it melts away where the ground is steep
c('sols_monts.js',"B.push(Math.min(w/2-Math.abs(u),h/2-Math.abs(v)),1,99,0)}","const pe=Math.hypot(c.terrain(px+.6,-py)-c.terrain(px-.6,-py),c.terrain(px,-py+.6)-c.terrain(px,-py-.6))/1.2;B.push(Math.min(w/2-Math.abs(u),h/2-Math.abs(v),pe>.36?(.44-pe)*6:99),1,99,0)}")
# the tar of a country road neither climbs the bank nor hangs over the void: beyond its own width it is gone
c('sols_monts.js',"const h=br?p[2]:Math.max(p[2]-.03,terrain(x,-y)-(Math.abs(u)>DEMI?.02:0)),","const te=terrain(x,-y);if(!br&&Math.abs(u)>3&&Math.abs(te-p[2])>.32)d=Math.min(d,-1.2);const h=br?p[2]:Math.max(p[2]-.03,te-(Math.abs(u)>DEMI?.02:0)),")
