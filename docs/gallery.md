# 作品与来源 · Figure gallery

[中文首页](../README.md) · [English](../README.en.md) · [文件检查](validation.md)

五组图各自回答一个问题。点图可打开原始 SVG。前三幅按 180 mm 宽制作。插画、程序和示例数据均可从下方所列来源追溯。

## 01　四帧的距离 · A four-frame delay

[![The current silhouette, the delayed reference and their pixel counts](assets/lag.svg)](assets/lag.svg)

[交互实验](https://yummybiu.github.io/pondscope/?lang=zh) · [原画](assets/pond.png) · [对应源码](https://github.com/Yummybiu/pondscope/tree/92ad64635d09cd2e279f5b20eb466fae6525ea77)

点击重置，保留第 1 帧、4 帧延迟和睡莲遮挡，点击「导出 SVG」。循环动画从前一圈取第 141 帧作对照。三张掩码用同一裁切范围。示例图中两帧共有 4,825 个像素，并集有 9,263 个像素。曲线标记对应当前帧，平均值来自整圈的 144 个分数。

The demo draws the koi with Canvas paths. The same paths generate synthetic masks. The illustration is a frame capture in Scene mode. The plate comes from Save SVG. Browser antialiasing may move a few edge pixels. This example demonstrates a controlled delay with no learned predictor.

## 02　叶序角 · Phyllotaxis

[![Three point patterns at different fractions of a turn](assets/divergence.svg)](assets/divergence.svg)

[绘制脚本](../examples/plates/build.py) · [数学检查](../tests/test_plates.py)

每盘 521 点。序号从 0 开始，第 i 个点的半径是 `154 √((i + 0.5) / 521)`，方位角是 `2π i t − π/2`。三盘分别取 `t = 5/13`、`(3 − √5)/2`、`8/21`。首尾两组是最简分数，分母决定回到原方向所需的步数。标注保留三位小数，绘图使用原始数值。

The middle disk uses the golden angle. All three share the radial rule, marker radius and starting direction. The points follow an analytic construction, with no measurements of plants.

## 03　空间相邻 · One patch group

[![The top-right 2 by 2 group maps to token 1](assets/patches.svg)](assets/patches.svg)

[绘制脚本](../examples/plates/build.py) · [编号规则](../skills/scientific-figure-studio/references/cases/spatial-merge.md)

输入块按行从零编号。给定行 r 和列 c，输入编号为 `4r + c`，输出编号为 `2 floor(r/2) + floor(c/2)`。中间把同一组块稍微分开，方便沿着 2、3、6、7 找到输出 1。

This is a schematic of spatial grouping only. Verify the packing order, padding and merge operation against the actual model before adapting it.

## 04　漏掉同一格了吗 · Registered errors

[![Two shared misses in a synthetic grid](../skills/scientific-figure-studio/references/cases/overlap.svg)](../skills/scientific-figure-studio/references/cases/overlap.svg)

[合成网格](../examples/overlap/cells.txt) · [绘制脚本](../examples/overlap/build_figure.py)

相同的漏分总数可以对应不同的区域。叠在同一张网格后，横线和竖线只在两格相交。The union contains ten missed cells across both predictions.

## 05　对齐截止时间 · Aligned deadlines

<p align="center"><a href="../skills/scientific-figure-studio/references/cases/deadline.svg"><img src="../skills/scientific-figure-studio/references/cases/deadline.svg" width="550" alt="Six requests aligned by deadline"></a></p>

[合成记录](../examples/deadline/requests.csv) · [绘制脚本](../examples/deadline/build_figure.py)

横轴减去了对应请求的截止时刻，零点左侧都准时。沿着一行读能分辨哪些请求反而变慢了。The script regenerates the caption alongside the figure.

## 重建 · Rebuild

```sh
python examples/plates/build.py
python -m pip install -r requirements.txt
python examples/overlap/build_figure.py
python examples/deadline/build_figure.py
```

前一条只需要 Python 标准库，在 `build/plates/` 下重建点阵、空间分组和封面。封面用解析函数绘制多层截面，橙色标出其中一条。其余两个例子分别写入 `build/overlap/` 和 `build/deadline/`。PondScope 的独立导出方法见本页第一组。

Keep hand edits outside the generated output folders. [Print and page checks](examples.md) cover the next steps.
