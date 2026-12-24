export const chiffre=n=>{let h=7;for(const q of String(n))h=h*31+q.charCodeAt(0)>>>0;return h};
export const niveauDe=n=>1+chiffre(n)%54;
