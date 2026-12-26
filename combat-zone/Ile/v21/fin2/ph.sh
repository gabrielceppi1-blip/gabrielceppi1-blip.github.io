# bash ph.sh name '({de:[…],vers:[…],f:60})' : a free picture → vues/libre_<name>.jpg
curl -s --data "$2" "localhost:9900/photo?n=$1"
