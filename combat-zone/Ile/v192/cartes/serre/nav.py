import json,sys,numpy as np
i=sys.argv[1]; D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{i}/sortie/'
j=json.load(open(D+f'plus_esc_{i}.json')); b=open(D+f'plus_esc_{i}.bin','rb').read(); n=j['carte']['nav']; a=np.frombuffer(b,np.int16,160*160,n['p']).reshape(160,160)
for J in range(160):
    y=56-(J+.5)*.7
    if abs(y)>13: continue
    print('%6.1f '%y+''.join('.' if v==-32768 else '~' if v<-5 else '_' if v<30 else str(min(9,v//50)) for v in a[J,52:108]))
print('        x from',-56+52.5*.7,'to',-56+107.5*.7)
