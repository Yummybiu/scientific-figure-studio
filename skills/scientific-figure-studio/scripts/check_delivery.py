"""Check single-page figure files at their intended manuscript width, offline.

python check_delivery.py --pdf fig.pdf --png fig.png --svg fig.svg --width-mm 88
Requires pypdf; PNG inspection also requires Pillow. Exit 1 means an input or
file relationship failed. Exit 0 can include warnings for manual inspection.
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import url2pathname
from xml.etree import ElementTree as ET


def positive(value):
    result = float(value)
    if not math.isfinite(result) or result <= 0:
        raise ValueError("expected a finite positive number")
    return result


def pdf_size(path):
    from pypdf import PdfReader

    with path.open("rb") as stream:
        reader = PdfReader(stream)
        if len(reader.pages) != 1:
            raise ValueError("expected one cropped figure page")
        page = reader.pages[0]
        unit_mm = positive(page.get("/UserUnit", 1)) * 25.4 / 72
        box = page.cropbox
        width = positive(box.width) * unit_mm
        height = positive(box.height) * unit_mm
        rotation = page.rotation % 360
        if rotation not in (0, 90, 180, 270):
            raise ValueError("PDF rotation must be a multiple of 90 degrees")
        return (height, width) if rotation in (90, 270) else (width, height)


def inspect_png(path, placed_mm, pdf_ratio, min_ppi, warnings, errors):
    from PIL import Image

    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError("expected a PNG preview")
        image.verify()
        width, height = image.size
    ppi = width * 25.4 / placed_mm
    if min_ppi and ppi < min_ppi:
        warnings.append(
            f"preview is {ppi:.1f} ppi at placement, below the requested {min_ppi:g}"
        )
    # Small rounding differences are expected when exporting to an integer pixel canvas.
    if pdf_ratio and abs(width / pdf_ratio - height) > max(2.0, 0.005 * height):
        errors.append("PNG aspect differs from the displayed PDF CropBox")
    return {"pixels": [width, height], "ppi_at_placement": round(ppi, 2)}


def svg_length(value):
    factors = {
        "": 1,
        "px": 1,
        "pt": 96 / 72,
        "pc": 16,
        "in": 96,
        "cm": 96 / 2.54,
        "mm": 96 / 25.4,
        "q": 96 / 101.6,
    }
    match = re.fullmatch(r"([+\-\d.eE]+)\s*([a-z]*)", value.strip().lower())
    if match and match[2] in factors:
        return positive(match[1]) * factors[match[2]]
    return None


def svg_images(node, base_uri):
    base_uri = urljoin(
        base_uri, node.get("{http://www.w3.org/XML/1998/namespace}base", "")
    )
    if node.tag.split("}")[-1] == "image":
        yield node, base_uri
    for child in node:
        yield from svg_images(child, base_uri)


def inspect_svg(path, pdf_ratio, warnings, errors):
    root = ET.parse(path).getroot()
    if root.tag.split("}")[-1] != "svg":
        raise ValueError("expected an SVG root")
    width, height = (svg_length(root.get(key, "")) for key in ("width", "height"))
    ratio = width / height if width and height else None
    if not ratio and root.get("viewBox"):
        box = re.split(r"[\s,]+", root.get("viewBox").strip())
        if len(box) != 4:
            raise ValueError("invalid SVG viewBox")
        ratio = positive(box[2]) / positive(box[3])
        warnings.append(
            "SVG viewport uses relative or omitted dimensions; compared its viewBox"
        )
    if not ratio:
        warnings.append(
            "SVG aspect could not be determined; inspect the exported canvas"
        )
    if ratio and pdf_ratio and abs(ratio / pdf_ratio - 1) > 0.005:
        errors.append("SVG aspect differs from the displayed PDF CropBox")

    tags = [node.tag.split("}")[-1] for node in root.iter()]
    ids = {node.get("id") for node in root.iter() if node.get("id")}
    embedded = linked = 0
    for node, base_uri in svg_images(root, path.resolve().as_uri()):
        href = (
            node.get("href") or node.get("{http://www.w3.org/1999/xlink}href") or ""
        ).strip()
        if href.startswith("data:") and href.partition(",")[2].strip():
            embedded += 1
            continue
        if href.startswith("#") and href[1:] in ids:
            continue
        linked += 1
        if not href or href.startswith(("#", "data:")):
            errors.append("SVG image has an empty or unresolved reference")
            continue
        uri = urlsplit(urljoin(base_uri, href))
        if (
            uri.scheme != "file"
            or uri.netloc not in ("", "localhost")
            or uri.path.startswith("//")
        ):
            warnings.append(f"external SVG image not checked offline: {href}")
        elif not Path(url2pathname(uri.path)).is_file():
            errors.append(f"missing SVG image: {href}")
        else:
            warnings.append(
                f"SVG image is linked; confirm its path after handoff: {href}"
            )
    if "text" not in tags:
        warnings.append(
            "no SVG text elements; inspect master if live labels are required"
        )
    return {
        "groups": tags.count("g"),
        "text_elements": tags.count("text"),
        "images_with_data_uri": embedded,
        "images_with_links_or_empty_href": linked,
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--pdf", required=True, type=Path)
    parser.add_argument("--png", type=Path)
    parser.add_argument("--svg", type=Path)
    parser.add_argument(
        "--width-mm", required=True, type=positive, help="intended placed width"
    )
    parser.add_argument(
        "--require-native-width",
        action="store_true",
        help="fail if PDF native width differs from placement by more than 0.25 mm",
    )
    parser.add_argument(
        "--min-preview-ppi",
        type=positive,
        help="warn below this effective preview resolution",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.min_preview_ppi and not args.png:
        parser.error("--min-preview-ppi requires --png")
    errors, warnings = [], []
    report = {
        "placed_width_mm": args.width_mm,
        "files": {},
        "warnings": warnings,
        "errors": errors,
    }
    ratio = None
    try:
        width, height = pdf_size(args.pdf)
        ratio = width / height
        report["files"]["pdf"] = {
            "native_mm": [round(width, 3), round(height, 3)],
            "placement_scale": round(args.width_mm / width, 5),
        }
        if abs(width - args.width_mm) > 0.25:
            findings = errors if args.require_native_width else warnings
            findings.append(
                f"PDF native width {width:.2f} mm scales to {args.width_mm:g} mm in the manuscript"
            )
    except Exception as exc:  # noqa: BLE001 - collect independent parser failures for the JSON report
        errors.append(f"PDF {args.pdf}: {exc}")
    for kind, path in (("png", args.png), ("svg", args.svg)):
        if path is None:
            continue
        try:
            if kind == "png":
                info = inspect_png(
                    path, args.width_mm, ratio, args.min_preview_ppi, warnings, errors
                )
            else:
                info = inspect_svg(path, ratio, warnings, errors)
            report["files"][kind] = info
        except Exception as exc:  # noqa: BLE001 - collect independent parser failures for the JSON report
            errors.append(f"{kind.upper()} {path}: {exc}")
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        print(f"Placement: {args.width_mm:g} mm")
        for key, values in report["files"].items():
            print(f"{key.upper()}: {values}")
        for title, items in (("Warning", warnings), ("Error", errors)):
            for message in items:
                print(f"{title}: {message}")
        print(
            "Verify visual agreement, scientific content, and editability in the actual rendered files."
        )
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
