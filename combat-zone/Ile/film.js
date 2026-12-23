// The film of the loading: a true video, that the browser plays by itself while the program is busy.
// This function also runs from page.html, before everything else (see crochets.py): it must stand alone.
export function film({bytes,phone}={}){if(window.CZ_FILM)return window.CZ_FILM;
const el=document.createElement('div'),v=document.createElement('video'),o=document.createElement('div');el.className='film';el.style.cssText='position:absolute;inset:0;overflow:hidden;z-index:-1;pointer-events:none;opacity:0;transition:opacity .9s';v.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:cover';o.style.cssText='position:absolute;inset:0;background:linear-gradient(90deg,rgba(5,8,10,.60),rgba(5,8,10,0) 48%),linear-gradient(0deg,rgba(5,8,10,.86),rgba(5,8,10,0) 40%)';
v.muted=v.loop=v.playsInline=v.disableRemotePlayback=true;v.defaultMuted=true;v.preload='auto';for(const a of['muted','playsinline','webkit-playsinline','loop'])v.setAttribute(a,'');v.tabIndex=-1;el.append(v,o);
let ready=false,want=false,dead=false,see=null;const lit=n=>{const e=window.FICHIERS?.[n]??document.querySelector(`script[data-f="${n}"]`);if(!e)return null;
 // Written in the page: it is whole once something follows it.
 if(e.nodeType){if(!e.nextSibling&&document.readyState==='loading')return null;const s=atob(e.textContent),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b}return e instanceof Uint8Array?e:null};
/** A browser that cannot play it shows its finest picture. */
const still=()=>{if(dead)return;dead=true;v.remove();const b=lit('film_fixe.webp');if(!b)return;el.style.background=`url(${URL.createObjectURL(new Blob([b],{type:'image/webp'}))}) center/cover`;el.style.opacity=1};
const play=()=>{if(want&&ready&&!dead)v.play()?.catch(()=>{})};
/** Takes the file as soon as it is there. */
function prendre(){if(ready||dead)return true;if(!v.canPlayType('video/webm; codecs="vp9"')){if(!lit('film_fixe.webp'))return false;still();return true}const L=phone?['film_tel.webm','film.webm']:['film.webm','film_tel.webm'],n=L.find(n=>window.FICHIERS?.[n]??document.querySelector(`script[data-f="${n}"]`)),b=n&&lit(n);if(!b)return false;ready=true;v.src=URL.createObjectURL(new Blob([b],{type:'video/webm'}));play();return true}
v.addEventListener('playing',()=>{if(want)el.style.opacity=1});v.addEventListener('error',still);
const look=()=>{const p=el.parentNode;if(!p)return;const on=getComputedStyle(p).display!=='none';if(on!==want){want=on;on?play():v.pause()}};
const F={el,video:v,get pret(){return ready||dead},prendre,
/** Puts it behind the texts of a screen and plays; it rests by itself when this screen goes. t: from which second. */
marche(p,t){prendre();const f=p.querySelector(':scope>.fd');if(f)f.after(el);else if(p.firstChild!==el)p.prepend(el);el.style.zIndex=f?'auto':'-1';o.style.display=f?'none':'';see?.disconnect();see=new MutationObserver(look);see.observe(p,{attributes:true,attributeFilter:['style','class']});want=true;if(t!==undefined&&ready&&!dead)try{v.currentTime=t}catch{}play()},
arret(){want=false;v.pause();see?.disconnect();el.remove()}};
return window.CZ_FILM=F}
