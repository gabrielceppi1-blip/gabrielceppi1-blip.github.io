"""The two pages of each outfit side by side, for the matches: f/p_<n>.webp."""
import os; from PIL import Image
O='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'
for n in('femme','banquise','eclipse'):
    if not all(os.path.exists(O+f'sortie/match_{n}_{p}.png') for p in'ab'): continue
    i=Image.new('RGB',(4096,2048)); [i.paste(Image.open(O+f'sortie/match_{n}_{p}.png').convert('RGB'),(k*2048,0)) for k,p in enumerate('ab')]; i.save(O+f'f/p_{n}.x.webp',quality=84,method=4); os.replace(O+f'f/p_{n}.x.webp',O+f'f/p_{n}.webp'); print('p_'+n,'%.2f Mo'%(os.path.getsize(O+f'f/p_{n}.webp')/1e6))
