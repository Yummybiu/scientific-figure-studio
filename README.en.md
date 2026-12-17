<p align="center"><img src="docs/assets/studio.svg" width="100%" alt="Scientific Figure Studio"></p>

<h3 align="center">A Codex skill for designing and checking figures at manuscript width</h3>

<p align="center">
  <a href="README.md">中文</a> · <a href="#install">Install</a> · <a href="docs/examples.md">Examples</a> · <a href="skills/scientific-figure-studio/SKILL.md">Skill instructions</a> · <a href="docs/validation.md">Validation</a>
</p>

Open a project containing a draft and its experiment files. Ask Codex to

> Use $scientific-figure-studio to make Figure 3 for this paper.

The skill guides the agent from the paragraph that cites the figure to the underlying data. It chooses a composition, builds an editable master, renders a PDF, checks the result at the intended width and prepares a caption. Ask for two sketches if you want to select the layout yourself. For a small edit, specify the element to change. For a complete integration, ask for a rebuild of a copy of the paper.

## Same count, different locations

Both predictions miss six of the 45 foreground pixels. How many misses coincide? The third panel registers the two masks on a common grid. Only two misses coincide.

<p align="center"><a href="examples/overlap/build_figure.py"><img width="100%" src="skills/scientific-figure-studio/references/cases/overlap.svg" alt="A horizontal mark denotes a miss by A alone, a vertical mark a miss by B alone, and a cross a shared miss."></a></p>

## More deadlines met, but who waited longer?

B meets five deadlines and A meets three. Aligning the deadlines at zero reveals two requests that finish later under B. Only r1 crosses the deadline.

<p align="center"><a href="examples/deadline/build_figure.py"><img src="skills/scientific-figure-studio/references/cases/deadline.svg" width="510" alt="Paired offsets for six requests, with later finishes under B for r1 and r5"></a></p>

Both examples use synthetic inputs. Inspect the [grid](examples/overlap/cells.txt) and [request log](examples/deadline/requests.csv), then follow the [rebuild instructions](docs/examples.md).

## Install

From a terminal with Python 3.10 or newer, run

```sh
git clone https://github.com/Yummybiu/scientific-figure-studio.git
cd scientific-figure-studio
python tools/install.py
```

The installer copies the [skill folder](skills/scientific-figure-studio/) into `$CODEX_HOME/skills`, falling back to `~/.codex/skills`. It leaves an existing installation untouched. Start a new Codex session and call `$scientific-figure-studio`. For offline transfer, use `python tools/install.py --zip studio.zip` and extract the archive into a skills directory.

## Rebuild a figure

From the repository root, with a Python environment active, run

```sh
python -m pip install -r requirements.txt
python examples/deadline/build_figure.py
python skills/scientific-figure-studio/scripts/check_delivery.py --pdf build/deadline/figure.pdf --png build/deadline/preview.png --svg build/deadline/figure.svg --width-mm 88
```

Look in `build/deadline/` for SVG, PDF, a PNG rendered from the PDF and a generated caption. This example runs without a graphics editor.

Optional routes include [Inkscape export](skills/scientific-figure-studio/scripts/export_inkscape.py), [native Illustrator conversion and reopen checks](skills/scientific-figure-studio/scripts/export_illustrator.ps1) on Windows and [equal-width comparison proofs](skills/scientific-figure-studio/scripts/compare_at_width.py). Each route has its own prerequisites. Use synthetic examples for demos and keep unpublished inputs in the research project. Authors decide unresolved scientific questions, approve the design and confirm rights to use the source material.

[Art direction](skills/scientific-figure-studio/references/design-direction.md) · [Production](skills/scientific-figure-studio/references/production.md) · [Review](skills/scientific-figure-studio/references/review.md) · [Tested configurations](docs/validation.md)
