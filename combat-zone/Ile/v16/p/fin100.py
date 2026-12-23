# The great ending's edits, fitted to the new perso.js of « persos » (movements in one file, several levels of detail).
import sys
s=open('crochets.py').read()
a="""ed(R+'perso.js',[("D.images+=E.images}","D.images+=E.images}\\n"""
assert s.count(a)==1,'perso.js : le crochet a changé'
s=s.replace(a,"""ed(R+'perso.js',[("NB=D.os,raw=new Uint16Array(bytes('anim.bin').slice().buffer);","NB=D.os;let raw=new Uint16Array(bytes('anim.bin').slice().buffer);\\n""")
b='("d<near*a.size?0:1","d<near*a.size*(a.lod??1)?0:1")'
assert s.count(b)==1,'perso.js : la distance a changé'
s=s.replace(b,'("m=d/(q*a.size);","m=d/(q*a.size*(a.lod??1));")')
exec(compile(s,'fin100/crochets.py','exec'))
