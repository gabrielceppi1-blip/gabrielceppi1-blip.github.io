'use strict';
/* ================= Affichage 3D de la ville ================= */
THREE.ColorManagement.legacyMode = false;
const cv = document.getElementById('cv'), ov = document.getElementById('ov'), ox = ov.getContext('2d'), APP = document.getElementById('app');
const RD = {
  W: 0, H: 0, dpr: 1, dmax: 2, ox: 0, oy: 0, cam: { x: 24, y: 24, z: 1, rot: Math.PI / 4 }, mode: { k: 'view' }, bubbles: [], sales: [],
  pops: new Map(), rise: new Map(), drops: new Map(), shake: null, sel: null, hint: null, t: 0, pinch: false, anim: null, cars: [], parts: [], night: -1, nv: 0, dirty: true, shadowT: 0
};
const ZMIN = .3, ZMAX = 3.4, _c0 = new THREE.Color(), SEA_Y0 = -.28;
/* ombre douce au pied des murs : les façades s'assombrissent près du sol */
(function wallAO() {
  const V = '\nvarying float vAoY;varying float vAoN;\n', vb = '#include <project_vertex>\n{vec4 aw=vec4(transformed,1.);vec3 an=objectNormal;\n#ifdef USE_INSTANCING\naw=instanceMatrix*aw;an=mat3(instanceMatrix)*an;\n#endif\naw=modelMatrix*aw;vAoY=aw.y;vAoN=normalize(mat3(modelMatrix)*an).y;}';
  const fb = '{float aw=1.-abs(vAoN);aw*=aw;float ao=mix(1.,mix(.42,1.,smoothstep(0.,.42,vAoY)),aw);reflectedLight.indirectDiffuse*=ao;reflectedLight.directDiffuse*=mix(1.,ao,.55);}\n#include <aomap_fragment>';
  for (const k of ['lambert', 'phong', 'standard', 'physical']) {
    const L = THREE.ShaderLib[k]; if (!L) continue;
    L.vertexShader = V + L.vertexShader.replace('#include <project_vertex>', vb);
    L.fragmentShader = V + L.fragmentShader.replace('#include <aomap_fragment>', fb);
  }
})();
const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' });
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
MAXANI = Math.min(8, renderer.capabilities.getMaxAnisotropy());
const scene = new THREE.Scene();
scene.background = new THREE.Color('#9fd3f5'); scene.fog = new THREE.Fog('#9fd3f5', 80, 220);
const camera = new THREE.PerspectiveCamera(30, 1, .3, 700);
const hemi = new THREE.HemisphereLight('#c4dcf5', '#7d7a62', .52); scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff1dc', 1.75); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03;
scene.add(sun, sun.target);
const SUN_DIR = new THREE.Vector3(-.56, .8, .74).normalize();

/* ---------- caméra ---------- */
function updCam() {
  const c = RD.cam; c.z = clamp(c.z, ZMIN, ZMAX);
  c.x = clamp(c.x, -2, N + 2); c.y = clamp(c.y, -2, N + 2);
  const dist = 34 / c.z, el = (c.z <= 2.2 ? lerp(60, 38, Math.pow((c.z - ZMIN) / (2.2 - ZMIN), 1.5)) : lerp(38, 12, Math.pow((c.z - 2.2) / (ZMAX - 2.2), .8))) * DEG;
  RD.el = el;
  camera.position.set(c.x + Math.sin(c.rot) * Math.cos(el) * dist, Math.sin(el) * dist, c.y + Math.cos(c.rot) * Math.cos(el) * dist);
  camera.lookAt(c.x, el < .5 ? (.5 - el) * 1.6 : 0, c.y);
  camera.near = Math.max(.3, dist * .1); camera.far = dist * 8 + 1000; camera.updateProjectionMatrix();
  scene.fog.near = dist * 2 + 25; scene.fog.far = dist * 4 + 430; if (SKY.m) { SKY.m.position.copy(camera.position); }
  // l'ombre suit la vue, par petits sauts : on ne recalcule les ombres que si la zone couverte change (plus fluide quand on se déplace)
  const r = Math.ceil((dist * .62 + 9) / 3) * 3, sx = Math.round(c.x / 2) * 2, sy = Math.round(c.y / 2) * 2, sc = sun.shadow.camera;
  if (r !== RD.shR || sx !== RD.shX || sy !== RD.shY) {
    RD.shR = r; RD.shX = sx; RD.shY = sy;
    sun.target.position.set(sx, 0, sy); sun.position.copy(sun.target.position).addScaledVector(SUN_DIR, 90);
    sc.left = -r; sc.right = r; sc.top = r; sc.bottom = -r; sc.near = 20; sc.far = 200; sc.updateProjectionMatrix();
    RD.dirty = true;
  }
}
const updScale = updCam;
function focusTile(x, y, z) { const c = RD.cam; RD.anim = { fx: c.x, fy: c.y, fz: c.z, tx: x, ty: y, tz: z || c.z, t0: performance.now(), d: 500 }; }
function resize() {
  const r = APP.getBoundingClientRect();
  RD.dpr = Math.min(window.devicePixelRatio || 1, RD.dmax);
  RD.W = Math.max(1, Math.round(r.width)); RD.H = Math.max(1, Math.round(r.height)); RD.ox = r.left; RD.oy = r.top;
  renderer.setPixelRatio(RD.dpr); renderer.setSize(RD.W, RD.H, false);
  cv.style.width = ov.style.width = RD.W + 'px'; cv.style.height = ov.style.height = RD.H + 'px';
  ov.width = Math.round(RD.W * RD.dpr); ov.height = Math.round(RD.H * RD.dpr);
  camera.aspect = RD.W / RD.H; updCam(); postSize();
}
const _ray = new THREE.Raycaster(), _nd = new THREE.Vector2(), _pl = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), _hit = new THREE.Vector3(), _pv = new THREE.Vector3();
function rayAt(sx, sy) { _nd.set(sx / RD.W * 2 - 1, -(sy / RD.H) * 2 + 1); _ray.setFromCamera(_nd, camera); return _ray; }
function groundAt(sx, sy) {
  const r = rayAt(sx, sy).ray, p = r.intersectPlane(_pl, _hit), mx = 34 / RD.cam.z * 4;
  if (p && p.distanceTo(r.origin) < mx) return [p.x, p.z];
  const dx = r.direction.x, dz = r.direction.z, l = Math.hypot(dx, dz) || 1; // vers l'horizon : point lointain
  return [r.origin.x + dx / l * mx, r.origin.z + dz / l * mx];
}
function s2t(sx, sy) { const [x, z] = groundAt(sx, sy); return [Math.floor(x), Math.floor(z)]; }
function toScreen(x, y, h) { _pv.set(x, h || 0, y).project(camera); return [(_pv.x + 1) / 2 * RD.W, (1 - _pv.y) / 2 * RD.H, _pv.z]; }
function nightness() {
  const m = G && G.set.night;
  if (m === 'jour') return 0; if (m === 'nuit') return 1;
  const d = new Date(), h = m === 'ville' && !W.visit ? clkH() : d.getHours() + d.getMinutes() / 60;
  if (h >= 20.5 || h < 6) return 1;
  if (h >= 18.5) return (h - 18.5) / 2;
  if (h < 7.5) return 1 - (h - 6) / 1.5;
  return 0;
}

/* reflets : un petit ciel flouté sert de lumière d'ambiance et se reflète dans les vitres et les toits */
const ENV = { n: -1 };
function envUpdate(n, ss) {
  if (Math.abs(n - ENV.n) < .04 && ENV.rt) return; ENV.n = n;
  if (!ENV.sc) {
    ENV.pm = new THREE.PMREMGenerator(renderer); ENV.sc = new THREE.Scene();
    ENV.mat = new THREE.ShaderMaterial({
      side: THREE.BackSide, depthWrite: false, depthTest: false,
      uniforms: { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, gnd: { value: new THREE.Color() }, sunC: { value: new THREE.Color() }, sunD: { value: SUN_DIR.clone() } },
      vertexShader: 'varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader: 'uniform vec3 top;uniform vec3 hor;uniform vec3 gnd;uniform vec3 sunC;uniform vec3 sunD;varying vec3 vD;void main(){vec3 d=normalize(vD);vec3 c=d.y>0.?mix(hor,top,pow(d.y,.55)):mix(hor*.6,gnd,smoothstep(0.,.25,-d.y));float s=max(dot(d,normalize(sunD)),0.);c+=sunC*(pow(s,64.)*6.+pow(s,6.)*.35);gl_FragColor=vec4(c,1.);}'
    });
    ENV.sc.add(new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), ENV.mat));
  }
  const U = ENV.mat.uniforms, k = lerp(1, .32, n);
  U.top.value.set('#5d93cf').lerp(_c0.set('#20284a'), n).multiplyScalar(1.15 * k);
  U.hor.value.set('#d3e2ee').lerp(_c0.set('#ffb98a'), ss * .5).lerp(_c0.set('#2a3352'), n).multiplyScalar(1.1 * k);
  U.gnd.value.set('#57533f').multiplyScalar(.75 * k);
  U.sunC.value.set(ss > .2 ? '#ff9a50' : '#fff0d0').multiplyScalar(1 - n);
  const rt = ENV.pm.fromScene(ENV.sc, 0, .1, 100);
  if (ENV.rt) ENV.rt.dispose(); ENV.rt = rt; scene.environment = rt.texture;
}
/* ---------- l'île, la mer, le sol ---------- */
/* ciel : dégradé, couleurs du coucher de soleil, étoiles la nuit */
const SKY = {};
(function sky() {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color('#3b8fe0') }, hor: { value: new THREE.Color('#bfe4fb') }, sunC: { value: new THREE.Color('#fff2cc') }, sunD: { value: SUN_DIR.clone() }, n: { value: 0 } },
    vertexShader: 'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'uniform vec3 top;uniform vec3 hor;uniform vec3 sunC;uniform vec3 sunD;uniform float n;varying vec3 vD;float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,45.164)))*43758.5453);}void main(){float y=max(vD.y,0.);vec3 c=mix(hor,top,pow(smoothstep(.015,1.,y),.8));float s=max(dot(vD,normalize(sunD)),0.);c+=sunC*(pow(s,600.)*1.5+pow(s,12.)*.25)*(1.-n*.8);if(vD.y<0.)c=hor;vec3 q=floor(vD*260.);float st=step(.9975,h(q))*n*smoothstep(.05,.3,vD.y);c+=vec3(st);gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n}'
  });
  SKY.m = new THREE.Mesh(new THREE.SphereGeometry(500, 32, 16), mat); SKY.m.renderOrder = -10; SKY.m.frustumCulled = false; scene.add(SKY.m); SKY.mat = mat;
  // nuages : des boules douces qui avancent avec le vent
  const c = mkCanvas(256, 128), g = c.getContext('2d'), r = rng(7);
  for (let i = 0; i < 14; i++) { const x = 40 + r() * 176, y = 64 + (r() - .5) * 30, rad = 22 + r() * 26, gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, 'rgba(255,255,255,.95)'); gr.addColorStop(.6, 'rgba(255,255,255,.6)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 128); }
  const ct = ctex(c); SKY.clouds = [];
  for (let i = 0; i < 18; i++) {
    const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: ct, transparent: true, depthWrite: false, opacity: .8, fog: false }));
    const sc = 9 + r() * 10; m.scale.set(sc * 2, sc, 1); m.position.set(-110 + r() * (N + 220), 20 + r() * 9, -110 + r() * (N + 220)); m.userData.v = .25 + r() * .3; m.renderOrder = 8;
    scene.add(m); SKY.clouds.push(m);
  }
  // ombres des nuages sur la ville
  const sc2 = mkCanvas(256, 256), g2 = sc2.getContext('2d');
  for (let i = 0; i < 9; i++) { const x = r() * 256, y = r() * 256, rad = 25 + r() * 35; for (const dx of [-256, 0, 256]) for (const dy of [-256, 0, 256]) { const gr = g2.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, rad); gr.addColorStop(0, 'rgba(0,0,0,.9)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g2.fillStyle = gr; g2.fillRect(0, 0, 256, 256); } }
  const st = ctex(sc2, true); st.repeat.set(1.2, 1.2);
  SKY.shadow = new THREE.Mesh(new THREE.PlaneGeometry(N + 8, N + 8).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: st, color: '#000', transparent: true, opacity: .16, depthWrite: false }));
  SKY.shadow.position.set(N / 2, .05, N / 2); SKY.shadow.renderOrder = 3; scene.add(SKY.shadow);
})();
/* mer : plus claire près de la plage, vagues, écume, reflets du soleil */
const sea = new THREE.Mesh(new THREE.PlaneGeometry(2600, 2600), new THREE.ShaderMaterial({
  fog: true,
  uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { t: { value: 0 }, n: { value: 0 }, sunD: { value: SUN_DIR.clone() }, dep: { value: null }, dbox: { value: new THREE.Vector3(0, 0, 1) } }]),
  vertexShader: 'varying vec3 vW;varying vec3 vV;\n#include <fog_pars_vertex>\nvoid main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vV=cameraPosition-w.xyz;vec4 mvPosition=viewMatrix*w;gl_Position=projectionMatrix*mvPosition;\n#include <fog_vertex>\n}',
  fragmentShader: 'uniform float t;uniform float n;uniform vec3 sunD;uniform sampler2D dep;uniform vec3 dbox;varying vec3 vW;varying vec3 vV;\n#include <fog_pars_fragment>\nvoid main(){vec2 uv=(vW.xz-dbox.xy)/dbox.z;float d=(uv.x<0.||uv.y<0.||uv.x>1.||uv.y>1.)?6.:texture2D(dep,uv).r*6.;\nfloat amp=.13/(1.+length(vV)*.03);vec2 p=vW.xz;float a1=dot(p,vec2(.83,.55))*.71+t*1.2,a2=dot(p,vec2(-.42,.91))*1.13-t*1.,a3=dot(p,vec2(.97,-.26))*1.73+t*1.5,a4=dot(p,vec2(.21,-.98))*.47+t*.6;\nvec2 g=vec2(.83,.55)*.71*cos(a1)+vec2(-.42,.91)*1.13*cos(a2)*.8+vec2(.97,-.26)*1.73*cos(a3)*.35+vec2(.21,-.98)*.47*cos(a4)*1.3;vec3 nr=normalize(vec3(-g.x*amp,1.,-g.y*amp));float w1=sin(a1)+sin(a2)*.8;\nvec3 shal=vec3(.3,.84,.82),deep=vec3(.1,.42,.66),far=vec3(.12,.36,.56);vec3 c=mix(shal,deep,smoothstep(.25,2.2,d));c=mix(c,far,smoothstep(3.,5.8,d));\nvec3 v=normalize(vV);vec3 h=normalize(normalize(sunD)+v);float sp=pow(max(dot(nr,h),0.),70.);c+=vec3(1.,.95,.8)*sp*(1.-n*.7)*.45;\nfloat fr=pow(1.-max(dot(v,nr),0.),3.);c=mix(c,mix(vec3(.75,.86,.95),vec3(.2,.26,.42),n),fr*.55);\nfloat foam=smoothstep(.72,1.,sin(d*9.-t*1.6+w1*.6)*.5+.5)*(1.-smoothstep(.12,.75,d))+(1.-smoothstep(.03,.1,d))*.8;c=mix(c,vec3(1.),clamp(foam,0.,1.)*.75);\nc=mix(c,vec3(dot(c,vec3(.3,.5,.2)))*vec3(.55,.75,1.25),n*.6);c*=mix(1.,.36,n);c*=c;gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n#include <fog_fragment>\n}'
}));
sea.rotation.x = -Math.PI / 2; sea.position.set(N / 2, SEA_Y0, N / 2); scene.add(sea);
const GB = []; // sol par quartier
(function ground() {
  for (let by = 0; by < NB; by++) for (let bx = 0; bx < NB; bx++) {
    const c = mkCanvas(512, 512), t = ctex(c);
    const me = new THREE.Mesh(new THREE.PlaneGeometry(BS, BS), new LMat({ map: t })); me.rotation.x = -Math.PI / 2; me.position.set(bx * BS + BS / 2, 0, by * BS + BS / 2); me.receiveShadow = true; scene.add(me);
    const gc = mkCanvas(256, 256), gt = ctex(gc);
    const gm = new THREE.Mesh(new THREE.PlaneGeometry(BS, BS), new THREE.MeshBasicMaterial({ map: gt, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0 }));
    gm.rotation.x = -Math.PI / 2; gm.position.set(bx * BS + BS / 2, .012, by * BS + BS / 2); gm.visible = false; gm.renderOrder = 2; scene.add(gm);
    GB.push({ c, t, me, gc, gt, gm, sig: '', glow: false });
  }
})();
function blockSig(bx, by) {
  const own = W.blocks[by * NB + bx] ? 1 : 0; let s = own + (W.visit ? 'v' : 'h');
  if (!own) return s + ':' + [[-1, 0], [1, 0], [0, -1], [0, 1]].map(([a, c]) => ownedBlock(bx + a, by + c) ? 1 : 0).join('');
  for (let y = by * BS - 1; y <= by * BS + BS; y++) { let row = 0; for (let x = bx * BS - 1; x <= bx * BS + BS; x++) row = row * 2 + (groundRoadAt(x, y) ? 1 : 0); s += '.' + row.toString(36); }
  return s;
}
function ownedBlock(bx, by) { return bx >= 0 && by >= 0 && bx < NB && by < NB && !!W.blocks[by * NB + bx]; }
function syncGround() {
  for (let by = 0; by < NB; by++) for (let bx = 0; bx < NB; bx++) {
    const B2 = GB[by * NB + bx], sg = blockSig(bx, by);
    if (sg === B2.sig) continue;
    B2.sig = sg; drawGroundBlock(B2.c, bx, by); B2.t.needsUpdate = true;
    B2.glow = drawGlowBlock(B2.gc, bx, by); B2.gt.needsUpdate = true;
  }
  RD.night = -1;
}

