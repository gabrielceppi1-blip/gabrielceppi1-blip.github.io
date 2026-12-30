#!/bin/bash
cd $(dirname $0); . ./commun.sh; for v in ${@:-near moyen far}; do t=$(date +%s); $L $PY clig.py essai/pret essai/data $v 2>&1 | tail -3; echo "  $v $(($(date +%s)-t)) s"; done
