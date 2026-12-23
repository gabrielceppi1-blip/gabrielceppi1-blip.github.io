"""Light pictures without grain: Intel's Open Image Denoise (filter made for light maps), one face at a time so that no light runs from one face to the other."""
import sys, os, ctypes, numpy as np
D = "/tmp/claude-0/s/676820219990/scratchpad/v18/oidn/lib/oidn/lib.linux.x64/"
ctypes.CDLL(D + "libtbb.so.12.5", mode=ctypes.RTLD_GLOBAL); L = ctypes.CDLL(D + "libOpenImageDenoise.so.1.4.3")
V, C, Z, I = ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_int
for n, r, a in (("oidnNewDevice", V, [I]), ("oidnCommitDevice", None, [V]), ("oidnSetDevice1i", None, [V, C, I]), ("oidnNewFilter", V, [V, C]), ("oidnSetSharedFilterImage", None, [V, C, V, I, Z, Z, Z, Z, Z]), ("oidnSetFilter1b", None, [V, C, ctypes.c_bool]), ("oidnCommitFilter", None, [V]), ("oidnExecuteFilter", None, [V]), ("oidnReleaseFilter", None, [V]), ("oidnGetDeviceError", I, [V, ctypes.POINTER(C)])): f = getattr(L, n); f.restype = r; f.argtypes = a
dev = L.oidnNewDevice(1); L.oidnSetDevice1i(dev, b"numThreads", int(os.environ.get("FILS", 2))); L.oidnSetDevice1i(dev, b"setAffinity", 0) if 0 else None; L.oidnCommitDevice(dev)
def net(a):
    a = np.ascontiguousarray(a, np.float32); o = np.zeros_like(a); h, w = a.shape[:2]; f = L.oidnNewFilter(dev, b"RTLightmap")
    L.oidnSetSharedFilterImage(f, b"color", a.ctypes.data, 3, w, h, 0, 0, 0); L.oidnSetSharedFilterImage(f, b"output", o.ctypes.data, 3, w, h, 0, 0, 0); L.oidnCommitFilter(f); L.oidnExecuteFilter(f); e = C(); k = L.oidnGetDeviceError(dev, ctypes.byref(e)); L.oidnReleaseFilter(f)
    if k: raise RuntimeError(e.value)
    return o
def lisse(a, rects, S):
    """Faces are packed again with wide borders repeated around each of them, cleaned in a few big sheets, and put back."""
    B = 10; T = []; M = max(256, *(max(w, h) + 2 * B + 4 for _, _, w, h in rects)); W = min(2048, max(1024, M)); x = y = hh = 0
    for i, (u, v, w, h) in sorted(enumerate(rects), key=lambda q: -q[1][3]):
        x0, y0, x1, y1 = u, v, min(S, u + w), min(S, v + h); p, q = x1 - x0 + 2 * B, y1 - y0 + 2 * B
        if x + p > W: x, y, hh = 0, y + hh, 0
        T.append((x, y, x0, y0, x1, y1)); x += p; hh = max(hh, q)
    big = np.zeros((y + hh, W, 3), np.float32)
    for x, y, x0, y0, x1, y1 in T: big[y:y + y1 - y0 + 2 * B, x:x + x1 - x0 + 2 * B] = np.pad(a[y0:y1, x0:x1], ((B, B), (B, B), (0, 0)), "symmetric")          # mirrored: repeated grain would look like stripes
    big = net(np.maximum(big, 0))
    for x, y, x0, y0, x1, y1 in T:                          # with one more point all around, for the filtering of the card
        l, t, r, b = min(1, x0), min(1, y0), min(1, S - x1), min(1, S - y1); a[y0 - t:y1 + b, x0 - l:x1 + r] = big[y + B - t:y + B + y1 - y0 + b, x + B - l:x + B + x1 - x0 + r]
    return a
if __name__ == "__main__":
    r = np.random.default_rng(1); g = np.linspace(.2, 3, 256)[None, :, None] * np.ones((256, 1, 3)); n = (g * r.exponential(1, g.shape)).astype(np.float32); o = net(n); print("avant", np.abs(n - g).mean().round(3), "après", np.abs(o - g).mean().round(3)); z = lisse(n.copy(), [(0, 0, 100, 256), (100, 0, 156, 256)], 256); print("morceaux", np.abs(z - g).mean().round(3))
