// The movements that stay as they were: the same picture before and after
const F=[[2.4,1.7,-3.2],[0,.85,0],34],P=[['mort1',.35],['mort1',.98],['mort4',.6],['mort5',.98],['voile',.3],['nage',.4],['brasse',.3],['quad',.3],['salut',.5],['assis',.3],['porte',.3],['court_libre',.3],['bouclier',.3],['soigne',.4],['tireur',.4],['jumelles',.5]].filter(([c])=>cz_.PP.clips[c]).map(([c,t])=>[c+' '+t,{clip:c,t,arm:/^(mort|quad|assis)/.test(c)?'M4A1':null,plus:{puppet:true}},F]);
const out={[A?.f??'purs.jpg']:await planche(P,8,230,250)};
// no weapon in the hands: walking, standing
return out
