// The plates of the bots of the Battle Royale: the same rule as the player. Three at the most, fifty points each, at least one in the pocket when he jumps, no vest to find. How many he bothers to wear goes with his level and his luck; what he picks up goes in his pocket, and he puts it on once nobody is in front of him.
/** K: out of a hundred, those who stop at none, one, two or three plates: beginner, middle, good, expert. pose: seconds for one plate, the beginner fumbles. deux: how often a search gives two of them. */
const K={envie:[[14,44,32,10],[4,28,44,24],[0,14,46,40],[0,6,36,58]],pose:[2.7,1.9,1.5,1.3],deux:[.30,.45,.55,.65]},niv=a=>a.hu?.n??1;
/** How many plates he cares to wear, and what he jumps with: drawn once. */
function envie(a){if(a.i_max===undefined){const L=K.envie[niv(a)];let r=Math.random()*100;a.i_max=a.ally?3:Math.max(0,L.findIndex(v=>(r-=v)<0));a.i_poche??=Math.random()<.4?2:1}return a.i_max}
export const POCHE={K,envie,
/** Would he bend down for one more: what he wears, what he has, one to spare. */
veut(a){const m=envie(a);return m>0&&Math.ceil(a.armor/50)+a.i_poche<=m},
/** One found on the ground (n: undefined), or what a search in a house has given. */
trouve(a,n){envie(a);a.i_poche=Math.min(3,a.i_poche+(n??1))},
fouille(a){POCHE.trouve(a,Math.random()<K.deux[niv(a)]?2:1)},
/** A strategic drop: he leaves with everything on. */
comble(a){a.armor=Math.max(a.armor,50*Math.max(2,envie(a)));a.i_poche=Math.max(1,a.i_poche)},
/** Behind something, after a rest: on the small maps and against the dead as before; on the island his pocket does it. */
abri:(a,S)=>S.hu&&!S.arene?a.armor:Math.min(100,a.armor+50),
/** At each step of the game. */
tick(a,dt,S){if(!S.hu||S.arene)return;S.poche??=POCHE;if(a.target||a.armor>=50*envie(a)||a.i_poche<1||a.nage||a.busyT>0&&a.todo?.k==='coffre'){a.i_pose=0;return}if((a.i_pose=(a.i_pose??0)+dt)<K.pose[niv(a)])return;a.i_pose=0;a.i_poche--;a.armor=Math.min(150,a.armor+50)}};
