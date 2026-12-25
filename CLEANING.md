# 数据清洗报告 · CLEANING

本文件记录 `data/pta.json` 从 Zotero 原始条目到索引条目的全部处理动作，供复核与回滚。
原始数据缓存于 `data/raw/zotero-items.json`（不入版本库），Zotero 端**未做任何修改**。

## 一、总量

| 项目 | 数量 |
|---|---|
| Zotero 条目总数（TTD 分类，含 11 个子集） | 172 |
| 剔除非文献条目 | 2 |
| 合并重复版本 | 9 组（净减 9 条） |
| 进入索引 | **161** |
| 其中核心 core | 146 |
| 其中背景 bg | 15 |

## 二、剔除的 2 条非文献条目

| Zotero key | 类型 | 说明 |
|---|---|---|
| `W9LGHKLM` | attachment | NSF NeTS 申请书 PDF，非公开发表文献 |
| `9ILSMSF6` | webpage | IEEE Xplore 网页快照，与 `6U2WF2RS` 为同一篇论文 |

## 三、合并的 9 组重复

判定原则：**同 DOI**、**题名近完全相同且无实质词元差异**、**预印本并入正式版**三种情形自动合并；
其余涉及判断的合并一律写入 `data/overrides.yml` 的 `merge_into`，可随时撤销。合并优先级为期刊 > 会议 > 预印本。

| 保留 | 并入 | 判据 |
|---|---|---|
| `QCXHG6NG` IEEE JSSC 2023 | `8K28LS4B` IEEE RFIC 2022 | 同 5 作者，期刊版延时范围扩展至 2.55–448.6 ns |
| `A9T8N2I4` IEEE TWC 2025 | `DX6L4SJH` Asilomar 2021 | 同 4 作者，会议版为期刊版前身 |
| `JYMBSBJX` IEEE TWC 2026 | `YARFZZV6` 2025 | 同 4 作者，标题仅差 “With Single RF Chain” |
| `5RRIJ39E` IEEE WCL 2025 | `LLMKRKKY` 2025 | 同 3 作者，同一工作的另一版本 |
| `JR4UU2T8` IEEE CAS Mag. 2022 | `GIG5XYS4` 2022 | 后者仅著录 “Lin” 一人，为残缺条目 |
| `UZUPWP7Z` IEEE GLOBECOM 2023 | `DSLXUFRN` arXiv 2023 | 同 4 作者，副标题由 Data Communication 改为 Wideband Beam Training |
| `6P9QS556` IEEE JSAC 2025 | `L8BP3VJ5` arXiv 2024 | 预印本并入正式版（自动） |
| `JSDZETMC` IEEE INFOCOM 2023 | `7ZJGZBXN` arXiv 2023 | 预印本并入正式版（自动） |
| `3UKE33JC` IEEE JSSC 2022 | `QXYDV32Z` IEEE ESSCIRC 2021 | 同组同第一作者（Chung-Ching Lin），同为 4 阵元 800 MHz 带宽 TTD 空间信号处理器 |

**未合并但曾在候选队列中的一对**：`A9T8N2I4`（Fast **3D** Beam Training，TWC 2025）与 `IZ7HJDN2`
（Fast Beam Training，TCAS-I 2021），题名相似度 0.99，但 “3D” 一词构成实质差异，判为两篇不同工作。
此类判据已写入 `tools/build_data.py` 的 `content_differs()`：相似度达阈值但存在实质词元差异时**不自动合并**，
只进入候选队列。

## 四、范围降级（保留条目，标为 bg，不计入核心统计）

| Zotero key | 编号 | 理由 |
|---|---|---|
| `W8EWGRP6` | T004 | 10-bit 40 GS/s ADC，属后端器件背景 |
| `3VVXLCI9` | T008 | 28 GHz 纯相移相控阵收发机，作对照 |
| `HL57MZVR` | T012 | 39 GHz 相控阵收发机 IC，非 TTD 本体 |
| `T4DADLYS` | T027 | 140 GHz 全数字波束赋形链路演示 |
| `ZWVIG9G2` | T131 | 1-bit 时间调制阵 FMCW 雷达，机制不同 |
| `62TNZDU2` | T003 | 光上变频空间相干馈电网络，面向波束域 MIMO，摘要未涉及时延器件 |
| `7BKS7WDP` | T099 | 6G 先进收发机教程性综述（近场／超大规模 MIMO／相时阵），非器件本体 |
| `SLFFSPQW` | T127 | 时间调制非互易**移相器**阵，机制是相位而非时延 |
| 另有 7 条 | — | 太赫兹综述、传播测量与路径损耗模型等，规则自动判为 bg |

## 五、器件层实现方式逐条核定（32 条）

2026-11-29 逐条读过题名与摘要后重判。**判据只取原文可判读的机理**：摘要未披露者记「待核」，
不按期刊名或领域常识推测；一类工作只记其延时真正成型的环节（例如开关线负责选路、全通网络提供群延时，
两者同记；把延时放在基带完成的数字阵，不记射频延时线）。

