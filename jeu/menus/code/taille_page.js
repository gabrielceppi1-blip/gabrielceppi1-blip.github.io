// The size of the page. Ctrl with the wheel (one changes weapon with the wheel) or Ctrl with + and − makes the browser shrink the whole page: the front page of the game follows the window and does not show it, but everything that is written during a match (score, shop, pointer, kills) becomes tiny.
// During a match these keys no longer reach the browser; and when the page is shrunk already, one line says how to put it right.
export function taillePage({enJeu,phone}){if(phone)return;const dedans=e=>{if(enJeu())e.preventDefault()};
 addEventListener('wheel',e=>{if(e.ctrlKey||e.metaKey)dedans(e)},{passive:false,capture:true});
 /* + and − of the usual keyboards: « 6 » carries the − on a French one */addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&/^(Equal|Minus|NumpadAdd|NumpadSubtract|Digit6)$/.test(e.code))dedans(e)},true);
 let b=null,vu='';const regarde=()=>{const z=outerWidth>300&&innerWidth>0?outerWidth/innerWidth:1,k=z<.93?String(Math.round(z*20)*5):'';if(k===vu)return;vu=k;if(!k){b?.remove();b=null;return}
  if(!b){b=document.createElement('div');b.style.cssText='position:fixed;left:50%;top:15vh;transform:translateX(-50%);z-index:60;padding:1.5vh 2.4vh;border-radius:1vh;background:#fff3e6;color:#3a1a10;font:600 2.3vh/1.35 Affiche,"Segoe UI",Roboto,Arial,sans-serif;text-align:center;text-shadow:none;pointer-events:none;box-shadow:0 .4vh 2vh rgba(0,0,0,.35)';document.body.append(b)}
  b.innerHTML='Ton navigateur est dézoomé à environ '+k+' % : tout est écrit trop petit.<br><b>Appuie sur Ctrl + 0 (zéro)</b> pour remettre la bonne taille.'};
 addEventListener('resize',regarde);setTimeout(regarde,1500);setInterval(regarde,4000)}
