"""Ce que morts.py garde « par doute » ou par un motif trop large, sans autre preuve : à trancher à la main (main.json)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import morts as M
D0=M.DOUTE;M.DOUTE=M.re.compile(r'^$a')
R_=[n for n in sorted(M.E) if D0.match(n) and n not in M.g and n not in M.MODELE and n not in M.fich]
k=[n for n in R_ if not M.preuve(n)];s=M.collections.defaultdict(list)
for n in k: s[M.re.split(r'[_.\d]',n)[0]].append(n)
for q,L in s.items(): print(q,len(L),round(sum(map(M.z,L))/1e6,2),L[:14])
print('--- par motif');s=M.collections.defaultdict(list)
for n in R_:
    p=M.preuve(n)
    if p and p not in('nommé','données'): s[p].append(n)
for q,L in sorted(s.items(),key=lambda x:-sum(map(M.z,x[1]))): print(q[:60],len(L),round(sum(map(M.z,L))/1e6,2),L[:6])
