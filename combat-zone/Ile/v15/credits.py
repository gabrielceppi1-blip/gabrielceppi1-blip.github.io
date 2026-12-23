# The screen of the credits: every author of what is in the v1.5. python3 credits.py <Ile/>
import sys,re
R=sys.argv[1];S='/tmp/claude-0/s/676820219990/scratchpad/v15/'
t=open(S+'commun4/credits.js',encoding='utf8').read();a,b=t.index('`')+1,t.rindex('`');L=t[a:b].split('<br>')
k=L.index('',1);M=L[1:k];rest=L[k:]
for m in ["« S.W.A.T. Operator - 4k Followers Special Remaster » : SpatialNeglect","Pièces des soldats : bobeer, Simon Coenen, Bzovius, Shedmon, Albin, VassKacsoHunor, N-GONE","« Forklift Truck » : louis-muir","« Kamaz 5330 » : Brout","« Fuel Truck » : simonthedigger","« j type hanger » : ElectricL"]:
    if m not in M: M.append(m)
# the lines that the builders have added in the assembly
u=open(R+'credits.js',encoding='utf8').read();U=u[u.index('`')+1:u.rindex('`')].split('<br>')
ajout=[x for x in U if x.startswith('« ') and x not in M and 'Stoner' not in x and 'Bouncing' not in x];M+=ajout
i=rest.index('<b>Affichage</b>')
extra=['<b>Sons des rechargements</b> (freesound.org, CC BY 4.0, coupés et mis à niveau)','« Stoner 63 », « G3 », « MP5 », « PSA AR », « M&amp;P15 », « Baby Desert Eagle III », « Model 225 Bolt », « AL3.0 Wheel », « Maverick 88 Pump », « Stoeger Coach Gun » : smill.and.welson','« Bouncing Shell Casings » : GryffDavid (CC0)','',
'<b>Voix</b>','Synthèse vocale Qwen3-TTS, Alibaba (Apache 2.0). Voix inventées, textes écrits pour le jeu.','',
'<b>Musique et bruitages libres</b> (freesound.org, CC0)','« Uplifting Dramatic Soundtrack - War Around Us » : MusicByMisterbates','meisterleise, DexD73, Starscade, ikbenraar, kyles, ahriik, Vrymaa, Farepello, timpet55, vacuumfan7072, felix.blume, NickTayloe, Sadiquecat, draftcraft, klangfabrik, LeMudCrab','« Lockheed C-130 Hercules » : mgg8 (Sketchfab, CC0)','« Belfast Sunset » : Dimitrios Savva, Greg Zaal, Jarod Guest (Poly Haven, CC0)','',
'<b>Lettres</b>','Barlow, The Barlow Project Authors (SIL Open Font License 1.1)','']
rest=rest[:i]+extra+rest[i:]
out='<br>'.join(L[:1]+M+rest);open(R+'credits.js','w',encoding='utf8').write(t[:a]+out+t[b:]);print('crédits',len(M),'modèles, ajoutés ici :',ajout)
