#!/usr/bin/env python3
"""Loop check: the last frame must equal frame 0, pixel for pixel.

Usage: check_loop.py first_frame.jpg last_frame.jpg
Prints OK, or the bounding box of the difference. Typical causes: an extra element that only
exists in one of the two frames (a URL, a caption), or a text offset that differs by a pixel
between two layouts.
"""
import sys
from PIL import Image, ImageChops
a, b = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB")
box = ImageChops.difference(a, b).convert("L").getbbox()
print("OK, identical" if box is None else "DIFFERENT in box %s" % (box,))
sys.exit(0 if box is None else 1)