当日唯一遗留的两条「待核」（T072、T152）已于同日晚间调阅正文（IEEE CICC 2024 全文、Sci. China Inf. Sci. 2026 全文）
补录，结果见下表，数据层对应 `verified: full`，指标不再标 †。

判定中纠正的典型误标：

| 条目 | 原判 | 改判 | 依据 |
|---|---|---|---|
| T046 `9MJDUG5W` | 开关电容 + 开关线 + LC | LC 交换/全通 | 原文明确以交换电感取代开关电容，并可高 RF 工作、更宽瞬时带宽 |
| T123 `XALFVXN7` | 开关线 + 光子 | 光子 | 论文主旨即“取消延时线”，用频率梳＋频率分集阵，无开关线 |
| T146 `8GVFMT43` | 开关线 + LC | LC 交换/全通 | 题名中的 delay-line 是器件统称，结构为 8 路径 LPTV 开关 LC |
| T025 `LRKBZ5SB` | 开关电容 + 慢波线 | 开关电容 | 慢波线是文中对比对象，非本工作实现 |
| T049 `WCB58VGD`、T080 `LC2DTSYZ` | 开关线/超表面 | 超表面＋天线级 | 延时由透射阵单元内的带状线长度设定，属天线级成型 |

| 编号 | Zotero | 年份 | 实现方式 | 已录指标 | 判据（原文依据） |
|---|---|---|---|---|---|
| T002 | `2N6W4TWI` | 2016 | 光子 | — | 高色散补偿光纤（HDCF，−1020 ps/nm/km）配波长调谐激光器实现光真时延；−22°~+29° 扫描 @5.9/12.7/17 GHz |
| T003 (bg) | `62TNZDU2` | 2017 | — | — | 光上变频、空间相干相控阵馈电网络，面向波束域 MIMO；摘要未涉及时延器件，降为背景 |
| T004 (bg) | `W8EWGRP6` | 2018 | — | 10 bit | 10-bit 40 GS/s ADC，属相时阵后端器件背景，非 TTD 本体 |
| T005 | `RGM993PB` | 2018 | 开关线 + 慢波/人工线 | 508 ps；SiGe | 508 ps 延时 + 31.5 dB 幅度控制；延时支路由人工传输线（ATL）与开关选路构成，ATL 用于补偿开关插损随频率的变化 |
| T007 | `5ZYWX5M7` | 2019 | 基带数字 | — | 基带真时延数字波束赋形 IC，1 GHz、16 阵元、四波束；非射频延时线，故记为基带数字延时 |
| T008 (bg) | `3VVXLCI9` | 2019 | — | — | 28 GHz CMOS 相控阵收发机，纯相移架构，作为对照背景 |
| T009 | `CU45R7JS` | 2019 | 基带数字 | — | 基带离散时间延时补偿，用以增强传统相移/混合波束赋形；论文论证其在高动态范围下比全 TTD 数字阵更省能 |
| T012 (bg) | `HL57MZVR` | 2020 | — | — | 39 GHz 16 通道相控阵收发机 IC，5G NR 基站，非 TTD 本体 |
| T014 | `RA7VMW5G` | 2020 | 漏波 | — | 全息漏波天线，30 GHz 中心、22.6% 相对带宽，频率扫描实现等效时延 |
| T021 | `6RT94ZXQ` | 2020 | 漏波 | — | 单天线漏波波束随频率偏转，用于节点与环境移动追踪；无摘要，按题名与出处判定 |
| T022 | `ZES75U7M` | 2020 | 开关线 + LC 交换/全通 | 68.5 ps；4 bit；CMOS | 4 位开关线拓扑，延时单元为耦合/非耦合全通网络（CAPN/NCAPN）——开关线负责选路、LC 全通网络提供群延时 |
| T025 | `LRKBZ5SB` | 2021 | 开关电容 | — | 多相时钟开关电容网络实现超越延时-带宽积的片上大延时；原标注的慢波线实为文中对比对象，已删 |
| T035 | `MG49YZU7` | 2021 | 漏波 | 360–400 GHz | 双端口 CIW 漏波天线把频率映射到空间，360–400 GHz 单次定位多节点 |
| T041 | `HY8VF5HF` | 2022 | 光子 | — | 光子真时延器件的综述（IEEE Access，按维护者口径保留但不作代表性论著引用） |
| T046 | `9MJDUG5W` | 2022 | LC 交换/全通 | CMOS 65 nm | 交换电感-电容（commutated-LC）LPTV 延时电路；作者明确指出其与开关电容方案的区别在于引入电感这一自由度，故不记开关电容 |
| T047 | `3UKE33JC` | 2022 | 基带数字 | 4 阵元 | 离散时间延时补偿时钟支撑 800 MHz 带宽；四阵元 TTD 空间信号处理器，兼做彩虹式快速波束训练 |
| T049 | `WCB58VGD` | 2022 | 超表面/透射阵 + 天线级 | 400 阵元 | 透射阵单元用带状线长度设定延时（最长 2.5λ0），20×20 阵面；延时在天线单元内成型，记天线级 |
| T060 | `QCXHG6NG` | 2023 | 开关电容 | 2550–448600 ps | 时间交织多级开关电容（TIMS-SC），0.2–2 GHz、2.55–448.6 ns、330 ns/mm²；RFIC 2022 会议版的期刊扩展版 |
| T066 | `RV5IRWNK` | 2024 | 变长线 | 125 ps；3 bit；0.85 mm²；CMOS 40 nm | 伸缩线（trombone）结构，3 位、125 ps，版图 1.6×0.53 mm²；驱动 1024 阵元相时混合阵 |
| T071 | `HR2TR6NY` | 2024 | 变长线 | — | 反射式结构，用 3D 可变 TTD 反射器改变波导到地的路径长度，在亚波长尺寸内实现准真时延（Nature 627: 88–94） |
| T072 | `6UD7LY7I` | 2024 | 开关电容 | 120 ps；步进 4 ps；12.5 mm²；CMOS 45 nm SOI | 已核全文（Fig. 3）：TTD 链 4 级级联，每级为 Gm-C 有源全通滤波 + 开关电容阵列，另设逐级旁路开关与工艺校准支路；每通道 I/Q 两条中频链各一套，全阵 8 套；延时落在 1–12 GHz 中频域，射频域由 5 位矢量调制器在 LO 上相移，故为相时联合阵；管芯 3.8×3.3 mm²、25–32 GHz、4 阵元双向收发 |
| T080 | `LC2DTSYZ` | 2024 | 超表面/透射阵 + 天线级 | — | 磁电偶极子 + 带状线延时的透射阵单元，相位覆盖 1200°；延时在单元内由线长设定 |
| T099 (bg) | `7BKS7WDP` | 2025 | — | — | 6G 先进收发机技术教程性综述（近场、超大规模 MIMO、相时阵），非器件本体，降为背景 |
| T113 | `XNNKLQYN` | 2025 | 慢波/人工线 | 378 ps；步进 6 ps；6 bit；2.7 mm²；SiGe BiCMOS 0.13 µm | 人工传输线（ATL）延时单元，6 位、6 ps 步进、378 ps 最大延时，芯片 3×0.9 mm²、141.6 ps/mm² |
| T115 | `AC2QRZE7` | 2025 | 光子 | — | 光子集成光真时延 Blass 矩阵，Ku 段同时合成五个无斜视波束，兼做雷达感知与通信 |
| T123 | `XALFVXN7` | 2025 | 光子 | — | 频率梳 + 频率分集阵 + 光子混频，明确取消延时线；原标注的开关线系关键词误命中 |
| T128 | `PI5WXD4J` | 2025 | 光子 | 310.84 ps；步进 4.93 ps | 硅基 8 通道集成可调光真时延线（OTTDL），单通道 310.84 ps、4.93 ps 步进、状态切换 60 ns；全连接多波束网络 |
| T127 (bg) | `SLFFSPQW` | 2025 | — | — | 时间调制非互易移相器实现收发解耦扫描；机制是相位而非时延，降为背景 |
| T146 | `8GVFMT43` | 2026 | LC 交换/全通 | 200–1100 ps；CMOS 65 nm | LPTV 开关 LC 延时线，把 8 路径滤波器的谐波峰拼接成宽带通带，电感用于扩展带宽而非储能；题名含 delay-line 但并非开关线拓扑 |
| T147 | `ZHS5LC6G` | 2026 | 开关线 | 500 ps | 选路式（path-selecting）TTD，标题 half-nanosecond 即约 500 ps；T 型线圈峰值电感做增益补偿 |
| T152 | `XSEUTXNT` | 2026 | 开关线 | 1000 ps；步进 8 ps；7 bit；13.4 mm²；0.8 W；CMOS 65 nm | 已核全文（Fig. 8）：TTD 芯片为选路式（path-selecting）开关线拓扑，65 nm 体硅、3.3 V、最大 0.8 W、封装 2.6×5.15 mm²；5–34 GHz 内 1 ns 延时、7 位（步进 8 ps），10.7–12.7 GHz 群时延 RMS 误差 <2.5 ps，系作者前作 TCAS-I 2025 线延迟时的改进版；4 颗芯片各馈 1 块 16×16 Ku 子阵，子阵内移相器以同步相位偏置补偿 TTD 量化残差（11.7 GHz 处 8 ps 折合 33.7°） |
| T157 | `IXY4YQN5` | 2026 | 变长线 + LC 交换/全通 + 慢波/人工线 | 52.8 ps；步进 4.8 ps；0.14 mm²；CMOS 65 nm | 混合型：反射式 TTD + 两级全通网络（APN）TTD + 慢波传输线提面积效率；21–31 GHz、52.8 ps、4.8 ps 步进 |

