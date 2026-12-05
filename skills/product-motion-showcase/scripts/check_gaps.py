#!/usr/bin/env python3
"""Gap check: find stretches where the frame is empty (only background).

Usage: check_gaps.py frames_dir [bg_hex] [fps]
Frames are f0000.jpg, f0001.jpg ... Exit code 1 when an empty run of 2 or more frames is found.
A run that long is a visible hole between two scenes: fix the overlap or the delay, never accept it.
"""
import sys, glob
import numpy as np
from PIL import Image
d = sys.argv[1]
bg = sys.argv[2].lstrip("#") if len(sys.argv) > 2 else "F4F4F6"
fps = float(sys.argv[3]) if len(sys.argv) > 3 else 25
bgc = np.array([int(bg[i:i + 2], 16) for i in (0, 2, 4)])
fr = sorted(glob.glob(d + "/f*.jpg"))
cov = []
for f in fr:
    im = np.asarray(Image.open(f).convert("RGB").resize((192, 108))).astype(int)
    cov.append(float((np.abs(im - bgc).sum(2) > 30).mean()))
runs, s = [], None
for n, v in enumerate(cov + [1]):
    if v < .004 and s is None:
        s = n
    if v >= .004 and s is not None:
        if n - s >= 2:
            runs.append((round(s / fps, 2), round(n / fps, 2)))
        s = None
print("frames", len(fr), "empty runs (>=2 frames):", runs)
sys.exit(1 if runs else 0)
