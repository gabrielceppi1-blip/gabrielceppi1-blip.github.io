// The people sitting in the cars: their poses are added after the others (anim_auto.json + .bin, made by S/v25/vehicules/poses/poses_auto.py). Without the files nothing changes.
import {json,bytes} from './monde.js';
export function animAuto(r,D){if(!window.FICHIERS?.['anim_auto.json'])return r;const E=json('anim_auto.json'),q=new Uint16Array(bytes('anim_auto.bin').slice().buffer),o=new Uint16Array(r.length+q.length);o.set(r);o.set(q,r.length);for(const k in E.clips)D.clips[k]=[E.clips[k][0]+D.images,...E.clips[k].slice(1)];D.images+=E.images;return o}
