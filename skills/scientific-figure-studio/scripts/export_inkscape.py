"""Export a trusted SVG page to PDF and PNG with Inkscape 1.x.

The SVG remains the editable master. Use a fresh output directory or --force.
"""

import argparse
import math
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def inkscape_path(explicit=None):
    names = ["inkscape.com", "inkscape.exe"] if os.name == "nt" else ["inkscape"]
    hint = explicit or os.environ.get("INKSCAPE")
    for option in [hint] if hint else names:
        found = shutil.which(option)
        if found:
            return str(Path(found).resolve())
    raise FileNotFoundError(
        "Inkscape not found. Supply --inkscape PATH or set INKSCAPE."
    )


def export(source, directory, *, dpi=300, inkscape=None, force=False):
    source = Path(source).resolve(strict=True)
    if not source.is_file() or source.suffix.lower() != ".svg":
        raise ValueError("supply an SVG file")
    if not math.isfinite(dpi) or dpi <= 0:
        raise ValueError("dpi must be finite and positive")
    directory = Path(directory).resolve()
    targets = [directory / (source.stem + ext) for ext in (".pdf", ".png")]
    for target in targets:
        if target.is_symlink() or (
            target.exists() and not (force and target.is_file())
        ):
            raise FileExistsError(
                f"choose another destination or use --force: {target}"
            )
    exe = inkscape_path(inkscape)
    directory.mkdir(parents=True, exist_ok=True)
    # Keep relative assets beside the original master and publish only after both exports succeed.
    with TemporaryDirectory(dir=directory) as scratch:
        for target, magic in zip(targets, (b"%PDF-", b"\x89PNG\r\n\x1a\n")):
            output = Path(scratch) / target.name
            subprocess.run(
                [
                    exe,
                    str(source),
                    "--export-area-page",
                    f"--export-dpi={dpi:g}",
                    f"--export-filename={output}",
                ],
                cwd=source.parent,
                check=True,
                timeout=180,
            )
            with output.open("rb") as handle:
                if handle.read(len(magic)) != magic:
                    raise ValueError(f"unexpected export format for {target.name}")
        for target in targets:
            (Path(scratch) / target.name).replace(target)
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--dpi", type=float, default=300)
    parser.add_argument(
        "--inkscape", help="Inkscape executable, e.g. inkscape.com on Windows"
    )
    parser.add_argument("--force", action="store_true", help="replace existing exports")
    args = parser.parse_args()
    try:
        for path in export(
            args.svg, args.out, dpi=args.dpi, inkscape=args.inkscape, force=args.force
        ):
            print(path)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"Inkscape export failed: {exc}\n")


if __name__ == "__main__":
    main()
