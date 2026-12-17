"""Place figure PDFs at exactly the same print width on registered, flippable pages.

Usage: python compare_at_width.py draft.pdf revision.pdf --width-mm 85 -o review.pdf
Inputs are single-page artworks. Uses each page's CropBox. Requires pypdf and reportlab.
Print at 100% (actual size). The rule below each figure can be checked with a ruler.
"""

import argparse
import io
import math
from pathlib import Path
from tempfile import NamedTemporaryFile

from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import RectangleObject
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas


def artwork(path, width):
    reader = PdfReader(path)
    if len(reader.pages) != 1:
        raise ValueError(
            f"{path.name}: supply a single figure page cropped to the artwork"
        )
    page = reader.pages[0]
    if page.rotation:
        page.transfer_rotation_to_content()
    box = page.cropbox
    if box.width <= 0 or box.height <= 0:
        raise ValueError(f"{path.name}: empty CropBox")
    scale = width / float(box.width)
    return page, scale, float(box.height) * scale


def compare(inputs, width_mm, output):
    if not math.isfinite(width_mm) or width_mm <= 0:
        raise ValueError("width must be finite and positive")
    if output.resolve() in {path.resolve() for path in inputs}:
        raise ValueError("choose a proof filename distinct from the inputs")
    width = width_mm * mm
    plates = [artwork(path, width) for path in inputs]
    margin, top, bottom = 12 * mm, 16 * mm, 20 * mm
    page_width = max(68 * mm, width + 2 * margin)
    page_height = max(h for _, _, h in plates) + top + bottom
    writer = PdfWriter()
    for index, (path, (page, scale, height)) in enumerate(zip(inputs, plates), 1):
        proof = io.BytesIO()
        canvas = Canvas(proof, pagesize=(page_width, page_height))
        canvas.setFont("Helvetica", 9)
        canvas.drawString(
            margin,
            page_height - 9 * mm,
            f"Proof {index} / {len(inputs)}    |    {width_mm:g} mm",
        )
        rule_length = min(20, width_mm)
        canvas.setLineWidth(0.55)
        y = 10 * mm
        canvas.line(margin, y, margin + rule_length * mm, y)
        for x in (margin, margin + rule_length * mm):
            canvas.line(x, y - 2, x, y + 2)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(margin, y - 10, f"{rule_length:g} mm at actual size")
        canvas.showPage()
        canvas.save()
        sheet = PdfReader(proof).pages[0]
        # Set the explicit merge clip and offset the source CropBox, including nonzero origins.
        box = page.cropbox
        page.trimbox = RectangleObject(box)
        transform = (
            Transformation()
            .translate(-float(box.left), -float(box.bottom))
            .scale(scale)
            .translate(margin, page_height - top - height)
        )
        sheet.merge_transformed_page(page, transform)
        writer.add_page(sheet)
        writer.add_outline_item(f"{index}. {path.stem}", index - 1)
    with NamedTemporaryFile(dir=output.parent, suffix=".pdf", delete=False) as handle:
        temp = Path(handle.name)
    try:
        writer.write(temp)
        temp.replace(output)
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--width-mm", required=True, type=float)
    parser.add_argument("-o", "--output", required=True, type=Path)
    options = parser.parse_args()
    try:
        compare(options.inputs, options.width_mm, options.output)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
