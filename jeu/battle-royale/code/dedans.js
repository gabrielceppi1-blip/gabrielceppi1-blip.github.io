// The inside of the houses: each piece of furniture is kept once; a house only says where it puts them and how much light reaches every point.
/** The same furniture as loose triangles, for what a bullet meets. */
export const soupe=g=>{const P=g.attributes.position.array,X=g.index.array,n=g.userData.dur??X.length,f=new Float32Array(n*3);for(let i=0;i<n;i++){const j=X[i]*3;f[i*3]=P[j];f[i*3+1]=P[j+1];f[i*3+2]=P[j+2]}return f};
