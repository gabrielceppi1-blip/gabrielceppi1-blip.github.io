// the programs alive on the card: their keys, one file for each call (prog_<n>.json)
let n=0;module.exports=async({p,say})=>{const r=await p.evaluate(()=>cz.gl.info.programs.map(q=>[q.name,q.cacheKey,q.usedTimes]));require('fs').writeFileSync((process.env.PROGS??__dirname+'/../prog')+'_'+(n++)+'.json',JSON.stringify(r));say('programmes écrits',r.length)}
