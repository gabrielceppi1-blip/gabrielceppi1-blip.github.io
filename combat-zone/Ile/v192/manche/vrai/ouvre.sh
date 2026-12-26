# bash ouvre.sh <leger|aveugle|plein> [w] [h]
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche/vrai; . ./moi.sh; bash $AT fermer >/dev/null; G=$1; [ "$G" = plein ] && G=; GENRE=$G bash $AT ouvrir; bash $AT neuf mode=rien ile=2 w=${2:-1120} h=${3:-630} 2>&1 | tail -3 | cut -c1-900; date -u +%H:%M:%S