/* ---------- arbres, lampadaires, feux (répétés en masse) ---------- */
const TREES = {};
(function trees() {
  const trunkG = new THREE.CylinderGeometry(.025, .035, .24, 6); trunkG.translate(0, .12, 0);
  const crownG = treeGeo(''), pineG = treeGeo('pin');
  TREES.hi = [crownG, pineG]; TREES.lo = [treeGeo('', 0, 1), treeGeo('pin', 0, 1)]; // arbres légers pour les réglages bas
  const cap = 2600;
  TREES.trunk = new THREE.InstancedMesh(trunkG, lam('#6b4a2f'), cap);
  TREES.crown = new THREE.InstancedMesh(crownG, new LMat({ color: '#ffffff', vertexColors: true, map: leafTex(), alphaTest: .5, side: THREE.DoubleSide }), cap);
  TREES.pine = new THREE.InstancedMesh(pineG, new LMat({ color: '#ffffff', vertexColors: true, map: leafTex('pin'), alphaTest: .5, side: THREE.DoubleSide }), cap);
  for (const k of ['trunk', 'crown', 'pine']) { TREES[k].castShadow = true; TREES[k].receiveShadow = true; TREES[k].count = 0; scene.add(TREES[k]); }
  TREES.crown.setColorAt(0, _c0.set('#fff')); TREES.pine.setColorAt(0, _c0);
  const lampPole = mergeGeos([xform(new THREE.CylinderGeometry(.011, .015, .42, 6), 0, .21, 0), xform(new THREE.BoxGeometry(.13, .012, .012), .06, .42, 0)]);
  TREES.pole = new THREE.InstancedMesh(lampPole, lam('#3a3f47'), 900);
  TREES.head = new THREE.InstancedMesh(xform(new THREE.BoxGeometry(.07, .025, .04), .12, .41, 0), glowMat('#d9d4c0', '#fff4c8'), 900);
  TREES.tl = new THREE.InstancedMesh(mergeGeos([xform(new THREE.CylinderGeometry(.012, .014, .32, 6), 0, .16, 0), xform(new THREE.BoxGeometry(.04, .1, .04), 0, .3, 0)]), lam('#2b2f36'), 400);
  TREES.tlLight = new THREE.InstancedMesh(new THREE.BoxGeometry(.046, .03, .046), new THREE.MeshBasicMaterial({ color: '#ffffff' }), 400);
  TREES.tlLight.setColorAt(0, _c0.set('#fff'));
  for (const k of ['pole', 'head', 'tl', 'tlLight']) { TREES[k].count = 0; TREES[k].castShadow = k === 'pole' || k === 'tl'; scene.add(TREES[k]); }
})();
function syncTrees3D() {
  let nt = 0, nc = 0, np = 0, nl = 0, ntl = 0, nr = 0; const T = TREES, sc = new THREE.Vector3();
  const add = (x, z, s, kind, h) => {
    if (nt >= 2600) return;
    _m4.compose(_v.set(x, 0, z), _q.setFromEuler(_e.set(0, h * 6.28, 0)), sc.set(s, s * (.9 + h * .25), s)); T.trunk.setMatrixAt(nt++, _m4);
    treeCol(h, kind === 'pin', _c0);
    if (kind === 'pin') { T.pine.setMatrixAt(np, _m4); T.pine.setColorAt(np++, _c0); } else { T.crown.setMatrixAt(nc, _m4); T.crown.setColorAt(nc++, _c0); }
  };
  T.tls = [];
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = idx(x, y), own = W.blocks[blockOf(x, y)];
    if (!own) {
      if (isHW(x, y)) continue;
      if (hash2(x, y, 13) < .022 && nr < 300) { const hh = hash2(x, y, 14); rockAt(T.rock, nr++, x + .5, -.03, y + .5, .9 + hh * .8, hh); }
      const hv = hash2(x, y, 1), fa = forestAmt(x + .5, y + .5) * .6 + .025;
      if (hv < fa) { add(x + .3 + hash2(x, y, 6) * .4, y + .3 + hash2(x, y, 7) * .4, .9 + hash2(x, y, 4) * .55, hash2(x, y, 2) < .4 ? 'pin' : '', hash2(x, y, 5)); if (hv < fa * .2) add(x + .15 + hash2(x, y, 8) * .2, y + .75, .7, '', hash2(x, y, 9)); }
      continue;
    }
    if (W.tree[i] && !W.occ[i]) { const v = W.tree[i]; add(x + .5, y + .5, v === 3 ? .8 : 1.05, v === 2 ? 'pin' : '', hash2(x, y, 5)); if (hash2(x, y, 3) < .5) add(x + .22, y + .78, .7, '', hash2(x, y, 8)); }
    if (W.road[i]) for (const p of roadProps(x, y)) {
      if (p.k === 'lampe' && nl < 900) { _m4.compose(_v.set(p.x, 0, p.y), _q.setFromEuler(_e.set(0, p.r, 0)), _one); T.pole.setMatrixAt(nl, _m4); T.head.setMatrixAt(nl++, _m4); }
      else if (p.k === 'feu' && ntl < 400) { _m4.compose(_v.set(p.x, 0, p.y), _q.identity(), _one); T.tl.setMatrixAt(ntl, _m4); _m4.compose(_v.set(p.x, .33, p.y), _q.identity(), _one); T.tlLight.setMatrixAt(ntl, _m4); T.tls.push({ x, y, i: ntl++ }); }
      else if (p.k === 'arbre') add(p.x, p.y, .72, '', hash2(x, y, 11));
    }
  }
  T.trunk.count = nt; T.crown.count = nc; T.pine.count = np; T.rock.count = nr; T.rock.instanceMatrix.needsUpdate = true; if (nr) T.rock.instanceColor.needsUpdate = true; T.pole.count = T.head.count = nl; T.tl.count = T.tlLight.count = ntl;
  for (const k of ['trunk', 'crown', 'pine', 'pole', 'head', 'tl', 'tlLight']) { T[k].instanceMatrix.needsUpdate = true; if (T[k].instanceColor) T[k].instanceColor.needsUpdate = true; }
  RD.dirty = true;
}

/* ---------- bâtiments ---------- */
const BG = new Map(); let bWorld = '';
/* chaque type de bâtiment a sa couleur : on reconnaît tout d'un coup d'œil */
const CATI = { // une couleur par famille : maisons vertes, usines marron, mairie bleue, chaque boutique la sienne
  res: { n: 'Habitation', c: '#16a34a', ic: 'home' }, ind: { n: 'Industrie', c: '#8b5a2b', ic: 'fer' }, com: { n: 'Commerce', c: '#db2777', ic: 'cart' },
  util: { n: 'Service public', c: '#7c3aed', ic: 'elec' }, svc: { n: 'Sécurité et santé', c: '#dc2626', ic: 'feu' }, parc: { n: 'Parc et loisirs', c: '#0d9488', ic: 'land' },
  cult: { n: 'Loisirs et culture', c: '#c026d3', ic: 'music' }, spe: { n: 'Bâtiment spécial', c: '#d97706', ic: 'star' },
  zr: { n: 'Zone résidentielle', c: '#22c55e', ic: 'home' }, zc: { n: 'Zone commerciale', c: '#3b82f6', ic: 'cart' }, zi: { n: 'Zone industrielle', c: '#eab308', ic: 'fer' }
};
const CAT_T = { mairie: { n: 'Mairie', c: '#2563eb', ic: 'star' }, panneau: { n: 'Autres villes', c: '#0284c7', ic: 'globe' } };
function catOfT(t) { const d = BT[t]; if (CAT_T[t]) return CAT_T[t]; const c = CATI[d.cat] || CATI.spe; return d.cat === 'com' && d.col ? { n: c.n, c: d.col, ic: c.ic } : c; }
const SHORT = { maison: 'Maison', mairie: 'Mairie', entrepot: 'Entrepôt', panneau: 'Autres villes', usine: 'Usine', marche: 'Marché', gare: 'Port', centrale: 'Centrale', chateau: 'Château d\'eau', dechets: 'Déchetterie', solaire: 'Solaire', epuration: 'Usine des eaux', tri: 'Tri', pompiers: 'Pompiers', police: 'Police', clinique: 'Clinique', meubles: 'Meubles', mode: 'Mode', electronique: 'Électronique', granderoue: 'Grande roue', tour: 'Tour Lumière', grandparc: 'Grand parc', banc: 'Banc', bosquet: 'Bosquet', jardin: 'Jardin', kiosque: 'Kiosque', statue: 'Statue', fontaine: 'Fontaine', ecole: 'École', cinema: 'Cinéma', musee: 'Musée', stade: 'Stade', aeroport: 'Aéroport' };
const shortName = b => SHORT[b.t] || BT[b.t].n;
const catOf = b => catOfT(b.t);
const FRAME = {};
function frameMat(cat) {
  if (FRAME[cat]) return FRAME[cat];
  if (!FRAME.tex) {
    const c = mkCanvas(128, 128), g = c.getContext('2d');
    g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(0, 0, 128, 128);
    g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 5; g.setLineDash([14, 9]); g.strokeRect(4, 4, 120, 120);
    FRAME.tex = ctex(c);
  }
  return (FRAME[cat] = new THREE.MeshBasicMaterial({ map: FRAME.tex, color: (CATI[cat] || CATI.spe).c, transparent: true, opacity: .75, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
}
function addFrame(g, b) {
  const d = BT[b.t]; if (b.t === 'panneau' || d.z) return;
  const fm = new THREE.Mesh(new THREE.PlaneGeometry(d.w - .06, d.d - .06).rotateX(-Math.PI / 2), frameMat(d.cat));
  fm.position.y = .045; fm.renderOrder = 2; fm.userData.frame = 1; fm.visible = G.set.lbl !== 0; g.add(fm); g.userData.fm = fm;
}
/* ---------- retours de toucher : onde au sol, étincelles, rebond, chute avec poussière et tremblement ---------- */
const RIPS = [0, 1, 2, 3].map(() => { const r = new THREE.Mesh(new THREE.RingGeometry(.84, 1, 48), new THREE.MeshBasicMaterial({ color: '#fff', transparent: true, opacity: 0, depthWrite: false })); r.rotation.x = -Math.PI / 2; r.renderOrder = 5; r.visible = false; r.userData.t0 = 0; scene.add(r); return r; });
let ripN = 0;
function ripple(x, z, size, col, delay) {
  const r = RIPS[ripN++ % RIPS.length]; r.position.set(x, .07, z); r.material.color.set(col || '#ffe46a'); r.userData = { t0: performance.now() + (delay || 0), size }; r.visible = false; RD.dirty = true;
}
function sparks(x, y, z, n, col) {
  for (let i = 0; i < (n || 10); i++) { if (PT3.list.length >= PCAP - 40) return; const a = R() * 6.283, sp = .25 + R() * .45; PT3.list.push({ x: x + Math.cos(a) * .15, y, z: z + Math.sin(a) * .15, k: 'spark', t: 0, life: .55 + R() * .45, vx: Math.cos(a) * sp, vy: .7 + R() * .9, vz: Math.sin(a) * sp, s: .34, s1: .08, c: col || [1, .93, .62] }); }
}
function tapFx(b) { // toucher un bâtiment : il rebondit comme de la gelée, une onde part au sol, quelques étincelles
  const d = BT[b.t], cx = b.x + d.w / 2, cz = b.y + d.d / 2, col = catOf(b).c, h = Math.min(bHeight(b), 3);
  RD.pops.set(b.id, performance.now());
  ripple(cx, cz, Math.max(d.w, d.d) * .72, col); ripple(cx, cz, Math.max(d.w, d.d) * .72, col, 120);
  sparks(cx, h + .1, cz, 14);
  sfx('sel'); vib(8);
}
function dropIn(b, hgt) { RD.drops.set(b.id, { t0: performance.now(), h: hgt || 1.6, hit: 0 }); RD.pops.delete(b.id); sfx('fall'); }
function landFx(b) { // le bâtiment touche le sol : poussière, boum, petite secousse, rebond
  const d = BT[b.t], cx = b.x + d.w / 2, cz = b.y + d.d / 2;
  for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283; fx(cx + Math.cos(a) * (d.w * .55 + .15), .05, cz + Math.sin(a) * (d.d * .55 + .15), 'dust'); }
  ripple(cx, cz, Math.max(d.w, d.d) * .8, '#f4e7c8');
  RD.pops.set(b.id, performance.now()); RD.shake = { t0: performance.now(), a: .05 + .02 * Math.max(d.w, d.d) };
  sfx('thud'); vib(35);
}
const bounceOut = k => k < 1 / 2.75 ? 7.5625 * k * k : k < 2 / 2.75 ? 7.5625 * (k -= 1.5 / 2.75) * k + .75 : k < 2.5 / 2.75 ? 7.5625 * (k -= 2.25 / 2.75) * k + .9375 : 7.5625 * (k -= 2.625 / 2.75) * k + .984375;
const selRing = new THREE.Mesh(new THREE.RingGeometry(.86, 1, 4, 1, Math.PI / 4), new THREE.MeshBasicMaterial({ color: '#ffe46a', transparent: true, opacity: .95, depthWrite: false }));
selRing.rotation.x = -Math.PI / 2; selRing.visible = false; selRing.renderOrder = 4; scene.add(selRing);
function frontRot(b) {
  const d = BT[b.t], cnt = [0, 0, 0, 0]; // +z, +x, -z, -x
  for (let i = 0; i < d.w; i++) { if (groundRoadAt(b.x + i, b.y + d.d)) cnt[0]++; if (groundRoadAt(b.x + i, b.y - 1)) cnt[2]++; }
  for (let j = 0; j < d.d; j++) { if (groundRoadAt(b.x + d.w, b.y + j)) cnt[1]++; if (groundRoadAt(b.x - 1, b.y + j)) cnt[3]++; }
  let best = 0; for (let k = 1; k < 4; k++) if (cnt[k] > cnt[best]) best = k;
  if (d.w !== d.d && (best === 1 || best === 3)) best = cnt[0] >= cnt[2] ? 0 : 2;
  return [0, Math.PI / 2, Math.PI, -Math.PI / 2][best];
}
function syncBuildings() {
  const tag = W.visit ? 'v' + (W.visit.uid || W.visit.name) : 'h';
  if (tag !== bWorld) { for (const [, e] of BG) scene.remove(e.g); BG.clear(); bWorld = tag; }
  const seen = new Set();
  for (const b of W.bld) {
    seen.add(b.id);
    const key = modelKey(b), rot = frontRot(b), e = BG.get(b.id);
    if (e) e.b = b;
    if (e && e.key === key && e.x === b.x && e.y === b.y && e.rot === rot) continue;
    if (e) scene.remove(e.g);
    const g = buildModel(b), d = BT[b.t];
    g.position.set(b.x + d.w / 2, 0, b.y + d.d / 2); g.rotation.y = rot; g.userData.bid = b.id;
    addFrame(g, b); scene.add(g); BG.set(b.id, { g, key, x: b.x, y: b.y, rot, b });
    if (e && e.key === 'zsite' && key !== 'zsite') { RD.rise.set(b.id, performance.now()); RD.pops.delete(b.id); }
    else if (e && e.key.startsWith('site') && !key.startsWith('site')) { RD.rise.set(b.id, performance.now()); RD.pops.delete(b.id); confetti(g.position.x, g.userData.h * .9 + .3, g.position.z, 46); }
    else if (e) RD.pops.set(b.id, performance.now());
    RD.dirty = true;
  }
  for (const [id, e] of BG) if (!seen.has(id)) { scene.remove(e.g); BG.delete(id); RD.dirty = true; }
}
/* ---------- quartiers fusionnés : les petits bâtiments des zones dessinés d'un seul coup par quartier
   (des centaines de maisons sans ralentir le téléphone) ---------- */
const ZCH = new Map(); let zchN = 0;
function zoneChunks() {
  const by = new Map(), t0 = performance.now();
  for (const [id, e] of BG) {
    const b = e.b; if (!b || !BT[b.t] || !BT[b.t].z) continue;
    if (e.key === 'zsite' || RD.pops.has(id) || RD.rise.has(id)) { e.g.visible = true; continue; }
    const k = blockOf(b.x, b.y); let L = by.get(k); if (!L) by.set(k, L = []); L.push(e);
  }
  const todo = [];
  for (const k of new Set([...by.keys(), ...ZCH.keys()])) {
    const L = (by.get(k) || []).sort((a, c) => a.b.id - c.b.id), sig = L.map(e => e.b.id + ':' + e.key + ':' + e.rot).join(','), c = ZCH.get(k);
    if (c && c.sig === sig) { for (const e of L) e.g.visible = false; c.pend = 0; continue; }
    for (const e of L) e.g.visible = !(c && c.ids.get(e.b.id) === e.key);
    // urgent : un bâtiment du bloc a disparu ou changé (sinon on verrait l'ancien) ; sinon on attend que ça se calme
    let urgent = !c; if (c) for (const [id, key] of c.ids) { const e = BG.get(id); if (!e || e.key !== key) { urgent = true; break; } }
    if (!urgent) { if (!c.pend) c.pend = t0; if (t0 - c.pend < 1200) continue; }
    todo.push({ k, L, sig, c, p: c ? (urgent ? 1 : 2) : 0 });
  }
  todo.sort((a, b) => a.p - b.p);
  let n = 0; zchN = todo.length > 1 ? -1 : zchN; // encore du travail : on continue à l'image suivante
  for (const { k, L, sig, c } of todo) {
    if (n && performance.now() - t0 > 6) break; n++;
    if (c) for (const m of c.meshes) { scene.remove(m); m.geometry.dispose(); }
    if (!L.length) { ZCH.delete(k); continue; }
    const nc = { sig, meshes: [], ids: new Map(), pend: 0 }, bk = new Map();
    for (const e of L) {
      e.g.updateMatrixWorld(true);
      e.g.traverse(o => { if (!o.isMesh || o.userData.frame) return; let a = bk.get(o.material); if (!a) bk.set(o.material, a = { list: [], cs: o.castShadow }); a.list.push(o.geometry.clone().applyMatrix4(o.matrixWorld)); });
      e.g.visible = false; nc.ids.set(e.b.id, e.key);
    }
    for (const [mat, a] of bk) { const m = new THREE.Mesh(mergeGeos(a.list), mat); m.castShadow = a.cs; m.receiveShadow = true; scene.add(m); nc.meshes.push(m); a.list.forEach(g => g.dispose()); }
    ZCH.set(k, nc); RD.dirty = true;
  }
}
function bHeight(b) { const e = BG.get(b.id); return e ? e.g.userData.h : 1; }

/* ---------- fumées, vapeur, poussière, phares ---------- */
const PCAP = 700, PT3 = { list: [] };
(function parts() {
  const g = new THREE.BufferGeometry();
  for (const [k, n] of [['position', 3], ['size', 1], ['alpha', 1], ['col', 3]]) g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(PCAP * n), n).setUsage(THREE.DynamicDrawUsage));
  const mat = new THREE.ShaderMaterial({
    uniforms: { map: { value: softDot() }, scale: { value: 400 } }, transparent: true, depthWrite: false,
    vertexShader: 'attribute float size;attribute float alpha;attribute vec3 col;varying float vA;varying vec3 vC;uniform float scale;void main(){vA=alpha;vC=col;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=size*scale/-mv.z;gl_Position=projectionMatrix*mv;}',
    fragmentShader: 'uniform sampler2D map;varying float vA;varying vec3 vC;void main(){vec4 t=texture2D(map,gl_PointCoord);gl_FragColor=vec4(vC,t.a*vA);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n}'
  });
  PT3.pts = new THREE.Points(g, mat); PT3.pts.frustumCulled = false; PT3.pts.renderOrder = 6; scene.add(PT3.pts);
})();
function fx(x, y, z, k) {
  if (PT3.list.length >= PCAP - 200) return;
  const smoke = k === 'smoke', dust = k === 'dust';
  PT3.list.push({ x, y, z, k, t: 0, life: dust ? 1 : smoke ? 3.4 : 4, vx: (R() - .5) * .08 + (dust ? 0 : .1), vy: dust ? .25 : smoke ? .32 : .42, vz: (R() - .5) * .08 + (dust ? 0 : -.05), s: dust ? .35 : smoke ? .45 : .8, s1: dust ? .7 : smoke ? 1.5 : 2.6 });
}
const CONF_C = [[1, .23, .3], [1, .78, .12], [.2, .78, .35], [.18, .55, 1], [.7, .35, 1], [1, .5, .15]];
function confetti(x, y, z, n) {
  for (let i = 0; i < (n || 40); i++) { if (PT3.list.length >= PCAP - 40) return; const a = R() * 6.283, sp = .5 + R() * 1.3; PT3.list.push({ x, y, z, k: 'conf', t: 0, life: 1.5 + R() * .9, vx: Math.cos(a) * sp, vy: 1.8 + R() * 1.8, vz: Math.sin(a) * sp, s: .3, s1: .22, c: CONF_C[i % 6] }); }
}
function siteProg(b) {
  const t = now();
  if (b.up) { const s0 = b.up.s || b.up.e - 6e4; return Math.max(0, Math.min(1, (t - s0) / Math.max(1, b.up.e - s0))); }
  if (b.bt) return Math.max(0, Math.min(1, 1 - (b.bt - t) / 2500));
  return 1;
}
function puff(x, y, z, kind) { fx(x, .3, y, kind || 'smoke'); } // compatibilité
const GLOWS = [];
function stepParts(dt) {
  const L = PT3.list = PT3.list.filter(p => (p.t += dt) < p.life), g = PT3.pts.geometry, P = g.attributes.position.array, S = g.attributes.size.array, A = g.attributes.alpha.array, C = g.attributes.col.array, nt = RD.nv;
  let i = 0;
  for (const p of L) {
    if (p.k === 'conf') { p.vy -= 4.2 * dt; p.vx *= .98; p.vz *= .98; if (p.y < .05) { p.y = .05; p.vy = 0; p.vx = p.vz = 0; } }
    p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; const k = p.t / p.life;
    P[i * 3] = p.x; P[i * 3 + 1] = p.y; P[i * 3 + 2] = p.z; S[i] = lerp(p.s, p.s1, k);
    A[i] = p.k === 'conf' ? Math.min(1, (1 - k) * 4) : p.k === 'spark' ? (1 - k) * (1 - k) : (p.k === 'dust' ? .5 : p.k === 'smoke' ? .45 : .42) * Math.sin(Math.min(1, k * 1.3) * Math.PI) * (1 - k * .3);
    const c = p.c ? p.c : p.k === 'dust' ? [.72, .6, .45] : p.k === 'smoke' ? [lerp(.5, .2, nt), lerp(.5, .22, nt), lerp(.53, .3, nt)] : [lerp(.95, .3, nt), lerp(.95, .33, nt), lerp(.97, .42, nt)];
    C[i * 3] = c[0] * c[0]; C[i * 3 + 1] = c[1] * c[1]; C[i * 3 + 2] = c[2] * c[2]; i++; // couleurs en lumière réelle
  }
  for (const q of GLOWS) { if (i >= PCAP) break; P[i * 3] = q[0]; P[i * 3 + 1] = q[1]; P[i * 3 + 2] = q[2]; S[i] = q[3]; A[i] = q[4]; C[i * 3] = q[5]; C[i * 3 + 1] = q[6]; C[i * 3 + 2] = q[7]; i++; }
  g.setDrawRange(0, i);
  for (const a of ['position', 'size', 'alpha', 'col']) g.attributes[a].needsUpdate = true;
}

