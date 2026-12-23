"""The authors of the furniture and of the doors, in the credits of the game (corr_fin.json) and in CREDITS.md."""
import json, sys
S = '/tmp/claude-0/s/676820219990/scratchpad/'; L = [l.strip().split(' — ') for l in open(S + 'v18/meubles/credits_sk.txt', encoding='utf8') if l.strip()]; assert all(len(l) == 4 and 'Attribution 4.0' in l[3] for l in L), L
O = '<br><br><b>Nature, ciels, murs et objets (CC0)</b>'; plus = (open(S + 'v18/credits_plus.txt', encoding='utf8').read().strip() if len(sys.argv) < 9 and __import__('os').path.exists(S + 'v18/credits_plus.txt') else '')
N = '<br>Meubles des maisons (Sketchfab, CC BY 4.0, allégés et réunis) : ' + ', '.join(f'« {a} » : {b}' for a, b, _, _ in L) + '<br>Portes (freesound.org, CC0) : BenjaminNelan, wjtaylor, pagancow, NeoSpica' + ('<br>' + plus if plus else '')
assert '`' not in N and '${' not in N; json.dump([['credits.js', O, N + O]], open(S + 'v18/corr_fin.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
C = '/home/user/gabrielceppi1-blip.github.io/combat-zone/CREDITS.md'; t = open(C, encoding='utf8').read(); H = '## Version 1.8\n'; P = '\n## Programmes libres'
if H in t: a = t.index(H); b = t.index(P, a); t = t[:a].rstrip('\n') + '\n' + t[b:]
sec = '\n' + H + ''.join(f'- « {a} » : {b} (Sketchfab, CC BY 4.0, {u} ; allégé, textures réunies avec celles des autres meubles)\n' for a, b, u, _ in L) + '- Meubles, objets, sols et murs : Poly Haven (CC0)\n- Papiers peints, affiches, plans des pièces, portes et lumières : faits pour ce jeu\n- Sons de portes (Freesound, CC0) : 321086 (BenjaminNelan), 266682 (wjtaylor), 15419 (pagancow), 425089 (NeoSpica)\n' + ('- ' + plus.replace('<br>', '\n- ') + '\n' if plus else '')
i = t.index(P); t = t[:i].rstrip('\n') + '\n' + sec + t[i:]; open(C, 'w', encoding='utf8').write(t); print(len(L), 'meubles crédités')
