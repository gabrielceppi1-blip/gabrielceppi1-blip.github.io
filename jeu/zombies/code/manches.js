// What each round is made of: calm at first, a giant every ten then every five, and past twenty everything at once, more and more.
const min=Math.min,rnd=Math.round;
/** nb: how many players; half as many dead again for each one more. left: how many dead; mix: weights of the kinds; chiens, boss, heli: how many; dur: how much stronger they are after each giant. */
export function manche(n,nb=1){
 const dur=n<=10?0:n<=15?1:n<=20?2:3+Math.floor((n-21)/5),P={left:0,chiens:0,boss:0,heli:0,mix:{marcheur:1},dur,t:''},full={marcheur:3,coureur:3,costaud:3,cracheur:1.4,gonfle:1.2,charge:1.2,blinde:2,hurleur:.7,garde:1};
 if(n===1)P.left=12;
 else if(n===2)P.left=16;
 else if(n===3){P.left=17;P.chiens=4;P.t='LES CHIENS SONT LÂCHÉS'}
 else if(n===4){P.left=22;P.mix={marcheur:3,coureur:1}}
 else if(n===5){P.heli=2;P.t='DEUX HÉLICOPTÈRES'}
 else if(n===6){P.left=22;P.chiens=5;P.mix={costaud:1};P.t='LES COSTAUDS ET LEURS CHIENS'}
 else if(n===7){P.left=28;P.mix={gonfle:2,costaud:3,marcheur:2};P.t='NE LES LAISSE PAS EXPLOSER SUR TOI'}
 else if(n===8){P.left=32;P.mix={costaud:3,coureur:3,gonfle:1,charge:1};P.chiens=3}
 else if(n===9){P.left=38;P.mix={costaud:3,coureur:4,gonfle:1,charge:1,cracheur:1}}
 else if(n===10){P.boss=1;P.t='LE MASTODONTE'}
 else if(n<15){P.left=36+(n-10)*5;P.mix={marcheur:2,coureur:3,costaud:3,cracheur:1,gonfle:1,charge:1,...(n>12?{blinde:2,hurleur:.6}:{})};P.chiens=n===12||n===14?5:0;if(n===11)P.t='ILS SONT PLUS FORTS'}
 else if(n===15){P.boss=2;P.left=14;P.mix={garde:2,blinde:3,coureur:3};P.sur={garde:2};P.t='DEUX MASTODONTES ET LEURS GARDIENS'}
 else if(n<18){P.left=58+(n-16)*6;P.mix={costaud:4,gonfle:2,blinde:2,coureur:3,garde:.6};P.chiens=n===17?6:0;if(n===16)P.t='ENCORE PLUS NOMBREUX'}
 else if(n===18){P.heli=3;P.t='TROIS HÉLICOPTÈRES'}
 else if(n===19){P.left=68;P.mix=full;P.chiens=8}
 else{const k=n-20;P.left=rnd(72*1.07**k);P.mix=full;P.chiens=n%3===0?0:min(20,6+k);
  if(n%5===0){P.boss=1+Math.floor(k/5);P.t=n===20?'LE MASTODONTE ET TOUTE LA HORDE':'LA TOTALE'}else if(n>25)P.boss=k>10?1+Math.floor((k-10)/10):n%2;
  if(n>=25)P.heli=min(3,1+Math.floor((n-25)/5))}
 if(n===50)Object.assign(P,{left:0,chiens:0,boss:1,heli:5,mix:{marcheur:1},t:'LE BÉHÉMOTH'});
 const more=Math.max(0,nb-1);P.left=rnd(P.left*(1+.5*more));P.chiens=rnd(P.chiens*(1+.4*more));P.left=min(P.left,190+40*more);P.boss=min(P.boss,8);return P}
/** Life of an ordinary one: each giant beaten makes them all tougher, and past round 25 it runs away; past round 40 it only creeps up, so that a well armed player can see round 100. */
export const vie=(n,dur)=>{const m=min(n,40);return(70+m*14)*(1+.14*min(dur,6))*(m>25?1.055**(m-25):1)*(1+.025*Math.max(0,n-40))};
/** The same for a giant. */
export const geant=(n,dur)=>{const m=min(n,40);return(1500+m*230)*(1+.12*min(dur,6))*(m>25?1.05**(m-25):1)*(1+.03*Math.max(0,n-40))};
