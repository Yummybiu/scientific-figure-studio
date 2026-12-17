"""Draw three independent SVG examples. Python 3.10+, standard library only."""

import argparse
from math import cos, exp, pi, sin, sqrt
from pathlib import Path
from xml.sax.saxutils import escape

INK = "#132e40"
GOLD = "#dd592e"
PAPER = "#fcfbf7"
SERIF = "Georgia,Times New Roman,serif"
SANS = "Arial,Helvetica,sans-serif"


def attr(kw):
    return " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())


class Sheet:
    def __init__(self, w, h, title, bg=PAPER, *, screen=False):
        size = (
            f'width="{w}" height="{h}"'
            if screen
            else f'width="180mm" height="{h * 180 / w:g}mm"'
        )
        self.acc = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {size}>',
            f"<title>{escape(title)}</title>",
            f'<rect width="{w}" height="{h}" fill="{bg}"/>',
        ]

    def elem(self, tag, **attrs):
        self.acc.append(f"<{tag} {attr(attrs)}/>")

    def label(self, x, y, text, size=23, color=INK, font=SANS, **kw):
        self.acc.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" {attr(kw)}>{escape(str(text))}</text>'
        )

    def line(self, d, color=INK, width=1.5, **kw):
        self.elem("path", d=d, stroke=color, stroke_width=width, **kw)

    def end(self):
        return "\n".join(self.acc + ["</svg>", ""])


def field(x, y):
    # A deliberately asymmetric analytic landscape for the jacket illustration.
    ridge = exp(
        -(((x - 0.58 + 0.14 * (y - 0.5)) / 0.136) ** 2) - ((y - 0.52) / 0.27) ** 2
    )
    shoulder = exp(-(((x - 0.28) / 0.118) ** 2) - ((y - 0.67) / 0.32) ** 2)
    fold = exp(-(((x - 0.84) / 0.118) ** 2) - ((y - 0.26) / 0.27) ** 2)
    return (ridge * 186 + shoulder * 93 + fold * 62 + 12 * sin(9 * x + 7 * y)) * sin(
        pi * x
    ) ** 0.35


def project(x, y):
    return (760 + x * 545 - 142 * (y - 0.5), 172 + 201 * y - 53 * x - field(x, y))


def coord(x, y):
    a, b = project(x, y)
    return f"{a:.1f} {b:.1f}"


def jacket():
    s = Sheet(1440, 424, "Scientific Figure Studio", "#101e32", screen=True)
    light = "#fcf5e4"
    s.acc.append("""<defs>
<linearGradient id="ridge"><stop stop-color="#375877"/><stop offset=".43" stop-color="#9debd6"/><stop offset=".74" stop-color="#63c9d2"/><stop offset="1" stop-color="#44588a"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#152d46"/><stop offset=".44" stop-color="#124453"/><stop offset="1" stop-color="#172540"/></linearGradient>
<pattern id="pins" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#627d91"/></pattern>
</defs>""")
    s.elem("rect", x=663, y=22, width=739, height=384, fill="url(#pins)", opacity=".53")
    # Occlude successive sections, then recover the cross-grid only on the visible strips.
    prev = []
    steps = 45
    for i in range(steps + 1):
        y = i / steps
        pts = [coord(j / 90, y) for j in range(91)]
        d = "M" + "L".join(pts)
        if i:
            s.line(
                d + "L" + "L".join(reversed(prev)) + "Z", "none", 0, fill="url(#shade)"
            )
            for k in range(0, 91, 3):
                s.line("M" + prev[k] + "L" + pts[k], "#7acdca", 0.86, opacity=".56")
        s.line(d, "url(#ridge)", 1.45, fill="none")
        prev = pts
    y = 0.6
    s.line(
        "M" + "L".join(coord(j / 100, y) for j in range(101)),
        "#ff9663",
        3.6,
        fill="none",
    )
    x0, y0 = project(0.57, y)
    s.line(
        f"M{x0:.1f} {y0:.1f}V367",
        "#f1ae82",
        1.45,
        stroke_dasharray="5 6",
        opacity=".88",
    )
    s.elem(
        "circle",
        cx=round(x0, 1),
        cy=round(y0, 1),
        r=12,
        fill="#ff9569",
        stroke="#111e32",
        stroke_width=4,
    )
    s.elem("circle", cx=round(x0, 1), cy=round(y0, 1), r=4.9, fill=light)
    s.elem("circle", cx=round(x0, 1), cy=367, r=4, fill="#ff9569")
    for x, y in [(679, 42), (1392, 42), (1392, 382), (679, 382)]:
        s.line(f"M{x - 10} {y}h20M{x} {y - 10}v20", "#89aaa9", 1.75)
    s.elem("circle", cx=87, cy=73, r=15, fill="none", stroke="#ff9d75", stroke_width=3)
    s.line("M63 73H111M87 49V97", "#ff9d75", 2)
    s.label(
        127,
        80,
        "CODEX   /   RESEARCH TOOLS",
        19,
        "#a7d6cf",
        letter_spacing=3.8,
        font_weight=600,
    )
    s.label(64, 204, "Scientific", 112, light, SERIF, letter_spacing=-4)
    s.label(
        64,
        312,
        "Figure Studio",
        103,
        light,
        SERIF,
        letter_spacing=-4,
        font_style="italic",
    )
    s.line("M72 363H145", "#ff9d75", 3)
    s.label(
        174, 370, "DATA    /    DRAWING    /    PRINT", 18, "#a7d6cf", letter_spacing=3
    )
    return s.end()


