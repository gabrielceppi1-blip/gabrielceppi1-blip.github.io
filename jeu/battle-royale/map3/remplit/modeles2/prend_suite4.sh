while pgrep -f prend_nu.py >/dev/null || pgrep -f 'prend_suite3?.sh' >/dev/null; do sleep 4; done
python3 -I donnees/prend_nu.py "$@"
