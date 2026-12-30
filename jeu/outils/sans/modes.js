// Les modes du multi : dans jeu/multi/code/modes.js, pas dans ce programme.
import {absent} from './absent.js';
export const MODES=[];
export const versus=c=>absent('modes',{V:{on:false,mode:'',P:[],us:0,them:0,t:0,goal:50,round:0,phase:'',sites:[]},X:absent('modes_plus',{S:{on:''},fige:false,sec:false,MA:{presse:()=>false},/* la marche : couteau en main plus vite, plaque en cours plus lent (modes_plus.js) */get vite(){return c.NONE.mort?1.04:c.G.busy?.k==='plaque'?.78:1}}),begin(){},stop(){},tick(){},win(){},habille:()=>false,offer:()=>null,ranks:()=>[]});
