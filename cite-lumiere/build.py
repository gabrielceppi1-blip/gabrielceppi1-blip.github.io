# Assemble le jeu en un seul fichier : index.html
import pathlib
here = pathlib.Path(__file__).parent
src = here / 'src'
order = ['util', 'data', 'icons', 'tex', 'models', 'game', 'render', 'ui', 'net', 'audio', 'main']
three = (here / 'vendor' / 'three.min.js').read_text(encoding='utf8')
js = '\n'.join((src / f'{n}.js').read_text(encoding='utf8') for n in order)
assert '</script' not in js.lower(), 'balise script dans le code'
assert '</script' not in three.lower()
html = (src / 'index.src.html').read_text(encoding='utf8').replace('/*@@THREE@@*/', three).replace('/*@@SCRIPTS@@*/', js)
(here / 'index.html').write_text(html, encoding='utf8')
print('index.html', len(html.encode('utf8')), 'octets')