汇总：26 条核心器件条目全部有明确实现方式（最后两条 T072、T152 经查全文补录，无待核项）；5 条背景条目不参与归类。

## 六、字段覆盖情况（161 条）

| 字段 | 已填 | 待补 | 说明 |
|---|---|---|---|
| 题名／作者／年份 | 161 | 0 | 元数据完整，`parsedDate` 覆盖率 99%；MCP 显示层曾有的 29 处 `n.d.` 系显示丢失，实际仅 1 条真实缺日期 |
| DOI | 157 | 4 | 4 条为早期会议与中文刊，需手工补 |
| 出处 | 158 | 3 | 同上，Zotero 中 `publicationTitle` 为空 |
| 第一作者单位 | 161 | 0 | 148 条取自 OpenAlex（按 DOI 精确匹配，题名与条目一致率 100%），13 条无 DOI 或 OpenAlex 无机构者按首页/期刊页人工补录，见第九节 |
| 延时实现方式（器件层） | 26/26 | 0 | 已逐条读题名与摘要核定；T072、T152 另查正文补录，见第五节 |
| 器件层指标 | 17/32 | 15 | 其中 9 条有延时数值；标 **†** 者为题名或摘要原文，未与正文逐项核对 |
| 频段 | 109 | 52 | 摘要仅作“毫米波／太赫兹”定性表述时按键词归一；两处皆无则记 `na` |
| 相时结构 | 136 | 25 | 25 条为理论、传播或协议类，确属“不涉及” |
| 阵列拓扑参数（天线数／TTD 数／RF 链） | 3 | 158 | 需逐篇从系统配置表格中摘录 |