/* ---------- circulation ---------- */
const DIRS = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const KINDS = ['berline', 'citadine', 'suv', 'utilitaire', 'taxi', 'bus', 'camion', 'police', 'pompiers', 'ambulance', 'poubelle'];
const BODY_COL = { taxi: ['#f2c230'], bus: ['#2f6db3', '#3f8f4a', '#e8e8e8'], camion: ['#e8e8e8', '#2f6db3', '#c8352e'], police: ['#f2f2f2'], pompiers: ['#c8352e'], ambulance: ['#f2f2f2'], poubelle: ['#e8e8e8'], utilitaire: ['#f2f2f2', '#e8e8e8', '#b8bdc4', '#2f6db3'] };
const TR = { cars: [], peds: [], ver: -1, M: {}, roads: [], want: 0, wantT: 0, svc: {} };
const CAPV = 230;
(function vehicles() {
  const cap = CAPV;
  for (const k of KINDS) {
    const vg = vehGeo(k), body = new THREE.InstancedMesh(vg.b, TR.paint || (TR.paint = new LMat({ color: '#ffffff', roughness: .32, metalness: .25, envMapIntensity: 1.4 })), cap), det = new THREE.InstancedMesh(vg.d, new LMat({ vertexColors: true, roughness: .7 }), cap);
    const gl = new THREE.InstancedMesh(vg.g, TR.glassM || (TR.glassM = new LMat({ color: '#2a3440', roughness: .06, metalness: .1, envMapIntensity: 2 })), cap);
    const lt = new THREE.InstancedMesh(vg.l, new THREE.MeshBasicMaterial({ vertexColors: true }), cap);
    body.setColorAt(0, _c0.set('#fff')); for (const m of [body, det, lt, gl]) { m.count = 0; m.frustumCulled = false; scene.add(m); }
    TR.M[k] = { body, det, lt, gl, L: vg.L, W: vg.W };
  }
  const sh = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: softDot(), color: '#000', transparent: true, opacity: .42, depthWrite: false }), 460);
  sh.count = 0; sh.frustumCulled = false; sh.renderOrder = 1; scene.add(sh); TR.shadow = sh;
  TR.beacon = new THREE.InstancedMesh(new THREE.BoxGeometry(.05, .025, .1), new THREE.MeshBasicMaterial({ color: '#fff' }), 60); TR.beacon.setColorAt(0, _c0.set('#fff')); TR.beacon.count = 0; TR.beacon.frustumCulled = false; scene.add(TR.beacon);
  const pb = mergeGeos([xform(new THREE.CylinderGeometry(.017, .02, .1, 6), 0, .1, 0), xform(new THREE.CylinderGeometry(.008, .008, .06, 4), 0, .03, -.008), xform(new THREE.CylinderGeometry(.008, .008, .06, 4), 0, .03, .008)]);
  TR.pb = new THREE.InstancedMesh(pb, new LMat({ color: '#fff' }), 200); TR.ph = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.018, 0).translate(0, .17, 0), lam('#e0b48f'), 200);
  TR.pb.setColorAt(0, _c0.set('#fff'));
  for (const m of [TR.pb, TR.ph]) { m.count = 0; m.frustumCulled = false; scene.add(m); }
})();
function roadT(x, y) { return inMap(x, y) && W.road[idx(x, y)] && W.blocks[blockOf(x, y)]; }
function roadNb(x, y) { let n = 0; for (const [a, b] of DIRS) if (roadT(x + a, y + b)) n++; return n; }
const RT = (d, k) => [-DIRS[d][1] * k, DIRS[d][0] * k]; // à droite du sens de marche
function chooseOut(x, y, din) {
  const opts = [];
  for (let d = 0; d < 4; d++) { if (d === (din + 2) % 4) continue; if (roadT(x + DIRS[d][0], y + DIRS[d][1])) { opts.push(d); if (d === din) opts.push(d, d); } }
  return opts.length ? pick(opts) : (din + 2) % 4;
}
function pathPt(o, lane, t, out) {
  const cx = o.x + .5, cy = o.y + .5, di = DIRS[o.din], dd = DIRS[o.dout], ri = RT(o.din, lane), ro = RT(o.dout, lane);
  const p0x = cx - di[0] * .5 + ri[0], p0y = cy - di[1] * .5 + ri[1], p2x = cx + dd[0] * .5 + ro[0], p2y = cy + dd[1] * .5 + ro[1];
  let p1x, p1y;
  if (o.dout === o.din) { p1x = (p0x + p2x) / 2; p1y = (p0y + p2y) / 2; }
  else if (o.dout === (o.din + 2) % 4) { p1x = cx + di[0] * .45; p1y = cy + di[1] * .45; }
  else { p1x = cx + ri[0] + ro[0]; p1y = cy + ri[1] + ro[1]; }
  const u = 1 - t;
  out[0] = u * u * p0x + 2 * u * t * p1x + t * t * p2x; out[1] = u * u * p0y + 2 * u * t * p1y + t * t * p2y;
  out[2] = Math.atan2(-(2 * u * (p1y - p0y) + 2 * t * (p2y - p1y)), 2 * u * (p1x - p0x) + 2 * t * (p2x - p1x));
  return out;
}
const segLen = o => o.dout === o.din ? 1 : o.dout === (o.din + 2) % 4 ? .9 : (((o.dout - o.din + 4) % 4) === 1 ? .55 : 1.05);
function lightState(x, y, t) { const ph = (t + hash2(x, y, 21) * 16) % 16; return { axis: ph < 8 ? 0 : 1, yellow: (ph % 8) > 6.6 }; }
function lightGreen(x, y, d, t) { const s = lightState(x, y, t); return (d % 2) === s.axis && !s.yellow; }
function spawnOn(list, isPed) {
  const roads = TR.roads; if (!roads.length) return null;
  for (let k = 0; k < 8; k++) {
    const i = pick(roads), x = i % N, y = i / N | 0, opts = [];
    for (let d = 0; d < 4; d++) if (roadT(x - DIRS[d][0], y - DIRS[d][1])) opts.push(d);
    const din = opts.length ? pick(opts) : Math.floor(R() * 4);
    const o = { x, y, din, dout: 0, t: R(), v: 0 }; o.dout = chooseOut(x, y, din);
    if (!isPed && list.some(c => c.x === x && c.y === y && c.din === din && Math.abs(c.t - o.t) < .6)) continue;
    return o;
  }
  return null;
}
function pickKind() {
  const has = t => W.bld.some(b => b.t === t), pop = W.visit ? W.visit.pop || 0 : CITY.pop, w = [['berline', 30], ['citadine', 22], ['suv', 14], ['utilitaire', 7]];
  if (pop > 150) w.push(['taxi', 5]); if (has('usine') || has('entrepot')) w.push(['camion', 5]);
  let s = 0; for (const [, v] of w) s += v; let r = R() * s; for (const [k, v] of w) { if ((r -= v) <= 0) return k; } return 'berline';
}
/* ---------- trajets : chaque voiture sort d'un bâtiment (ou de l'autoroute) et va quelque part ---------- */
const TRIP = { ver: -1, dst: [], F: new Map(), accL: 0, accO: 0, accS: 0, boot: false, visit: null };
const SVC_K = { police: ['police'], pompiers: ['pompiers'], ambulance: ['clinique'], poubelle: ['dechets', 'tri'], bus: ['mairie'] };
const isSvcK = k => k in SVC_K, GATE = { gate: 1 };
const CATW = { res: 3, com: 3, ind: 2, parc: 1.4, cult: 1.4, svc: .8, util: .5, spe: 1.2, zr: 1.2, zc: 1.4, zi: 1 };
const gateI = () => hwGate() + 23 * N, gateOK = () => roadT(hwGate(), 23);
function tripPrep() {
  if (TRIP.ver === W.ver) return; TRIP.ver = W.ver; TRIP.F.clear(); TRIP.dst = [];
  for (const b of W.bld) {
    const T = BT[b.t]; if (!T || b.t === 'panneau') continue;
    let best = null, bd = 99;
    const tryC = (x, y, dir, m) => { if (!roadT(x, y)) return; const v = Math.abs(m) + (roadNb(x, y) >= 3 ? 6 : 0); if (v < bd) { bd = v; best = { i: x + y * N, d: dir, b, cat: T.cat, t: b.t }; } };
    for (let k = 0; k < T.w; k++) { const m = k - (T.w - 1) / 2; tryC(b.x + k, b.y - 1, 2, m); tryC(b.x + k, b.y + T.d, 0, m + .2); }
    for (let k = 0; k < T.d; k++) { const m = k - (T.d - 1) / 2; tryC(b.x - 1, b.y + k, 1, m + .1); tryC(b.x + T.w, b.y + k, 3, m + .3); }
    if (best) TRIP.dst.push(best);
  }
  const byB = new Map(TRIP.dst.map(e => [e.b, e]));
  for (const c of TR.cars) if (c.goal && !c.goal.gate) c.goal = byB.get(c.goal.b) || pickDst(c.kind) || (gateOK() ? GATE : null);
}
function tripField(i) {
  let F = TRIP.F.get(i); if (F) return F;
  F = new Uint16Array(N * N).fill(65535); const qu = new Int32Array(N * N); let h = 0, t = 0; F[i] = 0; qu[t++] = i;
  while (h < t) { const c = qu[h++], x = c % N, y = c / N | 0, v = F[c] + 1; for (const [a, b] of DIRS) { const nx = x + a, ny = y + b; if (!roadT(nx, ny)) continue; const k = nx + ny * N; if (F[k] > v) { F[k] = v; qu[t++] = k; } } }
  TRIP.F.set(i, F); return F;
}
function pickDst(kind, not) {
  const L = TRIP.dst; if (!L.length) return null; const truck = kind === 'camion' || kind === 'utilitaire';
  let s = 0; const w = L.map(e => { let v = not && e.b === not.b ? 0 : (CATW[e.cat] || 1); if (truck) v *= e.cat === 'ind' || e.cat === 'zi' ? 3 : e.cat === 'com' || e.cat === 'zc' ? 2 : e.cat === 'res' || e.cat === 'zr' ? .2 : .6; s += v; return v; });
  if (!s) return null; let r = R() * s; for (let k = 0; k < L.length; k++) if ((r -= w[k]) <= 0) return L[k]; return L[L.length - 1];
}
function routeOut(c) {
  const gl = c.goal; if (!gl) return chooseOut(c.x, c.y, c.din);
  const gi = gl.gate ? gateI() : gl.i, here = c.x + c.y * N;
  if (here === gi) return gl.gate ? 3 : c.din;
  const F = tripField(gi); let best = -1, bv = 65535;
  for (let d = 0; d < 4; d++) { if (d === (c.din + 2) % 4) continue; const nx = c.x + DIRS[d][0], ny = c.y + DIRS[d][1]; if (!roadT(nx, ny)) continue; const v = F[nx + ny * N]; if (v < bv || (v === bv && R() < .5)) { bv = v; best = d; } }
  if (best < 0 || bv === 65535 || bv > F[here]) { const d = (c.din + 2) % 4, nx = c.x + DIRS[d][0], ny = c.y + DIRS[d][1]; if (roadT(nx, ny) && F[nx + ny * N] < Math.min(bv, F[here] + 1)) return d; }
  if (best < 0 || bv === 65535) { c.goal = null; c.lost = 0; return chooseOut(c.x, c.y, c.din); }
  return best;
}
function mkCar(kind) { return { kind, col: new THREE.Color(pick(BODY_COL[kind] || COLS.voiture)), L: TR.M[kind].L, vm: (kind === 'bus' || kind === 'camion' ? 1.05 : 1.35) * (.85 + R() * .3), v: 0, st: 0, a: 0 }; }
// une voiture sort d'un bâtiment et s'engage sur la route
function emergeAt(e, goal, kind) {
  const x = e.i % N, y = e.i / N | 0; let dir = -1;
  if (goal) {
    const gi = goal.gate ? gateI() : goal.i; if (gi === e.i) return null; const F = tripField(gi); let bv = 65535;
    for (let d = 0; d < 4; d++) { const nx = x + DIRS[d][0], ny = y + DIRS[d][1]; if (!roadT(nx, ny)) continue; const v = F[nx + ny * N]; if (v < bv) { bv = v; dir = d; } }
    if (bv === 65535) return null;
  } else { const o = []; for (let d = 0; d < 4; d++) if (roadT(x + DIRS[d][0], y + DIRS[d][1])) o.push(d); if (o.length) dir = pick(o); }
  if (dir < 0) return null;
  for (const o of TR.cars) { if (o.x === x && o.y === y) return null; if (o.dout === dir && o.x === x - DIRS[dir][0] && o.y === y - DIRS[dir][1] && o.t > .3) return null; }
  const c = mkCar(kind || pickKind()); Object.assign(c, { x, y, din: dir, dout: dir, t: .5, goal, st: 2, a: 0, door: e });
  TR.cars.push(c); return c;
}
// une voiture de l'autoroute arrive en ville
function cityIn(h) {
  const gx = hwGate(), x = clamp(Math.floor(-h.s), gx, 47); if (!roadT(x, 23)) return true;
  for (const o of TR.cars) if (o.x === x && o.y === 23 && (o.din === 1 || o.st) && o.t < .5) return false;
  const c = mkCar(h.kind); Object.assign(c, { col: h.col, vm: h.vc, v: Math.min(h.v, h.vc), x, y: 23, din: 1, dout: 1, t: clamp(-h.s - x, 0, .9) });
  c.goal = isSvcK(h.kind) ? null : pickDst(h.kind); c.dout = routeOut(c); TR.cars.push(c); return true;
}
// une voiture quitte la ville par l'autoroute
function cityOut(c) {
  const s = -c.x;
  for (const o of WD.cars) if (o.dir > 0 && Math.abs(o.q - .17) < .2 && o.s >= s - .1 && o.s - s < .45 + (o.L + c.L) / 2) return false;
  const h = hwNew(1, s, c.kind); h.col = c.col; h.v = c.v; h.q = .17; WD.cars.push(h); return true;
}
function svcWant(pop) {
  const n = t => W.bld.filter(b => SVC_K[t].includes(b.t)).length ? 1 : 0;
  return { police: n('police') * (1 + (pop > 2500)), pompiers: n('pompiers'), ambulance: n('ambulance'), poubelle: n('poubelle') * (1 + (pop > 2000)), bus: pop > 400 ? Math.min(4, 1 + Math.floor(pop / 2500)) : 0 };
}
function initTraffic() {
  TR.ver = W.ver; TR.roads = [];
  for (let i = 0; i < N * N; i++) if (W.road[i] && W.blocks[blockOf(i % N, i / N | 0)]) TR.roads.push(i);
  const pop = W.visit ? W.visit.pop || 0 : CITY.pop, R0 = TR.roads.length;
  const vk = polOn('velo'), wantC = R0 < 3 ? 0 : clamp(Math.round((R0 * .3 + pop / 110) * (vk ? .72 : 1)), 4, 140), wantP = R0 < 3 ? 0 : clamp(Math.round((R0 * .3 + pop / 70) * (vk ? 1.25 : 1)), 4, 160);
  const boot = !TRIP.boot || TRIP.visit !== W.visit; TRIP.boot = true; TRIP.visit = W.visit;
  if (boot) { TR.cars = []; WD.cars = []; HWC.init = false; }
  tripPrep();
  TR.svc = svcWant(pop); let nS = 0; for (const k in TR.svc) nS += TR.svc[k];
  TR.want = wantC; TR.wantT = Math.max(0, wantC - nS);
  const keep = {}; TR.cars = TR.cars.filter(c => { if (!roadT(c.x, c.y)) return false; if (isSvcK(c.kind)) { keep[c.kind] = (keep[c.kind] || 0) + 1; return keep[c.kind] <= (TR.svc[c.kind] || 0); } return true; });
  TR.peds = TR.peds.filter(c => roadT(c.x, c.y)).slice(0, wantP);
  for (const c of TR.cars) if (!c.st && !roadT(c.x + DIRS[c.dout][0], c.y + DIRS[c.dout][1]) && !(c.goal && c.goal.gate && c.dout === 3)) c.dout = routeOut(c);
  for (const c of TR.peds) if (!roadT(c.x + DIRS[c.dout][0], c.y + DIRS[c.dout][1])) c.dout = chooseOut(c.x, c.y, c.din);
  if (boot) { // au chargement, la ville roule déjà
    let n = 0; while (n < TR.wantT) { const o = spawnOn(TR.cars); if (!o) break; Object.assign(o, mkCar(pickKind())); o.goal = pickDst(o.kind) || (gateOK() ? GATE : null); o.dout = routeOut(o); TR.cars.push(o); n++; }
    for (const k in TR.svc) for (let j = 0; j < TR.svc[k]; j++) { const o = spawnOn(TR.cars); if (!o) break; Object.assign(o, mkCar(k)); o.goal = null; TR.cars.push(o); }
  }
  while (TR.peds.length < wantP) { const o = spawnOn(TR.peds, true); if (!o) break; o.col = new THREE.Color().setHSL(R(), .5, .3 + R() * .35); o.vm = .16 + R() * .1; TR.peds.push(o); }
}
const _pp = [0, 0, 0], _s3 = new THREE.Vector3();
function stepTraffic(dt) {
  if (TR.ver !== W.ver || TRIP.visit !== W.visit) initTraffic();
  tripPrep();
  const t = RD.t, cell = new Map();
  // de nouvelles voitures sortent des bâtiments
  if (TRIP.dst.length) {
    let nT = 0; for (const c of TR.cars) if (!isSvcK(c.kind)) nT++;
    TRIP.accO += dt * hwRate();
    if (TRIP.accO >= 1) { TRIP.accO -= 1; if (gateOK()) emergeAt(pick(TRIP.dst), GATE); }
    if (nT < TR.wantT) { TRIP.accL = Math.min(2, TRIP.accL + dt * Math.max(1.2, TR.wantT / 10)); while (TRIP.accL >= 1) { TRIP.accL -= 1; const e = pickDst(null), g = pickDst('', e); if (e && g) emergeAt(e, g); } }
    if ((TRIP.accS += dt) > 2) { TRIP.accS = 0; const have = {}; for (const c of TR.cars) if (isSvcK(c.kind)) have[c.kind] = (have[c.kind] || 0) + 1; for (const k in TR.svc) if ((have[k] || 0) < TR.svc[k]) { const L = TRIP.dst.filter(e => SVC_K[k].includes(e.t)); if (L.length) emergeAt(pick(L), null, k); } }
  }
  for (const c of TR.cars) { const k = c.x + c.y * N; if (!cell.has(k)) cell.set(k, []); cell.get(k).push(c); }
  let dead = 0;
  for (const c of TR.cars) {
    if (c.st) { c.a += dt / .9; if (c.a >= 1) { if (c.st === 1) { c.dead = 1; dead++; } else { c.st = 0; c.a = 0; } } continue; }
    if (!c.goal && !isSvcK(c.kind) && (c.lost = (c.lost || 0) + dt) > 2.5) { c.lost = 0; c.goal = pickDst(c.kind) || (gateOK() ? GATE : null); }
    const len = segLen(c), nx = c.x + DIRS[c.dout][0], ny = c.y + DIRS[c.dout][1];
    let free = 9;
    for (const o of cell.get(c.x + c.y * N) || []) if (o !== c && o.din === c.din && o.t > c.t) free = Math.min(free, (o.t - c.t) * len - (o.L + c.L) / 2);
    for (const o of cell.get(nx + ny * N) || []) if (o.din === c.dout) free = Math.min(free, (1 - c.t) * len + o.t * segLen(o) - (o.L + c.L) / 2);
    let stop = 9;
    if (roadT(nx, ny) && roadNb(nx, ny) === 4 && !lightGreen(nx, ny, c.dout, t) && c.t < .97) stop = (.97 - c.t) * len;
    const park = c.goal && !c.goal.gate && c.x + c.y * N === c.goal.i;
    if (park) stop = Math.min(stop, Math.max(0, (.42 - c.t) * len) + .02);
    const room = Math.min(free - .07, stop), target = room < .03 ? 0 : Math.min(c.vm, room * 2.4);
    c.v += (target - c.v) * Math.min(1, dt * (target < c.v ? 6 : 2));
    c.t += Math.max(0, Math.min(c.v * dt, room)) / len;
    if (park && c.t >= .4) { c.st = 1; c.a = 0; c.v = 0; c.door = c.goal; continue; } // il se gare : il rentre dans le bâtiment
    if (c.t >= 1) {
      if (c.goal && c.goal.gate && c.dout === 3 && c.y === 23 && c.x === hwGate()) { if (cityOut(c)) { c.dead = 1; dead++; } else c.t = .999; continue; }
      if (!roadT(nx, ny)) { c.t = .999; c.dout = routeOut(c); continue; }
      const over = (c.t - 1) * len; c.x = nx; c.y = ny; c.din = c.dout; c.dout = routeOut(c); c.t = over / segLen(c);
    }
  }
  if (dead) TR.cars = TR.cars.filter(c => !c.dead);
  for (const p of TR.peds) {
    p.t += p.vm * dt / segLen(p);
    if (p.t >= 1) { const nx = p.x + DIRS[p.dout][0], ny = p.y + DIRS[p.dout][1]; if (!roadT(nx, ny)) { p.t = 0; p.din = p.dout; p.dout = (p.din + 2) % 4; continue; } p.t -= 1; p.x = nx; p.y = ny; p.din = p.dout; p.dout = chooseOut(p.x, p.y, p.din); }
  }
}
// position d'une voiture qui entre dans un bâtiment (st 1) ou en sort (st 2) ; renvoie l'échelle
/* suivre une voiture : la caméra roule avec elle */
const FOL = { c: null, z: 0, t: 0 }, _fp = [0, 0, 0];
function carXY(c, out) { if (c.st) carPose(c, out); else pathPt(c, .17, c.t, out); return out; }
function carAt(sx, sy) {
  let best = null, bd = 40;
  for (const c of TR.cars) { if (c.dead) continue; carXY(c, _fp); const [px, py, dz] = toScreen(_fp[0], _fp[1], .1); if (dz > 1) continue; const d = Math.hypot(px - sx, py - sy); if (d < bd) { bd = d; best = c; } }
  return best;
}
function startFollow(c) { FOL.c = c; FOL.z = Math.max(RD.cam.z, 2); FOL.t = 0; RD.anim = null; }
function stopFollow(arrived) { const c = FOL.c; FOL.c = null; emit('followEnd', arrived ? c : null); }
function randomCar() {
  const L = TR.cars.filter(c => !c.dead && !c.st && c.goal && !c.goal.gate && Math.hypot(c.x - RD.cam.x, c.y - RD.cam.y) < 14);
  return L.length ? pick(L) : TR.cars.find(c => !c.dead && !c.st) || null;
}
function stepFollow(dt) {
  const c = FOL.c; if (!c) return;
  if (c.dead || !TR.cars.includes(c)) { stopFollow(true); return; }
  carXY(c, _fp); FOL.t += dt;
  const k = 1 - Math.exp(-dt * (FOL.t < 1 ? 7 : 5));
  RD.cam.x += (_fp[0] - RD.cam.x) * k; RD.cam.y += (_fp[1] - RD.cam.y) * k;
  if (FOL.t < 1.5 && !RD.pinch) RD.cam.z += (FOL.z - RD.cam.z) * k;
  updCam(); RD.dirty = true;
}
function carPose(c, out) {
  const e = c.door, a = c.a, k = a * a * (3 - 2 * a);
  pathPt(c, .17, c.st === 2 ? .5 : c.t, out);
  const cx = c.x + .5 + DIRS[e.d][0] * .6, cz = c.y + .5 + DIRS[e.d][1] * .6, yIn = Math.atan2(-DIRS[e.d][1], DIRS[e.d][0]);
  const turn = (a0, a1, u) => a0 + ((((a1 - a0) % 6.2832) + 9.4248) % 6.2832 - 3.1416) * u;
  if (c.st === 1) { out[0] += (cx - out[0]) * k; out[1] += (cz - out[1]) * k; out[2] = turn(out[2], yIn, Math.min(1, k * 1.6)); return a < .5 ? 1 : 1 - sstep(.5, 1, a); }
  const yOut = yIn + Math.PI; out[0] = cx + (out[0] - cx) * k; out[1] = cz + (out[1] - cz) * k; out[2] = turn(yOut, out[2], sstep(.3, 1, a)); return a > .5 ? 1 : sstep(0, .5, a);
}
function drawTraffic() {
  const cnt = {}, nt = RD.nv; let ns = 0, nb = 0;
  GLOWS.length = 0;
  for (const k of KINDS) cnt[k] = 0;
  const camX = RD.cam.x, camZ = RD.cam.y;
  const put = (c, x, z, yaw, sc, L) => {
    const M2 = TR.M[c.kind], i = cnt[c.kind]++;
    _m4.compose(_v.set(x, 0, z), _q.setFromEuler(_e.set(0, yaw, 0)), _s3.set(sc, sc, sc));
    M2.body.setMatrixAt(i, _m4); M2.det.setMatrixAt(i, _m4); M2.lt.setMatrixAt(i, _m4); M2.gl.setMatrixAt(i, _m4); M2.body.setColorAt(i, c.col);
    if (ns < 460) { _m4.compose(_v.set(x, .008, z), _q, _s3.set(L * 1.25 * sc, 1, M2.W * 1.7 * sc)); TR.shadow.setMatrixAt(ns++, _m4); }
    const cs = Math.cos(yaw), sn = -Math.sin(yaw);
    if ((c.kind === 'police' || c.kind === 'pompiers' || c.kind === 'ambulance') && nb < 60 && sc > .5) {
      const top = c.kind === 'police' ? .175 : c.kind === 'ambulance' ? .265 : .245, off = c.kind === 'pompiers' ? .22 : c.kind === 'ambulance' ? .12 : -.02;
      _m4.compose(_v.set(x + cs * off, top, z + sn * off), _q, _one); TR.beacon.setMatrixAt(nb, _m4);
      TR.beacon.setColorAt(nb++, _c0.set(((RD.t * 2.5 + x * .37) % 1) < .5 ? '#ff2a2a' : '#2a6bff'));
    }
    if (nt > .25 && sc > .5 && GLOWS.length < 500) { const f = L / 2 + .14; GLOWS.push([x + cs * f, .06, z + sn * f, .55, .5 * nt, 1, .88, .6], [x - cs * L / 2, .06, z - sn * L / 2, .2, .75 * nt, 1, .12, .08]); }
  };
  for (const c of TR.cars) {
    if (cnt[c.kind] >= CAPV) continue;
    const sc = c.st ? carPose(c, _pp) : (pathPt(c, .17, c.t, _pp), 1);
    if (sc > .02) put(c, _pp[0], _pp[1], _pp[2], sc, c.L);
  }
  for (const c of WD.cars) { // l'autoroute
    if (cnt[c.kind] >= CAPV) continue;
    hwAt(c.s, _hp); const nx = -_hp[3], nz = _hp[2], q = c.dir > 0 ? c.q : -c.q, x = _hp[0] + nx * q, z = _hp[1] + nz * q;
    if (Math.abs(x - camX) + Math.abs(z - camZ) > 280) continue;
    const lat = c.dir > 0 ? c.dq : -c.dq, hx = _hp[2] * c.dir * Math.max(c.v, .3) + nx * lat, hz = _hp[3] * c.dir * Math.max(c.v, .3) + nz * lat;
    put(c, x, z, Math.atan2(-hz, hx), 1, c.L);
  }
  for (const k of KINDS) { const M2 = TR.M[k]; M2.body.count = M2.det.count = M2.lt.count = M2.gl.count = cnt[k]; if (cnt[k]) { M2.body.instanceMatrix.needsUpdate = M2.det.instanceMatrix.needsUpdate = M2.lt.instanceMatrix.needsUpdate = M2.gl.instanceMatrix.needsUpdate = true; M2.body.instanceColor.needsUpdate = true; } }
  TR.shadow.count = ns; TR.shadow.instanceMatrix.needsUpdate = true;
  TR.beacon.count = nb; if (nb) { TR.beacon.instanceMatrix.needsUpdate = true; TR.beacon.instanceColor.needsUpdate = true; }
  let np = 0;
  if (RD.cam.z > .7) for (const p of TR.peds) {
    if (np >= 200) break;
    pathPt(p, .41, p.t, _pp); const bob = Math.abs(Math.sin(RD.t * 9 + p.x * 3 + p.y)) * .008;
    _m4.compose(_v.set(_pp[0], bob, _pp[1]), _q.setFromEuler(_e.set(0, _pp[2], 0)), _one); TR.pb.setMatrixAt(np, _m4); TR.ph.setMatrixAt(np, _m4); TR.pb.setColorAt(np++, p.col);
  }
  TR.pb.count = TR.ph.count = np; if (np) { TR.pb.instanceMatrix.needsUpdate = TR.ph.instanceMatrix.needsUpdate = true; TR.pb.instanceColor.needsUpdate = true; }
  const T = TREES;
  if (T.tls && T.tls.length) { for (const l of T.tls) { const st = lightState(l.x, l.y, RD.t), here = l.i % 2; T.tlLight.setColorAt(l.i, _c0.set(st.yellow ? '#ffb000' : st.axis === here ? '#2fe05a' : '#ff2a2a')); } T.tlLight.instanceColor.needsUpdate = true; }
}

