# Production and tool routing

Use available mature tools for a concrete purpose. Inspect the local installation and official documentation for version-sensitive behavior. Do not require every figure to pass through every tool.

## Export an SVG page

Run the examples from the installed skill folder with your own input and output paths. The design guidance works without any Python packages. Install the optional helpers with python -m pip install -r requirements.txt in your chosen environment.

The [Inkscape wrapper](../scripts/export_inkscape.py) uses a local Inkscape 1.x executable and keeps the original SVG page size. Set INKSCAPE or pass --inkscape with an executable path if the command is unavailable on PATH. Use a trusted, self-contained master. Check any linked assets before opening a file from another author.

~~~sh
python scripts/export_inkscape.py figure.svg --out exports
python scripts/check_delivery.py --pdf exports/figure.pdf --png exports/figure.png --svg figure.svg --width-mm 88
python scripts/compare_at_width.py first.pdf exports/figure.pdf --width-mm 88 -o proofs.pdf
~~~

Use a new proof filename. Compare at actual size and measure the 20 mm rule when printing. Inkscape renders the PNG from the SVG, so inspect the final PDF separately. A proof with the right proportions can still have missing content.

## Recommended default

- Python + NumPy/Pillow: data preparation, original-image loading, and exact image-coordinate overlays. Matplotlib: measured plots, axes, distributions, and quantitative color mappings.
- SVG: named editable objects and complex composition; keep text live in a master and embed or package image assets.
- Illustrator JSX/ExtendScript: author or revise native groups, text, clipping, paths, and artboards; export AI/PDF and reopen the native result. A conversion-only use is valid delivery work but must be described accurately.
- PDF renderer: inspect the exported PDF independently. A preview generated from the source renderer does not detect every PDF/native-export difference.

Use PowerPoint/draw.io/TikZ for suitable structures when the existing project benefits. Use Blender only where actual spatial geometry warrants it. Use image generation for authorized conceptual assets or design exploration under the tool's workflow, with clear scientific boundaries; measured imagery, masks, plots, and scientific topology remain controlled by their real sources. Do not generate a fake heatmap to add color.

For a standalone figure PDF with a PNG preview and an SVG master, the bundled [delivery checker](../scripts/check_delivery.py) can catch different aspect ratios or unresolved local image links before handing the files to the author. Give it the width at which the paper will place the artwork. Omit a format that the user did not request. The first command below uses 168 mm only as an example.

~~~sh
python scripts/check_delivery.py --pdf figure.pdf --png figure.png --svg figure.svg --width-mm 168
~~~

The PDF check needs pypdf, and the optional PNG check needs Pillow. A differently sized artboard may be legitimate if the manuscript scales it. Check the reported placement scale against the actual text and stroke sizes. The preview's effective ppi measures its pixel density at placement; local crops may contain far fewer native pixels. A checker cannot recognize a wrong sample, a caption from an earlier revision, or a flattened master with one live title. Inspect a rendered PDF, select a meaningful label and an evidence layer in the master, and open any relative assets from the delivered folder. Where the helper cannot run, use the PDF viewer's page dimensions and the editor's object/layer inspector.

## Input and output contract

Keep a small package with `data/`, `assets/`, `src/`, `exports/`, and `review/` when needed. Make the rebuild script resolve paths relative to the package. Record original provenance separately. Avoid copying entire research repositories.

For source-data verification record only consequential checks: hashes for bound assets; exact plotted arrays and derived statistics; sample counts; comparison conditions; coordinate systems; crop bounds; uncertainty definitions; selected example IDs. Do not substitute a huge audit report for a useful scientific figure.

Separate data, style, and layout. Fixed coordinates are acceptable for carefully composed artwork, but meaningful anchors and named groups make revision safer than unrelated magic numbers.

## Image and mask geometry

Keep image aspect ratios. Apply the same affine transform to an image and its overlay. Translate source coordinates correctly when cropping; record the crop rectangle and show context where interpretation depends on it. Use identical comparison crops and scales for the same frame unless an explicit zoom is labeled.

Binary masks are preferable to filling contours for transparency overlays. Independent polygons can conceal holes or mishandle multipart masks. Preserve original binary geometry and only alter its visual presentation. For contours, preserve pixel-center conventions, close boundaries faithfully, and clip to the image viewport.

## Fonts, native state, and export

Resolve installed font names rather than assuming a PostScript identifier. Keep editable text in the source. Outline only a separate compatibility export when necessary. Verify the actual PDF size; tight bounding boxes can change the intended width. Examine embedded raster resolution as well as page DPI metadata.

For a figure someone else will rebuild, include the frozen input and resolve fonts on their machine. Keep a rendered copy set in the original typefaces for comparison. A fallback face can change where a label ends, so inspect its width next to the nearest data mark or label after switching fonts.

For Illustrator automation, operate on task-owned documents, restore changed application state in `finally`, and leave unrelated open documents intact. Do not change security preferences. Native object counts are integrity evidence, not proof of fidelity, beauty, or full editability. Inspect the exported rendering.

The bundled Windows helper [export_illustrator.ps1](../scripts/export_illustrator.ps1) converts a completed SVG to native AI/PDF, embeds placed images, reopens AI, and records object counts, dimensions, and fonts. Invoke with `-InputSvg <absolute-svg-path> -OutputDir <task-output-directory>`. It refuses existing outputs unless `-Force` is passed. It requires installed Illustrator COM automation; this route was exercised with Illustrator 30.0.0. It performs native conversion and integrity checks only; composition and aesthetic review remain separate responsibilities.

For native output on Windows, run this from PowerShell in the skill folder with a fresh output directory and close the source and destination documents in Illustrator first.

~~~powershell
./scripts/export_illustrator.ps1 -InputSvg ./figure.svg -OutputDir ./native
~~~

The JSX and receipt contain local paths. Keep them in the working folder. Compare the PDF to the editable file at print size and confirm that the required labels can be selected.

## Sources checked while preparing this workflow

- Adobe scripting entrypoint: https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/install-and-run-scripts.html
- Matplotlib coordinate transforms: https://matplotlib.org/stable/users/explain/artists/transforms_tutorial.html
- Inkscape editable-source/export practice: https://inkscape-manuals.readthedocs.io/en/latest/export-other-formats.html
- Nature figure guide, for design and export topics, not a substitute for the actual target venue: https://research-figure-guide.nature.com/

These links were consulted on 2026-11-11. Recheck applicable publisher rules when a concrete venue and submission phase are known.
