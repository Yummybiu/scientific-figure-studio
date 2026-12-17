# 验证记录 · Validation

[中文首页](../README.md) · [English](../README.en.md) · [Rebuild the examples](examples.md)

## 在独立 Python 环境中检查

从仓库根目录运行

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The tests use temporary directories. They exercise installation and ZIP contents, local references, changing one observation, geometry and caption checks, missing assets, damaged inputs, equal-width proofs and preservation of existing files. They do not launch desktop applications.

## 作品集核验 · Gallery

The [gallery](gallery.md) includes three 180 mm plates. Inkscape exported each SVG as a one-page PDF and a PNG at 152 dpi. The delivery checker found the intended native widths and no linked image dependencies. Measured PDF heights were 93 mm for the koi, 75.6 mm for the point patterns and 63 mm for patch grouping.

The [plate tests](../tests/test_plates.py) regenerate the jacket and both Python figures, check all 1,563 point positions, and recover the highlighted group from the spatial rule. Another test reads the scanline runs in the exported koi masks and recomputes the intersection, differences, union and displayed IoU.

## 桌面工具实际验证

以下结果来自 Windows 上的两组合成输入。各软件使用同一份源数据，图中标签保持可选。导出完成后按实际宽度读图，再分别核对文字和测量值。

| Route | Observed result |
| --- | --- |
| Python 3.13, ReportLab, PDFium | The deadline PDF measured 88 × 69.1 mm. Its preview was rendered from the exported PDF at 300 dpi. |
| Inkscape 1.4.4 | The same SVG exported to a PDF of the same size and a 1039 × 816 PNG. The separate mask example also exported successfully. |
| Illustrator 30 on Windows | The helper saved the deadline SVG as a native AI file and a PDF, then reopened the AI file. It found 23 live text objects, 28 paths and no linked images. |
| Equal-width comparison | The Python, Inkscape and Illustrator exports were placed on three aligned proof pages at 88 mm. Mark locations agreed on visual inspection. Label widths varied between typefaces. |
| pdfLaTeX | Two passes on the example yielded one page with a resolved figure reference, a caption and no reported overfull boxes. |

## 如何解释结果

这些检查覆盖的是两组给定输入。另一篇论文可能缺少数据、字体、工具或构建环境。导出成功无法判定读者是否理解了结论。核对数据域、图例和推导之后，还需要打开最终 PDF 按栏宽看一遍。

The Illustrator object counts describe this one illustration. They do not establish universal editability or identical rendering. No licensed editor, font file, research manuscript, private measurements or desktop session log is included in the repository.