/* ---------- bateaux en mer ---------- */
const BOATS = [];
(function boats() {
  const mk = (cargo, col) => {
    const m = new Mdl();
    if (cargo) { B(m, 0, -.1, 0, 3.2, .45, .7, lam('#2b3a52'), lam('#7a2a2a')); B(m, -1.25, .35, 0, .5, .45, .6, M.white()); const cc = ['#c8352e', '#2f6db3', '#e0a43a', '#3f8f4a']; for (let i = 0; i < 8; i++) B(m, -.5 + (i % 4) * .45, .35 + (i >> 2) * .2, 0, .42, .2, .55, lam(cc[i % 4])); }
    else { B(m, 0, -.05, 0, .7, .14, .24, lam(col)); B(m, -.08, .09, 0, .26, .08, .18, M.white()); m.put(triGeo([[[.02, .1, 0], [.3, .1, 0], [.02, .75, 0]]]), lam('#f6f6f2', { side: THREE.DoubleSide }), 0, 0, 0); Cyl(m, .02, .09, 0, .008, .008, .7, M.white(), 4); }
    const g = m.group(); scene.add(g); return g;
  };
  // chaque bateau tourne sur une grande boucle en pleine mer
  BOATS.push({ g: mk(true), cx: 112, cz: 20, rx: 20, rz: 115, sp: .006, a: 1 }, { g: mk(false, '#f2f2f2'), cx: 76, cz: 30, rx: 7, rz: 26, sp: -.035, a: 3 }, { g: mk(false, '#1f3a6b'), cx: 84, cz: -12, rx: 9, rz: 18, sp: .03, a: 5 }, { g: mk(false, '#c8352e'), cx: 77, cz: 72, rx: 6, rz: 16, sp: .04, a: 2.2 }, { g: mk(false, '#f2b632'), cx: 98, cz: 50, rx: 10, rz: 14, sp: -.03, a: .5 });
})();
function stepBoats(dt) {
  for (const b of BOATS) {
    b.a += b.sp * dt;
    const x = b.cx + Math.cos(b.a) * b.rx, z = b.cz + Math.sin(b.a) * b.rz, px = b.g.position.x, pz = b.g.position.z;
    b.g.position.set(x, SEA_Y0 + .08 + Math.sin(RD.t * 1.3 + b.rx) * .03, z);
    if (Math.hypot(x - px, z - pz) > 1e-4) b.g.rotation.y = Math.atan2(-(z - pz), x - px);
  }
}

