#!/bin/bash
# The workshop of version 1.7, from a shell (DOSSIER and PORT come from moi.sh). Three kinds of pages:
#   bash $AT ouvrir            true pictures (4.5 GB): to LOOK. Two at most for everybody: open, look, « fermer » at once.
#   GENRE=leger bash $AT ouvrir     tiny pictures (3 GB): shapes and places.
#   GENRE=aveugle bash $AT ouvrir   nothing is drawn (2 GB, ready in 25 s): rules, bots, paths, network, whole matches. USE THIS ONE MOST OF THE TIME.
# then: neuf mode=… carte=… [w= h=] [page=b] | jouer mode= carte= | run x.js [photo=x.jpg] [vue=x,y,z,tx,ty,tz,fov] [s=60] ['args={…}'] | photo x.jpg [vue=…] | plan x.jpg | script x.js | relais | pages | ferme page=b | fermer | verif
S=/tmp/claude-0/s/676820219990/scratchpad; O=$S/v15/outils; T=$S/v17/jetons; : "${DOSSIER:?}" "${PORT:?}"
dit(){ curl -s -m 290 -X POST --data-binary @- "http://127.0.0.1:$PORT/"; echo; }
eval "$(sed -n '/^j(){/,/^}/p' $O/at.sh)"
eval "$(sed -n '/^libre()/p' $O/at.sh)"
genre(){ cat "$DOSSIER/.genre" 2>/dev/null || echo plein; }
# A right to open a page: given back by « fermer », or by itself when the workshop is dead.
prend(){ for i in $(seq 1 65); do for k in "$@"; do f=$T/$k; if mkdir $f 2>/dev/null; then echo "$DOSSIER $PORT" > $f/qui; return 0; fi; q=$(cat $f/qui 2>/dev/null); [ "$q" = "$DOSSIER $PORT" ] && return 0; [ -n "$q" ] && ! pgrep -f "atelier6.cjs $q" >/dev/null && { rm -f $f/qui; rmdir $f 2>/dev/null; }; done; [ $i = 1 ] && echo "toutes les pages sont prises, j'attends mon tour (4 minutes au plus)"; sleep 4; done; echo "PAS DE PLACE : avance sur autre chose sans page, réessaie dans quelques minutes."; exit 3; }
rend(){ for f in $T/*; do [ "$(cat $f/qui 2>/dev/null)" = "$DOSSIER $PORT" ] && { rm -f $f/qui; rmdir $f; }; done; true; }
place(){ g=$(genre); case $g in plein) prend plein1 plein2; n=4300;; leger) prend plein1 plein2; n=3000;; *) prend aveugle1 aveugle2 aveugle3; n=2100;; esac; for i in $(seq 1 40); do m=$(libre); [ "$m" -gt $n ] && return; [ $i = 1 ] && echo "attend de la mémoire ($m Mo libres, il en faut $n)"; sleep 4; done; echo "PAS ASSEZ DE MÉMOIRE ($m Mo) : page non ouverte. Avance sur autre chose, réessaie plus tard."; rend; exit 3; }
c=$1; shift
case $c in
 ouvrir) g=${GENRE:-plein}; if curl -s -m 2 "http://127.0.0.1:$PORT/liste.json" >/dev/null; then echo "déjà ouvert ($(genre)) : « fermer » d'abord pour changer de genre"; else echo $g > "$DOSSIER/.genre"; case $g in plein) export PLEIN=1;; aveugle) export AVEUGLE=1;; esac; (cd "$DOSSIER" && exec setsid nohup node /tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/outils/atelier6.cjs "$DOSSIER" $PORT > "$DOSSIER/atelier.log" 2>&1 </dev/null) >/dev/null 2>&1 & for i in $(seq 1 60); do curl -s -m 1 "http://127.0.0.1:$PORT/liste.json" >/dev/null && break; sleep .25; done; echo "$g : $(tail -1 "$DOSSIER/atelier.log")"; fi;;
 fermer) pkill -f "outils/atelier6.cjs $DOSSIER $PORT"; for i in $(seq 1 40); do pgrep -f "outils/atelier6.cjs $DOSSIER $PORT" >/dev/null || break; sleep .25; done; rend; echo fermé;;
 neuf) g=page=a; for x in "$@"; do case $x in page=*) g=$x;; esac; done; j a=ferme $g | dit >/dev/null; place; j a=neuf "$@" | dit;;
 jouer) j a=jouer "$@" | dit;;
 run) f=$1; shift; j a=run code="$f" "$@" | dit;;
 photo) f=$1; shift; j a=photo photo="$f" "$@" | dit;;
 plan) f=$1; shift; j a=plan photo="$f" "$@" | dit;;
 ecran) f=$1; shift; j a=ecran photo="$f" "$@" | dit;;
 script) f=$1; shift; j a=script code="$f" "$@" | dit;;
 pages|relais|ferme) j a=$c "$@" | dit;;
 verif) for f in "$DOSSIER"/Ile/*.js; do node --input-type=module --check < "$f" 2>&1 | head -5; done; echo "syntaxe vue";;
 *) sed -n 2,7p $0;;
esac
