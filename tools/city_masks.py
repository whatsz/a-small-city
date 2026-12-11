"""Shared per-building glass masks for the city hover-light texture.

Import `SHAPES` and `build_masks` from here so the rebuild script and any
measurement/QA script operate on exactly the same apertures.
"""

import cv2
import numpy as np


def pane(x0, y0, x1, y1, rise=0):
    """A source-pixel window aperture with an optional perspective rise."""
    return [(x0, y0), (x1, y0 - rise), (x1, y1 - rise), (x0, y1)]


# Work's left (shaded) face. The artwork's windows here are irregular and the
# glass is close in brightness to the wall, so hand-traced pane grids drift off
# the real openings and read as stickers on the wall. We light the whole face as
# one quad instead and let the rebuild script's luminance modulation bring out
# the bright panes while the mullions and wall stay dark.
WORK_LEFT_FACE = [(1861, 552), (2004, 552), (2004, 1036), (1861, 1036)]

# Work's right (sunlit) face: three groups per row; the sills fall towards the right.
right_tops = [556, 621, 686, 751, 816, 881, 946, 1011]
work_right_panes = []
for row, top in enumerate(right_tops):
    columns = [
        (2028 + 1.2 * row, 36, top + 4, 44),
        (2096 + 0.3 * row, 18, top, 44),
        (2130 + 0.2 * row, 38, top + 8, 44),
    ]
    for x, pane_width, y, h in columns:
        work_right_panes.append(pane(x, y, x + pane_width, y + h, -8))

SHAPES = {
    "work_left": [WORK_LEFT_FACE],
    "work_right": work_right_panes,
    "writing": [
        [(1412, 994), (1580, 958), (1580, 1010), (1412, 1042)],
        [(1398, 1088), (1513, 1060), (1513, 1110), (1398, 1136)],
    ],
    "film": [
        [(1532, 1107), (1702, 1144), (1702, 1344), (1532, 1247)],
        [(1702, 1144), (1864, 1110), (1864, 1298), (1702, 1344)],
    ],
    "coffee": [
        pane(2691, 1197, 2726, 1239, 0),
        pane(2922, 1198, 2941, 1233, 0),
        pane(2788, 1229, 2810, 1266, 0),
        pane(2851, 1228, 2872, 1264, 0),
        pane(2950, 1241, 2989, 1292, 0),
        pane(2687, 1266, 2731, 1313, 0),
        pane(2773, 1296, 2780, 1328, 0),
        pane(2797, 1299, 2805, 1336, 0),
        pane(2847, 1296, 2871, 1338, 0),
        pane(2888, 1283, 2904, 1325, 0),
        pane(2924, 1266, 2939, 1294, 0),
        pane(3023, 1294, 3037, 1351, 0),
        pane(2689, 1333, 2717, 1377, 0),
        pane(2726, 1347, 2758, 1407, 0),
        pane(2973, 1310, 2989, 1372, 0),
        pane(2761, 1363, 2808, 1418, 0),
        pane(2827, 1366, 2872, 1418, 0),
        pane(2888, 1353, 2963, 1448, 0),
    ],
    "people": [
        [(2077, 1344), (2134, 1370), (2134, 1411), (2077, 1385)],
        [(2152, 1379), (2234, 1424), (2234, 1464), (2152, 1418)],
        [(2254, 1413), (2320, 1431), (2320, 1463), (2254, 1441)],
        [(2078, 1418), (2234, 1509), (2234, 1565), (2078, 1474)],
    ],
    "life": [
        [(1851, 1565), (1890, 1577), (1890, 1619), (1851, 1606)],
        [(1899, 1585), (1953, 1605), (1953, 1652), (1899, 1623)],
        [(1967, 1615), (1998, 1622), (1996, 1658), (1965, 1650)],
        [(2065, 1637), (2119, 1614), (2119, 1668), (2065, 1688)],
        [(2121, 1613), (2171, 1593), (2171, 1644), (2121, 1667)],
        [(2119, 1703), (2172, 1680), (2172, 1746), (2119, 1768)],
    ],
}

# The foreground tree stands in front of the cinema's lower-left glass.
FILM_TREE = [
    (1570, 1225), (1590, 1205), (1625, 1200), (1660, 1225),
    (1675, 1260), (1665, 1305), (1635, 1335), (1595, 1345),
    (1565, 1315), (1555, 1270),
]


def build_masks(height, width):
    """Return {name: uint8 mask} matching the rebuild script exactly."""
    masks = {}
    for name, polygons in SHAPES.items():
        building = np.zeros((height, width), dtype=np.uint8)
        for polygon in polygons:
            points = np.array(polygon, dtype=np.int32)
            cv2.fillPoly(building, [points], 255)
        if name == "film":
            cv2.fillPoly(building, [np.array(FILM_TREE, dtype=np.int32)], 0)
        masks[name] = building
    return masks
