// ---------- Sounds: real recordings, plus wind and small signals made by code ----------
let audio,master,noise,wind,windTone;const SAMPLES={};
async function openAudio(){
  if(audio){audio.resume();return}
  try{audio=new AudioContext()}catch{return}
  master=audio.createDynamicsCompressor();master.threshold.value=-14;const out=audio.createGain();master.connect(out).connect(audio.destination);master.out=out;setVolume();
  noise=audio.createBuffer(1,audio.sampleRate*2,audio.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  const s=audio.createBufferSource();s.buffer=noise;s.loop=true;windTone=audio.createBiquadFilter();windTone.type='lowpass';windTone.frequency.value=300;wind=audio.createGain();wind.gain.value=0;s.connect(windTone).connect(wind).connect(master);s.start();
  for(const n of Object.keys(F))if(n.endsWith('.mp3'))audio.decodeAudioData(bytes(n).buffer).then(b=>SAMPLES[n.slice(0,-4)]=b,()=>{})}
function setVolume(){if(master)master.out.gain.value=settings.sound}
/** at: place in the scene, or nothing for our own sounds. */
function play(name,volume,at,rate=1,cut=0){
  const b=SAMPLES[name];if(!audio||!b||audio.state!=='running')return;
  let v=volume,side=0;
  if(at){const d=t1.subVectors(at,camera.position),l=d.length();if(volume<.01)return;side=d.dot(t2.set(1,0,0).applyQuaternion(camera.quaternion))/Math.max(1,l)*.8}
  if(v<.008)return;
  const s=audio.createBufferSource(),g=audio.createGain(),p=audio.createStereoPanner();s.buffer=b;s.playbackRate.value=rate*(.97+Math.random()*.06);g.gain.value=v;p.pan.value=side;
  if(cut){const f=audio.createBiquadFilter();f.type='lowpass';f.frequency.value=cut;s.connect(f).connect(g)}else s.connect(g);
  g.connect(p).connect(master);s.start()}
function beep(tone,length=.08,volume=.2,type='sine',end=tone){
  if(!audio||audio.state!=='running')return;const t=audio.currentTime,o=audio.createOscillator(),g=audio.createGain();o.type=type;o.frequency.setValueAtTime(tone,t);o.frequency.exponentialRampToValueAtTime(end,t+length);
  g.gain.setValueAtTime(volume,t);g.gain.exponentialRampToValueAtTime(.001,t+length);o.connect(g).connect(master);o.start(t);o.stop(t+length)}
let shotsHeard=0;
function gunSound(kind,mine,at){
  if(mine){play('tir'+kind,kind===3?.5:.8);return}
  const d=at.distanceTo(camera.position);if(d>380||shotsHeard++>5)return;
  if(d<70)play('tir'+kind,.75/(1+d/14),at,1,d>25?5200-d*45:0);
  else play(kind===5?'loin5':'loin',.42*(1-d/390),at,1,2600-d*4)}
