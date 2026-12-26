export const BOITES=[[.95,.42,.30],[.36,.52,.72],[1,.98,.94],[.98,.66,.26],[.42,.62,.44],[.62,.30,.24],[.30,.36,.42]];
export const VW=s=>s.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vLoc;').replace('#include <project_vertex>',`#include <project_vertex>
    {vec4 w=vec4(transformed,1.);vLoc=transformed;
    #ifdef USE_INSTANCING
    w=instanceMatrix*w;
    #endif
    vW=(modelMatrix*w).xyz;}`),FR=(s,head,ao)=>s.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vLoc;'+head).replace('#include <aomap_fragment>',ao);