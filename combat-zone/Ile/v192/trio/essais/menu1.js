const zz=ms=>new Promise(r=>setTimeout(r,ms));cz.C.a.nom='Karim';cz.C.a.clan='LION';cz.C.isNew=false;cz.C.save();document.querySelector('#menu .cree')?.remove?.();
cz.MENU.go('jouer');cz.MENU.draw();await zz(300);const v=[...document.querySelectorAll('#menu [data-voie]')].map(b=>b.dataset.voie);document.querySelector('#menu [data-voie="br"]')?.click();await zz(400);
return JSON.stringify({v,choix:[...document.querySelectorAll('.jl-k')].map(b=>b.innerText+(b.classList.contains('ici')?' *':'')),menu:document.getElementById('menu').style.display,tab:cz.MENU.onglet})
