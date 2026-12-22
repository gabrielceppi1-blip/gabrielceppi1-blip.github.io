// ---------- Scene, light, sky ----------
const canvas=$('view');
const gl=new T.WebGLRenderer({canvas,antialias:!touchDevice,powerPreference:'high-performance'});
gl.autoClear=false;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.12;
gl.shadowMap.type=T.PCFShadowMap;gl.shadowMap.autoUpdate=false;
const scene=new T.Scene();
const camera=new T.PerspectiveCamera(75,2,.06,2600);camera.rotation.order='YXZ';scene.add(camera);
const HAZE=new T.Color(0xc0c4c4);scene.fog=new T.Fog(HAZE,90,900);
const SUN=new T.Vector3(Math.cos(.87)*Math.cos(.553),Math.sin(.87),Math.cos(.87)*Math.sin(.553)).normalize();
const sun=new T.DirectionalLight(0xffe0b8,3.3),ambient=new T.HemisphereLight(0xc4d0de,0x857d6c,2.15);
scene.add(sun,sun.target,ambient);
sun.shadow.camera.near=1;sun.shadow.camera.far=260;sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;
sun.layers.enableAll();ambient.layers.enableAll();

await step('Peinture des murs…',42);
// One picture made of many layers: the whole island is drawn with a single picture.
const TILES=28,SIDE=512;
const layers=new Uint8Array(TILES*SIDE*SIDE*4);
{const c=document.createElement('canvas');c.width=c.height=SIDE;const p=c.getContext('2d',{willReadFrequently:true});
 const all=await Promise.all(Array.from({length:TILES},(_,i)=>image(String(i).padStart(2,'0')+'.jpg')));
 all.forEach((im,i)=>{p.drawImage(im,0,0,SIDE,SIDE);layers.set(p.getImageData(0,0,SIDE,SIDE).data,i*SIDE*SIDE*4)})}
const tiles=new T.DataArrayTexture(layers,SIDE,SIDE,TILES);
tiles.colorSpace=T.SRGBColorSpace;tiles.wrapS=tiles.wrapT=T.RepeatWrapping;tiles.minFilter=T.LinearMipmapLinearFilter;tiles.magFilter=T.LinearFilter;tiles.generateMipmaps=true;tiles.anisotropy=touchDevice?2:8;tiles.needsUpdate=true;

// Metres covered by one picture, for each material of the city, then the road.
const METRES=[3,4,4,2.2,1.6,3,3,3.2,3,2.4,3,2.6,2.4,3,3,1.6,1.7,1.2,2.4,6,3.2,3,2.6,5,4,5,4,14];
const TINTS={8:[0xe9e6dc,0xb9c4cc,0xd9c7ab,0xc6cdc4,0xa7afb6,0xdcd2c4],3:[0xffffff,0xe6cdb8,0xd8d0c8],4:[0xffffff,0xd9c4b4],5:[0xf2e3c6,0xe9d2ad,0xd9c3a3,0xe8dccb,0xcfd6cf,0xe0bfa4],6:[0xd4d7da,0xbcc6cf,0xaeb4b8,0xd9d2c6,0xb9c3b6,0xc9c0b8],16:[0xa33a2a,0x2f5f8f,0x3f6b46,0xc08a2a,0x7c8488,0x8a4a2a],
  9:[0xc9d0d4,0x8fa3b0,0xb0b5ae,0xd5cdbd,0x9aa79c,0xb7a99a],15:[0xd8b48a],14:[0xf0ebe0],20:[0xffffff,0xe2c9b8,0xffffff,0xc9b9ac],21:[0xffffff,0xc9d0d4],22:[0xf3ead8,0xe2ddd4,0xd8c9ae],12:[0xd8d2c8],7:[0xd3dcef,0xc6d2ea,0xdadfea,0xbccae2,0xd0d6e2,0xb4c0d4,0x9fb0cc,0x8c9cb8]};
const tintOf=(m,t)=>{const l=TINTS[m];return l?l[t%l.length]:0xffffff};

const cityMaterial=new T.MeshLambertMaterial({vertexColors:true});
cityMaterial.onBeforeCompile=s=>{
  s.uniforms.tiles={value:tiles};
  s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
    attribute vec4 tile;varying vec4 vTile;`).replace('#include <begin_vertex>',`#include <begin_vertex>
    vTile=tile;`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
    uniform mediump sampler2DArray tiles;varying vec4 vTile;`).replace('#include <map_fragment>',`
    float layer=floor(vTile.z+.5);
    vec3 paint=texture(tiles,vec3(vTile.xy,layer)).rgb;
    // The same picture seen much larger breaks the repetition.
    paint*=.72+.56*dot(texture(tiles,vec3(vTile.xy*.13,layer)).rgb,vec3(.33))/max(.08,dot(textureLod(tiles,vec3(.5,.5,layer),9.).rgb,vec3(.33)));
    if(vTile.w>.5){ // Windows painted on the buildings seen from far away.
      vec2 bay=vTile.xy*(vTile.w>1.5?1.:1.);
      vec2 p=vec2(mod(bay.x,1.),mod(bay.y,1.));
      float inside=step(.25,p.x)*step(p.x,.75)*step(.30,p.y)*step(p.y,.735);
      paint=texture(tiles,vec3(bay*vec2(1.2,1.25),layer)).rgb;
      paint=mix(paint,vec3(.045,.06,.075)+.09*fract(sin(dot(floor(bay),vec2(12.9,78.2)))*43758.),inside);
    }
    diffuseColor.rgb*=paint;`);
};
cityMaterial.shadowSide=T.DoubleSide;


// ---------- Ground ----------
const LAND=G.Land(),FRAMES=G.Frames(),EDGE=520,CELL=4,N1=261;
/** Height of the ground, in game coordinates; the same triangles as the game. */
function heightAt(x,z){let u=(x+EDGE)/CELL,v=(z+EDGE)/CELL;if(!(u>=0&&v>=0&&u<N1-1&&v<N1-1))return -80;const i=u|0,j=v|0,k=i*N1+j;u-=i;v-=j;const a=LAND[k],b=LAND[k+N1+1];
  return u>v?a+(LAND[k+N1]-a)*u+(b-LAND[k+N1])*v:a+(LAND[k+1]-a)*v+(b-LAND[k+1])*u}
// Distance to the roads, one value per metre: the shader paints them with sharp edges.
const ROADMAP=1040,roadData=new Float32Array(ROADMAP*ROADMAP*4);
for(let i=0;i<roadData.length;i+=4){roadData[i]=roadData[i+1]=roadData[i+3]=8}
const ROADS=[];{const r=G.Roads();for(let i=0;i<r.length;){const [w,dirt,n]=r.slice(i,i+3);ROADS.push({w,dirt,p:Array.from(r.slice(i+3,i+3+n*2))});i+=3+n*2}}
for(const {w,dirt,p} of ROADS){let along=0;for(let s=0;s<p.length-2;s+=2){const x=p[s],z=p[s+1],dx=p[s+2]-x,dz=p[s+3]-z,l2=dx*dx+dz*dz,l=Math.sqrt(l2),R=w/2+8;
  for(let i=Math.floor(Math.min(x,x+dx)-R+520);i<=Math.max(x,x+dx)+R+520;i++)for(let j=Math.floor(Math.min(z,z+dz)-R+520);j<=Math.max(z,z+dz)+R+520;j++){if(i<0||j<0||i>=ROADMAP||j>=ROADMAP)continue;
    const a=i-519.5-x,b=j-519.5-z,t=Math.max(0,Math.min(1,(a*dx+b*dz)/l2)),d=Math.hypot(a-dx*t,b-dz*t),k=(j*ROADMAP+i)*4;
    if(dirt)roadData[k+3]=Math.min(roadData[k+3],d-w/2);else if(d-w/2<roadData[k]){roadData[k]=d-w/2;roadData[k+1]=d;roadData[k+2]=along+l*t}}
  along+=l}}
