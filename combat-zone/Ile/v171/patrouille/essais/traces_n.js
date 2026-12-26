const fs=await import('fs'),A=globalThis.ARGS_;const code=fs.readFileSync('/tmp/claude-0/s/676820219990/scratchpad/v171/patrouille/essais/traces.js','utf8');
const r=await P.a.evaluate(async([c,a])=>{const F=Object.getPrototypeOf(async()=>{}).constructor;return await new F('A',c)(a)},[code,A]);fs.writeFileSync(A.out,r);return 'écrit '+r.length
