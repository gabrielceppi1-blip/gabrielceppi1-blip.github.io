// After files have been taken away from the site: the arms and the models of the island are all there.
module.exports=async({p,say})=>{say('armes',JSON.stringify(await p.evaluate(()=>({evo:['evo','cz','m4','akm','awm','mp5'].map(n=>n+' '+!!cz.W?.A?.[n]),absents:Object.keys(cz.W?.PL?.inst??{}).filter(n=>!cz.W.A[n]).slice(0,20),armes:cz.arms?.length}))))};
