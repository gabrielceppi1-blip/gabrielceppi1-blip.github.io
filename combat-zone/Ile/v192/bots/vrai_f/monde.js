import * as T from 'three';import fs from 'fs';
export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
export const json=n=>JSON.parse(fs.readFileSync('../f/'+n.replace('.','_2.')));
