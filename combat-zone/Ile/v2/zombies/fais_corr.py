# builds corr.json: every old text must be found once in S/v2/Base with the earlier changes applied
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v2/Base/';D='/tmp/claude-0/s/676820219990/scratchpad/v2/zombies/'
L=[];T={}
def c(f,o,n):
    t=T.get(f) or open(B+f,encoding='utf8').read();k=t.count(o);assert k==1,(f,k,o[:120]);T[f]=t.replace(o,n);L.append([f,o,n])
# ---------- 1. Friends: a computer that takes more than a minute to open the map is no longer thrown out ----------
c('lien.js',"(performance.now()<calm?75:SILENT)","(performance.now()<calm?165:SILENT)")
c('lien.js',"patience(s=60){","patience(s=150){")
# frozen for twenty seconds while the map is prepared in the room is not gone (one who closes his window says so at once)
c('lien.js',"FULL=30000,SILENT=18;","FULL=30000,SILENT=45;")
exec(open(D+'corr_suite.py',encoding='utf8').read())
json.dump(L,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'corrections')
