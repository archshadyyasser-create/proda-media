"""Flat isometric drawings of three Ramadan kiosk formats (illustrative, not a built project).
Writes img/k_cart.svg, img/k_kiosk.svg, img/k_corner.svg. No transparency anywhere (PDF rule)."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
K = 60  # px per metre

def P(x, y, z):
    return ((x - y) * C * K, (x + y) * S * K - z * K)

def poly(pts, fill, stroke=None, sw=0):
    d = ' '.join(f'{a:.1f},{b:.1f}' for a, b in (P(*p) for p in pts))
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return f'<polygon points="{d}" fill="{fill}"{s}/>'

# palette: cream, wood, gold, dark (flat, opaque)
CR = ('#F6F3ED', '#E4DCCB', '#CBC1AD')   # top, left (lit), right (shade)
WD = ('#B08A5E', '#946F48', '#7A5A3A')
GD = ('#E3C98F', '#C8A96F', '#A3864F')
DK = ('#3a3530', '#2c2824', '#221f1c')
LN = '#0c0b0a'

def box(x, y, z, w, d, h, col, out):
    """axis box from (x,y,z) size w (x) d (y) h (z); visible faces for viewer at +x,+y."""
    t, l, r = col
    X, Y, Z = x + w, y + d, z + h
    out.append((x + y + z, [
        poly([(x, Y, z), (X, Y, z), (X, Y, Z), (x, Y, Z)], l),          # front-left face (y=Y)
        poly([(X, y, z), (X, Y, z), (X, Y, Z), (X, y, Z)], r),          # front-right face (x=X)
        poly([(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], t),          # top
    ]))

def arch_pts(u0, u1, v0, spring, n=14):
    """pointed arch outline in a face plane: base u0..u1 at v0, springs at height spring."""
    w = u1 - u0; r = w * 0.8
    pts = [(u0, v0), (u0, spring)]
    cxL, cxR = u0 + r, u1 - r
    apex_h = math.sqrt(r * r - (w / 2 - (u0 + r - (u0 + w / 2))) ** 2) if False else math.sqrt(r * r - (r - w / 2) ** 2)
    for i in range(n + 1):  # left arc from u0 to apex (centre at cxL)
        a = math.pi - (math.pi - math.acos((w / 2 - r) / r)) * i / n if False else None
    # simpler: sample along u
    m = u0 + w / 2
    for i in range(1, n + 1):
        u = u0 + (m - u0) * i / n
        pts.append((u, spring + math.sqrt(max(r * r - (u - cxL) ** 2, 0))))
    for i in range(n - 1, 0, -1):
        u = u1 - (u1 - m) * i / n
        pts.append((u, spring + math.sqrt(max(r * r - (u - cxR) ** 2, 0))))
    pts += [(u1, spring), (u1, v0)]
    return pts

def face_y(pts, y):  # plane y=const, u along x
    return [(u, y, v) for u, v in pts]

def face_x(pts, x):  # plane x=const, u along y
    return [(x, u, v) for u, v in pts]

def lantern(x, y, ztop, out, s=1.0):
    """hanging lantern: rod + gold body + cap"""
    h = 0.32 * s; w = 0.14 * s
    zb = ztop - 0.25 * s - h
    rod = P(x + w / 2, y + w / 2, ztop); rb = P(x + w / 2, y + w / 2, zb + h)
    out.append((x + y + zb + 10, [f'<line x1="{rod[0]:.1f}" y1="{rod[1]:.1f}" x2="{rb[0]:.1f}" y2="{rb[1]:.1f}" stroke="{GD[2]}" stroke-width="1.4"/>']))
    box(x, y, zb, w, w, h, GD, out)
    box(x - 0.02 * s, y - 0.02 * s, zb + h, w + 0.04 * s, w + 0.04 * s, 0.05 * s, DK, out)
    box(x + 0.03 * s, y + 0.03 * s, zb - 0.06 * s, w - 0.06 * s, w - 0.06 * s, 0.06 * s, DK, out)

def crescent(cx, cy, z, R, out, key):
    """crescent standing in the plane y=cy, opening to the right."""
    d, r = 0.42 * R, 0.86 * R
    a0 = math.acos((R * R + d * d - r * r) / (2 * R * d))
    b0 = math.acos((R * R - r * r - d * d) / (2 * r * d))
    n = 40; pts = []
    for i in range(n + 1):
        a = a0 + (2 * math.pi - 2 * a0) * i / n
        pts.append((cx + R * math.cos(a), cy, z + R * math.sin(a)))
    for i in range(n + 1):
        b = (2 * math.pi - b0) - (2 * math.pi - 2 * b0) * i / n
        pts.append((cx + d + r * math.cos(b), cy, z + r * math.sin(b)))
    out.append((key, [poly(pts, GD[1], GD[2], 1)]))

def svg(items, name, pad=30):
    items.sort(key=lambda t: t[0])
    body = '\n'.join(s for _, ss in items for s in ss)
    # bounds from all numbers in polygons
    import re
    nums = [tuple(map(float, p.split(','))) for p in re.findall(r'(-?\d+\.\d),(-?\d+\.\d)', body) for p in [','.join(p)]]
    xs = [a for a, b in nums]; ys = [b for a, b in nums]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    shadow = ''
    out = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}">{shadow}{body}</svg>'
    open(os.path.join(HERE, 'img', name), 'w').write(out)

# ---------- A: Ramadan cart (1.2 x 2.4 m footprint) ----------
def cart():
    o = []
    box(-0.1, -0.1, -0.02, 1.6, 2.8, 0.02, DK, o)                 # floor mat
    box(0.1, 0.1, 0.12, 1.2, 2.4, 0.85, WD, o)                    # cabinet
    for (x, y) in [(0.2, 0.2), (1.15, 0.2), (0.2, 2.35), (1.15, 2.35)]:
        box(x, y, 0.0, 0.08, 0.08, 0.12, DK, o)                   # wheels/feet
    box(0.05, 0.05, 0.97, 1.3, 2.5, 0.06, GD, o)                  # counter top
    # front panel arches on y=2.5 face (left-facing) and x=1.3 face
    for i in range(3):
        u0 = 0.22 + i * 0.36
        o.append((0.1 + 2.5 + 0.5 + i * 0.01, [poly(face_y(arch_pts(u0, u0 + 0.26, 0.24, 0.62), 2.501), WD[2])]))
    for i in range(6):
        u0 = 0.2 + i * 0.36
        o.append((1.3 + 0.1 + 0.6 + i * 0.01 + u0, [poly(face_x(arch_pts(u0, u0 + 0.26, 0.24, 0.62), 1.301), WD[0])]))
    # display boxes (dates / perfume)
    for i in range(4):
        box(0.3, 0.3 + i * 0.5, 1.03, 0.5, 0.36, 0.14 + 0.05 * (i % 2), CR, o)
    # posts
    for (x, y) in [(0.1, 0.1), (1.24, 0.1), (0.1, 2.44), (1.24, 2.44)]:
        box(x, y, 1.03, 0.06, 0.06, 1.15, GD, o)
    # canopy: slab + Najdi stepped crown on the two visible edges
    box(0.0, 0.0, 2.18, 1.4, 2.6, 0.14, CR, o)
    for i in range(7):
        box(1.32, 0.05 + i * 0.37, 2.32, 0.08, 0.2, 0.16 + 0.08 * (i % 2 == 0), CR, o)
    for i in range(4):
        box(0.05 + i * 0.37, 2.52, 2.32, 0.2, 0.08, 0.16 + 0.08 * (i % 2 == 0), CR, o)
    crescent(0.7, 1.3, 2.95, 0.28, o, 99)
    box(0.68, 1.28, 2.32, 0.04, 0.04, 0.4, GD, o)
    for (x, y) in [(1.1, 0.6), (1.1, 1.5), (0.5, 2.3)]:
        lantern(x, y, 2.18, o, 0.9)
    svg(o, 'k_cart.svg')

# ---------- B: square kiosk 3 x 3 m ----------
def kiosk():
    o = []
    box(-0.2, -0.2, -0.02, 3.4, 3.4, 0.02, DK, o)
    # counters on the two visible sides (L) + back counters
    box(0.0, 0.0, 0.0, 0.5, 3.0, 1.0, WD, o)          # back-left run (x small)
    box(0.0, 0.0, 0.0, 3.0, 0.5, 1.0, WD, o)          # back-right run
    box(2.5, 0.5, 0.0, 0.5, 1.6, 1.0, WD, o)          # front-right run (gap = entry)
    box(0.5, 2.5, 0.0, 1.6, 0.5, 1.0, WD, o)          # front-left run
    for (x, y, w, d) in [(2.45, 0.45, 0.6, 1.7), (0.45, 2.45, 1.7, 0.6)]:
        box(x, y, 1.0, w, d, 0.05, GD, o)
    # arch panels on the counter fronts
    for i in range(4):
        u0 = 0.6 + i * 0.38
        o.append((0.5 + 3.0 + 0.6 + u0 * 0.01, [poly(face_y(arch_pts(u0, u0 + 0.26, 0.18, 0.62), 3.001), WD[2])]))
        o.append((3.0 + 0.5 + 0.6 + u0 * 0.01, [poly(face_x(arch_pts(u0 - 0.1, u0 + 0.16, 0.18, 0.62), 3.001), WD[0])]))
    # back shelving wall (cream) with niches
    box(-0.15, 0.0, 0.0, 0.15, 3.0, 2.4, CR, o)
    box(0.0, -0.15, 0.0, 3.0, 0.15, 2.4, CR, o)
    for i in range(3):
        u0 = 0.35 + i * 0.85
        o.append((0.0 + u0 * 0.01 + 1.2, [poly(face_x(arch_pts(u0, u0 + 0.6, 1.1, 1.75), 0.001), GD[2])]))
        o.append((0.0 + u0 * 0.01 + 1.21, [poly(face_y(arch_pts(u0, u0 + 0.6, 1.1, 1.75), 0.001), GD[2])]))
    # products on counters
    for i in range(3):
        box(2.6, 0.7 + i * 0.45, 1.05, 0.3, 0.3, 0.16, CR, o)
        box(0.7 + i * 0.45, 2.6, 1.05, 0.3, 0.3, 0.12 + 0.06 * (i == 1), CR, o)
    # columns
    for (x, y) in [(2.9, 2.9), (2.9, -0.1), (-0.1, 2.9)]:
        box(x, y, 0.0, 0.16, 0.16, 2.9, CR, o)
    # roof frame with arches cut in fascia (fascia drawn as cream band with gold arch line)
    box(-0.15, -0.15, 2.9, 3.3, 3.3, 0.12, CR, o)
    box(-0.1, 3.0, 2.45, 3.25, 0.1, 0.45, CR, o)
    box(3.0, -0.1, 2.45, 0.1, 3.2, 0.45, CR, o)
    for i in range(5):
        u0 = 0.1 + i * 0.6
        o.append((3.1 + 2.45 + 0.6 + 0.3 + u0 * 0.01, [poly(face_y(arch_pts(u0, u0 + 0.5, 2.45, 2.62), 3.101), GD[1])]))
        o.append((3.1 + 2.45 + 0.6 + 0.31 + u0 * 0.01, [poly(face_x(arch_pts(u0 - 0.05, u0 + 0.45, 2.45, 2.62), 3.101), GD[0])]))
    # stepped crown
    for i in range(8):
        h = 0.22 if i % 2 == 0 else 0.12
        box(3.02, -0.1 + i * 0.41, 3.02, 0.1, 0.3, h, CR, o)
        box(-0.1 + i * 0.41, 3.02, 3.02, 0.3, 0.1, h, CR, o)
    crescent(1.45, 1.5, 3.75, 0.34, o, 99)
    box(1.47, 1.48, 3.02, 0.05, 0.05, 0.42, GD, o)
    for (x, y) in [(2.6, 2.6), (1.2, 2.75), (2.75, 1.2)]:
        lantern(x, y, 2.9, o, 1.0)
    svg(o, 'k_kiosk.svg')

# ---------- C: tasting corner / majlis 3 x 4 m against a wall ----------
def corner():
    o = []
    box(-0.2, -0.2, -0.02, 3.4, 4.4, 0.02, DK, o)
    box(0.0, 0.0, 0.0, 3.2, 4.2, 0.03, ('#6f2f2a', '#5a2622', '#4a1f1c'), o)   # rug
    # L back wall
    box(-0.2, -0.2, 0.0, 0.2, 4.4, 2.8, CR, o)
    box(-0.2, -0.2, 0.0, 3.4, 0.2, 2.8, CR, o)
    for i in range(4):
        u0 = 0.25 + i * 1.0
        o.append((0.5 + u0 * 0.01, [poly(face_x(arch_pts(u0, u0 + 0.7, 0.9, 1.9), 0.001), GD[2])]))
        o.append((0.5 + u0 * 0.01 + 0.001, [poly(face_x(arch_pts(u0 + 0.12, u0 + 0.58, 1.05, 1.85), 0.002), WD[2])]))
    for i in range(3):
        u0 = 0.3 + i * 0.95
        o.append((0.6 + u0 * 0.01, [poly(face_y(arch_pts(u0, u0 + 0.7, 0.9, 1.9), 0.001), GD[2])]))
        o.append((0.6 + u0 * 0.01 + 0.001, [poly(face_y(arch_pts(u0 + 0.12, u0 + 0.58, 1.05, 1.85), 0.002), WD[1])]))
    # stepped crown on walls
    for i in range(10):
        if i % 2 == 0:
            box(-0.2, -0.2 + i * 0.44, 2.8, 0.2, 0.3, 0.2, CR, o)
    for i in range(8):
        if i % 2 == 0:
            box(-0.2 + i * 0.44, -0.2, 2.8, 0.3, 0.2, 0.2, CR, o)
    # floor seating along the wall
    box(0.05, 0.3, 0.03, 0.7, 3.6, 0.32, ('#efe6d4', '#d9ceb8', '#c2b69f'), o)
    for i in range(6):
        box(0.05, 0.4 + i * 0.58, 0.35, 0.18, 0.45, 0.4, ('#d7b98a', '#c09f70', '#a8885c'), o)   # back cushions
    # tasting counter (wood with gold top) near the open front
    box(2.0, 0.6, 0.03, 0.6, 2.2, 0.95, WD, o)
    box(1.97, 0.57, 0.98, 0.66, 2.26, 0.05, GD, o)
    for i in range(4):
        u0 = 0.75 + i * 0.5
        o.append((2.6 + 0.8 + u0 * 0.01 + 0.5, [poly(face_x(arch_pts(u0, u0 + 0.32, 0.2, 0.62), 2.601), WD[0])]))
    for i in range(3):
        box(2.12, 0.85 + i * 0.65, 1.03, 0.36, 0.36, 0.1, CR, o)    # date trays
        box(2.22, 0.95 + i * 0.65, 1.13, 0.16, 0.16, 0.07, WD, o)
    # low table + dallah
    box(1.0, 1.6, 0.03, 0.7, 1.0, 0.32, WD, o)
    box(1.25, 1.95, 0.35, 0.16, 0.16, 0.22, GD, o)
    # big lantern sculpture at the corner + hanging lanterns
    box(2.7, 3.5, 0.03, 0.4, 0.4, 0.2, DK, o)
    box(2.75, 3.55, 0.23, 0.3, 0.3, 1.1, GD, o)
    box(2.72, 3.52, 1.33, 0.36, 0.36, 0.12, DK, o)
    for (x, y) in [(0.3, 3.4), (0.3, 1.0), (1.5, 0.3)]:
        lantern(x, y, 2.75, o, 1.0)
    crescent(1.4, 0.0, 2.35, 0.22, o, 0.4)
    svg(o, 'k_corner.svg')

cart(); kiosk(); corner()
print('ok')
