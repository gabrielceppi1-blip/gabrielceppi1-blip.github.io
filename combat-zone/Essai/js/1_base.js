// ---------- Files inside the page, settings, light models ----------
const F=window.FILES;
const $=id=>document.getElementById(id);
const bytes=n=>Uint8Array.from(atob(F[n]),c=>c.charCodeAt(0));
const urls={};
const url=(n,type='text/javascript')=>urls[n]??=URL.createObjectURL(new Blob([bytes(n)],{type}));
const fail=e=>{$('load').textContent='Impossible de démarrer : '+(e&&e.message||e);console.error(e)};
window.onunhandledrejection=e=>fail(e.reason);
const step=(t,k)=>{$('load').textContent=t;$('bar').style.width=k+'%';return new Promise(r=>setTimeout(r))};
await step('Chargement du moteur…',5);
const T=await import(url('three.js'));
const {dotnet}=await import(url('dotnet.js'));
const runtime=await dotnet.withResourceLoader((type,name)=>{
  if(type==='manifest')return Promise.resolve(new Response(bytes('blazor.boot.json'),{headers:{'content-type':'application/json'}}));
  if(name.endsWith('.js'))return url(name);
  return Promise.resolve(new Response(bytes(name),{headers:{'content-type':'application/wasm'}}));
}).create();
const G=(await runtime.getAssemblyExports('essai')).CombatZone.Essai.App;
await step('Construction de l’île…',30);
G.Start(1,1);
const INFO={B:[],P:[],S:[],W:[],M:[]};
for(const l of G.Info().trim().split('\n')){const [k,...v]=l.split('|');INFO[k].push(v)}
const BUTTONS=INFO.B.map(([label,action,right,top,r])=>({label,action:+action,right:+right,top:+top,r:+r}));
const PLACES=INFO.P.map(([name,x,z,y])=>({name,x:+x,z:+z,y:+y})),SHOPS=INFO.S.map(([x,z])=>({x:+x,z:+z}));
const ARMS=INFO.W.map(([name,mag])=>({name,mag:+mag})),PRICES=INFO.M[0].map(Number);

const safe=f=>{try{return f()}catch{return undefined}};
const touchDevice=matchMedia('(pointer:coarse)').matches;
const settings=Object.assign({quality:touchDevice?1:2,sound:.8,look:1,invert:false},safe(()=>JSON.parse(localStorage.czone))??{});
const saveSettings=()=>safe(()=>localStorage.czone=JSON.stringify(settings));
const QUALITY=[
  {name:'BASSE',pixels:.7,shadow:0,near:75,props:40,far:320,trees:32,grass:0},
  {name:'MOYENNE',pixels:1,shadow:1024,near:105,props:60,far:420,trees:48,grass:16},
  {name:'HAUTE',pixels:1.5,shadow:2048,near:135,props:85,far:620,trees:75,grass:24}];
const Q=()=>QUALITY[settings.quality];

const image=(n,type='image/jpeg')=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=url(n,type)});

/** Reads the few parts of a .glb file this game uses: one mesh, its bones, its picture. */
async function model(name,picture=true){
  const b=bytes(name+'.glb').buffer,view=new DataView(b),size=view.getUint32(12,true);
  const j=JSON.parse(new TextDecoder().decode(new Uint8Array(b,20,size))),start=28+size;
  const TYPE={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},N={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
  const read=i=>{const a=j.accessors[i],v=j.bufferViews[a.bufferView],n=a.count*N[a.type],C=TYPE[a.componentType],at=start+(v.byteOffset||0)+(a.byteOffset||0);
    return{data:new C(b.slice(at,at+n*C.BYTES_PER_ELEMENT)),n:N[a.type]}};
  const parts=[];
  for(const node of j.nodes)if(node.mesh!==undefined)for(const p of j.meshes[node.mesh].primitives){
    const g=new T.BufferGeometry(),A=p.attributes;
    const put=(name,key)=>{if(A[key]!==undefined){const r=read(A[key]);g.setAttribute(name,new T.BufferAttribute(r.data,r.n,r.data.constructor!==Float32Array&&name!=='skinIndex'))}};
    put('position','POSITION');put('normal','NORMAL');put('uv','TEXCOORD_0');put('skinIndex','JOINTS_0');put('skinWeight','WEIGHTS_0');
    g.setIndex(new T.BufferAttribute(read(p.indices).data,1));
    if(node.translation||node.rotation||node.scale)g.applyMatrix4(new T.Matrix4().compose(new T.Vector3(...node.translation??[0,0,0]),new T.Quaternion(...node.rotation??[0,0,0,1]),new T.Vector3(...node.scale??[1,1,1])));
    const m=j.materials?.[p.material]?.pbrMetallicRoughness??{};let map=null;
    if(picture&&m.baseColorTexture){const im=j.images[j.textures[m.baseColorTexture.index].source],v=j.bufferViews[im.bufferView];
      const blob=new Blob([new Uint8Array(b,start+(v.byteOffset||0),v.byteLength)],{type:im.mimeType}),i=new Image();
      await new Promise((ok,no)=>{i.onload=ok;i.onerror=no;i.src=URL.createObjectURL(blob)});
      map=new T.Texture(i);map.colorSpace=T.SRGBColorSpace;map.flipY=false;map.anisotropy=4;map.wrapS=map.wrapT=T.RepeatWrapping;map.needsUpdate=true}
    parts.push({geometry:g,map,color:m.baseColorFactor});
  }
  return{parts,geometry:parts[0].geometry,map:parts[0].map,bones:j.skins?.[0].joints.map(i=>j.nodes[i].name)};
}
