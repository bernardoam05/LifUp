"""Small ink-and-cel drawing kit for Echo art: hand-placed outlines in, SVG out. Canvas 512 x 512, light from the upper left.

Outlines are strings of "x,y" points joined by a smooth curve; a "!" after a point makes it a sharp corner.
"""
import colorsys
import math

INK = "#120E1C"


def rgb(h):
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


def hexa(c):
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02x}" for v in c)


def mix(a, b, t):
    return hexa([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])


def pair(s, axis=256):
    """An outline and its mirror image."""
    return s, flip(s, axis)


def burst(x, y, r, r2, n, rot=0.0, twist=0.0):
    """A star or a ring of spikes: n sharp points at r, valleys at r2; twist bends the points round."""
    out = []
    for i in range(n):
        a = math.radians(rot - 90 + 360 / n * i)
        b = a + math.pi / n
        out.append(f"{x + r * math.cos(a + twist):.1f},{y + r * math.sin(a + twist):.1f}!")
        out.append(f"{x + r2 * math.cos(b):.1f},{y + r2 * math.sin(b):.1f}!")
    return " ".join(out)


def dark(c, t=0.45):
    h, s, v = colorsys.rgb_to_hsv(*rgb(mix(c, "#1B1140", t)))
    return hexa(colorsys.hsv_to_rgb(h, min(1, s * 1.12), v))


def light(c, t=0.4):
    return mix(c, "#FFF6DC", t)


def points(s):
    out = []
    for tok in s.split():
        corner = tok.endswith("!")
        x, y = tok.rstrip("!").split(",")
        out.append((float(x), float(y), corner))
    return out


def flip(s, axis=256):
    """The mirror image of an outline around a vertical axis."""
    return " ".join(f"{2 * axis - x:g},{y:g}{'!' if c else ''}" for x, y, c in points(s))


def curve(s, closed=True, k=0.17):
    p = points(s) if isinstance(s, str) else s
    n = len(p)

    def tan(i):
        if p[i][2]:
            return 0, 0
        if not closed and i in (0, n - 1):
            return 0, 0
        a, b = p[(i - 1) % n], p[(i + 1) % n]
        return (b[0] - a[0]) * k, (b[1] - a[1]) * k
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        j = (i + 1) % n
        (ax, ay), (bx, by) = tan(i), tan(j)
        d += f"C{p[i][0] + ax:.1f} {p[i][1] + ay:.1f} {p[j][0] - bx:.1f} {p[j][1] - by:.1f} {p[j][0]:.1f} {p[j][1]:.1f}"
    return d + ("Z" if closed else "")


def spine(s, steps=14):
    """Evenly sampled points along an open curve."""
    p = [(x, y) for x, y, _ in points(s)]
    out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for q in range(steps):
            t = q / steps
            out.append(tuple(0.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t
                                    + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t ** 3) for m in (0, 1)))
    return out + [p[-1]]


def ribbon(s, widths, lo=-1.0, hi=1.0):
    """A band of varying width along a curve; lo/hi pick a slice across it (0..1 is one side)."""
    c = spine(s)
    n = len(c)
    a, b = [], []
    for i, (x, y) in enumerate(c):
        x0, y0 = c[max(i - 1, 0)]
        x1, y1 = c[min(i + 1, n - 1)]
        l = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / l, (x1 - x0) / l
        f = i / (n - 1) * (len(widths) - 1)
        j = min(int(f), len(widths) - 2)
        w = (widths[j] + (widths[j + 1] - widths[j]) * (f - j)) / 2
        a.append((x + nx * w * hi, y + ny * w * hi, False))
        b.append((x + nx * w * lo, y + ny * w * lo, False))
    pts = a + b[::-1]
    for i in (0, n - 1, n, 2 * n - 1):
        pts[i] = (*pts[i][:2], True)
    return pts


def oval(x, y, rx, ry=None):
    ry = ry or rx
    return f"M{x - rx} {y}A{rx} {ry} 0 1 1 {x + rx} {y}A{rx} {ry} 0 1 1 {x - rx} {y}Z"


