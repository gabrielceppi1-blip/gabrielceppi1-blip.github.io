"""Lecture du site tel qu'il est sur main (jamais d'écriture)."""
import json,subprocess,zlib,functools
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/poids/';R='/home/user/gabrielceppi1-blip.github.io';C=open(D+'commit.txt').read().strip()
J=json.load(open(D+'liste.json'));E={e[0]:e for e in J['f']};OU={}
for p in J['p']:
    o=0
    for h,t in zip(p[1][::2],p[1][1::2]): OU[h]=(p[0],o,t);o+=t
@functools.lru_cache(4)
def blob(h): return subprocess.run(['git','-C',R,'show',C+':combat/f/'+h],capture_output=True,check=True).stdout
def brut(h):
    if h not in OU: return blob(h)
    p,o,t=OU[h];return blob(p)[o:o+t]
def lire(n):
    b=brut(E[n][3]);return zlib.decompress(b) if E[n][2] else b