## 七、自动推断的已知局限

1. **相时结构**是归一化标签，不是原文用语。判定按题名与摘要的关键词优先级进行：
   相时联合 > 时延-相位预编码 > 准真时延 > 纯时延 > 纯相移 > 不涉及。层级判定优先取 Zotero 子集归属。
2. **频段**优先取原文频率数值并按区间归类（sub-6 < 7 GHz、厘米波 7–24、毫米波 24–100、sub-THz 100–300、THz ≥ 300），
   数值缺失时才退化为文字关键词；跨两个区间记「跨频段」。早期版本把 7–24 GHz 并入毫米波，
   会使 Ku 段 TTD 芯片被标成毫米波，已单列 `cmwave` 修正。
3. **延时实现方式**只认可区分机理的词。`delay line`、`transmission line` 这类泛词会同时命中开关线、
   变长线与慢波线，已从关键词表中移除，改由人工核定（第五节）。
4. **指标**只做逐字摘录，不做单位换算以外的加工；凡标 **†** 者均取自题名或摘要，尚未与正文核对。
5. 关键词匹配前统一去除连字符，因此 `switched-line` 与 `switched line` 等价。

## 八、双语文档与站点语言切换

标签只有一个真源：`data/taxonomy.yml`。中文、英文标签与相时结构释义（`desc` / `desc_en`）都写在该表里，
`build_data.py` 原样带入 `data/pta.json`，`build_site.py` 与页面都从那里取，不在脚本或页面里另抄一份。

- **仓库**：`build_site.py` 用同一份数据渲染两份文档——`README.md`（中文主版）与 `README.en.md`（英文版），
  两版互加语言链接，表格结构与数值完全一致，只有文案与表头不同。改数据后重跑一次即可同步，
  不要手工改其中任何一份。
- **站点**：`assets/app.js` 内置 `I18N` 词典，页头 `中文 / EN` 按钮切换；语言状态存 `localStorage`，
  也支持 `?lang=zh` / `?lang=en` 直接指定，首次访问按浏览器语言判定。切换时保留当前筛选与视图（卡片／表格）。
- **图**：`plot_figs.py` 出中英两套（`fig-*.png` 与 `fig-*-en.png`），英文版用 DejaVu Sans，不依赖 CJK 字体。

## 九、作者单位

单位不来自 Zotero（该字段为空），也不来自 Crossref（IEEE 会议论文普遍不登记）。做法如下：

1. **主源 OpenAlex**：`tools/fetch_affiliations.py` 按 DOI 批量查询 `works` 端点，一次 40 条，
   取出每条作者序列的 `institutions`（含 `display_name`、`country_code`、`type`）与
   `raw_affiliation_strings`，结果缓存到 `data/affiliations.json`。构建时不联网。
   - 157 条有 DOI，其中 154 条在 OpenAlex 命中，148 条解析出机构。
   - 命中率不足时按题名检索兜底（阈值 0.92），5 条由此补齐。
   - 同一批次内逐条比对 OpenAlex 题名与本库题名，非全等者均人工看过，故不存在张冠李戴。
2. **人工补录 `data/affiliations_manual.yml`**：13 条。包括 8 条 arXiv 预印本（OpenAlex 常无机构）、
   2 条中文刊（《遥测遥控》《电子与信息学报》）、1 条 ADI 技术文章、2 条只把单位写进脚注的会议论文
   （Samsung Research America）。每条注明依据（PDF 首页／Crossref／期刊页面）。
3. **中文校名 `data/institutions_zh.yml`**：141 家机构全部给出中文名，另设 `alias` 归并同一机构的
   不同写法（如 Embry-Riddle 两个校区、University of Tampere 与 Tampere University）。中文界面用中文名，
   英文界面用原名；查不到的机构回退原名，不臆造译名。
