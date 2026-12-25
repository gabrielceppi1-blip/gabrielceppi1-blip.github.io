# ouvre_essai.sh : how far a true page goes in DELAI ms, and what the card's process does
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue/atelier$1; . ./moi.sh; AT=/tmp/claude-0/s/676820219990/scratchpad/v22/rue/monts/at_demi.sh; export FIN=.05 DELAI=${2:-120000}
bash $AT fermer; GENRE=leger bash $AT ouvrir; T=$(date +%s); timeout 400 bash $AT neuf mode=rien ile=2 w=320 h=180 2>&1 | cut -c1-900; echo "$(( $(date +%s)-T )) s"; bash $AT fermer
