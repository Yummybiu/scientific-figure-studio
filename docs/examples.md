# Run the examples

[中文首页](../README.md) · [English](../README.en.md) · [Checks](validation.md)

Start in the repository root. Use an isolated environment and install the example dependencies with `python -m pip install -r requirements.txt`. The commands write to `build/`. Rerunning the example generators refreshes their named outputs, so keep manual edits in a separate directory.

## Rebuild the two synthetic examples

```sh
python examples/overlap/build_figure.py
python examples/deadline/build_figure.py
```

The [overlap grid](../examples/overlap/cells.txt) contains eight rows of ten cells. A dot is background, `o` is a shared hit, `a` and `b` identify misses by one prediction, and `x` is a shared miss. The [SVG](../skills/scientific-figure-studio/references/cases/overlap.svg) shows the individual misses in two panels. The legend describes the overlay. The expected union is 6 + 6 − 2 = 10.

The [deadline CSV](../examples/deadline/requests.csv) records integer milliseconds. Inspect [the worked comparison](../skills/scientific-figure-studio/references/cases/deadline.md). In a copy, change the first request’s B finish from 7 to 4. Pass the new file to `python examples/deadline/build_figure.py --csv changed.csv --out build/changed`. B should meet all six deadlines. The label on r1 should disappear while r5 remains marked. The drawing code is tuned to this small example. Inspect label fit and tick spacing after changing the input.

## Check the export

```sh
python skills/scientific-figure-studio/scripts/check_delivery.py --pdf build/deadline/figure.pdf --png build/deadline/preview.png --svg build/deadline/figure.svg --width-mm 88 --require-native-width --json
```

The expected PDF page measures 88 × 69.1 mm. Leave off `--require-native-width` if the paper intentionally scales the artwork. A successful return may still carry warnings. Read them and examine the final render.

## Optional vector editors

Inkscape 1.x exports the SVG page to two files. Set the `INKSCAPE` environment variable or pass `--inkscape` with the full path to the executable when it is outside PATH.

```sh
python skills/scientific-figure-studio/scripts/export_inkscape.py build/deadline/figure.svg --out build/inkscape
python skills/scientific-figure-studio/scripts/compare_at_width.py build/deadline/figure.pdf build/inkscape/figure.pdf --width-mm 88 -o build/proof.pdf
```

Print the proof at actual size or flip between pages in the viewer. The 20 mm rule is a physical reference. The master requests Arial or a local fallback. The Python PDF embeds Bitstream Vera, so compare type widths and spacing in addition to comparing the marks.

For native AI output, use Windows PowerShell with an installed Illustrator that exposes COM. Close the source and destination documents in Illustrator first. Use trusted SVGs and a fresh directory.

```powershell
./skills/scientific-figure-studio/scripts/export_illustrator.ps1 -InputSvg ./build/deadline/figure.svg -OutputDir ./build/illustrator
```

Inspect `figure.ai`, `figure_native.pdf` and the object counts in the receipt. The JSX and receipt can contain local paths. Both editor helpers refuse existing output files by default. Use a different destination to preserve the previous export.

## Optional manuscript proof

After building the deadline example, run pdfLaTeX twice for cross-references.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build examples/deadline/placement.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build examples/deadline/placement.tex
```

Open `build/placement.pdf` to check the paragraph, caption, figure and in-text callout. The [one-page TeX fixture](../examples/deadline/placement.tex) uses a fixed reading example. Recheck the caption and surrounding sentences if you change the CSV.
