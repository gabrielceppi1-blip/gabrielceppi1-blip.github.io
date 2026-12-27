// The places of the second map where people lived: gutters, boxes, lamps and aerials on the houses, stains and traces, wires from roof to roof. The same hand as on the small maps (decor.js), one place after the other.
import {decorate} from './decor.js';
const RAYON={CLERVALLON:72,RIVEVERTE:54,BLANCHECOMBE:68,'VIEUX-MALRIVE':60,'PORT-MÉRAL':80,'LES TROIS-GRANGES':58,'L’ANSE-GRISE':52,'ACIÉRIE CORVANNE':74,'CAMP VALTOUR':96,'SCIERIE DE BOIS-DORÉ':58};
export async function villages(c,PL,phone){for(const[n,x,y]of PL.noms??[]){const r=RAYON[n];if(!r||phone&&r<65)continue;await decorate({...c,m:{id:n,half:448,edge:(X,Z)=>Math.hypot(X-x,Z+y)-r,inst:PL.inst,dalles:[],routes:PL.routes,K:{}}})}}
