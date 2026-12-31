// The name of a weapon as one reads it. The keys of the accounts never change: only what is written on the screen goes through here.
const VUS={'SVD':'Dragunov','Magnum 357':'.357 Magnum','RPG':'RPG-7','CZ 75 Auto':'CZ75'};
export const nomArme=n=>VUS[n]??n;