const roadAt=(x,z,c=0)=>{const i=x+520|0,j=z+520|0;return i<0||j<0||i>=ROADMAP||j>=ROADMAP?8:roadData[(j*ROADMAP+i)*4+c]};
const texture2=(data,side,format,type)=>{const t=new T.DataTexture(data,side,side,format,type);t.magFilter=t.minFilter=T.LinearFilter;t.needsUpdate=true;return t};
const half=a=>Uint16Array.from(a,v=>T.DataUtils.toHalfFloat(v));
const roadMap=texture2(half(roadData),ROADMAP,T.RGBAFormat,T.HalfFloatType);
const heightMap=(()=>{const a=new Float32Array(N1*N1);for(let i=0;i<N1;i++)for(let j=0;j<N1;j++)a[j*N1+i]=LAND[i*N1+j];return texture2(half(a),N1,T.RedFormat,T.HalfFloatType)})();
const NOISE=(()=>{const n=128,a=new Uint8Array(n*n*4);let s=9;const rnd=()=>(s=s*16807%2147483647)/2147483647,g=[];for(let o=0;o<4;o++)g.push(Array.from({length:4096},rnd));
  for(let c=0;c<4;c++)for(let y=0;y<n;y++)for(let x=0;x<n;x++){let v=0,w=0;for(let o=0;o<4;o++){const m=8<<o,q=1/(1<<o),fx=x/n*m,fy=y/n*m,i=fx|0,j=fy|0,sm=t=>t*t*(3-2*t),u=sm(fx-i),k=sm(fy-j),G_=(a,b)=>g[c][(a%m)*61+(b%m)*17+o*911&4095];
    v+=q*((G_(i,j)*(1-u)+G_(i+1,j)*u)*(1-k)+(G_(i,j+1)*(1-u)+G_(i+1,j+1)*u)*k);w+=q}a[(y*n+x)*4+c]=v/w*255}
  const t=new T.DataTexture(a,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();

const landMaterial=new T.MeshLambertMaterial();
landMaterial.onBeforeCompile=s=>{
  Object.assign(s.uniforms,{tiles:{value:tiles},roads:{value:roadMap},noise:{value:NOISE}});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vAt;varying vec3 vUp;').replace('#include <begin_vertex>','#include <begin_vertex>\nvAt=position;vUp=normal;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
    uniform mediump sampler2DArray tiles;uniform sampler2D roads,noise;varying vec3 vAt;varying vec3 vUp;
    vec3 tile(vec2 p,float l){return texture(tiles,vec3(p,l)).rgb;}`).replace('#include <map_fragment>',`
    vec2 p=vAt.xz;float far=length(vAt-cameraPosition);
    vec4 big=texture(noise,p/410.),mid=texture(noise,p/57.),small=texture(noise,p/9.);
    float slope=1.-normalize(vUp).y,wear=mid.r*.6+small.g*.4;
    vec3 grass=mix(tile(p/3.7,26.),tile(p/17.,27.),.35+.3*smoothstep(30.,140.,far));
    // Meadows, dry places, undergrowth.
    grass*=mix(vec3(.72,.80,.68),vec3(1.12,1.07,.88),smoothstep(.36,.66,big.r*.65+mid.b*.35));
    grass*=.72+.56*mid.g;
    vec3 earth=tile(p/3.3,24.)*(.8+.45*mid.a);
    vec3 sand=tile(p/4.6,25.)*mix(vec3(.62,.58,.52),vec3(1.12),smoothstep(.2,1.5,vAt.y))*(.86+.28*mid.r);
    vec3 paint=mix(grass,earth,smoothstep(.56,.70,wear)*.85);
    paint=mix(paint,sand,smoothstep(3.1,2.1,vAt.y+(mid.r-.5)*1.6));
    float rock=smoothstep(.13,.23,slope+(small.r-.5)*.09);
    if(rock>.01){vec3 a=abs(normalize(vUp));vec3 side=a.x>a.z?tile(vAt.zy/5.5,23.):tile(vAt.xy/5.5,23.);paint=mix(paint,mix(side,tile(p/6.,23.),smoothstep(.55,.8,a.y))*(.75+.5*mid.b),rock);}
    vec4 road=texture(roads,(p*vec2(1.,-1.)+520.)/1040.);
    float ragged=(small.r-.5)*.9;
    float dirt=smoothstep(.5,-.5,road.a+ragged);
    vec3 track=earth*1.12;track=mix(track,grass*.9,smoothstep(.62,.72,small.b)*.5);
    paint=mix(paint,track,dirt);
    paint=mix(paint,earth*.92,smoothstep(1.9,.2,road.r+ragged)*.8);
    float tar=smoothstep(.09,-.09,road.r+ragged*.22);
    if(tar>.003){vec3 t=tile(p/6.,19.)*(.84+.32*mid.r);
      float line=step(road.g,.075)*step(mod(road.b,7.),3.),edge=smoothstep(.07,.04,abs(road.r+.32));
      float worn=.35+.65*smoothstep(.40,.56,small.a);
      t=mix(t,vec3(.60,.60,.55),max(line,edge*.8)*worn*.8);
      t*=1.-.30*smoothstep(.52,.7,mid.g);
      paint=mix(paint,t,tar);}
    if(far>60.)paint*=mix(1.,.86+.28*big.b,smoothstep(60.,200.,far));
    diffuseColor.rgb*=paint;`)};
{ // The ground in 36 pieces, so that those behind the player are skipped.
  const normal=(i,j)=>{const h=(a,b)=>LAND[Math.max(0,Math.min(N1-1,a))*N1+Math.max(0,Math.min(N1-1,b))],v=new T.Vector3(h(i-1,j)-h(i+1,j),2*CELL,-(h(i,j-1)-h(i,j+1))).normalize();return v},P=6,W=(N1-1)/P;
  for(let a=0;a<P;a++)for(let b=0;b<P;b++){const i0=Math.round(a*W),i1=Math.round((a+1)*W),j0=Math.round(b*W),j1=Math.round((b+1)*W),p=[],n=[],ix=[],w=j1-j0+1;
    for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){p.push(-EDGE+i*CELL,LAND[i*N1+j],EDGE-j*CELL);const v=normal(i,j);n.push(v.x,v.y,v.z)}
    for(let i=0;i<i1-i0;i++)for(let j=0;j<w-1;j++){const k=i*w+j;ix.push(k,k+w,k+w+1,k,k+w+1,k+1)}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(ix);
    const m=new T.Mesh(g,landMaterial);m.receiveShadow=true;m.castShadow=false;scene.add(m)}
  // The country around, much coarser: mountains lost in the haze.
  const p=[],ix=[],q=N1*N1;for(let i=0;i<=100;i++)for(let j=0;j<=100;j++){const x=-2000+i*40,z=-2000+j*40,inside=Math.max(Math.abs(x),Math.abs(z));let h=LAND[q+i*101+j];if(inside===EDGE)h=LAND[Math.round((x+EDGE)/CELL)*N1+Math.round((z+EDGE)/CELL)]-.6;else if(inside<EDGE)h=-20;p.push(x,h,-z)}
  for(let i=0;i<100;i++)for(let j=0;j<100;j++){const x=-2000+i*40,z=-2000+j*40;if(x>=-EDGE&&x<EDGE&&z>=-EDGE&&z<EDGE)continue;const k=i*101+j;ix.push(k,k+101,k+102,k,k+102,k+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();scene.add(new T.Mesh(g,landMaterial))}

// ---------- Sea ----------
const sea=new T.Mesh(new T.PlaneGeometry(5200,5200).rotateX(-Math.PI/2),new T.ShaderMaterial({transparent:true,fog:true,
  uniforms:T.UniformsUtils.merge([T.UniformsLib.fog,{t:{value:0},haze:{value:HAZE},sun:{value:SUN}}]),
  vertexShader:`varying vec3 at;
    #include <fog_pars_vertex>
    void main(){vec4 w=modelMatrix*vec4(position,1.);at=w.xyz;vec4 mvPosition=viewMatrix*w;gl_Position=projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader:`varying vec3 at;uniform float t;uniform sampler2D ground,noise;uniform vec3 haze,sun;
    #include <fog_pars_fragment>
    void main(){vec2 u=(at.xz*vec2(1.,-1.)+520.)/1040.;float inside=step(0.,min(u.x,u.y))*step(max(u.x,u.y),1.);
      float depth=mix(9.,-texture2D(ground,u*.99617+.00192).r,inside);
      vec2 a=texture2D(noise,at.xz/23.+vec2(t*.021,t*.013)).rg,b=texture2D(noise,at.xz/7.3-vec2(t*.034,-t*.02)).ba,c=texture2D(noise,at.xz/160.+t*.002).rg;
      vec3 v=normalize(cameraPosition-at);float calm=1./(1.+length(cameraPosition-at)*.006);
      vec3 n=normalize(vec3((a+b*.7-.85)*.62*calm+(c-.5)*.1,1.)).xzy;
      float f=.03+.97*pow(1.-max(dot(n,v),0.),4.);
      vec3 deep=mix(vec3(.030,.105,.115),vec3(.012,.045,.062),smoothstep(0.,6.,depth));
      vec3 sky_=mix(haze*.92,vec3(.32,.44,.58),clamp(reflect(-v,n).y*1.6,0.,1.));
      vec3 col=mix(deep,sky_,f*.82);
      col+=vec3(1.,.86,.62)*pow(max(dot(reflect(-v,n),sun),0.),180.)*1.6;
      float wave=.5+.5*sin(depth*7.-t*1.1+a.x*9.);
      float foam=smoothstep(.55,.02,depth)*smoothstep(.42,.72,b.x*.6+wave*.5)+smoothstep(.10,.0,depth)*.5;
      col=mix(col,vec3(.80,.84,.84),clamp(foam,0.,.85));
      gl_FragColor=vec4(col,clamp(.35+depth*.9+foam,0.,1.)*smoothstep(-.02,.06,depth));
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`}));
sea.material.uniforms.ground={value:heightMap};sea.material.uniforms.noise={value:NOISE};sea.renderOrder=1;scene.add(sea);

/** Collects boxes and turns them into one mesh. */
class Bag{
  constructor(){this.p=[];this.n=[];this.t=[];this.c=[];this.i=[];this.at(0)}
  /** The next faces are measured in this frame. */
  at(k){this.x=FRAMES[k*4];this.z=-FRAMES[k*4+1];this.cos=FRAMES[k*4+2];this.sin=FRAMES[k*4+3];this.floor=heightAt(this.x,-this.z)}
  face(a,b,c,d,n,uv,layer,win,color,dark){
    const k=this.p.length/3,C=this.cos,N=this.sin;for(const v of [a,b,c,d])this.p.push(this.x+v[0]*C-v[2]*N,v[1],this.z+v[0]*N+v[2]*C);
    const nx=n[0]*C-n[2]*N,nz=n[0]*N+n[2]*C;
    for(let i=0;i<4;i++){this.n.push(nx,n[1],nz);this.t.push(uv[i*2],uv[i*2+1],layer,win);this.c.push(color.r*dark[i],color.g*dark[i],color.b*dark[i])}
    this.i.push(k,k+1,k+2,k,k+2,k+3)}
  box(x0,y0,z0,x1,y1,z1,m,color,dim,faces=63,win=0){
    // z is flipped between the game and the picture.
    const [a,b]=[-z1,-z0],s=win?1:1/METRES[m];
    const u=win?1/3:s,v=win?1/3.2:s;
    // Walls get darker towards the ground.
    const lo=dim*(y0<this.floor+.3&&!win?.8:1),hi=dim,W=[lo,lo,hi,hi];
    if(faces&1)this.face([x1,y0,b],[x1,y0,a],[x1,y1,a],[x1,y1,b],[1,0,0],[(-b)*u,y0*v,(-a)*u,y0*v,(-a)*u,y1*v,(-b)*u,y1*v],m,win,color,W);
    if(faces&2)this.face([x0,y0,a],[x0,y0,b],[x0,y1,b],[x0,y1,a],[-1,0,0],[a*u,y0*v,b*u,y0*v,b*u,y1*v,a*u,y1*v],m,win,color,W);
    if(faces&4)this.face([x0,y1,b],[x1,y1,b],[x1,y1,a],[x0,y1,a],[0,1,0],[x0*s,b*s,x1*s,b*s,x1*s,a*s,x0*s,a*s],m,0,color,[dim,dim,dim,dim]);
    if(faces&8)this.face([x0,y0,a],[x1,y0,a],[x1,y0,b],[x0,y0,b],[0,-1,0],[x0*s,a*s,x1*s,a*s,x1*s,b*s,x0*s,b*s],m,0,color,[dim*.9,dim*.9,dim*.9,dim*.9]);
    if(faces&16)this.face([x0,y0,b],[x1,y0,b],[x1,y1,b],[x0,y1,b],[0,0,1],[x0*u,y0*v,x1*u,y0*v,x1*u,y1*v,x0*u,y1*v],m,win,color,W);
    if(faces&32)this.face([x1,y0,a],[x0,y0,a],[x0,y1,a],[x1,y1,a],[0,0,-1],[-x1*u,y0*v,-x0*u,y0*v,-x0*u,y1*v,-x1*u,y1*v],m,win,color,W)}
  mesh(){
    const g=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Int8BufferAttribute(this.n.map(v=>Math.round(v*127)),3,true));
    g.setAttribute('tile',new T.Float32BufferAttribute(this.t,4));g.setAttribute('color',new T.Float32BufferAttribute(this.c,3));
    g.setIndex(this.p.length/3>65535?new T.Uint32BufferAttribute(this.i,1):new T.Uint16BufferAttribute(this.i,1));
    const m=new T.Mesh(g,cityMaterial);m.castShadow=m.receiveShadow=true;return m}
}

const BOXES=G.Boxes(),SHELLS=G.Shells(),PROPS=G.Props(),SHAPES=G.Shapes(),BS=11;
const lots=[];{const l=G.Lots();for(let i=0;i<l.length;i+=3)lots.push({x:l[i],reach:l[i+1],z:l[i+2],boxes:[],mesh:null})}
const ARENA=lots.length-1;
const always=new Bag,white=new T.Color(1,1,1),tint=new T.Color;
for(let i=0;i<BOXES.length;i+=BS){
  const lot=BOXES[i+8],m=BOXES[i+6],wide=Math.min(BOXES[i+3]-BOXES[i],BOXES[i+5]-BOXES[i+2]);
  // Wide floors outside are always drawn; the rest only from close by.
  if(lot<0||(lot!==ARENA&&!BOXES[i+9]&&wide>9&&BOXES[i+4]-heightAt(FRAMES[BOXES[i+10]*4],FRAMES[BOXES[i+10]*4+1])<.25)){tint.set(tintOf(m,BOXES[i+7]));always.at(BOXES[i+10]);always.box(BOXES[i],BOXES[i+1],BOXES[i+2],BOXES[i+3],BOXES[i+4],BOXES[i+5],m,tint,1,55)}
  else lots[lot].boxes.push(i)}
{const m=always.mesh();m.castShadow=false;scene.add(m)}

// Roofs, towers, pipes and cranes.
{const bags=new Map,X=new T.Vector3,Y=new T.Vector3,Z=new T.Vector3,A=new T.Vector3,B=new T.Vector3;
 for(let i=0;i<SHAPES.length;i+=11){const [kind,ax,ay,az,bx,by,bz,r0,r1,m,t]=SHAPES.slice(i,i+11),key=Math.floor((ax+520)/210)+','+Math.floor((az+520)/210);
  if(!bags.has(key))bags.set(key,new Bag);const bag=bags.get(key);bag.at(0);tint.set(tintOf(m,t%10));const s=1/METRES[m],push=(p,n,u,layer=m,c=tint,d=1)=>{bag.p.push(p.x,p.y,p.z);bag.n.push(n.x,n.y,n.z);bag.t.push(u[0],u[1],layer,0);bag.c.push(c.r*d,c.g*d,c.b*d);return bag.p.length/3-1};
  if(kind===0||kind===3){ // Round, or square with four sides.
    A.set(ax,ay,-az);B.set(bx,by,-bz);Y.subVectors(B,A);const l=Y.length();Y.normalize();X.set(Math.abs(Y.y)>.9?1:0,Math.abs(Y.y)>.9?0:1,0).cross(Y).normalize();Z.crossVectors(X,Y);
    const square=kind===3,R0=square?r0*.7071:r0,R1=square?R0:r1,n=square?4:Math.max(6,Math.min(28,Math.round(8+Math.max(R0,R1)*1.6))),ring=(at,r,a)=>new T.Vector3().copy(at).addScaledVector(X,Math.cos(a)*r).addScaledVector(Z,Math.sin(a)*r),lean=(R0-R1)/l;
    const round=2*Math.PI*Math.max(R0,R1),off=square?Math.PI/4:0;
    for(let k=0;k<n;k++){const a=k/n*Math.PI*2+off,b=(k+1)/n*Math.PI*2+off,c=(a+b)/2,N=q=>new T.Vector3().addScaledVector(X,Math.cos(q)).addScaledVector(Z,Math.sin(q)).addScaledVector(Y,lean).normalize(),na=N(square?c:a),nb=N(square?c:b),u=[k/n*round*s,(k+1)/n*round*s];
      const p=push(ring(A,R0,a),na,[u[0],0]),q=push(ring(A,R0,b),nb,[u[1],0]),v=push(ring(B,R1,b),nb,[u[1],l*s]),w=push(ring(B,R1,a),na,[u[0],l*s]);bag.i.push(p,v,q,p,w,v)}
    for(const [at,r,d] of[[A,R0,-1],[B,R1,1]]){if(r<.01||(d<0&&Y.y>.9&&r>1))continue;const N=Y.clone().multiplyScalar(d),o=push(at,N,[0,0]);for(let k=0;k<n;k++){const a=k/n*Math.PI*2+off,b=(k+1)/n*Math.PI*2+off,p=push(ring(at,r,a),N,[Math.cos(a)*r*s,Math.sin(a)*r*s]),q=push(ring(at,r,b),N,[Math.cos(b)*r*s,Math.sin(b)*r*s]);d>0?bag.i.push(o,q,p):bag.i.push(o,p,q)}}
  }else if(kind===2){const n=20,h=7;for(let a=0;a<=h;a++)for(let b=0;b<=n;b++){const f=a/h*Math.PI/2,g=b/n*Math.PI*2,N=new T.Vector3(Math.cos(f)*Math.cos(g),Math.sin(f)*r0/r1,Math.cos(f)*Math.sin(g)).normalize();push(new T.Vector3(ax+Math.cos(f)*Math.cos(g)*r0,ay+Math.sin(f)*r1,-az+Math.cos(f)*Math.sin(g)*r0),N,[b/n*6.28*r0*s,a/h*1.57*r0*s])}
    const k=bag.p.length/3-(h+1)*(n+1);for(let a=0;a<h;a++)for(let b=0;b<n;b++){const p=k+a*(n+1)+b;bag.i.push(p,p+n+1,p+n+2,p,p+n+2,p+1)}}
  else{ // Two slopes, 12 cm thick, and the two triangles of the end walls.
    const c=Math.cos(r0*Math.PI/180),n=Math.sin(r0*Math.PI/180),at=(x,y,z)=>new T.Vector3(ax+x*c-z*n,ay+y,-az+x*n+z*c),dir=(x,y,z)=>new T.Vector3(x*c-z*n,y,x*n+z*c).normalize();
    const w=bx/2+r1*.7,d=bz/2,e=d+r1,k=by/d,low=-r1*k,len=Math.hypot(e,by-low),quad=(v,N,u,layer,col,f=1)=>{const q=v.map((p,i)=>push(p,N,u[i],layer,col,f));bag.i.push(q[0],q[1],q[2],q[0],q[2],q[3])};
    for(const o of[1,-1]){const N=dir(0,1,k*o),T_=.13,U=[[0,0],[2*w*s,0],[2*w*s,len*s],[0,len*s]];
      quad([at(-w*o,low+T_,e*o),at(w*o,low+T_,e*o),at(w*o,by+T_,0),at(-w*o,by+T_,0)],N,U,m,tint);
      quad([at(w*o,low,e*o),at(-w*o,low,e*o),at(-w*o,by,0),at(w*o,by,0)],N.clone().negate(),U,17,white,.9);
      quad([at(-w*o,low,e*o),at(w*o,low,e*o),at(w*o,low+T_,e*o),at(-w*o,low+T_,e*o)],dir(0,0,o),[[0,0],[1,0],[1,.1],[0,.1]],17,white);
      quad([at(w*o,low,e*o),at(w*o,by,0),at(w*o,by+T_,0),at(w*o,low+T_,e*o)].reverse().map(p=>p),dir(o,0,0),[[0,0],[1,0],[1,.1],[0,.1]],17,white);
      quad([at(w*o,low,-e*o),at(w*o,low+T_,-e*o),at(w*o,by+T_,0),at(w*o,by,0)].reverse(),dir(o,0,0),[[0,0],[1,0],[1,.1],[0,.1]],17,white);
      const wm=Math.floor(t/10),ws=1/METRES[wm],wc=new T.Color(tintOf(wm,t%10)),x=(bx/2-.01)*o,NN=dir(o,0,0),i0=push(at(x,0,d*o),NN,[0,0],wm,wc),i1=push(at(x,0,-d*o),NN,[2*d*ws,0],wm,wc),i2=push(at(x,by,0),NN,[d*ws,by*ws],wm,wc);bag.i.push(i0,i1,i2)}}
 }
 for(const b of bags.values())scene.add(b.mesh())}

// Buildings from far away: simple blocks with painted windows, hidden once the real one is built.
const shellFaces=[];
{const bag=new Bag;for(let i=0;i<SHELLS.length;i+=11){const s=SHELLS.slice(i,i+11),at=bag.i.length,m=s[6];tint.set(tintOf(m,s[7]));bag.at(s[10]);
  // The whole picture of a wall must start at the corner, so that windows fall in the middle of each bay.
  const cx=(s[0]+s[3])/2,cz=-(s[2]+s[5])/2,hx=(s[3]-s[0])/2,hz=(s[5]-s[2])/2,y=s[1],v0=-.13/3.2,v1=(s[4]-y-.13)/3.2,W=[.86,.86,1,1],top=s[9]?s[4]-.9:s[4];
  if(s[9]){
    bag.face([cx+hx,y,cz+hz],[cx+hx,y,cz-hz],[cx+hx,s[4],cz-hz],[cx+hx,s[4],cz+hz],[1,0,0],[0,v0,hz*2/3,v0,hz*2/3,v1,0,v1],m,1,tint,W);
    bag.face([cx-hx,y,cz-hz],[cx-hx,y,cz+hz],[cx-hx,s[4],cz+hz],[cx-hx,s[4],cz-hz],[-1,0,0],[0,v0,hz*2/3,v0,hz*2/3,v1,0,v1],m,1,tint,W);
    bag.face([cx-hx,y,cz+hz],[cx+hx,y,cz+hz],[cx+hx,s[4],cz+hz],[cx-hx,s[4],cz+hz],[0,0,1],[0,v0,hx*2/3,v0,hx*2/3,v1,0,v1],m,1,tint,W);
    bag.face([cx+hx,y,cz-hz],[cx-hx,y,cz-hz],[cx-hx,s[4],cz-hz],[cx+hx,s[4],cz-hz],[0,0,-1],[0,v0,hx*2/3,v0,hx*2/3,v1,0,v1],m,1,tint,W);
    bag.box(s[0],y,s[2],s[3],top,s[5],13,white,1,4);
  }else bag.box(s[0],y,s[2],s[3],s[4],s[5],m,tint,1,55);
  shellFaces.push({lot:s[8],index:bag.i.slice(at)})}
 var shells=bag.mesh();shells.geometry.setIndex(new T.BufferAttribute(new Uint32Array(bag.i.length),1).setUsage(T.DynamicDrawUsage));shells.castShadow=false;shells.frustumCulled=false;scene.add(shells)}
let shellsDirty=true;
function refreshShells(){const a=shells.geometry.index.array;let n=0;for(const s of shellFaces)if(!lots[s.lot].mesh){a.set(s.index,n);n+=s.index.length}
  shells.geometry.index.needsUpdate=true;shells.geometry.setDrawRange(0,n);shellsDirty=false}

function buildLot(l){
  const bag=new Bag;
  for(const i of l.boxes){const m=BOXES[i+6],indoor=BOXES[i+9];tint.set(tintOf(m,BOXES[i+7]));bag.at(BOXES[i+10]);
    bag.box(BOXES[i],BOXES[i+1],BOXES[i+2],BOXES[i+3],BOXES[i+4],BOXES[i+5],m,tint,indoor?.72:1,BOXES[i+1]<bag.floor+.14?55:63)}
  l.mesh=bag.mesh();scene.add(l.mesh);shellsDirty=true}
function updateLots(x,z,many){
  let built=0;
  // A lot with a building can turn into its simple version; the others are seen from further.
  const list=lots.map(l=>[Math.hypot(l.x-x,l.z-z)-l.reach,l]).sort((a,b)=>a[0]-b[0]);
  for(const [d,l] of list){const reach=Q().near*(l.shell?1:3.2);
    if(!l.mesh&&d<reach&&built<(many?99:1)&&l.boxes.length){buildLot(l);built++}
    else if(l.mesh&&d>reach+18){scene.remove(l.mesh);l.mesh.geometry.dispose();l.mesh=null;shellsDirty=true}}
  if(shellsDirty)refreshShells()}
for(const s of shellFaces)lots[s.lot].shell=true;

// ---------- Sky ----------
const skyMap=new T.Texture(await image('ciel.jpg'));skyMap.colorSpace=T.SRGBColorSpace;skyMap.wrapS=T.RepeatWrapping;skyMap.needsUpdate=true;
const sky=new T.Mesh(new T.SphereGeometry(2200,40,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{map:{value:skyMap},haze:{value:HAZE}},
  vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;uniform sampler2D map;uniform vec3 haze;
  void main(){vec3 n=normalize(d);float u=atan(n.z,n.x)/6.2831853+.5,v=acos(clamp(n.y,-1.,1.))/3.1415927;
    vec3 c=textureLod(map,vec2(u,1.-min(v/.546875,.995)),0.).rgb;float g=dot(c,vec3(.3,.6,.1));c=mix(vec3(g),c,.42)*1.2;
    gl_FragColor=vec4(mix(c,haze,smoothstep(.16,-.01,n.y)),1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }`}));sky.renderOrder=-1;sky.frustumCulled=false;scene.add(sky);

// ---------- Street and house objects ----------
await step('Voitures et mobilier…',58);
const KINDS=['voiture','fourgon','lampadaire','arbre','buisson','barriere','poubelle','caisse','fut','canape','table','etagere','carton','borne','munitions','banc','rayonnage','bureau','lit','sac','caisse_militaire','clim','boutique','pin','rocher','pierre','arbuste'];
const INDOOR=new Set([9,10,11,12,16,17,18]),LARGE=new Set([0,1,2,22,24]),PLANTS=new Set([3,4,23,26]);
const CARS=[0xffffff,0x5a6066,0x7c2a22,0x2e4a66,0x23262a,0xb0a58c,0x3f5a48,0xc9ccd0].map(c=>new T.Color(c));
const props=[];
for(let k=0;k<KINDS.length;k++){
  if(PLANTS.has(k))continue;
  const parts=(await model(KINDS[k])).parts.map(p=>({geometry:p.geometry,material:new T.MeshLambertMaterial({map:p.map})}));
  const list=[];for(let i=0;i<PROPS.length;i+=7)if(PROPS[i]===k)list.push(i);
  props.push({kind:k,list,meshes:parts.map(p=>{const m=new T.InstancedMesh(p.geometry,p.material,Math.min(list.length,260)||1);m.count=0;m.frustumCulled=false;m.castShadow=!INDOOR.has(k)||true;m.receiveShadow=true;m.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(m);return m})});
}
const M4=new T.Matrix4,QT=new T.Quaternion,UP=new T.Vector3(0,1,0),ONE=new T.Vector3(1,1,1),SIZE=new T.Vector3,AT=new T.Vector3;
function updateProps(x,y,z){
  for(const k of props){const reach=LARGE.has(k.kind)?Q().far*.4:INDOOR.has(k.kind)?Q().props*.6:Q().props;let n=0;const max=k.meshes[0].instanceMatrix.count;
    for(const i of k.list){const dx=PROPS[i+1]-x,dz=PROPS[i+3]-z;if(dx*dx+dz*dz>reach*reach||n>=max)continue;
      const v=PROPS[i+6]/1000;M4.compose(AT.set(PROPS[i+1],PROPS[i+2],-PROPS[i+3]),QT.setFromAxisAngle(UP,-PROPS[i+4]*Math.PI/180),k.kind===24||k.kind===25?SIZE.setScalar(.7+v*.7):ONE);
      for(const m of k.meshes){m.setMatrixAt(n,M4);if(k.kind<2)m.setColorAt(n,CARS[PROPS[i+6]%(k.kind?3:CARS.length)])}n++}
    for(const m of k.meshes){m.count=n;m.visible=n>0;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}}}

// ---------- Window frames, shutters, balconies, signs ----------
const DETAILS=G.Details(),STRIDE=6;
// Pieces of fronts modelled in Blender; the street is on the -z side. From further away, a few boxes are enough.
function simple(list){const p=[],n=[],ix=[];for(const [x,y,z,w,h,d] of list){const g=new T.BoxGeometry(w,h,d).translate(x,y,z),k=p.length/3;p.push(...g.attributes.position.array);n.push(...g.attributes.normal.array);for(const i of g.index.array)ix.push(i+k)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(ix);return g}
const FARPIECES={0:[0xb5afa1,simple([[-.84,.7,-.02,.18,1.44,.09],[.84,.7,-.02,.18,1.44,.09],[0,-.045,-.06,1.94,.09,.24],[0,1.55,-.05,1.9,.26,.12],[0,.7,.12,.09,1.4,.08]])],
  1:[0xffffff,simple([[-1.22,.7,-.1,.48,1.42,.05],[1.22,.7,-.1,.48,1.42,.05]])],
  2:[0x3a3c3c,simple([[0,-.08,-.5,2.4,.14,1],[0,.94,-.93,2.36,.05,.05],[-1.15,.94,-.47,.05,.05,.94],[1.15,.94,-.47,.05,.05,.94],...Array.from({length:8},(_,i)=>[-1.12+i*.32,.47,-.95,.03,.94,.03])])],
  3:[0xffffff,simple([[-1.31,.72,-.05,.24,2.2,.12],[1.31,.72,-.05,.24,2.2,.12],[0,1.98,-.06,2.95,.12,.18],[0,-.2,-.03,2.4,.4,.08],[-.38,.95,.13,.06,1.9,.06],[.38,.95,.13,.06,1.9,.06]])]};
const detailKinds=[{file:'fenetre',reach:1.1},{file:'volets',reach:.9,tints:[0x4f7a6c,0x86503f,0x5c7494,0x8f8872,0x3f5647,0xa08a62]},{file:'balcon',reach:.95},{file:'vitrine',reach:.9,tints:[0x7a3b2c,0x2f5a48,0x2c4866,0xb9a070,0x54343f]},null,{file:'porte',reach:1.1},
  {file:'cheminees',reach:3},{file:'citerne',reach:5},{file:'antennes',reach:1.8},{file:'lucarne',reach:4}];
for(const [k,d] of detailKinds.entries()){if(!d)continue;const m=await model(d.file);d.list=[];for(let i=0;i<DETAILS.length;i+=STRIDE)if(DETAILS[i]===k)d.list.push(i);
  d.max=Math.min(d.list.length,k===2?90:500)||1;if(FARPIECES[k]){const [c,g]=FARPIECES[k];d.far=new T.InstancedMesh(g,new T.MeshLambertMaterial({color:c}),d.list.length||1);d.far.count=0;d.far.frustumCulled=false;d.far.receiveShadow=true;scene.add(d.far)}d.mesh=new T.InstancedMesh(m.geometry,new T.MeshLambertMaterial({map:m.map,side:k===2||k===8?T.DoubleSide:T.FrontSide}),d.max);d.mesh.count=0;d.mesh.frustumCulled=false;d.mesh.castShadow=true;d.mesh.receiveShadow=true;scene.add(d.mesh)}
const PAINTS={};
function updateDetails(x,y,z){for(const d of detailKinds){if(!d)continue;const reach=Q().near*(d.far?1.35:d.reach),close=d.far?Q().near*(d.file==='balcon'?.24:.34):reach;let n=0,f=0;
  for(const i of d.list){const l=Math.hypot(DETAILS[i+1]-x,DETAILS[i+3]-z,DETAILS[i+2]-y);if(l>reach)continue;const near=l<close&&n<d.max,m=near?d.mesh:d.far;if(!m)continue;const at=near?n++:f++;
    m.setMatrixAt(at,M4.compose(AT.set(DETAILS[i+1],DETAILS[i+2],-DETAILS[i+3]),QT.setFromAxisAngle(UP,-DETAILS[i+4]*Math.PI/180),ONE));
    if(d.tints)m.setColorAt(at,PAINTS[d.file+DETAILS[i+5]%d.tints.length]??=new T.Color(d.tints[DETAILS[i+5]%d.tints.length]))}
  for(const [m,c] of[[d.mesh,n],[d.far,f]]){if(!m)continue;m.count=c;m.visible=c>0;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}}}
{ // Shop signs with their awning: one mesh for the whole city.
  const SIGNS=[['BOULANGERIE','#7a3b1c','#f7e3b4'],['PHARMACIE','#1d5c3a','#e9fff0'],['TABAC PRESSE','#8c1f1c','#fff'],['CAFÉ DU COIN','#26323c','#f3c55a'],['ÉPICERIE','#2f5130','#ffeeb0'],['COIFFEUR','#3a2f55','#fff'],['LAVERIE','#1f4d74','#fff'],['QUINCAILLERIE','#9a5a14','#fff']];
  const c=document.createElement('canvas');c.width=512;c.height=1024;const q=c.getContext('2d');SIGNS.forEach(([t,b,f],i)=>{q.fillStyle=b;q.fillRect(0,i*128,512,64);q.fillStyle='#0004';q.fillRect(0,i*128+58,512,6);q.fillStyle=f;q.font='700 40px "Roboto Condensed","Arial Narrow",system-ui,sans-serif';q.textAlign='center';q.textBaseline='middle';q.letterSpacing='4px';q.fillText(t,256,i*128+32,480);
    for(let k=0;k<16;k++){q.fillStyle=k%2?'#e9e4d8':b;q.fillRect(k*32,i*128+64,32,64)}});
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4;const p=[],n=[],u=[],ix=[];
  for(let i=0,m=0;i<DETAILS.length;i+=STRIDE){if(DETAILS[i]!==4)continue;const a=-DETAILS[i+4]*Math.PI/180,C=Math.cos(a),N=Math.sin(a),k=m++%8,quad=(v,nn,v0,v1)=>{const b=p.length/3;for(const [x,y,z] of v){p.push(DETAILS[i+1]+x*C+z*N,DETAILS[i+2]+y,-DETAILS[i+3]-x*N+z*C)}for(let j=0;j<4;j++)n.push(nn[2]*N,nn[1],nn[2]*C);u.push(0,1-v0,1,1-v0,1,1-v1,0,1-v1);ix.push(b,b+1,b+2,b,b+2,b+3)};
    const w=3.1,r=k/8;quad([[w,.12,-.14],[-w,.12,-.14],[-w,.80,-.14],[w,.80,-.14]],[0,0,-1],r+.0610,r+.001);quad([[w,-.30,-1.15],[-w,-.30,-1.15],[-w,.10,-.05],[w,.10,-.05]],[0,.9,-.4],r+.124,r+.0645);quad([[w,-.48,-1.16],[-w,-.48,-1.16],[-w,-.30,-1.15],[w,-.30,-1.15]],[0,.2,-1],r+.124,r+.1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);
  const m=new T.Mesh(g,new T.MeshLambertMaterial({map,side:T.DoubleSide}));m.castShadow=m.receiveShadow=true;scene.add(m)}


// ---------- Trees, bushes, grass ----------
await step('Forêts…',66);
const leaves=new T.Texture(await image('feuilles.webp','image/webp'));leaves.colorSpace=T.SRGBColorSpace;leaves.anisotropy=4;leaves.needsUpdate=true;
const WIND={value:0};
/** Leaves are lit from both sides and move a little. Transparent edges stay sharp from far away. */
function leafy(cut,sway){const m=new T.MeshLambertMaterial({map:leaves,alphaTest:cut,side:T.DoubleSide,vertexColors:true});
  m.onBeforeCompile=s=>{s.uniforms.wind=WIND;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float wind;').replace('#include <begin_vertex>',`#include <begin_vertex>
    vec4 root=instanceMatrix[3];float push=(sin(wind*1.3+root.x*.21+position.x*1.7)+.5*sin(wind*2.9+root.z*.3+position.y*2.1))*${sway};
    transformed.x+=push*max(0.,position.y);transformed.z+=push*.6*max(0.,position.y);`);
    s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>',`vec4 leaf=texture2D(map,vMapUv);float lod=max(0.,.5*log2(max(dot(dFdx(vMapUv),dFdx(vMapUv)),dot(dFdy(vMapUv),dFdy(vMapUv)))*1048576.));
    leaf.a=min(1.,leaf.a*(1.+lod*.32));diffuseColor*=leaf;`).replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};
  return m}
class Leaves{constructor(){this.p=[];this.n=[];this.u=[];this.c=[];this.i=[]}
  /** cell: x, y, w, h in the picture, out of 1024. */
  quad(v,n,[x,y,w,h],shade,flip=0){const k=this.p.length/3,e=1.5;for(const q of v)this.p.push(...q);for(let i=0;i<4;i++){this.n.push(...(Array.isArray(n[0])?n[i]:n));this.c.push(shade[i],shade[i],shade[i])}
    const a=(x+e)/1024,b=(x+w-e)/1024,lo=1-(y+h-e)/1024,hi=1-(y+e)/1024,L=flip?b:a,R=flip?a:b;this.u.push(L,lo,R,lo,R,hi,L,hi);this.i.push(k,k+1,k+2,k,k+2,k+3)}
  geometry(){const g=new T.BufferGeometry();for(const [n,a,s] of[['position',this.p,3],['normal',this.n,3],['uv',this.u,2],['color',this.c,3]])g.setAttribute(n,new T.Float32BufferAttribute(a,s));g.setIndex(this.i);return g}}
/** Upright pictures crossed around the trunk. */
function crossed(cells,w,h,count,low=.55,round=.5,lift=0){const l=new Leaves;for(let i=0;i<count;i++){const a=i/count*Math.PI+.3,c=Math.cos(a)*w/2,s=Math.sin(a)*w/2;
  l.quad([[-c,lift,-s],[c,lift,s],[c,h+lift,s],[-c,h+lift,-s]],[[-c/w*round*2,.6,-s/w*round*2],[c/w*round*2,.6,s/w*round*2],[c/w*round,1,s/w*round],[-c/w*round,1,-s/w*round]],cells[i%cells.length],[low,low,1,1],i&2)}return l}
/** The same trees seen from the sky: a flat crown on top of the crossed pictures. */
function crowned(l,cell,sizes){for(const [y,s,a,shade] of sizes){const c=Math.cos(a)*s,n=Math.sin(a)*s;l.quad([[-c+n,y-s*.12,n+c],[c+n,y+s*.10,-n+c],[c-n,y+s*.06,-n-c],[-c-n,y-s*.08,n-c]],[0,1,0],cell,[shade,shade,shade,shade])}return l.geometry()}
const TREES=JSON.parse(new TextDecoder().decode(bytes('arbres.json')));
let dice=11;const roll=()=>(dice=dice*16807%2147483647)/2147483647;
function broad(name,cells,scale,size){const t=TREES[name],l=new Leaves,top=t.height,q=new T.Quaternion,o=new T.Vector3,f=new T.Vector3,a=new T.Vector3;let R=0;for(const c of t.cards)R=Math.max(R,Math.hypot(c[0]-t.axis[0],c[2]-t.axis[1]));
  t.cards.forEach((c,i)=>{o.set(c[0]-t.axis[0],(c[1]-top*.66)*1.2,c[2]-t.axis[1]);const deep=Math.min(1,o.length()/R);o.normalize();
    for(let k=0;k<2;k++){f.set(o.x+(roll()-.5)*1.5,o.y+.2+(roll()-.5)*1.1,o.z+(roll()-.5)*1.5).normalize();q.setFromUnitVectors(a.set(0,0,1),f);const s=c[3]*size*(.9+roll()*.3),v=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([x,y])=>{a.set(x*s,y*s,0).applyQuaternion(q);return[(c[0]+a.x)*scale,(c[1]+a.y)*scale,(c[2]+a.z)*scale]});
      const shade=(.62+.44*deep)*(.80+.24*Math.min(1,c[1]/top));l.quad(v,[o.x*.75,o.y*.6+.45,o.z*.75],cells[(i+k)%2],[shade*.86,shade*.86,shade,shade],i&1)}});
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(t.trunk.p.map(v=>v*scale),3));g.setAttribute('normal',new T.Float32BufferAttribute(t.trunk.n,3));g.setAttribute('uv',new T.Float32BufferAttribute(t.trunk.u,2));
  return{leaves:l.geometry(),trunk:g}}
const bark=async n=>{const t=new T.Texture(await image(n+'_ecorce.jpg'));t.colorSpace=T.SRGBColorSpace;t.flipY=false;t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return new T.MeshLambertMaterial({map:t})};
const NEARLEAF=leafy(.42,.006),FARLEAF=leafy(.38,.002),GRASSLEAF=leafy(.35,.09);
const island=broad('island_tree_02',[[512,0,256,256],[768,0,256,256]],2.3,1.18),jaca=broad('jacaranda_tree',[[512,256,256,256],[768,256,256,256]],.5,1.12);
const FIRS=[[0,0,256,512],[256,0,256,512]];
// Each species: near version, far version, which props use it.
const PLANT=[
  {of:p=>p[0]===3&&p[6]%2===0,near:[[island.leaves,NEARLEAF],[island.trunk,await bark('island_tree_02')]],far:crowned(crossed([[0,512,256,256]],9.9,9.9,2,.6),[512,0,256,256],[[5.6,3.6,.4,.8],[6.9,2.6,1.9,1]])},
  {of:p=>p[0]===3&&p[6]%2===1,near:[[jaca.leaves,NEARLEAF],[jaca.trunk,await bark('jacaranda_tree')]],far:crowned(crossed([[256,512,256,256]],12.4,12.4,2,.6),[512,256,256,256],[[6,4.9,.4,.8],[8.4,3.6,1.9,1]])},
  {of:p=>p[0]===23,near:[[crossed(FIRS,5.6,11.2,5,.5,.7).geometry(),NEARLEAF]],far:crowned(crossed(FIRS,5.6,11.2,3,.55,.6),[768,256,256,256],[[3,2.5,.4,.6],[6.2,1.6,1.4,.8]])},
  {of:p=>p[0]===4||p[0]===26,near:[[crossed([[512,512,256,256],[768,512,256,256]],2.3,2,4,.6,.8,-.05).geometry(),NEARLEAF]],far:null,reach:.5}];
{const all=[];for(let i=0;i<PROPS.length;i+=7)all.push(PROPS.slice(i,i+7));
 // More forest on the mountains around, only to be seen.
 const beyond=[];for(let i=0;i<2600;i++){const x=(roll()-.5)*2000,z=(roll()-.5)*2000;if(Math.max(Math.abs(x),Math.abs(z))<505)continue;const u=(x+2000)/40,v=(z+2000)/40,a=u|0,b=v|0,q=N1*N1+a*101+b,h=(LAND[q]*(1-u+a)+LAND[q+101]*(u-a))*(1-v+b)+(LAND[q+1]*(1-u+a)+LAND[q+102]*(u-a))*(v-b);if(h>4)beyond.push([roll()<.6?23:3,x,h-.8,z,roll()*360,-1,roll()*1000|0])}
 for(const s of PLANT){s.list=all.filter(s.of);const make=(g,m,n,shadow)=>{const i=new T.InstancedMesh(g,m,n);i.count=0;i.frustumCulled=false;i.castShadow=shadow;i.receiveShadow=false;i.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(i);return i};
  s.meshes=s.near.map(([g,m])=>make(g,m,Math.min(s.list.length,s.far?130:420),true));if(s.far){s.beyond=beyond.filter(s.of);s.farMesh=make(s.far,FARLEAF,s.list.length+s.beyond.length,false)}
  const place=p=>{const v=p[6]/1000,k=p[0]===4?.62+v*.3:p[0]===23?.7+v*.75:.8+v*.5;return new T.Matrix4().compose(new T.Vector3(p[1],p[2],-p[3]),new T.Quaternion().setFromAxisAngle(UP,p[4]*.0175+v*6),new T.Vector3(k,k*(.92+(p[6]%7)*.03),k))};
  s.at=s.list.map(place);s.out=(s.beyond??[]).map(place);const c=new T.Color;s.tone=s.list.map(p=>{const a=(p[6]*7%100)/100;return c.setRGB(.82+a*.3,.86+a*.2,.8+a*.1).clone()})}}
function updatePlants(x,z,flying){for(const s of PLANT){let n=0,f=0;const near=(s.far?(flying?0:Q().trees):Q().far*s.reach),max=s.meshes[0].instanceMatrix.count;
  s.list.forEach((p,i)=>{const d=(p[1]-x)**2+(p[3]-z)**2;if(d<near*near&&n<max){for(const m of s.meshes){m.setMatrixAt(n,s.at[i]);m.setColorAt(n,s.tone[i])}n++}else if(s.far){s.farMesh.setMatrixAt(f,s.at[i]);s.farMesh.setColorAt(f++,s.tone[i])}});
  if(s.far){for(const m of s.out){s.farMesh.setMatrixAt(f,m);s.farMesh.setColorAt(f++,ONE_)}s.farMesh.count=f;s.farMesh.instanceMatrix.needsUpdate=s.farMesh.instanceColor.needsUpdate=true}
  for(const m of s.meshes){m.count=n;m.visible=n>0;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}}}
const ONE_=new T.Color(.9,.95,.88);
// Flat places without grass: every wide floor outside.
const FLOORS=[];for(let i=0;i<BOXES.length;i+=BS){const w=Math.min(BOXES[i+3]-BOXES[i],BOXES[i+5]-BOXES[i+2]);if(w>3&&BOXES[i+8]!==ARENA&&!BOXES[i+9]&&BOXES[i+1]<heightAt(FRAMES[BOXES[i+10]*4],FRAMES[BOXES[i+10]*4+1])+.3)FLOORS.push(i)}
const floorCells=new Map;for(const i of FLOORS){const f=BOXES[i+10]*4,X=FRAMES[f],Z=FRAMES[f+1],C=FRAMES[f+2],N=FRAMES[f+3],cx=(BOXES[i]+BOXES[i+3])/2,cz=(BOXES[i+2]+BOXES[i+5])/2,hx=(BOXES[i+3]-BOXES[i])/2,hz=(BOXES[i+5]-BOXES[i+2])/2,wx=X+cx*C+cz*N,wz=Z-cx*N+cz*C,r=Math.hypot(hx,hz);
  for(let a=Math.floor((wx-r)/20);a<=(wx+r)/20;a++)for(let b=Math.floor((wz-r)/20);b<=(wz+r)/20;b++){const k=a*1000+b;floorCells.has(k)?floorCells.get(k).push(i):floorCells.set(k,[i])}}
/** 0 on bare ground, 1 on grass. */
function grassAt(x,z){const h=heightAt(x,z);if(h<2.7||roadAt(x,z)<.7||roadAt(x,z,3)<.1)return 0;const l=floorCells.get(Math.floor(x/20)*1000+Math.floor(z/20));
  if(l)for(const i of l){const f=BOXES[i+10]*4,a=x-FRAMES[f],b=z-FRAMES[f+1],px=a*FRAMES[f+2]-b*FRAMES[f+3],pz=a*FRAMES[f+3]+b*FRAMES[f+2];if(px>BOXES[i]-.2&&px<BOXES[i+3]+.2&&pz>BOXES[i+2]-.2&&pz<BOXES[i+5]+.2)return BOXES[i+6]===1?1:0}
  return 1}
const tufts=[0,1].map(k=>{const l=crossed([[0,768+0,512,256].map((v,i)=>i===0?k*512:v)],1.0,.42,3,.62,.12,-.03),m=new T.InstancedMesh(l.geometry(),GRASSLEAF,4200);m.count=0;m.frustumCulled=false;m.receiveShadow=true;m.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(m);return m});
const hash2=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)};
function updateGrass(x,z){const R=Q().grass,S=.8,n=[0,0];if(R)for(let i=Math.floor((x-R)/S);i<=(x+R)/S;i++)for(let j=Math.floor((z-R)/S);j<=(z+R)/S;j++){const a=hash2(i,j),b=hash2(j,i+7),px=(i+a)*S,pz=(j+b)*S,d=Math.hypot(px-x,pz-z);if(d>R)continue;
    // Thick patches and bare ones.
    const patch=hash2(Math.floor(px/7),Math.floor(pz/7))*.5+Math.sin(px*.16)*Math.sin(pz*.13)*.3+.42;if(a*.8>patch||!grassAt(px,pz))continue;const k=hash2(Math.floor(px/26),Math.floor(pz/26)+3)>.62?1:0;if(n[k]>=4200)continue;
    const g=heightAt(px,pz),size=(.5+b*.8)*Math.min(1,(R-d)/(R*.3));tufts[k].setMatrixAt(n[k]++,M4.compose(AT.set(px,g,-pz),QT.setFromAxisAngle(UP,a*6.28),SIZE.set(size,size*(.75+a*.6),size)))}
  tufts.forEach((m,k)=>{m.count=n[k];m.visible=n[k]>0;m.instanceMatrix.needsUpdate=true})}


// ---------- Map picture, for the small and the large map ----------
const MAPSIDE=1024,MAPSPAN=1040,mapPicture=document.createElement('canvas');mapPicture.width=mapPicture.height=MAPSIDE;
{const p=mapPicture.getContext('2d'),X=x=>(x/MAPSPAN+.5)*MAPSIDE,Y=z=>(.5-z/MAPSPAN)*MAPSIDE,K=MAPSIDE/MAPSPAN,im=p.createImageData(MAPSIDE,MAPSIDE),d=im.data;
 for(let j=0;j<MAPSIDE;j++)for(let i=0;i<MAPSIDE;i++){const x=(i/MAPSIDE-.5)*MAPSPAN,z=(.5-j/MAPSIDE)*MAPSPAN,h=heightAt(x,z),l=1+(heightAt(x-3,z+3)-h)*.09*-1,n=(hash2(i,j)-.5)*9;let c;
   if(h<0)c=[44+h*2,62+h*2,70+h*1.5];else if(h<2.5)c=[142,132,106];else c=[74+h*.7,82+h*.55,58+h*.55];
   const f=h<0?1:Math.max(.55,Math.min(1.5,l)),k=(j*MAPSIDE+i)*4;d[k]=c[0]*f+n;d[k+1]=c[1]*f+n;d[k+2]=c[2]*f+n;d[k+3]=255}
 p.putImageData(im,0,0);
 p.fillStyle='#2c3a26c0';for(let i=0;i<PROPS.length;i+=7)if(PROPS[i]===3||PROPS[i]===23){p.beginPath();p.arc(X(PROPS[i+1]),Y(PROPS[i+3]),PROPS[i]===3?3.4:2.5,0,7);p.fill()}
 p.lineCap=p.lineJoin='round';for(const pass of[0,1])for(const r of ROADS){p.strokeStyle=r.dirt?(pass?'#8d7c5e':'#5d5240'):(pass?'#a3a39c':'#34373a');p.lineWidth=(r.w+(pass?0:3))*K;p.beginPath();for(let i=0;i<r.p.length;i+=2)p.lineTo(X(r.p[i]),Y(r.p[i+1]));p.stroke()}
 const draw=(b,i,f,c,grow=0)=>{f*=4;const a=FRAMES[f],z=FRAMES[f+1],C=FRAMES[f+2],N=FRAMES[f+3];p.fillStyle=c;p.beginPath();for(const [u,v] of[[b[i]-grow,b[i+2]-grow],[b[i+3]+grow,b[i+2]-grow],[b[i+3]+grow,b[i+5]+grow],[b[i]-grow,b[i+5]+grow]])p.lineTo(X(a+u*C+v*N),Y(z-u*N+v*C));p.fill()};
 for(const i of FLOORS)draw(BOXES,i,BOXES[i+10],{0:'#77797a',1:'#5c6a48',2:'#7d7869',18:'#8d8a84',19:'#4c4f52',22:'#7a766c'}[BOXES[i+6]]??'#74746f');
 for(let i=0;i<BOXES.length;i+=BS)if(BOXES[i+8]!==ARENA&&BOXES[i+6]===16&&BOXES[i+3]-BOXES[i]>3)draw(BOXES,i,BOXES[i+10],'#8a5a48');
 for(let i=0;i<SHELLS.length;i+=11)draw(SHELLS,i,SHELLS[i+10],'#17191bb0',1.6);
 for(let i=0;i<SHELLS.length;i+=11){const g=Math.min(225,150+(SHELLS[i+4]-SHELLS[i+1])*2.4)|0;draw(SHELLS,i,SHELLS[i+10],`rgb(${g},${g-4},${g-12})`)}
 for(let i=0;i<SHAPES.length;i+=11)if(SHAPES[i]!==3&&SHAPES[i]!==1&&SHAPES[i+7]>2.2){p.fillStyle='#17191b';p.beginPath();p.arc(X(SHAPES[i+1]),Y(SHAPES[i+3]),(SHAPES[i+7]+1)*K,0,7);p.fill();p.fillStyle='#b9b7af';p.beginPath();p.arc(X(SHAPES[i+1]),Y(SHAPES[i+3]),SHAPES[i+7]*K,0,7);p.fill()}}

