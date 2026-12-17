<p align="center"><img src="docs/assets/studio.svg" width="100%" alt="Scientific Figure Studio"></p>

<h3 align="center">科研插画工作室 · 面向论文项目的 Codex Skill</h3>

<p align="center">
  <a href="README.en.md">English</a>　·　<a href="#安装">安装</a>　·　<a href="docs/examples.md">运行示例</a>　·　<a href="skills/scientific-figure-studio/SKILL.md">Skill 入口</a>　·　<a href="docs/validation.md">验证记录</a>
</p>

把论文项目交给 Codex，先从一句话开始

> 用 $scientific-figure-studio 完成这篇论文的 Figure 3。

工作室先读引用这张图的段落和图注，找到对应的结果文件，再决定读者要比较什么、用什么构图。它会在目标栏宽检查导出稿，交付可编辑母版、印刷 PDF、预览和图注。指定“只改图例”时，改动就限于图例。需要替换进论文时，再让它在副本里编译并核对整页。

## 两张图，各回答一个问题

**两个模型各漏掉 6 个像素，它们漏掉的是同一片吗？** 左边两幅图给出同样的计数。右图将它们逐格对齐。横线和竖线标记各自漏掉的像素，只有两处十字表示共同漏分。

<p align="center"><a href="examples/overlap/build_figure.py"><img width="100%" src="skills/scientific-figure-studio/references/cases/overlap.svg" alt="两组预测各漏掉六格，配准后可见其中两格重合"></a></p>

**更多请求准时完成，意味着每个请求都更快吗？** 对齐各自的截止时刻后，读者既能数出准时完成的请求，也能沿一行看出谁变慢了。B 让五个请求准时完成，但 r1 和 r5 都比原来更晚，只有 r1 因此错过了截止时间。

<p align="center"><a href="examples/deadline/build_figure.py"><img src="skills/scientific-figure-studio/references/cases/deadline.svg" width="510" alt="六条请求的完成时间减去截止时间，A 准时三次，B 准时五次"></a></p>

两个例子均使用合成数据。可以从[像素网格](examples/overlap/cells.txt)或[调度日志](examples/deadline/requests.csv)重建图形，也可以改动一个观测，检查图上的标记和结论是否随之更新。

## 安装

克隆仓库后，在根目录运行安装脚本。脚本使用 Python 3.10 或更新版本的标准库，遇到同名目录会停止，保留已有安装。

```sh
git clone https://github.com/Yummybiu/scientific-figure-studio.git
cd scientific-figure-studio
python tools/install.py
```

默认安装到 `$CODEX_HOME/skills`，未设置时使用 `~/.codex/skills`。也可以把 [scientific-figure-studio](skills/scientific-figure-studio/) 整个子目录复制到技能目录。安装后在新会话里使用 `$scientific-figure-studio`。如需离线转交，可运行 `python tools/install.py --zip studio.zip`，压缩包只包含 Skill。

## 试跑第一张图

在仓库根目录使用独立 Python 环境运行

```sh
python -m pip install -r requirements.txt
python examples/deadline/build_figure.py
python skills/scientific-figure-studio/scripts/check_delivery.py --pdf build/deadline/figure.pdf --png build/deadline/preview.png --svg build/deadline/figure.svg --width-mm 88
```

打开 `build/deadline/`，可以看到 SVG、PDF、由 PDF 渲染出的 PNG 和自动生成的英文图注。这个例子无需安装图形编辑器。需要对接其他工具时，参考[同栏宽校样与整页编译](docs/examples.md)。

## 选择适合当前任务的工具

| 任务 | 工作方式 |
| --- | --- |
| 从数据出图 | 读取表格、数组或日志，用 Python 建立坐标、图形和计算结果的对应关系 |
| 编辑与导出 | 保留可分组的 SVG，用 [Inkscape](skills/scientific-figure-studio/scripts/export_inkscape.py) 导出 PDF 和 PNG |
| 交接给插画师 | 在安装了 Illustrator 的 Windows 上[另存 AI 并重开](skills/scientific-figure-studio/scripts/export_illustrator.ps1)，检查文字、路径、字体与图片链接 |
| 比较草稿 | [按同一栏宽排两份 PDF](skills/scientific-figure-studio/scripts/compare_at_width.py)，在实际印刷尺寸判断修改效果 |
| 核对论文页面 | 使用项目自己的编译命令，核查图注、交叉引用、换页和相邻内容 |

处理在投论文时，原始材料留在项目内，演示使用合成样例。若两份结果对应不同实验，Skill 会先找出处，再请作者确定无法从项目里判断的部分。最终科学结论、素材使用权和审美取舍由作者确认。

[中文工作流](skills/scientific-figure-studio/references/workflow.zh-CN.md) · [更多调用方式](skills/scientific-figure-studio/references/handoff.zh-CN.md) · [矢量精修](skills/scientific-figure-studio/references/vector-practice.zh-CN.md) · [研究笔记](skills/scientific-figure-studio/references/studies/index.md)
