import {beau,finit} from './matiere_armes.js';import {ARMS} from './fusils.js';
const CORPS=Object.fromEntries(ARMS.map(a=>[a.m,{nom:a.n,cal:a.cal}]));
export const habille=(o,n)=>beau(o,n,CORPS[n]),fin=finit,matiere=null,forme=null,avant=null;
