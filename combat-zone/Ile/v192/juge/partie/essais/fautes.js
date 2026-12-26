const m=new Map;for(const e of E_)m.set(e,(m.get(e)??0)+1);return[...m].slice(0,8).map(([e,k])=>k+'x '+e.slice(0,600))
