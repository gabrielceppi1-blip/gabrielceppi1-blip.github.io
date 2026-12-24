# memory of the biggest pages every 5 s, to see whether the film makes it grow
while pgrep -f clic.cjs >/dev/null; do echo "$(date -u +%H:%M:%S) $(ps -eo rss,args --sort=-rss | grep -v zygote | grep "chrome" | head -3 | awk '{printf "%d ",$1/1024}') $(tail -n1 /tmp/claude-0/s/676820219990/scratchpad/v21/clic_1.log | cut -c1-60)"; sleep 5; done
