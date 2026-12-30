// Which of the new cars stands where an old one stood: the same place, the same side, a model of the same size. Drawn from the place itself, so that every computer sees the same street. Sixth number of an object: colour + 16 x state (autos2.js).
const COULEURS=['blanc','creme','rouge','bleu','ciel','vert','sauge','ocre','gris','brun','bordeaux','orange','jaune','armee'];
/** Colour and state of one of them, for the copies. */
export const decode=t=>[COULEURS[(t??0)&15]??'creme',(t??0)>>4];
