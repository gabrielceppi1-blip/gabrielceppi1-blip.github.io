# The true reseau.js, echauffe.js and amis_voitures.js of the last « refaire », around them a world of paper: run by node, for 2 or 3 players in one process.
cd $(dirname $0); I=../Ile; cp $I/reseau.js $I/echauffe.js $I/amis_voitures.js $I/attente.js $I/noms.js .; 
echo "export const v3=(x=0,y=0,z=0)=>({x,y,z,set(a,b,c){this.x=a;this.y=b;this.z=c;return this},lengthSq(){return this.x**2+this.y**2+this.z**2},distanceTo(){return 9},project(){return this}});" > monde.js
echo "export const glisseur=()=>false;" > mouvement.js; echo "export const VIFS={};" > eclats.js; echo "export const insigneP=()=>'';" > insignes.js; echo "export const DUR={on:false,veut:false,vie:1};" > dur.js; echo "export const finder=()=>({stop(){},reopen(){},called(){}});" > recherche.js; echo "export const LIGNE={mot:t=>t};" > ligne.js; echo "export const niveauDe=()=>1;" > manche.js; echo "export const doux=0,image=0;" > autour.js
sed -i "s/^import \* as T from 'three';//; s/import \* as T from 'three';//" reseau.js
echo '{"type":"module"}' > package.json
