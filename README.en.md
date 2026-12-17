<p align="center"><img src="docs/assets/studio.svg" width="100%" alt="Scientific Figure Studio"></p>

<p align="center">
  <a href="README.md">中文</a> &nbsp;·&nbsp; <a href="docs/gallery.md"><strong>Gallery</strong></a> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="docs/examples.md">Rebuild</a> &nbsp;·&nbsp; <a href="docs/validation.md">Checks</a>
</p>

Open a paper project in Codex and start with a figure number.

> Use $scientific-figure-studio to make Figure 3 for this paper.

The skill reads the surrounding argument, finds the measurements behind the caption and decides what a reader should be able to compare. It draws an editable master and checks the exported figure at the intended column width. Ask it to place the result in a copy of the paper for a full-page proof.

## How far can a koi move in four frames?

<a href="https://yummybiu.github.io/pondscope/"><img width="47.9%" src="docs/assets/pond.png" alt="A koi swimming among lily pads in the interactive demo"></a> <a href="docs/assets/lag.svg"><img width="50.5%" src="docs/assets/lag.svg" alt="Aligned reference and current masks with a timeline of their overlap"></a>

The tail has already left a patch of water that the earlier mask still covers. Register both silhouettes in the same crop to see the excess in blue and the missing area in orange. Pause on frame 41 and toggle the lily pads.

**[Explore PondScope ↗](https://yummybiu.github.io/pondscope/)** &nbsp;·&nbsp; [SVG](docs/assets/lag.svg) &nbsp;·&nbsp; [Code](https://github.com/Yummybiu/pondscope/blob/92ad64635d09cd2e279f5b20eb466fae6525ea77/figure.js)

## A change of about one degree

<a href="docs/assets/divergence.svg"><img width="100%" src="docs/assets/divergence.svg" alt="521 points per disk at three angles. The rational turns produce thirteen and twenty-one rays."></a>

Every disk uses the same sequence of radii. The left panel returns to the starting direction after 13 steps and the right after 21. The golden angle at the center never returns exactly. [Draw the three disks](examples/plates/build.py)

## Which patches reach the upper right token?

<a href="docs/assets/patches.svg"><img width="100%" src="docs/assets/patches.svg" alt="Patches 2, 3, 6 and 7 merge into output token 1"></a>

Trace the four highlighted tiles across the row break. Spatial neighbors **2, 3, 6 and 7** are separated in the flattened sequence. [Inspect the indexing rule](skills/scientific-figure-studio/references/cases/spatial-merge.md)

<details>
<summary><strong>Two more examples with editable data</strong> &nbsp;·&nbsp; Pixel errors and deadlines</summary>

[![Two predictions miss six cells each, with two in common](skills/scientific-figure-studio/references/cases/overlap.svg)](examples/overlap/build_figure.py)

Change a single cell in the [input grid](examples/overlap/cells.txt) and check the new intersection.

<p align="center"><a href="examples/deadline/build_figure.py"><img src="skills/scientific-figure-studio/references/cases/deadline.svg" width="510" alt="Timing differences aligned at each request's deadline"></a></p>

Scheduler B meets more deadlines while finishing r1 and r5 later. Change the B finish time for r1 from 7 to 4 in a copy of the [CSV](examples/deadline/requests.csv). Both the plot and its caption should change.

</details>

The [gallery](docs/gallery.md) traces all five examples to original drawings, mathematical constructions or synthetic inputs.

## Install

Use Python 3.10 or later.

```sh
git clone https://github.com/Yummybiu/scientific-figure-studio.git
cd scientific-figure-studio
python tools/install.py
```

The installer copies the [skill folder](skills/scientific-figure-studio/) into `$CODEX_HOME/skills`, falling back to `~/.codex/skills`. It leaves an existing installation untouched. Start a new Codex session and call `$scientific-figure-studio`. For offline transfer, use `python tools/install.py --zip studio.zip`.

## Make a first proof

```sh
python -m pip install -r requirements.txt
python examples/deadline/build_figure.py
```

Open `build/deadline/` to inspect an SVG, print PDF, PDF-rendered PNG and generated caption. This example runs without a graphics editor.

| Stage | What to inspect |
| --- | --- |
| [Art direction](skills/scientific-figure-studio/references/design-direction.md) | Identify the comparison, evidence and physical width. |
| [Inkscape](skills/scientific-figure-studio/scripts/export_inkscape.py) or [Illustrator on Windows](skills/scientific-figure-studio/scripts/export_illustrator.ps1) | Export PDF and PNG or reopen a native AI master to inspect its text and paths. |
| [Matching widths](skills/scientific-figure-studio/scripts/compare_at_width.py) | Compare two proofs at the same size, then [check the files](skills/scientific-figure-studio/scripts/check_delivery.py). |
| [Page proof](docs/examples.md) | Compile a copy and check the caption, references and page breaks. |

The author resolves ambiguous evidence and confirms permission to use each asset before sharing.

[Production](skills/scientific-figure-studio/references/production.md) · [Review](skills/scientific-figure-studio/references/review.md) · [SKILL.md](skills/scientific-figure-studio/SKILL.md)
