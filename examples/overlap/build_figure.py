"""Build the two-mask reading exercise from one registered, synthetic grid."""

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
INK, PAPER = "#142941", "#faf9f6"
BLUE, ORANGE = "#3253c9", "#bb441c"


def read_grid(path):
    rows = path.read_text(encoding="utf-8").splitlines()
    if len(rows) != 8 or any(len(row) != 10 or set(row) - set(".oabx") for row in rows):
        raise ValueError("Expected eight rows of ten cells from the alphabet .oabx")
    foreground = {
        (r, c): ch
        for r, row in enumerate(rows)
        for c, ch in enumerate(row)
        if ch != "."
    }
    a = {p for p, v in foreground.items() if v in "ax"}
    b = {p for p, v in foreground.items() if v in "bx"}
    return set(foreground), a, b


def build(path, out):
    ref, a, b = read_grid(path)
    svg = ET.Element(
        "svg",
        xmlns="http://www.w3.org/2000/svg",
        width="168mm",
        height="64mm",
        viewBox="0 0 1008 384",
    )
    ET.SubElement(svg, "title").text = "Where the two predictions miss the reference"
    ET.SubElement(
        svg, "desc"
    ).text = f"Synthetic grid with {len(ref)} reference pixels. A misses {len(a)}, B misses {len(b)}, and they share {len(a & b)} misses."
    ET.SubElement(svg, "rect", width="1008", height="384", rx="14", fill=PAPER)

    def label(group, x, y, value, size=23, weight="normal", fill=INK, anchor="start"):
        node = ET.SubElement(
            group,
            "text",
            x=str(x),
            y=str(y),
            fill=fill,
            attrib={
                "font-family": "Arial, Helvetica, sans-serif",
                "font-size": str(size),
                "font-weight": weight,
                "text-anchor": anchor,
            },
        )
        node.text = value

    def cell(group, x, y, kind):
        fill = {
            "empty": "#ebece9",
            "covered": "#c4ced6",
            "a": BLUE,
            "b": ORANGE,
            "x": INK,
        }[kind]
        tile = ET.SubElement(group, "g", transform=f"translate({x} {y})")
        ET.SubElement(tile, "rect", width="24", height="24", rx="2", fill=fill)
        marks = {"a": "M5 12H19", "b": "M12 5V19", "x": "M6 6L18 18M18 6L6 18"}
        if kind in marks:
            ET.SubElement(
                tile,
                "path",
                d=marks[kind],
                stroke="white",
                attrib={"stroke-width": "3", "stroke-linecap": "round"},
            )

    panels = [("A", a, set()), ("B", set(), b), ("Overlay", a, b)]
    for index, (name, show_a, show_b) in enumerate(panels):
        panel = ET.SubElement(
            svg, "g", id=name, transform=f"translate({45 + 330 * index} 0)"
        )
        label(panel, 0, 49, name, 30, "bold")
        summary = (
            f"{len(show_a | show_b)} missed" if index < 2 else f"{len(a & b)} shared"
        )
        label(panel, 258, 48, summary, 23, "bold", INK, "end")
        for r in range(8):
            for c in range(10):
                point = (r, c)
                active = ("a" if point in show_a else "") + (
                    "b" if point in show_b else ""
                )
                kind = (
                    "x"
                    if active == "ab"
                    else (active or ("covered" if point in ref else "empty"))
                )
                cell(panel, 26 * c, 78 + 26 * r, kind)

    legend = ET.SubElement(svg, "g", id="legend")
    for x, kind, text in [
        (45, "a", f"A only · {len(a - b)}"),
        (302, "b", f"B only · {len(b - a)}"),
        (555, "x", f"Both · {len(a & b)}"),
    ]:
        cell(legend, x, 325, kind)
        label(legend, x + 36, 345, text)
    label(legend, 963, 345, f"{len(ref)} target pixels", 22, "normal", "#425568", "end")
    ET.indent(svg)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ET.tostring(svg, encoding="utf-8", xml_declaration=True))
    print(
        f"Reference {len(ref)}, A {len(a)}, B {len(b)}, shared {len(a & b)}, union {len(a | b)}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", type=Path, default=HERE / "cells.txt")
    parser.add_argument(
        "--out",
        type=Path,
        default=HERE.parents[1] / "build" / "overlap" / "overlap.svg",
    )
    options = parser.parse_args()
    build(options.grid, options.out)
