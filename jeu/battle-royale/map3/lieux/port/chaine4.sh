S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/port;cd $D/donnees;export PYTHONDONTWRITEBYTECODE=1
bash ../verif.sh bots; echo CHAINE >> ../verif.log; bash monte.sh > ../monte.log 2>&1; echo "code $?" >> ../monte.log
V=$(python3 w.py 'quai|-98,-83|-40,-90,8' 'pont|-34,-93.6|20,-101,2|6.4' 'chateau|-61,-99.6|-73,-104,-9|6.45' 'grue|-34,-84|30,-30,0|21.3' 'cale|38,-24|38,-64,0' 'criee|70,-58|84,-40,-2' 'route|-14,59|-70,59,2' 'toit|-98,-37|0,-50,0|12.0' 'ciel|-10,-210|0,-40,0|85')
rm -rf ../jeu/sortie/s3* ../jeu/sortie/b2*; bash vues.sh s3 "$V" > ../s3.out 2>&1; bash bots.sh b2 > ../b2.out 2>&1
