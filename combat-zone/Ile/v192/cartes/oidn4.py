"""Open Image Denoise (Apache 2.0) on a picture of light: debruite(light H x W x 3, covered H x W) -> light without its grain. The filter made for cooked light (RTLightmap)."""
import ctypes as ct, numpy as np, os
D = os.path.dirname(os.path.abspath(__file__)) + '/oidn_lib/oidn/lib.linux.x64/'
def bouche(L, C, n=6):
    """Fills what is empty between the pieces with their neighbours, then with a soft mean: no black edge for the filter."""
    L = np.where(C[..., None], L, 0).astype(np.float32); C = C.copy()
    for _ in range(n):
        s = np.zeros_like(L); k = np.zeros(C.shape, np.float32)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): r = np.roll(C, (dy, dx), (0, 1)); s += np.roll(L, (dy, dx), (0, 1)) * r[..., None]; k += r
        z = ~C & (k > 0); L[z] = s[z] / k[z][:, None]; C |= z
    if not C.all():
        P = [(L * C[..., None], C.astype(np.float32))]
        while min(P[-1][1].shape) > 4: a, w = P[-1]; h, l = w.shape[0] // 2 * 2, w.shape[1] // 2 * 2; f = lambda q: q[:h, :l].reshape(h // 2, 2, l // 2, 2, *q.shape[2:]).sum((1, 3)); P.append((f(a), f(w)))
        a, w = P[-1]; g = a / np.maximum(w, 1e-6)[..., None]
        for a, w in P[-2::-1]: u = np.repeat(np.repeat(g, 2, 0), 2, 1); u = np.pad(u, ((0, max(0, w.shape[0] - u.shape[0])), (0, max(0, w.shape[1] - u.shape[1])), (0, 0)), 'edge')[:w.shape[0], :w.shape[1]]; g = np.where(w[..., None] > 0, a / np.maximum(w, 1e-6)[..., None], u)
        L = np.where(C[..., None], L, g)
    return L.astype(np.float32)
def debruite(L, C=None, fils=3):
    ct.CDLL(D + 'libtbb.so.12.5', mode=ct.RTLD_GLOBAL) if os.path.exists(D + 'libtbb.so.12.5') else None
    if not os.path.exists(D + 'libtbb.so.12'): os.symlink('libtbb.so.12.5', D + 'libtbb.so.12')
    o = ct.CDLL(D + 'libOpenImageDenoise.so.1.4.3'); v = ct.c_void_p; z = ct.c_size_t; o.oidnNewDevice.restype = v; o.oidnNewDevice.argtypes = [ct.c_int]; o.oidnSetDevice1i.argtypes = [v, ct.c_char_p, ct.c_int]; o.oidnCommitDevice.argtypes = [v]; o.oidnNewFilter.restype = v; o.oidnNewFilter.argtypes = [v, ct.c_char_p]; o.oidnSetSharedFilterImage.argtypes = [v, ct.c_char_p, v, ct.c_int, z, z, z, z, z]; o.oidnCommitFilter.argtypes = [v]; o.oidnExecuteFilter.argtypes = [v]; o.oidnGetDeviceError.argtypes = [v, ct.POINTER(ct.c_char_p)]; o.oidnGetDeviceError.restype = ct.c_int; o.oidnReleaseFilter.argtypes = [v]; o.oidnReleaseDevice.argtypes = [v]
    A = np.ascontiguousarray(bouche(L, C) if C is not None else L.astype(np.float32)); B = np.zeros_like(A); H, W = A.shape[:2]; d = o.oidnNewDevice(1); o.oidnSetDevice1i(d, b'numThreads', fils); o.oidnCommitDevice(d); f = o.oidnNewFilter(d, b'RTLightmap')
    for n, q in ((b'color', A), (b'output', B)): o.oidnSetSharedFilterImage(f, n, q.ctypes.data_as(v), 3, W, H, 0, 0, 0)
    o.oidnCommitFilter(f); o.oidnExecuteFilter(f); e = ct.c_char_p(); k = o.oidnGetDeviceError(d, ct.byref(e)); o.oidnReleaseFilter(f); o.oidnReleaseDevice(d)
    if k: raise RuntimeError(f'oidn {k} {e.value}')
    return B