4. **排序与截断**：首作者所在单位在前，同组内教学机构优先于实验室与企业；卡片列前 2 家，
   余者折叠为「等 N 个单位」，鼠标悬停显示全名单。机构名自带的国别后缀（`Samsung (South Korea)`）
   在显示时剥掉，国别统一由 `taxonomy.yml` 的 `country` 表给出，避免「（美国）（美国）」。
5. 港澳台机构一律写「中国香港／中国澳门／中国台湾」。

覆盖率：161/161。`data/review.csv` 的 `affiliation` 待补项已清零。

## 十、单位维度与站点视觉

- **单位**：筛选区第七个维度，界面标签为「单位」，按**第一作者单位**归并（取 `affiliations[0].name`，即 OpenAlex 原名为稳定 key），
  中文界面显示 `disp_zh`（`data/institutions_zh.yml` 的中文校名），英文界面显示原名。全库 161 条共 76 家首单位；
  单行超过 10 家即折叠，点「更多」展开。搜索框也命中团队名——输入「清华大学」与点该单位 chip 是同一个筛选集。
  该维度不新增数据字段，完全由已有单位字段派生，改单位后重建站点即同步。
- **视觉**：全站改用上海交通大学标准色系——主色 `#c8161e`（VIS 标准色 C20 M100 Y100 K0），
  深色 `#a5121a`（校徽基色），浅底 `#fbeef0`；顶部为常驻导航（PTA 标识 + 文献清单 + GitHub + 语言切换），
  hero 区分节，统计卡与筛选区卡片化，页脚三条红色顶边。青绿色仅用于相时结构标签，与主色形成冷暖对照。
  版式参考 `Communication-Foundation-Models` 站点，但筛选区不吸顶（避免长筛选面板遮挡卡片）。
- **排序**：搜索框右侧设下拉排序控件，默认「年份（新→旧）」；另可选年份升序、编号升降序、题名／出处／单位／首作者升序。
  排序值取当前语言下的显示文本（年份取数值），同值再按编号升序兜底。卡片与表格共用 `state.sort` / `state.dir`，
  表格表头点击会同步回下拉框；两个「重置」入口均恢复默认排序并清空检索与筛选。排序不写回数据文件。

## 十一、复核入口

- `data/review.csv`：逐条列出缺失字段与待确认的推断，按 `missing` / `inferred` 两列筛选即可得到工作队列。
- `data/merges.csv`：已合并的每一组及其判据；末尾以 `PROBABLE?` 开头的是未合并的候选对。
- `data/overrides.yml`：人工覆盖层。改字段、改范围、撤销合并都在这里，重跑 `build_data.py` 即生效。
  第五节的每一条判定都对应其中一条以 Zotero key 或编号为键的记录，含 `notes` 判据。

## 十二、人工补录：Ghasempour 组论文

`data/manual_additions.yml` 是本索引的第二条入口，用于收录**不在 Zotero TTD collection、但属于本索引范围**的论文。
条目被伪装成 Zotero item 后与原始条目一起清洗、去重、编号（编号由 `data/legacy_ids.json` 按时间统一分配，如下表），`override` 字段与 `overrides.yml` 同义，
单位直接写在 `override.affiliations`，中文校名仍在 `data/institutions_zh.yml` 维护。整套流程重跑 `build_data.py` 即可复现，
不改动用户的 Zotero 库。

本次补录 7 篇 Yasaman Ghasempour（普林斯顿大学）署名的论文。检索核对了 OpenAlex 作者 A5076487874（95 篇）、
ORCID 0000-0002-4494-499X、IEEE Xplore 作者页与期刊页面。**未发现她署名的纯 TTD 器件/电路论文**；
她的相时阵工作以漏波天线与频率相关辐射为主，故按「准真时延（quasi-TTD）」收录，另收一篇纯相移对照：

| 编号 | 论文 | 出处 | 相时结构 / 实现 | 收录理由 |
| --- | --- | --- | --- | --- |
| T015 | Single-shot link discovery for terahertz wireless networks | Nat. Commun. 2020 | quasi-TTD / 漏波天线 | 频率-角度映射，单次链路发现 |
| T062 | Security and Angle-Frequency Coupling in Terahertz WLANs | IEEE/ACM ToN 2023 | quasi-TTD / 漏波天线 | 角度-频率耦合与非均匀保密容量；WiSec 2020 的期刊版 |
| T061 | Full-Duplex Beamforming in the Sub-Terahertz Regime | IEEE IRMMW-THz 2023 | quasi-TTD / 漏波天线 | 漏波频率偏转 + 碳纳米管极化选择 |
| T119 | Multiuser Localization with Leaky Wave Antennas | IEEE SPAWC 2025 | quasi-TTD / 漏波天线 | 单漏波单元频率偏转用于多用户定位 |
| T135 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | IEEE TWC 2025 | quasi-TTD / 漏波天线 | 频率选择波束 + 子带/功率联合优化 |
| T156 | WiFocus: Bandwidth-Aware Beam Focusing in Wideband Sub-Terahertz Wireless Networks | IEEE INFOCOM 2026 | phase_only / 相移对照 | 焦点偏置缓解近场波束分裂，作为时延方案对照 |
| T141 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | USNC-URSI NRSM 2026 | quasi-TTD / 超表面 | 宽带 RIS 频谱-空间签名，3–4.8 GHz 单次测角 |