/* ---------- le ciel vivant : avion à banderole, oiseaux ---------- */
const PLANE = { g: null, on: false, wait: 8, ban: null, name: '' };
(function plane() {
  const m = new Mdl(), wh = lam('#f4f6fa'), rd = lam('#e0403a'), gl = lam('#2b3d5c');
  m.put(new THREE.CylinderGeometry(.16, .1, 2, 10), wh, 0, 0, 0, 0, 0, Math.PI / 2);
  Sph(m, 1, 0, 0, .16, wh, 1.3, 1, 1); Sph(m, .82, .08, 0, .1, gl, 1.2, .6, 1.1);
  B(m, .15, -.03, 0, .45, .04, 2.6, rd); B(m, -.92, .05, 0, .3, .5, .04, rd); B(m, -.92, .03, 0, .26, .03, .8, rd);
  m.put(new THREE.CylinderGeometry(.07, .07, .04, 10), M.dark(), 1.18, 0, 0, 0, 0, Math.PI / 2);
  const pr = new THREE.Mesh(new THREE.BoxGeometry(.02, .55, .05), M.dark()); pr.position.set(1.22, 0, 0); pr.userData.prop = 1; m.moving.push(pr);
  const g = m.group(); g.traverse(o => { if (o.isMesh) o.castShadow = false; });
  // banderole : le nom de la ville
  const c = mkCanvas(512, 96); PLANE.cv = c; const bt = ctex(c);
  const ban = new THREE.Mesh(new THREE.PlaneGeometry(4.6, .86), new THREE.MeshBasicMaterial({ map: bt, side: THREE.DoubleSide, transparent: true, fog: false }));
  ban.position.set(-3.9, -.1, 0); g.add(ban); PLANE.ban = ban;
  const rope = new THREE.Mesh(new THREE.BoxGeometry(1.4, .015, .015), M.dark()); rope.position.set(-1.3, -.05, 0); g.add(rope);
  g.scale.setScalar(1.25); g.visible = false; scene.add(g); PLANE.g = g;
})();
function planeText() {
  const nm = ((G && G.name) || 'Cité Lumière').toUpperCase(); if (nm === PLANE.name) return; PLANE.name = nm;
  const c = PLANE.cv, x = c.getContext('2d'); x.clearRect(0, 0, 512, 96);
  x.fillStyle = '#fffdf6'; x.beginPath(); x.moveTo(0, 6); x.lineTo(500, 6); x.lineTo(512, 48); x.lineTo(500, 90); x.lineTo(0, 90); x.closePath(); x.fill();
  x.fillStyle = '#e0403a'; x.fillRect(0, 6, 512, 8); x.fillRect(0, 82, 512, 8);
  x.fillStyle = '#16305e'; let f = 54; x.font = `700 ${f}px Inter, sans-serif`; while (x.measureText('★ ' + nm + ' ★').width > 470 && f > 20) { f -= 2; x.font = `700 ${f}px Inter, sans-serif`; }
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('★ ' + nm + ' ★', 250, 50); PLANE.ban.material.map.needsUpdate = true;
}
const BIRDS = { n: 9, list: [] };
(function birds() {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(BIRDS.n * 2 * 9), 3).setUsage(THREE.DynamicDrawUsage));
  BIRDS.m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: '#f3f5f8', side: THREE.DoubleSide, fog: true })); BIRDS.m.frustumCulled = false; BIRDS.m.renderOrder = 7; scene.add(BIRDS.m);
  const r = rng(31); for (let i = 0; i < BIRDS.n; i++) BIRDS.list.push({ a: r() * 6.28, r: 3 + r() * 4, h: 7 + r() * 3, ph: r() * 6.28, sp: .35 + r() * .15, dx: (r() - .5) * 3, dz: (r() - .5) * 3 });
  BIRDS.cx = BIRDS.tx = N / 2; BIRDS.cz = BIRDS.tz = N / 2; BIRDS.ta = 0;
})();
function stepSkyLife(dt) {
  const nt = RD.nv;
  // avion : traverse le ciel de temps en temps avec le nom de ta ville
  if (!PLANE.on) { PLANE.wait -= dt; if (PLANE.wait <= 0 && !W.visit) { planeText(); const a = R() * 6.283, off = (R() - .5) * 6, L = 42, cp = camera.position, px = lerp(RD.cam.x, cp.x, .3), pz = lerp(RD.cam.y, cp.z, .3); PLANE.on = true; PLANE.d = [Math.cos(a), Math.sin(a)]; PLANE.p = [px - PLANE.d[0] * L - PLANE.d[1] * off, pz - PLANE.d[1] * L + PLANE.d[0] * off]; PLANE.left = 2 * L; PLANE.h = Math.max(3, Math.min(16, cp.y * .32)); PLANE.g.visible = true; PLANE.g.rotation.y = Math.atan2(-PLANE.d[1], PLANE.d[0]); } }
  else {
    const sp = 5.5 * dt; PLANE.p[0] += PLANE.d[0] * sp; PLANE.p[1] += PLANE.d[1] * sp; PLANE.left -= sp;
    PLANE.g.position.set(PLANE.p[0], PLANE.h + Math.sin(RD.t * .8) * .15, PLANE.p[1]); PLANE.g.rotation.x = Math.sin(RD.t * .9) * .05;
    PLANE.ban.rotation.x = Math.sin(RD.t * 6) * .12; PLANE.g.children.forEach(o => { if (o.userData.prop) o.rotation.x += dt * 40; });
    if (nt > .3) { const g = PLANE.g, cs = Math.cos(g.rotation.y), sn = Math.sin(g.rotation.y), bl = Math.sin(RD.t * 7) > .6 ? 1 : .15; GLOWS.push([g.position.x - sn * 1.6, g.position.y, g.position.z - cs * 1.6, .5, nt * bl, 1, .15, .1], [g.position.x + sn * 1.6, g.position.y, g.position.z + cs * 1.6, .5, nt * bl, .2, 1, .3]); }
    if (PLANE.left <= 0) { PLANE.on = false; PLANE.g.visible = false; PLANE.wait = 35 + R() * 30; }
  }
  // oiseaux : une petite volée qui tourne au-dessus de la ville (pas la nuit)
  BIRDS.m.visible = nt < .6; if (!BIRDS.m.visible) return;
  const cp = camera.position, vx = lerp(RD.cam.x, cp.x, .22), vz = lerp(RD.cam.y, cp.z, .22);
  BIRDS.ta -= dt; if (BIRDS.ta <= 0 || Math.hypot(BIRDS.tx - vx, BIRDS.tz - vz) > 18) { BIRDS.ta = 14 + R() * 10; BIRDS.tx = vx + (R() - .5) * 10; BIRDS.tz = vz + (R() - .5) * 10; }
  const hw = Math.max(2, Math.min(9, cp.y * .24)); BIRDS.h0 = BIRDS.h0 == null ? hw : BIRDS.h0 + (hw - BIRDS.h0) * Math.min(1, dt * .6);
  BIRDS.cx += (BIRDS.tx - BIRDS.cx) * dt * .15; BIRDS.cz += (BIRDS.tz - BIRDS.cz) * dt * .15;
  const P = BIRDS.m.geometry.attributes.position.array; let i = 0;
  for (const bd of BIRDS.list) {
    bd.a += bd.sp * dt; const x = BIRDS.cx + bd.dx + Math.cos(bd.a) * bd.r, z = BIRDS.cz + bd.dz + Math.sin(bd.a) * bd.r, y = BIRDS.h0 + (bd.h - 8.5) * .25 + Math.sin(bd.a * 2 + bd.ph) * .3;
    const fx2 = -Math.sin(bd.a), fz = Math.cos(bd.a), sx = -fz, sz = fx2, fl = Math.sin(RD.t * 9 + bd.ph) * .12, w = .2;
    for (const sd of [1, -1]) { // une aile de chaque côté
      P[i++] = x + fx2 * .07; P[i++] = y; P[i++] = z + fz * .07;
      P[i++] = x - fx2 * .07; P[i++] = y; P[i++] = z - fz * .07;
      P[i++] = x + sx * w * sd - fx2 * .05; P[i++] = y + fl; P[i++] = z + sz * w * sd - fz * .05;
    }
  }
  BIRDS.m.geometry.attributes.position.needsUpdate = true;
}
/* ---------- coups durs : tempête (pluie, éclairs), tornade ---------- */
const DZ = { storm: null, torn: null };
(function tornado() {
  const g = new THREE.Group(), mat = new LMat({ color: '#8f8a84', transparent: true, opacity: .55, depthWrite: false, side: THREE.DoubleSide });
  for (let i = 0; i < 7; i++) { const r0 = .35 + i * .32, m = new THREE.Mesh(new THREE.CylinderGeometry(r0 + .3, r0, .9, 14, 1, true), mat); m.position.y = .45 + i * .85; m.userData.k = i; g.add(m); }
  g.visible = false; scene.add(g); DZ.tg = g;
})();
function startDisaster(e) {
  if (e.k === 'tempete') DZ.storm = { t0: performance.now(), dur: 9000, next: 600 };
  if (e.k === 'tornade' && e.path) { DZ.torn = { t0: performance.now(), dur: e.dur || 12000, p: e.path }; DZ.tg.visible = true; }
  const wx = document.getElementById('wx'); if (wx) wx.className = e.k === 'tempete' ? 'rain' : e.k === 'tornade' ? 'dark' : '';
}
function stepDisaster(dt) {
  const t = performance.now(), wx = document.getElementById('wx');
  if (DZ.storm) {
    const k = (t - DZ.storm.t0) / DZ.storm.dur;
    if (k >= 1) { DZ.storm = null; if (wx && !DZ.torn) wx.className = ''; }
    else if (t - DZ.storm.t0 > DZ.storm.next) { DZ.storm.next += 1400 + R() * 1800; const fl = document.getElementById('flash'); if (fl) { fl.classList.remove('on'); void fl.offsetWidth; fl.classList.add('on'); } sfx('thunder'); }
  }
  if (DZ.torn) {
    const T = DZ.torn, k = (t - T.t0) / T.dur;
    if (k >= 1) { DZ.torn = null; DZ.tg.visible = false; if (wx && !DZ.storm) wx.className = ''; return; }
    const x = lerp(T.p[0], T.p[2], k), z = lerp(T.p[1], T.p[3], k), fade = Math.min(1, k * 8, (1 - k) * 8);
    DZ.tg.position.set(x + Math.sin(t * .003) * .3, 0, z + Math.cos(t * .0027) * .3); DZ.tg.scale.setScalar(.4 + .6 * fade);
    DZ.tg.children.forEach(m => { m.rotation.y += dt * (6 - m.userData.k * .4); m.position.x = Math.sin(t * .002 + m.userData.k * .7) * .12 * m.userData.k; });
    for (let i = 0; i < 3; i++) if (R() < dt * 25 && PT3.list.length < PCAP - 60) { const a = R() * 6.28, r = .4 + R() * .8; PT3.list.push({ x: x + Math.cos(a) * r, y: .1 + R() * .6, z: z + Math.sin(a) * r, k: 'dust', t: 0, life: 1.2, vx: -Math.sin(a) * 1.5, vy: .6 + R(), vz: Math.cos(a) * 1.5, s: .5, s1: 1.2, c: [.55, .5, .44] }); }
  }
}
/* ---------- décollage de l'avion cargo ---------- */
const TKO = { g: null };
function startTakeoff() {
  const e = [...BG.values()].find(q => q.b && q.b.t === 'aeroport'); if (!e) return;
  let src = null; e.g.traverse(o => { if (o.userData && o.userData.airPlane) src = o; }); if (!src) return;
  TKO.g = src.clone(true); TKO.g.visible = true; TKO.g.userData = {}; TKO.ap = e.g; TKO.t0 = performance.now(); scene.add(TKO.g); sfx('plane');
}
const _tv = new THREE.Vector3();
function stepTakeoff() {
  if (!TKO.g) return;
  const s = (performance.now() - TKO.t0) / 1000, ap = TKO.ap;
  if (s > 11 || !ap.parent) { scene.remove(TKO.g); TKO.g = null; return; }
  // roule jusqu'à la piste, accélère, puis monte
  let x, y = .03, z, pitch = 0, yaw = 0;
  if (s < 1.5) { const k = s / 1.5; x = .2 - k * 1.8; z = .2 + k * .75; yaw = -2.75; }
  else if (s < 2.5) { x = -1.6; z = .95; yaw = -2.75 * (2.5 - s); }
  else { const u = s - 2.5; x = -1.6 + u * u * .55; z = .95; if (x > .4) { y = .03 + (x - .4) * .35; pitch = .3; } }
  _tv.set(x, y, z); ap.localToWorld(_tv); TKO.g.position.copy(_tv);
  TKO.g.rotation.set(0, ap.rotation.y + yaw, pitch);
  TKO.g.scale.setScalar(1 + Math.max(0, y - .5) * .08);
}
/* ---------- jour et nuit ---------- */
const SKY_D = new THREE.Color('#b9d6ec'), SKY_N = new THREE.Color('#16223f');
function applyNight(n) {
  RD.nv = n;
  const ss = Math.sin(Math.min(1, n * 1.6) * Math.PI); // coucher de soleil
  scene.background.copy(SKY_D).lerp(_c0.set('#ffb27a'), ss * .7).lerp(SKY_N, Math.max(0, n * 1.25 - .25)); scene.fog.color.copy(scene.background);
  SKY.mat.uniforms.hor.value.copy(scene.background); SKY.mat.uniforms.top.value.set('#4a86c8').lerp(_c0.set('#5a4a9a'), ss * .6).lerp(_c0.set('#070d22'), n);
  SKY.mat.uniforms.sunC.value.set(ss > .2 ? '#ff9a50' : '#fff2cc'); SKY.mat.uniforms.n.value = n; sea.material.uniforms.n.value = n * .9;
  sun.intensity = lerp(1.75, .3, n); sun.color.set(n > .6 ? '#8fa6dc' : ss > .3 ? '#ffb27e' : '#fff1dc');
  hemi.intensity = lerp(0, .55, n); envUpdate(n, ss); hemi.color.set(n > .5 ? '#5068a0' : '#c4dcf5'); hemi.groundColor.set(n > .5 ? '#22242c' : '#7d7a62');
  for (const m of NIGHT_MATS) m.emissiveIntensity = n * (m.userData.glass ? .9 : 1.25);
  for (const k in FRAME) if (FRAME[k].isMaterial) { const f = FRAME[k]; f.userData.c0 = f.userData.c0 || f.color.clone(); f.color.copy(f.userData.c0).multiplyScalar(lerp(1, .2, n)); }
  for (const m of GLOW_MATS) m.color.copy(m.userData.day).lerp(m.userData.night, n);
  for (const B2 of GB) { B2.gm.visible = n > .05 && B2.glow; B2.gm.material.opacity = n * .7; }
  renderer.toneMappingExposure = lerp(.86, 1.2, n);
  RD.dirty = true;
}

/* ---------- aperçus (menu Construire) ---------- */
const PV = {};
let pvScene = null, pvCam = null, pvRT = null;
function previewURL(t) {
  if (PV[t]) return PV[t];
  try {
    if (!pvScene) {
      pvScene = new THREE.Scene(); pvScene.add(new THREE.HemisphereLight('#e6f2ff', '#7a8a6a', .95)); const dl = new THREE.DirectionalLight('#fff4e0', 1.9); dl.position.set(-4, 8, 3); pvScene.add(dl);
      pvCam = new THREE.PerspectiveCamera(26, 4 / 3, .1, 100); pvRT = new THREE.WebGLRenderTarget(240, 180, { samples: 4 }); pvRT.texture.encoding = THREE.sRGBEncoding;
    }
    for (const m of NIGHT_MATS) m.emissiveIntensity = 0;
    const d = BT[t], g = buildModel({ t, x: 0, y: 0, lvl: 1, v: 3, st: {} });
    const h = Math.max(.6, g.userData.h), s = Math.max(d.w, d.d, h * .9);
    pvScene.add(g); const dist = s * 2.6;
    pvCam.position.set(dist * .62, h * .55 + dist * .55, dist * .62); pvCam.lookAt(0, h * .38, 0);
    pvScene.environment = scene.environment; const old = renderer.getRenderTarget(); renderer.setRenderTarget(pvRT); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(pvScene, pvCam);
    const px = new Uint8Array(240 * 180 * 4); renderer.readRenderTargetPixels(pvRT, 0, 0, 240, 180, px); renderer.setRenderTarget(old); renderer.setClearColor(0x000000, 1);
    pvScene.remove(g); RD.night = -1;
    const c = mkCanvas(240, 180), cx = c.getContext('2d'), im = cx.createImageData(240, 180);
    for (let y = 0; y < 180; y++) im.data.set(px.subarray((179 - y) * 960, (180 - y) * 960), y * 960);
    cx.putImageData(im, 0, 0); return (PV[t] = c.toDataURL());
  } catch (e) { console.warn('aperçu', e); return ''; }
}

