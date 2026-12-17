# Assemble le jeu en un seul fichier : index.html
import pathlib
here = pathlib.Path(__file__).parent
src = here / 'src'
order = ['data', 'icons', 'art', 'game', 'render', 'ui', 'net', 'audio', 'main']
js = '\n'.join((src / f'{n}.js').read_text(encoding='utf8') for n in order)
assert '</script' not in js.lower(), 'balise script dans le code'
html = (src / 'index.src.html').read_text(encoding='utf8').replace('/*@@SCRIPTS@@*/', js)
(here / 'index.html').write_text(html, encoding='utf8')
print('index.html', len(html.encode('utf8')), 'octets')
