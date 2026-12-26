import sys
from PIL import Image
o, c, w, h, L = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:]
W = Image.new("RGB", (c * w, ((len(L) + c - 1) // c) * h))
for i, f in enumerate(L): W.paste(Image.open(f).convert("RGB").resize((w, h), 3), ((i % c) * w, (i // c) * h))
W.save(o, quality=88)
