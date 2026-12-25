// the people of the menus with a weapon in their hands, in the light of a studio
const L=[];for(const[t,n,arme]of A.p)for(const[v,c,k,de,a,fov,y]of[['en pied','attente',1.2,[-.5,1.15,-3.9],[0,.96,0],28,.15],['mains','attente',1.2,[-.5,1.25,-1.6],[.02,1.12,-.15],26,.1],['regarde son arme','verif',2.0,[-.5,1.3,-2.2],[0,1.25,0],30,.1],['visage','attente',.4,[-.35,1.66,-1.1],[0,1.64,0],22,.1]])L.push([t+' : '+v,n,c,k,de,a,fov,y,arme]);
return{[A.f]:await window.tenir(L,4,400,500)}
