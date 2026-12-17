# 科研插画怎样从草图走到可编辑成稿

调研日期为 2026-11-23。下面用作者制作复盘、插画部门的服务指南、带下载文件的复现教程和出版方现行条款回答四个问题：什么改变构图、谁校正细节、怎样保留真实数据、哪类成品可用于投稿。采用定向检索；工具教程说明可行路径，个人创作复盘说明这件作品经历过什么，两者都没有比较哪种软件能稳定产出更美的图。

## 画面怎样获得辨识度

**一条由同一个对象产生的运动方向，可以撑起一张海报。** Violet Frances 在《科学美国人》量子计算封面的复盘中公开了初稿、总监重排和成品。第一稿把历史封面放进三维折射场，作者记录了这版未通过。后来她从多个角度渲染芯片，在 Photoshop 合成，加入可辨认的量子比特。总监去掉拿芯片的手，整理弧形运动方向，同时保留密集线条和棱镜色彩。作者另用 Swift 卫星模型的 70 张渲染帧合成静帧。这里能确定 Photoshop 和三维流程，页面没有指明三维软件品牌。该网站单图地址在本轮工具里超时，以上过程和细节依据作者对各稿的文字说明。两例都是编辑插画；70 帧是设计的动画序列，不能用来推断真实卫星轨迹。[Frances 的全过程](https://www.violetfrances.com/casestudies/scientific-american-1)

**在本工作室可试的画法。** 把一组姿态、相机位姿或轮廓按时间叠放，先保留共同的参照物。密线区、留白、重叠和大轮廓都从同一个对象的变化中得到。若照片来自移动相机，注明是图像平面，或先用项目认可的变换配准；否则叠影会把相机移动暗示成主体的运动。对预算变化或层深变化也可以试相同思路，但只有在对象跨步身份真实存在时才连线。这个判断是我们从案例推演出的用法。

**先选择比较方式，再进入细画。** 图编 Jen Christiansen 在 MIT Knight Science Journalism 手册中把工作拆到概念草稿、细稿和终稿。她从原始论文和作者开始，检查已有配图漏讲什么。竞争解释可以并置，过程可以成线或成环，装置的物理结构可以直接规定版面。粗稿阶段向专家提一个真正存疑的整体问题，细稿阶段确认具体部位与标签，再检查最终渲染引入的差错。她在另一篇第一人称访问中说，通常在打印稿的页边用铅笔起草，日常使用 Illustrator、Photoshop、InDesign 和 Acrobat。访问是 2017 年的日常工具记录，不能据此替某篇图认定软件。对 Agent 来说，可以把“这一箭头究竟代表数据流还是只代表同一时刻”留给机制检查，把引线和文字间距留到后面。[Christiansen 的编辑方法](https://ksjhandbook.org/illustrating-complex-science-stories/the-process-of-building-science-centric-graphics/) · [作者对工具的说明](https://usesthis.com/interviews/jen.christiansen/)

**一处修订能暴露内容缺失。** NIH Medical Arts 团队指南前两页用同一组图展示研究者的胃部与局部剖面草稿、无色专业线稿、加注修改稿和上色成图。蓝笔圈出局部并要求补入淋巴细胞，修订位置和新增对象都可定位。团队按最终物理尺寸制作，通常交 PDF 和分层 AI。这里记载了 Illustrator 的原生交付格式，并没有说每个科研项目都应采用同样栏宽或同样数量的评审。在 CV 机制图的无色草稿上，最值得圈出的常是缺失的输入支路、输出身份和对照条件。定稿时可以把色彩用于区分同一位置上的不同对象。[NIH Medical Arts 的实际修订样图，前两页](https://ors.od.nih.gov/mab/Documents/DMA-MI-guide.pdf)

**同一幅图的不同材质可以有不同来源。** Kim Brucker 说明化学教材膜结构剖面的制作：Illustrator 绘制组成单元和图解，Photoshop 处理表面与深度，Chimera 读取并选取 PDB 结构，随后在 Maya 调色和渲染。把这一做法移到 CV，实拍 RGB 来自相机或数据集，预测边界来自掩膜，示意剖层可以由设计师绘制。给三者共同位置；手绘层可借纹理与遮挡解释深度，预测边界保持来自原掩膜。原案例有工具和素材说明，没有开放足以逐像素复现的全部源文件。[Brucker 的逐层制作说明](https://kimberlybrucker.net/illustration/)

## 让精修能经受下一次数据更新

**版式先画，数据回填。** FlyRanch 项目的 FigureFirst 让 Inkscape 中带名的图窗成为 Matplotlib 坐标轴。Sam Burden 的配套练习给出 SVG 和 Notebook，重建一篇实际论文的 Fig. 3D–F；读者可移动图窗，重画时轴内内容跟随。教程注明其扩展对环境版本敏感。我们的实现可以在当前 SVG/Illustrator 文件里拿同样概念做一个局部改造：让主帧、两条曲线和放大窗各有固定 ID，用 SVG 中各自的边界生成实际坐标变换。每次从原始数据写回指定图层，让版式、引线与字体的精修得以保留。若图片移动，掩膜和裁剪引线也须从同一变换重算。这两种能力可以分别测试。[FigureFirst 项目用法](https://github.com/FlyRanch/figurefirst/blob/master/docs/basic_usage.rst) · [可以下载 SVG 与 Notebook 的复现练习](https://faculty.washington.edu/sburden/fifi/)

**如果只是调整统计图，可以把手调动作保存为代码。** Pylustrator 作者展示了拖动图轴、改刻度、改注释后生成 Matplotlib 语句的路线，文中 Fig. 2 是真实界面。生成代码可独立于编辑器运行。选格或消融图需要横移标题、统一坐标轴大小时，这条路比把整幅结果变成路径后逐个拖点更容易复核。作者没有展示任意 Illustrator 绘图对象的往返。按对象序号生成的代码遇到上游对象顺序改变，也应重验定位，这是根据其实现推得的边界。[Pylustrator 作者论文和示例](https://arxiv.org/abs/1910.00279)

## 生成层进入哪一种交付

**IEEE 期刊。** IEEE Author Center 的作者条款把 AI 生成的图、图像和代码纳入披露范围，要求在致谢中识别系统、指出文章内涉及的位置并说明使用程度。它规定披露义务；在具体 TPAMI 或其他刊物投稿时还应查看该刊自己的作者说明。团队内部的构图草稿与稿件内真正纳入的生成内容应分别记载，案例如实填写。[IEEE 期刊作者政策，Guidelines for AI-Generated Content](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/)

**Elsevier 期刊。** 现行作者政策分用途。部分解释图可用 AI 辅助，在该图图注和文章的一般披露说明中交代工具、版本和用法。曲线、热图或其他结果可视化要直接来自可验证的数据与可重现计算，方法应报告工具、版本及开发者。原始观察或实验图像的生成与修饰受到严格限制，作为研究方法本身的 AI 成像另按方法可复现地报告。通用生图工具不可制作 graphical abstract；AI 封面须事前取得编辑与出版方许可。将一张图标成“概念示意”不能代替判断它是正文解释图、摘要图还是实验数据。这是本次原网页的规则，投稿日期仍要复核。[Elsevier 的官方分类与各类披露位置](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals)

**Springer Nature 集团。** 可核验的原始数据、方法、计算输出或作者自己建立的材料可以作为 AI 辅助制图的依据。作者要保留可检查且有归属的输入，核验处理与成品，在稿件的 AI 声明中说明系统、用途和参与程度，并在相应图注明确披露。仅凭提示词合成、缺少可供独立核验依据的画面，集团政策禁止发表。将生成稿转成分层 SVG 或 AI 仍应按原制作过程判断。投稿前还须按目标刊与用途复核，例如 Nature 品牌研究期刊的封面投稿指南明确排除生成式 AI 创作的封面图。[集团的图像与披露条款](https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation) · [Nature 封面指南](https://www.nature.com/documents/Nature_covers_author_guide.pdf)
