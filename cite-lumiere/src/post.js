'use strict';
/* ================= Effets d'image =================
   La ville est dessinée dans une image « HDR » (lumières plus fortes que le blanc), puis :
   halo autour des lumières, léger flou au loin (effet maquette), étalonnage des couleurs,
   vignette. Trois niveaux de qualité, réglables, qui baissent tout seuls si le téléphone rame. */
const GFX = (() => {
  const gl = renderer.getContext(), w2 = renderer.capabilities.isWebGL2;
  const hf = w2 && !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'));
  return { post: w2, hf };
})();
const POST = { q: 'haute', lvl: 2, rt: {}, mats: {}, W: 0, H: 0 };
(function postInit() {
  if (!GFX.post) return;
  const opt = (s) => ({ type: GFX.hf ? THREE.HalfFloatType : THREE.UnsignedByteType, samples: s || 0, depthBuffer: !!s, stencilBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
  POST.rt.S = new THREE.WebGLRenderTarget(4, 4, opt(4));
  for (const k of ['H', 'Q', 'Q2', 'B', 'B2', 'E', 'E2']) POST.rt[k] = new THREE.WebGLRenderTarget(4, 4, opt(0));
  // profondeur de l'image : sert aux coins sombres (occlusion ambiante)
  POST.rt.S.depthTexture = new THREE.DepthTexture(4, 4); POST.rt.S.depthTexture.type = THREE.UnsignedIntType;
  const o8 = { type: THREE.UnsignedByteType, depthBuffer: false, stencilBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false };
  POST.rt.A = new THREE.WebGLRenderTarget(4, 4, o8); POST.rt.A2 = new THREE.WebGLRenderTarget(4, 4, o8);
  POST.scene = new THREE.Scene(); POST.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  POST.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); POST.quad.frustumCulled = false; POST.scene.add(POST.quad);
  const vs = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const mk = (fs, un) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: un, depthTest: false, depthWrite: false, toneMapped: false });
  // réduction de moitié (4 lectures bilinéaires = moyenne de 16 pixels)
  POST.mats.down = mk('uniform sampler2D t;uniform vec2 px;varying vec2 vUv;void main(){vec3 c=texture2D(t,vUv+px*vec2(-.5,-.5)).rgb+texture2D(t,vUv+px*vec2(.5,-.5)).rgb+texture2D(t,vUv+px*vec2(-.5,.5)).rgb+texture2D(t,vUv+px*vec2(.5,.5)).rgb;gl_FragColor=vec4(min(c*.25,vec3(60.)),1.);}',
    { t: { value: null }, px: { value: new THREE.Vector2() } });
  // parties lumineuses seulement (seuil doux)
  POST.mats.bright = mk('uniform sampler2D t;uniform vec2 px;uniform float th;varying vec2 vUv;void main(){vec3 c=texture2D(t,vUv+px*vec2(-.5,-.5)).rgb+texture2D(t,vUv+px*vec2(.5,-.5)).rgb+texture2D(t,vUv+px*vec2(-.5,.5)).rgb+texture2D(t,vUv+px*vec2(.5,.5)).rgb;c*=.25;float l=max(c.r,max(c.g,c.b));float k=clamp(l-th,0.,th*.5);k=k*k/(th*2.+1e-4);float w=max(k,l-th)/max(l,1e-4);gl_FragColor=vec4(c*w,1.);}',
    { t: { value: null }, px: { value: new THREE.Vector2() }, th: { value: 1 } });
  // flou gaussien 9 points en 5 lectures
  POST.mats.blur = mk('uniform sampler2D t;uniform vec2 dir;varying vec2 vUv;void main(){vec3 c=texture2D(t,vUv).rgb*.2270270270;c+=texture2D(t,vUv+dir*1.3846153846).rgb*.3162162162;c+=texture2D(t,vUv-dir*1.3846153846).rgb*.3162162162;c+=texture2D(t,vUv+dir*3.2307692308).rgb*.0702702703;c+=texture2D(t,vUv-dir*3.2307692308).rgb*.0702702703;gl_FragColor=vec4(c,1.);}',
    { t: { value: null }, dir: { value: new THREE.Vector2() } });
  // coins sombres : là où les murs, le sol et les toits se rapprochent, la lumière du ciel arrive moins
  POST.mats.ao = mk([
    'uniform sampler2D tD;uniform vec2 px;uniform float near;uniform float far;uniform vec2 tanH;uniform float rad;varying vec2 vUv;',
    'float vz(float d){return near*far/((far-near)*d-far);}',
    'vec3 vp(vec2 uv){float z=vz(texture2D(tD,uv).x);return vec3((uv*2.-1.)*tanH*(-z),z);}',
    'float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}',
    'void main(){float d0=texture2D(tD,vUv).x;if(d0>.99995){gl_FragColor=vec4(1.);return;}',
    ' vec3 P=vp(vUv);vec3 Pr=vp(vUv+vec2(px.x,0.)),Pl=vp(vUv-vec2(px.x,0.)),Pu=vp(vUv+vec2(0.,px.y)),Pd=vp(vUv-vec2(0.,px.y));',
    ' vec3 dx=abs(Pr.z-P.z)<abs(P.z-Pl.z)?Pr-P:P-Pl;vec3 dy=abs(Pu.z-P.z)<abs(P.z-Pd.z)?Pu-P:P-Pd;vec3 Nn=normalize(cross(dx,dy));',
    ' vec2 sr=rad*.5/(-P.z*tanH);float a0=hash(gl_FragCoord.xy)*6.2832,ao=0.;',
    ' for(int i=0;i<12;i++){float t=(float(i)+.6)/12.;float a=a0+float(i)*2.39996;vec3 S=vp(vUv+vec2(cos(a),sin(a))*sr*t*t);vec3 v=S-P;float l=length(v);',
    '  ao+=max(0.,dot(v,Nn)/max(l,1e-4)-.12)*(1.-smoothstep(rad*.6,rad*1.6,l));}',
    ' gl_FragColor=vec4(vec3(clamp(1.-ao/12.*2.5,0.,1.)),1.);}'
  ].join('\n'), { tD: { value: null }, px: { value: new THREE.Vector2() }, near: { value: 1 }, far: { value: 100 }, tanH: { value: new THREE.Vector2(1, 1) }, rad: { value: .55 } });
  // image finale : flou maquette, halo, tons (ACES), étalonnage, vignette
  POST.mats.comp = mk([
    'uniform sampler2D tS;uniform sampler2D tQ;uniform sampler2D tE;uniform sampler2D tB;uniform sampler2D tA;uniform float aoK;uniform float dbg;uniform float expo;uniform float bloom;uniform float tilt;uniform float tTop;uniform float tBot;uniform float sat;uniform float con;uniform float vig;uniform float asp;uniform float warm;uniform float fx;uniform float lift;varying vec2 vUv;',
    'vec3 rrt(vec3 v){vec3 a=v*(v+.0245786)-.000090537;vec3 b=v*(.983729*v+.4329510)+.238081;return a/b;}',
    'vec3 aces(vec3 c){const mat3 I=mat3(vec3(.59719,.07600,.02840),vec3(.35458,.90834,.13383),vec3(.04823,.01566,.83777));const mat3 O=mat3(vec3(1.60475,-.10208,-.00327),vec3(-.53108,1.10813,-.07276),vec3(-.07367,-.00605,1.07602));c*=expo/.6;c=I*c;c=rrt(c);c=O*c;return clamp(c,0.,1.);}',
    'vec3 srgb(vec3 c){return mix(pow(c,vec3(.41666))*1.055-vec3(.055),c*12.92,vec3(lessThanEqual(c,vec3(.0031308))));}',
    'float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}',
    'void main(){vec3 c=texture2D(tS,vUv).rgb;c*=mix(1.,texture2D(tA,vUv).r,aoK);',
    ' if(fx>.5){float m=smoothstep(tTop,tTop+.22,vUv.y)+smoothstep(tBot,tBot-.16,vUv.y);c=mix(c,texture2D(tQ,vUv).rgb,clamp(m,0.,1.)*tilt);',
    '  c+=(texture2D(tB,vUv).rgb*.55+texture2D(tE,vUv).rgb*.9)*bloom;}',
    ' c=srgb(aces(c));c=c+(1.-c)*c*lift;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);c=(c-.5)*con+.5;',
    ' c*=mix(vec3(.97,.99,1.04),vec3(1.03+warm,1.,.965-warm*.5),smoothstep(.05,.9,l));',
    ' vec2 q=(vUv-.5)*vec2(asp,1.);c*=1.-vig*smoothstep(.35,1.05,length(q));',
    ' c+=(hash(gl_FragCoord.xy)-.5)/255.;gl_FragColor=vec4(clamp(c,0.,1.),1.);if(dbg>.5)gl_FragColor=vec4(texture2D(tA,vUv).rrr,1.);}'
  ].join('\n'), { tS: { value: null }, tQ: { value: null }, tE: { value: null }, tB: { value: null }, tA: { value: null }, aoK: { value: 0 }, dbg: { value: 0 }, expo: { value: 1.1 }, bloom: { value: .55 }, tilt: { value: .7 }, tTop: { value: .8 }, tBot: { value: .1 }, sat: { value: 1 }, con: { value: 1 }, vig: { value: .22 }, asp: { value: 1 }, warm: { value: 0 }, fx: { value: 1 }, lift: { value: 0 } });
})();
function postSize() {
  if (!GFX.post) return;
  const W = Math.max(4, Math.round(RD.W * RD.dpr)), H = Math.max(4, Math.round(RD.H * RD.dpr));
  POST.W = W; POST.H = H; const r = POST.rt;
  r.S.setSize(W, H); r.H.setSize(W >> 1, H >> 1); r.Q.setSize(W >> 2, H >> 2); r.Q2.setSize(W >> 2, H >> 2); r.B.setSize(W >> 2, H >> 2); r.B2.setSize(W >> 2, H >> 2); r.E.setSize(W >> 3, H >> 3); r.E2.setSize(W >> 3, H >> 3); r.A.setSize(W >> 1, H >> 1); r.A2.setSize(W >> 1, H >> 1);
  POST.mats.comp.uniforms.asp.value = W / H;
}
function postPass(mat, to) { POST.quad.material = mat; renderer.setRenderTarget(to); renderer.render(POST.scene, POST.cam); }
function renderFrame() {
  if (!GFX.post || POST.lvl === 0) { renderer.setRenderTarget(null); renderer.render(scene, camera); return; }
  const r = POST.rt, M = POST.mats, fxOn = true;
  renderer.setRenderTarget(r.S); renderer.render(scene, camera);
  if (fxOn) {
    const sz = rt => M.down.uniforms.px.value.set(1 / rt.width, 1 / rt.height);
    M.down.uniforms.t.value = r.S.texture; sz(r.S); postPass(M.down, r.H);
    M.down.uniforms.t.value = r.H.texture; sz(r.H); postPass(M.down, r.Q);
    M.blur.uniforms.t.value = r.Q.texture; M.blur.uniforms.dir.value.set(1 / r.Q.width, 0); postPass(M.blur, r.Q2);
    M.blur.uniforms.t.value = r.Q2.texture; M.blur.uniforms.dir.value.set(0, 1 / r.Q.height); postPass(M.blur, r.Q);
    // halo : parties lumineuses (depuis la demi-taille, pour garder les petites fenêtres), flou serré + flou large
    M.bright.uniforms.t.value = r.H.texture; M.bright.uniforms.px.value.set(1 / r.H.width, 1 / r.H.height); M.bright.uniforms.th.value = lerp(1.05, .55, RD.nv); postPass(M.bright, r.B);
    M.blur.uniforms.t.value = r.B.texture; M.blur.uniforms.dir.value.set(1 / r.B.width, 0); postPass(M.blur, r.B2);
    M.blur.uniforms.t.value = r.B2.texture; M.blur.uniforms.dir.value.set(0, 1 / r.B.height); postPass(M.blur, r.B);
    M.down.uniforms.t.value = r.B.texture; sz(r.B); postPass(M.down, r.E);
    for (let k = 0; k < 2; k++) {
      M.blur.uniforms.t.value = r.E.texture; M.blur.uniforms.dir.value.set((1 + k) / r.E.width, 0); postPass(M.blur, r.E2);
      M.blur.uniforms.t.value = r.E2.texture; M.blur.uniforms.dir.value.set(0, (1 + k) / r.E.height); postPass(M.blur, r.E);
    }
  }
  const aoOn = POST.lvl > 1 && POST.ao !== false;
  if (aoOn) {
    const A = M.ao.uniforms, th = Math.tan(camera.fov * DEG / 2);
    A.tD.value = r.S.depthTexture; A.px.value.set(2 / r.S.width, 2 / r.S.height); A.near.value = camera.near; A.far.value = camera.far; A.tanH.value.set(th * camera.aspect, th);
    postPass(M.ao, r.A);
    M.blur.uniforms.t.value = r.A.texture; M.blur.uniforms.dir.value.set(1 / r.A.width, 0); postPass(M.blur, r.A2);
    M.blur.uniforms.t.value = r.A2.texture; M.blur.uniforms.dir.value.set(0, 1 / r.A.height); postPass(M.blur, r.A);
  }
  const U = M.comp.uniforms, z = RD.cam.z, el = RD.el || 1;
  U.tA.value = r.A.texture; U.dbg.value = POST.dbg ? 1 : 0; U.aoK.value = aoOn ? lerp(.55, .45, RD.nv) : 0;
  U.tS.value = r.S.texture; U.tQ.value = r.Q.texture; U.tE.value = r.E.texture; U.tB.value = r.B.texture; U.fx.value = fxOn ? 1 : 0;
  U.expo.value = renderer.toneMappingExposure;
  U.bloom.value = lerp(.3, 1, RD.nv);
  // flou maquette : plus fort quand la caméra est basse (le haut de l'écran est loin)
  U.tilt.value = POST.lvl > 1 && RD.mode.k !== 'place' ? clamp(.12 + (1.05 - el) * .45, .12, .38) : 0;
  U.tTop.value = lerp(.88, .74, clamp((1.05 - el) / .6, 0, 1)); U.tBot.value = .05;
  U.sat.value = lerp(1.15, .95, RD.nv); U.con.value = lerp(.98, 1.08, RD.nv); U.warm.value = .01 * (1 - RD.nv); U.vig.value = lerp(.05, .28, RD.nv); U.lift.value = .22 * (1 - RD.nv);
  postPass(M.comp, null);
}
/* qualité : auto / haute / moyenne / basse / économie (auto seulement : image réduite, sans ombres) */
const QSTEPS = ['haute', 'moyenne', 'basse', 'eco'];
function setQuality(q, auto) {
  POST.q = q; POST.lvl = q === 'basse' || q === 'eco' ? 0 : q === 'moyenne' ? 1 : 2; PXK.value = POST.lvl > 1 ? 1 : 0;
  RD.dmax = q === 'eco' ? .75 : q === 'basse' ? 1 : q === 'moyenne' ? 1.25 : 2;
  const sh = q !== 'eco'; if (sun.castShadow !== sh) { sun.castShadow = sh; renderer.shadowMap.needsUpdate = true; }
  if (TREES.lo) { const g = POST.lvl === 0 ? TREES.lo : TREES.hi; TREES.crown.geometry = g[0]; TREES.pine.geometry = g[1]; }
  if (sun.shadow.map) { const s = q === 'haute' ? 2048 : 1024; if (sun.shadow.mapSize.x !== s) { sun.shadow.mapSize.set(s, s); sun.shadow.map.dispose(); sun.shadow.map = null; } }
  if (!auto && G) { G.set.gq = 'auto' === q ? 'auto' : q; save(); }
  RD.aq0 = 0; RD.aqSkip = 1; resize(); liteUI();
}
/* au démarrage : ordinateur → haute ; téléphone ou tablette → moyenne ; puce graphique modeste → basse */
function startQuality() {
  let gpu = ''; try { const gl = renderer.getContext(), e = gl.getExtension('WEBGL_debug_renderer_info'); gpu = String(e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER)); } catch (e) { }
  POST.gpu = gpu;
  const mob = /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent));
  const weak = /SwiftShader|llvmpipe|Software|Mali-(4|T|G3|G5)|PowerVR|Adreno \(TM\) ([1-5]\d\d|6[0-3]\d)\b/i.test(gpu);
  return weak ? 'basse' : mob ? 'moyenne' : 'haute';
}
/* sur téléphone et tablette, ou dès que la qualité baisse : panneaux sans flou d'arrière-plan */
function liteUI() { document.body.classList.toggle('lite', /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent) || POST.lvl < 2); }
function setQualityPref(k) { if (!G) return; G.set.gq = k; save(); setQuality(k === 'auto' ? startQuality() : k, true); }
/* auto : on mesure le temps réel par image sur 2,5 s (même quand c'est très lent) ; si ça rame, on baisse — d'un coup si c'est catastrophique */
function autoQuality(t, raw) {
  if (G && G.set.gq && G.set.gq !== 'auto') return;
  if (document.hidden || raw > 3000) { RD.aq0 = 0; return; } // appli en pause ou chargement
  if (!RD.aq0) { RD.aq0 = t; RD.aqn = 0; return; }
  RD.aqn++; const el = t - RD.aq0; if (el < 2500) return;
  const ms = el / RD.aqn; RD.aq0 = t; RD.aqn = 0; RD.aqMs = ms;
  if (RD.aqSkip) { RD.aqSkip = 0; return; } // juste après un changement : les shaders se recompilent
  if (ms < 36) return;
  const i = QSTEPS.indexOf(POST.q), n = Math.min(QSTEPS.length - 1, i + (ms > 140 ? 2 : 1));
  if (n > i) setQuality(QSTEPS[n], true);
}
