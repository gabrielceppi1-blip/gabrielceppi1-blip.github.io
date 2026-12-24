"""The sheet of fresh things and of free models (images/frais.png, 2048 x 1024) and their light shapes (images/frais.npz): every model of images/mod gets its own cell."""
import numpy as np, json, sys
from PIL import Image
O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"; W, H = 2048, 1024; A = np.full((H, W, 3), 128, np.uint8); js = {}
def cell(n, i, x, y, s):
    a = np.load(f"{O}/images/mod/{n}_{i}.npy").copy(); q = a[..., :3].astype(np.float32); v = q.sum(2) > (6 if n != 'food_avocado_01' else 14); q[~v] = q[v].mean(0) if v.any() else 128; a[..., :3] = q; im = Image.fromarray(a[..., :3]).resize((s, s), 3); A[y:y + s, x:x + s] = np.asarray(im); return [(x + 1) / W, (y + 1) / H, (s - 2) / W, (s - 2) / H]
F = "food_apple_01 food_avocado_01 food_kiwi_01 food_lime_01 lemon food_pears_asian_01 food_pomegranate_01 yellow_onion sweet_potato bananas food_ginger_01 croissant hamburger_buns strawberry_chocolate_cake carrot_cake wicker_basket_02".split()
G = "cardboard_box_01:512 plastic_crate_02:512 hand_truck:256 WetFloorSign_01:256 korean_fire_extinguisher_01:256 plastic_broom:128 security_camera_02:128 wooden_crate_02:256 wicker_basket_01:256".split(); out = {}
def pose(n, L):
    d = np.load(f"{O}/images/mod/{n}.npz"); U = d["U"].copy(); g = d["G"]
    U = np.where((U < -0.02) | (U > 1.02), U % 1, np.clip(U, 0, 1))
    for i, c in enumerate(L): m = np.repeat(g == i, 3); U[m] = np.array(c[:2]) + U[m] * np.array(c[2:])
    out[n + "_P"], out[n + "_N"], out[n + "_U"] = d["P"], d["N"], U
for i, n in enumerate(F): pose(n, [cell(n, 0, (i % 4) * 256, (i // 4) * 256, 256)])
pose("cardboard_box_01", [cell("cardboard_box_01", 0, 1024, 0, 512)]); pose("plastic_crate_02", [cell("plastic_crate_02", 0, 1536, 0, 512)])
for i, n in enumerate("hand_truck WetFloorSign_01 wooden_crate_02 wicker_basket_01".split()): pose(n, [cell(n, 0, 1024 + 256 * (i % 4), 512, 256)])
pose("plastic_broom", [cell("plastic_broom", 0, 1408, 768, 128)]); pose("security_camera_02", [cell("security_camera_02", 0, 1536, 768, 128)])
Image.fromarray(A).save(O + "/images/frais.png"); np.savez_compressed(O + "/images/frais.npz", **out); print(len(out) // 3)
