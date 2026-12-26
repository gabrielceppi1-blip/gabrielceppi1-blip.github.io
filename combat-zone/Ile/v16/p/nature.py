# murs changes the same line of monde.js: only the beginning of it is needed.
s=open('crochets.py').read()
a='("uHaut.value=hauteur;visible(true);","uHaut.value=hauteur;NAT.ile();visible(true);")'
assert s.count(a)==1,'le crochet NAT.ile a changé'
s=s.replace(a,'("uHaut.value=hauteur;","uHaut.value=hauteur;NAT.ile();")')
exec(compile(s,'nature/crochets.py','exec'))
