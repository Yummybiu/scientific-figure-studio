"""Sanity checks for the diagrams supplied alongside the skill."""

import math
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets"
NS = "{http://www.w3.org/2000/svg}"


class Plates(unittest.TestCase):
    def test_regeneration(self):
        with TemporaryDirectory() as tmp:
            subprocess.run(
                [sys.executable, ROOT / "examples/plates/build.py", "--out", tmp],
                check=True,
                capture_output=True,
            )
            for name in ["studio", "divergence", "patches"]:
                filename = name + ".svg"
                self.assertEqual(
                    (Path(tmp) / filename).read_bytes(),
                    (ASSETS / filename).read_bytes(),
                )

    def test_divergence(self):
        root = ET.parse(ASSETS / "divergence.svg")
        for column, turn in enumerate((5 / 13, (3 - math.sqrt(5)) / 2, 8 / 21)):
            group = root.find(f".//{NS}g[@id='turn-{column}']")
            points = [
                p
                for p in group.findall(NS + "circle")
                if "cx" in p.attrib and p.get("fill") != "none"
            ]
            self.assertEqual(len(points), 521)
            for i, p in enumerate(points):
                x, y = float(p.get("cx")), float(p.get("cy"))
                r = 154 * math.sqrt((i + 0.5) / 521)
                self.assertAlmostEqual(
                    x, r * math.sin(math.tau * i * turn), delta=0.006
                )
                self.assertAlmostEqual(
                    y, -r * math.cos(math.tau * i * turn), delta=0.006
                )

    def test_spatial_group(self):
        root = ET.parse(ASSETS / "patches.svg")
        labels = [
            int(g.find(NS + "text").text)
            for g in root.findall(NS + "g")
            if g.get("id", "").startswith("patch-")
        ]
        target = [i for i in range(16) if 2 * (i // 8) + (i % 4) // 2 == 1]
        self.assertEqual(target, labels)

    def test_exported_masks(self):
        # Reconstruct the masks from their runs without using the browser renderer.
        root = ET.parse(ASSETS / "lag.svg")
        sets = []
        for i in range(3):
            group = root.find(f".//{NS}g[@id='mask-{i}']")
            paths = []
            for p in group.iter(NS + "path"):
                points = set()
                for x, y, n in re.findall(r"M(\d+) (\d+)h(\d+)v1h-\d+z", p.get("d")):
                    self.assertLessEqual(int(x) + int(n), 480)
                    self.assertLess(int(y), 262)
                    points.update((a, int(y)) for a in range(int(x), int(x) + int(n)))
                paths.append(points)
            sets.append(paths)
        [prior], [now], [both, old_only, new_only] = sets
        self.assertEqual(prior & now, both)
        self.assertEqual(prior - now, old_only)
        self.assertEqual(now - prior, new_only)
        labels = [e.text for e in root.iter(NS + "text")]
        for items in (both, old_only, new_only, prior | now):
            self.assertIn(f"{len(items):,}", labels)
        self.assertIn(f"{len(both) / len(prior | now):.1%}", labels)


if __name__ == "__main__":
    unittest.main()
