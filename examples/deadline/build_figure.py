"""Draw an 88 mm deadline comparison from paired, illustrative scheduler logs."""

import argparse
import csv
from pathlib import Path
from xml.etree import ElementTree as ET

import pypdfium2 as pdfium
import reportlab
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent


def read_log(source):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = []
        keys = set()
        for r in csv.DictReader(stream):
            key = r["request"]
            arrival, deadline, a, b = (
                int(r[x]) for x in ("arrival", "deadline", "finish_A", "finish_B")
            )
            if not key or key in keys or min(deadline, a, b) < arrival:
                raise ValueError(f"Invalid or duplicate request: {key}")
            keys.add(key)
            rows.append((key, a - deadline, b - deadline))
    if not rows:
        raise ValueError("No requests in log")
    return rows


def caption(rows):
    totals = [sum(r[i] <= 0 for r in rows) for i in (1, 2)]
    later = [key for key, a, b in rows if b > a]
    lost = [key for key, a, b in rows if a <= 0 < b]
    result = (
        "**Deadline attainment in an illustrative scheduler log.** "
        "The circle (A) and diamond (B) show finish time minus deadline in milliseconds. "
        "Zero or a negative value meets the deadline. "
        f"A met {totals[0]} of {len(rows)} deadlines and B met {totals[1]}. "
    )
    if later:
        result += "B finished later on " + " and ".join(later) + ". "
    if lost:
        result += (
            "This changed the outcome from on time to late on "
            + " and ".join(lost)
            + "."
        )
    return result.strip() + "\n"


