import fs from 'fs';const[,,dir,out]=process.argv,G=dir+'/jeu/graphismes/code/',src={},prog=[];
const F0=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler3D;precision highp sampler2DArray;
#define varying in
#define texture2D texture
#define FOG_EXP2
uniform vec3 cameraPosition;uniform mat4 viewMatrix;
layout(location=0) out highp vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
`,V0=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler3D;
#define attribute in
#define varying out
#define texture2D texture
uniform vec3 cameraPosition;uniform mat4 viewMatrix,projectionMatrix,modelMatrix,modelViewMatrix;in vec3 position;in vec2 uv;in vec3 normal;
`;
const net=s=>s.replace(/#include <\w+>/g,'').replace(/uniform float PAS/g,'').replace(/\b448\.5\b/g,'1280.5'),pr=(n,v,f)=>{const a=n+'_v',b=n+'_f';if(v)src[a]=V0+net(v);src[b]=F0+net(f);prog.push({n,k:v?[a,b]:[null,b]})};
const lis=(f,noms,pre='')=>{let t=fs.readFileSync(G+f,'utf8');const d={};for(const n of noms){const i=t.search(new RegExp('(export )?const '+n+'=`'));if(i<0)continue;const j=t.indexOf('`',i)+1,k=t.indexOf('`',j);d[n]=t.slice(j,k)}return d};
const air=lis('air.js',['LUEUR']),ba=lis('beaute_air.js',['NUAGES']),nu=lis('nuages.js',['CUBE','MARCHE']),ci=lis('ciel.js',['FR']);
pr('CUBE',null,nu.CUBE);pr('MARCHE',null,'#define PAS '+(+(process.argv[4]??72))+'\n'+nu.MARCHE);pr('CIEL',null,ci.FR);
if(fs.existsSync(G+'monts3.js')){const m=lis('monts3.js',['LIEU','RELIEF','RELU','COMMUN','VERT','JOUR','FRAG','ARBRE_V','ARBRE_F','VAP_V','VAP_F']),E={...m,...air,...ba},r=s=>{for(let i=0;i<4;i++)s=s.replace(/\$\{(\w+)\}/g,(_,k)=>E[k]??'');return s};pr('RELIEF_27s',null,r(m.RELIEF).replace('precision highp float;',''));pr('RELU',null,r(m.RELU).replace('precision highp float;',''));pr('MONTS',r(m.VERT),r(m.FRAG).replace('precision highp sampler2DArray;',''));pr('ARBRES',r(m.ARBRE_V),r(m.ARBRE_F));pr('VAPEUR',r(m.VAP_V),r(m.VAP_F))}
fs.writeFileSync(out,JSON.stringify({prog,src}));