/* ---------- pose d'un bâtiment, routes ---------- */
const OVL = { g: null, gKey: '' };
const ovMat = c => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: .5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 });
function tilesGeo(list) { if (!list.length) return null; return mergeGeos(list.map(([x, y, s]) => xform(new THREE.PlaneGeometry(s || .94, s || .94).rotateX(-Math.PI / 2), x + .5, 0, y + .5))); }
function setOv(k, geo, mat) { if (OVL[k]) { scene.remove(OVL[k]); OVL[k].geometry.dispose(); OVL[k] = null; } if (geo) { OVL[k] = new THREE.Mesh(geo, mat); OVL[k].position.y = .07; OVL[k].renderOrder = 3; scene.add(OVL[k]); } }
/* mode chantier : tout pâlit, seul le bâtiment qu'on pose reste en couleur */
const WASH = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, uniforms: { a: { value: 0 }, col: { value: new THREE.Color(.92, .94, .96) }, cen: { value: new THREE.Vector2() }, hr: { value: 0 } }, vertexShader: 'void main(){gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform float a;uniform vec3 col;uniform vec2 cen;uniform float hr;void main(){float k=hr>0.?smoothstep(hr,hr*2.2,length(gl_FragCoord.xy-cen)):1.;gl_FragColor=vec4(col,a*k);}' }));
WASH.frustumCulled = false; WASH.renderOrder = 50; WASH.visible = false; scene.add(WASH);
function ghostify(g) { // le fantôme est dessiné par-dessus le voile blanc
  const mats = [];
  g.traverse(o => { if (!o.isMesh) return; o.renderOrder = 60; o.castShadow = false; const cl = m => { const c = m.clone(); c.transparent = true; c.opacity = m.transparent ? m.opacity : 1; mats.push(c); return c; }; o.material = Array.isArray(o.material) ? o.material.map(cl) : cl(o.material); });
  g.userData.gm = mats; return g;
}
function borderGeo(x0, y0, w, d, t) { return mergeGeos([[x0 - t, y0 - t, w + 2 * t, t], [x0 - t, y0 + d, w + 2 * t, t], [x0 - t, y0, t, d], [x0 + w, y0, t, d]].map(([x, y, a, b]) => xform(new THREE.PlaneGeometry(a, b).rotateX(-Math.PI / 2), x + a / 2, 0, y + b / 2))); }
let ovSig = '';
function syncOverlay() {
  const m = RD.mode, sig = m.k + '|' + m.t + '|' + m.x + '|' + m.y + '|' + (m.move ? m.move.id : '') + '|' + m.hx + '|' + m.hy + '|' + m.erase + '|' + W.ver;
  if (sig === ovSig) return; ovSig = sig; RD.dirty = true;
  if (m.k === 'place') {
    const d = BT[m.t], ok = canPlace(m.t, m.x, m.y, m.move ? m.move.id : 0), gk = m.move ? 'mv' + m.move.id : m.t;
    if (OVL.gKey !== gk) { if (OVL.g) scene.remove(OVL.g); OVL.g = ghostify(buildModel(m.move || { t: m.t, lvl: 1, v: 3, st: {} })); OVL.gKey = gk; scene.add(OVL.g); RD.gPop = performance.now(); }
    if (OVL.gx !== m.x || OVL.gy !== m.y) { OVL.gx = m.x; OVL.gy = m.y; RD.gPop = performance.now(); }
    OVL.g.position.set(m.x + d.w / 2, .06, m.y + d.d / 2);
    for (const gm of OVL.g.userData.gm) if (gm.emissive) gm.emissive.set(ok ? '#000000' : '#c01010');
    const ft = []; for (let y = m.y; y < m.y + d.d; y++) for (let x = m.x; x < m.x + d.w; x++) ft.push([x, y, .98]);
    const fm = ovMat(ok ? '#38e05a' : '#ff3a3a'); fm.opacity = .42; fm.depthTest = false; setOv('foot', tilesGeo(ft), fm); OVL.foot.renderOrder = 61;
    const bm = new THREE.MeshBasicMaterial({ color: ok ? '#ffd84a' : '#ff3a3a', transparent: true, depthTest: false, depthWrite: false }); setOv('edge', borderGeo(m.x, m.y, d.w, d.d, .09), bm); OVL.edge.renderOrder = 62; OVL.edge.position.y = .09;
    if (d.r) {
      const rt = [], cxm = m.x + d.w / 2, cym = m.y + d.d / 2, R2 = d.cat === 'svc' ? svcR(d) : d.r;
      for (let y = Math.floor(cym - R2 - 1); y <= cym + R2; y++) for (let x = Math.floor(cxm - R2 - 1); x <= cxm + R2; x++) if (inMap(x, y) && Math.hypot(x + .5 - cxm, y + .5 - cym) <= R2 + (d.cat === 'parc' || d.cat === 'cult' ? 1 : 0) && !(x >= m.x && x < m.x + d.w && y >= m.y && y < m.y + d.d)) rt.push([x, y]);
      const rm = ovMat(d.cat === 'parc' ? '#7dff8a' : d.cat === 'cult' ? '#ff8ac8' : '#6ac8ff'); rm.opacity = .3; rm.depthTest = false; setOv('range', tilesGeo(rt), rm); if (OVL.range) OVL.range.renderOrder = 61;
    } else setOv('range', null);
    for (const [id, e] of BG) if (!(e.b && BT[e.b.t].z)) e.g.visible = !(m.move && m.move.id === id);
  } else {
    if (OVL.g) { scene.remove(OVL.g); OVL.g = null; OVL.gKey = ''; OVL.gx = OVL.gy = null; }
    setOv('foot', null); setOv('range', null); setOv('edge', null);
    for (const [, e] of BG) if (!(e.b && BT[e.b.t].z)) e.g.visible = true;
  }
  if (m.k === 'road' || m.k === 'place') {
    if (m.k === 'road') setOv('road', m.hx != null && inMap(m.hx, m.hy) ? tilesGeo([[m.hx, m.hy, 1]]) : null, ovMat(m.erase ? '#ff3a3a' : '#ffe23a')); else setOv('road', null);
    if (OVL.grid && OVL.grid.userData.k !== m.k) { scene.remove(OVL.grid); OVL.grid = null; }
    if (!OVL.grid) {
      const pts = []; for (let k = 0; k < NB * NB; k++) if (W.blocks[k]) { const x0 = (k % NB) * BS, y0 = (k / NB | 0) * BS; for (let i = 0; i <= BS; i++) pts.push(x0 + i, .05, y0, x0 + i, .05, y0 + BS, x0, .05, y0 + i, x0 + BS, .05, y0 + i); }
      const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
      OVL.grid = new THREE.LineSegments(gg, new THREE.LineBasicMaterial({ color: m.k === 'place' ? '#7a8aa0' : '#ffffff', transparent: true, opacity: m.k === 'place' ? .45 : .35, depthWrite: false })); OVL.grid.userData.k = m.k; if (m.k === 'place') OVL.grid.renderOrder = 55; scene.add(OVL.grid);
    }
  } else { setOv('road', null); if (OVL.grid) { scene.remove(OVL.grid); OVL.grid = null; } }
}

/* ---------- zones peintes : des cases colorées au sol (vert, bleu, jaune) ---------- */
const ZOV = { m: null, sig: '', mat: null };
const ZCOL = [null, [.02, .6, .1], [.04, .25, 1], [1, .6, 0]];
function zoneOvMat() {
  if (ZOV.mat) return ZOV.mat;
  const c = mkCanvas(64, 64), g = c.getContext('2d');
  g.fillStyle = 'rgba(255,255,255,.55)'; g.fillRect(0, 0, 64, 64);
  g.strokeStyle = '#fff'; g.lineWidth = 6; g.strokeRect(3, 3, 58, 58);
  return (ZOV.mat = new THREE.MeshBasicMaterial({ map: ctex(c), vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, fog: false }));
}
function syncZoneOv() {
  const m = RD.mode, zm = m.k === 'zone' && !W.visit, sig = (W.visit ? 'v' : 'h') + W.ver + '|' + Z.ver + '|' + zm;
  if (ZOV.m) { const op = zm ? 1 : 1 - (RD.nv || 0) * .6; if (ZOV.m.material.opacity !== op) { ZOV.m.material.opacity = op; RD.dirty = true; } } // la nuit, les zones vides se font discrètes
  if (sig === ZOV.sig) return; ZOV.sig = sig; RD.dirty = true;
  if (ZOV.m) { scene.remove(ZOV.m); ZOV.m.geometry.dispose(); ZOV.m = null; }
  if (W.visit || !W.zone) return;
  if (zm) zoneDist();
  const P = [], C = [], U = [], h = .47;
  const quad = (x, y, c, a) => {
    const x0 = x + .5 - h, x1 = x + .5 + h, z0 = y + .5 - h, z1 = y + .5 + h;
    P.push(x0, 0, z0, x0, 0, z1, x1, 0, z1, x0, 0, z0, x1, 0, z1, x1, 0, z0);
    U.push(0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1);
    for (let k = 0; k < 6; k++) C.push(c[0], c[1], c[2], a);
  };
  for (let i = 0; i < N * N; i++) {
    const z = W.zone[i], x = i % N, y = i / N | 0;
    if (z) { const o = W.occ[i]; if (o && !zm) continue; quad(x, y, ZCOL[z], o ? .3 : zm ? .8 : .32); }
    else if (zm && !W.road[i] && W.zd[i] <= ZDEPTH && !W.occ[i] && tileOpen(x, y)) quad(x, y, [1, 1, 1], .22);
  }
  if (!P.length) return;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 4));
  ZOV.m = new THREE.Mesh(g, zoneOvMat()); ZOV.m.position.y = .04; ZOV.m.renderOrder = 3; scene.add(ZOV.m);
}

/* ---------- cartes d'info : circulation, pollution, valeur du terrain, bonheur, services, réseaux ---------- */
const INFO = { m: null, tex: null, data: new Uint8Array(N * N * 4), t: 0, k: '', heat: new Float32Array(N * N), v: new Float32Array(N * N), tip: '' };
function infoMesh() {
  if (INFO.m) return INFO.m;
  INFO.tex = new THREE.DataTexture(INFO.data, N, N, THREE.RGBAFormat); INFO.tex.encoding = THREE.sRGBEncoding; INFO.tex.magFilter = THREE.LinearFilter; INFO.tex.minFilter = THREE.LinearFilter;
  INFO.m = new THREE.Mesh(new THREE.PlaneGeometry(N, N).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: INFO.tex, transparent: true, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -4 }));
  INFO.m.position.set(N / 2, .07, N / 2); INFO.m.renderOrder = 51; INFO.m.visible = false; scene.add(INFO.m); return INFO.m;
}
const lerp3 = (st, v) => { v = clamp(v, 0, 1) * (st.length - 1); const i = Math.min(st.length - 2, Math.floor(v)), f = v - i, a = st[i], b = st[i + 1]; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f]; };
const GR_BAD = [[220, 38, 38], [245, 158, 11], [250, 204, 21], [34, 197, 94]]; // rouge -> vert
const GR_POL = [[250, 204, 21], [217, 119, 6], [120, 53, 15]];
const GR_TRAF = [[34, 197, 94], [250, 204, 21], [239, 68, 68], [127, 29, 29]];
function infoCompute(k) {
  const D = INFO.data, V = INFO.v; D.fill(0); V.fill(-1);
  const set = (i, c, a) => { const x = i % N, y = i / N | 0, o = ((N - 1 - y) * N + x) * 4; D[o] = c[0]; D[o + 1] = c[1]; D[o + 2] = c[2]; D[o + 3] = a; };
  const cx = b => b.x + BT[b.t].w / 2, cy = b => b.y + BT[b.t].d / 2, own = i => tileOpen(i % N, i / N | 0);
  const B2 = W.bld, isRes = b => b.t === 'maison' || b.t === 'zr';
  let tip = '';
  const polAt = (() => {
    const src = B2.filter(b => b.t === 'zi' || b.t === 'usine' || b.t === 'centrale' || b.t === 'dechets').map(b => [cx(b), cy(b), b.t === 'zi' ? (.6 + (b.lvl || 1) * .5) * indPolK() : b.t === 'usine' ? 3 * indPolK() : 2]);
    return (x, y) => { let p = 0; for (const [a, c, s] of src) { const d = Math.hypot(a - x, c - y); if (d < 5) p += s * (1 - d / 5); } return p + INFO.heat[idx(Math.min(N - 1, x | 0), Math.min(N - 1, y | 0))] * .25; };
  })();
  if (k === 'traf') {
    let hot = 0;
    for (let i = 0; i < N * N; i++) if (W.road[i] && own(i)) { const h = INFO.heat[i]; V[i] = h; if (h > 1.2) hot++; set(i, lerp3(GR_TRAF, h / 1.8), 235); }
    tip = hot > 6 ? 'Des bouchons en rouge : ajoute des routes pour donner d\'autres chemins aux voitures.' : 'La circulation est fluide.';
  } else if (k === 'pol') {
    let worst = 0;
    for (let i = 0; i < N * N; i++) { if (!own(i)) continue; const p = polAt(i % N + .5, (i / N | 0) + .5); V[i] = p; worst = Math.max(worst, p); if (p > .25) set(i, lerp3(GR_POL, p / 5), Math.min(225, 70 + p * 45)); }
    const sick = B2.filter(b => isRes(b) && polAt(cx(b), cy(b)) > 1.5).length;
    tip = sick ? `${sick} habitation${sick > 1 ? 's' : ''} respire${sick > 1 ? 'nt' : ''} la fumée des usines : éloigne les industries des maisons.` : worst > .3 ? 'Les fumées restent loin des maisons. Bravo !' : 'L\'air est pur partout.';
  } else if (k === 'val') {
    const parks = B2.filter(b => BT[b.t].cat === 'parc' || BT[b.t].cat === 'cult');
    for (let i = 0; i < N * N; i++) {
      if (!own(i) || W.road[i]) continue; const x = i % N + .5, y = (i / N | 0) + .5; let be = 0;
      for (const p of parks) { const d = BT[p.t]; if (Math.hypot(cx(p) - x, cy(p) - y) <= d.r + 1) be += d.b * parcK(); }
      const v = clamp(.18 + be / 14 - polAt(x, y) * .08, 0, 1); V[i] = v; set(i, lerp3(GR_BAD, v), 200);
    }
    tip = parks.length ? 'Les parcs, fontaines et écoles font monter la valeur : les quartiers verts grandissent plus haut.' : 'Pose des parcs : la valeur du terrain monte et les immeubles grandissent.';
  } else if (k === 'hap') {
    let sad = 0;
    for (const b of B2) { if (!isRes(b) || b.bt) continue; const h = b.st && b.st.hap != null ? b.st.hap : 1, d = BT[b.t]; if (h < .5) sad++; for (let y = b.y; y < b.y + d.d; y++) for (let x = b.x; x < b.x + d.w; x++) { V[idx(x, y)] = h; set(idx(x, y), lerp3(GR_BAD, (h - .3) / .7), 175); } }
    tip = sad ? `${sad} habitation${sad > 1 ? 's sont' : ' est'} malheureuse${sad > 1 ? 's' : ''} : il leur manque des services ou de l'air pur.` : 'Tes habitants sont heureux !';
  } else if (k === 'svc') {
    const sv = B2.filter(b => BT[b.t].cat === 'svc' && b.st && b.st.conn), kinds = ['feu', 'pol', 'san'].filter(s2 => BT[{ feu: 'pompiers', pol: 'police', san: 'clinique' }[s2]].l <= G.lvl);
    let miss = 0;
    for (let i = 0; i < N * N; i++) {
      if (!own(i) || W.road[i]) continue; const x = i % N + .5, y = (i / N | 0) + .5, got = new Set();
      for (const b of sv) { const d = BT[b.t]; if (Math.hypot(cx(b) - x, cy(b) - y) <= svcR(d)) got.add(d.s); }
      const n = kinds.filter(q => got.has(q)).length, v = kinds.length ? n / kinds.length : 1; V[i] = v; set(i, lerp3(GR_BAD, v), 190);
    }
    for (const b of B2) if (isRes(b) && b.st && kinds.some(q => !(b.st.cov && b.st.cov[q]))) miss++;
    tip = !kinds.length ? 'Les services se débloquent au niveau 4.' : miss ? `${miss} habitation${miss > 1 ? 's ne sont' : ' n\'est'} pas protégée${miss > 1 ? 's' : ''} : pompiers, police ou clinique trop loin.` : 'Toute ta ville est protégée.';
  } else if (k === 'net') {
    let bad = 0;
    for (let i = 0; i < N * N; i++) if (W.road[i] && own(i)) { V[i] = W.conn[i] ? 1 : 0; set(i, W.conn[i] ? [56, 189, 248] : [239, 68, 68], W.conn[i] ? 140 : 220); }
    for (const b of B2) { if (b.bt || b.t === 'panneau') continue; const s2 = b.st || {}, d = BT[b.t], ok = s2.conn !== false && !(s2.lack && Object.keys(s2.lack).length); if (!ok) bad++; for (let y = b.y; y < b.y + d.d; y++) for (let x = b.x; x < b.x + d.w; x++) { V[idx(x, y)] = ok ? 1 : 0; set(idx(x, y), ok ? [34, 197, 94] : [239, 68, 68], ok ? 150 : 235); } }
    const lu = ['elec', 'eau', 'dech'].find(u => CITY.util[u] && CITY.util[u].on && CITY.util[u].d > CITY.util[u].s);
    tip = lu ? { elec: 'Pas assez d\'électricité : construis des centrales.', eau: 'Pas assez d\'eau : construis des châteaux d\'eau.', dech: 'Trop de déchets : construis des déchetteries.' }[lu] : bad ? `${bad} bâtiment${bad > 1 ? 's' : ''} en rouge : relie-les à une route reliée à la mairie.` : 'Tout est branché : eau, électricité, déchets et routes.';
  }
  INFO.tip = tip; INFO.tex.needsUpdate = true;
}
function syncInfo(dt) {
  // circulation : on mesure en continu où roulent les voitures (moyenne glissante)
  const H = INFO.heat, kd = Math.exp(-dt / 6); for (let i = 0; i < N * N; i++) H[i] *= kd;
  for (const c of TR.cars) if (inMap(c.x, c.y)) H[idx(c.x, c.y)] += dt / 6;
  const on = RD.mode.k === 'info' && !W.visit;
  if (!on) { if (INFO.m && INFO.m.visible) { INFO.m.visible = false; RD.dirty = true; } return; }
  const m = infoMesh(), k = RD.mode.m;
  m.material.depthTest = !(k === 'hap' || k === 'net');
  INFO.t -= dt; if (INFO.t <= 0 || INFO.k !== k) { INFO.t = .6; INFO.k = k; infoCompute(k); emit('infoTip', INFO.tip); }
  m.visible = true; RD.dirty = true;
}
function infoAt(x, y) { return inMap(x, y) ? INFO.v[idx(x, y)] : -1; }

