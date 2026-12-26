# bash refais.sh <essais dossier: br | br/carte …> : rebuilds the sources of one test folder
S=/tmp/claude-0/s/676820219990/scratchpad; export BASE=$S/v2/Base; for d in "$@"; do bash $S/v15/outils/refaire.sh $S/v2/$d; done
