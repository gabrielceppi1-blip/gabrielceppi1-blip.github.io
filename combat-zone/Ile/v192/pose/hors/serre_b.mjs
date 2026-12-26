// hors/Ile/serre_esc.js
async function ouvre(b, J) {
  if (!(b[0] === 69 && b[1] === 83 && b[2] === 67 && b[3] === 49)) return b;
  const s = new Uint8Array(await new Response(new Blob([b.subarray(4)]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer());
  let end = J.col.p + J.col.n * 18;
  for (const p of J.parts) end = Math.max(end, p.x + p.i * (p.w ? 4 : 2), p.p + p.n * 8, p.r + p.n * 4, p.u + p.n * 4, p.l !== void 0 ? p.l + p.n * 4 : 0, p.k !== void 0 ? p.k + p.n * 4 : 0);
  const o = new ArrayBuffer(end + 7 & ~7);
  let k = 0;
  const seize = (at, n, c) => {
    const v = new Uint16Array(o, at, n * c), N = n * c, h = k + N;
    let q = k;
    for (let j = 0; j < c; j++) {
      let a = 0;
      for (let i = j; i < N; i += c, q++) {
        const z = s[q] | s[q + N] << 8;
        a = a + (z >>> 1 ^ -(z & 1)) & 65535;
        v[i] = a;
      }
    }
    k = h + N;
  }, huit = (at, n) => {
    const v = new Uint8Array(o, at, n * 4);
    for (let j = 0; j < 4; j++) for (let i = j; i < n * 4; i += 4) v[i] = s[k++];
  };
  for (const p of J.parts) {
    seize(p.p, p.n, 4);
    huit(p.r, p.n);
    seize(p.u, p.n, 2);
    if (p.l !== void 0) seize(p.l, p.n, 2);
    if (p.k !== void 0) huit(p.k, p.n);
    const v = p.w ? new Uint32Array(o, p.x, p.i) : new Uint16Array(o, p.x, p.i), n = p.i;
    let a = 0;
    for (let i = 0; i < n; i++) {
      const z = s[k + i] | s[k + n + i] << 8 | s[k + 2 * n + i] << 16;
      a += z & 1 ? -(z + 1 >>> 1) : z >>> 1;
      v[i] = a;
    }
    k += 3 * n;
  }
  seize(J.col.p, J.col.n, 9);
  return new Uint8Array(o);
}

// hors/serre.mjs
import fs from "fs";
var V = "/tmp/claude-0/s/676820219990/scratchpad/v192/";
for (const id of ["cloitre", "rotonde", "serre", "toits", "chai", "train", "palace", "theatre"]) {
  const J = JSON.parse(fs.readFileSync(V + `pose/f/plus_esc_${id}.json`)), t0 = performance.now(), a = await ouvre(new Uint8Array(fs.readFileSync(V + `pose/f/plus_esc_${id}.bin`)), J), dt = performance.now() - t0, b = new Uint8Array(fs.readFileSync(V + `cartes/${id}/sortie/plus_esc_${id}.bin`));
  let bad = 0, n = 0;
  const cmp = (at, l) => {
    for (let i = at; i < at + l; i++) {
      n++;
      if (a[i] !== b[i]) bad++;
    }
  };
  for (const p of J.parts) {
    cmp(p.p, p.n * 8);
    cmp(p.r, p.n * 4);
    cmp(p.u, p.n * 4);
    if (p.l !== void 0) cmp(p.l, p.n * 4);
    if (p.k !== void 0) cmp(p.k, p.n * 4);
    cmp(p.x, p.i * (p.w ? 4 : 2));
  }
  cmp(J.col.p, J.col.n * 18);
  console.log(id, "octets compar\xE9s", n, "diff\xE9rents", bad, "ouvert en", dt.toFixed(0), "ms");
}