/* ---------- bulles au-dessus des bâtiments ---------- */
let HUDR = [], HUDT = 0;
function hudRects() {
  const t = performance.now(); if (t - HUDT < 500) return; HUDT = t;
  HUDR = ['topbar', 'util', 'obj', 'rcol', 'mainbar', 'modebar', 'visit'].map(id => { const e = document.getElementById(id); if (!e || e.classList.contains('hide')) return null; const r = e.getBoundingClientRect(); return r.width && r.height ? { left: r.left - RD.ox, right: r.right - RD.ox, top: r.top - RD.oy, bottom: r.bottom - RD.oy } : null; }).filter(Boolean);
}
function underHud(x, y, r) { for (const q of HUDR) if (x + r > q.left && x - r < q.right && y + r > q.top && y - r < q.bottom) return true; return false; }
function bubbleOf(b) {
  if (W.visit) return null;
  const d = BT[b.t];
  if (b.dmg && !W.visit) return isDmg(b) ? { ic: 'repair', k: 'dmg' } : { ic: DIS[b.dmg.k].ic, k: 'dmg' };
  if (b.bt || b.up) return null;
  if (d.z) { const s = b.st || {}; if (!s.conn) return { ic: 'road', k: 'warn', z: 1 }; if (s.lack) for (const u of ['elec', 'eau', 'dech']) if (s.lack[u]) return { ic: u, k: 'warn', z: 1 }; return null; }
  if (b.t === 'aeroport' && !W.visit) { const a = G.air; if (a && !a.back && a.crates.some(c => !c.ok && has(c.it) >= c.n)) return { ic: 'plane', k: 'col' }; }
  if (d.cat === 'ind') { const r = factoryReady(b); if (r.length) return { ic: r[0].it, n: r.length, k: 'col' }; }
  if (d.cat === 'com' && b.dn.length) return { ic: b.dn[0], n: b.dn.length, k: 'col' };
  // usines et magasins : on voit ce qui se fabrique (avec le temps qui avance), ou « Zzz » s'ils ne font rien
  if ((d.cat === 'ind' || d.cat === 'com') && !isDmg(b) && b.st && b.st.conn !== false) {
    const act = d.cat === 'ind' ? b.sl.filter(s => s && s.e > now()) : b.q.slice(0, 1), tn = now();
    if (act.length) { const s = act.reduce((a, c) => a.e < c.e ? a : c), D = dur(IT[s.it].t); return { ic: s.it, k: 'work', p: clamp(1 - (s.e - tn) / D, 0, 1), n: d.cat === 'ind' ? act.length : b.q.length }; }
    if (d.cat === 'ind') return { ic: 'zzz', k: 'idle' }; // « zzZ » seulement pour les usines, sinon l'écran déborde
  }
  if (b.t === 'maison') {
    if (b.pend) return { ic: 'coin', k: 'col' };
    if (b.st && !b.st.conn) return { ic: 'road', k: 'warn' };
    if (b.st && b.st.lack) { for (const u of ['elec', 'eau', 'dech']) if (b.st.lack[u]) return { ic: u, k: 'warn' }; }
    if (b.lvl < RES_MAX && b.req && hasAll(b.req) && !resBlockers(b).length) return { ic: 'up', k: 'col' };
  }
  if (b.t === 'mairie' && G.tax >= Math.max(20, CITY.cap * .08)) return { ic: 'coin', k: 'col', n: 0 };
  if (b.t === 'marche' && G.mk.list.some(l => l.sold)) return { ic: 'coin', k: 'col' };
  if (b.t === 'gare' && G.orders.some(o => !(o.wait > now()) && hasAll(o.need))) return { ic: 'ship', k: 'col' };
  if (b.t === 'entrepot' && storageUsed() >= storageCap()) return { ic: 'box', k: 'warn' };
  if (d.cat !== 'parc' && b.st && b.st.conn === false && b.t !== 'panneau') return { ic: 'road', k: 'warn' };
  return null;
}
function drawOverlay() {
  const c = ox, dpr = RD.dpr, z = RD.cam.z, m = RD.mode;
  c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, ov.width, ov.height); c.setTransform(dpr, 0, 0, dpr, 0, 0);
  RD.bubbles = []; RD.sales = []; RD.tags = [];
  if (m.k !== 'view' || RD.boot || (UI.cur && UI.cur.rad)) return; // usine ouverte : rien d'autre par-dessus
  hudRects();
  if (z < 1.05 && !W.visit) drawDists(c, z);
  if (FOL.c) { // l'étiquette au-dessus de la voiture suivie
    carXY(FOL.c, _fp); const [px, py, dz] = toScreen(_fp[0], _fp[1], .35);
    if (dz < 1) {
      const t = (FOL.c.nm || '').split(' ')[0] || 'Ici', fs = 13; c.font = `700 ${fs}px Inter,sans-serif`; const w = c.measureText(t).width + 18, h = 24, y0 = py - 34 + Math.sin(RD.t * 4) * 2;
      c.save(); c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 6; c.fillStyle = '#2563eb'; c.beginPath(); c.roundRect(px - w / 2, y0, w, h, 12); c.fill();
      c.beginPath(); c.moveTo(px - 6, y0 + h - 1); c.lineTo(px, y0 + h + 7); c.lineTo(px + 6, y0 + h - 1); c.fill(); c.restore();
      c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, px, y0 + h / 2 + .5);
    }
  }
  const bs = clamp(34 * Math.sqrt(z), 26, 46), list = [], zsp = [];
  for (const b of W.bld) {
    const bb = bubbleOf(b); if (!bb) continue;
    if (bb.k === 'warn' && z < (bb.z ? 1.5 : .75) || (bb.k === 'work' || bb.k === 'idle') && z < .6) continue;
    const d = BT[b.t], h = bHeight(b) + .15;
    const [sx, sy1, dz] = toScreen(b.x + d.w / 2, b.y + d.d / 2, h); if (dz > 1) continue;
    const [, syB] = toScreen(b.x + d.w / 2, b.y + d.d / 2, 0), sy0 = Math.max(sy1, Math.min(syB - 30, 120));
    if (sx < -40 || sy0 < -40 || sx > RD.W + 40 || sy0 > RD.H + 40) continue;
    const calm = bb.k === 'work' || bb.k === 'idle', sy = sy0 - bs * .45 + Math.sin(RD.t * (calm ? 1.5 : 3) + b.id) * (calm ? 1.5 : 3), r = bb.k === 'warn' ? bs * .32 : calm ? bs * .4 : bs / 2;
    if (underHud(sx, sy, r)) continue;
    if (bb.z) { if (zsp.length >= 4 || zsp.some(q => Math.hypot(q[0] - sx, q[1] - sy) < 170)) continue; zsp.push([sx, sy]); } // quartiers en panne : quelques alertes espacées suffisent
    list.push({ b, bb, sx, sy, r });
  }
  list.sort((a, b) => a.sy - b.sy);
  for (const { b, bb, sx, sy, r } of list) {
    if (bb.k === 'work' || bb.k === 'idle') { // petite bulle calme : en train de fabriquer / ne fait rien
      c.save(); c.translate(sx, sy);
      c.shadowColor = 'rgba(0,0,0,.3)'; c.shadowBlur = 5; c.shadowOffsetY = 2;
      c.fillStyle = bb.k === 'idle' ? 'rgba(236,241,248,.95)' : '#ffffff';
      c.beginPath(); c.arc(0, 0, r, 0, 7); c.moveTo(-5, r - 2); c.lineTo(0, r + 6); c.lineTo(5, r - 2); c.fill(); c.shadowColor = 'transparent';
      if (bb.k === 'work') {
        const im = IMG[bb.ic]; if (im && im.complete) c.drawImage(im, -r * .66, -r * .66, r * 1.32, r * 1.32);
        c.lineWidth = 3.5; c.lineCap = 'round'; c.strokeStyle = 'rgba(30,50,80,.18)'; c.beginPath(); c.arc(0, 0, r + 1.5, 0, 7); c.stroke();
        c.strokeStyle = '#33c94a'; c.beginPath(); c.arc(0, 0, r + 1.5, -Math.PI / 2, -Math.PI / 2 + Math.max(.05, bb.p) * Math.PI * 2); c.stroke();
        if (bb.n > 1) { c.fillStyle = '#2f86e8'; c.beginPath(); c.arc(r * .8, -r * .75, 8, 0, 7); c.fill(); c.fillStyle = '#fff'; c.font = '800 10px Inter,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(bb.n, r * .8, -r * .75 + .5); }
      } else {
        c.fillStyle = '#5d6f8c'; c.textAlign = 'center'; c.textBaseline = 'middle';
        const f = Math.round(r * .62), ph = RD.t * 1.6 + b.id;
        c.font = `800 ${f}px Inter,sans-serif`; c.fillText('z', -r * .38, r * .18 + Math.sin(ph) * 1.2);
        c.font = `800 ${Math.round(f * 1.15)}px Inter,sans-serif`; c.fillText('z', 0, -r * .02 + Math.sin(ph + 1) * 1.2);
        c.font = `800 ${Math.round(f * 1.35)}px Inter,sans-serif`; c.fillText('Z', r * .4, -r * .26 + Math.sin(ph + 2) * 1.2);
      }
      c.restore(); RD.bubbles.push({ b, sx, sy, r: r + 8 }); continue;
    }
    c.save(); c.translate(sx, sy);
    c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 6; c.shadowOffsetY = 2;
    c.fillStyle = bb.k === 'warn' ? '#ff4d4d' : bb.k === 'dmg' ? '#ff8a1f' : bb.k === 'info' ? '#2f86e8' : '#ffffff';
    c.beginPath(); c.arc(0, 0, r, 0, 7); c.moveTo(-6, r - 2); c.lineTo(0, r + 8); c.lineTo(6, r - 2); c.fill();
    c.shadowColor = 'transparent'; c.lineWidth = 2; c.strokeStyle = bb.k === 'col' ? '#2f86e8' : 'rgba(255,255,255,.9)'; c.beginPath(); c.arc(0, 0, r - 1, 0, 7); c.stroke();
    const im = IMG[bb.ic]; if (im && im.complete) c.drawImage(im, -r * .72, -r * .72, r * 1.44, r * 1.44);
    if (bb.n > 1) { c.fillStyle = '#ff3b30'; c.beginPath(); c.arc(r * .75, -r * .7, 9, 0, 7); c.fill(); c.fillStyle = '#fff'; c.font = '800 11px Inter,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(bb.n, r * .75, -r * .7 + .5); }
    c.restore();
    if (bb.k !== 'warn') RD.bubbles.push({ b, sx, sy, r: r + 6 });
  }
  if (!W.visit) for (let k = 0; k < NB * NB; k++) if (blockBuyable(k)) {
    const bx = k % NB, by = k / NB | 0, [sx, sy, dz] = toScreen(bx * BS + BS / 2, by * BS + BS / 2, .9);
    if (dz > 1 || sx < 16 || sy < 16 || sx > RD.W - 16 || sy > RD.H - 16 || underHud(sx, sy, 17)) continue;
    RD.sales.push({ k, sx, sy });
    // petit bouton rond « + » : agrandir la ville ici
    const r = 13, fy = sy + Math.sin(RD.t * 2 + k) * 1.5;
    c.save(); c.translate(sx, fy);
    c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 5; c.shadowOffsetY = 2;
    c.fillStyle = '#ffffff'; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.shadowColor = 'transparent';
    c.fillStyle = '#3cbf3a'; c.beginPath(); c.arc(0, 0, r - 3, 0, 7); c.fill();
    c.strokeStyle = '#fff'; c.lineWidth = 3.2; c.lineCap = 'round'; c.beginPath(); c.moveTo(-5, 0); c.lineTo(5, 0); c.moveTo(0, -5); c.lineTo(0, 5); c.stroke();
    c.restore();
  }
  if (G.set.lbl !== 0) drawTags(c, z);
  if (RD.hint) {
    const b = G.bld.find(x => x.t === RD.hint);
    if (b) {
      const d = BT[b.t], [sx, sy] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 4.5) + .9), bob = Math.sin(RD.t * 5) * 7;
      c.save(); c.translate(sx, sy - 12 + bob); c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 8;
      c.fillStyle = '#ffcc00'; c.strokeStyle = '#fff'; c.lineWidth = 3;
      c.beginPath(); c.moveTo(-11, -26); c.lineTo(11, -26); c.lineTo(11, -8); c.lineTo(20, -8); c.lineTo(0, 12); c.lineTo(-20, -8); c.lineTo(-11, -8); c.closePath(); c.fill(); c.shadowColor = 'transparent'; c.stroke();
      c.restore();
    }
  }
}

const TAG_PRI = { spe: 0, ind: 1, com: 2, util: 3, svc: 4, parc: 5, res: 6 };
/* noms des quartiers, visibles quand on regarde la ville de loin */
let DCACHE = { t: 0, L: [] };
function drawDists(c, z) {
  if (performance.now() - DCACHE.t > 3000) DCACHE = { t: performance.now(), L: distStats().filter(d => d.n >= 4) };
  const a = clamp((1.05 - z) / .2, 0, 1); if (a <= 0 || !DCACHE.L.length) return;
  const fs = clamp(17 * Math.sqrt(z / .8), 12, 19);
  c.save(); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.globalAlpha = a;
  if ('letterSpacing' in c) c.letterSpacing = '1.5px';
  const done = [];
  for (const d of DCACHE.L) {
    const bx = d.i % NB, by = d.i / NB | 0, [sx, sy, dz] = toScreen(bx * BS + BS / 2, by * BS + BS / 2, 1.4); if (dz > 1) continue;
    if (sx < -90 || sy < -30 || sx > RD.W + 90 || sy > RD.H + 30 || underHud(sx, sy, 40)) continue;
    const t1 = d.name.toUpperCase(), t2 = d.pop ? fmt(d.pop) + ' hab.' : d.jobs ? fmt(d.jobs) + ' emplois' : '';
    c.font = `800 ${fs}px Inter,sans-serif`;
    const w = c.measureText(t1).width / 2 + 6, rr = { l: sx - w, r: sx + w, t: sy - fs * .7, b: sy + fs * 1.5 };
    if (done.some(q => rr.l < q.r && rr.r > q.l && rr.t < q.b && rr.b > q.t)) continue; // deux noms ne se chevauchent jamais
    done.push(rr); c.lineWidth = 4.5; c.strokeStyle = 'rgba(15,23,42,.6)'; c.strokeText(t1, sx, sy); c.fillStyle = '#fff'; c.fillText(t1, sx, sy);
    if (t2) { c.font = `600 ${fs * .68}px Inter,sans-serif`; c.lineWidth = 3.5; c.strokeText(t2, sx, sy + fs * .95); c.fillStyle = '#e2e8f0'; c.fillText(t2, sx, sy + fs * .95); }
  }
  c.restore();
}
function drawTags(c, z) {
  RD.tags = [];
  if (z < 1.2) return; // vue de loin : pas d'étiquettes, la ville reste lisible
  const placed = RD.bubbles.map(bb => ({ l: bb.sx - bb.r, r: bb.sx + bb.r, t: bb.sy - bb.r, b: bb.sy + bb.r }));
  const list = [];
  for (const b of W.bld) {
    const d = BT[b.t];
    if (d.z || d.cat === 'res' && z < 2.4) continue;
    if ((b.t === 'banc' || b.t === 'bosquet' || b.t === 'fontaine') && z < 1.1) continue;
    const [sx, sy, dz] = toScreen(b.x + d.w / 2, b.y + d.d / 2, 0); if (dz > 1) continue;
    if (sx < -60 || sy < -20 || sx > RD.W + 60 || sy > RD.H + 20) continue;
    list.push({ b, d, sx, sy, p: TAG_PRI[d.cat] });
  }
  list.sort((a, b) => a.p - b.p || b.sy - a.sy);
  const fs = clamp(11 * Math.sqrt(z), 10, 13);
  c.font = `700 ${fs}px Inter,sans-serif`; c.textBaseline = 'middle'; c.textAlign = 'left';
  let shown = 0; const maxT = z < 1.8 ? 5 : 8;
  for (const it of list) {
    if (shown >= maxT) break;
    const ci = catOf(it.b), txt = shortName(it.b), lv = it.d.cat === 'res' ? String(it.b.lvl || 1) : '';
    const tw = c.measureText(txt).width, h = fs + 9, ic2 = h - 4, w = ic2 + tw + 12 + (lv ? h - 2 : 0);
    const x0 = it.sx - w / 2, y0 = it.sy + 4, rr = { l: x0 - 2, r: x0 + w + 2, t: y0 - 2, b: y0 + h + 2 };
    if (placed.some(q => rr.l < q.r && rr.r > q.l && rr.t < q.b && rr.b > q.t) || underHud(it.sx, y0 + h / 2, w / 2)) continue;
    placed.push(rr); RD.tags.push({ ...rr, bld: it.b }); shown++;
    c.save(); c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 5; c.shadowOffsetY = 1.5;
    c.fillStyle = 'rgba(16,20,26,.84)'; c.beginPath(); c.roundRect(x0, y0, w, h, 6); c.fill(); c.shadowColor = 'transparent';
    c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 1; c.stroke();
    c.fillStyle = ci.c; c.beginPath(); c.arc(x0 + h / 2, y0 + h / 2, ic2 / 2, 0, 7); c.fill();
    const im = IMG[ci.ic]; if (im && im.complete) { c.drawImage(im, x0 + h / 2 - ic2 * .36, y0 + h / 2 - ic2 * .36, ic2 * .72, ic2 * .72); }
    c.fillStyle = '#eef2f6'; c.fillText(txt, x0 + ic2 + 7, y0 + h / 2 + .5);
    if (lv) { const lx = x0 + w - h / 2 - 1; c.fillStyle = ci.c; c.beginPath(); c.arc(lx, y0 + h / 2, (h - 6) / 2, 0, 7); c.fill(); c.fillStyle = '#fff'; c.textAlign = 'center'; c.fillText(lv, lx, y0 + h / 2 + .5); c.textAlign = 'left'; }
    c.restore();
  }
}

