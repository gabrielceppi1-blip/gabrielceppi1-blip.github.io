// Les manches de zombies : dans jeu/zombies/code/survie.js, pas dans ce programme.
import {absent} from './absent.js';
export const survival=()=>absent('survie',{V:{met:new Set,kind:'',wave:0,left:0,wait:0,kills:0,best:0},sky:[],BT:absent('betes',{tiedes:()=>[],pin(){},free(){},tick(){},snap(){},pinned:null}),BH:absent('behemoth',{S:{on:false},net(){},tick(){},stop(){}}),tiedes:()=>[],begin(){},stop(){},tick(){},blast(){},fell(){},shot:()=>null,count:()=>0,friends:()=>false,squad(){},recruit(){}});
