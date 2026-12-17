<p align="center"><img src="docs/assets/studio.svg" width="100%" alt="Scientific Figure Studio · 科研绘图工作室"></p>

<p align="center">
  <a href="README.en.md">English</a> &nbsp;·&nbsp; <a href="docs/gallery.md"><strong>作品集</strong></a> &nbsp;·&nbsp; <a href="#安装">安装</a> &nbsp;·&nbsp; <a href="docs/examples.md">复现</a> &nbsp;·&nbsp; <a href="docs/validation.md">验证</a>
</p>

把论文目录交给 Codex，试着说一句话。

> 用 $scientific-figure-studio 完成 Figure 3。

它会沿着正文和图注找到原始数据，先想清读者应该看出什么，再构图、绘制并按论文栏宽检查。你可以继续改动矢量母版，也可以让它把图放进论文副本，编译后检查整页。

## 同一尾锦鲤，慢四帧会差多少？

<a href="https://yummybiu.github.io/pondscope/?lang=zh"><img width="47.9%" src="docs/assets/pond.png" alt="原创锦鲤和睡莲的程序绘图，点击进入交互实验"></a> <a href="docs/assets/lag.svg"><img width="50.5%" src="docs/assets/lag.svg" alt="同一窗口对齐两帧可见掩码，比较像素交集与整圈的 IoU 曲线"></a>

鱼尾已经离开了那片水面，旧轮廓却还在。把两帧放到同一个坐标系里，浅蓝色和橙色便分别标出了多算和漏算的部分。试试把时间轴停在第 41 帧，开关睡莲遮挡。

**[进入 PondScope ↗](https://yummybiu.github.io/pondscope/?lang=zh)** &nbsp;·&nbsp; [矢量图](docs/assets/lag.svg) &nbsp;·&nbsp; [源码](https://github.com/Yummybiu/pondscope/blob/92ad64635d09cd2e279f5b20eb466fae6525ea77/figure.js)

## 转角只差约一度，点阵为什么变了？

<a href="docs/assets/divergence.svg"><img width="100%" src="docs/assets/divergence.svg" alt="同样的 521 个点，依次转动一圈的 5/13、黄金角、8/21，排列分别出现十三条射线、密集铺展和二十一条射线"></a>

三幅图使用同样的半径序列，彼此只差每步旋转的角度。左图第 13 次旋转后回到原方向，右图要 21 次。中间取黄金角，转多少整步都不会精确回到原方向。[重建点阵](examples/plates/build.py)

## 一个输出位置，四个输入块

<a href="docs/assets/patches.svg"><img width="100%" src="docs/assets/patches.svg" alt="4 × 4 输入网格中 2、3、6、7 共同组成右上角一组，汇入 2 × 2 输出网格的位置 1"></a>

顺着高亮块看，右上角的输入编号是 **2、3、6、7**。一次跨行就能看清，空间上相邻的四块在序列里并不连续。[查看编号规则](skills/scientific-figure-studio/references/cases/spatial-merge.md)

<details>
<summary><strong>再看两组可改数据的样例</strong> &nbsp;·&nbsp; 像素误差与调度时间</summary>

[![两个模型各漏掉六格，配准后只有两处共同漏分](skills/scientific-figure-studio/references/cases/overlap.svg)](examples/overlap/build_figure.py)

两个预测各漏掉 6 格，只有 2 格重合。试着改一格[输入网格](examples/overlap/cells.txt)，看看交集怎样变化。

<p align="center"><a href="examples/deadline/build_figure.py"><img src="skills/scientific-figure-studio/references/cases/deadline.svg" width="510" alt="按每个请求各自的截止时间对齐，比较两种调度结果"></a></p>

B 准时完成了更多请求，r1 和 r5 却更晚。把[调度日志](examples/deadline/requests.csv)中 r1 的 B 完成时刻从 7 改成 4，就能检查图和图注是否一起更新。

</details>

五组作品均取自原创程序、数学构造或合成样例。[作品说明](docs/gallery.md)记录了每张图的来源、复现步骤和读图要点。

## 安装

在 Python 3.10 或更新版本的环境下运行

```sh
git clone https://github.com/Yummybiu/scientific-figure-studio.git
cd scientific-figure-studio
python tools/install.py
```

安装器只复制 [Skill 目录](skills/scientific-figure-studio/)，目标是 `$CODEX_HOME/skills`，未设置时使用 `~/.codex/skills`。遇到同名目录会停止。安装后新开 Codex 会话，使用 `$scientific-figure-studio`。离线安装包可用 `python tools/install.py --zip studio.zip` 生成。

## 先出一张图

```sh
python -m pip install -r requirements.txt
python examples/deadline/build_figure.py
```

在 `build/deadline/` 查看 SVG、印刷 PDF、从 PDF 渲染的 PNG 和英文图注。这个例子用 Python 就能完成。

| 任务 | 工作方式 |
| --- | --- |
| 从证据到构图 | 在[设计阶段](skills/scientific-figure-studio/references/design-direction.md)确认比较对象、数据来源和目标栏宽 |
| 继续精修 | 用 [Inkscape](skills/scientific-figure-studio/scripts/export_inkscape.py) 导出 PDF 与 PNG，或在安装了 Illustrator 的 Windows 上[另存 AI 并重开检查](skills/scientific-figure-studio/scripts/export_illustrator.ps1) |
| 检查成稿 | [同栏宽并排校样](skills/scientific-figure-studio/scripts/compare_at_width.py)，再[核对尺寸与文件依赖](skills/scientific-figure-studio/scripts/check_delivery.py) |
| 放进论文 | 在论文副本里[编译并检查整页](docs/examples.md)，核对图注、引用和分页 |

如果原始结果有多种解释，作者需要确定采用哪一种。对外展示前，也请逐项确认素材来源和使用范围。

[工作流](skills/scientific-figure-studio/references/workflow.zh-CN.md) · [调用示例](skills/scientific-figure-studio/references/handoff.zh-CN.md) · [矢量精修](skills/scientific-figure-studio/references/vector-practice.zh-CN.md) · [研究笔记](skills/scientific-figure-studio/references/studies/index.md) · [SKILL.md](skills/scientific-figure-studio/SKILL.md)