def draw(rows, root):
    root.mkdir(parents=True, exist_ok=True)
    width, height = 88, 34 + 5.85 * len(rows)
    svg = ET.Element(
        "svg",
        xmlns="http://www.w3.org/2000/svg",
        width="88mm",
        height=f"{height}mm",
        viewBox=f"0 0 {width} {height}",
    )
    ET.SubElement(svg, "title").text = "Illustrative scheduler deadline comparison"
    pdf = Canvas(
        str(root / "figure.pdf"), pagesize=(width * mm, height * mm), invariant=1
    )
    pdf.setTitle("Illustrative scheduler deadline comparison")
    # ReportLab includes the Bitstream Vera faces. The PDF embeds subsets.
    fonts = Path(reportlab.__file__).parent / "fonts"
    for face, file in [("Vera", "Vera.ttf"), ("VeraBold", "VeraBd.ttf")]:
        pdfmetrics.registerFont(TTFont(face, str(fonts / file)))
    ink, slate, blue, light, gray = (
        "#182D37",
        "#45555C",
        "#006F79",
        "#DEE4E5",
        "#94A2A5",
    )

    def group(name):
        return ET.SubElement(svg, "g", id=name)

    def text(parent, x, y, value, size=2.65, color=ink, bold=False, anchor="start"):
        t = ET.SubElement(
            parent,
            "text",
            x=str(x),
            y=str(y),
            fill=color,
            attrib={
                "font-family": "Arial, DejaVu Sans, sans-serif",
                "font-size": str(size),
                "font-weight": "bold" if bold else "normal",
                "text-anchor": anchor,
            },
        )
        t.text = value
        pdf.setFillColor(HexColor(color))
        pdf.setFont("VeraBold" if bold else "Vera", size * mm)
        {
            "start": pdf.drawString,
            "middle": pdf.drawCentredString,
            "end": pdf.drawRightString,
        }[anchor](x * mm, (height - y) * mm, value)

    def line(parent, x1, y1, x2, y2, color, weight):
        ET.SubElement(
            parent,
            "line",
            x1=str(x1),
            x2=str(x2),
            y1=str(y1),
            y2=str(y2),
            stroke=color,
            attrib={"stroke-width": str(weight)},
        )
        pdf.setStrokeColor(HexColor(color))
        pdf.setLineWidth(weight * mm)
        pdf.line(x1 * mm, (height - y1) * mm, x2 * mm, (height - y2) * mm)

    def rect(parent, x, y, w, h, fill):
        ET.SubElement(
            parent, "rect", x=str(x), y=str(y), width=str(w), height=str(h), fill=fill
        )
        pdf.setFillColor(HexColor(fill))
        pdf.rect(x * mm, (height - y - h) * mm, w * mm, h * mm, stroke=0, fill=1)

    def marker(parent, x, y, policy):
        if policy == "A":
            radius = 1.42
            ET.SubElement(
                parent,
                "circle",
                cx=str(x),
                cy=str(y),
                r=str(radius),
                fill="white",
                stroke=slate,
                attrib={"stroke-width": "0.50"},
            )
            pdf.setStrokeColor(HexColor(slate))
            pdf.setLineWidth(0.50 * mm)
            pdf.setFillColor(HexColor("#FFFFFF"))
            pdf.circle(x * mm, (height - y) * mm, radius * mm, stroke=1, fill=1)
        else:
            radius = 1.15
            pts = [(x, y - radius), (x + radius, y), (x, y + radius), (x - radius, y)]
            ET.SubElement(
                parent,
                "polygon",
                points=" ".join(f"{u},{v}" for u, v in pts),
                fill=blue,
            )
            pdf.setFillColor(HexColor(blue))
            path = pdf.beginPath()
            path.moveTo(pts[0][0] * mm, (height - pts[0][1]) * mm)
            for u, v in pts[1:]:
                path.lineTo(u * mm, (height - v) * mm)
            path.close()
            pdf.drawPath(path, stroke=0, fill=1)

    hdr = group("header")
    rect(hdr, 0, 0, width, height, "#FFFFFF")
    text(hdr, 2, 5.5, "Deadline attainment", 4.25, bold=True)
    for i, (policy, x) in enumerate([("A", 3.8), ("B", 48.8)]):
        marker(hdr, x, 11.2, policy)
        count = sum(r[i + 1] <= 0 for r in rows)
        text(
            hdr,
            x + 3.1,
            12.15,
            f"{policy}   {count}/{len(rows)} on time",
            2.95,
            slate if i == 0 else blue,
            bold=True,
        )
    lo = min(-1, min(min(a, b) for _, a, b in rows))
    hi = max(1, max(max(a, b) for _, a, b in rows))

    def axis_x(value):
        return 19 + (value - lo) / (hi - lo) * 63

    top = 23.2
    bottom = top + 5.85 * len(rows)
    grid = group("deadline-axis")
    rect(grid, axis_x(0), top, 85.1 - axis_x(0), bottom - top, "#FAF1E8")
    for v in range(lo, hi + 1):
        x = axis_x(v)
        line(
            grid, x, top, x, bottom, slate if v == 0 else light, 0.42 if v == 0 else 0.2
        )
        label = str(v).replace("-", "−") if v <= 0 else f"+{v}"
        text(grid, x, bottom + 3.8, label, anchor="middle")
    text(grid, 2, 21.1, "Request", 2.55, bold=True)
    text(
        grid,
        (axis_x(lo) + axis_x(0)) / 2,
        21.1,
        "Early",
        2.65,
        bold=True,
        anchor="middle",
    )
    text(
        grid,
        (axis_x(hi) + axis_x(0)) / 2,
        21.1,
        "Late",
        2.65,
        bold=True,
        anchor="middle",
    )
    for i, (identity, a, b) in enumerate(rows):
        row = group("request-" + identity)
        y = top + (i + 0.5) * 5.85
        text(row, 2, y + 0.93, identity, 2.75)
        if a != b:
            line(row, axis_x(a), y, axis_x(b), y, gray, 0.48)
        marker(row, axis_x(a), y - 1.55 if a == b else y, "A")
        marker(row, axis_x(b), y + 1.45 if a == b else y, "B")
        if a == b or b > a:
            note = "tie" if a == b else "B later"
            # Leave the zero line and the paired markers unobstructed.
            text(row, 7.5, y + 0.86, note, 2.45, slate if a == b else blue)
    text(
        grid,
        50.5,
        bottom + 8.4,
        "Finish time − deadline (ms)",
        2.85,
        bold=True,
        anchor="middle",
    )
    ET.indent(svg)
    (root / "figure.svg").write_bytes(
        ET.tostring(svg, encoding="utf-8", xml_declaration=True)
    )
    pdf.showPage()
    pdf.save()

    # Render the exported PDF, so the preview includes the actual embedded fonts.
    with pdfium.PdfDocument(root / "figure.pdf") as doc:
        page = doc[0]
        bitmap = page.render(scale=300 / 72)
        bitmap.to_pil().save(root / "preview.png", dpi=(300, 300))
        bitmap.close()
        page.close()
    (root / "caption.md").write_text(caption(rows), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=HERE / "requests.csv")
    parser.add_argument(
        "--out", type=Path, default=HERE.parents[1] / "build" / "deadline"
    )
    args = parser.parse_args()
    rows = read_log(args.csv)
    draw(rows, args.out)
    print(caption(rows), args.out)


if __name__ == "__main__":
    main()
