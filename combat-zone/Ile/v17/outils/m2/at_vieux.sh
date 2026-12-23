#!/bin/bash
# The workshop, from a shell. The folder and the port come from DOSSIER and PORT (see moi.sh of each folder).
O=/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/outils; : "${DOSSIER:?}" "${PORT:?}"
dit(){ curl -s -m 290 -X POST --data-binary @- "http://127.0.0.1:$PORT/"; echo; }
j(){ python3 - "$@" <<'P'
import json,sys
o={};a=sys.argv[1:]
for x in a:
    k,_,v=x.partition('=')
    if k=='code': v=open(v,encoding='utf8').read()
    elif k=='vue': v=[float(t) for t in v.split(',')]
    elif k in('w','h','s','q'): v=int(v)
    elif k in('beau','sansath','menu','clair'): v=True
    elif k=='args': v=json.loads(v)
    elif k=='photo': import os; v=os.path.abspath(v)
    o[k]=v
print(json.dumps(o))
P
}
# Memory is short for everybody: a new page waits for its turn and for 2.6 GB free (three minutes at most).
libre(){ local G=$(ls -d /sys/fs/cgroup/memory/process_api/*/claude-code-bash 2>/dev/null | head -1); echo $(( ($(cat $G/memory.limit_in_bytes) - $(awk '/^total_rss |^total_shmem /{s+=$2}END{printf "%d",s}' $G/memory.stat)) / 1048576 )); }
place(){ local n=3000; if [ -n "$PRIO" ]; then n=1900; else exec 9>/tmp/claude-0/s/676820219990/scratchpad/v15/pages.lock; flock -w 45 9 || { echo "Une autre page se charge : réessaie dans une minute, avance sur autre chose en attendant."; exit 3; }; [ -f /tmp/claude-0/s/676820219990/scratchpad/v15/PRIORITE ] && n=5200; [ -f "$DOSSIER/DOUX" ] && n=4600; fi; for i in $(seq 1 20); do m=$(libre); [ "$m" -gt $n ] && return; [ $i = 1 ] && echo "attend de la mémoire ($m Mo libres)"; sleep 3; done; [ -n "$PRIO" ] && return; echo "PAS ASSEZ DE MÉMOIRE ($m Mo libres, il en faut $n) : page non ouverte. Avance sur autre chose et réessaie dans deux ou trois minutes."; exit 3; }
c=$1; shift
case $c in
 ouvrir) if curl -s -m 2 "http://127.0.0.1:$PORT/liste.json" >/dev/null; then echo "déjà ouvert"; else (cd "$DOSSIER" && exec setsid nohup node $O/atelier.cjs "$DOSSIER" $PORT > "$DOSSIER/atelier.log" 2>&1 </dev/null) >/dev/null 2>&1 & for i in $(seq 1 40); do curl -s -m 1 "http://127.0.0.1:$PORT/liste.json" >/dev/null && break; sleep .25; done; tail -1 "$DOSSIER/atelier.log"; fi;;
 fermer) pkill -f "outils/atelier.cjs $DOSSIER $PORT"; for i in $(seq 1 40); do pgrep -f "outils/atelier.cjs $DOSSIER $PORT" >/dev/null || break; sleep .25; done; echo fermé;;
 neuf) g=page=a; for x in "$@"; do case $x in page=*) g=$x;; esac; done; j a=ferme $g | dit >/dev/null; place; j a=neuf "$@" | dit;;            # neuf [mode=survie carte=…] [beau] [w= h=] [page=b]
 jouer) j a=jouer "$@" | dit;;
 run) f=$1; shift; j a=run code="$f" "$@" | dit;;      # run code.js [photo=x.jpg] [vue=x,y,z,tx,ty,tz,fov] [s=120]
 photo) f=$1; shift; j a=photo photo="$f" "$@" | dit;;  # photo x.jpg [vue=…] [sansath]
 plan) f=$1; shift; j a=plan photo="$f" "$@" | dit;;  # the whole map seen from the sky
 ecran) f=$1; shift; j a=ecran photo="$f" "$@" | dit;;
 script) f=$1; shift; j a=script code="$f" "$@" | dit;;
 pages|relais|ferme) j a=$c "$@" | dit;;
 verif) for f in "$DOSSIER"/Ile/*.js; do node --input-type=module --check < "$f" 2>&1 | head -5; done; echo "syntaxe vue";;
 *) sed -n 2,40p $0;;
esac
