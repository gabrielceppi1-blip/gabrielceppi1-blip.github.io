U=/mnt/user-data/uploads; R=/tmp/claude-0/s/676820219990/scratchpad/v192/ref; rm -f $R/fini2
x(){ ffmpeg -v error -y -threads 1 -i "$U/$1/"*.mp4 -vf "fps=1,scale=1280:-2" -q:v 3 $R/$2/i_%03d.jpg; }
x c92be43d-4fbe-43c3-8a0f-68ac4895a5aa d & x 51ddcf18-8cb6-47c8-8b4f-f607b3a89fc6 e & wait; x de363034-de24-4b5b-9ea3-b265679f4bff f & x e9216784-66fe-494c-baf2-f24fa4d16f84 g & wait; echo fini > $R/fini2
