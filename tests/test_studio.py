"""Exercise the portable examples and file checks in fresh directories."""

import csv
import json
import re
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from pypdf import PdfReader
from reportlab.lib.units import mm

ROOT = Path(__file__).resolve().parents[1]
NAME = "scientific-figure-studio"
SKILL = ROOT / "skills" / NAME
SCRIPTS = SKILL / "scripts"
CSV = ROOT / "examples" / "deadline" / "requests.csv"


class Studio(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(prefix="studio test ")
        self.addCleanup(self.temp.cleanup)
        self.d = Path(self.temp.name)

    def execute(self, script, *args, ok=True):
        run = subprocess.run(
            [sys.executable, "-B", str(ROOT / script), *(str(x) for x in args)],
            cwd=self.d,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        self.assertEqual(run.returncode == 0, ok, run.stderr + run.stdout)
        return run.stdout

    def demo(self, folder="out", csv_file=CSV):
        base = self.d / folder
        self.execute(
            "examples/deadline/build_figure.py", "--out", base, "--csv", csv_file
        )
        return base

    def test_install_zip_and_all_relative_references(self):
        self.execute("tools/install.py", "--dest", self.d)
        kit = self.d / NAME
        self.execute("tools/install.py", "--dest", self.d, ok=False)
        archive = self.d / "skill.zip"
        self.execute("tools/install.py", "--zip", archive)
        self.execute("tools/install.py", "--zip", archive, ok=False)
        with zipfile.ZipFile(archive) as z:
            installed = {
                p.relative_to(self.d).as_posix(): p.read_bytes()
                for p in kit.rglob("*")
                if p.is_file()
            }
            self.assertEqual({key: z.read(key) for key in z.namelist()}, installed)
            self.assertEqual(
                installed[NAME + "/SKILL.md"], (SKILL / "SKILL.md").read_bytes()
            )
        for page in kit.rglob("*.md"):
            for target in re.findall(
                r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")
            ):
                if target.startswith(("https://", "http://")):
                    continue
                local = (page.parent / target.split("#")[0]).resolve()
                self.assertTrue(
                    local.is_relative_to(kit.resolve()) and local.is_file(), target
                )

    def test_deadlines_and_preview(self):
        d = self.demo()
        report = json.loads(
            self.execute(
                SCRIPTS / "check_delivery.py",
                "--pdf",
                d / "figure.pdf",
                "--png",
                d / "preview.png",
                "--svg",
                d / "figure.svg",
                "--width-mm",
                88,
                "--require-native-width",
                "--json",
            )
        )
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["warnings"], [])
        self.assertEqual(report["files"]["pdf"]["native_mm"], [88, 69.1])
        self.assertGreater(report["files"]["png"]["ppi_at_placement"], 299)
        svg = ET.parse(d / "figure.svg").getroot()
        self.assertEqual(len(svg.findall(".//{*}circle")), 7)
        self.assertEqual(len(svg.findall(".//{*}polygon")), 7)
        self.assertEqual(
            (d / "figure.svg").read_bytes(),
            (SKILL / "references/cases/deadline.svg").read_bytes(),
        )
        with CSV.open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        for policy, expected in [("A", 3), ("B", 5)]:
            self.assertEqual(
                sum(int(r["finish_" + policy]) <= int(r["deadline"]) for r in rows),
                expected,
            )
            self.assertIn(f"{expected}/6 on time", "".join(svg.itertext()))

    def test_input_change_propagates(self):
        changed = self.d / "changed.csv"
        changed.write_text(
            CSV.read_text(encoding="utf-8").replace("r1,0,6,5,7", "r1,0,6,5,4"),
            encoding="utf-8",
        )
        base = self.demo("changed", changed)
        self.assertIn("6/6 on time", (base / "figure.svg").read_text(encoding="utf-8"))
        caption = (base / "caption.md").read_text(encoding="utf-8")
        self.assertIn("B finished later on r5.", caption)
        self.assertNotIn("r1", caption)

    def test_mismatch_and_missing_link_fail(self):
        d = self.demo()
        other = d / "bad.svg"
        other.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="30" height="30"><image href="absent.png"/></svg>',
            encoding="utf-8",
        )
        data = json.loads(
            self.execute(
                SCRIPTS / "check_delivery.py",
                "--pdf",
                d / "figure.pdf",
                "--svg",
                other,
                "--width-mm",
                100,
                "--require-native-width",
                "--json",
                ok=False,
            )
        )
        errors = " ".join(data["errors"])
        self.assertIn("aspect", errors)
        self.assertIn("missing SVG image", errors)
        self.assertIn("native width", errors)

    def test_bad_pdf_and_svg_report_both_errors(self):
        path = self.d / "broken.pdf"
        path.write_bytes(b"invalid file")
        report = json.loads(
            self.execute(
                SCRIPTS / "check_delivery.py",
                "--pdf",
                path,
                "--svg",
                self.d / "absent.svg",
                "--width-mm",
                88,
                "--json",
                ok=False,
            )
        )
        self.assertEqual(len(report["errors"]), 2)

    def test_registered_proof(self):
        d = self.demo()
        pdf = d / "figure.pdf"
        proof = d / "proof.pdf"
        self.execute(
            SCRIPTS / "compare_at_width.py", pdf, pdf, "--width-mm", 88, "-o", proof
        )
        pages = PdfReader(proof).pages
        self.assertEqual(len(pages), 2)
        for page in pages:
            self.assertAlmostEqual(float(page.mediabox.width) / mm, 112, places=2)
            self.assertIn("Deadline attainment", page.extract_text())
        before = pdf.read_bytes()
        self.execute(
            SCRIPTS / "compare_at_width.py", pdf, "--width-mm", 88, "-o", pdf, ok=False
        )
        self.assertEqual(pdf.read_bytes(), before)

    def test_overlap_counts(self):
        output = self.d / "pair.svg"
        self.execute("examples/overlap/build_figure.py", "--out", output)
        self.assertEqual(
            output.read_bytes(), (SKILL / "references/cases/overlap.svg").read_bytes()
        )
        grid = (ROOT / "examples/overlap/cells.txt").read_text(encoding="utf-8")
        self.assertEqual([grid.count(c) for c in "oabx"], [35, 4, 4, 2])
        root = ET.parse(output).getroot()
        for key, count in [("A", 6), ("B", 6), ("Overlay", 10)]:
            group = root.find(f"./{{*}}g[@id='{key}']")
            self.assertEqual(len(group.findall(".//{*}path")), count)

    def test_inkscape_refuses_existing_export(self):
        svg = SKILL / "references/cases/deadline.svg"
        target = self.d / "deadline.pdf"
        target.write_bytes(b"keep")
        self.execute(SCRIPTS / "export_inkscape.py", svg, "--out", self.d, ok=False)
        self.assertEqual(target.read_bytes(), b"keep")


if __name__ == "__main__":
    unittest.main()
