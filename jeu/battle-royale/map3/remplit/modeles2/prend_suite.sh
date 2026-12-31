while pgrep -f prend_nu.py >/dev/null; do sleep 4; done
python3 -I donnees/prend_nu.py "$@"
