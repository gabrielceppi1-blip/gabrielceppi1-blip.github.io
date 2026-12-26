# RSS of my real Chrome, every 5 s
while sleep 5; do echo "$(date +%S) $(ps -eo rss,args | grep "chromium-1243/real" | grep "$1" | grep -o '^ *[0-9]*\|--type=[a-z-]*' | paste - - | awk '{printf "%s %d  ", $2,$1/1e3}')"; done
