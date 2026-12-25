# 相时阵波束赋形索引 · Phase Time Array Beamforming: An Index

> [!IMPORTANT]
> **在线浏览（建议优先使用网页版）**
>
> **[sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/)**
>
> 五个锚点区块、11 个筛选维度、8 项排序、卡片／表格双视图，中英双语可切换；下文 Markdown 表格为静态版本。

**中文** ｜ [English](README.en.md)

面向**相时阵（phase-time array）波束赋形**的文献索引：系统汇编 **2016–2026** 年间公开发表的 **173** 篇工作，统一给出**发表时间、首作者、所在单位、所在层级（器件／阵列／算法／系统）、相时结构、延时实现方式、工作频段**与**已披露的硬件指标**，并附完整文献出处。

本索引区分两类条目：**核心（core，158 篇）**为直接研究相时阵／真时延（TTD）的器件、架构、算法与系统工作；**背景（bg，15 篇）**为宽带毫米波、太赫兹与相控阵的相关文献，提供问题背景，不计入核心统计。

站点导航：[文献清单](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#catalog) · [技术路线矩阵](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#matrix) · [分布与趋势](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#trends) · [术语缩写](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#abbr) · [关于本索引](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#about)

* * *

## Abstract

This repository indexes **173** publications (2016–2026) on phase-time array beamforming. It covers true-time-delay (TTD) delay elements and circuits, array architectures ranging from full-TTD and sparse-TTD to subarray and joint phase-time (JPTA) topologies, delay-phase precoding, rainbow-beam training and frequency-direction mapping, near-field wideband focusing, and sensing/localization applications. Every entry is normalized into one record with a stable identifier, four orthogonal facets — hardware layer, function, phase-time structure and band — and a set of hardware metrics where reported. Bibliographic fields are machine-verified against the Zotero library. Hardware metrics are quoted **verbatim from titles or abstracts** and marked for review (†); entries whose delay cell was adjudicated against the **full text** carry no dagger and `verified: full` in the data. The delay-implementation facet is adjudicated by reading each title and abstract, and is left blank rather than inferred when the source does not disclose it. No value is imputed: an em dash means the original text does not disclose it. Data are released under CC BY 4.0, site code under MIT.

* * *

## 目录

- [Abstract（英文摘要）](#abstract)
- [索引速览](#索引速览)
- [站点功能](#站点功能)
- [相时结构谱系](#相时结构谱系)
- [延时器件与电路](#延时器件与电路)
- [阵列架构](#阵列架构)
- [波束训练与彩虹波束](#波束训练与彩虹波束)
- [预编码、斜视抑制与近场](#预编码斜视抑制与近场)
- [感知定位与系统理论](#感知定位与系统理论)
- [统计口径](#统计口径)
- [术语与缩写](#术语与缩写)
- [文献总表](#文献总表)
- [收录说明](#收录说明)
- [数据与复现](#数据与复现)
- [引用](#引用)
- [许可](#许可)

* * *

## 索引速览

- 条目总数 **173**（核心 158 / 背景 15），时间跨度 **2016 – 2026**，覆盖 **11** 个年份。
- 出处类型：期刊 **110** 篇、会议 **51** 篇、预印本 **12** 篇。
- 层级分布：器件与电路 **39** 篇、阵列架构 **16** 篇、算法与处理 **106** 篇、系统与理论 **43** 篇（一篇可跨层，故合计大于总数）。
- 高频出处：IEEE TWC(19)、arXiv(12)、IEEE JSSC(11)、IEEE JSAC(10)、IEEE TCOM(8)、IEEE WCL(7)。
- 高产首作者：Veljko Boljanovic(5)、Dang Qua Nguyen(3)、Qiuyan Xu(3)、Ish Kumar Jain(3)、Aditya Wadaskar(3)、Ibrahim Pehlivan(3)。

按年份与相时结构交叉统计如下。“纯时延阵”指阵元仅做真时延、不含相移器；“相时联合阵”对应 JPTA 一类同时在每个单元配置相移器与时延器的结构；“时延-相位预编码”指在基带或射频域联合优化相位与延时码字；“准真时延”涵盖光子延时、漏波与色散器件；“纯相移（对照）”为传统相控阵，通常在文中作为波束斜视问题的参照。

| 年份 | 相时联合阵 | 纯时延阵 | 时延-相位联合预编码 | 准真时延 | 纯相移（对照） | 不涉及 | 合计 |
|---|---|---|---|---|---|---|---|
| 2016 | · | · | · | 2 | · | · | 2 |
| 2017 | · | · | · | · | 1 | · | 1 |
| 2018 | · | 1 | · | · | · | 2 | 3 |
| 2019 | · | 3 | 1 | · | 1 | · | 5 |
| 2020 | · | 4 | · | 4 | 1 | 2 | 11 |
| 2021 | · | 5 | 1 | 1 | 2 | 5 | 14 |
| 2022 | 3 | 9 | 1 | 2 | · | · | 15 |
| 2023 | 1 | 6 | 2 | 3 | 1 | 1 | 14 |
| 2024 | 3 | 17 | 5 | 2 | · | 2 | 29 |
| 2025 | 5 | 20 | 4 | 5 | 3 | 7 | 44 |
| 2026 | 8 | 15 | 4 | 1 | 1 | 6 | 35 |
| **合计** | **20** | **80** | **18** | **20** | **10** | **25** | **173** |

![年度增长与累积](assets/fig-cumulative.png)

![按相时结构的年度构成](assets/fig-structure.png)

* * *

## 站点功能

在线站点把同一份数据组织为五个可跳转区块，所有统计与清单同源，不另设数据源：

1. **文献清单**：11 个筛选维度（层级、相时结构、功能、实现方式、频段、关联度、文献类型、年代、国家／地区、单位、作者）。每个维度点击切换一个取值（再次点击取消），维度间取交集；每行计数在排除本维度后的结果上计算，筛选区显示「已选 N 项」并可一键清除。搜索覆盖题名、作者、单位、出处、编号、双语要点、标签双语名、国家／地区与 Zotero key，多词需同时出现。
2. **技术路线矩阵**：按器件／阵列／算法／系统四组横向对照编号、年月、频段、相时结构、功能、实现方式与首单位；一篇可跨多层。
3. **分布与趋势**：四张发现卡与九个纯 CSS 条形面板，全部由页面加载时的数据实时计算；多值维度按标签出现次数计数。
4. **术语缩写**：38 条双语术语，带搜索框，词表见下节。
5. **关于本索引**：收录范围、字段口径、数据与复现、引用与许可四面板。

排序提供八个选项：年份与编号可升可降，题名／出处／单位／首作者按字母升序；表格表头点击亦可切换方向。年份排序在同一年内按月、日与编号细排——编号越大越新，因此「年份（新→旧）」时同年内编号也递减。卡片与表格共用排序状态，表头可点击切换；卡片右上角与表格第二列统一显示 `YYYY-MM`（月份不可考时只给年份），卡片内可展开完整出处、作者、第一作者单位、DOI 与 Zotero key。

* * *

## 相时结构谱系

| 代码 | 结构 | 条目数 | 含义 |
|---|---|---|---|
| `joint_phase_time` | 相时联合阵 | 20 | 每个阵元/子阵同时具备相移器与时延器 |
| `ttd_only` | 纯时延阵 | 80 | 阵元仅做真时延，无相移器 |
| `delay_phase` | 时延-相位联合预编码 | 18 | 基带或射频域联合优化相位与延时码字 |
| `quasi_ttd` | 准真时延 | 20 | 用光子、色散、漏波等器件近似真时延 |
| `phase_only` | 纯相移（对照） | 10 | 传统相控阵，作为斜视问题的对照组 |
| `na` | 不涉及 | 25 | 理论、传播或协议类工作，不绑定具体相时结构 |

* * *

## 延时器件与电路

器件与电路层的全部条目，含背景条目（标 bg）。实现方式按原文题名与摘要可判读的机理人工核定，一类工作只记其延时真正成型的环节；摘要未披露者记「待核」，不据期刊名或常识推测。标 **†** 的字段取自题名或摘要原文，尚未与全文逐项核对；无 † 者已按正文逐项核校（`verified: full`）。延时范围为原文声明的可编程区间，未做换算以外的加工。

| 编号 | 年份 | 首作者 | 单位 | 工作 | 实现方式 | 频段 | 延时范围 | 工艺 | 面积(mm²) | 位数 | 出处 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T002 | 2016 | Wen Piao Lin & Yu-Fang Hsu | 长庚大学（中国台湾） | Photonic True Time-Delay Beam Steering for Radars | 光子延时 | 5.9–17 GHz† | — | — | — | — | EMERGING 2016 |
| [T003](http://ieeexplore.ieee.org/document/8000624/) (bg) | 2017 | Dennis W. Prather et al. | 特拉华大学（美国）等 2 家 | Optically Upconverted, Spatially Coherent Phased-Array-Antenna Feed Networks for Beam-Space MIMO in 5G Cellular Communications | — | 未限定 | — | — | — | — | IEEE TAP |
| [T004](https://doi.org/10.1109/VLSIC.2018.8502268) (bg) | 2018 | Lukas Kull et al. | IBM 苏黎世研究院（瑞士）等 2 家 | A 10-Bit 20–40 GS/S ADC with 37 dB SNDR at 40 GHz Input Using First Order Sampling Bandwidth Calibration | — | 40 GHz† | — | — | — | 10† | IEEE Symp. VLSI Circuits |
| [T005](https://doi.org/10.1109/RFIC.2018.8428977) | 2018 | Moon-Kyu Cho et al. | 佐治亚理工学院（美国） | A True Time Delay-based SiGe Bi-directional T/R Chipset for Large-Scale Wideband Timed Array Antennas | 开关线 + 慢波/人工传输线 | 跨频段/通用 | 508 ps† | SiGe | — | — | IEEE RFIC |
| [T007](https://doi.org/10.1109/JSSC.2019.2894357) | 2019 | Sunmin Jang et al. | 密歇根大学（美国）等 2 家 | A 1-GHz 16-Element Four-Beam True-Time-Delay Digital Beamformer | 基带数字/离散时间延时 | 1 GHz† | — | — | — | — | IEEE JSSC |
| [T008](https://doi.org/10.1109/JSSC.2019.2899734) (bg) | 2019 | Jian Pang et al. | 东京工业大学（日本）等 2 家 | A 28-GHz CMOS Phased-Array Transceiver Based on LO Phase-Shifting Architecture With Gain Invariant Phase Tuning for 5G New Radio | — | 28 GHz† | — | — | — | — | IEEE JSSC |
| [T009](https://ieeexplore.ieee.org/document/8786920/) | 2019 | Erfan Ghaderi et al. | 华盛顿州立大学（美国）等 2 家 | An Integrated Discrete-Time Delay-Compensating Technique for Large-Array Beamformers | 基带数字/离散时间延时 | 未限定 | — | — | — | — | IEEE TCAS-I |
| [T012](https://doi.org/10.1109/ISSCC19947.2020.9063006) (bg) | 2020 | H.-C. Park et al. | 三星电子（韩国） | 4.1 A 39GHz-Band CMOS 16-Channel Phased-Array Transceiver IC with a Companion Dual-Stream IF Transceiver IC for 5G NR Base-Station Applications | — | 39 GHz† | — | — | — | — | IEEE ISSCC |
| [T014](https://doi.org/10.23919/EuCAP48036.2020.9135934) | 2020 | Ali Araghi et al. | 萨里大学（英国） | Holographic-Based mmW-Wideband Bidirectional Frequency Scanning Leaky Wave Antenna | 漏波天线 | 毫米波 | — | — | — | — | EuCAP |
| [T015](https://doi.org/10.1038/s41467-020-15761-4) | 2020 | Yasaman Ghasempour et al. | 莱斯大学（美国）等 2 家 | Single-shot link discovery for terahertz wireless networks | 漏波天线 | THz | — | — | — | — | Nat. Commun. |
| [T021](https://dl.acm.org/doi/10.1145/3384419.3430717) | 2020 | Yasaman Ghasempour et al. | 莱斯大学（美国）等 2 家 | LeakyTrack: non-coherent single-antenna nodal and environmental mobility tracking with a leaky-wave antenna | 漏波天线 | 未限定 | — | — | — | — | ACM SenSys |
| [T022](https://ieeexplore.ieee.org/document/9204450/) | 2020 | Minjae Jung & Byung-Wook Min | 延世大学（韩国）等 2 家 | A Compact 3–30-GHz 68.5-ps CMOS True-Time Delay for Wideband Phased Array Systems | 开关线 + LC 谐振/交换 | 3–30 GHz† | 68.5 ps† | CMOS | — | 4† | IEEE TMTT |
| [T025](https://ieeexplore.ieee.org/document/9378791/) | 2021 | Aravind Nagulu et al. | 哥伦比亚大学（美国）等 2 家 | A Full-Duplex Receiver With True-Time-Delay Cancelers Based on Switched-Capacitor-Networks Operating Beyond the Delay–Bandwidth Limit | 开关电容 | sub-6 GHz | — | — | — | — | IEEE JSSC |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | 普林斯顿大学（美国）等 2 家 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | 漏波天线 | 360–400 GHz† | — | — | — | — | IEEE JSSC |
| [T041](https://ieeexplore.ieee.org/abstract/document/9826357) | 2022 | Banaful Paul et al. | 俄亥俄州立大学（美国） | Photonic Beamforming for 5G and Beyond: A Review of True Time Delay Devices Enabling Ultra-Wideband Beamforming for mmWave Communications | 光子延时 | 毫米波 | — | — | — | — | IEEE Access |
| [T046](https://doi.org/10.1109/JSSC.2022.3167431) | 2022 | Shuxin Ming et al. | 伊利诺伊大学厄巴纳-香槟分校（美国） | A Commutated-LC RF Broadband Delay Circuit | LC 谐振/交换 | sub-6 GHz | — | CMOS 65 nm | — | — | IEEE JSSC |
| [T047](https://ieeexplore.ieee.org/document/9567822/) | 2022 | Chung-Ching Lin et al. | 华盛顿州立大学（美国）等 2 家 | Multi-Mode Spatial Signal Processor With Rainbow-Like Fast Beam Training and Wideband Communications Using True-Time-Delay Arrays | 基带数字/离散时间延时 | 毫米波 | — | — | — | — | IEEE JSSC |
| [T049](https://ieeexplore.ieee.org/document/10002553/) | 2022 | Yue Zhao & Lei Ge | 深圳大学（中国） | A Simple Ultra-Wideband Transmit-Array With True Time Delay Lines | 超表面/TTD 透射阵 + 天线级延时 | 未限定 | — | — | — | — | IEEE CAMA |
| [T060](https://ieeexplore.ieee.org/document/10089498/) | 2023 | Travis Forbes et al. | 桑迪亚国家实验室（美国） | A 0.2–2 GHz Time-Interleaved Multistage Switched-Capacitor Delay Element Achieving 2.55–448.6 ns Programmable Delay Range and 330 ns/mm² Area Efficiency | 开关电容 | 0.2–2 GHz† | 2.55–448.6 ns† | — | — | — | IEEE JSSC |
| [T061](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | 2023 | Subhajit Karmakar et al. | 普林斯顿大学（美国）等 2 家 | Full-Duplex Beamforming in the Sub-Terahertz Regime | 漏波天线 | sub-THz | — | — | — | — | IEEE IRMMW-THz |
| [T066](https://ieeexplore.ieee.org/document/10193778/) | 2024 | Peigen Yu & Dixian Zhao | 东南大学（中国）等 2 家 | Design Considerations for Wideband Hybrid Large-Scale Antenna Array and Implementation of a 5–23-GHz CMOS True-Time-Delay Circuit | 变长线（伸缩/反射式） | 5–23 GHz† | 125 ps† | CMOS 40 nm | 0.85† | 3† | IEEE TCAS-II |
| [T071](https://www.nature.com/articles/s41586-024-07075-y) | 2024 | Bala Govind et al. | 康奈尔大学（美国） | Ultra-compact quasi-true time delay for boosting wireless channel capacity | 变长线（伸缩/反射式） | 未限定 | — | — | — | — | Nature |
| [T072](https://ieeexplore.ieee.org/document/10528972/?arnumber=10528972) | 2024 | Mohamed Eleraky et al. | 苏黎世联邦理工学院（瑞士）等 2 家 | A Mm-Wave Phase-Time Co-Apertured Transceiver Array with Beam Squinting Mitigation for Wideband Beamforming/Spatial-Nulling | 开关电容 | 25–32 GHz | 120 ps | CMOS 45 nm SOI | 12.5 | — | IEEE CICC |
| [T080](https://ieeexplore.ieee.org/document/10438862/) | 2024 | Yunli Li et al. | 东南大学（中国）等 2 家 | A Wideband Transmitarray Antenna Based on True-Time Delay Magneto-Electric Dipole Elements | 超表面/TTD 透射阵 + 天线级延时 | 跨频段/通用 | — | — | — | — | IEEE TCAS-II |
| [T099](https://ieeexplore.ieee.org/document/10858129/?arnumber=10858129) (bg) | 2025 | Changsheng You et al. | 南方科技大学（中国）等 11 家 | Next Generation Advanced Transceiver Technologies for 6G and Beyond | — | 未限定 | — | — | — | — | IEEE JSAC |
| [T113](https://ycyk.spacejournal.cn/cn/article/doi/10.12347/j.ycyk.20250227005) | 2025 | HUANG Zifan | 西安电子科技大学（中国）等 2 家 | 一种面向多天线系统的高面积效率2~18 GHz真延迟电路设计 | 慢波/人工传输线 | 2–18 GHz† | 378 ps† | SiGe BiCMOS 0.13 µm | 2.7† | 6† | 遥测遥控 |
| [T115](https://opg.optica.org/abstract.cfm?URI=oe-33-10-20619) | 2025 | Ruixuan Wang et al. | 中国科学院大学（中国）等 2 家 | Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer | 光子延时 | 厘米波（C/X/Ku） | — | — | — | — | Opt. Express |
| [T123](https://www.nature.com/articles/s41467-025-62854-z) | 2025 | Mian Wang et al. | 清华大学（中国）等 2 家 | Frequency-comb-steered ultrawideband quasi-true-time-delay beamformer for integrated sensing and communication | 光子延时 | sub-6 GHz | — | — | — | — | Nat. Commun. |
| [T127](https://ieeexplore.ieee.org/document/11174193/) (bg) | 2025 | A. J. Mackay & G. V. Eleftheriades | 多伦多大学（加拿大） | Nonreciprocal Magnetless Phased-Array Antenna with Decoupled Beam Scanning | — | 未限定 | — | — | — | — | Metamaterials Congr. |
| [T128](https://www.researchsquare.com/article/rs-7566380/v1) | 2025 | Linjie Zhou et al. | 上海交通大学（中国）等 3 家 | Fully-Connected Microwave Photonic Multi-Beamformer with Fast Beam-Steering for Broadband Wireless Communication | 光子延时 | 厘米波（C/X/Ku） | 310.84 ps† | — | — | — | arXiv |
| [T146](https://ieeexplore.ieee.org/document/11129214/) | 2026 | Mohmad Aasif Bhat & Imon Mondal | 印度理工学院坎普尔分校（印度） | A 3–5.5 GHz Compact, Power-Efficient, Switched LC Delay-Line With 0.2–1.1 ns Delay Range | LC 谐振/交换 | 3–5.5 GHz† | 0.2–1.1 ns† | CMOS 65 nm | — | — | IEEE JSSC |
| [T147](https://ieeexplore.ieee.org/document/11202242/) | 2026 | Peigen Yu & Dixian Zhao | 东南大学（中国） | A 6–33-GHz Half-Nanosecond True-Time Delay Line With Gain Compensation for Wideband Large-Scale Antenna Array | 开关线 | 6–33 GHz† | 500 ps† | — | — | — | IEEE TCAS-I |
| [T152](https://link.springer.com/10.1007/s11432-025-4884-2) | 2026 | Shan Jiang et al. | 紫金山实验室（中国）等 2 家 | Design of a wideband phased array using true-time-delay and phase-shifter (TTD-PS) hybrid beamforming for beam squint mitigation | 开关线 | 5–34 GHz | 1 ns | CMOS 65 nm | 13.4 | 7 | Sci. China Inf. Sci. |
| [T157](https://ieeexplore.ieee.org/document/11602475/) | 2026 | Qingbin Li et al. | 上海交通大学（中国）等 2 家 | A 0.14-mm2 Mixed-Type True-Time Delay Circuit Based on Slow-Wave Transmission Lines Covering 52.8ps for 5G/B5G Carrier Aggregation | 变长线（伸缩/反射式） + LC 谐振/交换 + 慢波/人工传输线 | 21–31 GHz† | 52.8 ps† | CMOS 65 nm | 0.14† | — | IEEE IMS-RFTT |
| [T163](https://doi.org/10.1109/TCSI.2026.3692512) | 2026 | Soo-Sung Kim & Changkun Park | 崇实大学（韩国） | Dual-Path Reactance Cell Theory and Its Application to a 6-bit K-Band True-Time-Delay Circuit | 开关线 + 慢波/人工传输线 | 厘米波（C/X/Ku） | — | — | — | 6† | IEEE TCAS-I |
| [T170](https://doi.org/10.1109/LMWT.2026.3700708) | 2026 | Yu-Qi Liu et al. | 苏黎世联邦理工学院（瑞士）等 2 家 | A 110–135 GHz Ultracompact True Time Delay With Low Delay Variation in 22-nm CMOS FDSOI | 慢波/人工传输线 | 110–135 GHz† | — | — | — | — | IEEE MWTL |
| [T171](https://doi.org/10.1109/JSSC.2026.3744891) | 2026 | Li-Wen Zhong et al. | 苹果公司（美国）等 2 家 | A 2–32 GHz RF Spectrum-Sensing Front End Based on a Programmable Phase-Delay Array | 慢波/人工传输线 | 2–32 GHz† | — | — | — | — | IEEE JSSC |
| [T172](https://doi.org/10.1109/LMWT.2026.3693945) | 2026 | A. Besharati Rad et al. | 阿米尔卡比尔理工大学（伊朗）等 2 家 | An 8–16 GHz Low-Loss Variation 125 ps Active Trombone True Time Delay Cell | 变长线（伸缩/反射式） + LC 谐振/交换 | 8–16 GHz† | 125 ps† | — | — | — | IEEE MWTL |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | 韩国科学技术院（韩国）等 3 家 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | LC 谐振/交换 | 57–71 GHz† | — | — | — | — | IEEE MWTL |

延时在哪个环节成型，决定了这一族工作的评价口径——器件看延迟带宽积与面积效率，阵列看控制维度，算法看训练开销。下表按实现机理归类，一篇工作可跨多类。

| 实现方式 | 条数 | 机理要点 | 代表条目 |
|---|---|---|---|
| 开关线 | 5 | 以开关在若干段延时线间选路，延时离散、位数由段数决定 | T005、T022、T147、T152、T163 |
| 变长线（伸缩/反射式） | 4 | 线长连续或准连续可变（伸缩线、反射式可变路径），面积换延时 | T066、T071、T157、T172 |
| 开关电容 | 3 | 多相时钟对电容充放电取样，延时由时钟相位决定，易做大延时但受时钟约束 | T025、T060、T072 |
| LC 谐振/交换 | 6 | 交换电感-电容或全通网络，LPTV 工作，兼顾大延时与瞬时带宽 | T022、T046、T146、T157、T172、T173 |
| 慢波/人工传输线 | 6 | 慢波线、人工传输线（ATL），靠减慢相速在有限长度内换取延时 | T005、T113、T157、T163、T170、T171 |
| 基带数字/离散时间延时 | 3 | 延时在基带或离散时间域完成，随工艺缩放，需 ADC/DAC 支撑 | T007、T009、T047 |
| 光子延时 | 5 | 光域延时（光纤色散、集成光真时延线、频率梳），带宽极大、体积与功耗另计 | T002、T041、T115、T123、T128 |
| 漏波天线 | 5 | 漏波天线的频扫特性把频率映射到角度，非集总延时线 | T014、T015、T021、T035、T061 |
| 超表面/TTD 透射阵 | 2 | 透射阵/超表面单元内以带状线长度设定延时，空间馈电 | T049、T080 |
| 天线级延时 | 2 | 延时在阵元内部成型，与辐射结构一体设计 | T049、T080 |

* * *

## 阵列架构

相时阵的射频前端拓扑：全连接 TTD、稀疏 TTD、子阵混合、相时联合（JPTA）以及纯相移对照。天线数、TTD 数与 RF 链数仅在原文明确给出时填写。

| 编号 | 年份 | 首作者 | 单位 | 工作 | 相时结构 | 频段 | 天线数 | TTD数 | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| [T020](https://ieeexplore.ieee.org/document/9110897/) | 2020 | Longfei Yan et al. | 上海交通大学（中国）等 2 家 | A Dynamic Array-of-Subarrays Architecture and Hybrid Precoding Algorithms for Terahertz Wireless Communications | 不涉及 | THz | — | — | IEEE JSAC |
| [T026](https://ieeexplore.ieee.org/document/9399122/?arnumber=9399122) | 2021 | Konstantinos Dovelos et al. | 庞培法布拉大学（西班牙）等 2 家 | Channel Estimation and Hybrid Combining for Wideband Terahertz Massive MIMO Systems | 纯时延阵 | THz | — | — | IEEE JSAC |
| [T027](https://ieeexplore.ieee.org/document/9473600/) (bg) | 2021 | Shadi Abu-Surra et al. | 加州大学圣芭芭拉分校（美国）等 3 家 | End-to-end 140 GHz Wireless Link Demonstration with Fully-Digital Beamformed System | 不涉及 | sub-THz | — | — | IEEE ICC |
| [T031](https://ieeexplore.ieee.org/document/9398864/) | 2021 | Feifei Gao et al. | 北京理工大学（中国）等 5 家 | Wideband Beamforming for Hybrid Massive MIMO Terahertz Communications | 纯时延阵 | THz | — | — | IEEE JSAC |
| [T045](https://ieeexplore.ieee.org/document/9852650/?arnumber=9852650) | 2022 | Longfei Yan et al. | 上海交通大学（中国）等 2 家 | Energy-Efficient Dynamic-Subarray With Fixed True-Time-Delay Design for Terahertz Wideband Hybrid Beamforming | 纯时延阵 | THz | — | — | IEEE JSAC |
| [T051](http://arxiv.org/abs/2212.07484) | 2022 | Dang Qua Nguyen & Taejoon Kim | 堪萨斯大学（美国） | True-Time Delay-Based Hybrid Precoding Under Time Delay Constraints in Wideband THz Massive MIMO Systems | 纯时延阵 | THz | — | — | arXiv |
| T058 | 2023 | Prabir K Saha | 亚德诺半导体（美国） | A Quantitative Analysis of the Power Advantage of Hybrid Beamforming for Multi-Beam Phased Array Receivers | 纯相移（对照） | 毫米波 | — | — | — |
| [T061](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | 2023 | Subhajit Karmakar et al. | 普林斯顿大学（美国）等 2 家 | Full-Duplex Beamforming in the Sub-Terahertz Regime | 准真时延 | sub-THz | — | — | IEEE IRMMW-THz |
| [T067](https://ieeexplore.ieee.org/document/10381610/) | 2024 | Ping-Hsiang Chang & Tzi-Dar Chiueh | 台湾大学（中国台湾）等 2 家 | Hybrid Beamforming for Wideband Terahertz Massive MIMO Communications with Low-Resolution Phase Shifters and True-Time-Delay | 纯时延阵 | THz | — | — | IEEE TWC |
| [T109](https://ieeexplore.ieee.org/document/10937230/?arnumber=10937230) | 2025 | Abdolrasoul Sakhaei Gharagezlou et al. | 奥卢大学（芬兰） | Optimizing TTD-based Wideband Hybrid Beamforming for Energy-Efficient Wireless Power Transfer | 纯时延阵 | 未限定 | — | — | IEEE CL |
| [T116](https://ieeexplore.ieee.org/document/11161602/) | 2025 | Aditya Wadaskar & Danijela Cabric | 加州大学洛杉矶分校（美国） | Hybrid True-Time-Delay Array-Based Subband Beam Design for Multi-User Data Communication | 纯时延阵 | THz | — | — | IEEE ICC |
| [T130](https://ieeexplore.ieee.org/document/11150370/) | 2025 | Mayur S. Marinaik & Naveen Kadayinti | 印度理工学院达尔瓦德分校（印度） | A Review of True Time Delay-Based Beamforming and Analysis of Some Practical Implications | 纯时延阵 | 未限定 | — | — | IEEE Microwave Mag. |
| [T136](http://arxiv.org/abs/2512.08162) | 2025 | Benjamin W. Domae et al. | 加州大学洛杉矶分校（美国） | Millimeter-Wave True-Time Delay Array Beamforming with Robustness to Mobility | 纯时延阵 | 毫米波 | — | — | arXiv |
| [T141](https://doi.org/10.23919/NRSM68586.2026.11551087) | 2026 | Qiufeng Rui et al. | 普林斯顿大学（美国）等 2 家 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | 准真时延 | sub-6 GHz | — | — | USNC-URSI NRSM |
| [T171](https://doi.org/10.1109/JSSC.2026.3744891) | 2026 | Li-Wen Zhong et al. | 苹果公司（美国）等 2 家 | A 2–32 GHz RF Spectrum-Sensing Front End Based on a Programmable Phase-Delay Array | 相时联合阵 | 跨频段/通用 | — | — | IEEE JSSC |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | 韩国科学技术院（韩国）等 3 家 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | 相时联合阵 | 毫米波 | — | — | IEEE MWTL |

* * *

## 波束训练与彩虹波束

利用频率-方向映射（rainbow beam）把宽带波束斜视从缺陷转为资源：一次扫描即可覆盖整个角度-频率平面。该类工作关注训练开销、码本结构与多用户接入。

| 编号 | 年份 | 首作者 | 单位 | 工作 | 相时结构 | 频段 | 出处 |
|---|---|---|---|---|---|---|---|
| [T010](https://ieeexplore.ieee.org/document/9048885/) | 2019 | Han Yan et al. | 加州大学洛杉矶分校（美国） | Wideband Millimeter-Wave Beam Training with True-Time-Delay Array Architecture | 纯时延阵 | 毫米波 | Asilomar |
| T013 | 2020 | Christoph Jans et al. | 德累斯顿工业大学（德国） | Fast Beam Alignment through Simultaneous Beam Steering and Power Spectrum Estimation Using a Frequency Scanning Array | 准真时延 | 毫米波 | — |
| [T015](https://doi.org/10.1038/s41467-020-15761-4) | 2020 | Yasaman Ghasempour et al. | 莱斯大学（美国）等 2 家 | Single-shot link discovery for terahertz wireless networks | 准真时延 | THz | Nat. Commun. |
| [T016](https://ieeexplore.ieee.org/document/9154233/) | 2020 | Veljko Boljanovic et al. | 加州大学洛杉矶分校（美国）等 2 家 | Design of Millimeter-Wave Single-Shot Beam Training for True-Time-Delay Array | 纯时延阵 | 毫米波 | IEEE SPAWC |
| [T017](https://ieeexplore.ieee.org/document/9120815/) | 2020 | Christoph Jans et al. | 德累斯顿工业大学（德国） | Frequency-Selective Analog Beam Probing for Millimeter Wave Communication Systems | 不涉及 | 毫米波 | IEEE WCNC |
| [T018](https://ieeexplore.ieee.org/document/9003298/) | 2020 | Bangzhao Zhai et al. | 上海交通大学（中国） | THzPrism : Frequency-Based Beam Spreading for Terahertz Communication Systems | 纯时延阵 | THz | IEEE WCL |
| [T019](http://arxiv.org/abs/2007.08713) | 2020 | Veljko Boljanovic et al. | 加州大学洛杉矶分校（美国）等 2 家 | True-Time-Delay Arrays for Fast Beam Training in Wideband Millimeter-Wave Systems | 纯时延阵 | 毫米波 | arXiv |
| [T024](https://ieeexplore.ieee.org/document/9349090/) | 2021 | Veljko Boljanovic et al. | 加州大学洛杉矶分校（美国）等 2 家 | Fast Beam Training With True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | 纯时延阵 | 毫米波 | IEEE TCAS-I |
| [T030](https://doi.org/10.1109/JSAC.2021.3071817) | 2021 | Jingbo Tan & Linglong Dai | 清华大学（中国） | Wideband Beam Tracking in THz Massive MIMO Systems | 时延-相位联合预编码 | THz | IEEE JSAC |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | 普林斯顿大学（美国）等 2 家 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | 准真时延 | THz | IEEE JSSC |
| [T038](https://ieeexplore.ieee.org/document/9681869/?arnumber=9681869) | 2022 | Ruifu Li et al. | 加州大学洛杉矶分校（美国） | Rainbow-Link: Beam-Alignment-Free and Grant-Free mmW Multiple Access Using True-Time-Delay Array | 纯时延阵 | sub-6 GHz | IEEE JSAC |
| [T044](https://ieeexplore.ieee.org/document/9784886/?arnumber=9784886) | 2022 | Qiuyan Xu et al. | 华盛顿州立大学（美国）等 2 家 | A Switching-Less True-Time-Delay-Based Beam Probing Approach for Ultra-Low Latency Wireless Communications: System Analysis and Demonstration | 纯时延阵 | 毫米波 | IEEE TCAS-II |
| [T047](https://ieeexplore.ieee.org/document/9567822/) | 2022 | Chung-Ching Lin et al. | 华盛顿州立大学（美国）等 2 家 | Multi-Mode Spatial Signal Processor With Rainbow-Like Fast Beam Training and Wideband Communications Using True-Time-Delay Arrays | 纯时延阵 | 毫米波 | IEEE JSSC |
| [T048](https://ieeexplore.ieee.org/document/9996173/) | 2022 | Sirani M. Perera et al. | 安柏瑞德航空大学（美国）等 5 家 | A Fast DVM Algorithm for Wideband Time-Delay Multi-Beam Beamformers | 纯时延阵 | 毫米波 | IEEE TSP |
| [T050](https://doi.org/10.1109/MCAS.2022.3214408) | 2022 | Chung-Ching Lin et al. | 华盛顿州立大学（美国）等 2 家 | Wideband Beamforming With Rainbow Beam Training Using Reconfigurable True-Time-Delay Arrays for Millimeter-Wave Wireless [Feature] | 纯时延阵 | 毫米波 | IEEE CAS Mag. |
| [T055](https://ieeexplore.ieee.org/document/10229065/) | 2023 | Ish Kumar Jain et al. | 加州大学圣迭戈分校（美国） | mmFlexible: Flexible Directional Frequency Multiplexing for Multi-user mmWave Networks | 时延-相位联合预编码 | 毫米波 | IEEE INFOCOM |
| [T056](https://doi.org/10.1109/ICASSP49357.2023.10094643) | 2023 | Veljko Boljanovic & Danijela Cabric | 加州大学洛杉矶分校（美国） | Joint Millimeter-Wave AoD and AoA Estimation Using one OFDM Symbol and Frequency-Dependent Beams | 纯时延阵 | 毫米波 | IEEE ICASSP |
| [T057](https://ieeexplore.ieee.org/document/9957130/) | 2023 | Mingyao Cui et al. | 清华大学（中国）等 2 家 | Near-Field Rainbow: Wideband Beam Training for XL-MIMO | 不涉及 | 未限定 | IEEE TWC |
| [T062](https://doi.org/10.1109/TNET.2023.3321641) | 2023 | Chia-Yi Yeh et al. | 布朗大学（美国）等 5 家 | Security and Angle-Frequency Coupling in Terahertz WLANs | 准真时延 | THz | IEEE/ACM ToN |
| [T065](https://ieeexplore.ieee.org/document/10437220/?arnumber=10437220) | 2023 | Aditya Wadaskar et al. | 加州大学洛杉矶分校（美国） | Structured Two-Stage True-Time-Delay Array Codebook Design for Multi-User Wideband Beam Training | 纯时延阵 | 跨频段/通用 | IEEE GLOBECOM |
| [T068](https://ieeexplore.ieee.org/document/10556361/?arnumber=10556361) | 2024 | Ding Zhao et al. | 加州大学洛杉矶分校（美国） | Fast Frequency-Direction Mapping Design for Data Communication With True-Time-Delay Array Architecture | 纯时延阵 | 未限定 | IEEE ICNC |
| [T070](https://ieeexplore.ieee.org/document/10179244/) | 2024 | Seungnyun Kim et al. | 首尔国立大学（韩国）等 2 家 | Fast and Accurate Terahertz Beam Management via Frequency-Dependent Beamforming | 纯时延阵 | THz | IEEE TWC |
| [T073](https://ieeexplore.ieee.org/document/10571276/?arnumber=10571276) | 2024 | Gui Zhou et al. | 埃尔朗根-纽伦堡大学（德国）等 3 家 | Rainbow Beams for Wideband mmWave Radar: Beam Training | 纯时延阵 | 毫米波 | IEEE WCNC |
| [T078](https://ieeexplore.ieee.org/document/10622779/?arnumber=10622779) | 2024 | Mohammad Ali Mokri et al. | 华盛顿州立大学（美国）等 2 家 | Custom Over-the-air Scalable mmWave Testbed for Fast TTD-Based Rainbow Beam Training | 纯时延阵 | 毫米波 | IEEE ICC |
| [T106](https://ieeexplore.ieee.org/document/10914514/?arnumber=10914514) | 2025 | Aditya Wadaskar et al. | 加州大学洛杉矶分校（美国） | Fast 3D Beam Training with True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | 纯时延阵 | 毫米波 | IEEE TWC |
| [T107](https://ieeexplore.ieee.org/document/10978711/) | 2025 | Yeyue Cai et al. | 上海交通大学（中国） | Frequency-Dependent Beamforming for Hybrid Near-Far Field Communications Through Joint Phase-Time Arrays | 相时联合阵 | 未限定 | IEEE WCNC |
| [T111](https://ieeexplore.ieee.org/document/10983769/) | 2025 | Aditya Wadaska et al. | 加州大学洛杉矶分校（美国）等 2 家 | Demonstration of Fast OTA Chirp-Based Beam Training Using Analog TTD Array with Millimeter Wave Testbed for Applications in Radar Systems | 纯时延阵 | 毫米波 | IEEE CICC |
| [T112](https://ieeexplore.ieee.org/document/10845820/) | 2025 | Gui Zhou et al. | 埃尔朗根-纽伦堡大学（德国）等 3 家 | Radar Rainbow Beams for Wideband mmWave Communication: Beam Training and Tracking | 纯时延阵 | 毫米波 | IEEE JSAC |
| [T119](https://doi.org/10.1109/SPAWC66079.2025.11143514) | 2025 | Yoni Bartal et al. | 内盖夫本-古里安大学（以色列）等 4 家 | Multiuser Localization with Leaky Wave Antennas | 准真时延 | THz | IEEE SPAWC |
| [T121](https://ieeexplore.ieee.org/document/11149018/) | 2025 | Qiushi Liang et al. | 上海交通大学（中国） | CFARNet: Learning-Based High-Resolution Multi-Target Detection for Rainbow Beam Radar | 相时联合阵 | 毫米波 | IEEE ICC |
| [T126](https://ieeexplore.ieee.org/document/11067952/) | 2025 | Yen-Chin Wang & Danijela Cabric | 加州大学洛杉矶分校（美国） | Initial Access Design for Millimeter Wave IoT Networks Based on Rainbow Link Protocol | 纯时延阵 | 毫米波 | IEEE IoT-J |
| [T133](https://dl.acm.org/doi/10.1145/3704413.3764470) | 2025 | Ish Kumar Jain et al. | 伦斯勒理工学院（美国）等 2 家 | FlexLink: Decoupling Control and Data Beams for Next-Generation Wideband Networks | 时延-相位联合预编码 | 跨频段/通用 | ACM MobiHoc |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | 内盖夫本-古里安大学（以色列）等 4 家 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | 准真时延 | THz | IEEE TWC |
| [T137](http://arxiv.org/abs/2512.18600) | 2025 | Juha Park et al. | 高丽大学（韩国）等 2 家 | Embracing Beam-Squint Effects for Wideband LEO Satellite Communications: A 3D Rainbow Beamforming Approach | 相时联合阵 | 未限定 | arXiv |
| [T139](https://ieeexplore.ieee.org/document/11334174/) | 2026 | Muhammad Qurratulain Khan et al. | 德累斯顿工业大学（德国） | Frequency-Dependent Beamforming and Beam Training for XL-MIMO With Practical TTDs | 时延-相位联合预编码 | 未限定 | IEEE WCL |
| [T141](https://doi.org/10.23919/NRSM68586.2026.11551087) | 2026 | Qiufeng Rui et al. | 普林斯顿大学（美国）等 2 家 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | 准真时延 | sub-6 GHz | USNC-URSI NRSM |
| [T143](https://ieeexplore.ieee.org/document/11389848/) | 2026 | Cong Yu et al. | 北京交通大学（中国）等 4 家 | Low-Overhead Sensing-Aided Communication with Frequency-Compensated Rainbow Beams | 纯时延阵 | 未限定 | IEEE TCOM |
| [T144](https://ieeexplore.ieee.org/document/11447364/) | 2026 | Yeyue Cai et al. | 上海交通大学（中国） | Hybrid Near/Far-Field Frequency-Dependent Beamforming via Phase-Time Arrays With Single RF Chain | 相时联合阵 | 未限定 | IEEE TWC |
| [T145](https://ieeexplore.ieee.org/document/11422914/) | 2026 | Yeyue Cai et al. | 上海交通大学（中国） | SPOT: Single-Shot Positioning via Trainable Near-Field Rainbow Beamforming | 相时联合阵 | 未限定 | IEEE WCL |
| [T148](https://ieeexplore.ieee.org/document/11555563/) | 2026 | Qiushi Liang et al. | 上海交通大学（中国） | MARBLE-Net: Learning to Localize in Multipath Environment with Adaptive Rainbow Beams | 纯时延阵 | 未限定 | IEEE WCNC |
| [T150](http://arxiv.org/abs/2604.21022) | 2026 | Tyler Ikehara et al. | 纽约大学（美国）等 3 家 | The Radon Transform, True Time Delay Beamforming, and Ultra-Wideband Antenna Arrays (Invited Paper) | 纯时延阵 | 未限定 | arXiv |
| [T155](http://arxiv.org/abs/2605.06930) | 2026 | Ibrahim Pehlivan & Danijela Cabric | 加州大学洛杉矶分校（美国） | Homomorphic Directional Beamforming with Analog True Time Delay Arrays | 相时联合阵 | 未限定 | arXiv |
| [T160](https://ieeexplore.ieee.org/document/11441973/) | 2026 | Juha Park et al. | 高丽大学（韩国）等 2 家 | Beyond Beam Sweeping: One-Shot Satellite Acquisition With Doppler-Aware Rainbow Beamforming | 不涉及 | 未限定 | IEEE TVT |
| [T161](https://ieeexplore.ieee.org/document/11646580/) | 2026 | Kitae Kang et al. | 世宗大学（韩国） | Two-Stage High-Resolution AoA Estimation with Rainbow Beams | 纯时延阵 | 未限定 | IEEE Access |
| [T166](https://ieeexplore.ieee.org/document/11738913/) | 2026 | Juha Park et al. | 高丽大学（韩国）等 4 家 | Rainbow Beamforming for Wideband LEO Satellite Communications: Principles, Applications, and Technical Challenges | 不涉及 | 未限定 | IEEE Commun. Mag. |

* * *

## 预编码、斜视抑制与近场

时延-相位联合预编码、波束分裂抑制，以及近场宽带场景下的距离-角度耦合与波束散焦问题。

| 编号 | 年份 | 首作者 | 单位 | 工作 | 相时结构 | 频段 | 出处 |
|---|---|---|---|---|---|---|---|
| [T006](https://ieeexplore.ieee.org/document/8443598/) | 2018 | Bolei Wang et al. | 清华大学（中国）等 5 家 | Spatial-Wideband Effect in Massive MIMO with Application in mmWave Systems | 不涉及 | 毫米波 | IEEE Commun. Mag. |
| [T011](https://ieeexplore.ieee.org/document/9014304/?arnumber=9014304) | 2019 | Jingbo Tan & Linglong Dai | 清华大学（中国）等 2 家 | Delay-Phase Precoding for THz Massive MIMO with Beam Split | 时延-相位联合预编码 | THz | IEEE GLOBECOM |
| [T018](https://ieeexplore.ieee.org/document/9003298/) | 2020 | Bangzhao Zhai et al. | 上海交通大学（中国） | THzPrism : Frequency-Based Beam Spreading for Terahertz Communication Systems | 纯时延阵 | THz | IEEE WCL |
| [T036](http://arxiv.org/abs/2112.04188) | 2021 | Sang-Hyun Park et al. | 延世大学（韩国）等 3 家 | Beam Squint in Ultra-wideband mmWave Systems: RF Lens Array vs. Phase-Shifter-Based Array | 纯相移（对照） | 毫米波 | arXiv |
| [T039](https://ieeexplore.ieee.org/document/9839132/) | 2022 | Dang Qua Nguyen & Taejoon Kim | 堪萨斯大学（美国） | Joint Delay and Phase Precoding Under True-Time Delay Constraints for THz Massive MIMO | 相时联合阵 | THz | IEEE ICC |
| [T040](https://doi.org/10.1109/ACCESS.2022.3190418) | 2022 | Vishnu V. Ratnam et al. | 南加州大学（美国） | Joint Phase-Time Arrays: A Paradigm for Frequency-Dependent Analog Beamforming in 6G | 相时联合阵 | 跨频段/通用 | IEEE Access |
| [T042](https://doi.org/10.1109/ACCESS.2022.3200334) | 2022 | Ahmad Alammouri et al. | 北卡罗来纳州立大学（美国）等 3 家 | Extending Uplink Coverage of mmWave and Terahertz Systems Through Joint Phase-Time Arrays | 相时联合阵 | 跨频段/通用 | IEEE Access |
| [T043](http://arxiv.org/abs/2102.05211) | 2022 | Linglong Dai et al. | 清华大学（中国）等 5 家 | Delay-Phase Precoding for Wideband THz Massive MIMO | 时延-相位联合预编码 | THz | IEEE TWC |
| [T052](https://doi.org/10.1109/TBC.2022.3205214) | 2023 | Yezeng Wu et al. | 华中科技大学（中国）等 3 家 | 3-D Hybrid Beamforming for Terahertz Broadband Communication System With Beam Squint | 纯时延阵 | THz | IEEE TBC |
| [T053](https://doi.org/10.1109/LWC.2022.3233566) | 2023 | Yu Zhang & Ahmed Alkhateeb | 亚利桑那州立大学（美国） | Deep Learning of Near Field Beam Focusing in Terahertz Wideband Massive MIMO Systems | 纯时延阵 | THz | IEEE WCL |
| [T054](https://ieeexplore.ieee.org/document/10058989/?arnumber=10058989) | 2023 | Feifei Gao et al. | 清华大学（中国）等 3 家 | Integrated Sensing and Communications With Joint Beam-Squint and Beam-Split for mmWave/THz Massive MIMO | 纯时延阵 | 跨频段/通用 | IEEE TCOM |
| [T057](https://ieeexplore.ieee.org/document/9957130/) | 2023 | Mingyao Cui et al. | 清华大学（中国）等 2 家 | Near-Field Rainbow: Wideband Beam Training for XL-MIMO | 不涉及 | 未限定 | IEEE TWC |
| [T059](https://ieeexplore.ieee.org/document/10025717/) | 2023 | Naga Sasikanth Mannem et al. | 佐治亚理工学院（美国） | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | 相时联合阵 | 跨频段/通用 | IEEE JSSC |
| [T063](https://ieeexplore.ieee.org/document/10369780/) | 2023 | Shilong Jia et al. | 电子科技大学（中国）等 2 家 | Optical True Time Delay Compensation Network-Based Beam Tracking for THz Massive MIMO Systems | 准真时延 | THz | ACP/POEM |
| [T064](https://ieeexplore.ieee.org/document/10437313/?arnumber=10437313) | 2023 | Zidong Wu & Linglong Dai | 清华大学（中国）等 2 家 | Delay-Phase Precoding to Alleviate Beam Defocus Effect for Circular Arrays | 时延-相位联合预编码 | 跨频段/通用 | IEEE GLOBECOM |
| [T074](https://ieeexplore.ieee.org/document/10271123/?arnumber=10271123) | 2024 | Hongliang Luo et al. | 清华大学（中国）等 4 家 | Beam Squint Assisted User Localization in Near-Field Integrated Sensing and Communications Systems | 纯时延阵 | 未限定 | IEEE TWC |
| [T076](https://ieeexplore.ieee.org/document/10399817/?arnumber=10399817) | 2024 | Zidong Wu & Linglong Dai | 清华大学（中国）等 2 家 | The Manifestation of Spatial Wideband Effect in Circular Array: From Beam Split to Beam Defocus | 时延-相位联合预编码 | 跨频段/通用 | IEEE TCOM |
| [T079](https://ieeexplore.ieee.org/document/10458958/?arnumber=10458958) | 2024 | Zhaolin Wang et al. | 伦敦玛丽女王大学（英国）等 3 家 | TTD Configurations for Near-Field Beamforming: Parallel, Serial, or Hybrid? | 纯时延阵 | 未限定 | IEEE TCOM |
| [T081](https://ieeexplore.ieee.org/document/10354007/) | 2024 | Akram Najjar et al. | 杜伊斯堡-埃森大学（德国） | Hybrid Delay-Phase Precoding in Wideband UM-MIMO Systems Under True Time Delay and Phase Shifter Hardware Limitations | 时延-相位联合预编码 | THz | IEEE TWC |
| [T083](https://ieeexplore.ieee.org/document/10623889/?arnumber=10623889) | 2024 | Jinyang Li et al. | 西安电子科技大学（中国）等 2 家 | User Sensing in RIS-aided Wideband mmWave System with Beam-Squint and Beam-Split | 纯时延阵 | 毫米波 | IEEE TCOM |
| [T084](https://ieeexplore.ieee.org/document/10433130/?arnumber=10433130) | 2024 | Hongliang Luo et al. | 清华大学（中国）等 4 家 | YOLO: An Efficient Terahertz Band Integrated Sensing and Communications Scheme With Beam Squint | 纯时延阵 | THz | IEEE TWC |
| [T085](https://ieeexplore.ieee.org/document/10757955/?arnumber=10757955) | 2024 | Ozlem Yildiz et al. | 纽约大学（美国） | 3D Beamforming Through Joint Phase-Time Arrays | 相时联合阵 | 跨频段/通用 | IEEE VTC |
| [T086](https://ieeexplore.ieee.org/document/10942922/) | 2024 | Jianhua Mo et al. | 三星美国研究院（美国） | Beamforming with Joint Phase and Time Array: System Design, Prototyping and Performance | 相时联合阵 | 毫米波 | Asilomar |
| [T087](https://ieeexplore.ieee.org/document/10658995/) | 2024 | Junhan Xie et al. | 电子科技大学（中国） | Cross Near- and Far-Field Beamforming for Wideband Multi-User Terahertz Communications | 不涉及 | THz | IEEE CL |
| [T088](https://ieeexplore.ieee.org/document/10534040/?arnumber=10534040&tag=1) | 2024 | Dang Qua Nguyen & Taejoon Kim | 堪萨斯大学（美国） | Joint Delay-Phase Precoding Under True-Time Delay Constraints in Wideband Sub-THz Hybrid Massive MIMO Systems | 时延-相位联合预编码 | 跨频段/通用 | IEEE TCOM |
| [T089](https://ieeexplore.ieee.org/document/10942936/) | 2024 | Ibrahim Pehlivan et al. | 加州大学洛杉矶分校（美国）等 2 家 | Near-Field Beam Training with Analog Extremely Large True-Time-Delay Arrays: (Invited Paper) | 纯时延阵 | 毫米波 | Asilomar |
| [T090](https://ieeexplore.ieee.org/document/10541333/?arnumber=10541333) | 2024 | Mingyao Cui & Linglong Dai | 清华大学（中国） | Near-Field Wideband Beamforming for Extremely Large Antenna Arrays | 时延-相位联合预编码 | THz | IEEE TWC |
| [T091](https://ieeexplore.ieee.org/document/10869754/?arnumber=10869754) | 2024 | Ming Ren & Weixia Zou | 北京邮电大学（中国） | 3-D Hybrid Beamforming Based on Time Delay Compensation Network | 纯时延阵 | 跨频段/通用 | IEEE AUTEEE |
| [T092](https://ieeexplore.ieee.org/document/10791408/?arnumber=10791408) | 2024 | Hao Lei et al. | 北京交通大学（中国）等 4 家 | Deep Learning Based Near-Field User Localization with Beam Squint in Wideband XL-MIMO Systems | 纯时延阵 | 未限定 | IEEE TWC |
| [T093](https://ieeexplore.ieee.org/document/10723247) | 2024 | Yunhui Guo et al. | 西安电子科技大学（中国）等 3 家 | Wideband Beamforming for Near-Field Communications With Circular Arrays | 纯时延阵 | 未限定 | IEEE TWC |
| [T094](https://dl.acm.org/doi/10.1145/3636534.3698869) | 2024 | Ish Kumar Jain et al. | 加州大学圣迭戈分校（美国）等 2 家 | FlexLink Demo: Flexible Frequency-Dependent Multi-Beamforming with Delay-Phased Array | 时延-相位联合预编码 | 未限定 | ACM MobiCom |
| [T095](https://ieeexplore.ieee.org/document/10751783/) | 2025 | Hsienchih Ting et al. | 伦敦玛丽女王大学（英国） | Adaptive TTD Configurations for Near-Field Communications: An Unsupervised Transformer Approach | 纯时延阵 | 未限定 | IEEE TWC |
| [T096](https://ieeexplore.ieee.org/document/10587118/?arnumber=10587118&tag=1) | 2025 | Zhaolin Wang et al. | 伦敦玛丽女王大学（英国）等 3 家 | Beamfocusing Optimization for Near-Field Wideband Multi-User Communications | 纯时延阵 | 未限定 | IEEE TCOM |
| [T097](https://ieeexplore.ieee.org/document/10993167/) | 2025 | Kyohei Ueda & Koichi Adachi | 电气通信大学（日本） | Direction of Arrival Estimation Through Joint Phase-Time Arrays | 相时联合阵 | 未限定 | IEEE ICOIN |
| [T098](https://ieeexplore.ieee.org/document/10858156/?arnumber=10858156) | 2025 | Qimei Chen et al. | 武汉大学（中国）等 2 家 | Exploiting Beam Split Effect on Wideband Beam Alignment: A Deep Unfolding based Posterior Matching Approach | 纯时延阵 | 跨频段/通用 | IEEE JSAC |
| [T100](https://ieeexplore.ieee.org/document/10934783/?arnumber=10934783&tag=1) | 2025 | Xiangrong Wang et al. | 北京航空航天大学（中国）等 4 家 | Wideband Near-Field Integrated Sensing and Communications: A hybrid precoding perspective | 不涉及 | 未限定 | IEEE SPM |
| [T101](https://jeit.ac.cn/en/article/doi/10.11999/JEIT240789) | 2025 | H. a. O. Wanming et al. | 郑州大学（中国）等 3 家 | Fast Sensing Method Based on Beam Squint and Beam Split of Terahertz Reflective Intelligent Surfaces | 纯时延阵 | THz | 电子与信息学报 |
| [T102](https://ieeexplore.ieee.org/document/10786241/) | 2025 | Tianyue Zheng et al. | 清华大学（中国）等 2 家 | Near-Field Wideband Beam Training Based on Distance-Dependent Beam Split | 纯时延阵 | 未限定 | IEEE TWC |
| [T105](https://ieeexplore.ieee.org/document/10961432/) | 2025 | T Siva Kumar et al. | 库马拉萨米工程学院（印度） | Delay-Phase Optimization for Hybrid Precoding in WideBand Massive MIMO System* | 时延-相位联合预编码 | THz | IEEE ICVADV |
| [T107](https://ieeexplore.ieee.org/document/10978711/) | 2025 | Yeyue Cai et al. | 上海交通大学（中国） | Frequency-Dependent Beamforming for Hybrid Near-Far Field Communications Through Joint Phase-Time Arrays | 相时联合阵 | 未限定 | IEEE WCNC |
| [T110](https://ieeexplore.ieee.org/document/10858304/) | 2025 | Torge Mewes et al. | 德累斯顿工业大学（德国） | Beam Squint Reduction by Combining Phased Subarrays With True Time Delays in Baseband | 纯时延阵 | 未限定 | IEEE WCL |
| [T114](http://arxiv.org/abs/2504.18855) | 2025 | Yuhang Chen et al. | 上海交通大学（中国） | Cross Far- and Near-Field Beam Management Technologies in Millimeter-Wave and Terahertz MIMO Systems | 不涉及 | 跨频段/通用 | arXiv |
| [T117](https://arxiv.org/abs/2506.19381) | 2025 | Mehdi Monemi et al. | 奥卢大学（芬兰）等 3 家 | Beam Squint Mitigation in Wideband Hybrid Beamformers: Full-TTD, Sparse-TTD, or Non-TTD? | 纯时延阵 | 跨频段/通用 | — |
| [T118](https://ieeexplore.ieee.org/document/11143537/) | 2025 | Roman Klus et al. | 坦佩雷大学（芬兰）等 2 家 | Deep Learning Based Near-Field Positioning in True-Time-Delay Array Systems | 纯时延阵 | 毫米波 | IEEE SPAWC |
| [T122](https://onlinelibrary.wiley.com/doi/abs/10.1002/ett.70234) | 2025 | Liyuan Zhang et al. | 广西电网有限责任公司（中国） | Near-Field Beamforming for Terahertz Communications With NLG and Massive MIMO | 纯相移（对照） | 跨频段/通用 | ETT |
| [T124](https://ieeexplore.ieee.org/document/11146688/) | 2025 | Zhide Zhang et al. | 哈尔滨工业大学（中国）等 3 家 | Cramér-Rao Bound Optimization for Near-Field Wideband ISAC: Delay-Phase Precoding for Beam Squint Mitigation | 时延-相位联合预编码 | 未限定 | IEEE WCL |
| [T125](https://ieeexplore.ieee.org/document/10970425/) | 2025 | Jieni Zhang et al. | 东南大学（中国）等 6 家 | Delay Alignment Modulation With Hybrid Analog/Digital Beamforming for Millimeter Wave and Terahertz Communications | 不涉及 | 跨频段/通用 | IEEE TWC |
| [T129](http://arxiv.org/abs/2509.14850) | 2025 | Aibiao Zhang et al. | 哈尔滨工业大学（中国） | Beam Squint Assisted Joint Angle-Distance Localization for Near-Field Communications | 纯时延阵 | 跨频段/通用 | arXiv |
| [T132](https://ieeexplore.ieee.org/document/10970022/) | 2025 | Mingming Duan et al. | 西安电子科技大学（中国）等 3 家 | Channel Estimation and Hybrid Precoding for Massive MIMO-OTFS System With Doubly Squint | 不涉及 | 毫米波 | IEEE TCOM |
| [T134](https://ieeexplore.ieee.org/document/11193673/) | 2025 | Young-Han Nam et al. | 三星美国研究院（美国） | Joint Phase Time Array: Opportunities, Challenges, and System Design Considerations | 相时联合阵 | 毫米波 | IEEE Commun. Mag. |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | 内盖夫本-古里安大学（以色列）等 4 家 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | 准真时延 | THz | IEEE TWC |
| [T137](http://arxiv.org/abs/2512.18600) | 2025 | Juha Park et al. | 高丽大学（韩国）等 2 家 | Embracing Beam-Squint Effects for Wideband LEO Satellite Communications: A 3D Rainbow Beamforming Approach | 相时联合阵 | 未限定 | arXiv |
| [T138](https://doi.org/10.1007/s11277-025-11891-4) | 2025 | J. Kavitha et al. | SRM 科学技术学院（印度）等 2 家 | Delay-Phase Joint Optimization for Wideband Hybrid Precoding Massive MIMO Systems with Angular Spread | 时延-相位联合预编码 | THz | Wireless Pers. Commun. |
| [T139](https://ieeexplore.ieee.org/document/11334174/) | 2026 | Muhammad Qurratulain Khan et al. | 德累斯顿工业大学（德国） | Frequency-Dependent Beamforming and Beam Training for XL-MIMO With Practical TTDs | 时延-相位联合预编码 | 未限定 | IEEE WCL |
| [T140](https://ieeexplore.ieee.org/document/11339963/) | 2026 | Damir Salakhov et al. | 因诺波利斯大学（俄罗斯）等 3 家 | TTD-Based Hybrid Beamforming for Multi-User Near-Field Communications: A Riemannian Optimization Approach | 纯时延阵 | 未限定 | IEEE OJ-COMS |
| [T144](https://ieeexplore.ieee.org/document/11447364/) | 2026 | Yeyue Cai et al. | 上海交通大学（中国） | Hybrid Near/Far-Field Frequency-Dependent Beamforming via Phase-Time Arrays With Single RF Chain | 相时联合阵 | 未限定 | IEEE TWC |
| [T149](https://www.nature.com/articles/s44459-026-00026-1) | 2026 | Bitan Banerjee et al. | 德累斯顿工业大学（德国）等 2 家 | Volumetric beam focusing: a new paradigm in extreme MIMO | 不涉及 | 未限定 | npj Wireless Technol. |
| [T151](https://ieeexplore.ieee.org/document/11534304/) | 2026 | Fadi F.M. Qaid et al. | 法赫德国王石油与矿产大学（沙特阿拉伯）等 2 家 | A Hardware-Efficient Hybrid Beamforming Architecture for Near-Field Beam Training in 6G Wideband XL-MIMO Systems | 时延-相位联合预编码 | 跨频段/通用 | IEEE OJ-COMS |
| [T152](https://link.springer.com/10.1007/s11432-025-4884-2) | 2026 | Shan Jiang et al. | 紫金山实验室（中国）等 2 家 | Design of a wideband phased array using true-time-delay and phase-shifter (TTD-PS) hybrid beamforming for beam squint mitigation | 相时联合阵 | 厘米波（C/X/Ku） | Sci. China Inf. Sci. |
| [T153](https://ieeexplore.ieee.org/document/11531197/) | 2026 | Muhammad Qurratulain Khan et al. | 德累斯顿工业大学（德国） | Mitigating Beam Squint in Wideband Transmission: A Hardware-Aware TTD Precoding for XL Arrays | 时延-相位联合预编码 | 未限定 | IEEE TWC |
| [T156](https://doi.org/10.1109/INFOCOM59046.2026.11571374) | 2026 | Qiufeng Rui et al. | 普林斯顿大学（美国） | WiFocus: Bandwidth-Aware Beam Focusing in Wideband Sub-Terahertz Wireless Networks | 纯相移（对照） | sub-THz | IEEE INFOCOM |
| [T159](https://ieeexplore.ieee.org/document/11577735/) | 2026 | Dong Ruan et al. | 北京邮电大学（中国）等 2 家 | Deep Learning-Based TTD Hybrid Beamforming for Wideband Near-Field UCA Systems | 纯时延阵 | 未限定 | IEEE WCL |
| [T165](https://ieeexplore.ieee.org/document/11721147/) | 2026 | Do Ngoc Tuan et al. | 菲尼卡大学（越南） | Pose-Aware CVaR-Certified Delay-Phase Precoding for Near-Field Wideband THz Links | 时延-相位联合预编码 | THz | IEEE CL |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | 韩国科学技术院（韩国）等 3 家 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | 相时联合阵 | 毫米波 | IEEE MWTL |

* * *

## 感知定位与系统理论

以波束斜视作为定位信息来源的感知与通感一体化工作，以及容量、界、波形与协议层面的系统研究。

| 编号 | 年份 | 首作者 | 单位 | 工作 | 相时结构 | 频段 | 出处 |
|---|---|---|---|---|---|---|---|
| [T001](http://ieeexplore.ieee.org/document/7394105/) | 2016 | Ruth Rotman et al. | 特拉维夫大学（以色列） | True Time Delay in Phased Arrays | 准真时延 | 未限定 | Proc. IEEE |
| [T023](https://doi.org/10.1109/TWC.2020.3036945) | 2021 | Y. Chen et al. | 华中科技大学（中国）等 3 家 | Hybrid precoding for wideband millimeter wave MIMO systems in the presence of beam squint | 不涉及 | 毫米波 | IEEE TWC |
| [T028](https://ieeexplore.ieee.org/document/9500385/) (bg) | 2021 | Yunchou Xing & Theodore S. Rappaport | 纽约大学（美国） | Propagation Measurements and Path Loss Models for sub-THz in Urban Microcells | 不涉及 | sub-THz | IEEE ICC |
| [T029](https://ieeexplore.ieee.org/document/9399121/) (bg) | 2021 | Bangzhao Zhai et al. | 上海交通大学（中国） | SS-OFDMA: Spatial-Spread Orthogonal Frequency Division Multiple Access for Terahertz Networks | 纯相移（对照） | THz | IEEE JSAC |
| [T032](https://ieeexplore.ieee.org/document/9604997/) | 2021 | Veljko Boljanovic & Danijela Cabric | 加州大学洛杉矶分校（美国） | Compressive Estimation of Wideband mmW Channel using Analog True-Time-Delay Array | 纯时延阵 | 未限定 | 2021 IEEE Workshop on Sign… |
| [T033](https://ieeexplore.ieee.org/document/9665432/) (bg) | 2021 | Zhi Chen et al. | 电子科技大学（中国）等 4 家 | Terahertz Wireless Communications for 2030 and Beyond: A Cutting-Edge Frontier | 不涉及 | 跨频段/通用 | IEEE Commun. Mag. |
| [T034](https://ieeexplore.ieee.org/document/9558848/) (bg) | 2021 | Yunchou Xing & Theodore S. Rappaport | 纽约大学（美国） | Millimeter Wave and Terahertz Urban Microcell Propagation Measurements and Models | 不涉及 | sub-THz | IEEE CL |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | 普林斯顿大学（美国）等 2 家 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | 准真时延 | THz | IEEE JSSC |
| [T037](https://ieeexplore.ieee.org/document/9618776/) (bg) | 2022 | Ho-Jin Song & Namyoon Lee | 浦项工科大学（韩国） | Terahertz Communications: Challenges in the Next Decade | 准真时延 | THz | IEEE TTHz |
| [T054](https://ieeexplore.ieee.org/document/10058989/?arnumber=10058989) | 2023 | Feifei Gao et al. | 清华大学（中国）等 3 家 | Integrated Sensing and Communications With Joint Beam-Squint and Beam-Split for mmWave/THz Massive MIMO | 纯时延阵 | 跨频段/通用 | IEEE TCOM |
| [T056](https://doi.org/10.1109/ICASSP49357.2023.10094643) | 2023 | Veljko Boljanovic & Danijela Cabric | 加州大学洛杉矶分校（美国） | Joint Millimeter-Wave AoD and AoA Estimation Using one OFDM Symbol and Frequency-Dependent Beams | 纯时延阵 | 毫米波 | IEEE ICASSP |
| [T059](https://ieeexplore.ieee.org/document/10025717/) | 2023 | Naga Sasikanth Mannem et al. | 佐治亚理工学院（美国） | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | 相时联合阵 | 跨频段/通用 | IEEE JSSC |
| [T062](https://doi.org/10.1109/TNET.2023.3321641) | 2023 | Chia-Yi Yeh et al. | 布朗大学（美国）等 5 家 | Security and Angle-Frequency Coupling in Terahertz WLANs | 准真时延 | THz | IEEE/ACM ToN |
| [T069](https://ieeexplore.ieee.org/document/10646302/) | 2024 | Carl Collmann et al. | 德累斯顿工业大学（德国） | Angle-of-Departure Estimation Algorithms for True-Time-Delay Antenna Arrays with Software-Defined Radio | 纯时延阵 | 未限定 | IEEE JC&S |
| [T073](https://ieeexplore.ieee.org/document/10571276/?arnumber=10571276) | 2024 | Gui Zhou et al. | 埃尔朗根-纽伦堡大学（德国）等 3 家 | Rainbow Beams for Wideband mmWave Radar: Beam Training | 纯时延阵 | 毫米波 | IEEE WCNC |
| [T074](https://ieeexplore.ieee.org/document/10271123/?arnumber=10271123) | 2024 | Hongliang Luo et al. | 清华大学（中国）等 4 家 | Beam Squint Assisted User Localization in Near-Field Integrated Sensing and Communications Systems | 纯时延阵 | 未限定 | IEEE TWC |
| [T075](https://ieeexplore.ieee.org/document/10592328/?arnumber=10592328) | 2024 | Fan Zhang et al. | 清华大学（中国）等 4 家 | Multicarrier Waveform Design for mmWave/THz Integrated Sensing and Communication | 不涉及 | 跨频段/通用 | IEEE IWCMC |
| [T077](https://ieeexplore.ieee.org/document/10600032/?arnumber=10600032) | 2024 | Qiuyan Xu et al. | 华盛顿州立大学（美国）等 2 家 | A 10ns Delay Range 1.5GHz BW True-Time-Delay Array-Based Passive-Active Signal Combiner with Negative-Cap Stabilized RAMP for Fast Precise Localization | 纯时延阵 | sub-6 GHz | IEEE RFIC |
| [T082](https://ieeexplore.ieee.org/document/10666249) | 2024 | Yang Miao et al. | 特文特大学（荷兰）等 2 家 | Investigating the Bistatic Sensing Capability of a Broadcasting 5G-NR BS and a True-Time-Delay Array UE | 纯时延阵 | 未限定 | IEEE COMCAS |
| [T083](https://ieeexplore.ieee.org/document/10623889/?arnumber=10623889) | 2024 | Jinyang Li et al. | 西安电子科技大学（中国）等 2 家 | User Sensing in RIS-aided Wideband mmWave System with Beam-Squint and Beam-Split | 纯时延阵 | 毫米波 | IEEE TCOM |
| [T084](https://ieeexplore.ieee.org/document/10433130/?arnumber=10433130) | 2024 | Hongliang Luo et al. | 清华大学（中国）等 4 家 | YOLO: An Efficient Terahertz Band Integrated Sensing and Communications Scheme With Beam Squint | 纯时延阵 | THz | IEEE TWC |
| [T092](https://ieeexplore.ieee.org/document/10791408/?arnumber=10791408) | 2024 | Hao Lei et al. | 北京交通大学（中国）等 4 家 | Deep Learning Based Near-Field User Localization with Beam Squint in Wideband XL-MIMO Systems | 纯时延阵 | 未限定 | IEEE TWC |
| [T097](https://ieeexplore.ieee.org/document/10993167/) | 2025 | Kyohei Ueda & Koichi Adachi | 电气通信大学（日本） | Direction of Arrival Estimation Through Joint Phase-Time Arrays | 相时联合阵 | 未限定 | IEEE ICOIN |
| [T100](https://ieeexplore.ieee.org/document/10934783/?arnumber=10934783&tag=1) | 2025 | Xiangrong Wang et al. | 北京航空航天大学（中国）等 4 家 | Wideband Near-Field Integrated Sensing and Communications: A hybrid precoding perspective | 不涉及 | 未限定 | IEEE SPM |
| [T101](https://jeit.ac.cn/en/article/doi/10.11999/JEIT240789) | 2025 | H. a. O. Wanming et al. | 郑州大学（中国）等 3 家 | Fast Sensing Method Based on Beam Squint and Beam Split of Terahertz Reflective Intelligent Surfaces | 纯时延阵 | THz | 电子与信息学报 |
| [T103](https://ieeexplore.ieee.org/document/10931777/?arnumber=10931777&tag=1) | 2025 | Qiuyan Xu et al. | 华盛顿州立大学（美国）等 3 家 | A TTD-Based Fast Precise Localization Enabled by Passive–Active Signal Combiner With Negative-Capacitance Stabilized RAMP | 纯时延阵 | sub-6 GHz | IEEE JSSC |
| [T104](https://doi.org/10.1109/WCNC61545.2025.10978809) | 2025 | Mr Chenhao Luo & Dr Aimin Tang | 上海交通大学（中国） | An Efficient Joint Angle and Range Estimation Scheme for THz ISAC Systems With Single RF Chain | 纯相移（对照） | THz | IEEE WCNC |
| [T108](https://ieeexplore.ieee.org/document/10811819/) | 2025 | Wenhao Wang et al. | 华东师范大学（中国）等 4 家 | Optimal Resource Allocation Design for Wideband Integrated Sensing and Communication Systems | 纯时延阵 | 未限定 | IEEE TWC |
| [T111](https://ieeexplore.ieee.org/document/10983769/) | 2025 | Aditya Wadaska et al. | 加州大学洛杉矶分校（美国）等 2 家 | Demonstration of Fast OTA Chirp-Based Beam Training Using Analog TTD Array with Millimeter Wave Testbed for Applications in Radar Systems | 纯时延阵 | 毫米波 | IEEE CICC |
| [T112](https://ieeexplore.ieee.org/document/10845820/) | 2025 | Gui Zhou et al. | 埃尔朗根-纽伦堡大学（德国）等 3 家 | Radar Rainbow Beams for Wideband mmWave Communication: Beam Training and Tracking | 纯时延阵 | 毫米波 | IEEE JSAC |
| [T118](https://ieeexplore.ieee.org/document/11143537/) | 2025 | Roman Klus et al. | 坦佩雷大学（芬兰）等 2 家 | Deep Learning Based Near-Field Positioning in True-Time-Delay Array Systems | 纯时延阵 | 毫米波 | IEEE SPAWC |
| [T119](https://doi.org/10.1109/SPAWC66079.2025.11143514) | 2025 | Yoni Bartal et al. | 内盖夫本-古里安大学（以色列）等 4 家 | Multiuser Localization with Leaky Wave Antennas | 准真时延 | THz | IEEE SPAWC |
| [T120](https://ieeexplore.ieee.org/document/11167932/) (bg) | 2025 | Qiaoyu Chen et al. | 南京师范大学（中国）等 2 家 | Calibration for Multibeam Time-Modulated Array Antenna with Low Sidelobe Levels | 不涉及 | 未限定 | IEEE iWEM |
| [T121](https://ieeexplore.ieee.org/document/11149018/) | 2025 | Qiushi Liang et al. | 上海交通大学（中国） | CFARNet: Learning-Based High-Resolution Multi-Target Detection for Rainbow Beam Radar | 相时联合阵 | 毫米波 | IEEE ICC |
| [T123](https://www.nature.com/articles/s41467-025-62854-z) | 2025 | Mian Wang et al. | 清华大学（中国）等 2 家 | Frequency-comb-steered ultrawideband quasi-true-time-delay beamformer for integrated sensing and communication | 准真时延 | sub-6 GHz | Nat. Commun. |
| [T124](https://ieeexplore.ieee.org/document/11146688/) | 2025 | Zhide Zhang et al. | 哈尔滨工业大学（中国）等 3 家 | Cramér-Rao Bound Optimization for Near-Field Wideband ISAC: Delay-Phase Precoding for Beam Squint Mitigation | 时延-相位联合预编码 | 未限定 | IEEE WCL |
| [T129](http://arxiv.org/abs/2509.14850) | 2025 | Aibiao Zhang et al. | 哈尔滨工业大学（中国） | Beam Squint Assisted Joint Angle-Distance Localization for Near-Field Communications | 纯时延阵 | 跨频段/通用 | arXiv |
| [T131](https://ieeexplore.ieee.org/document/11215604/) (bg) | 2025 | Tong Wu et al. | 上海交通大学（中国） | A Single-Channel FMCW Radar Based on 1-bit Time-modulated Array | 不涉及 | 未限定 | IEEE TAP |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | 内盖夫本-古里安大学（以色列）等 4 家 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | 准真时延 | THz | IEEE TWC |
| [T142](http://arxiv.org/abs/2601.03735) | 2026 | Carl Collmann et al. | 德累斯顿工业大学（德国） | Cramer-Rao Bound for Angle of Arrival Estimates in True-Time-Delay Systems | 纯时延阵 | 未限定 | arXiv |
| [T154](https://ieeexplore.ieee.org/document/11464689/) | 2026 | Lei Wang et al. | 阿尔托大学（芬兰） | Near-Field Wideband Beamforming for ISAC via Algorithm Unrolling | 不涉及 | 未限定 | IEEE ICASSP |
| [T158](https://ieeexplore.ieee.org/document/11548540/) | 2026 | Masahiro Takigawa et al. | KDDI 研究所（日本） | A preliminary evaluation on uplink coverage extension in millimeter wave communication using repeater with TTD array | 相时联合阵 | 毫米波 | IEICE Communications Express |
| [T162](https://www.nature.com/articles/s44459-026-00058-7) | 2026 | Vahid Yazdnian & Yasaman Ghasempour | 普林斯顿大学（美国） | Wireless wavefront shaping for non-coherent few-shot near-field localization | 不涉及 | 未限定 | npj Wireless Technol. |
| [T164](https://ieeexplore.ieee.org/document/11778039/) | 2026 | Ibrahim Pehlivan & Danijela Cabric | 加州大学洛杉矶分校（美国） | Homomorphic Directional Beamforming for Analog True-Time-Delay Arrays with Parameter Learning | 纯时延阵 | 未限定 | 2026 29th International Wo… |
| [T167](https://arxiv.org/abs/2605.04919) | 2026 | Ming Gao et al. | 上海交通大学（中国） | Phase-Time Array Enabled Multistatic Sensing with Multi-Level Fusion for UAV Localization | 相时联合阵 | 未限定 | arXiv |
| [T168](https://ieeexplore.ieee.org/document/11797724/) (bg) | 2026 | Sangmok Shin et al. | 首尔国立大学（韩国）等 3 家 | Subarray-Based Fast Beam Management for Wideband MIMO Systems | 不涉及 | 毫米波 | IEEE TSP |
| [T169](https://ieeexplore.ieee.org/document/11775606/) | 2026 | Mingjun Lu et al. | 亚洲理工学院（泰国）等 3 家 | TTD-assisted Hybrid Beamfocusing for Near-Field Wideband Integrated Sensing and Communication | 纯时延阵 | 未限定 | IEEE IoT-J |

* * *

## 统计口径

| 项目 | 说明 |
|---|---|
| 编号 | `Txxx` 按发表时间升序统一分配，同一年内按月、按日排列；日期精确到年/月/日，仅知年份的条目排在当年末尾。表格按发表时间排序。 |
| 发表时间 | 正式发表取出版时间；会议取会议时间；预印本取首版公开时间。同一工作存在预印本与正式版时只保留正式版。 |
| 相时结构 | 依据题名与摘要判定，属**归一化标签**而非原文用语；一条工作只取一个主标签。 |
| 层级 | 多值。器件类工作常同时涉及阵列与系统，故各层合计大于条目总数。 |
| 延时范围 | 原文声明的可编程延时区间。标 † 者为题名或摘要中给出的数值，未与正文核对；无 † 者取自正文。 |
| 频段 | 优先取原文给出的频率数值并按区间归类；仅作定性表述（“毫米波”“太赫兹”）时按键词归一；跨两个区间记「跨频段」；原文未给出频率且无法归类者记「未限定」。 |
| 工艺／面积／功耗／位数 | 仅在原文明确给出时填写。**不做推算**，空缺以「—」表示。 |
| 文献类型 | 由出版方元数据归一为 `journal` / `conference` / `preprint`；同一工作只保留正式版。 |
| 年代／国家地区 | 年代按发表年份归入 2010s／2020s；国家／地区取第一作者单位的 `cc_en` / `cc_zh`，中国台湾规范表述为「中国台湾」。 |
| 范围 | `core` 为直接研究相时阵/真时延的工作；`bg` 为提供背景的相关文献。 |
| 指标定义 | 延迟带宽积 DBP = τ_max × B；延迟分辨率位数 = log2(τ_max/Δτ)；面积效率以 ns/mm² 计；TTD 密度 = N_TTD/N_ant。 |

* * *

## 术语与缩写

下表与在线站点「术语缩写」区共用 `data/abbr.json`，共 38 条，涵盖频段、相时结构、阵列架构与近场等常用术语。

| 缩写 / 术语 | 英文全称与中文释义 |
|---|---|
| TTD | True Time Delay（真时延） |
| TTD line | 真时延线；以传播延迟替代相移实现频率无关指向 |
| PTA | Phase-Time Array（相时阵） |
| JPTA | Joint Phase-Time Array（相时联合阵） |
| DPP | Delay-Phase Precoder（时延-相位预编码） |
| Phase-only | 纯相移阵列（宽带下作为对照基线） |
| Quasi-TTD | 准真时延；子集或近似实现真时延效果 |
| Beam squint | 波束斜视；宽带下不同频点主瓣指向偏移 |
| Rainbow beam | 彩虹波束；按频率分开指向以覆盖宽带 |
| Frequency-division beamforming | 频分波束赋形；不同子载波/频段指向不同方向 |
| Near-field | 近场；需同时刻画角度与距离的辐射区 |
| Far-field | 远场；可用平面波假设的辐射区 |
| Fresnel region | 菲涅耳区；近场的主要区域 |
| Rayleigh distance | 瑞利距离；远近场分界 2D²/λ |
| ULA | Uniform Linear Array（均匀线阵） |
| UPA | Uniform Planar Array（均匀面阵） |
| AoA / AoD | 到达角 / 离开角 |
| mmWave | 毫米波（约 30–300 GHz） |
| THz | 太赫兹（约 0.1–10 THz） |
| Sub-THz | sub-THz（约 100–300 GHz） |
| RIS | Reconfigurable Intelligent Surface（可重构智能表面） |
| IRS | Intelligent Reflecting Surface（智能反射面） |
| Hybrid beamforming | 混合波束赋形；模拟相移与数字基带结合 |
| Fully digital | 全数字阵列；每个阵元独立射频链 |
| Phase shifter | 移相器；只改变相位、不随频率补偿时延 |
| Switched delay line | 开关时延线；用可切换路径长度离散实现 TTD |
| Switched capacitor | 开关电容延时；以采样保持实现可调延迟 |
| Slow-wave TL | 慢波传输线；以慢波结构压缩时延线尺寸 |
| Leaky-wave | 漏波结构；沿传播方向连续辐射并产生频扫 |
| Photonic TTD | 光子真时延；用光延迟线/波导实现大带宽延迟 |
| OTTD | Optical True Time Delay（光真时延） |
| Metasurface | 超表面；亚波长单元调控幅度/相位/群时延 |
| Group delay | 群时延；相位对频率的负导数 |
| Delay spread | 时延扩展；多径信道的到达时间离散程度 |
| ISAC | Integrated Sensing and Communication（通感一体化） |
| WPT | Wireless Power Transfer（无线传能） |
| LoS / NLoS | 视距 / 非视距传播 |
| Zotero key | Zotero 条目键；用于回溯原始文献元数据 |

* * *

## 文献总表

| 编号 | 年份 | 题名 | 首作者 | 出处 | DOI | 范围 |
|---|---|---|---|---|---|---|
| [T001](http://ieeexplore.ieee.org/document/7394105/) | 2016 | True Time Delay in Phased Arrays | Ruth Rotman et al. | Proc. IEEE 2016 | [10.1109/JPROC.2016.2515122](https://doi.org/10.1109/JPROC.2016.2515122) | core |
| T002 | 2016 | Photonic True Time-Delay Beam Steering for Radars | Wen Piao Lin & Yu-Fang Hsu | EMERGING 2016 2016 | — | core |
| [T003](http://ieeexplore.ieee.org/document/8000624/) | 2017 | Optically Upconverted, Spatially Coherent Phased-Array-Antenna Feed Networks for Beam-Space MIMO in 5G Cellular Communications | Dennis W. Prather et al. | IEEE TAP 2017 | [10.1109/TAP.2017.2735549](https://doi.org/10.1109/TAP.2017.2735549) | bg |
| [T004](https://doi.org/10.1109/VLSIC.2018.8502268) | 2018 | A 10-Bit 20–40 GS/S ADC with 37 dB SNDR at 40 GHz Input Using First Order Sampling Bandwidth Calibration | Lukas Kull et al. | IEEE Symp. VLSI Circuits 2018 | [10.1109/VLSIC.2018.8502268](https://doi.org/10.1109/VLSIC.2018.8502268) | bg |
| [T005](https://doi.org/10.1109/RFIC.2018.8428977) | 2018 | A True Time Delay-based SiGe Bi-directional T/R Chipset for Large-Scale Wideband Timed Array Antennas | Moon-Kyu Cho et al. | IEEE RFIC 2018 | [10.1109/RFIC.2018.8428977](https://doi.org/10.1109/RFIC.2018.8428977) | core |
| [T006](https://ieeexplore.ieee.org/document/8443598/) | 2018 | Spatial-Wideband Effect in Massive MIMO with Application in mmWave Systems | Bolei Wang et al. | IEEE Commun. Mag. 2018 | [10.1109/MCOM.2018.1701051](https://doi.org/10.1109/MCOM.2018.1701051) | core |
| [T007](https://doi.org/10.1109/JSSC.2019.2894357) | 2019 | A 1-GHz 16-Element Four-Beam True-Time-Delay Digital Beamformer | Sunmin Jang et al. | IEEE JSSC 2019 | [10.1109/JSSC.2019.2894357](https://doi.org/10.1109/JSSC.2019.2894357) | core |
| [T008](https://doi.org/10.1109/JSSC.2019.2899734) | 2019 | A 28-GHz CMOS Phased-Array Transceiver Based on LO Phase-Shifting Architecture With Gain Invariant Phase Tuning for 5G New Radio | Jian Pang et al. | IEEE JSSC 2019 | [10.1109/JSSC.2019.2899734](https://doi.org/10.1109/JSSC.2019.2899734) | bg |
| [T009](https://ieeexplore.ieee.org/document/8786920/) | 2019 | An Integrated Discrete-Time Delay-Compensating Technique for Large-Array Beamformers | Erfan Ghaderi et al. | IEEE TCAS-I 2019 | [10.1109/TCSI.2019.2926309](https://doi.org/10.1109/TCSI.2019.2926309) | core |
| [T010](https://ieeexplore.ieee.org/document/9048885/) | 2019 | Wideband Millimeter-Wave Beam Training with True-Time-Delay Array Architecture | Han Yan et al. | Asilomar 2019 | [10.1109/IEEECONF44664.2019.9048885](https://doi.org/10.1109/IEEECONF44664.2019.9048885) | core |
| [T011](https://ieeexplore.ieee.org/document/9014304/?arnumber=9014304) | 2019 | Delay-Phase Precoding for THz Massive MIMO with Beam Split | Jingbo Tan & Linglong Dai | IEEE GLOBECOM 2019 | [10.1109/GLOBECOM38437.2019.9014304](https://doi.org/10.1109/GLOBECOM38437.2019.9014304) | core |
| [T012](https://doi.org/10.1109/ISSCC19947.2020.9063006) | 2020 | 4.1 A 39GHz-Band CMOS 16-Channel Phased-Array Transceiver IC with a Companion Dual-Stream IF Transceiver IC for 5G NR Base-Station Applications | H.-C. Park et al. | IEEE ISSCC 2020 | [10.1109/ISSCC19947.2020.9063006](https://doi.org/10.1109/ISSCC19947.2020.9063006) | bg |
| T013 | 2020 | Fast Beam Alignment through Simultaneous Beam Steering and Power Spectrum Estimation Using a Frequency Scanning Array | Christoph Jans et al. | — 2020 | — | core |
| [T014](https://doi.org/10.23919/EuCAP48036.2020.9135934) | 2020 | Holographic-Based mmW-Wideband Bidirectional Frequency Scanning Leaky Wave Antenna | Ali Araghi et al. | EuCAP 2020 | [10.23919/EuCAP48036.2020.9135934](https://doi.org/10.23919/EuCAP48036.2020.9135934) | core |
| [T015](https://doi.org/10.1038/s41467-020-15761-4) | 2020 | Single-shot link discovery for terahertz wireless networks | Yasaman Ghasempour et al. | Nat. Commun. 2020 | [10.1038/s41467-020-15761-4](https://doi.org/10.1038/s41467-020-15761-4) | core |
| [T016](https://ieeexplore.ieee.org/document/9154233/) | 2020 | Design of Millimeter-Wave Single-Shot Beam Training for True-Time-Delay Array | Veljko Boljanovic et al. | IEEE SPAWC 2020 | [10.1109/SPAWC48557.2020.9154233](https://doi.org/10.1109/SPAWC48557.2020.9154233) | core |
| [T017](https://ieeexplore.ieee.org/document/9120815/) | 2020 | Frequency-Selective Analog Beam Probing for Millimeter Wave Communication Systems | Christoph Jans et al. | IEEE WCNC 2020 | [10.1109/WCNC45663.2020.9120815](https://doi.org/10.1109/WCNC45663.2020.9120815) | core |
| [T018](https://ieeexplore.ieee.org/document/9003298/) | 2020 | THzPrism : Frequency-Based Beam Spreading for Terahertz Communication Systems | Bangzhao Zhai et al. | IEEE WCL 2020 | [10.1109/LWC.2020.2974468](https://doi.org/10.1109/LWC.2020.2974468) | core |
| [T019](http://arxiv.org/abs/2007.08713) | 2020 | True-Time-Delay Arrays for Fast Beam Training in Wideband Millimeter-Wave Systems | Veljko Boljanovic et al. | arXiv 2020 | [10.48550/arXiv.2007.08713](https://doi.org/10.48550/arXiv.2007.08713) | core |
| [T020](https://ieeexplore.ieee.org/document/9110897/) | 2020 | A Dynamic Array-of-Subarrays Architecture and Hybrid Precoding Algorithms for Terahertz Wireless Communications | Longfei Yan et al. | IEEE JSAC 2020 | [10.1109/JSAC.2020.3000876](https://doi.org/10.1109/JSAC.2020.3000876) | core |
| [T021](https://dl.acm.org/doi/10.1145/3384419.3430717) | 2020 | LeakyTrack: non-coherent single-antenna nodal and environmental mobility tracking with a leaky-wave antenna | Yasaman Ghasempour et al. | ACM SenSys 2020 | [10.1145/3384419.3430717](https://doi.org/10.1145/3384419.3430717) | core |
| [T022](https://ieeexplore.ieee.org/document/9204450/) | 2020 | A Compact 3–30-GHz 68.5-ps CMOS True-Time Delay for Wideband Phased Array Systems | Minjae Jung & Byung-Wook Min | IEEE TMTT 2020 | [10.1109/TMTT.2020.3023710](https://doi.org/10.1109/TMTT.2020.3023710) | core |
| [T023](https://doi.org/10.1109/TWC.2020.3036945) | 2021 | Hybrid precoding for wideband millimeter wave MIMO systems in the presence of beam squint | Y. Chen et al. | IEEE TWC 2021 | [10.1109/TWC.2020.3036945](https://doi.org/10.1109/TWC.2020.3036945) | core |
| [T024](https://ieeexplore.ieee.org/document/9349090/) | 2021 | Fast Beam Training With True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | Veljko Boljanovic et al. | IEEE TCAS-I 2021 | [10.1109/TCSI.2021.3054428](https://doi.org/10.1109/TCSI.2021.3054428) | core |
| [T025](https://ieeexplore.ieee.org/document/9378791/) | 2021 | A Full-Duplex Receiver With True-Time-Delay Cancelers Based on Switched-Capacitor-Networks Operating Beyond the Delay–Bandwidth Limit | Aravind Nagulu et al. | IEEE JSSC 2021 | [10.1109/JSSC.2021.3063658](https://doi.org/10.1109/JSSC.2021.3063658) | core |
| [T026](https://ieeexplore.ieee.org/document/9399122/?arnumber=9399122) | 2021 | Channel Estimation and Hybrid Combining for Wideband Terahertz Massive MIMO Systems | Konstantinos Dovelos et al. | IEEE JSAC 2021 | [10.1109/JSAC.2021.3071851](https://doi.org/10.1109/JSAC.2021.3071851) | core |
| [T027](https://ieeexplore.ieee.org/document/9473600/) | 2021 | End-to-end 140 GHz Wireless Link Demonstration with Fully-Digital Beamformed System | Shadi Abu-Surra et al. | IEEE ICC 2021 | [10.1109/ICCWorkshops50388.2021.9473600](https://doi.org/10.1109/ICCWorkshops50388.2021.9473600) | bg |
| [T028](https://ieeexplore.ieee.org/document/9500385/) | 2021 | Propagation Measurements and Path Loss Models for sub-THz in Urban Microcells | Yunchou Xing & Theodore S. Rappaport | IEEE ICC 2021 | [10.1109/ICC42927.2021.9500385](https://doi.org/10.1109/ICC42927.2021.9500385) | bg |
| [T029](https://ieeexplore.ieee.org/document/9399121/) | 2021 | SS-OFDMA: Spatial-Spread Orthogonal Frequency Division Multiple Access for Terahertz Networks | Bangzhao Zhai et al. | IEEE JSAC 2021 | [10.1109/JSAC.2021.3071818](https://doi.org/10.1109/JSAC.2021.3071818) | bg |
| [T030](https://doi.org/10.1109/JSAC.2021.3071817) | 2021 | Wideband Beam Tracking in THz Massive MIMO Systems | Jingbo Tan & Linglong Dai | IEEE JSAC 2021 | [10.1109/JSAC.2021.3071817](https://doi.org/10.1109/JSAC.2021.3071817) | core |
| [T031](https://ieeexplore.ieee.org/document/9398864/) | 2021 | Wideband Beamforming for Hybrid Massive MIMO Terahertz Communications | Feifei Gao et al. | IEEE JSAC 2021 | [10.1109/JSAC.2021.3071822](https://doi.org/10.1109/JSAC.2021.3071822) | core |
| [T032](https://ieeexplore.ieee.org/document/9604997/) | 2021 | Compressive Estimation of Wideband mmW Channel using Analog True-Time-Delay Array | Veljko Boljanovic & Danijela Cabric | 2021 IEEE Workshop on Sign… 2021 | [10.1109/SiPS52927.2021.00038](https://doi.org/10.1109/SiPS52927.2021.00038) | core |
| [T033](https://ieeexplore.ieee.org/document/9665432/) | 2021 | Terahertz Wireless Communications for 2030 and Beyond: A Cutting-Edge Frontier | Zhi Chen et al. | IEEE Commun. Mag. 2021 | [10.1109/MCOM.011.2100195](https://doi.org/10.1109/MCOM.011.2100195) | bg |
| [T034](https://ieeexplore.ieee.org/document/9558848/) | 2021 | Millimeter Wave and Terahertz Urban Microcell Propagation Measurements and Models | Yunchou Xing & Theodore S. Rappaport | IEEE CL 2021 | [10.1109/LCOMM.2021.3117900](https://doi.org/10.1109/LCOMM.2021.3117900) | bg |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | Hooman Saeidi et al. | IEEE JSSC 2021 | [10.1109/JSSC.2021.3115407](https://doi.org/10.1109/JSSC.2021.3115407) | core |
| [T036](http://arxiv.org/abs/2112.04188) | 2021 | Beam Squint in Ultra-wideband mmWave Systems: RF Lens Array vs. Phase-Shifter-Based Array | Sang-Hyun Park et al. | arXiv 2021 | [10.48550/arXiv.2112.04188](https://doi.org/10.48550/arXiv.2112.04188) | core |
| [T037](https://ieeexplore.ieee.org/document/9618776/) | 2022 | Terahertz Communications: Challenges in the Next Decade | Ho-Jin Song & Namyoon Lee | IEEE TTHz 2022 | [10.1109/TTHZ.2021.3128677](https://doi.org/10.1109/TTHZ.2021.3128677) | bg |
| [T038](https://ieeexplore.ieee.org/document/9681869/?arnumber=9681869) | 2022 | Rainbow-Link: Beam-Alignment-Free and Grant-Free mmW Multiple Access Using True-Time-Delay Array | Ruifu Li et al. | IEEE JSAC 2022 | [10.1109/JSAC.2022.3143261](https://doi.org/10.1109/JSAC.2022.3143261) | core |
| [T039](https://ieeexplore.ieee.org/document/9839132/) | 2022 | Joint Delay and Phase Precoding Under True-Time Delay Constraints for THz Massive MIMO | Dang Qua Nguyen & Taejoon Kim | IEEE ICC 2022 | [10.1109/ICC45855.2022.9839132](https://doi.org/10.1109/ICC45855.2022.9839132) | core |
| [T040](https://doi.org/10.1109/ACCESS.2022.3190418) | 2022 | Joint Phase-Time Arrays: A Paradigm for Frequency-Dependent Analog Beamforming in 6G | Vishnu V. Ratnam et al. | IEEE Access 2022 | [10.1109/ACCESS.2022.3190418](https://doi.org/10.1109/ACCESS.2022.3190418) | core |
| [T041](https://ieeexplore.ieee.org/abstract/document/9826357) | 2022 | Photonic Beamforming for 5G and Beyond: A Review of True Time Delay Devices Enabling Ultra-Wideband Beamforming for mmWave Communications | Banaful Paul et al. | IEEE Access 2022 | [10.1109/ACCESS.2022.3188992](https://doi.org/10.1109/ACCESS.2022.3188992) | core |
| [T042](https://doi.org/10.1109/ACCESS.2022.3200334) | 2022 | Extending Uplink Coverage of mmWave and Terahertz Systems Through Joint Phase-Time Arrays | Ahmad Alammouri et al. | IEEE Access 2022 | [10.1109/ACCESS.2022.3200334](https://doi.org/10.1109/ACCESS.2022.3200334) | core |
| [T043](http://arxiv.org/abs/2102.05211) | 2022 | Delay-Phase Precoding for Wideband THz Massive MIMO | Linglong Dai et al. | IEEE TWC 2022 | [10.1109/TWC.2022.3157315](https://doi.org/10.1109/TWC.2022.3157315) | core |
| [T044](https://ieeexplore.ieee.org/document/9784886/?arnumber=9784886) | 2022 | A Switching-Less True-Time-Delay-Based Beam Probing Approach for Ultra-Low Latency Wireless Communications: System Analysis and Demonstration | Qiuyan Xu et al. | IEEE TCAS-II 2022 | [10.1109/TCSII.2022.3178716](https://doi.org/10.1109/TCSII.2022.3178716) | core |
| [T045](https://ieeexplore.ieee.org/document/9852650/?arnumber=9852650) | 2022 | Energy-Efficient Dynamic-Subarray With Fixed True-Time-Delay Design for Terahertz Wideband Hybrid Beamforming | Longfei Yan et al. | IEEE JSAC 2022 | [10.1109/JSAC.2022.3196090](https://doi.org/10.1109/JSAC.2022.3196090) | core |
| [T046](https://doi.org/10.1109/JSSC.2022.3167431) | 2022 | A Commutated-LC RF Broadband Delay Circuit | Shuxin Ming et al. | IEEE JSSC 2022 | [10.1109/JSSC.2022.3167431](https://doi.org/10.1109/JSSC.2022.3167431) | core |
| [T047](https://ieeexplore.ieee.org/document/9567822/) | 2022 | Multi-Mode Spatial Signal Processor With Rainbow-Like Fast Beam Training and Wideband Communications Using True-Time-Delay Arrays | Chung-Ching Lin et al. | IEEE JSSC 2022 | [10.1109/JSSC.2022.3178798](https://doi.org/10.1109/JSSC.2022.3178798) | core |
| [T048](https://ieeexplore.ieee.org/document/9996173/) | 2022 | A Fast DVM Algorithm for Wideband Time-Delay Multi-Beam Beamformers | Sirani M. Perera et al. | IEEE TSP 2022 | [10.1109/TSP.2022.3231182](https://doi.org/10.1109/TSP.2022.3231182) | core |
| [T049](https://ieeexplore.ieee.org/document/10002553/) | 2022 | A Simple Ultra-Wideband Transmit-Array With True Time Delay Lines | Yue Zhao & Lei Ge | IEEE CAMA 2022 | [10.1109/CAMA56352.2022.10002553](https://doi.org/10.1109/CAMA56352.2022.10002553) | core |
| [T050](https://doi.org/10.1109/MCAS.2022.3214408) | 2022 | Wideband Beamforming With Rainbow Beam Training Using Reconfigurable True-Time-Delay Arrays for Millimeter-Wave Wireless [Feature] | Chung-Ching Lin et al. | IEEE CAS Mag. 2022 | [10.1109/MCAS.2022.3214408](https://doi.org/10.1109/MCAS.2022.3214408) | core |
| [T051](http://arxiv.org/abs/2212.07484) | 2022 | True-Time Delay-Based Hybrid Precoding Under Time Delay Constraints in Wideband THz Massive MIMO Systems | Dang Qua Nguyen & Taejoon Kim | arXiv 2022 | [10.48550/arXiv.2212.07484](https://doi.org/10.48550/arXiv.2212.07484) | core |
| [T052](https://doi.org/10.1109/TBC.2022.3205214) | 2023 | 3-D Hybrid Beamforming for Terahertz Broadband Communication System With Beam Squint | Yezeng Wu et al. | IEEE TBC 2023 | [10.1109/TBC.2022.3205214](https://doi.org/10.1109/TBC.2022.3205214) | core |
| [T053](https://doi.org/10.1109/LWC.2022.3233566) | 2023 | Deep Learning of Near Field Beam Focusing in Terahertz Wideband Massive MIMO Systems | Yu Zhang & Ahmed Alkhateeb | IEEE WCL 2023 | [10.1109/LWC.2022.3233566](https://doi.org/10.1109/LWC.2022.3233566) | core |
| [T054](https://ieeexplore.ieee.org/document/10058989/?arnumber=10058989) | 2023 | Integrated Sensing and Communications With Joint Beam-Squint and Beam-Split for mmWave/THz Massive MIMO | Feifei Gao et al. | IEEE TCOM 2023 | [10.1109/TCOMM.2023.3252584](https://doi.org/10.1109/TCOMM.2023.3252584) | core |
| [T055](https://ieeexplore.ieee.org/document/10229065/) | 2023 | mmFlexible: Flexible Directional Frequency Multiplexing for Multi-user mmWave Networks | Ish Kumar Jain et al. | IEEE INFOCOM 2023 | [10.1109/INFOCOM53939.2023.10229065](https://doi.org/10.1109/INFOCOM53939.2023.10229065) | core |
| [T056](https://doi.org/10.1109/ICASSP49357.2023.10094643) | 2023 | Joint Millimeter-Wave AoD and AoA Estimation Using one OFDM Symbol and Frequency-Dependent Beams | Veljko Boljanovic & Danijela Cabric | IEEE ICASSP 2023 | [10.1109/ICASSP49357.2023.10094643](https://doi.org/10.1109/ICASSP49357.2023.10094643) | core |
| [T057](https://ieeexplore.ieee.org/document/9957130/) | 2023 | Near-Field Rainbow: Wideband Beam Training for XL-MIMO | Mingyao Cui et al. | IEEE TWC 2023 | [10.1109/TWC.2022.3222198](https://doi.org/10.1109/TWC.2022.3222198) | core |
| T058 | 2023 | A Quantitative Analysis of the Power Advantage of Hybrid Beamforming for Multi-Beam Phased Array Receivers | Prabir K Saha | — 2023 | — | core |
| [T059](https://ieeexplore.ieee.org/document/10025717/) | 2023 | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | Naga Sasikanth Mannem et al. | IEEE JSSC 2023 | [10.1109/JSSC.2023.3237462](https://doi.org/10.1109/JSSC.2023.3237462) | core |
| [T060](https://ieeexplore.ieee.org/document/10089498/) | 2023 | A 0.2–2 GHz Time-Interleaved Multistage Switched-Capacitor Delay Element Achieving 2.55–448.6 ns Programmable Delay Range and 330 ns/mm² Area Efficiency | Travis Forbes et al. | IEEE JSSC 2023 | [10.1109/JSSC.2023.3257545](https://doi.org/10.1109/JSSC.2023.3257545) | core |
| [T061](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | 2023 | Full-Duplex Beamforming in the Sub-Terahertz Regime | Subhajit Karmakar et al. | IEEE IRMMW-THz 2023 | [10.1109/IRMMW-THz57677.2023.10298902](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | core |
| [T062](https://doi.org/10.1109/TNET.2023.3321641) | 2023 | Security and Angle-Frequency Coupling in Terahertz WLANs | Chia-Yi Yeh et al. | IEEE/ACM ToN 2023 | [10.1109/TNET.2023.3321641](https://doi.org/10.1109/TNET.2023.3321641) | core |
| [T063](https://ieeexplore.ieee.org/document/10369780/) | 2023 | Optical True Time Delay Compensation Network-Based Beam Tracking for THz Massive MIMO Systems | Shilong Jia et al. | ACP/POEM 2023 | [10.1109/ACP/POEM59049.2023.10369780](https://doi.org/10.1109/ACP/POEM59049.2023.10369780) | core |
| [T064](https://ieeexplore.ieee.org/document/10437313/?arnumber=10437313) | 2023 | Delay-Phase Precoding to Alleviate Beam Defocus Effect for Circular Arrays | Zidong Wu & Linglong Dai | IEEE GLOBECOM 2023 | [10.1109/GLOBECOM54140.2023.10437313](https://doi.org/10.1109/GLOBECOM54140.2023.10437313) | core |
| [T065](https://ieeexplore.ieee.org/document/10437220/?arnumber=10437220) | 2023 | Structured Two-Stage True-Time-Delay Array Codebook Design for Multi-User Wideband Beam Training | Aditya Wadaskar et al. | IEEE GLOBECOM 2023 | [10.1109/GLOBECOM54140.2023.10437220](https://doi.org/10.1109/GLOBECOM54140.2023.10437220) | core |
| [T066](https://ieeexplore.ieee.org/document/10193778/) | 2024 | Design Considerations for Wideband Hybrid Large-Scale Antenna Array and Implementation of a 5–23-GHz CMOS True-Time-Delay Circuit | Peigen Yu & Dixian Zhao | IEEE TCAS-II 2024 | [10.1109/TCSII.2023.3298482](https://doi.org/10.1109/TCSII.2023.3298482) | core |
| [T067](https://ieeexplore.ieee.org/document/10381610/) | 2024 | Hybrid Beamforming for Wideband Terahertz Massive MIMO Communications with Low-Resolution Phase Shifters and True-Time-Delay | Ping-Hsiang Chang & Tzi-Dar Chiueh | IEEE TWC 2024 | [10.1109/TWC.2023.3347428](https://doi.org/10.1109/TWC.2023.3347428) | core |
| [T068](https://ieeexplore.ieee.org/document/10556361/?arnumber=10556361) | 2024 | Fast Frequency-Direction Mapping Design for Data Communication With True-Time-Delay Array Architecture | Ding Zhao et al. | IEEE ICNC 2024 | [10.1109/ICNC59896.2024.10556361](https://doi.org/10.1109/ICNC59896.2024.10556361) | core |
| [T069](https://ieeexplore.ieee.org/document/10646302/) | 2024 | Angle-of-Departure Estimation Algorithms for True-Time-Delay Antenna Arrays with Software-Defined Radio | Carl Collmann et al. | IEEE JC&S 2024 | [10.1109/JCS61227.2024.10646302](https://doi.org/10.1109/JCS61227.2024.10646302) | core |
| [T070](https://ieeexplore.ieee.org/document/10179244/) | 2024 | Fast and Accurate Terahertz Beam Management via Frequency-Dependent Beamforming | Seungnyun Kim et al. | IEEE TWC 2024 | [10.1109/TWC.2023.3291440](https://doi.org/10.1109/TWC.2023.3291440) | core |
| [T071](https://www.nature.com/articles/s41586-024-07075-y) | 2024 | Ultra-compact quasi-true time delay for boosting wireless channel capacity | Bala Govind et al. | Nature 2024 | [10.1038/s41586-024-07075-y](https://doi.org/10.1038/s41586-024-07075-y) | core |
| [T072](https://ieeexplore.ieee.org/document/10528972/?arnumber=10528972) | 2024 | A Mm-Wave Phase-Time Co-Apertured Transceiver Array with Beam Squinting Mitigation for Wideband Beamforming/Spatial-Nulling | Mohamed Eleraky et al. | IEEE CICC 2024 | [10.1109/CICC60959.2024.10528972](https://doi.org/10.1109/CICC60959.2024.10528972) | core |
| [T073](https://ieeexplore.ieee.org/document/10571276/?arnumber=10571276) | 2024 | Rainbow Beams for Wideband mmWave Radar: Beam Training | Gui Zhou et al. | IEEE WCNC 2024 | [10.1109/WCNC57260.2024.10571276](https://doi.org/10.1109/WCNC57260.2024.10571276) | core |
| [T074](https://ieeexplore.ieee.org/document/10271123/?arnumber=10271123) | 2024 | Beam Squint Assisted User Localization in Near-Field Integrated Sensing and Communications Systems | Hongliang Luo et al. | IEEE TWC 2024 | [10.1109/TWC.2023.3319474](https://doi.org/10.1109/TWC.2023.3319474) | core |
| [T075](https://ieeexplore.ieee.org/document/10592328/?arnumber=10592328) | 2024 | Multicarrier Waveform Design for mmWave/THz Integrated Sensing and Communication | Fan Zhang et al. | IEEE IWCMC 2024 | [10.1109/IWCMC61514.2024.10592328](https://doi.org/10.1109/IWCMC61514.2024.10592328) | core |
| [T076](https://ieeexplore.ieee.org/document/10399817/?arnumber=10399817) | 2024 | The Manifestation of Spatial Wideband Effect in Circular Array: From Beam Split to Beam Defocus | Zidong Wu & Linglong Dai | IEEE TCOM 2024 | [10.1109/TCOMM.2024.3354199](https://doi.org/10.1109/TCOMM.2024.3354199) | core |
| [T077](https://ieeexplore.ieee.org/document/10600032/?arnumber=10600032) | 2024 | A 10ns Delay Range 1.5GHz BW True-Time-Delay Array-Based Passive-Active Signal Combiner with Negative-Cap Stabilized RAMP for Fast Precise Localization | Qiuyan Xu et al. | IEEE RFIC 2024 | [10.1109/RFIC61187.2024.10600032](https://doi.org/10.1109/RFIC61187.2024.10600032) | core |
| [T078](https://ieeexplore.ieee.org/document/10622779/?arnumber=10622779) | 2024 | Custom Over-the-air Scalable mmWave Testbed for Fast TTD-Based Rainbow Beam Training | Mohammad Ali Mokri et al. | IEEE ICC 2024 | [10.1109/ICC51166.2024.10622779](https://doi.org/10.1109/ICC51166.2024.10622779) | core |
| [T079](https://ieeexplore.ieee.org/document/10458958/?arnumber=10458958) | 2024 | TTD Configurations for Near-Field Beamforming: Parallel, Serial, or Hybrid? | Zhaolin Wang et al. | IEEE TCOM 2024 | [10.1109/TCOMM.2024.3370832](https://doi.org/10.1109/TCOMM.2024.3370832) | core |
| [T080](https://ieeexplore.ieee.org/document/10438862/) | 2024 | A Wideband Transmitarray Antenna Based on True-Time Delay Magneto-Electric Dipole Elements | Yunli Li et al. | IEEE TCAS-II 2024 | [10.1109/TCSII.2024.3366658](https://doi.org/10.1109/TCSII.2024.3366658) | core |
| [T081](https://ieeexplore.ieee.org/document/10354007/) | 2024 | Hybrid Delay-Phase Precoding in Wideband UM-MIMO Systems Under True Time Delay and Phase Shifter Hardware Limitations | Akram Najjar et al. | IEEE TWC 2024 | [10.1109/TWC.2023.3338814](https://doi.org/10.1109/TWC.2023.3338814) | core |
| [T082](https://ieeexplore.ieee.org/document/10666249) | 2024 | Investigating the Bistatic Sensing Capability of a Broadcasting 5G-NR BS and a True-Time-Delay Array UE | Yang Miao et al. | IEEE COMCAS 2024 | [10.1109/COMCAS58210.2024.10666249](https://doi.org/10.1109/COMCAS58210.2024.10666249) | core |
| [T083](https://ieeexplore.ieee.org/document/10623889/?arnumber=10623889) | 2024 | User Sensing in RIS-aided Wideband mmWave System with Beam-Squint and Beam-Split | Jinyang Li et al. | IEEE TCOM 2024 | [10.1109/TCOMM.2024.3439445](https://doi.org/10.1109/TCOMM.2024.3439445) | core |
| [T084](https://ieeexplore.ieee.org/document/10433130/?arnumber=10433130) | 2024 | YOLO: An Efficient Terahertz Band Integrated Sensing and Communications Scheme With Beam Squint | Hongliang Luo et al. | IEEE TWC 2024 | [10.1109/TWC.2024.3362069](https://doi.org/10.1109/TWC.2024.3362069) | core |
| [T085](https://ieeexplore.ieee.org/document/10757955/?arnumber=10757955) | 2024 | 3D Beamforming Through Joint Phase-Time Arrays | Ozlem Yildiz et al. | IEEE VTC 2024 | [10.1109/VTC2024-Fall63153.2024.10757955](https://doi.org/10.1109/VTC2024-Fall63153.2024.10757955) | core |
| [T086](https://ieeexplore.ieee.org/document/10942922/) | 2024 | Beamforming with Joint Phase and Time Array: System Design, Prototyping and Performance | Jianhua Mo et al. | Asilomar 2024 | [10.1109/IEEECONF60004.2024.10942922](https://doi.org/10.1109/IEEECONF60004.2024.10942922) | core |
| [T087](https://ieeexplore.ieee.org/document/10658995/) | 2024 | Cross Near- and Far-Field Beamforming for Wideband Multi-User Terahertz Communications | Junhan Xie et al. | IEEE CL 2024 | [10.1109/LCOMM.2024.3451696](https://doi.org/10.1109/LCOMM.2024.3451696) | core |
| [T088](https://ieeexplore.ieee.org/document/10534040/?arnumber=10534040&tag=1) | 2024 | Joint Delay-Phase Precoding Under True-Time Delay Constraints in Wideband Sub-THz Hybrid Massive MIMO Systems | Dang Qua Nguyen & Taejoon Kim | IEEE TCOM 2024 | [10.1109/TCOMM.2024.3402616](https://doi.org/10.1109/TCOMM.2024.3402616) | core |
| [T089](https://ieeexplore.ieee.org/document/10942936/) | 2024 | Near-Field Beam Training with Analog Extremely Large True-Time-Delay Arrays: (Invited Paper) | Ibrahim Pehlivan et al. | Asilomar 2024 | [10.1109/IEEECONF60004.2024.10942936](https://doi.org/10.1109/IEEECONF60004.2024.10942936) | core |
| [T090](https://ieeexplore.ieee.org/document/10541333/?arnumber=10541333) | 2024 | Near-Field Wideband Beamforming for Extremely Large Antenna Arrays | Mingyao Cui & Linglong Dai | IEEE TWC 2024 | [10.1109/TWC.2024.3398770](https://doi.org/10.1109/TWC.2024.3398770) | core |
| [T091](https://ieeexplore.ieee.org/document/10869754/?arnumber=10869754) | 2024 | 3-D Hybrid Beamforming Based on Time Delay Compensation Network | Ming Ren & Weixia Zou | IEEE AUTEEE 2024 | [10.1109/AUTEEE62881.2024.10869754](https://doi.org/10.1109/AUTEEE62881.2024.10869754) | core |
| [T092](https://ieeexplore.ieee.org/document/10791408/?arnumber=10791408) | 2024 | Deep Learning Based Near-Field User Localization with Beam Squint in Wideband XL-MIMO Systems | Hao Lei et al. | IEEE TWC 2024 | [10.1109/TWC.2024.3510303](https://doi.org/10.1109/TWC.2024.3510303) | core |
| [T093](https://ieeexplore.ieee.org/document/10723247) | 2024 | Wideband Beamforming for Near-Field Communications With Circular Arrays | Yunhui Guo et al. | IEEE TWC 2024 | [10.1109/TWC.2024.3478368](https://doi.org/10.1109/TWC.2024.3478368) | core |
| [T094](https://dl.acm.org/doi/10.1145/3636534.3698869) | 2024 | FlexLink Demo: Flexible Frequency-Dependent Multi-Beamforming with Delay-Phased Array | Ish Kumar Jain et al. | ACM MobiCom 2024 | [10.1145/3636534.3698869](https://doi.org/10.1145/3636534.3698869) | core |
| [T095](https://ieeexplore.ieee.org/document/10751783/) | 2025 | Adaptive TTD Configurations for Near-Field Communications: An Unsupervised Transformer Approach | Hsienchih Ting et al. | IEEE TWC 2025 | [10.1109/TWC.2024.3491419](https://doi.org/10.1109/TWC.2024.3491419) | core |
| [T096](https://ieeexplore.ieee.org/document/10587118/?arnumber=10587118&tag=1) | 2025 | Beamfocusing Optimization for Near-Field Wideband Multi-User Communications | Zhaolin Wang et al. | IEEE TCOM 2025 | [10.1109/TCOMM.2024.3424244](https://doi.org/10.1109/TCOMM.2024.3424244) | core |
| [T097](https://ieeexplore.ieee.org/document/10993167/) | 2025 | Direction of Arrival Estimation Through Joint Phase-Time Arrays | Kyohei Ueda & Koichi Adachi | IEEE ICOIN 2025 | [10.1109/ICOIN63865.2025.10993167](https://doi.org/10.1109/ICOIN63865.2025.10993167) | core |
| [T098](https://ieeexplore.ieee.org/document/10858156/?arnumber=10858156) | 2025 | Exploiting Beam Split Effect on Wideband Beam Alignment: A Deep Unfolding based Posterior Matching Approach | Qimei Chen et al. | IEEE JSAC 2025 | [10.1109/JSAC.2025.3536503](https://doi.org/10.1109/JSAC.2025.3536503) | core |
| [T099](https://ieeexplore.ieee.org/document/10858129/?arnumber=10858129) | 2025 | Next Generation Advanced Transceiver Technologies for 6G and Beyond | Changsheng You et al. | IEEE JSAC 2025 | [10.1109/JSAC.2025.3536557](https://doi.org/10.1109/JSAC.2025.3536557) | bg |
| [T100](https://ieeexplore.ieee.org/document/10934783/?arnumber=10934783&tag=1) | 2025 | Wideband Near-Field Integrated Sensing and Communications: A hybrid precoding perspective | Xiangrong Wang et al. | IEEE SPM 2025 | [10.1109/MSP.2024.3496396](https://doi.org/10.1109/MSP.2024.3496396) | core |
| [T101](https://jeit.ac.cn/en/article/doi/10.11999/JEIT240789) | 2025 | Fast Sensing Method Based on Beam Squint and Beam Split of Terahertz Reflective Intelligent Surfaces | H. a. O. Wanming et al. | 电子与信息学报 2025 | [10.11999/JEIT240789](https://doi.org/10.11999/JEIT240789) | core |
| [T102](https://ieeexplore.ieee.org/document/10786241/) | 2025 | Near-Field Wideband Beam Training Based on Distance-Dependent Beam Split | Tianyue Zheng et al. | IEEE TWC 2025 | [10.1109/TWC.2024.3507795](https://doi.org/10.1109/TWC.2024.3507795) | core |
| [T103](https://ieeexplore.ieee.org/document/10931777/?arnumber=10931777&tag=1) | 2025 | A TTD-Based Fast Precise Localization Enabled by Passive–Active Signal Combiner With Negative-Capacitance Stabilized RAMP | Qiuyan Xu et al. | IEEE JSSC 2025 | [10.1109/JSSC.2025.3546958](https://doi.org/10.1109/JSSC.2025.3546958) | core |
| [T104](https://doi.org/10.1109/WCNC61545.2025.10978809) | 2025 | An Efficient Joint Angle and Range Estimation Scheme for THz ISAC Systems With Single RF Chain | Mr Chenhao Luo & Dr Aimin Tang | IEEE WCNC 2025 | [10.1109/WCNC61545.2025.10978809](https://doi.org/10.1109/WCNC61545.2025.10978809) | core |
| [T105](https://ieeexplore.ieee.org/document/10961432/) | 2025 | Delay-Phase Optimization for Hybrid Precoding in WideBand Massive MIMO System* | T Siva Kumar et al. | IEEE ICVADV 2025 | [10.1109/ICVADV63329.2025.10961432](https://doi.org/10.1109/ICVADV63329.2025.10961432) | core |
| [T106](https://ieeexplore.ieee.org/document/10914514/?arnumber=10914514) | 2025 | Fast 3D Beam Training with True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | Aditya Wadaskar et al. | IEEE TWC 2025 | [10.1109/TWC.2025.3546157](https://doi.org/10.1109/TWC.2025.3546157) | core |
| [T107](https://ieeexplore.ieee.org/document/10978711/) | 2025 | Frequency-Dependent Beamforming for Hybrid Near-Far Field Communications Through Joint Phase-Time Arrays | Yeyue Cai et al. | IEEE WCNC 2025 | [10.1109/WCNC61545.2025.10978711](https://doi.org/10.1109/WCNC61545.2025.10978711) | core |
| [T108](https://ieeexplore.ieee.org/document/10811819/) | 2025 | Optimal Resource Allocation Design for Wideband Integrated Sensing and Communication Systems | Wenhao Wang et al. | IEEE TWC 2025 | [10.1109/TWC.2024.3516777](https://doi.org/10.1109/TWC.2024.3516777) | core |
| [T109](https://ieeexplore.ieee.org/document/10937230/?arnumber=10937230) | 2025 | Optimizing TTD-based Wideband Hybrid Beamforming for Energy-Efficient Wireless Power Transfer | Abdolrasoul Sakhaei Gharagezlou et al. | IEEE CL 2025 | [10.1109/LCOMM.2025.3553763](https://doi.org/10.1109/LCOMM.2025.3553763) | core |
| [T110](https://ieeexplore.ieee.org/document/10858304/) | 2025 | Beam Squint Reduction by Combining Phased Subarrays With True Time Delays in Baseband | Torge Mewes et al. | IEEE WCL 2025 | [10.1109/LWC.2025.3536801](https://doi.org/10.1109/LWC.2025.3536801) | core |
| [T111](https://ieeexplore.ieee.org/document/10983769/) | 2025 | Demonstration of Fast OTA Chirp-Based Beam Training Using Analog TTD Array with Millimeter Wave Testbed for Applications in Radar Systems | Aditya Wadaska et al. | IEEE CICC 2025 | [10.1109/CICC63670.2025.10983769](https://doi.org/10.1109/CICC63670.2025.10983769) | core |
| [T112](https://ieeexplore.ieee.org/document/10845820/) | 2025 | Radar Rainbow Beams for Wideband mmWave Communication: Beam Training and Tracking | Gui Zhou et al. | IEEE JSAC 2025 | [10.1109/JSAC.2025.3531538](https://doi.org/10.1109/JSAC.2025.3531538) | core |
| [T113](https://ycyk.spacejournal.cn/cn/article/doi/10.12347/j.ycyk.20250227005) | 2025 | 一种面向多天线系统的高面积效率2~18 GHz真延迟电路设计 | HUANG Zifan | 遥测遥控 2025 | [10.12347/j.ycyk.20250227005](https://doi.org/10.12347/j.ycyk.20250227005) | core |
| [T114](http://arxiv.org/abs/2504.18855) | 2025 | Cross Far- and Near-Field Beam Management Technologies in Millimeter-Wave and Terahertz MIMO Systems | Yuhang Chen et al. | arXiv 2025 | [10.48550/arXiv.2504.18855](https://doi.org/10.48550/arXiv.2504.18855) | core |
| [T115](https://opg.optica.org/abstract.cfm?URI=oe-33-10-20619) | 2025 | Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer | Ruixuan Wang et al. | Opt. Express 2025 | [10.1364/OE.555053](https://doi.org/10.1364/OE.555053) | core |
| [T116](https://ieeexplore.ieee.org/document/11161602/) | 2025 | Hybrid True-Time-Delay Array-Based Subband Beam Design for Multi-User Data Communication | Aditya Wadaskar & Danijela Cabric | IEEE ICC 2025 | [10.1109/ICC52391.2025.11161602](https://doi.org/10.1109/ICC52391.2025.11161602) | core |
| [T117](https://arxiv.org/abs/2506.19381) | 2025 | Beam Squint Mitigation in Wideband Hybrid Beamformers: Full-TTD, Sparse-TTD, or Non-TTD? | Mehdi Monemi et al. | — 2025 | [10.48550/ARXIV.2506.19381](https://doi.org/10.48550/ARXIV.2506.19381) | core |
| [T118](https://ieeexplore.ieee.org/document/11143537/) | 2025 | Deep Learning Based Near-Field Positioning in True-Time-Delay Array Systems | Roman Klus et al. | IEEE SPAWC 2025 | [10.1109/SPAWC66079.2025.11143537](https://doi.org/10.1109/SPAWC66079.2025.11143537) | core |
| [T119](https://doi.org/10.1109/SPAWC66079.2025.11143514) | 2025 | Multiuser Localization with Leaky Wave Antennas | Yoni Bartal et al. | IEEE SPAWC 2025 | [10.1109/SPAWC66079.2025.11143514](https://doi.org/10.1109/SPAWC66079.2025.11143514) | core |
| [T120](https://ieeexplore.ieee.org/document/11167932/) | 2025 | Calibration for Multibeam Time-Modulated Array Antenna with Low Sidelobe Levels | Qiaoyu Chen et al. | IEEE iWEM 2025 | [10.1109/iWEM65640.2025.11167932](https://doi.org/10.1109/iWEM65640.2025.11167932) | bg |
| [T121](https://ieeexplore.ieee.org/document/11149018/) | 2025 | CFARNet: Learning-Based High-Resolution Multi-Target Detection for Rainbow Beam Radar | Qiushi Liang et al. | IEEE ICC 2025 | [10.1109/ICCC65529.2025.11149018](https://doi.org/10.1109/ICCC65529.2025.11149018) | core |
| [T122](https://onlinelibrary.wiley.com/doi/abs/10.1002/ett.70234) | 2025 | Near-Field Beamforming for Terahertz Communications With NLG and Massive MIMO | Liyuan Zhang et al. | ETT 2025 | [10.1002/ett.70234](https://doi.org/10.1002/ett.70234) | core |
| [T123](https://www.nature.com/articles/s41467-025-62854-z) | 2025 | Frequency-comb-steered ultrawideband quasi-true-time-delay beamformer for integrated sensing and communication | Mian Wang et al. | Nat. Commun. 2025 | [10.1038/s41467-025-62854-z](https://doi.org/10.1038/s41467-025-62854-z) | core |
| [T124](https://ieeexplore.ieee.org/document/11146688/) | 2025 | Cramér-Rao Bound Optimization for Near-Field Wideband ISAC: Delay-Phase Precoding for Beam Squint Mitigation | Zhide Zhang et al. | IEEE WCL 2025 | [10.1109/LWC.2025.3605391](https://doi.org/10.1109/LWC.2025.3605391) | core |
| [T125](https://ieeexplore.ieee.org/document/10970425/) | 2025 | Delay Alignment Modulation With Hybrid Analog/Digital Beamforming for Millimeter Wave and Terahertz Communications | Jieni Zhang et al. | IEEE TWC 2025 | [10.1109/TWC.2025.3560150](https://doi.org/10.1109/TWC.2025.3560150) | core |
| [T126](https://ieeexplore.ieee.org/document/11067952/) | 2025 | Initial Access Design for Millimeter Wave IoT Networks Based on Rainbow Link Protocol | Yen-Chin Wang & Danijela Cabric | IEEE IoT-J 2025 | [10.1109/JIOT.2025.3585829](https://doi.org/10.1109/JIOT.2025.3585829) | core |
| [T127](https://ieeexplore.ieee.org/document/11174193/) | 2025 | Nonreciprocal Magnetless Phased-Array Antenna with Decoupled Beam Scanning | A. J. Mackay & G. V. Eleftheriades | Metamaterials Congr. 2025 | [10.1109/Metamaterials65622.2025.11174193](https://doi.org/10.1109/Metamaterials65622.2025.11174193) | bg |
| [T128](https://www.researchsquare.com/article/rs-7566380/v1) | 2025 | Fully-Connected Microwave Photonic Multi-Beamformer with Fast Beam-Steering for Broadband Wireless Communication | Linjie Zhou et al. | arXiv 2025 | [10.21203/rs.3.rs-7566380/v1](https://doi.org/10.21203/rs.3.rs-7566380/v1) | core |
| [T129](http://arxiv.org/abs/2509.14850) | 2025 | Beam Squint Assisted Joint Angle-Distance Localization for Near-Field Communications | Aibiao Zhang et al. | arXiv 2025 | [10.48550/arXiv.2509.14850](https://doi.org/10.48550/arXiv.2509.14850) | core |
| [T130](https://ieeexplore.ieee.org/document/11150370/) | 2025 | A Review of True Time Delay-Based Beamforming and Analysis of Some Practical Implications | Mayur S. Marinaik & Naveen Kadayinti | IEEE Microwave Mag. 2025 | [10.1109/MMM.2024.3517545](https://doi.org/10.1109/MMM.2024.3517545) | core |
| [T131](https://ieeexplore.ieee.org/document/11215604/) | 2025 | A Single-Channel FMCW Radar Based on 1-bit Time-modulated Array | Tong Wu et al. | IEEE TAP 2025 | [10.1109/TAP.2025.3622415](https://doi.org/10.1109/TAP.2025.3622415) | bg |
| [T132](https://ieeexplore.ieee.org/document/10970022/) | 2025 | Channel Estimation and Hybrid Precoding for Massive MIMO-OTFS System With Doubly Squint | Mingming Duan et al. | IEEE TCOM 2025 | [10.1109/TCOMM.2025.3562357](https://doi.org/10.1109/TCOMM.2025.3562357) | core |
| [T133](https://dl.acm.org/doi/10.1145/3704413.3764470) | 2025 | FlexLink: Decoupling Control and Data Beams for Next-Generation Wideband Networks | Ish Kumar Jain et al. | ACM MobiHoc 2025 | [10.1145/3704413.3764470](https://doi.org/10.1145/3704413.3764470) | core |
| [T134](https://ieeexplore.ieee.org/document/11193673/) | 2025 | Joint Phase Time Array: Opportunities, Challenges, and System Design Considerations | Young-Han Nam et al. | IEEE Commun. Mag. 2025 | [10.1109/MCOM.001.2400677](https://doi.org/10.1109/MCOM.001.2400677) | core |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | Natalie Lang et al. | IEEE TWC 2025 | [10.1109/TWC.2025.3627643](https://doi.org/10.1109/TWC.2025.3627643) | core |
| [T136](http://arxiv.org/abs/2512.08162) | 2025 | Millimeter-Wave True-Time Delay Array Beamforming with Robustness to Mobility | Benjamin W. Domae et al. | arXiv 2025 | [10.48550/arXiv.2512.08162](https://doi.org/10.48550/arXiv.2512.08162) | core |
| [T137](http://arxiv.org/abs/2512.18600) | 2025 | Embracing Beam-Squint Effects for Wideband LEO Satellite Communications: A 3D Rainbow Beamforming Approach | Juha Park et al. | arXiv 2025 | [10.48550/arXiv.2512.18600](https://doi.org/10.48550/arXiv.2512.18600) | core |
| [T138](https://doi.org/10.1007/s11277-025-11891-4) | 2025 | Delay-Phase Joint Optimization for Wideband Hybrid Precoding Massive MIMO Systems with Angular Spread | J. Kavitha et al. | Wireless Pers. Commun. 2025 | [10.1007/s11277-025-11891-4](https://doi.org/10.1007/s11277-025-11891-4) | core |
| [T139](https://ieeexplore.ieee.org/document/11334174/) | 2026 | Frequency-Dependent Beamforming and Beam Training for XL-MIMO With Practical TTDs | Muhammad Qurratulain Khan et al. | IEEE WCL 2026 | [10.1109/LWC.2026.3651742](https://doi.org/10.1109/LWC.2026.3651742) | core |
| [T140](https://ieeexplore.ieee.org/document/11339963/) | 2026 | TTD-Based Hybrid Beamforming for Multi-User Near-Field Communications: A Riemannian Optimization Approach | Damir Salakhov et al. | IEEE OJ-COMS 2026 | [10.1109/OJCOMS.2026.3651840](https://doi.org/10.1109/OJCOMS.2026.3651840) | core |
| [T141](https://doi.org/10.23919/NRSM68586.2026.11551087) | 2026 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | Qiufeng Rui et al. | USNC-URSI NRSM 2026 | [10.23919/NRSM68586.2026.11551087](https://doi.org/10.23919/NRSM68586.2026.11551087) | core |
| [T142](http://arxiv.org/abs/2601.03735) | 2026 | Cramer-Rao Bound for Angle of Arrival Estimates in True-Time-Delay Systems | Carl Collmann et al. | arXiv 2026 | [10.48550/arXiv.2601.03735](https://doi.org/10.48550/arXiv.2601.03735) | core |
| [T143](https://ieeexplore.ieee.org/document/11389848/) | 2026 | Low-Overhead Sensing-Aided Communication with Frequency-Compensated Rainbow Beams | Cong Yu et al. | IEEE TCOM 2026 | [10.1109/TCOMM.2026.3663508](https://doi.org/10.1109/TCOMM.2026.3663508) | core |
| [T144](https://ieeexplore.ieee.org/document/11447364/) | 2026 | Hybrid Near/Far-Field Frequency-Dependent Beamforming via Phase-Time Arrays With Single RF Chain | Yeyue Cai et al. | IEEE TWC 2026 | [10.1109/TWC.2026.3673927](https://doi.org/10.1109/TWC.2026.3673927) | core |
| [T145](https://ieeexplore.ieee.org/document/11422914/) | 2026 | SPOT: Single-Shot Positioning via Trainable Near-Field Rainbow Beamforming | Yeyue Cai et al. | IEEE WCL 2026 | [10.1109/LWC.2026.3671452](https://doi.org/10.1109/LWC.2026.3671452) | core |
| [T146](https://ieeexplore.ieee.org/document/11129214/) | 2026 | A 3–5.5 GHz Compact, Power-Efficient, Switched LC Delay-Line With 0.2–1.1 ns Delay Range | Mohmad Aasif Bhat & Imon Mondal | IEEE JSSC 2026 | [10.1109/JSSC.2025.3590509](https://doi.org/10.1109/JSSC.2025.3590509) | core |
| [T147](https://ieeexplore.ieee.org/document/11202242/) | 2026 | A 6–33-GHz Half-Nanosecond True-Time Delay Line With Gain Compensation for Wideband Large-Scale Antenna Array | Peigen Yu & Dixian Zhao | IEEE TCAS-I 2026 | [10.1109/TCSI.2025.3617017](https://doi.org/10.1109/TCSI.2025.3617017) | core |
| [T148](https://ieeexplore.ieee.org/document/11555563/) | 2026 | MARBLE-Net: Learning to Localize in Multipath Environment with Adaptive Rainbow Beams | Qiushi Liang et al. | IEEE WCNC 2026 | [10.1109/WCNC65185.2026.11555563](https://doi.org/10.1109/WCNC65185.2026.11555563) | core |
| [T149](https://www.nature.com/articles/s44459-026-00026-1) | 2026 | Volumetric beam focusing: a new paradigm in extreme MIMO | Bitan Banerjee et al. | npj Wireless Technol. 2026 | [10.1038/s44459-026-00026-1](https://doi.org/10.1038/s44459-026-00026-1) | core |
| [T150](http://arxiv.org/abs/2604.21022) | 2026 | The Radon Transform, True Time Delay Beamforming, and Ultra-Wideband Antenna Arrays (Invited Paper) | Tyler Ikehara et al. | arXiv 2026 | [10.48550/arXiv.2604.21022](https://doi.org/10.48550/arXiv.2604.21022) | core |
| [T151](https://ieeexplore.ieee.org/document/11534304/) | 2026 | A Hardware-Efficient Hybrid Beamforming Architecture for Near-Field Beam Training in 6G Wideband XL-MIMO Systems | Fadi F.M. Qaid et al. | IEEE OJ-COMS 2026 | [10.1109/OJCOMS.2026.3695965](https://doi.org/10.1109/OJCOMS.2026.3695965) | core |
| [T152](https://link.springer.com/10.1007/s11432-025-4884-2) | 2026 | Design of a wideband phased array using true-time-delay and phase-shifter (TTD-PS) hybrid beamforming for beam squint mitigation | Shan Jiang et al. | Sci. China Inf. Sci. 2026 | [10.1007/s11432-025-4884-2](https://doi.org/10.1007/s11432-025-4884-2) | core |
| [T153](https://ieeexplore.ieee.org/document/11531197/) | 2026 | Mitigating Beam Squint in Wideband Transmission: A Hardware-Aware TTD Precoding for XL Arrays | Muhammad Qurratulain Khan et al. | IEEE TWC 2026 | [10.1109/TWC.2026.3693793](https://doi.org/10.1109/TWC.2026.3693793) | core |
| [T154](https://ieeexplore.ieee.org/document/11464689/) | 2026 | Near-Field Wideband Beamforming for ISAC via Algorithm Unrolling | Lei Wang et al. | IEEE ICASSP 2026 | [10.1109/ICASSP55912.2026.11464689](https://doi.org/10.1109/ICASSP55912.2026.11464689) | core |
| [T155](http://arxiv.org/abs/2605.06930) | 2026 | Homomorphic Directional Beamforming with Analog True Time Delay Arrays | Ibrahim Pehlivan & Danijela Cabric | arXiv 2026 | [10.48550/arXiv.2605.06930](https://doi.org/10.48550/arXiv.2605.06930) | core |
| [T156](https://doi.org/10.1109/INFOCOM59046.2026.11571374) | 2026 | WiFocus: Bandwidth-Aware Beam Focusing in Wideband Sub-Terahertz Wireless Networks | Qiufeng Rui et al. | IEEE INFOCOM 2026 | [10.1109/INFOCOM59046.2026.11571374](https://doi.org/10.1109/INFOCOM59046.2026.11571374) | core |
| [T157](https://ieeexplore.ieee.org/document/11602475/) | 2026 | A 0.14-mm2 Mixed-Type True-Time Delay Circuit Based on Slow-Wave Transmission Lines Covering 52.8ps for 5G/B5G Carrier Aggregation | Qingbin Li et al. | IEEE IMS-RFTT 2026 | [10.1109/IMSRFTT43070.2026.11602475](https://doi.org/10.1109/IMSRFTT43070.2026.11602475) | core |
| [T158](https://ieeexplore.ieee.org/document/11548540/) | 2026 | A preliminary evaluation on uplink coverage extension in millimeter wave communication using repeater with TTD array | Masahiro Takigawa et al. | IEICE Communications Express 2026 | [10.23919/comex.2026XBL0066](https://doi.org/10.23919/comex.2026XBL0066) | core |
| [T159](https://ieeexplore.ieee.org/document/11577735/) | 2026 | Deep Learning-Based TTD Hybrid Beamforming for Wideband Near-Field UCA Systems | Dong Ruan et al. | IEEE WCL 2026 | [10.1109/LWC.2026.3706723](https://doi.org/10.1109/LWC.2026.3706723) | core |
| [T160](https://ieeexplore.ieee.org/document/11441973/) | 2026 | Beyond Beam Sweeping: One-Shot Satellite Acquisition With Doppler-Aware Rainbow Beamforming | Juha Park et al. | IEEE TVT 2026 | [10.1109/TVT.2026.3675366](https://doi.org/10.1109/TVT.2026.3675366) | core |
| [T161](https://ieeexplore.ieee.org/document/11646580/) | 2026 | Two-Stage High-Resolution AoA Estimation with Rainbow Beams | Kitae Kang et al. | IEEE Access 2026 | [10.1109/ACCESS.2026.3722212](https://doi.org/10.1109/ACCESS.2026.3722212) | core |
| [T162](https://www.nature.com/articles/s44459-026-00058-7) | 2026 | Wireless wavefront shaping for non-coherent few-shot near-field localization | Vahid Yazdnian & Yasaman Ghasempour | npj Wireless Technol. 2026 | [10.1038/s44459-026-00058-7](https://doi.org/10.1038/s44459-026-00058-7) | core |
| [T163](https://doi.org/10.1109/TCSI.2026.3692512) | 2026 | Dual-Path Reactance Cell Theory and Its Application to a 6-bit K-Band True-Time-Delay Circuit | Soo-Sung Kim & Changkun Park | IEEE TCAS-I 2026 | [10.1109/TCSI.2026.3692512](https://doi.org/10.1109/TCSI.2026.3692512) | core |
| [T164](https://ieeexplore.ieee.org/document/11778039/) | 2026 | Homomorphic Directional Beamforming for Analog True-Time-Delay Arrays with Parameter Learning | Ibrahim Pehlivan & Danijela Cabric | 2026 29th International Wo… 2026 | [10.1109/WSA70353.2026.11778039](https://doi.org/10.1109/WSA70353.2026.11778039) | core |
| [T165](https://ieeexplore.ieee.org/document/11721147/) | 2026 | Pose-Aware CVaR-Certified Delay-Phase Precoding for Near-Field Wideband THz Links | Do Ngoc Tuan et al. | IEEE CL 2026 | [10.1109/LCOMM.2026.3740964](https://doi.org/10.1109/LCOMM.2026.3740964) | core |
| [T166](https://ieeexplore.ieee.org/document/11738913/) | 2026 | Rainbow Beamforming for Wideband LEO Satellite Communications: Principles, Applications, and Technical Challenges | Juha Park et al. | IEEE Commun. Mag. 2026 | [10.1109/MCOM.001.2600104](https://doi.org/10.1109/MCOM.001.2600104) | core |
| [T167](https://arxiv.org/abs/2605.04919) | 2026 | Phase-Time Array Enabled Multistatic Sensing with Multi-Level Fusion for UAV Localization | Ming Gao et al. | arXiv 2026 | [10.48550/ARXIV.2605.04919](https://doi.org/10.48550/ARXIV.2605.04919) | core |
| [T168](https://ieeexplore.ieee.org/document/11797724/) | 2026 | Subarray-Based Fast Beam Management for Wideband MIMO Systems | Sangmok Shin et al. | IEEE TSP 2026 | [10.1109/TSP.2026.3754411](https://doi.org/10.1109/TSP.2026.3754411) | bg |
| [T169](https://ieeexplore.ieee.org/document/11775606/) | 2026 | TTD-assisted Hybrid Beamfocusing for Near-Field Wideband Integrated Sensing and Communication | Mingjun Lu et al. | IEEE IoT-J 2026 | [10.1109/JIOT.2026.3750730](https://doi.org/10.1109/JIOT.2026.3750730) | core |
| [T170](https://doi.org/10.1109/LMWT.2026.3700708) | 2026 | A 110–135 GHz Ultracompact True Time Delay With Low Delay Variation in 22-nm CMOS FDSOI | Yu-Qi Liu et al. | IEEE MWTL 2026 | [10.1109/LMWT.2026.3700708](https://doi.org/10.1109/LMWT.2026.3700708) | core |
| [T171](https://doi.org/10.1109/JSSC.2026.3744891) | 2026 | A 2–32 GHz RF Spectrum-Sensing Front End Based on a Programmable Phase-Delay Array | Li-Wen Zhong et al. | IEEE JSSC 2026 | [10.1109/JSSC.2026.3744891](https://doi.org/10.1109/JSSC.2026.3744891) | core |
| [T172](https://doi.org/10.1109/LMWT.2026.3693945) | 2026 | An 8–16 GHz Low-Loss Variation 125 ps Active Trombone True Time Delay Cell | A. Besharati Rad et al. | IEEE MWTL 2026 | [10.1109/LMWT.2026.3693945](https://doi.org/10.1109/LMWT.2026.3693945) | core |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | Kyung Pil Jung & J. Kim | IEEE MWTL 2026 | [10.1109/LMWT.2026.3697975](https://doi.org/10.1109/LMWT.2026.3697975) | core |

* * *

## 收录说明

- **范围**：相时阵波束赋形的器件、电路、阵列架构、信号处理与系统研究，含延时单元与芯片、光子与漏波器件、混合波束赋形架构、波束斜视与分裂抑制、波束训练与码本、时延-相位预编码、近场宽带赋形、彩虹波束与频向映射、感知定位与通感一体化。
- **数据来源**：条目元数据取自维护者的 Zotero 文献库（TTD 分类），经 `tools/fetch_zotero.py` 抓取、`tools/build_data.py` 归一后由 `tools/build_site.py` 生成本文；另有 `data/manual_additions.yml` 补录不在 Zotero 中但属本索引范围的论文，与 Zotero 条目走同一条清洗、去重与编号流水线。
- **去重**：同一工作若同时存在预印本与正式版、会议版与期刊版，只保留正式发表的一条，优先级为期刊 > 会议 > 预印本。共合并 9 组重复，明细见 `data/merges.csv`。
- **核验层级**：所有条目题录信息已核；标 † 的硬件指标取自题名或摘要、未与全文逐项核对；无 † 者取自原文正文（对应 `verified: full`，见 `data/pta.json`）；其余指标空缺表示原文未披露或尚未核校，`data/review.csv` 给出待补字段清单。
- **剔除**：2 条非文献条目（附件、网页快照）未计入索引。
- **单位**：延时以 ps 或 ns 计、频率以 GHz 计、面积以 mm² 计、功耗以 mW 计。
- **双语**：本文件为中文版，英文版见 [README.en.md](README.en.md)；在线站点右上角可切换中英文，默认按浏览器语言选择。
- **检索与排序**：支持空格分隔多词搜索与 11 个维度筛选（含年代、文献类型、国家／地区、单位与高频作者），维度间取交集、计数交叉过滤；排序下拉提供年份、编号、题名、出处、单位与首作者六个键，年份排序同年内按月、日与编号细排，卡片与表格共用同一状态，表格表头点击亦可切换。编号按发表时间（年 → 月 → 日）升序分配，仅知年份的条目排在当年末尾，日期来源见 `data/pubdates.yml`。
- **卡片内容**：卡片顶部按层级显示与图例同色的文字徽章（器件／阵列／算法／系统），顶边为同色 4px 色条；显示逐篇人工核定、可加长的「要点」（不直接贴摘要）与「关键结果」指标行，题名直达论文，右上角标 `YYYY-MM`；底部给出 DOI／出版方论文链接与默认收起的「出处与作者」区（完整引用、作者、第一作者单位全称、DOI、Zotero key）。

## 数据与复现

数据源是 `data/pta.json`，页面渲染在 `assets/app.js`，词表在 `data/abbr.json`。新增或修订条目的路径：

```bash
python tools/fetch_zotero.py     # 1. 从 Zotero 抓取最新元数据（或 --csv 指定导出文件）
python tools/fetch_affiliations.py  # 1.5 抓取作者单位（OpenAlex）；单位有变动时才需重跑
python tools/build_data.py       # 2. 清洗、去重、编号、推断 facet -> data/pta.json
python tools/build_site.py       # 3. 生成 assets/data.js 与 README.md / README.en.md（含缩写表）
python tools/plot_figs.py        # 4.（可选）重绘中英两套统计图
```

人工覆盖层按用途分文件，均以 Zotero 条目 key 为索引；改动后重跑第 2、3 步即可。不要手改 `README.md`、`README.en.md` 或 `assets/data.js`——它们会在第 3 步被重新生成覆盖：

| 文件 | 作用 |
|---|---|
| `data/overrides.yml` | 修正自动推断的字段；同一工作的多版本合并用 `merge_into` 声明 |
| `data/manual_additions.yml` | 补录不在 Zotero 中但属于本索引范围的论文，走同一清洗与编号流水线 |
| `data/pubdates.yml` | 补全仅知年份条目的年月／日，来源为 Crossref / OpenAlex / 会期；不猜月份 |
| `data/summaries.json` | 逐篇人工撰写的双语要点，优先级高于自动摘要 |
| `data/abbr.json` | 站点与本节共用的中英术语缩写表 |

编号若因补录需要整体后移，运行 `python tools/renumber_ids.py`，再按「build_data → renumber_ids → build_data → build_site」顺序重跑；编号唯一真源是 `data/legacy_ids.json`。

## 引用

若本索引对你的研究或标准化工作有帮助，请引用：

```
@misc{pta2026index,
  title  = {Phase Time Array Beamforming: An Index},
  author = {Mo, Jianhua and {SJTU Wireless AI Lab}},
  year   = {2026},
  note   = {An index of phase-time array beamforming: delay devices,
            array architectures, precoding and rainbow-beam training},
  url    = {https://github.com/SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming}
}
```

## 许可

本仓库采用**数据与代码分离**的双许可：

| 范围 | 文件 | 许可 |
|---|---|---|
| 数据与文档 | `data/pta.json`、`data/taxonomy.yml`、`data/schema.json`、`assets/data.js`、`README.md`、`README.en.md` 及文内各表 | CC BY 4.0 |
| 站点代码 | `index.html`、`assets/app.js`、`assets/style.css`、`tools/*.py` | MIT |

**CC BY 4.0** 允许复制、再分发、改编并用于商业目的，条件是署名并注明是否作出修改。**MIT** 允许在保留版权与许可声明的前提下自由使用、修改与再分发。

> 条目中的论文题目、作者、出版信息等事实性内容，其权利仍归各原文作者与出版方；本许可仅覆盖本仓库自行整理的数据结构、字段取值与文字说明。

* * *

© 2026 SJTU-WirelessAI-Lab · 数据截至 2026-12
