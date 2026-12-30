"""reunit_lods.py : col/cols.json + lods_*.json ; col_base/ = les memes sans retailles (solide de depart pour repare.py)"""
import json,glob,os,shutil
R=json.load(open('col/cols.json'));RT=json.load(open('col/retailles.json'));L={}
for f in glob.glob('lods_[0-9].json'): L.update(json.load(open(f)))
json.dump({n:R.get(n) for n in L},open('lods_avant.json','w'));R.update(L);k=[n for n in L if RT.pop(n,None)]
json.dump(R,open('col/cols.json','w'),separators=(',',':'));json.dump(RT,open('col/retailles.json','w'),separators=(',',':'))
shutil.rmtree('col_base',1);shutil.copytree('col','col_base');json.dump({},open('col_base/retailles.json','w'));print(len(L),'modeles, retailles retirees',k)
