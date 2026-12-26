# all the houses outside Clervallon, once the first chain is over: the most used first, by kind
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S
while pgrep -f "chaine.sh 40 maison_val_01" > /dev/null; do sleep 10; done
bash v22/maisons/outils/chaine.sh 40 $(python3 - <<'P'
import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/outils")
from montambre2 import D
o = ["cab", "ron", "cha", "ter", "fer", "gra", "rui", "bru", "eta", "mai", "bou", "vil", "man", "epi"]; L = [n for n in D if "_val_" not in n]; print(" ".join(["maison_val_23", "maison_val_02", "maison_val_04", "maison_val_06", "maison_val_05"] + sorted(L, key=lambda n: o.index(n.split("_")[1]) if n.split("_")[1] in o else 99)))
P
)