def seeds(turn, n=521):
    """Equal area per point. Angle in turns. First point slightly above the center."""
    for i in range(n):
        r = 154 * sqrt((i + 0.5) / n)
        theta = 2 * pi * turn * i - pi / 2
        yield (r * cos(theta), r * sin(theta))


def spirals():
    s = Sheet(1200, 504, "A fixed radial rule with three different divergence angles")
    colors = ["#376c97", "#0b786b", "#bd4b31"]
    cases = [
        (5 / 13, "5/13 turn", "13 rays"),
        ((3 - sqrt(5)) / 2, "Golden angle", "Irrational turn"),
        (8 / 21, "8/21 turn", "21 rays"),
    ]
    for col, (t, label, desc) in enumerate(cases):
        x = 207 + 393 * col
        y = 232
        color = colors[col]
        s.acc.append(f'<g id="turn-{col}" transform="translate({x} {y})">')
        for radius in (70, 119, 161):
            s.elem(
                "circle",
                cx=0,
                cy=0,
                r=radius,
                fill="none",
                stroke="#ced9d4",
                stroke_width=1.25,
                stroke_dasharray="4 5",
            )
        for i in range(48):
            a = i * pi / 24
            r = 172 if i % 6 == 0 else 167
            s.line(
                f"M{164 * cos(a):.2f} {164 * sin(a):.2f}L{r * cos(a):.2f} {r * sin(a):.2f}",
                INK if i % 6 == 0 else "#9eadae",
                1.25,
            )
        for i, (px, py) in enumerate(seeds(t)):
            s.elem(
                "circle",
                cx=f"{px:.2f}",
                cy=f"{py:.2f}",
                r=5.02,
                fill=color,
                stroke=PAPER,
                stroke_width=0.83,
            )
        s.acc.append("</g>")
        s.label(x, 41, label, 31, INK, SERIF, text_anchor="middle")
        s.label(x, 446, f"{t * 360:.3f}°", 32, color, SERIF, text_anchor="middle")
        s.label(x, 482, desc, 21, INK, text_anchor="middle")
    return s.end()


def tile(s, x, y, w, value, hot):
    s.elem(
        "rect",
        x=x,
        y=y,
        width=w,
        height=w,
        rx=5,
        fill=("#fbe1c9" if hot else "#e5ebec"),
        stroke=("#c84c27" if hot else "#bacbcd"),
        stroke_width=1.6,
    )
    s.label(
        x + w / 2,
        y + w / 2 + 9,
        value,
        27,
        "#a33817" if hot else "#3a5366",
        text_anchor="middle",
        font_weight=600 if hot else 400,
    )


def merge():
    s = Sheet(1200, 420, "Four spatial neighbors merge into output token 1")
    ids = [4 * row + col for row in (0, 1) for col in (2, 3)]
    # Faint leaders attach the exploded view to the two corners of its source.
    s.line(
        "M347 39L595 56M347 177L595 282",
        "#7f8c94",
        1.75,
        stroke_dasharray="7 6",
        fill="none",
    )
    s.line("M348 40L590 58V278L348 176Z", "none", 0, fill="#f9e9dc", opacity=".6")
    for i in range(16):
        x, y = i % 4, i // 4
        tile(s, 50 + x * 72 + 8 * (x // 2), 37 + y * 72 + 8 * (y // 2), 66, i, i in ids)
    s.elem(
        "rect",
        x=195,
        y=30,
        width=152,
        height=152,
        rx=9,
        stroke=GOLD,
        stroke_width=3,
        fill="none",
    )
    s.label(195, 384, "4 × 4 patches", 30, INK, SERIF, text_anchor="middle")
    for i, v in enumerate(ids):
        x = 595 + 90 * (i % 2 - i // 2)
        y = 104 + 53 * (i % 2 + i // 2)
        s.acc.append(f'<g id="patch-{v}" transform="translate({x} {y})">')
        s.line("M-80 0L0 46L80 0V17L0 63L-80 17Z", "#a14626", 1.7, fill="#c26438")
        s.line("M-80 0L0 -46L80 0L0 46Z", "#a14626", 1.7, fill="#ffd4aa")
        s.line("M0 46V63", "#a14626", 1.5)
        s.label(0, 10, v, 31, "#702e1e", font_weight=600, text_anchor="middle")
        s.acc.append("</g>")
    s.label(595, 384, "One 2 × 2 group", 30, INK, SERIF, text_anchor="middle")
    s.line(
        "M785 163H856Q880 163 880 139V63Q880 40 903 40H1094Q1106 40 1106 53V70",
        INK,
        3,
        fill="none",
        stroke_linecap="round",
    )
    s.line("M1097 62L1106 73L1115 62", INK, 3, fill="none", stroke_linecap="round")
    for i in range(4):
        x, y = i % 2, i // 2
        tile(s, 936 + x * 116, 85 + y * 116, 105, i, i == 1)
    s.label(1044, 384, "2 × 2 tokens", 30, INK, SERIF, text_anchor="middle")
    return s.end()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("build/plates"))
    out = ap.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    for label, fn in [("studio", jacket), ("divergence", spirals), ("patches", merge)]:
        dest = out / f"{label}.svg"
        dest.write_text(fn(), encoding="utf-8", newline="\n")
        print(dest)
