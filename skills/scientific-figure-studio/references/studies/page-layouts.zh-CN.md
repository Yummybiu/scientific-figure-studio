# 从正式论文学习图、表与正文怎样相处

这次有意选择了九篇不同读法的论文，覆盖计算机视觉、机器学习、可视化、系统与自然语言处理，年份从 2003 到 2024。这是定向样本。样本支持讨论某种处理怎样服务某个问题，不能估计某个会议的主流字体、配色比例，或凭外观鉴定谁使用了 AI。

## 用图回答结构和趋势，用表回答精确的对照

先尝试指着材料完成一个动作。例如，看见目标边缘从哪里开始分错，找出速度上升对应精度如何变化，或者查同一训练条件下两种模型的确切耗时。第一个动作需要真实图像和同坐标局部；第二个适合共享坐标的点或曲线；第三个往往用分组表头和同单位数列更快。图和表并用时，可以让图揭示现象、让表保留核查条件和精确值。若两者只是重复同一串数字，就把版面留给更难读的证据。

**先决定要占多宽。** 六组照片与深度图在首页跨栏，凭同行同列就能配对。单张速度–精度图则可和摘要并排，方法名直接靠近点。单栏、通栏、上下穿插各有适用场景；将图先放入目标版心，再决定子图数、长宽与标注层级。[Depth Anything 图 1](https://openaccess.thecvf.com/content/CVPR2024/papers/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.pdf#page=1) · [LightGlue 图 1](https://openaccess.thecvf.com/content/ICCV2023/papers/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.pdf#page=1)

## 字体先分职责，再量字号

- **正文与图表题**先从目标期刊或会议的当年模板出发。例如 ICML 2025 模板要求主文 10 pt Times、图题在下、表题在上，且要求把图的总标题放在图形文件外。图内仍可保留坐标轴名、实验条件和必要的面板标识。《Lost in the Middle》的成稿把表 1 的题放在表下，直接把该位置移植到 ICML 就会违背那一版模板。[ICML 2025 正式模板，第 1、3–4 页](https://media.icml.cc/Conferences/ICML2025/Styles/example_paper.pdf) · [TACL 成稿，第 5 页](https://aclanthology.org/2024.tacl-1.9.pdf#page=5)
- **图内文字**可以和正文同族，也可以换用无衬线体。HQ-SAM 的 Image Encoder 用 Times-Roman，AOST 的 CFBI 行标用 Calibri。选择取决于字号、背景和查找任务。先按最终置入宽度检查最小字，再决定能否沿用。可缩放矢量图置入页面后，字号随宽度等比变化；例如 180 mm 原稿中的 8 pt 字，缩到 90 mm 就约为 4 pt。[HQ-SAM 图 3](https://proceedings.neurips.cc/paper_files/paper/2023/file/5f828e38160f31935cfe9f67503ad17c-Paper-Conference.pdf#page=4) · [AOST 作者稿图 8](https://arxiv.org/pdf/2203.11442v8#page=9)
- **表内数值**优先服务纵向比较。相同指标统一单位、方向和可辩护的小数位，用数字列的对齐、列组、字重建立层次。粗体可标最优，也可标新模型名称或一个方法组，意义写在表题或表注里。若必须辨认第三名且缩小后斜体太弱，可只突出与论文判断直接相关的次序，把完整数值保留给读者。[Depth Anything 表 6](https://openaccess.thecvf.com/content/CVPR2024/papers/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.pdf#page=7) · [ViT-22B 表 1](https://proceedings.mlr.press/v202/dehghani23a/dehghani23a.pdf#page=3)

## 颜色和线条怎样增加信息

先给每种视觉标记指定含义。对象身份可跨照片沿用颜色，连续量需要可解释的顺序和尺度，二元条件可用线型，异常区域可用一块有边界的高亮。图注、正文交叉引用及链接的颜色单独记录。把整页所有颜色做成调色板，会把绿色引用编号也误当成模型配色。

HQ-SAM 的浅底只覆盖模型分区。LightGlue 的红色贯穿本方法，点形和线型再分配置。GFS 的黑白曲线就地写明含义。EuroVis 的蓝点统一代表一个图样本，表中的浅蓝底和星号分别表达最大中位数与统计检验。若一种强调色已经有含义，就逐处检查是否把它借给了无关的行名、标签或装饰底纹。[HQ-SAM 图 3](https://proceedings.neurips.cc/paper_files/paper/2023/file/5f828e38160f31935cfe9f67503ad17c-Paper-Conference.pdf#page=4) · [GFS 图 3](https://storage.googleapis.com/gweb-research2023-media/pubtools/4446.pdf#page=12) · [EuroVis 表 2 与图 2](https://diglib.eg.org/bitstream/handle/10.1111/cgf15077/v43i3_02_cgf15077.pdf#page=5)

## 将模板感定位到一个具体问题

1. **把画布放回正文。** 如果第一眼只能看到一个比正文大得多的口号，而结论靠角落里的字来解释，试着把总标题的职责交给 caption。把释放的空间给样本、尺度或差异。如果图本身承担封面或独立展示用途，则重新评估大标题的价值。
2. **检查每块区域的必要性。** 问这个边框、底色、徽标、箭头究竟圈住哪组数据、区分什么条件、或表示哪个真实操作。能说出含义就保留；若它只重复标题，用位置、邻近、留白或共同基线试排。模型确实有边界时，框也可以是必要证据。
3. **检查表格有没有替读者省力。** 给出一个可实际回答的问题，如“在固定特征提取器时，耗时下降伴随多少精度变化”。亲自在表中走一遍。跨组跳列、数值精度无端变化或图例要求记住多重排名时，优先重排表头和行组。
4. **最后拿掉颜色看一次。** 理想的校验结果是关键身份仍能靠位置、形状或直标找回。若某些身份只靠色彩区分，就按读者任务决定是否加冗余。例如红绿编码归一化设置、线型又已经编码网络层，后者不能自动补救前者。

## 原论文与核验位置

下列页码从 PDF 第一页起算。字体、字号只针对指定对象，PDF 中以页面用户空间的 pt 计，四舍五入。遇到转曲或嵌入位图，只记录可确认的字类外观或直接标为无法确认。整个 PDF 的字体清单不能证明某张图用了哪种字体。AOST 测量的是作者公开稿，GFS 使用作者机构发布的会议论文 PDF。

| 论文与来源版本 | 图的位置 | 表的位置 | 可直接核查的排印现象 |
|---|---|---|---|
| [Depth Anything](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.html) · CVPR · 2024 | [Fig. 1 · p.1](https://openaccess.thecvf.com/content/CVPR2024/papers/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.pdf#page=1) | [Table 6 · p.7](https://openaccess.thecvf.com/content/CVPR2024/papers/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.pdf#page=7) | 图 1 图体本身无字，是一张位图。图注约 8.9 pt；正文约 9.9 pt；表 6 数字约 8.97 pt，用 Nimbus Roman 的正、粗、斜体。 |
| [AOST](https://doi.org/10.1109/TPAMI.2024.3383592) · TPAMI · 2024 | [Fig. 8 · p.9](https://arxiv.org/pdf/2203.11442v8#page=9) | [Table 2 · p.10](https://arxiv.org/pdf/2203.11442v8#page=10) | 图内 CFBI、DAVIS 2017 为 Calibri 9.54 pt。表内 Seen 为 URWPalladioL-Roma 8.00 pt，正文、图注样字同系 9.50 pt。 |
| [HQ-SAM](https://proceedings.neurips.cc/paper_files/paper/2023/hash/5f828e38160f31935cfe9f67503ad17c-Abstract-Conference.html) · NeurIPS · 2023 | [Fig. 3 · p.4](https://proceedings.neurips.cc/paper_files/paper/2023/file/5f828e38160f31935cfe9f67503ad17c-Paper-Conference.pdf#page=4) | [Table 1 · p.6](https://proceedings.neurips.cc/paper_files/paper/2023/file/5f828e38160f31935cfe9f67503ad17c-Paper-Conference.pdf#page=6) | Image Encoder 为 Times-Roman 7.79 pt，HQ-Output 为 Times-Bold 7.58 pt。正文约 10 pt，表 1 单元格约 8.97 pt。 |
| [LightGlue](https://openaccess.thecvf.com/content/ICCV2023/html/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.html) · ICCV · 2023 | [Fig. 1 · p.1](https://openaccess.thecvf.com/content/ICCV2023/papers/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.pdf#page=1) | [Table 2 · p.7](https://openaccess.thecvf.com/content/ICCV2023/papers/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.pdf#page=7) | 图内轴名用 DejaVuSans 10.08 pt，刻度约 6.72 pt。表格为 Nimbus Roman 约 7.97 pt，表题约 9 pt，正文样字约 10 pt。 |
| [ViT-22B](https://proceedings.mlr.press/v202/dehghani23a.html) · ICML · 2023 | [Fig. 1 · p.2](https://proceedings.mlr.press/v202/dehghani23a/dehghani23a.pdf#page=2) | [Table 1 · p.3](https://proceedings.mlr.press/v202/dehghani23a/dehghani23a.pdf#page=3) | 图中 steps 为 DejaVuSans 5.01 pt，刻度约 4.59 pt。同页图 2 的 Attention 为 Roboto-Light 7.81 pt。表 1 参数数字约 9.96 pt。 |
| [Viewpoint-Based 3D Graph Drawing](https://onlinelibrary.wiley.com/doi/10.1111/cgf.15077) · EuroVis / CGF · 2024 | [Fig. 2 · p.6](https://diglib.eg.org/bitstream/handle/10.1111/cgf15077/v43i3_02_cgf15077.pdf#page=6) | [Table 2 · p.5](https://diglib.eg.org/bitstream/handle/10.1111/cgf15077/v43i3_02_cgf15077.pdf#page=5) | 图内方法名 PivotMDS 为 CMTT12 6.72 pt，纵轴刻度数字嵌在位图。表内数字与列名样字约 5.38 pt；图注约 8.9 pt。 |
| [The Google File System](https://research.google/pubs/the-google-file-system/) · SOSP · 2003 | [Fig. 3 · p.12](https://storage.googleapis.com/gweb-research2023-media/pubtools/4446.pdf#page=12) | [Table 3 · p.12](https://storage.googleapis.com/gweb-research2023-media/pubtools/4446.pdf#page=12) | 轴与曲线旁的直标为 Times-Roman 约 7.77–8.00 pt。表内 CMR8 7.97 pt，表下标题 CMBX9 8.97 pt，正文 CMR9 8.97 pt。 |
| [Spanner](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett) · OSDI · 2012 | [Fig. 5 · p.10](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-16.pdf#page=10) | [Table 4 · p.10](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-16.pdf#page=10) | 图 5 轴名 Times-Bold 9.75 pt，刻度与图例 Times-Roman 8.77 pt。表 4 的数字、表题说明约 8.97 pt，正文 NimbusRomNo9L-Regu 9.96 pt。 |
| [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) · TACL · 2024 | [Fig. 5 · p.5](https://aclanthology.org/2024.tacl-1.9.pdf#page=5) | [Table 1 · p.5](https://aclanthology.org/2024.tacl-1.9.pdf#page=5) | 图 5 内的字已转曲，公开 PDF 无法确认其字体。图注 NimbusRomNo9L-Regu 10 pt；表 1 的数字、表题及正文样字约 11 pt。 |