去重时剔除了与 T015、T135 重复的会议版（`10.1145/3372224.3380895`、`10.1109/ICASSP48485.2024.10446735`），
以及纯近场/感知但不含频率-空间映射的论文（如 `10.1038/s41467-026-71793-2`）。DOI 与单位以 OpenAlex 为准，
会议版题名与期刊版不同时以正式发表版本为准。Ghasempour 参与的另一篇专利「Flexible directional frequency multiplexing」
（US20260088496A1 / WO2024059466A1）使用 delay-phased 阵列，但专利不属于本索引的文献范围，未收。

## 十三、编号按时间重排与卡片增强（2026-11-30）

- **编号**：`T001`–`T168` 按**发表时间升序**分配，同一年内按月、按日排列。`data/legacy_ids.json` 是编号的唯一真源，重排同步更新 `data/affiliations.json` 的 `by_record` 键、本文件与覆盖层注释中的编号引用；历史编号不再保留，旧链接请按题名或 DOI 检索。时间解析与同年内排序规则见第十四节。
- **作者维度**：筛选区在「单位」下新增「作者」，仅列撰写 **≥3 篇** 相关工作的作者，按篇数降序、超过 10 人折叠；与单位、检索、排序共用状态。作者计数基于 `authors` 数组（不限首作者），同名作者按字符串精确归并。
- **卡片要点**：卡片不再直接显示摘要，改为 `summary_zh` / `summary_en` 逐篇要点。168 篇均由维护者依据题名、摘要与已核按语逐条撰写，写在 `data/summaries.json`（键为 Zotero key），覆盖 `overrides.yml` 的同名字段与模板生成结果；每条点明该工作的方法、相时结构、场景与关键结果，不以统一模板套用。摘要仍保留在 `data/pta.json` 供检索；`summary_zh` / `summary_en` 也可在 `overrides.yml` 中单独覆盖。
- **年月显示**：卡片右上角以胶囊徽标显示 `YYYY-MM`（如 `2026-06`），鼠标悬停提示到日；表格视图第二列同格式显示年月，表头相应改为「年月」（英文 `Date`），该列仍可按时间排序。月份不可考的条目只显示年份，不补 1 月。
- **论文链接**：卡片底部新增「论文链接」行，优先取条目 URL，缺失时回退 DOI 解析地址；只接受 http(s) 链接，无公开链接的条目显示「暂无公开链接」。DOI 以等宽小字并列显示。

## 十四、编号的时间排序规则与日期覆盖层

编号要求"按时间先后"，因此排序键为 `(年, 月, 日)`，三者都来自可核对的出版日期：

- **日期解析**（`tools/build_data.py` 的 `parse_date`）：优先取 Zotero 的 `parsedDate`，其次 `date`。
  支持 `2024`、`2024-03`、`2024-03-15`、`3/2024`、`25 January 2025`、`十月 23, 2025`、`2025年10月23日` 等写法；
  Zotero 用 `2024-00-00` 表示"仅知年份"，按未知月份处理。月份不可考时**不猜测**，不填 1 月。
- **日期覆盖层**（`data/pubdates.yml`）：Zotero 只到年份的条目，用 DOI 向 Crossref（`published-online` /
  `created` / `published-print`）补齐，取与 Zotero 年份一致的最早可查日期；IEEE 批量登记的 `01-01` 视为占位、
  不予采用。arXiv 条目取首次提交日，会议论文取会期首日，中文期刊取刊期。已补齐 36 条。
- **同年排序**：月份已知的按月、日升序；月份不可考的排在**当年末尾**（排序键用 `month=13`），
  避免把"2024"当成 2024-01 插到已知 1 月条目之前。当前仅 1 条无法定位月份
  （`T002`，EMERGING 2016 会议论文），已在 `data/review.csv` 以 `pub_month` 标注。
- **同日兜底**：同一天的多条按题名升序，保证重跑结果稳定。
- **站点年份排序**：前台「年份」排序不只比年份，同年内继续按「月-日」比较，方向与该列保持一致；
  月日相同再按编号同向兜底。因此「年份（新→旧）」下同年里**编号大的（更新的）排前面**，
  「年份（旧→新）」下编号小的在前——编号与发表时间同向，两种排序方向都不会出现年内倒挂。
  其余列（题名、出处、单位、首作者）同值仍按编号升序兜底，保证结果稳定。
- **复核**：`python tools/build_data.py` 后按编号排序，检查 `(年, 月, 日)` 是否单调不减；
  当前 168 条违例为 0。重排流程：`python tools/build_data.py` → `python tools/renumber_ids.py` → `python tools/build_data.py` → `python tools/build_site.py`。`renumber_ids.py` 只改编号与其引用，不改判定内容。


## 十五、站点架构对齐与检索增强（2026-12-18）