/* ---------- compteur d'images par seconde (IPS) ---------- */
const FPS = { n: 0, t0: 0, el: null, worst: 0 };
function fpsTick(t) {
  if (!G || G.set.fps === false) { if (FPS.el && FPS.el.classList.contains('on')) FPS.el.classList.remove('on'); return; }
  if (!FPS.el) { FPS.el = document.getElementById('fpsW'); if (!FPS.el) return; }
  if (!FPS.t0) FPS.t0 = t;
  FPS.n++; FPS.worst = Math.max(FPS.worst, t - (FPS.last || t)); FPS.last = t;
  if (t - FPS.t0 >= 1000) {
    const f = Math.round(FPS.n * 1000 / (t - FPS.t0)), c = f >= 50 ? '#4ade80' : f >= 30 ? '#fbbf24' : '#f87171';
    const q = { haute: 'Haute', moyenne: 'Moyenne', basse: 'Basse', eco: 'Économie' }[POST.q] || POST.q, au = !G.set.gq || G.set.gq === 'auto';
    FPS.el.innerHTML = `<b style="color:${c}">${f} IPS</b> <i>· ${q}${au ? ' (auto)' : ''} · ${Math.round(RD.dpr * 100) / 100}x</i>`;
    FPS.el.classList.add('on'); FPS.n = 0; FPS.t0 = t; FPS.worst = 0;
  }
}
/* ---------- boucle d'affichage ---------- */
let lastF = performance.now(), syncN = 0, gVer = -1;
function frame(t) {
  requestAnimationFrame(frame);
  const raw = t - lastF, dt = Math.min(.05, raw / 1000); lastF = t; RD.t += dt;
  autoQuality(t, raw);
  fpsTick(t);
  if (RD.anim) {
    const a = RD.anim, k = Math.min(1, (t - a.t0) / a.d), e = 1 - Math.pow(1 - k, 3);
    RD.cam.x = a.fx + (a.tx - a.fx) * e; RD.cam.y = a.fy + (a.ty - a.fy) * e; RD.cam.z = a.fz + (a.tz - a.fz) * e;
    if (a.tr != null) RD.cam.rot = a.fr + (a.tr - a.fr) * e;
    updCam();
    if (k >= 1) RD.anim = null;
  } else if (RD.boot) { RD.cam.rot += dt * .07; updCam(); } // accueil : la caméra tourne doucement autour de la ville
  if (!G) return;
  if (gVer !== W.ver) { gVer = W.ver; syncGround(); syncTrees3D(); syncBuildings(); }
  else if (++syncN % 15 === 0) syncBuildings();
  if (++zchN % 6 === 0 || zchN === 0) zoneChunks();
  const n = Math.round(nightness() * 20) / 20; if (n !== RD.night) { RD.night = n; applyNight(n); }
  syncOverlay(); syncZoneOv(); syncInfo(dt);
  for (let s2 = 0; s2 < SIM.k; s2++) { stepTraffic(dt); stepHW(dt); } // pause : tout s'arrête ; x2, x3 : la ville va plus vite
  stepFollow(dt); drawTraffic(); stepBoats(dt); stepSkyLife(dt); stepDisaster(dt); stepTakeoff(dt);
  const now2 = performance.now();
  for (const [id, e] of BG) {
    const g = e.g, pop = RD.pops.get(id);
    if (pop) { const k = (now2 - pop) / 650; if (k >= 1) { RD.pops.delete(id); g.scale.set(1, 1, 1); } else { const w = Math.exp(-4.5 * k) * Math.sin(k * Math.PI * 3.4), sx = 1 + .075 * w; g.scale.set(sx, 1 - .13 * w, sx); } RD.dirty = true; }
    const dr = RD.drops.get(id);
    if (dr) { const k = (now2 - dr.t0) / 700; if (k >= 1) { RD.drops.delete(id); g.position.y = 0; } else { g.position.y = (1 - bounceOut(k)) * dr.h; if (!dr.hit && k > .36) { dr.hit = 1; if (e.b) landFx(e.b); } } RD.dirty = true; }
    const ri = RD.rise.get(id);
    if (ri) { const k = (now2 - ri) / 750; if (k >= 1) { RD.rise.delete(id); g.scale.set(1, 1, 1); } else { const q = k - 1, ey = 1 + 2.3 * q * q * q + 1.3 * q * q; g.scale.set(1, Math.max(.04, ey), 1); } RD.dirty = true; }
    const b = e.b;
    if (g.userData.moving) g.traverse(o => { const u = o.userData; if (!u) return; if (u.spin) o.rotation.z += u.spin * dt; else if (u.jib) o.rotation.y = Math.sin(RD.t * .32 + id * 1.7) * 1.3 + id; else if (u.grow && b) o.scale.y = .1 + .9 * siteProg(b); else if (u.airPlane) o.visible = W.visit || !((G.air && G.air.back > now()) || TKO.g); });
    if (!b) continue;
    if (b.dmg && !W.visit) {
      const d2 = BT[b.t], burning = b.dmg.k === 'feu' && b.dmg.t > now(), h2 = burning ? Math.min(g.userData.h, 3.5) : .3;
      if (burning) for (let i = 0; i < 3; i++) if (R() < dt * 14) PT3.list.length < PCAP - 60 && PT3.list.push({ x: b.x + .2 + R() * (d2.w - .4), y: h2 * (.3 + R() * .7), z: b.y + .2 + R() * (d2.d - .4), k: 'fire', t: 0, life: .6 + R() * .5, vx: (R() - .5) * .1, vy: .8 + R() * .6, vz: (R() - .5) * .1, s: .55, s1: .12, c: [1, .4 + R() * .4, .08] });
      if ((burning || b.dmg.k === 'feu') && R() < dt * (burning ? 5 : 1.2)) PT3.list.length < PCAP - 60 && PT3.list.push({ x: b.x + d2.w / 2 + (R() - .5), y: h2 + .2, z: b.y + d2.d / 2 + (R() - .5), k: 'smoke', t: 0, life: 4, vx: .12, vy: .45, vz: -.05, s: .6, s1: 2.2, c: [.16, .15, .15] });
    }
    if ((b.bt || b.up) && R() < dt * 1.5) fx(b.x + R() * BT[b.t].w, .1, b.y + R() * BT[b.t].d, 'dust');
    if (g.userData.smoke && g.userData.smoke.length && R() < dt * 2.2 && !b.bt && !b.up) {
      const active = b.t !== 'usine' || (b.sl && b.sl.some(s2 => s2 && s2.e > now()));
      if (active) for (const [sx, sy, sz, k] of g.userData.smoke) { const cs = Math.cos(g.rotation.y), sn = Math.sin(g.rotation.y); fx(g.position.x + sx * cs + sz * sn, sy, g.position.z - sx * sn + sz * cs, k); }
    }
  }
  { // voile : blanc pour poser un bâtiment, sombre (avec un trou de lumière) quand une usine est ouverte
    const U2 = WASH.material.uniforms, wa = U2.a, rad = typeof UI !== 'undefined' && UI.cur && UI.cur.rad && RD.mode.k === 'view', tgt = RD.mode.k === 'place' ? .62 : rad ? .62 : RD.mode.k === 'info' ? .55 : 0;
    if (RD.mode.k === 'place' || RD.mode.k === 'info') { U2.col.value.setRGB(.9, .91, .93); U2.hr.value = 0; }
    else if (rad) { U2.col.value.setRGB(.01, .03, .08); const b = UI.cur.p, d = BT[b.t], [hx, hy] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 3) * .4); U2.cen.value.set(hx * RD.dpr, (RD.H - hy) * RD.dpr); U2.hr.value = Math.max(d.w, d.d) * 17 * RD.cam.z * RD.dpr; }
    if (Math.abs(wa.value - tgt) > .004) { wa.value += (tgt - wa.value) * Math.min(1, dt * 9); RD.dirty = true; } else wa.value = tgt; WASH.visible = wa.value > .01;
  }
  if (OVL.g && RD.gPop) { const k = (performance.now() - RD.gPop) / 260; if (k >= 1) { RD.gPop = 0; OVL.g.scale.set(1, 1, 1); } else { const sc = 1 + Math.sin(k * Math.PI) * .07; OVL.g.scale.set(sc, sc, sc); } }
  for (const r of RIPS) { const u = r.userData; if (!u.t0) continue; const k = (now2 - u.t0) / 620; if (k < 0) continue; if (k >= 1) { u.t0 = 0; r.visible = false; continue; } const s = u.size * (.6 + .9 * (1 - (1 - k) * (1 - k))); r.visible = true; r.scale.set(s, s, 1); r.material.opacity = .85 * (1 - k); }
  if (RD.shake) { const k = (now2 - RD.shake.t0) / 380; updCam(); if (k >= 1) RD.shake = null; else { const a = RD.shake.a * (1 - k) * (1 - k); camera.position.y += Math.sin(k * 48) * a; camera.position.x += Math.sin(k * 37 + 1) * a * .5; } }
  const sel = RD.sel && BG.get(RD.sel.id);
  if (sel) { const d = BT[RD.sel.t], s = 1 + Math.sin(RD.t * 5) * .03; selRing.visible = true; selRing.material.color.set(catOf(RD.sel).c); selRing.position.set(sel.g.position.x, .075, sel.g.position.z); selRing.scale.set(d.w * .72 * s, d.d * .72 * s, 1); } else selRing.visible = false;
  stepParts(dt); PT3.pts.material.uniforms.scale.value = RD.H * RD.dpr * .5 / Math.tan(15 * DEG);
  sea.material.uniforms.t.value = RD.t;
  for (const cl of SKY.clouds) { cl.position.x += cl.userData.v * dt; if (cl.position.x > N + 110) cl.position.x = -110; }
  const cz = RD.cam.z, cop = cz < .7 ? .45 * (1 - cz / .7) : (.26 + Math.max(0, .5 - RD.el) * .9) * sstep(1.5, 2.2, cz); for (const cl of SKY.clouds) cl.material.opacity = cop * (1 - RD.nv * .6);
  SKY.shadow.material.map.offset.set(-RD.t * .0035, RD.t * .001); SKY.shadow.material.opacity = .16 * (1 - RD.nv);
  if (RD.dirty || t - RD.shadowT > 1000) { renderer.shadowMap.needsUpdate = true; RD.dirty = false; RD.shadowT = t; }
  renderFrame();
  drawOverlay(); if (RD.mode.k === 'place') placeBtns(); else if (UI.cur && UI.cur.rad) radPos();
}

/* ---------- toucher : glisser, pincer, tourner, toucher ---------- */
const PTR = new Map();
let gest = null;
const loc = e => [e.clientX - RD.ox, e.clientY - RD.oy];
function hitBuilding(sx, sy) {
  const ray = rayAt(sx, sy), objs = []; for (const [, e] of BG) if (e.g.visible) objs.push(e.g);
  const hit = ray.intersectObjects(objs, true)[0];
  if (hit) { let o = hit.object; while (o && o.userData.bid == null) o = o.parent; if (o) return W.bld.find(b => b.id === o.userData.bid) || null; }
  const [x, y] = s2t(sx, sy); if (!inMap(x, y)) return null; const id = W.occ[idx(x, y)]; return id ? W.bld.find(b => b.id === id) || null : null;
}
cv.addEventListener('pointerdown', e => {
  try { cv.setPointerCapture(e.pointerId); } catch (er) { }
  const [sx, sy] = loc(e); PTR.set(e.pointerId, { x: sx, y: sy });
  RD.anim = null;
  if (PTR.size === 1) {
    const m = RD.mode, g0 = groundAt(sx, sy);
    gest = { k: 'pan', x0: sx, y0: sy, t0: performance.now(), moved: 0, gx: g0[0], gy: g0[1] };
    if (m.k === 'view' && !W.visit) gest.lp = setTimeout(() => longPress(sx, sy), 430);
    if (m.k === 'place') {
      const [tx, ty] = s2t(sx, sy), d = BT[m.t];
      if (tx >= m.x - 1 && tx <= m.x + d.w && ty >= m.y - 1 && ty <= m.y + d.d) { gest.k = 'ghost'; gest.ox = tx - m.x; gest.oy = ty - m.y; }
    } else if (m.k === 'road' || m.k === 'zone') { gest.k = 'paint'; paintAt(sx, sy); }
  } else if (PTR.size === 2) {
    const [a, b] = [...PTR.values()];
    if (gest && gest.lp) clearTimeout(gest.lp);
    if (gest && gest.k === 'paint') endPaint();
    const mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2, gm = groundAt(mx, my);
    gest = { k: 'pinch', d0: Math.hypot(a.x - b.x, a.y - b.y) || 1, a0: Math.atan2(b.y - a.y, b.x - a.x), z0: RD.cam.z, r0: RD.cam.rot, gx: gm[0], gy: gm[1], moved: 99 };
    RD.pinch = true;
  }
});
function keepUnder(sx, sy, gx, gy) { for (let i = 0; i < 2; i++) { const [x, z] = groundAt(sx, sy); RD.cam.x += gx - x; RD.cam.y += gy - z; updCam(); } }
cv.addEventListener('pointermove', e => {
  const [sx, sy] = loc(e), p = PTR.get(e.pointerId);
  if (!p) { if ((RD.mode.k === 'road' || RD.mode.k === 'zone') && e.pointerType === 'mouse') { const [x, y] = s2t(sx, sy); RD.mode.hx = x; RD.mode.hy = y; } return; }
  p.x = sx; p.y = sy;
  if (!gest) return;
  if (gest.k === 'pinch' && PTR.size >= 2) {
    const [a, b] = [...PTR.values()];
    const d = Math.hypot(a.x - b.x, a.y - b.y), ang = Math.atan2(b.y - a.y, b.x - a.x), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
    RD.cam.z = clamp(gest.z0 * d / gest.d0, ZMIN, ZMAX);
    let da = ang - gest.a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
    if (Math.abs(da) > .15 || gest.rot) { gest.rot = 1; RD.cam.rot = gest.r0 - da; }
    updCam(); keepUnder(mx, my, gest.gx, gest.gy);
    return;
  }
  const dx = sx - gest.x0, dy = sy - gest.y0;
  gest.moved = Math.max(gest.moved, Math.hypot(dx, dy));
  if (gest.lp && gest.moved > 10) { clearTimeout(gest.lp); gest.lp = 0; }
  if (gest.k === 'pan') { if (gest.moved > 6) { if (FOL.c) stopFollow(); keepUnder(sx, sy, gest.gx, gest.gy); } }
  else if (gest.k === 'ghost') { const [tx, ty] = s2t(sx, sy); RD.mode.x = clamp(tx - gest.ox, 0, N - BT[RD.mode.t].w); RD.mode.y = clamp(ty - gest.oy, 0, N - BT[RD.mode.t].d); emit('ghost'); }
  else if (gest.k === 'paint') paintAt(sx, sy);
});
function upPtr(e) {
  if (!PTR.has(e.pointerId)) return;
  PTR.delete(e.pointerId);
  if (gest && gest.k === 'pinch') { if (PTR.size === 0) { gest = null; RD.pinch = false; } else if (PTR.size === 1) { const p = [...PTR.values()][0], g0 = groundAt(p.x, p.y); gest = { k: 'pan', x0: p.x, y0: p.y, t0: 0, moved: 99, gx: g0[0], gy: g0[1] }; } return; }
  if (!gest) return;
  const g = gest; gest = null; if (g.lp) clearTimeout(g.lp);
  if (g.k === 'paint') { endPaint(); return; }
  if (g.moved < 10 && performance.now() - g.t0 < 600) { const [sx, sy] = loc(e); tap(sx, sy); }
}
/* rester appuyé sur un bâtiment : il se soulève et suit le doigt */
function longPress(sx, sy) {
  const g = gest; if (!g || g.k !== 'pan' || g.moved > 10 || PTR.size !== 1 || RD.mode.k !== 'view' || W.visit) return;
  g.lp = 0; const b = hitBuilding(sx, sy); if (!b) return;
  if (BT[b.t].z) { toast('Les immeubles des zones poussent tout seuls : on ne peut pas les déplacer.', 'zone'); return; }
  startPlace(b.t, b, true);
  const [tx, ty] = s2t(sx, sy); g.k = 'ghost'; g.ox = clamp(tx - b.x, -1, BT[b.t].w); g.oy = clamp(ty - b.y, -1, BT[b.t].d); g.t0 = 0; g.moved = 99;
  try { navigator.vibrate && navigator.vibrate(25); } catch (e) { } sfx('pop'); emit('ghost');
}
cv.addEventListener('pointerup', upPtr); cv.addEventListener('pointercancel', upPtr);
cv.addEventListener('wheel', e => {
  e.preventDefault();
  const [sx, sy] = loc(e), g0 = groundAt(sx, sy);
  RD.cam.z = clamp(RD.cam.z * Math.pow(1.0015, -e.deltaY), ZMIN, ZMAX); updCam(); keepUnder(sx, sy, g0[0], g0[1]);
}, { passive: false });
window.addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; if (e.key === 'q' || e.key === 'Q') { RD.cam.rot += Math.PI / 12; updCam(); } if (e.key === 'e' || e.key === 'E') { RD.cam.rot -= Math.PI / 12; updCam(); } });
let painted = 0;
function paintAt(sx, sy) {
  const [x, y] = s2t(sx, sy); RD.mode.hx = x; RD.mode.hy = y;
  if (RD.mode.k === 'zone') { const n = zPainted; zonePaint(x, y, RD.mode.z); if (zPainted > n) emit('sfx', 'tap'); return; }
  if (RD.mode.erase) {
    if (W.road[idx(x, y)] && tileOpen(x, y)) { setRoad(x, y, false); painted++; emit('sfx', 'pop'); }
    else if (W.tree[idx(x, y)] && tileOpen(x, y)) { const r = cutTree(x, y); if (r) emit('treecut', { x, y, sp: r }); }
  } else if (setRoad(x, y, true)) { painted++; emit('sfx', 'road'); }
}
function endPaint() { if (RD.mode.k === 'zone') { if (zoneEndPaint()) emit('zones'); return; } if (painted) { painted = 0; recalc(); save(); emit('roads'); } }
function tap(sx, sy) {
  emit('tapAny');
  const m = RD.mode;
  if (m.k === 'place') { const [tx, ty] = s2t(sx, sy); const d = BT[m.t]; m.x = clamp(tx - Math.floor(d.w / 2), 0, N - d.w); m.y = clamp(ty - Math.floor(d.d / 2), 0, N - d.d); emit('ghost'); return; }
  if (m.k === 'road' || m.k === 'zone') return;
  if (m.k === 'info') { const [x, y] = s2t(sx, sy); emit('infoTap', { x, y }); return; }
  if (UI.cur && UI.cur.rad) { const hb = hitBuilding(sx, sy); emit(hb ? 'tapB' : 'tapNone', hb); return; } // usine ouverte : toucher ailleurs referme
  for (const bb of RD.bubbles) if (Math.hypot(sx - bb.sx, sy - bb.sy) < bb.r) { emit('bubble', bb.b); return; }
  if (RD.tags) for (const q of RD.tags) if (sx > q.l && sx < q.r && sy > q.t - 4 && sy < q.b + 4) { emit('tapB', q.bld); return; }
  if (!W.visit && m.k === 'view') { const c = carAt(sx, sy); if (c) { emit('follow', c); return; } }
  if (!W.visit) for (const s of RD.sales) if (Math.hypot(sx - s.sx, sy - s.sy) < 28) { emit('land', s.k); return; }
  const b = hitBuilding(sx, sy);
  if (b) { emit('tapB', b); return; }
  const [x, y] = s2t(sx, sy);
  if (!inMap(x, y)) { emit('tapNone'); return; }
  if (!W.visit && !tileOpen(x, y)) { const k = blockOf(x, y); if (blockBuyable(k)) emit('land', k); else emit('toast', 'Achète d\'abord les terrains plus proches.'); return; }
  if (W.tree[idx(x, y)] && !W.visit) { emit('tapTree', { x, y }); return; }
  emit('tapNone');
}
window.addEventListener('resize', () => setTimeout(resize, 50));
