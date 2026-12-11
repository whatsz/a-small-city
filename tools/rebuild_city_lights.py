"""Rebuild the hover-light texture from the city artwork's own window pixels.

The masks follow the visible glazing of each building, not whole facades.
Keeping the source pixels inside each mask leaves window frames and room
details dark, so the result reads as light coming through the windows instead
of a flat colour layer pasted over the building.

Work and coffee were traced again so their panes sit on the real glass (the
old rectangles lit blank wall). Film's rows were widened onto the full glass
bands and given a gentle bloom, so the whole cinema reads as lit from within.
Writing's upper band was shortened at the right end, where it used to spill
onto the neighbouring wall.
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from city_masks import build_masks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "city-paper-base.webp"
OUTPUT = ROOT / "city-window-lights.webp"
OUTPUT_SMALL = ROOT / "city-window-lights-1600.webp"


def pane(x0, y0, x1, y1, rise=0):
    """A source-pixel window aperture with an optional perspective rise."""
    return [(x0, y0), (x1, y0 - rise), (x1, y1 - rise), (x0, y1)]


# Per-building finishing. The bloom is a very soft warm halo outside the
# glass; it makes the light feel emitted rather than pasted on. Every building
# uses the same gentle bloom so the six share one light character. `strength`
# evens the emission across the six (work/coffee run slightly brighter from the
# artwork's own warm panes, so they are dialled down to match life/people/
# writing). Film is a continuous curtain wall, not punched windows, so it takes
# a larger lift to read as filled from within — with a tighter bloom so it
# never spills past the glass edges.
TUNING = {
    "work_left": {"bloom": (5, 0.06), "lift": (0, 0, 0), "warm": (46, 8, -26), "strength": 1.0},
    "work_right": {"bloom": (5, 0.06), "lift": (0, 0, 0), "warm": (40, 2, -34), "strength": 0.72},
    "coffee": {"bloom": (5, 0.06), "lift": (0, 0, 0), "warm": (16, 5, -22), "strength": 0.66},
    "film": {"bloom": (3, 0.04), "lift": (88, 68, 40), "warm": (10, 2, -8), "strength": 1.0},
    "life": {"bloom": (5, 0.06), "lift": (0, 0, 0), "strength": 1.0},
    "people": {"bloom": (5, 0.06), "lift": (0, 0, 0), "strength": 1.0},
    "writing": {"bloom": (5, 0.06), "lift": (0, 0, 0), "strength": 1.0},
}


image = Image.open(SOURCE).convert("RGBA")
width, height = image.size
image_array = np.asarray(image)
rgb = image_array[:, :, :3].astype(np.float32)
matte = np.asarray(image.getchannel("A"), dtype=np.float32) / 255.0
red, green, blue = (rgb[:, :, index] for index in range(3))
luminance = red * 0.299 + green * 0.587 + blue * 0.114

building_masks = build_masks(height, width)

# Preserve the artwork's internal structure. The screen-like lift warms and
# brightens the glass, while the dark mullions still read as dark mullions.
lit_rgb = rgb * np.array([1.10, 1.075, 0.985], dtype=np.float32)
lit_rgb += np.array([43.0, 22.0, -1.0], dtype=np.float32)

# A light diffusion pass softens tiny highlights without washing out frames.
soft = np.asarray(
    Image.fromarray(np.clip(lit_rgb, 0, 255).astype(np.uint8), "RGB").filter(
        ImageFilter.GaussianBlur(1.15)
    ),
    dtype=np.float32,
)
lit_rgb = lit_rgb * 0.88 + soft * 0.12

# Compose each building separately: a tight feathered core on the glass, plus
# an optional low-alpha halo bleeding just outside it. The source matte hides
# both outside the city illustration.
alpha_total = np.zeros((height, width), dtype=np.float32)
rgb_total = np.zeros((height, width, 3), dtype=np.float32)

for name, building in building_masks.items():
    core = np.asarray(
        Image.fromarray(building, "L").filter(ImageFilter.GaussianBlur(1.15)),
        dtype=np.float32,
    ) / 255.0
    alpha = core * 0.97

    bloom = TUNING.get(name, {}).get("bloom")
    if bloom:
        halo_r, halo_k = bloom
        halo = np.asarray(
            Image.fromarray(building, "L").filter(ImageFilter.GaussianBlur(halo_r)),
            dtype=np.float32,
        ) / 255.0
        alpha = alpha + halo * halo_k * (1 - alpha)

    # Emission strength evens the six buildings' brightness. It scales the
    # core light (the light inside the panes) but the bloom keeps its own
    # gentle spill so the halo still reads as glow, not as a fixed brightness.
    emit = float(TUNING.get(name, {}).get("strength", 1.0))
    alpha = alpha * (0.30 + 0.70 * emit)

    # Work, coffee and film carry punched windows / a mullioned curtain wall
    # whose panes vary in brightness in the artwork. A flat mask tops up every
    # pane to the same level, reading as "light installed in the glass" and
    # wiping out floor slabs and mullions. Modulating the core light by each
    # pixel's own luminance keeps the glass's natural light-and-shadow: brighter
    # glass transmits more, darker mullions/slabs less, so the glow comes from
    # within each pane instead of filling the facade uniformly.
    if name in ("work_left", "work_right", "coffee", "film"):
        if name == "film":
            # Film is the darkest glass in the artwork and a continuous curtain
            # wall. A steeper curve is needed so its mullions and floor slabs
            # stay dark while only the true glazing lights — otherwise the whole
            # facade lifts into one flat glowing panel and the building's
            # internal structure disappears.
            transmit = np.clip((luminance - 70.0) / 60.0, 0.10, 1.0)
            alpha = alpha * (0.25 + 0.75 * transmit)
        elif name == "work_left":
            # Work's left face is lit as one quad. Its wall and mullions sit at
            # a near-uniform ~145 luminance while the bright curtains behind the
            # glazing reach 220+. Thresholding just above the wall keeps the
            # light on the actual panes and lets the frames stay dark, so the
            # whole-face mask still reads as punched, lit windows rather than a
            # glowing slab — with no risk of the pane grid drifting off the
            # real openings.
            transmit = np.clip((luminance - 140.0) / 30.0, 0.0, 1.0)
            alpha = alpha * transmit
        else:
            transmit = np.clip((luminance - 92.0) / 120.0, 0.22, 1.0)
            alpha = alpha * (0.88 + 0.12 * transmit)

    alpha = np.clip(alpha * matte, 0.0, 1.0)
    tint = np.array(TUNING.get(name, {}).get("warm", (0, 0, 0)), dtype=np.float32)
    lift = np.array(TUNING.get(name, {}).get("lift", (0, 0, 0)), dtype=np.float32)
    this_rgb = np.clip(lit_rgb + lift + tint, 0, 255)

    new_alpha = alpha + alpha_total * (1 - alpha)
    safe = np.maximum(new_alpha, 1e-6)
    rgb_total = (
        this_rgb * alpha[:, :, None]
        + rgb_total * alpha_total[:, :, None] * (1 - alpha[:, :, None])
    ) / safe[:, :, None]
    alpha_total = new_alpha

# Soft brightness knee — applied to LUMINANCE, not per channel. The artwork's
# brightest facades (coffee's road-facing wall, work's sunlit face) start
# near-white and the warm emission pushes their peaks to glare. Compressing raw
# R/G/B independently threw the colour toward green (blue fell fastest). Scaling
# every channel by one luminance-derived factor tames the brightness while
# leaving the hue untouched, so all six buildings share one warm colour.
KNEE = 190.0
CEIL = 214.0
span = CEIL - KNEE
_light_lum = rgb_total[:, :, 0] * 0.299 + rgb_total[:, :, 1] * 0.587 + rgb_total[:, :, 2] * 0.114
_scale = np.ones_like(_light_lum)
_over = _light_lum > KNEE
_scale[_over] = (
    KNEE + span * (1.0 - np.exp(-(_light_lum[_over] - KNEE) / span))
) / np.maximum(_light_lum[_over], 1e-6)
rgb_total = rgb_total * _scale[:, :, None]

lit = np.dstack(
    (
        np.clip(rgb_total, 0, 255).astype(np.uint8),
        np.clip(alpha_total * 255.0, 0, 255).astype(np.uint8),
    )
)

lights = Image.fromarray(lit, "RGBA")
lights.save(OUTPUT, "WEBP", lossless=True, method=6, exact=True)
lights.resize((1600, 900), Image.Resampling.LANCZOS).save(
    OUTPUT_SMALL, "WEBP", lossless=True, method=6, exact=True
)

print(f"wrote {OUTPUT.name}: {OUTPUT.stat().st_size:,} bytes")
print(f"wrote {OUTPUT_SMALL.name}: {OUTPUT_SMALL.stat().st_size:,} bytes")
print(f"visible light pixels: {int((alpha_total > 0.02).sum()):,}")