参照同组 `Bessel-Beam-Index` 的站点组织，把相时阵索引从「单页清单」扩为五个锚点区块，并强化检索与卡片信息；原有 8 项排序、卡片/表格双视图、交大红配色均保留。

- **站点结构**：`index.html` 现有五个可跳转区块：01 文献清单、02 技术路线矩阵、03 分布与趋势、04 术语缩写、05 关于本索引；顶部导航与 hero 操作按钮同步，页脚补数据 JSON 与两份许可链接，年份由脚本写入。
- **技术路线矩阵**：按 `facets.layer` 的器件 / 阵列 / 算法 / 系统四组生成横向表，列为编号+题名、年月、频段、相时结构、功能、实现方式、首单位。一篇可属多层，故各组计数之和大于总数；取值与清单同源，不做二次推断。
- **分布与趋势**：纯前端实时统计，无第三方图表库。四张发现卡（算法+系统、毫米波+太赫兹、2020 年以来、纯时延结构）与九个 CSS 条形面板（层级、年代、频段、相时结构、功能、实现方式、文献类型、国家/地区、首单位 Top 10）。多值维度按标签出现次数计，同一条可计入多项。
- **术语缩写**：新增 `data/abbr.json`（38 条，含 TTD / JPTA / DPP / beam squint / rainbow beam / 近场 / RIS 等），由 `build_site.py` 写入 `assets/data.js` 的 `window.PTA_ABBR`；站点提供带搜索的双语缩写表。改词表请改 JSON，不要手改 `data.js`。
- **筛选增强**：新增年代、文献类型、国家/地区三个维度（共 11 维），其中作者只列 ≥3 篇者、单位/作者/国家超过 10 项折叠。所有维度的计数改为在**排除本维度之外**的筛选结果上计算，因此选了别的维度后本行计数随之变化；结果行给出「已选 N 项」。国家/地区键用首单位 `cc_en`，中文显示用 `cc_zh`，台湾规范表述为「中国台湾 / Taiwan, China」。
- **搜索扩展**：检索域在原题名/作者/单位/出处/编号/摘要基础上，增加双语要点、五项 facet 的双语标签、文献类型、年代、国家/地区、Zotero key；多词仍需同时出现，按 `id` 缓存检索串。
- **卡片增强**：题名直达论文；指标行加「关键结果」标签；底部新增默认收起的「出处与作者」区，展示完整引用、作者、第一作者单位全称、DOI 与 Zotero key。卡片左侧按层级着色，与图例一致。
- **图例配色**：六个分类色块在 10px 尺寸下需彼此可辨，故在 `:root` 统一定义 `--layer-device`（紫红）、`--layer-array`（橙）、`--layer-algorithm`（青绿）、`--layer-system`（蓝）、`--scope-core`（交大红）、`--scope-bg`（浅灰），图例、卡片左边框、矩阵组标题、分布条形与发现卡边线全部引用同一组变量；最小 CIE ΔE 由 0（阵列与核心原为同色）提升到 42。站点主色仍为交大红。
- **版本与验证**：`style.css?v=17`、`data.js?v=13`、`app.js?v=19`。测试脚本 `.workbuddy/tmp/test_optimize.js` 在 mock DOM 下验证三维筛选与交叉计数、已选提示、Zotero key/中文标签搜索、卡片详情、四组矩阵、四张发现卡、九个分布面板、38 条缩写与双语国家表述，全部通过。


## 十六、README 优化（2026-12-18）

参考 `Bessel-Beam-Index` 的 README 结构，把中英双版从「文献表 + 统计」扩为完整的项目说明；**README 仍由 `tools/build_site.py` 生成，不要手改**。

- **新增三节**：「站点功能」（五个锚点区块、11 维筛选与交叉计数、搜索域、8 个排序选项、年月显示与卡片折叠区）、「术语与缩写」（38 条，由 `data/abbr.json` 生成，与站点共用词表）、「数据与复现」（构建命令、五个覆盖层用途表、编号重排流程）。英文版对应 Site features / Abbreviations / Data & reproduction。
- **目录补全**：跨语言摘要节（中文版的 Abstract、英文版的摘要）纳入目录；逐条核对所有二级标题与目录锚点一致。
- **顶部导航**：在线浏览说明改为写实功能描述，并给出五个站点的锚点直链（`catalog` / `matrix` / `trends` / `abbr` / `about`）。
- **统计口径与收录说明**：补文献类型、年代／国家地区两行；检索与排序条目更新为 11 维交叉计数与年内细排；卡片内容条目补「关键结果」标签与出处折叠区。
- **生成器改造**：新增 `build_table_abbr()`；词表读取移到 `main()` 开头并加容错，`{nab}`、`{table_abbr}` 两个占位符注入两版模板。`assets/data.js` 未发生任何变化。


## 十七、卡片层级徽章与顶边（2026-12-18）

用户反馈仅靠 3px 左侧细边区分类别不够醒目，改为颜色 + 文字双通道：

