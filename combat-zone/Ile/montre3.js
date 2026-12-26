// The watch of somebody on a whole body: in the third person and in the menus. The strap goes round his sleeve; corps.js says where the wrist is and how big.
import * as T from 'three';
import {montre,MONTRES} from './montres.js';
/** parent: what carries it. nid.matrix: where it is. met(id): puts one on ('aucune': none). */
export function auBras(parent){const nid=new T.Group,faites={};nid.matrixAutoUpdate=false;parent.add(nid);let cur=null;return{nid,get cur(){return cur},met(id){id=id==='aucune'?'':MONTRES[id]?id:'service';if((cur?.id??'')===id)return;if(cur)cur.o.visible=false;cur=null;if(!id)return;const m=faites[id]??=(()=>{const m=montre(id,false,[()=>{}]);m.pose(0);m.o.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true;o.userData.vif=true}});nid.add(m.o);return m})();m.o.visible=true;cur=m},tick(s){cur?.tick(s)}}}
