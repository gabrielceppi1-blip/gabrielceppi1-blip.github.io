// The hour that goes by. One object holds all that depends on the hour and the weather: regle(E) puts everything at once (beginning of a match), suit(E, t) follows it during the match, by steps too small to be seen: colours at each image, shadows when the sun has moved a hair, the light of the sky every few seconds, the clouds piece by piece. E comes from temps.js.
import * as T from 'three';
import {AIR} from './air.js';
import {CL} from './clarte.js';
import {regle as pieces} from './pieces.js';
/** o: {gl, scene, sun, CIEL (ciel.js), NU (nuages.js), eau: height of the water, pluie: uniform of eau.js, humide: uniform of nature.js, dit(E): lamps, windows, sounds…, loin: metres to the sun}. */
export function horloge({gl,scene,sun,CIEL,NU,eau=-1e3,pluie={value:0},humide=null,dit=()=>{},loin=630,vif=false}){let E=null,ombre=null,tL=-1e9,cap=new T.Vector3(0,1,0),tO=-1e9;const v=new T.Vector3;
 /** cheap: numbers only */const teintes=e=>{E=e;CIEL.va(e);sun.color.setRGB(...e.sol);sun.intensity=e.force;scene.environmentIntensity=e.amb;scene.fog.color.setRGB(...e.bru);scene.fog.density=e.dens;AIR.set(e.cha,4);AIR[7]=1e6;AIR[8]=eau;AIR[9]=e.brume>.05?.045+.05*e.brume:.045;AIR[10]=e.brume>.05?.92:.75;AIR[11]=e.mouille;AIR[12]=e.flaques*.9-.35;AIR.set(e.nuit>.5?[.05,.065,.10]:[.06,.066,.075],13);AIR[16]=.17;AIR[17]=1/90;AIR[18]=1;AIR[19]=.22*(1-e.nuages);CL.haut.value.w=e.mouille;CL.neige.value=e.manteau??0;pluie.value=e.pluie;if(humide)humide.value=.42+.34*e.mouille;for(const p of CL.pav)p.u.value.x=p.x+(p.pierre?.25:.62)*e.flaques;pieces(e);dit(e)};
 const place=()=>{cap.set(...E.cap);sun.position.copy(cap).multiplyScalar(loin).add(sun.target.position);sun.updateMatrixWorld();sun.shadow.needsUpdate=true;AIR.set(E.cap,0)};
 return{/** The place has moved: the great shadow with it. */bouge(){if(E){place();ombre=1;gl.shadowMap.needsUpdate=true}},get E(){return E},/** The great shadow must be drawn again: true once. */ombre(){const o=ombre;ombre=null;return!!o},
  regle(e,t=0){NU.tout(e,t);teintes(e);place();CIEL.lumiere();tL=tO=t;ombre=1;gl.shadowMap.needsUpdate=true},
  /** pas: pieces of cloud at each image. Between two suns (dusk) the light is out when it changes place: nobody sees it go. */
  suit(e,t,pas=1){NU.avance(e,t,pas);teintes(e);v.set(...e.cap);const a=v.angleTo(cap);if(t-tO>3.5&&a>.0012||a>(vif?.0035:.01)){place();tO=t;ombre=1;gl.shadowMap.needsUpdate=true;return 1}if(t-tL>(vif?1.5:7)){tL=t;CIEL.lumiere();return 2}return 0}}}
