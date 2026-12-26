U=/mnt/user-data/uploads; R=/tmp/claude-0/s/676820219990/scratchpad/v192/ref
ffmpeg -v error -y -i "$U/21a57199-c003-46b7-a218-57f04947feea/"*.mp4 -vf "fps=1,scale=1600:-2" -q:v 3 $R/a/i_%03d.jpg
ffmpeg -v error -y -i "$U/e9daa3a7-7856-4695-8003-a9df250c2a13/"*.mp4 -vf "fps=1,scale=1600:-2" -q:v 3 $R/b/i_%03d.jpg
ffmpeg -v error -y -i "$U/34e213b4-79ff-4369-97dd-31194b378a1f/"*.mp4 -vf "fps=1,scale=1600:-2" -q:v 3 $R/c/i_%03d.jpg
echo fini > $R/fini
