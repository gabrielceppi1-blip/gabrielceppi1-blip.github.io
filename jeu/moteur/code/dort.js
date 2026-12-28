// What nobody sees sleeps: before each picture three.js worked out the place of every object of the scene, the 3,400 hidden ones too (weapons not held, bodies put away, effects at rest).
// Here a hidden object and all it carries are left alone; the picture that shows them again works them out first, whole. The shots are not concerned: they never read these places (touche.js reads the movement itself).
import {Camera,Object3D} from 'three';
const TOUT=Object3D.prototype.updateMatrixWorld,OEIL=Camera.prototype.updateMatrixWorld;
function suit(o,f){if(o.visible===false){if(f)o.dort=2;else o.dort??=1;return}
 const q=o.updateMatrixWorld,oeil=q===OEIL;if(o.dort){f=f||o.dort===2;o.dort=undefined}
 /* what has a way of its own (skeletons, lots) keeps it, with all it carries */if(q!==TOUT&&!oeil&&!o.isScene){o.updateMatrixWorld(f);return}
 if(o.matrixAutoUpdate)o.updateMatrix();if(o.matrixWorldNeedsUpdate||f){if(o.matrixWorldAutoUpdate===true){if(o.parent===null)o.matrixWorld.copy(o.matrix);else o.matrixWorld.multiplyMatrices(o.parent.matrixWorld,o.matrix)}o.matrixWorldNeedsUpdate=false;f=true}
 const C=o.children;for(let i=0,l=C.length;i<l;i++)suit(C[i],f);if(oeil)o.matrixWorldInverse.copy(o.matrixWorld).invert()}
/** scene: its own updateMatrixWorld becomes this one. garde: what stays up to date even hidden (the hands behind a rifle scope: tracers, smoke and cases leave from them). CZ_TOUT=1: as before, for the measures. */
export function endort(scene,garde=()=>[]){scene.updateMatrixWorld=f=>{if(globalThis.CZ_TOUT){TOUT.call(scene,f);return}suit(scene,f);for(const o of garde())for(let p=o;p&&p!==scene;p=p.parent)if(!p.visible){o.updateWorldMatrix(true,false);break}}}
