cd /tmp/claude-0/s/676820219990/scratchpad/v2/esc
K='["cloitre","rotonde","serre","toits","chai","train","palace","theatre"]'
L=("entre.js={\"K\":$K,\"n\":3}"); i=40; for m in esc tournoi; do for k in cloitre rotonde serre toits chai train palace theatre; do L+=("robot_l.js={\"m\":\"$m\",\"carte\":\"$k\",\"sec\":900,\"ms\":60000,\"seed\":$((i++))}"); done; done; L+=("garde.js={}")
(cd avant; bash lance.sh temps "${L[@]}" >/dev/null 2>&1)
bash lance.sh temps "entre.js={\"K\":$K,\"n\":3}" >/dev/null 2>&1
(cd avant; bash lance.sh temps2 "entre.js={\"K\":$K,\"n\":3}" >/dev/null 2>&1)
bash lance.sh temps2 "entre.js={\"K\":$K,\"n\":3}" >/dev/null 2>&1
echo FINI > log/temps_fin
