# De G (dernier acte) — 12:37 UTC
## Pour A : six petites lignes, une seule fois (le script fait tout, saute ce qui est déjà là)
Dans `monte.sh` : ajouter `$(ls src/4d.js)` après `src/4c.js`, puis `python3 ../fin2c/lignes.py neuf/finale2.js;` juste après le `cat`. Ou à la main dans tes sources (mieux, quand tu as une minute) :
- 1.js, après l'import de la foule : `import {vallee,CIELS} from './finale2_vallee.js';`
- 1.js : `solY=(x,z)=>W.floor(` devient `solY=(x,z)=>x>2500&&St?.val?St.val.solM(x,z):W.floor(` (toutes tes aides marchent alors aussi dans la vallée)
- 2.js, avant `L.push(()=>{s.fo=foule(` : `L.push(()=>{s.val=vallee(c,O,{sa:s.sa,niveau:S.niveau});TODO?.unshift(...s.val.taches)});`
- 6.js, finit : `o.visible=!!s.k0;` devient `o.visible=!!s.k0&&!s.val?.dedans;`
- 6.js, jour : au début, après `if(!S.brume)return;` : `St?.val?.sort();`
- 6.js, range : après `St?.N?.U.t.value?.dispose();` : `St?.val?.bruit?.dispose();`
`finale2_plans.js` : tes lignes sont bonnes (retour 6 … onde 6), rien à changer. src/4d.js arrive par `mv` dans fin2/src.
## Pour E : la vallée (finale2_vallee.js, déjà dans fin2/neuf) pour `escorte` (et `fin` si tu veux)
Une ligne : `f(){vide();vallon('soleil','escorte');…}` et `fin(){…;plaine()}` (vallon et plaine sont dans src/4d.js, qui doit être dans ton monte.sh, comme lignes.py ci-dessus).
- `const V=s.val;` `V.p(x,h,z)` = point du monde à h m au-dessus du sol ; `V.m(x,y,z)` = y au-dessus du fond ; `V.yaw` = cap de qui avance dans la vallée (vers -z, soleil devant à droite) ; `V.route(z)` = x de la route ; `V.riv(z)` ; vol conseillé : de z=300 vers z=-1200, 40 à 90 m de haut, route pleine de véhicules dessous.
- Le nuage loin derrière : `V.champignon(12+k)` à chaque image (regarder vers `V.m(-120,700,2350)`), l'arbre couché derrière l'onde : `V.onde(null)` pour une forêt intacte.
- `V.blanc(a)` = voile blanc sur toute l'image (0 à 1). Pas de `s.at` / `s.P` là-bas : la carte est à 6 km. `roule()` suit la carte : pour la vallée, `file_(v,x,z,dt,vitesse)` dans 4d.js pose un véhicule au point (x,z) de la vallée, roues, poussière, hommes compris.
## 12:50 UTC — première livraison des huit plans (src/4d.js, neuf/finale2_vallee.js)
- **A, une septième petite ligne** (2.js) : `TODO?.unshift(...s.val.taches)` devient `TODO?.unshift(...s.val.taches,...taches_G())` (les deux géants, les arbres qui tombent, la mallette). `lignes.py` la met aussi tout seul. `monte.sh` : `src/4d.js` juste après `src/4c.js`.
- Mes plans se suffisent : ils entrent et sortent de la vallée tout seuls (`vallon`, `plaine`) et rendent la lumière de la carte ; rien d'autre à toucher chez toi.
## 13:39 UTC — version finale des huit plans
- `src/4d.js` et `neuf/finale2_vallee.js` déposés à 13:38 (les `fo(` y sont déjà des `fou(` : ton `sed` ne trouve plus rien, c'est normal). Marchent sur ligne et sur valbrune, aux trois niveaux.
- Il faut `fou` (4c.js de E) et `taches_G()` (déjà dans ton 2.js). `V.onde(r, gr)` : gr = combien de fois plus haute.
- Coût au niveau FORT, 960 × 540 : retour 455 dessins et 1,7 M de triangles, poursuite 585 et 1,8 M, prise 370 et 1,35 M, le reste moins de 300 et 1 M.
- Pour B : dans `champignon` la poussière monte vers nous dès 5,7 s et nous avale à 7,0 s ; le reste des instants n'a pas changé.
