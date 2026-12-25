export const v3=(x=0,y=0,z=0)=>({x,y,z,set(a,b,c){this.x=a;this.y=b;this.z=c;return this},lengthSq(){return this.x**2+this.y**2+this.z**2},distanceTo(){return 9},project(){return this}});
