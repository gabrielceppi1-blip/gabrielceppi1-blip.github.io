while pgrep -f donnees/tout.sh >/dev/null; do sleep 2; done
bash donnees/tout.sh > conv2.log 2>&1
