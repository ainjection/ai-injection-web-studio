# Pull the thick wall strokes out of an agent floor plan PNG and merge them into boxes (pixel rects).
import sys, json
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
g = np.array(Image.open(src).convert('L'))
ink = Image.fromarray(((g < 90) * 255).astype('uint8'))
k = 7  # strokes thinner than this (text, fixtures, door arcs) disappear
thick = np.array(ink.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))) > 0
H, W = thick.shape
# greedy rectangle merge: horizontal runs per row, then extend runs downward while identical
used = np.zeros_like(thick)
rects = []
for y in range(H):
    x = 0
    while x < W:
        if thick[y, x] and not used[y, x]:
            x0 = x
            while x < W and thick[y, x] and not used[y, x]: x += 1
            x1 = x
            y1 = y + 1
            while y1 < H and thick[y1, x0:x1].all() and not used[y1, x0:x1].any(): y1 += 1
            used[y:y1, x0:x1] = True
            if (x1 - x0) * (y1 - y) >= 40: rects.append([x0, y, x1, y1])
        else:
            x += 1
json.dump({'w': W, 'h': H, 'rects': rects}, open(out, 'w'))
print(len(rects), 'rects')
Image.fromarray((thick * 255).astype('uint8')).save(out.replace('.json', '_mask.png'))
