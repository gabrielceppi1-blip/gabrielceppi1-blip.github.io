"""Rappel du joueur (29 déc.) redonné à chaque début, après chaque /compact et à chaque équipe : Ponytail et Graphify à 100 %."""
import sys,json
ev=json.load(sys.stdin).get('hook_event_name','SessionStart')
t="""ORDRE PERMANENT DU JOUEUR : Ponytail et Graphify à 100 %, pour économiser ses tokens.
1. AVANT d'ouvrir ou de fouiller du code : `cd /home/user/gabrielceppi1-blip.github.io; ~/.local/bin/graphify def NOM | callers NOM | outline FICHIER | query "question"`, puis lire SEULEMENT les lignes données. grep ou sed directs : mémos, journaux et données seulement.
2. Code (Ponytail) : réutiliser ce qui existe, le plus petit changement complet, un petit contrôle pour toute logique neuve, rien « pour plus tard ». Pour la MAP, ses mots gagnent : le maximum.
3. Après avoir changé du code : `~/.local/bin/graphify update .` (40 s). Sorties toujours courtes (`| tail`, `| cut -c`)."""
print(json.dumps({'hookSpecificOutput':{'hookEventName':ev,'additionalContext':t}},ensure_ascii=False))
