#!/bin/bash
# The pictures of film/, the music, the voices and the noises become one video: bash monte.sh [output.mp4] [crf, 20 by default]
F=/tmp/claude-0/s/676820219990/scratchpad/v17/tournage; cd $F; OUT=${1:-$F/CombatZone_victoire_br.mp4}; N=$(ls film/*.jpg | wc -l); D=$(python3 -c "print(round($N/24,3))"); echo "$N images, $D s"
python3 son.py || exit 1
ffmpeg -hide_banner -loglevel error -y -framerate 24 -pattern_type glob -i 'film/*.jpg' -i film_son.wav -filter_complex "[0:v]fade=t=out:st=$(python3 -c "print(max(0,$D-0.6))"):d=0.6,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -crf ${2:-20} -preset medium -c:a aac -b:a 192k -t $D -movflags +faststart "$OUT"; ls -la "$OUT" | awk '{print $5}'; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT"
