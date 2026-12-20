# Assemble le jeu en un seul fichier : index.html
import pathlib
here = pathlib.Path(__file__).parent
src = here / 'src'
order = ['util', 'data', 'icons', 'photo', 'tex', 'models', 'assetdata', 'assets', 'kenney', 'kit', 'game', 'zones', 'budget', 'life', 'render', 'world', 'post', 'ui', 'net', 'audio', 'main']
three = (here / 'vendor' / 'three.min.js').read_text(encoding='utf8')
js = '\n'.join((src / f'{n}.js').read_text(encoding='utf8') for n in order)
assert '</script' not in js.lower(), 'balise script dans le code'
assert '</script' not in three.lower()
# les polices sont mises dans le fichier : le jeu garde son look même sans internet
import base64, re
fonts = ''
for fam, f, w in [('Fredoka', 'fredoka', '300 700'), ('Nunito', 'nunito', '200 1000'), ('Inter', 'inter', '100 900')]:
    b64 = base64.b64encode((here / 'vendor' / 'fonts' / f'{f}.woff2').read_bytes()).decode()
    fonts += f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}\n"
html = (src / 'index.src.html').read_text(encoding='utf8')
html = re.sub(r'<link rel="preconnect"[^>]*>\n', '', html)
html = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', '<style>' + fonts + '</style>\n', html)
html = html.replace('/*@@THREE@@*/', three).replace('/*@@SCRIPTS@@*/', js)
(here / 'index.html').write_text(html, encoding='utf8')
print('index.html', len(html.encode('utf8')), 'octets')
