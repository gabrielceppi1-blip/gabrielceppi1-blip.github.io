"""The files of the game inside the page, 3 % heavier than themselves instead of 33 % (base64). 31 bytes = 8 numbers of 31 bits, each written with 4 signs taken among 216
that a page read as windows-1252 gives back as they are (no zero, no return, no « < », none of the 32 places where windows-1252 is not Latin-1)."""
import re
import numpy as np
SIGNES = np.array([*range(1, 10), 11, *range(14, 26), *range(28, 60), *range(61, 127), *range(160, 256)], np.uint8); assert len(SIGNES) == 216
RET = np.zeros(256, np.uint8); RET[SIGNES] = np.arange(216, dtype=np.uint8)
def code(d, lot=31 << 17):
    out = []
    for i in range(0, len(d), lot):
        b = np.frombuffer(d[i:i + lot], np.uint8); n = -(-len(b) // 31); a = np.zeros((n, 32), np.uint8); a[:, :31].flat[:len(b)] = b; w = a.view('>u8').astype(np.uint64); o = np.empty((n, 32), np.uint8)
        for k in range(8):
            q, r = divmod(k * 31, 64); v = w[:, q] << np.uint64(r)
            if r > 33: v = v | (w[:, q + 1] >> np.uint64(64 - r))
            v = (v >> np.uint64(33)).astype(np.uint32)
            for j in (3, 2, 1, 0): v, m = np.divmod(v, np.uint32(216)); o[:, k * 4 + j] = SIGNES[m]
        out.append(o.tobytes())
    return b''.join(out)
def lit(s, n):
    c = RET[np.frombuffer(s, np.uint8)].reshape(-1, 32).astype(np.uint64); v = np.zeros((len(c), 8), np.uint64)
    for j in range(4): v = v * np.uint64(216) + c[:, j::4]
    w = np.zeros((len(c), 8), np.uint32)
    for i in range(7): w[:, i] = ((v[:, i] << np.uint64(i + 1)) | (v[:, i + 1] >> np.uint64(30 - i))) & np.uint64(0xffffffff)
    w[:, 7] = (v[:, 7] & np.uint64(0xffffff)) << np.uint64(8); return w.astype('>u4').view(np.uint8).reshape(-1, 32)[:, :31].tobytes()[:n]
# The same in the page: CZ_B(text, how many bytes).
JS = r"""window.CZ_BF=()=>{const T=new Uint8Array(256);let k=0;for(const[a,b]of[[1,9],[11,11],[14,25],[28,59],[61,126],[160,255]])for(let i=a;i<=b;i++)T[i]=k++;return(s,n)=>{const L=s.length,o=new Uint8Array(n??L/32*31);/* what goes past the end is lost by itself */let i=0,p=0,a=0,b=0,w=0;const v=()=>{const r=((T[s.charCodeAt(i)]*216+T[s.charCodeAt(i+1)])*216+T[s.charCodeAt(i+2)])*216+T[s.charCodeAt(i+3)]|0;i+=4;return r};while(i<L){a=v();for(let j=0;j<7;j++){b=v();w=a<<j+1|b>>>30-j;o[p]=w>>>24;o[p+1]=w>>>16;o[p+2]=w>>>8;o[p+3]=w;p+=4;a=b}o[p]=a>>>16;o[p+1]=a>>>8;o[p+2]=a;p+=3}return o}};window.CZ_B=CZ_BF();"""
def ascii_page(t):
    r"""The words of the page itself, in plain ASCII: &#233; in the page, \u00e9 in its scripts, \e9 in its styles."""
    t = t.replace('<meta charset="utf-8">', '<meta charset="windows-1252">').replace('<meta charset=utf-8>', '<meta charset="windows-1252">')
    parts = re.split(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)', t, flags=re.S | re.I); U = lambda c: ''.join('\\u%04x' % (x[0] | x[1] << 8) for x in zip(*[iter(c.encode('utf-16-le'))] * 2))
    for i, p in enumerate(parts): parts[i] = re.sub(r'[^\x00-\x7f]', (lambda m: U(m[0])) if p[:7].lower() == '<script' else (lambda m: '\\%x ' % ord(m[0])) if p[:6].lower() == '<style' else (lambda m: '&#%d;' % ord(m[0])), p)
    return ''.join(parts)
def ascii_js(t): return ascii_page('<script>' + t + '</script>')[8:-9]
if __name__ == '__main__':
    import os, time
    for n in (0, 1, 30, 31, 32, 61, 62, 63, 1000003): d = os.urandom(n); assert lit(code(d), n) == d, n
    d = os.urandom(20_000_000); t = time.time(); c = code(d); print('code', round(time.time() - t, 2), 's', len(c) / len(d)); t = time.time(); assert lit(c, len(d)) == d; print('lit', round(time.time() - t, 2)); assert not set(c) & {0, 10, 13, 60, *range(128, 160)}