class Figure:
    def __init__(self, halo=None):
        self.n = 0
        self.defs, self.back, self.body, self.tf = [], [], [], ""
        self.halo = halo

    def uid(self):
        self.n += 1
        return f"@{self.n}"

    def turn(self, deg=0, x=256, y=256, dx=0, dy=0):
        """Everything drawn from here on is tilted and moved; turn() goes back."""
        self.tf = f'transform="translate({dx} {dy}) rotate({deg} {x} {y})"' if deg or dx or dy else ""

    @staticmethod
    def d(s, closed=True):
        return s if isinstance(s, str) and s.startswith("M") else curve(s, closed)

    def put(self, svg):
        self.body.append(f"<g {self.tf}>{svg}</g>")

    def shape(self, s, col, shade=(9, 11), rim=(5, 6), line=5, deep=0.5, glow=False, ink=INK, inner=""):
        """One inked, cel-shaded form. `inner` is SVG drawn on its surface, under the shading."""
        d, i = self.d(s), self.uid()
        self.back.append(f'<path d="{d}" {self.tf}/>')
        self.defs.append(
            f'<clipPath id="{i}c"><path d="{d}"/></clipPath>'
            f'<linearGradient id="{i}g" x1="0.2" y1="0" x2="0.7" y2="1"><stop offset="0" stop-color="{light(col, .16)}"/>'
            f'<stop offset="0.55" stop-color="{col}"/><stop offset="1" stop-color="{dark(col, .2)}"/></linearGradient>'
            f'<mask id="{i}s" maskUnits="userSpaceOnUse" x="-100" y="-100" width="712" height="712"><rect x="-100" y="-100" width="712" height="712" fill="#fff"/>'
            f'<path d="{d}" fill="#000" transform="translate({-shade[0]} {-shade[1]})"/></mask>'
            f'<mask id="{i}r" maskUnits="userSpaceOnUse" x="-100" y="-100" width="712" height="712"><rect x="-100" y="-100" width="712" height="712" fill="#fff"/>'
            f'<path d="{d}" fill="#000" transform="translate({rim[0]} {rim[1]})"/></mask>')
        s1 = f'<path d="{d}" fill="{dark(col, deep)}" mask="url(#{i}s)" opacity=".85"/>' if shade != (0, 0) else ""
        s2 = f'<path d="{d}" fill="{light(col, .5)}" mask="url(#{i}r)" opacity=".8"/>' if rim != (0, 0) else ""
        self.put(f'<g clip-path="url(#{i}c)"><path d="{d}" fill="url(#{i}g)"/>{inner}{s1}{s2}</g>'
                 f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{line}" stroke-linejoin="round"/>')

    def flat(self, s, col, op=1.0):
        self.put(f'<path d="{self.d(s)}" fill="{col}" opacity="{op}"/>')

    def ink(self, s, w=5, col=INK, op=1.0):
        self.put(self.stroke(s, w, col, op))

    @classmethod
    def stroke(cls, s, w=5, col=INK, op=1.0):
        return f'<path d="{cls.d(s, False)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

    @classmethod
    def fill(cls, s, col, op=1.0):
        return f'<path d="{cls.d(s)}" fill="{col}" opacity="{op}"/>'

    def glow(self, x, y, r, col, op=0.8):
        i = self.uid()
        self.defs.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
        self.put(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')

    def eye(self, x, y, rx, ry, iris, pupil="round", look=(0, 0), white="#FBF7FF", lid=None, lid_col=None):
        """A painted eye. `lid`: heights (left end, right end) of a lid edge, from -1 (open) to 1 (shut)."""
        i = self.uid()
        self.defs.append(f'<clipPath id="{i}"><path d="{oval(x, y, rx, ry)}"/></clipPath>')
        ix, iy, r = x + look[0], y + look[1], min(rx, ry) * 0.86
        pr = {"round": (r * .55, r * .6), "slit": (r * .24, r * .85), "dot": (r * .3, r * .3)}[pupil]
        g = (f'<path d="{oval(x, y, rx, ry)}" fill="{white}"/><path d="{oval(ix, iy, r, r * 1.12)}" fill="{dark(iris, .35)}"/>'
             f'<path d="{oval(ix, iy + r * .22, r * .84, r * .86)}" fill="{iris}"/><path d="{oval(ix, iy + r * .55, r * .5, r * .36)}" fill="{light(iris, .55)}"/>'
             f'<path d="{oval(ix, iy, *pr)}" fill="{INK}"/><path d="{oval(ix - r * .36, iy - r * .42, r * .27)}" fill="#fff"/>')
        edge = ""
        if lid:
            a, b = y + lid[0] * ry, y + lid[1] * ry
            g += f'<path d="M{x - rx - 4} {y - ry - 9}H{x + rx + 4}V{b}L{x - rx - 4} {a}Z" fill="{lid_col}"/>'
            edge = f'<g clip-path="url(#{i})"><path d="M{x - rx - 4} {a}L{x + rx + 4} {b}" stroke="{INK}" stroke-width="7"/></g>'
        self.put(f'<g clip-path="url(#{i})">{g}</g>{edge}<path d="{oval(x, y, rx, ry)}" fill="none" stroke="{INK}" stroke-width="5.5"/>')

    def svg(self, uid, edge=15):
        back = f'<g fill="{INK}" stroke="{INK}" stroke-width="{edge}" stroke-linejoin="round">{"".join(self.back)}</g>'
        s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 632 632" width="512" height="512"><defs>{"".join(self.defs)}</defs>{back}{"".join(self.body)}</svg>'
        return s.replace("@", uid + "_")