- **卡片**：`assets/app.js` 新增 `layerBadge(r)`，在编号旁插入层级徽章，文字取 `legend_*` 图例键（中文「器件／阵列／算法／系统」，英文 Devices/Arrays/Algorithms/Systems），多层级加「等 N 类」／「+N」；徽章类名 `l-<layer>` 与卡片顶层 class 同源。
- **着色**：`assets/style.css` 把 `.card::before` 从左侧 3px 竖条改为顶部 4px 全宽色条；`.layer-badge.l-*` 与顶边共用 `--layer-*` 变量。
- **图例同步**：图例从「小色块 + 文字」改为实心胶囊，与卡片徽章同款同色（核心文献交大红、背景文献浅灰深字）；改色仍只需改 `:root` 的变量。
- **版本**：`app.js?v=20`、`style.css?v=18`；README 双语模板的「卡片内容」同步描述，重建后 `assets/data.js` 无变化。


## 十八、2026-12 补录五篇器件与芯片工作（2026-12-25）

- **新增条目**：按「最新上线」补录 5 篇 2026-10/12 的 TTD 器件与芯片论文，均经人工核定 facet，写入 `data/manual_additions.yml`（`MAN00008`–`MAN00012`），编号经 `renumber_ids.py` 重排为 `T169`–`T173`，总记录 173 条（核心 158 / 背景 15）。
  - `T172`（MAN00008）8–16 GHz 有源长号式 TTD 单元（0.18 μm CMOS，IEEE MWTL 2026-12）：`layer=device`、`function=delay_circuit`、`pt_mode=ttd_only`、`delay_impl=[var_line, lc]`、`band=cmwave`。
  - `T173`（MAN00009）57–71 GHz 相移+真时延联合发射波束赋形器（IEEE MWTL 2026-12）：`layer=[device, array]`、`function=[delay_circuit, squint_mitigation]`、`pt_mode=joint_phase_time`、`delay_impl=[lc]`、`band=mmwave`。
  - `T170`（MAN00010）110–135 GHz 22 nm CMOS FDSOI 超紧凑 TTD（IEEE MWTL 2026-12）：`layer=device`、`function=delay_circuit`、`pt_mode=ttd_only`、`delay_impl=[slow_wave_tl]`、`band=subthz`。
  - `T171`（MAN00012）2–32 GHz 可编程相位-延时阵列频谱感知前端（IEEE JSSC 2026-12）：`layer=[device, array]`、`function=[hardware_sys]`、`pt_mode=joint_phase_time`、`delay_impl=[slow_wave_tl]`、`band=multi`。
  - `T169`（MAN00011）6 bit K 波段双路径电抗单元 TTD 电路（IEEE TCAS-I 2026-10）：`layer=device`、`function=delay_circuit`、`pt_mode=ttd_only`、`delay_impl=[switched_line, slow_wave_tl]`、`band=cmwave`。
- **单位与中文名**：新增阿米尔卡比尔理工大学、谢里夫理工大学、韩国科学技术院、三星研究院、忠南大学、英特尔、苹果公司、崇实大学 8 条机构中文名，写入 `data/institutions_zh.yml`（该表顺手按名称排序）。
- **要点与摘要**：5 条均在 `override` 内给出 `summary_zh` / `summary_en`（中文要约 120–170 字，英文对应），含实测关键指标；摘要取自出版商页，未逐字核对全文，`verified` 保持 `meta`。
- **版本**：`assets/data.js?v=14`、`assets/app.js?v=21`；`style.css` 未改动。README 双语、`data/pta.json`、`data/legacy_ids.json`、`data/affiliations.json`、四张分布/累积图均由脚本重建。


## 十九、出处更正：T104 改为 WCNC 2025 会议论文（2026-12-26）

- **问题**：T104（`WBCY5PKI`，Luo & Tang，THz ISAC 单射频链联合角度-距离估计）的 Zotero 原始条目被著录为 `journalArticle`，`publicationTitle` 只写了会议全称，导致文献类型误判为期刊、短名被截断为「IEEE Wireless Communicatio…」，且缺 DOI。
- **更正**：在 `data/overrides.yml` 新增 `WBCY5PKI` 条目：`venue` 改为 `2025 IEEE Wireless Communications and Networking Conference (WCNC)`，`venue_short` 改为 `IEEE WCNC`，`venue_type` 改为 `conference`，补 DOI `10.1109/WCNC61545.2025.10978809`（URL 用 DOI 链接）。依据：IEEE Xplore 文档 10978809，2025-03-24 发表，Milan, Italy，pp. 1–6。出版月份沿用 `data/pubdates.yml` 的 `2025-03`（会期 2025-03-24～27），与其他 WCNC 条目的记月惯例一致。
- **生成器**：`tools/build_data.py` 的 override 可覆盖字段新增 `venue_type` / `doi` / `url`（此前无法改这几项），`data/overrides.yml` 顶部字段注释同步更新。
- **影响**：文献类型统计期刊 111→110、会议 50→51（预印本 12 不变）；T104 在各表补上 DOI 链接，`data/review.csv` 不再标 `doi` 缺失。`assets/data.js?v=15`；`app.js` 与 `style.css` 未改动。
