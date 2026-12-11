"""Measure per-building hover-light metrics on the current composite.

Uses the SAME masks as the rebuild script (tools/city_masks.py) so the numbers
reflect exactly what is rendered. Reports, per building:
  baseL / litL  — mean luminance of the building's glass before/after compositing
  deltaL        — how much brighter the glass got (the perceived glow strength)
  core          — fraction of glass pixels with strong light (a>0.5); ~1 = flat fill
  feather       — fraction with a>0.02 but a<=0.5; higher = more window-like
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from city_masks import build_masks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
base = np.asarray(Image.open(ROOT / "city-paper-base.webp").convert("RGB")).astype(np.float32)
lights = Image.open(ROOT / "city-window-lights.webp").convert("RGBA")
L = np.asarray(lights).astype(np.float32)
a = L[:, :, 3] / 255.0
rgbl = L[:, :, :3]
comp = rgbl * a[:, :, None] + base * (1 - a[:, :, None])
blum = base[:, :, 0] * 0.299 + base[:, :, 1] * 0.587 + base[:, :, 2] * 0.114
clum = comp[:, :, 0] * 0.299 + comp[:, :, 1] * 0.587 + comp[:, :, 2] * 0.114

masks = build_masks(base.shape[0], base.shape[1])

print(f"{'bldg':8} {'baseL':>6} {'litL':>6} {'deltaL':>7} {'core':>6} {'feather':>8}")
for name, m in masks.items():
    sel = m > 127
    if not sel.any():
        print(f"{name:8} (empty mask)")
        continue
    a_sel = a[sel]
    core = float((a_sel > 0.5).mean())
    feather = float(((a_sel > 0.02) & (a_sel <= 0.5)).mean())
    print(
        f"{name:8} {blum[sel].mean():6.1f} {clum[sel].mean():6.1f} "
        f"{clum[sel].mean() - blum[sel].mean():7.1f} {core:6.2f} {feather:8.2f}"
    )
