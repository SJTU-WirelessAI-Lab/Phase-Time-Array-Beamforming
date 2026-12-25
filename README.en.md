# Phase Time Array Beamforming: An Index

> [!IMPORTANT]
> **Browse online (web version recommended)**
>
> **[sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/)**
>
> Five linked sections, 11 facets, 8 sort keys, card/table views, Chinese/English toggle; the Markdown tables below are the static version.

[中文](README.md) ｜ **English**

A literature index for **phase-time array beamforming**: **173** works published between **2016** and **2026**, each normalized to publication date, first author, first-author affiliation, hardware layer (device / array / algorithm / system), phase-time structure, delay implementation, operating band and the hardware metrics disclosed in the source, with a full citation.

Entries come in two scopes: **core (158)** — work that directly studies phase-time arrays or true-time delay (TTD), whether device, circuit, architecture, algorithm or system; and **background (15)** — related wideband, millimetre-wave, THz and phased-array literature that supplies context and is excluded from core counts.

Site map: [Catalog](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#catalog) · [Roadmap matrix](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#matrix) · [Distribution & trends](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#trends) · [Abbreviations](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#abbr) · [About](https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/#about)

* * *

## 摘要

本仓库索引 **173** 篇相时阵波束赋形文献（2016–2026），覆盖真时延器件与电路、从全时延与稀疏时延到子阵混合及相时联合（JPTA）的阵列架构、时延-相位预编码、彩虹波束训练与频向映射、近场宽带聚焦，以及感知定位应用。每条记录具有稳定 ID，归入硬件层级、功能、相时结构与频段四个正交维度，并附原文披露的硬件指标。题录信息与 Zotero 库机器核对；硬件指标按题名或摘要原文照录并标 † 待核，已逐项核对正文者不标 †（`verified: full`）；原文未披露者一律留空，不做推算。

* * *

## Contents

- [摘要（中文）](#摘要)
- [At a glance](#at-a-glance)
- [Site features](#site-features)
- [Phase-time structure taxonomy](#phase-time-structure-taxonomy)
- [Delay devices and circuits](#delay-devices-and-circuits)
- [Array architectures](#array-architectures)
- [Beam training and rainbow beams](#beam-training-and-rainbow-beams)
- [Precoding, squint mitigation and near field](#precoding-squint-mitigation-and-near-field)
- [Sensing, localization and system theory](#sensing-localization-and-system-theory)
- [Field definitions](#field-definitions)
- [Abbreviations](#abbreviations)
- [Full bibliography](#full-bibliography)
- [Scope and method](#scope-and-method)
- [Data & reproduction](#data--reproduction)
- [Citation](#citation)
- [License](#license)

* * *

## At a glance

- **173** entries (core 158 / background 15) spanning **2016 – 2026**, i.e. **11** active years.
- Venue types: **110** journal, **51** conference, **12** preprint.
- Layer distribution: device and circuit **39**, array architecture **16**, algorithm **106**, system and theory **43** (layers are multi-valued, so the sum exceeds the entry count).
- Most frequent venues: IEEE TWC(19), arXiv(12), IEEE JSSC(11), IEEE JSAC(10), IEEE TCOM(8), IEEE WCL(7).
- Most prolific first authors: Veljko Boljanovic(5), Dang Qua Nguyen(3), Qiuyan Xu(3), Ish Kumar Jain(3), Aditya Wadaskar(3), Ibrahim Pehlivan(3).

The cross-tabulation below counts entries by year and phase-time structure. "TTD only" means elements carry true delay with no phase shifter; "Joint phase-time (JPTA)" corresponds to architectures that place both a phase shifter and a delay unit at every element or subarray; "Delay-phase precoding" covers joint optimisation of phase and delay codewords in baseband or RF; "Quasi-TTD" gathers photonic, leaky-wave and dispersive approximations; "Phase-only" is the conventional phased array usually used as the beam-squint reference.

| Year | Joint phase-time (JPTA) | TTD only | Delay-phase precoding | Quasi-TTD | Phase-only (reference) | Not applicable | Total |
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
| **Total** | **20** | **80** | **18** | **20** | **10** | **25** | **173** |

![Entries per year and cumulative total](assets/fig-cumulative-en.png)

![Yearly composition by phase-time structure](assets/fig-structure-en.png)

* * *

## Site features

The online site organizes the same data into five linked sections; all figures and the catalog share one source:

1. **Catalog** — 11 facets (layer, phase-time structure, function, implementation, band, scope, document type, decade, country/region, affiliation, author). Each facet selects one value at a time (click again to clear) and facets are AND-ed; each count is computed with that facet excluded, with a selected-count badge and a clear button. Search spans titles, authors, affiliations, venues, IDs, bilingual highlights, facet labels, country/region and Zotero keys; all terms must match.
2. **Roadmap matrix** — four side-by-side tracks (devices, arrays, algorithms, systems) listing ID, year-month, band, structure, function, implementation and first affiliation; one paper may appear in several tracks.
3. **Distribution & trends** — four finding cards and nine pure-CSS bar panels, all computed live on page load; multi-value facets count tag occurrences.
4. **Abbreviations** — 38 bilingual terms with a search box; see the next section.
5. **About** — four panels on scope, field definitions, data & reproduction, citation & license.

Eight sort options are available: year and ID in both directions, title, venue, affiliation and first author ascending; table headers also toggle direction. Within a year, the year sort compares month, day and ID: a larger ID is newer, so year-descending also puts larger IDs first. Cards and the table share one sort state, and table headers are clickable. The card badge and the table's second column both show `YYYY-MM` (year only when the month is unknown); each card can expand to reveal the full citation, authors, first affiliation, DOI and Zotero key.

* * *

## Phase-time structure taxonomy

| Code | Structure | Entries | Meaning |
|---|---|---|---|
| `joint_phase_time` | Joint phase-time (JPTA) | 20 | Each element or subarray carries both a phase shifter and a delay unit |
| `ttd_only` | TTD only | 80 | Elements apply true time delay only, with no phase shifter |
| `delay_phase` | Delay-phase precoding | 18 | Phase and delay codewords jointly optimized in baseband or RF |
| `quasi_ttd` | Quasi-TTD | 20 | True delay approximated with photonic, dispersive or leaky-wave devices |
| `phase_only` | Phase-only (reference) | 10 | Conventional phased array, used as the beam-squint reference |
| `na` | Not applicable | 25 | Theory, propagation or protocol work without a specific phase-time structure |

* * *

## Delay devices and circuits

All entries at the device and circuit layer, background items included (marked bg). The delay implementation is adjudicated by hand from the mechanism readable in the title and abstract, and only the stage where the delay is actually formed is recorded. Where the source does not disclose it the cell reads "to verify" — the journal name is never used as a proxy. Fields marked **†** are quoted from the title or abstract and have not been checked against the full text; entries without a dagger have been verified against the body text (`verified: full`). Delay ranges are the programmable spans declared in the source, with no processing beyond unit conversion.

| ID | Year | First author | Affiliation | Work | Delay implementation | Band | Delay range | Process | Area (mm²) | Bits | Venue |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T002 | 2016 | Wen Piao Lin & Yu-Fang Hsu | Chang Gung University, Taiwan | Photonic True Time-Delay Beam Steering for Radars | Photonic delay | 5.9–17 GHz† | — | — | — | — | EMERGING 2016 |
| [T003](http://ieeexplore.ieee.org/document/8000624/) (bg) | 2017 | Dennis W. Prather et al. | University of Delaware, USA +2 | Optically Upconverted, Spatially Coherent Phased-Array-Antenna Feed Networks for Beam-Space MIMO in 5G Cellular Communications | — | Unspecified | — | — | — | — | IEEE TAP |
| [T004](https://doi.org/10.1109/VLSIC.2018.8502268) (bg) | 2018 | Lukas Kull et al. | IBM Research - Zurich, Switzerland +2 | A 10-Bit 20–40 GS/S ADC with 37 dB SNDR at 40 GHz Input Using First Order Sampling Bandwidth Calibration | — | 40 GHz† | — | — | — | 10† | IEEE Symp. VLSI Circuits |
| [T005](https://doi.org/10.1109/RFIC.2018.8428977) | 2018 | Moon-Kyu Cho et al. | Georgia Institute of Technology, USA | A True Time Delay-based SiGe Bi-directional T/R Chipset for Large-Scale Wideband Timed Array Antennas | Switched line + Slow-wave / artificial line | Multi-band / general | 508 ps† | SiGe | — | — | IEEE RFIC |
| [T007](https://doi.org/10.1109/JSSC.2019.2894357) | 2019 | Sunmin Jang et al. | University of Michigan, USA +2 | A 1-GHz 16-Element Four-Beam True-Time-Delay Digital Beamformer | Digital baseband / discrete-time | 1 GHz† | — | — | — | — | IEEE JSSC |
| [T008](https://doi.org/10.1109/JSSC.2019.2899734) (bg) | 2019 | Jian Pang et al. | Tokyo Institute of Technology, Japan +2 | A 28-GHz CMOS Phased-Array Transceiver Based on LO Phase-Shifting Architecture With Gain Invariant Phase Tuning for 5G New Radio | — | 28 GHz† | — | — | — | — | IEEE JSSC |
| [T009](https://ieeexplore.ieee.org/document/8786920/) | 2019 | Erfan Ghaderi et al. | Washington State University, USA +2 | An Integrated Discrete-Time Delay-Compensating Technique for Large-Array Beamformers | Digital baseband / discrete-time | Unspecified | — | — | — | — | IEEE TCAS-I |
| [T012](https://doi.org/10.1109/ISSCC19947.2020.9063006) (bg) | 2020 | H.-C. Park et al. | Samsung Electronics, Korea | 4.1 A 39GHz-Band CMOS 16-Channel Phased-Array Transceiver IC with a Companion Dual-Stream IF Transceiver IC for 5G NR Base-Station Applications | — | 39 GHz† | — | — | — | — | IEEE ISSCC |
| [T014](https://doi.org/10.23919/EuCAP48036.2020.9135934) | 2020 | Ali Araghi et al. | University of Surrey, UK | Holographic-Based mmW-Wideband Bidirectional Frequency Scanning Leaky Wave Antenna | Leaky-wave antenna | mmWave | — | — | — | — | EuCAP |
| [T015](https://doi.org/10.1038/s41467-020-15761-4) | 2020 | Yasaman Ghasempour et al. | Rice University, USA +2 | Single-shot link discovery for terahertz wireless networks | Leaky-wave antenna | THz | — | — | — | — | Nat. Commun. |
| [T021](https://dl.acm.org/doi/10.1145/3384419.3430717) | 2020 | Yasaman Ghasempour et al. | Rice University, USA +2 | LeakyTrack: non-coherent single-antenna nodal and environmental mobility tracking with a leaky-wave antenna | Leaky-wave antenna | Unspecified | — | — | — | — | ACM SenSys |
| [T022](https://ieeexplore.ieee.org/document/9204450/) | 2020 | Minjae Jung & Byung-Wook Min | Yonsei University, Korea +2 | A Compact 3–30-GHz 68.5-ps CMOS True-Time Delay for Wideband Phased Array Systems | Switched line + Switched LC / all-pass | 3–30 GHz† | 68.5 ps† | CMOS | — | 4† | IEEE TMTT |
| [T025](https://ieeexplore.ieee.org/document/9378791/) | 2021 | Aravind Nagulu et al. | Columbia University, USA +2 | A Full-Duplex Receiver With True-Time-Delay Cancelers Based on Switched-Capacitor-Networks Operating Beyond the Delay–Bandwidth Limit | Switched capacitor | sub-6 GHz | — | — | — | — | IEEE JSSC |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | Princeton University, USA +2 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | Leaky-wave antenna | 360–400 GHz† | — | — | — | — | IEEE JSSC |
| [T041](https://ieeexplore.ieee.org/abstract/document/9826357) | 2022 | Banaful Paul et al. | The Ohio State University, USA | Photonic Beamforming for 5G and Beyond: A Review of True Time Delay Devices Enabling Ultra-Wideband Beamforming for mmWave Communications | Photonic delay | mmWave | — | — | — | — | IEEE Access |
| [T046](https://doi.org/10.1109/JSSC.2022.3167431) | 2022 | Shuxin Ming et al. | University of Illinois Urbana-Champaign, USA | A Commutated-LC RF Broadband Delay Circuit | Switched LC / all-pass | sub-6 GHz | — | CMOS 65 nm | — | — | IEEE JSSC |
| [T047](https://ieeexplore.ieee.org/document/9567822/) | 2022 | Chung-Ching Lin et al. | Washington State University, USA +2 | Multi-Mode Spatial Signal Processor With Rainbow-Like Fast Beam Training and Wideband Communications Using True-Time-Delay Arrays | Digital baseband / discrete-time | mmWave | — | — | — | — | IEEE JSSC |
| [T049](https://ieeexplore.ieee.org/document/10002553/) | 2022 | Yue Zhao & Lei Ge | Shenzhen University, China | A Simple Ultra-Wideband Transmit-Array With True Time Delay Lines | Metasurface / TTD transmitarray + Antenna-level delay | Unspecified | — | — | — | — | IEEE CAMA |
| [T060](https://ieeexplore.ieee.org/document/10089498/) | 2023 | Travis Forbes et al. | Sandia National Laboratories, USA | A 0.2–2 GHz Time-Interleaved Multistage Switched-Capacitor Delay Element Achieving 2.55–448.6 ns Programmable Delay Range and 330 ns/mm² Area Efficiency | Switched capacitor | 0.2–2 GHz† | 2.55–448.6 ns† | — | — | — | IEEE JSSC |
| [T061](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | 2023 | Subhajit Karmakar et al. | Princeton University, USA +2 | Full-Duplex Beamforming in the Sub-Terahertz Regime | Leaky-wave antenna | sub-THz | — | — | — | — | IEEE IRMMW-THz |
| [T066](https://ieeexplore.ieee.org/document/10193778/) | 2024 | Peigen Yu & Dixian Zhao | Southeast University, China +2 | Design Considerations for Wideband Hybrid Large-Scale Antenna Array and Implementation of a 5–23-GHz CMOS True-Time-Delay Circuit | Variable line (trombone / reflective) | 5–23 GHz† | 125 ps† | CMOS 40 nm | 0.85† | 3† | IEEE TCAS-II |
| [T071](https://www.nature.com/articles/s41586-024-07075-y) | 2024 | Bala Govind et al. | Cornell University, USA | Ultra-compact quasi-true time delay for boosting wireless channel capacity | Variable line (trombone / reflective) | Unspecified | — | — | — | — | Nature |
| [T072](https://ieeexplore.ieee.org/document/10528972/?arnumber=10528972) | 2024 | Mohamed Eleraky et al. | ETH Zurich, Switzerland +2 | A Mm-Wave Phase-Time Co-Apertured Transceiver Array with Beam Squinting Mitigation for Wideband Beamforming/Spatial-Nulling | Switched capacitor | 25–32 GHz | 120 ps | CMOS 45 nm SOI | 12.5 | — | IEEE CICC |
| [T080](https://ieeexplore.ieee.org/document/10438862/) | 2024 | Yunli Li et al. | Southeast University, China +2 | A Wideband Transmitarray Antenna Based on True-Time Delay Magneto-Electric Dipole Elements | Metasurface / TTD transmitarray + Antenna-level delay | Multi-band / general | — | — | — | — | IEEE TCAS-II |
| [T099](https://ieeexplore.ieee.org/document/10858129/?arnumber=10858129) (bg) | 2025 | Changsheng You et al. | Southern University of Science and Technology, China +11 | Next Generation Advanced Transceiver Technologies for 6G and Beyond | — | Unspecified | — | — | — | — | IEEE JSAC |
| [T113](https://ycyk.spacejournal.cn/cn/article/doi/10.12347/j.ycyk.20250227005) | 2025 | HUANG Zifan | Xidian University, China +2 | 一种面向多天线系统的高面积效率2~18 GHz真延迟电路设计 | Slow-wave / artificial line | 2–18 GHz† | 378 ps† | SiGe BiCMOS 0.13 µm | 2.7† | 6† | 遥测遥控 |
| [T115](https://opg.optica.org/abstract.cfm?URI=oe-33-10-20619) | 2025 | Ruixuan Wang et al. | University of Chinese Academy of Sciences, China +2 | Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer | Photonic delay | cm-wave (C/X/Ku) | — | — | — | — | Opt. Express |
| [T123](https://www.nature.com/articles/s41467-025-62854-z) | 2025 | Mian Wang et al. | Tsinghua University, China +2 | Frequency-comb-steered ultrawideband quasi-true-time-delay beamformer for integrated sensing and communication | Photonic delay | sub-6 GHz | — | — | — | — | Nat. Commun. |
| [T127](https://ieeexplore.ieee.org/document/11174193/) (bg) | 2025 | A. J. Mackay & G. V. Eleftheriades | University of Toronto, Canada | Nonreciprocal Magnetless Phased-Array Antenna with Decoupled Beam Scanning | — | Unspecified | — | — | — | — | Metamaterials Congr. |
| [T128](https://www.researchsquare.com/article/rs-7566380/v1) | 2025 | Linjie Zhou et al. | Shanghai Jiao Tong University, China +3 | Fully-Connected Microwave Photonic Multi-Beamformer with Fast Beam-Steering for Broadband Wireless Communication | Photonic delay | cm-wave (C/X/Ku) | 310.84 ps† | — | — | — | arXiv |
| [T146](https://ieeexplore.ieee.org/document/11129214/) | 2026 | Mohmad Aasif Bhat & Imon Mondal | Indian Institute of Technology Kanpur, India | A 3–5.5 GHz Compact, Power-Efficient, Switched LC Delay-Line With 0.2–1.1 ns Delay Range | Switched LC / all-pass | 3–5.5 GHz† | 0.2–1.1 ns† | CMOS 65 nm | — | — | IEEE JSSC |
| [T147](https://ieeexplore.ieee.org/document/11202242/) | 2026 | Peigen Yu & Dixian Zhao | Southeast University, China | A 6–33-GHz Half-Nanosecond True-Time Delay Line With Gain Compensation for Wideband Large-Scale Antenna Array | Switched line | 6–33 GHz† | 500 ps† | — | — | — | IEEE TCAS-I |
| [T152](https://link.springer.com/10.1007/s11432-025-4884-2) | 2026 | Shan Jiang et al. | Purple Mountain Laboratories, China +2 | Design of a wideband phased array using true-time-delay and phase-shifter (TTD-PS) hybrid beamforming for beam squint mitigation | Switched line | 5–34 GHz | 1 ns | CMOS 65 nm | 13.4 | 7 | Sci. China Inf. Sci. |
| [T157](https://ieeexplore.ieee.org/document/11602475/) | 2026 | Qingbin Li et al. | Shanghai Jiao Tong University, China +2 | A 0.14-mm2 Mixed-Type True-Time Delay Circuit Based on Slow-Wave Transmission Lines Covering 52.8ps for 5G/B5G Carrier Aggregation | Variable line (trombone / reflective) + Switched LC / all-pass + Slow-wave / artificial line | 21–31 GHz† | 52.8 ps† | CMOS 65 nm | 0.14† | — | IEEE IMS-RFTT |
| [T163](https://doi.org/10.1109/TCSI.2026.3692512) | 2026 | Soo-Sung Kim & Changkun Park | Soongsil University, Korea | Dual-Path Reactance Cell Theory and Its Application to a 6-bit K-Band True-Time-Delay Circuit | Switched line + Slow-wave / artificial line | cm-wave (C/X/Ku) | — | — | — | 6† | IEEE TCAS-I |
| [T170](https://doi.org/10.1109/LMWT.2026.3700708) | 2026 | Yu-Qi Liu et al. | ETH Zurich, Switzerland +2 | A 110–135 GHz Ultracompact True Time Delay With Low Delay Variation in 22-nm CMOS FDSOI | Slow-wave / artificial line | 110–135 GHz† | — | — | — | — | IEEE MWTL |
| [T171](https://doi.org/10.1109/JSSC.2026.3744891) | 2026 | Li-Wen Zhong et al. | Apple, USA +2 | A 2–32 GHz RF Spectrum-Sensing Front End Based on a Programmable Phase-Delay Array | Slow-wave / artificial line | 2–32 GHz† | — | — | — | — | IEEE JSSC |
| [T172](https://doi.org/10.1109/LMWT.2026.3693945) | 2026 | A. Besharati Rad et al. | Amirkabir University of Technology, Iran +2 | An 8–16 GHz Low-Loss Variation 125 ps Active Trombone True Time Delay Cell | Variable line (trombone / reflective) + Switched LC / all-pass | 8–16 GHz† | 125 ps† | — | — | — | IEEE MWTL |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | Korea Advanced Institute of Science and Technology, Korea +3 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | Switched LC / all-pass | 57–71 GHz† | — | — | — | — | IEEE MWTL |

Where the delay is formed determines how a family of work should be judged: devices by delay-bandwidth product and area efficiency, arrays by control dimensions, algorithms by training overhead. The table below groups entries by mechanism; a paper may appear in several groups.

| Implementation | Entries | Mechanism | Representative entries |
|---|---|---|---|
| Switched line | 5 | Switches select among delay-line segments; delay is discrete, resolution set by the number of segments | T005, T022, T147, T152, T163 |
| Variable line (trombone / reflective) | 4 | Line length varies continuously or quasi-continuously (trombone, reflective path); area traded for delay | T066, T071, T157, T172 |
| Switched capacitor | 3 | Multi-phase clocks sample charge on capacitors; delay set by clock phase — large range, but clock-bound | T025, T060, T072 |
| Switched LC / all-pass | 6 | Switched inductor-capacitor or all-pass networks under LPTV operation; large delay with wide instantaneous bandwidth | T022, T046, T146, T157, T172, T173 |
| Slow-wave / artificial line | 6 | Slow-wave and artificial transmission lines (ATL) trade phase velocity for delay in a short length | T005, T113, T157, T163, T170, T171 |
| Digital baseband / discrete-time | 3 | Delay realized in baseband or discrete time; scales with process, needs ADC/DAC support | T007, T009, T047 |
| Photonic delay | 5 | Optical delay (fibre dispersion, integrated optical TTD lines, frequency combs); huge bandwidth, size and power counted separately | T002, T041, T115, T123, T128 |
| Leaky-wave antenna | 5 | Frequency-scanning leaky-wave antennas map frequency to angle rather than using a lumped delay line | T014, T015, T021, T035, T061 |
| Metasurface / TTD transmitarray | 2 | Delay set by stripline length inside transmitarray/metasurface cells, with spatial feeding | T049, T080 |
| Antenna-level delay | 2 | Delay formed inside the antenna element, co-designed with the radiating structure | T049, T080 |

* * *

## Array architectures

RF front-end topologies for phase-time arrays: fully connected TTD, sparse TTD, subarray hybrids, joint phase-time (JPTA) and phase-only references. Antenna count, TTD count and RF chain count are filled only when the source states them explicitly.

| ID | Year | First author | Affiliation | Work | Structure | Band | Antennas | TTDs | Venue |
|---|---|---|---|---|---|---|---|---|---|
| [T020](https://ieeexplore.ieee.org/document/9110897/) | 2020 | Longfei Yan et al. | Shanghai Jiao Tong University, China +2 | A Dynamic Array-of-Subarrays Architecture and Hybrid Precoding Algorithms for Terahertz Wireless Communications | Not applicable | THz | — | — | IEEE JSAC |
| [T026](https://ieeexplore.ieee.org/document/9399122/?arnumber=9399122) | 2021 | Konstantinos Dovelos et al. | Universitat Pompeu Fabra, Spain +2 | Channel Estimation and Hybrid Combining for Wideband Terahertz Massive MIMO Systems | TTD only | THz | — | — | IEEE JSAC |
| [T027](https://ieeexplore.ieee.org/document/9473600/) (bg) | 2021 | Shadi Abu-Surra et al. | University of California, Santa Barbara, USA +3 | End-to-end 140 GHz Wireless Link Demonstration with Fully-Digital Beamformed System | Not applicable | sub-THz | — | — | IEEE ICC |
| [T031](https://ieeexplore.ieee.org/document/9398864/) | 2021 | Feifei Gao et al. | Beijing Institute of Technology, China +5 | Wideband Beamforming for Hybrid Massive MIMO Terahertz Communications | TTD only | THz | — | — | IEEE JSAC |
| [T045](https://ieeexplore.ieee.org/document/9852650/?arnumber=9852650) | 2022 | Longfei Yan et al. | Shanghai Jiao Tong University, China +2 | Energy-Efficient Dynamic-Subarray With Fixed True-Time-Delay Design for Terahertz Wideband Hybrid Beamforming | TTD only | THz | — | — | IEEE JSAC |
| [T051](http://arxiv.org/abs/2212.07484) | 2022 | Dang Qua Nguyen & Taejoon Kim | University of Kansas, USA | True-Time Delay-Based Hybrid Precoding Under Time Delay Constraints in Wideband THz Massive MIMO Systems | TTD only | THz | — | — | arXiv |
| T058 | 2023 | Prabir K Saha | Analog Devices, USA | A Quantitative Analysis of the Power Advantage of Hybrid Beamforming for Multi-Beam Phased Array Receivers | Phase-only (reference) | mmWave | — | — | — |
| [T061](https://doi.org/10.1109/IRMMW-THz57677.2023.10298902) | 2023 | Subhajit Karmakar et al. | Princeton University, USA +2 | Full-Duplex Beamforming in the Sub-Terahertz Regime | Quasi-TTD | sub-THz | — | — | IEEE IRMMW-THz |
| [T067](https://ieeexplore.ieee.org/document/10381610/) | 2024 | Ping-Hsiang Chang & Tzi-Dar Chiueh | National Taiwan University, Taiwan +2 | Hybrid Beamforming for Wideband Terahertz Massive MIMO Communications with Low-Resolution Phase Shifters and True-Time-Delay | TTD only | THz | — | — | IEEE TWC |
| [T109](https://ieeexplore.ieee.org/document/10937230/?arnumber=10937230) | 2025 | Abdolrasoul Sakhaei Gharagezlou et al. | University of Oulu, Finland | Optimizing TTD-based Wideband Hybrid Beamforming for Energy-Efficient Wireless Power Transfer | TTD only | Unspecified | — | — | IEEE CL |
| [T116](https://ieeexplore.ieee.org/document/11161602/) | 2025 | Aditya Wadaskar & Danijela Cabric | University of California, Los Angeles, USA | Hybrid True-Time-Delay Array-Based Subband Beam Design for Multi-User Data Communication | TTD only | THz | — | — | IEEE ICC |
| [T130](https://ieeexplore.ieee.org/document/11150370/) | 2025 | Mayur S. Marinaik & Naveen Kadayinti | Indian Institute of Technology Dharwad, India | A Review of True Time Delay-Based Beamforming and Analysis of Some Practical Implications | TTD only | Unspecified | — | — | IEEE Microwave Mag. |
| [T136](http://arxiv.org/abs/2512.08162) | 2025 | Benjamin W. Domae et al. | University of California, Los Angeles, USA | Millimeter-Wave True-Time Delay Array Beamforming with Robustness to Mobility | TTD only | mmWave | — | — | arXiv |
| [T141](https://doi.org/10.23919/NRSM68586.2026.11551087) | 2026 | Qiufeng Rui et al. | Princeton University, USA +2 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | Quasi-TTD | sub-6 GHz | — | — | USNC-URSI NRSM |
| [T171](https://doi.org/10.1109/JSSC.2026.3744891) | 2026 | Li-Wen Zhong et al. | Apple, USA +2 | A 2–32 GHz RF Spectrum-Sensing Front End Based on a Programmable Phase-Delay Array | Joint phase-time (JPTA) | Multi-band / general | — | — | IEEE JSSC |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | Korea Advanced Institute of Science and Technology, Korea +3 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | Joint phase-time (JPTA) | mmWave | — | — | IEEE MWTL |

* * *

## Beam training and rainbow beams

Frequency-direction mapping (rainbow beams) turns wideband beam squint from a defect into a resource: a single sweep covers the whole angle-frequency plane. This family is judged by training overhead, codebook structure and multi-user access.

| ID | Year | First author | Affiliation | Work | Structure | Band | Venue |
|---|---|---|---|---|---|---|---|
| [T010](https://ieeexplore.ieee.org/document/9048885/) | 2019 | Han Yan et al. | University of California, Los Angeles, USA | Wideband Millimeter-Wave Beam Training with True-Time-Delay Array Architecture | TTD only | mmWave | Asilomar |
| T013 | 2020 | Christoph Jans et al. | Technische Universität Dresden, Germany | Fast Beam Alignment through Simultaneous Beam Steering and Power Spectrum Estimation Using a Frequency Scanning Array | Quasi-TTD | mmWave | — |
| [T015](https://doi.org/10.1038/s41467-020-15761-4) | 2020 | Yasaman Ghasempour et al. | Rice University, USA +2 | Single-shot link discovery for terahertz wireless networks | Quasi-TTD | THz | Nat. Commun. |
| [T016](https://ieeexplore.ieee.org/document/9154233/) | 2020 | Veljko Boljanovic et al. | University of California, Los Angeles, USA +2 | Design of Millimeter-Wave Single-Shot Beam Training for True-Time-Delay Array | TTD only | mmWave | IEEE SPAWC |
| [T017](https://ieeexplore.ieee.org/document/9120815/) | 2020 | Christoph Jans et al. | Technische Universität Dresden, Germany | Frequency-Selective Analog Beam Probing for Millimeter Wave Communication Systems | Not applicable | mmWave | IEEE WCNC |
| [T018](https://ieeexplore.ieee.org/document/9003298/) | 2020 | Bangzhao Zhai et al. | Shanghai Jiao Tong University, China | THzPrism : Frequency-Based Beam Spreading for Terahertz Communication Systems | TTD only | THz | IEEE WCL |
| [T019](http://arxiv.org/abs/2007.08713) | 2020 | Veljko Boljanovic et al. | University of California, Los Angeles, USA +2 | True-Time-Delay Arrays for Fast Beam Training in Wideband Millimeter-Wave Systems | TTD only | mmWave | arXiv |
| [T024](https://ieeexplore.ieee.org/document/9349090/) | 2021 | Veljko Boljanovic et al. | University of California, Los Angeles, USA +2 | Fast Beam Training With True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | TTD only | mmWave | IEEE TCAS-I |
| [T030](https://doi.org/10.1109/JSAC.2021.3071817) | 2021 | Jingbo Tan & Linglong Dai | Tsinghua University, China | Wideband Beam Tracking in THz Massive MIMO Systems | Delay-phase precoding | THz | IEEE JSAC |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | Princeton University, USA +2 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | Quasi-TTD | THz | IEEE JSSC |
| [T038](https://ieeexplore.ieee.org/document/9681869/?arnumber=9681869) | 2022 | Ruifu Li et al. | University of California, Los Angeles, USA | Rainbow-Link: Beam-Alignment-Free and Grant-Free mmW Multiple Access Using True-Time-Delay Array | TTD only | sub-6 GHz | IEEE JSAC |
| [T044](https://ieeexplore.ieee.org/document/9784886/?arnumber=9784886) | 2022 | Qiuyan Xu et al. | Washington State University, USA +2 | A Switching-Less True-Time-Delay-Based Beam Probing Approach for Ultra-Low Latency Wireless Communications: System Analysis and Demonstration | TTD only | mmWave | IEEE TCAS-II |
| [T047](https://ieeexplore.ieee.org/document/9567822/) | 2022 | Chung-Ching Lin et al. | Washington State University, USA +2 | Multi-Mode Spatial Signal Processor With Rainbow-Like Fast Beam Training and Wideband Communications Using True-Time-Delay Arrays | TTD only | mmWave | IEEE JSSC |
| [T048](https://ieeexplore.ieee.org/document/9996173/) | 2022 | Sirani M. Perera et al. | Embry–Riddle Aeronautical University, USA +5 | A Fast DVM Algorithm for Wideband Time-Delay Multi-Beam Beamformers | TTD only | mmWave | IEEE TSP |
| [T050](https://doi.org/10.1109/MCAS.2022.3214408) | 2022 | Chung-Ching Lin et al. | Washington State University, USA +2 | Wideband Beamforming With Rainbow Beam Training Using Reconfigurable True-Time-Delay Arrays for Millimeter-Wave Wireless [Feature] | TTD only | mmWave | IEEE CAS Mag. |
| [T055](https://ieeexplore.ieee.org/document/10229065/) | 2023 | Ish Kumar Jain et al. | University of California San Diego, USA | mmFlexible: Flexible Directional Frequency Multiplexing for Multi-user mmWave Networks | Delay-phase precoding | mmWave | IEEE INFOCOM |
| [T056](https://doi.org/10.1109/ICASSP49357.2023.10094643) | 2023 | Veljko Boljanovic & Danijela Cabric | University of California, Los Angeles, USA | Joint Millimeter-Wave AoD and AoA Estimation Using one OFDM Symbol and Frequency-Dependent Beams | TTD only | mmWave | IEEE ICASSP |
| [T057](https://ieeexplore.ieee.org/document/9957130/) | 2023 | Mingyao Cui et al. | Tsinghua University, China +2 | Near-Field Rainbow: Wideband Beam Training for XL-MIMO | Not applicable | Unspecified | IEEE TWC |
| [T062](https://doi.org/10.1109/TNET.2023.3321641) | 2023 | Chia-Yi Yeh et al. | Brown University, USA +5 | Security and Angle-Frequency Coupling in Terahertz WLANs | Quasi-TTD | THz | IEEE/ACM ToN |
| [T065](https://ieeexplore.ieee.org/document/10437220/?arnumber=10437220) | 2023 | Aditya Wadaskar et al. | University of California, Los Angeles, USA | Structured Two-Stage True-Time-Delay Array Codebook Design for Multi-User Wideband Beam Training | TTD only | Multi-band / general | IEEE GLOBECOM |
| [T068](https://ieeexplore.ieee.org/document/10556361/?arnumber=10556361) | 2024 | Ding Zhao et al. | University of California, Los Angeles, USA | Fast Frequency-Direction Mapping Design for Data Communication With True-Time-Delay Array Architecture | TTD only | Unspecified | IEEE ICNC |
| [T070](https://ieeexplore.ieee.org/document/10179244/) | 2024 | Seungnyun Kim et al. | Seoul National University, Korea +2 | Fast and Accurate Terahertz Beam Management via Frequency-Dependent Beamforming | TTD only | THz | IEEE TWC |
| [T073](https://ieeexplore.ieee.org/document/10571276/?arnumber=10571276) | 2024 | Gui Zhou et al. | Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany +3 | Rainbow Beams for Wideband mmWave Radar: Beam Training | TTD only | mmWave | IEEE WCNC |
| [T078](https://ieeexplore.ieee.org/document/10622779/?arnumber=10622779) | 2024 | Mohammad Ali Mokri et al. | Washington State University, USA +2 | Custom Over-the-air Scalable mmWave Testbed for Fast TTD-Based Rainbow Beam Training | TTD only | mmWave | IEEE ICC |
| [T106](https://ieeexplore.ieee.org/document/10914514/?arnumber=10914514) | 2025 | Aditya Wadaskar et al. | University of California, Los Angeles, USA | Fast 3D Beam Training with True-Time-Delay Arrays in Wideband Millimeter-Wave Systems | TTD only | mmWave | IEEE TWC |
| [T107](https://ieeexplore.ieee.org/document/10978711/) | 2025 | Yeyue Cai et al. | Shanghai Jiao Tong University, China | Frequency-Dependent Beamforming for Hybrid Near-Far Field Communications Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Unspecified | IEEE WCNC |
| [T111](https://ieeexplore.ieee.org/document/10983769/) | 2025 | Aditya Wadaska et al. | University of California, Los Angeles, USA +2 | Demonstration of Fast OTA Chirp-Based Beam Training Using Analog TTD Array with Millimeter Wave Testbed for Applications in Radar Systems | TTD only | mmWave | IEEE CICC |
| [T112](https://ieeexplore.ieee.org/document/10845820/) | 2025 | Gui Zhou et al. | Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany +3 | Radar Rainbow Beams for Wideband mmWave Communication: Beam Training and Tracking | TTD only | mmWave | IEEE JSAC |
| [T119](https://doi.org/10.1109/SPAWC66079.2025.11143514) | 2025 | Yoni Bartal et al. | Ben-Gurion University of the Negev, Israel +4 | Multiuser Localization with Leaky Wave Antennas | Quasi-TTD | THz | IEEE SPAWC |
| [T121](https://ieeexplore.ieee.org/document/11149018/) | 2025 | Qiushi Liang et al. | Shanghai Jiao Tong University, China | CFARNet: Learning-Based High-Resolution Multi-Target Detection for Rainbow Beam Radar | Joint phase-time (JPTA) | mmWave | IEEE ICC |
| [T126](https://ieeexplore.ieee.org/document/11067952/) | 2025 | Yen-Chin Wang & Danijela Cabric | University of California, Los Angeles, USA | Initial Access Design for Millimeter Wave IoT Networks Based on Rainbow Link Protocol | TTD only | mmWave | IEEE IoT-J |
| [T133](https://dl.acm.org/doi/10.1145/3704413.3764470) | 2025 | Ish Kumar Jain et al. | Rensselaer Polytechnic Institute, USA +2 | FlexLink: Decoupling Control and Data Beams for Next-Generation Wideband Networks | Delay-phase precoding | Multi-band / general | ACM MobiHoc |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | Ben-Gurion University of the Negev, Israel +4 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | Quasi-TTD | THz | IEEE TWC |
| [T137](http://arxiv.org/abs/2512.18600) | 2025 | Juha Park et al. | Korea University, Korea +2 | Embracing Beam-Squint Effects for Wideband LEO Satellite Communications: A 3D Rainbow Beamforming Approach | Joint phase-time (JPTA) | Unspecified | arXiv |
| [T139](https://ieeexplore.ieee.org/document/11334174/) | 2026 | Muhammad Qurratulain Khan et al. | Technische Universität Dresden, Germany | Frequency-Dependent Beamforming and Beam Training for XL-MIMO With Practical TTDs | Delay-phase precoding | Unspecified | IEEE WCL |
| [T141](https://doi.org/10.23919/NRSM68586.2026.11551087) | 2026 | Qiufeng Rui et al. | Princeton University, USA +2 | One-Shot Beam Training for Reconfigurable Intelligent Surfaces | Quasi-TTD | sub-6 GHz | USNC-URSI NRSM |
| [T143](https://ieeexplore.ieee.org/document/11389848/) | 2026 | Cong Yu et al. | Beijing Jiaotong University, China +4 | Low-Overhead Sensing-Aided Communication with Frequency-Compensated Rainbow Beams | TTD only | Unspecified | IEEE TCOM |
| [T144](https://ieeexplore.ieee.org/document/11447364/) | 2026 | Yeyue Cai et al. | Shanghai Jiao Tong University, China | Hybrid Near/Far-Field Frequency-Dependent Beamforming via Phase-Time Arrays With Single RF Chain | Joint phase-time (JPTA) | Unspecified | IEEE TWC |
| [T145](https://ieeexplore.ieee.org/document/11422914/) | 2026 | Yeyue Cai et al. | Shanghai Jiao Tong University, China | SPOT: Single-Shot Positioning via Trainable Near-Field Rainbow Beamforming | Joint phase-time (JPTA) | Unspecified | IEEE WCL |
| [T148](https://ieeexplore.ieee.org/document/11555563/) | 2026 | Qiushi Liang et al. | Shanghai Jiao Tong University, China | MARBLE-Net: Learning to Localize in Multipath Environment with Adaptive Rainbow Beams | TTD only | Unspecified | IEEE WCNC |
| [T150](http://arxiv.org/abs/2604.21022) | 2026 | Tyler Ikehara et al. | New York University, USA +3 | The Radon Transform, True Time Delay Beamforming, and Ultra-Wideband Antenna Arrays (Invited Paper) | TTD only | Unspecified | arXiv |
| [T155](http://arxiv.org/abs/2605.06930) | 2026 | Ibrahim Pehlivan & Danijela Cabric | University of California, Los Angeles, USA | Homomorphic Directional Beamforming with Analog True Time Delay Arrays | Joint phase-time (JPTA) | Unspecified | arXiv |
| [T160](https://ieeexplore.ieee.org/document/11441973/) | 2026 | Juha Park et al. | Korea University, Korea +2 | Beyond Beam Sweeping: One-Shot Satellite Acquisition With Doppler-Aware Rainbow Beamforming | Not applicable | Unspecified | IEEE TVT |
| [T161](https://ieeexplore.ieee.org/document/11646580/) | 2026 | Kitae Kang et al. | Sejong University, Korea | Two-Stage High-Resolution AoA Estimation with Rainbow Beams | TTD only | Unspecified | IEEE Access |
| [T166](https://ieeexplore.ieee.org/document/11738913/) | 2026 | Juha Park et al. | Korea University, Korea +4 | Rainbow Beamforming for Wideband LEO Satellite Communications: Principles, Applications, and Technical Challenges | Not applicable | Unspecified | IEEE Commun. Mag. |

* * *

## Precoding, squint mitigation and near field

Joint delay-phase precoding, beam-split suppression, and the range-angle coupling and beam defocusing that appear in wideband near-field scenarios.

| ID | Year | First author | Affiliation | Work | Structure | Band | Venue |
|---|---|---|---|---|---|---|---|
| [T006](https://ieeexplore.ieee.org/document/8443598/) | 2018 | Bolei Wang et al. | Tsinghua University, China +5 | Spatial-Wideband Effect in Massive MIMO with Application in mmWave Systems | Not applicable | mmWave | IEEE Commun. Mag. |
| [T011](https://ieeexplore.ieee.org/document/9014304/?arnumber=9014304) | 2019 | Jingbo Tan & Linglong Dai | Tsinghua University, China +2 | Delay-Phase Precoding for THz Massive MIMO with Beam Split | Delay-phase precoding | THz | IEEE GLOBECOM |
| [T018](https://ieeexplore.ieee.org/document/9003298/) | 2020 | Bangzhao Zhai et al. | Shanghai Jiao Tong University, China | THzPrism : Frequency-Based Beam Spreading for Terahertz Communication Systems | TTD only | THz | IEEE WCL |
| [T036](http://arxiv.org/abs/2112.04188) | 2021 | Sang-Hyun Park et al. | Yonsei University, Korea +3 | Beam Squint in Ultra-wideband mmWave Systems: RF Lens Array vs. Phase-Shifter-Based Array | Phase-only (reference) | mmWave | arXiv |
| [T039](https://ieeexplore.ieee.org/document/9839132/) | 2022 | Dang Qua Nguyen & Taejoon Kim | University of Kansas, USA | Joint Delay and Phase Precoding Under True-Time Delay Constraints for THz Massive MIMO | Joint phase-time (JPTA) | THz | IEEE ICC |
| [T040](https://doi.org/10.1109/ACCESS.2022.3190418) | 2022 | Vishnu V. Ratnam et al. | University of Southern California, USA | Joint Phase-Time Arrays: A Paradigm for Frequency-Dependent Analog Beamforming in 6G | Joint phase-time (JPTA) | Multi-band / general | IEEE Access |
| [T042](https://doi.org/10.1109/ACCESS.2022.3200334) | 2022 | Ahmad Alammouri et al. | North Carolina State University, USA +3 | Extending Uplink Coverage of mmWave and Terahertz Systems Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Multi-band / general | IEEE Access |
| [T043](http://arxiv.org/abs/2102.05211) | 2022 | Linglong Dai et al. | Tsinghua University, China +5 | Delay-Phase Precoding for Wideband THz Massive MIMO | Delay-phase precoding | THz | IEEE TWC |
| [T052](https://doi.org/10.1109/TBC.2022.3205214) | 2023 | Yezeng Wu et al. | Huazhong University of Science and Technology, China +3 | 3-D Hybrid Beamforming for Terahertz Broadband Communication System With Beam Squint | TTD only | THz | IEEE TBC |
| [T053](https://doi.org/10.1109/LWC.2022.3233566) | 2023 | Yu Zhang & Ahmed Alkhateeb | Arizona State University, USA | Deep Learning of Near Field Beam Focusing in Terahertz Wideband Massive MIMO Systems | TTD only | THz | IEEE WCL |
| [T054](https://ieeexplore.ieee.org/document/10058989/?arnumber=10058989) | 2023 | Feifei Gao et al. | Tsinghua University, China +3 | Integrated Sensing and Communications With Joint Beam-Squint and Beam-Split for mmWave/THz Massive MIMO | TTD only | Multi-band / general | IEEE TCOM |
| [T057](https://ieeexplore.ieee.org/document/9957130/) | 2023 | Mingyao Cui et al. | Tsinghua University, China +2 | Near-Field Rainbow: Wideband Beam Training for XL-MIMO | Not applicable | Unspecified | IEEE TWC |
| [T059](https://ieeexplore.ieee.org/document/10025717/) | 2023 | Naga Sasikanth Mannem et al. | Georgia Institute of Technology, USA | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | Joint phase-time (JPTA) | Multi-band / general | IEEE JSSC |
| [T063](https://ieeexplore.ieee.org/document/10369780/) | 2023 | Shilong Jia et al. | University of Electronic Science and Technology of China, China +2 | Optical True Time Delay Compensation Network-Based Beam Tracking for THz Massive MIMO Systems | Quasi-TTD | THz | ACP/POEM |
| [T064](https://ieeexplore.ieee.org/document/10437313/?arnumber=10437313) | 2023 | Zidong Wu & Linglong Dai | Tsinghua University, China +2 | Delay-Phase Precoding to Alleviate Beam Defocus Effect for Circular Arrays | Delay-phase precoding | Multi-band / general | IEEE GLOBECOM |
| [T074](https://ieeexplore.ieee.org/document/10271123/?arnumber=10271123) | 2024 | Hongliang Luo et al. | Tsinghua University, China +4 | Beam Squint Assisted User Localization in Near-Field Integrated Sensing and Communications Systems | TTD only | Unspecified | IEEE TWC |
| [T076](https://ieeexplore.ieee.org/document/10399817/?arnumber=10399817) | 2024 | Zidong Wu & Linglong Dai | Tsinghua University, China +2 | The Manifestation of Spatial Wideband Effect in Circular Array: From Beam Split to Beam Defocus | Delay-phase precoding | Multi-band / general | IEEE TCOM |
| [T079](https://ieeexplore.ieee.org/document/10458958/?arnumber=10458958) | 2024 | Zhaolin Wang et al. | Queen Mary University of London, UK +3 | TTD Configurations for Near-Field Beamforming: Parallel, Serial, or Hybrid? | TTD only | Unspecified | IEEE TCOM |
| [T081](https://ieeexplore.ieee.org/document/10354007/) | 2024 | Akram Najjar et al. | University of Duisburg-Essen, Germany | Hybrid Delay-Phase Precoding in Wideband UM-MIMO Systems Under True Time Delay and Phase Shifter Hardware Limitations | Delay-phase precoding | THz | IEEE TWC |
| [T083](https://ieeexplore.ieee.org/document/10623889/?arnumber=10623889) | 2024 | Jinyang Li et al. | Xidian University, China +2 | User Sensing in RIS-aided Wideband mmWave System with Beam-Squint and Beam-Split | TTD only | mmWave | IEEE TCOM |
| [T084](https://ieeexplore.ieee.org/document/10433130/?arnumber=10433130) | 2024 | Hongliang Luo et al. | Tsinghua University, China +4 | YOLO: An Efficient Terahertz Band Integrated Sensing and Communications Scheme With Beam Squint | TTD only | THz | IEEE TWC |
| [T085](https://ieeexplore.ieee.org/document/10757955/?arnumber=10757955) | 2024 | Ozlem Yildiz et al. | New York University, USA | 3D Beamforming Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Multi-band / general | IEEE VTC |
| [T086](https://ieeexplore.ieee.org/document/10942922/) | 2024 | Jianhua Mo et al. | Samsung Research America, USA | Beamforming with Joint Phase and Time Array: System Design, Prototyping and Performance | Joint phase-time (JPTA) | mmWave | Asilomar |
| [T087](https://ieeexplore.ieee.org/document/10658995/) | 2024 | Junhan Xie et al. | University of Electronic Science and Technology of China, China | Cross Near- and Far-Field Beamforming for Wideband Multi-User Terahertz Communications | Not applicable | THz | IEEE CL |
| [T088](https://ieeexplore.ieee.org/document/10534040/?arnumber=10534040&tag=1) | 2024 | Dang Qua Nguyen & Taejoon Kim | University of Kansas, USA | Joint Delay-Phase Precoding Under True-Time Delay Constraints in Wideband Sub-THz Hybrid Massive MIMO Systems | Delay-phase precoding | Multi-band / general | IEEE TCOM |
| [T089](https://ieeexplore.ieee.org/document/10942936/) | 2024 | Ibrahim Pehlivan et al. | University of California, Los Angeles, USA +2 | Near-Field Beam Training with Analog Extremely Large True-Time-Delay Arrays: (Invited Paper) | TTD only | mmWave | Asilomar |
| [T090](https://ieeexplore.ieee.org/document/10541333/?arnumber=10541333) | 2024 | Mingyao Cui & Linglong Dai | Tsinghua University, China | Near-Field Wideband Beamforming for Extremely Large Antenna Arrays | Delay-phase precoding | THz | IEEE TWC |
| [T091](https://ieeexplore.ieee.org/document/10869754/?arnumber=10869754) | 2024 | Ming Ren & Weixia Zou | Beijing University of Posts and Telecommunications, China | 3-D Hybrid Beamforming Based on Time Delay Compensation Network | TTD only | Multi-band / general | IEEE AUTEEE |
| [T092](https://ieeexplore.ieee.org/document/10791408/?arnumber=10791408) | 2024 | Hao Lei et al. | Beijing Jiaotong University, China +4 | Deep Learning Based Near-Field User Localization with Beam Squint in Wideband XL-MIMO Systems | TTD only | Unspecified | IEEE TWC |
| [T093](https://ieeexplore.ieee.org/document/10723247) | 2024 | Yunhui Guo et al. | Xidian University, China +3 | Wideband Beamforming for Near-Field Communications With Circular Arrays | TTD only | Unspecified | IEEE TWC |
| [T094](https://dl.acm.org/doi/10.1145/3636534.3698869) | 2024 | Ish Kumar Jain et al. | University of California San Diego, USA +2 | FlexLink Demo: Flexible Frequency-Dependent Multi-Beamforming with Delay-Phased Array | Delay-phase precoding | Unspecified | ACM MobiCom |
| [T095](https://ieeexplore.ieee.org/document/10751783/) | 2025 | Hsienchih Ting et al. | Queen Mary University of London, UK | Adaptive TTD Configurations for Near-Field Communications: An Unsupervised Transformer Approach | TTD only | Unspecified | IEEE TWC |
| [T096](https://ieeexplore.ieee.org/document/10587118/?arnumber=10587118&tag=1) | 2025 | Zhaolin Wang et al. | Queen Mary University of London, UK +3 | Beamfocusing Optimization for Near-Field Wideband Multi-User Communications | TTD only | Unspecified | IEEE TCOM |
| [T097](https://ieeexplore.ieee.org/document/10993167/) | 2025 | Kyohei Ueda & Koichi Adachi | University of Electro-Communications, Japan | Direction of Arrival Estimation Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Unspecified | IEEE ICOIN |
| [T098](https://ieeexplore.ieee.org/document/10858156/?arnumber=10858156) | 2025 | Qimei Chen et al. | Wuhan University, China +2 | Exploiting Beam Split Effect on Wideband Beam Alignment: A Deep Unfolding based Posterior Matching Approach | TTD only | Multi-band / general | IEEE JSAC |
| [T100](https://ieeexplore.ieee.org/document/10934783/?arnumber=10934783&tag=1) | 2025 | Xiangrong Wang et al. | Beihang University, China +4 | Wideband Near-Field Integrated Sensing and Communications: A hybrid precoding perspective | Not applicable | Unspecified | IEEE SPM |
| [T101](https://jeit.ac.cn/en/article/doi/10.11999/JEIT240789) | 2025 | H. a. O. Wanming et al. | Zhengzhou University, China +3 | Fast Sensing Method Based on Beam Squint and Beam Split of Terahertz Reflective Intelligent Surfaces | TTD only | THz | 电子与信息学报 |
| [T102](https://ieeexplore.ieee.org/document/10786241/) | 2025 | Tianyue Zheng et al. | Tsinghua University, China +2 | Near-Field Wideband Beam Training Based on Distance-Dependent Beam Split | TTD only | Unspecified | IEEE TWC |
| [T105](https://ieeexplore.ieee.org/document/10961432/) | 2025 | T Siva Kumar et al. | M. Kumarasamy College of Engineering, India | Delay-Phase Optimization for Hybrid Precoding in WideBand Massive MIMO System* | Delay-phase precoding | THz | IEEE ICVADV |
| [T107](https://ieeexplore.ieee.org/document/10978711/) | 2025 | Yeyue Cai et al. | Shanghai Jiao Tong University, China | Frequency-Dependent Beamforming for Hybrid Near-Far Field Communications Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Unspecified | IEEE WCNC |
| [T110](https://ieeexplore.ieee.org/document/10858304/) | 2025 | Torge Mewes et al. | Technische Universität Dresden, Germany | Beam Squint Reduction by Combining Phased Subarrays With True Time Delays in Baseband | TTD only | Unspecified | IEEE WCL |
| [T114](http://arxiv.org/abs/2504.18855) | 2025 | Yuhang Chen et al. | Shanghai Jiao Tong University, China | Cross Far- and Near-Field Beam Management Technologies in Millimeter-Wave and Terahertz MIMO Systems | Not applicable | Multi-band / general | arXiv |
| [T117](https://arxiv.org/abs/2506.19381) | 2025 | Mehdi Monemi et al. | University of Oulu, Finland +3 | Beam Squint Mitigation in Wideband Hybrid Beamformers: Full-TTD, Sparse-TTD, or Non-TTD? | TTD only | Multi-band / general | — |
| [T118](https://ieeexplore.ieee.org/document/11143537/) | 2025 | Roman Klus et al. | Tampere University, Finland +2 | Deep Learning Based Near-Field Positioning in True-Time-Delay Array Systems | TTD only | mmWave | IEEE SPAWC |
| [T122](https://onlinelibrary.wiley.com/doi/abs/10.1002/ett.70234) | 2025 | Liyuan Zhang et al. | Guangxi Power Grid Co., Ltd, China | Near-Field Beamforming for Terahertz Communications With NLG and Massive MIMO | Phase-only (reference) | Multi-band / general | ETT |
| [T124](https://ieeexplore.ieee.org/document/11146688/) | 2025 | Zhide Zhang et al. | Harbin Institute of Technology, China +3 | Cramér-Rao Bound Optimization for Near-Field Wideband ISAC: Delay-Phase Precoding for Beam Squint Mitigation | Delay-phase precoding | Unspecified | IEEE WCL |
| [T125](https://ieeexplore.ieee.org/document/10970425/) | 2025 | Jieni Zhang et al. | Southeast University, China +6 | Delay Alignment Modulation With Hybrid Analog/Digital Beamforming for Millimeter Wave and Terahertz Communications | Not applicable | Multi-band / general | IEEE TWC |
| [T129](http://arxiv.org/abs/2509.14850) | 2025 | Aibiao Zhang et al. | Harbin Institute of Technology, China | Beam Squint Assisted Joint Angle-Distance Localization for Near-Field Communications | TTD only | Multi-band / general | arXiv |
| [T132](https://ieeexplore.ieee.org/document/10970022/) | 2025 | Mingming Duan et al. | Xidian University, China +3 | Channel Estimation and Hybrid Precoding for Massive MIMO-OTFS System With Doubly Squint | Not applicable | mmWave | IEEE TCOM |
| [T134](https://ieeexplore.ieee.org/document/11193673/) | 2025 | Young-Han Nam et al. | Samsung Research America, USA | Joint Phase Time Array: Opportunities, Challenges, and System Design Considerations | Joint phase-time (JPTA) | mmWave | IEEE Commun. Mag. |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | Ben-Gurion University of the Negev, Israel +4 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | Quasi-TTD | THz | IEEE TWC |
| [T137](http://arxiv.org/abs/2512.18600) | 2025 | Juha Park et al. | Korea University, Korea +2 | Embracing Beam-Squint Effects for Wideband LEO Satellite Communications: A 3D Rainbow Beamforming Approach | Joint phase-time (JPTA) | Unspecified | arXiv |
| [T138](https://doi.org/10.1007/s11277-025-11891-4) | 2025 | J. Kavitha et al. | SRM Institute of Science and Technology, India +2 | Delay-Phase Joint Optimization for Wideband Hybrid Precoding Massive MIMO Systems with Angular Spread | Delay-phase precoding | THz | Wireless Pers. Commun. |
| [T139](https://ieeexplore.ieee.org/document/11334174/) | 2026 | Muhammad Qurratulain Khan et al. | Technische Universität Dresden, Germany | Frequency-Dependent Beamforming and Beam Training for XL-MIMO With Practical TTDs | Delay-phase precoding | Unspecified | IEEE WCL |
| [T140](https://ieeexplore.ieee.org/document/11339963/) | 2026 | Damir Salakhov et al. | Innopolis University, Russia +3 | TTD-Based Hybrid Beamforming for Multi-User Near-Field Communications: A Riemannian Optimization Approach | TTD only | Unspecified | IEEE OJ-COMS |
| [T144](https://ieeexplore.ieee.org/document/11447364/) | 2026 | Yeyue Cai et al. | Shanghai Jiao Tong University, China | Hybrid Near/Far-Field Frequency-Dependent Beamforming via Phase-Time Arrays With Single RF Chain | Joint phase-time (JPTA) | Unspecified | IEEE TWC |
| [T149](https://www.nature.com/articles/s44459-026-00026-1) | 2026 | Bitan Banerjee et al. | Technische Universität Dresden, Germany +2 | Volumetric beam focusing: a new paradigm in extreme MIMO | Not applicable | Unspecified | npj Wireless Technol. |
| [T151](https://ieeexplore.ieee.org/document/11534304/) | 2026 | Fadi F.M. Qaid et al. | King Fahd University of Petroleum and Minerals, Saudi Arabia +2 | A Hardware-Efficient Hybrid Beamforming Architecture for Near-Field Beam Training in 6G Wideband XL-MIMO Systems | Delay-phase precoding | Multi-band / general | IEEE OJ-COMS |
| [T152](https://link.springer.com/10.1007/s11432-025-4884-2) | 2026 | Shan Jiang et al. | Purple Mountain Laboratories, China +2 | Design of a wideband phased array using true-time-delay and phase-shifter (TTD-PS) hybrid beamforming for beam squint mitigation | Joint phase-time (JPTA) | cm-wave (C/X/Ku) | Sci. China Inf. Sci. |
| [T153](https://ieeexplore.ieee.org/document/11531197/) | 2026 | Muhammad Qurratulain Khan et al. | Technische Universität Dresden, Germany | Mitigating Beam Squint in Wideband Transmission: A Hardware-Aware TTD Precoding for XL Arrays | Delay-phase precoding | Unspecified | IEEE TWC |
| [T156](https://doi.org/10.1109/INFOCOM59046.2026.11571374) | 2026 | Qiufeng Rui et al. | Princeton University, USA | WiFocus: Bandwidth-Aware Beam Focusing in Wideband Sub-Terahertz Wireless Networks | Phase-only (reference) | sub-THz | IEEE INFOCOM |
| [T159](https://ieeexplore.ieee.org/document/11577735/) | 2026 | Dong Ruan et al. | Beijing University of Posts and Telecommunications, China +2 | Deep Learning-Based TTD Hybrid Beamforming for Wideband Near-Field UCA Systems | TTD only | Unspecified | IEEE WCL |
| [T165](https://ieeexplore.ieee.org/document/11721147/) | 2026 | Do Ngoc Tuan et al. | Phenikaa University, Vietnam | Pose-Aware CVaR-Certified Delay-Phase Precoding for Near-Field Wideband THz Links | Delay-phase precoding | THz | IEEE CL |
| [T173](https://doi.org/10.1109/LMWT.2026.3697975) | 2026 | Kyung Pil Jung & J. Kim | Korea Advanced Institute of Science and Technology, Korea +3 | Joint Phase Shift and True Time Delay-Based 57–71 GHz Transmit Beamformer With a ±25° Squint-Free Beam Scanning Range | Joint phase-time (JPTA) | mmWave | IEEE MWTL |

* * *

## Sensing, localization and system theory

Sensing and ISAC work that exploits beam squint as a source of position information, together with system-level studies of capacity, bounds, waveforms and protocols.

| ID | Year | First author | Affiliation | Work | Structure | Band | Venue |
|---|---|---|---|---|---|---|---|
| [T001](http://ieeexplore.ieee.org/document/7394105/) | 2016 | Ruth Rotman et al. | Tel Aviv University, Israel | True Time Delay in Phased Arrays | Quasi-TTD | Unspecified | Proc. IEEE |
| [T023](https://doi.org/10.1109/TWC.2020.3036945) | 2021 | Y. Chen et al. | Huazhong University of Science and Technology, China +3 | Hybrid precoding for wideband millimeter wave MIMO systems in the presence of beam squint | Not applicable | mmWave | IEEE TWC |
| [T028](https://ieeexplore.ieee.org/document/9500385/) (bg) | 2021 | Yunchou Xing & Theodore S. Rappaport | New York University, USA | Propagation Measurements and Path Loss Models for sub-THz in Urban Microcells | Not applicable | sub-THz | IEEE ICC |
| [T029](https://ieeexplore.ieee.org/document/9399121/) (bg) | 2021 | Bangzhao Zhai et al. | Shanghai Jiao Tong University, China | SS-OFDMA: Spatial-Spread Orthogonal Frequency Division Multiple Access for Terahertz Networks | Phase-only (reference) | THz | IEEE JSAC |
| [T032](https://ieeexplore.ieee.org/document/9604997/) | 2021 | Veljko Boljanovic & Danijela Cabric | University of California, Los Angeles, USA | Compressive Estimation of Wideband mmW Channel using Analog True-Time-Delay Array | TTD only | Unspecified | 2021 IEEE Workshop on Sign… |
| [T033](https://ieeexplore.ieee.org/document/9665432/) (bg) | 2021 | Zhi Chen et al. | University of Electronic Science and Technology of China, China +4 | Terahertz Wireless Communications for 2030 and Beyond: A Cutting-Edge Frontier | Not applicable | Multi-band / general | IEEE Commun. Mag. |
| [T034](https://ieeexplore.ieee.org/document/9558848/) (bg) | 2021 | Yunchou Xing & Theodore S. Rappaport | New York University, USA | Millimeter Wave and Terahertz Urban Microcell Propagation Measurements and Models | Not applicable | sub-THz | IEEE CL |
| [T035](https://ieeexplore.ieee.org/document/9568636/?arnumber=9568636) | 2021 | Hooman Saeidi et al. | Princeton University, USA +2 | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | Quasi-TTD | THz | IEEE JSSC |
| [T037](https://ieeexplore.ieee.org/document/9618776/) (bg) | 2022 | Ho-Jin Song & Namyoon Lee | Pohang University of Science and Technology, Korea | Terahertz Communications: Challenges in the Next Decade | Quasi-TTD | THz | IEEE TTHz |
| [T054](https://ieeexplore.ieee.org/document/10058989/?arnumber=10058989) | 2023 | Feifei Gao et al. | Tsinghua University, China +3 | Integrated Sensing and Communications With Joint Beam-Squint and Beam-Split for mmWave/THz Massive MIMO | TTD only | Multi-band / general | IEEE TCOM |
| [T056](https://doi.org/10.1109/ICASSP49357.2023.10094643) | 2023 | Veljko Boljanovic & Danijela Cabric | University of California, Los Angeles, USA | Joint Millimeter-Wave AoD and AoA Estimation Using one OFDM Symbol and Frequency-Dependent Beams | TTD only | mmWave | IEEE ICASSP |
| [T059](https://ieeexplore.ieee.org/document/10025717/) | 2023 | Naga Sasikanth Mannem et al. | Georgia Institute of Technology, USA | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | Joint phase-time (JPTA) | Multi-band / general | IEEE JSSC |
| [T062](https://doi.org/10.1109/TNET.2023.3321641) | 2023 | Chia-Yi Yeh et al. | Brown University, USA +5 | Security and Angle-Frequency Coupling in Terahertz WLANs | Quasi-TTD | THz | IEEE/ACM ToN |
| [T069](https://ieeexplore.ieee.org/document/10646302/) | 2024 | Carl Collmann et al. | Technische Universität Dresden, Germany | Angle-of-Departure Estimation Algorithms for True-Time-Delay Antenna Arrays with Software-Defined Radio | TTD only | Unspecified | IEEE JC&S |
| [T073](https://ieeexplore.ieee.org/document/10571276/?arnumber=10571276) | 2024 | Gui Zhou et al. | Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany +3 | Rainbow Beams for Wideband mmWave Radar: Beam Training | TTD only | mmWave | IEEE WCNC |
| [T074](https://ieeexplore.ieee.org/document/10271123/?arnumber=10271123) | 2024 | Hongliang Luo et al. | Tsinghua University, China +4 | Beam Squint Assisted User Localization in Near-Field Integrated Sensing and Communications Systems | TTD only | Unspecified | IEEE TWC |
| [T075](https://ieeexplore.ieee.org/document/10592328/?arnumber=10592328) | 2024 | Fan Zhang et al. | Tsinghua University, China +4 | Multicarrier Waveform Design for mmWave/THz Integrated Sensing and Communication | Not applicable | Multi-band / general | IEEE IWCMC |
| [T077](https://ieeexplore.ieee.org/document/10600032/?arnumber=10600032) | 2024 | Qiuyan Xu et al. | Washington State University, USA +2 | A 10ns Delay Range 1.5GHz BW True-Time-Delay Array-Based Passive-Active Signal Combiner with Negative-Cap Stabilized RAMP for Fast Precise Localization | TTD only | sub-6 GHz | IEEE RFIC |
| [T082](https://ieeexplore.ieee.org/document/10666249) | 2024 | Yang Miao et al. | University of Twente, Netherlands +2 | Investigating the Bistatic Sensing Capability of a Broadcasting 5G-NR BS and a True-Time-Delay Array UE | TTD only | Unspecified | IEEE COMCAS |
| [T083](https://ieeexplore.ieee.org/document/10623889/?arnumber=10623889) | 2024 | Jinyang Li et al. | Xidian University, China +2 | User Sensing in RIS-aided Wideband mmWave System with Beam-Squint and Beam-Split | TTD only | mmWave | IEEE TCOM |
| [T084](https://ieeexplore.ieee.org/document/10433130/?arnumber=10433130) | 2024 | Hongliang Luo et al. | Tsinghua University, China +4 | YOLO: An Efficient Terahertz Band Integrated Sensing and Communications Scheme With Beam Squint | TTD only | THz | IEEE TWC |
| [T092](https://ieeexplore.ieee.org/document/10791408/?arnumber=10791408) | 2024 | Hao Lei et al. | Beijing Jiaotong University, China +4 | Deep Learning Based Near-Field User Localization with Beam Squint in Wideband XL-MIMO Systems | TTD only | Unspecified | IEEE TWC |
| [T097](https://ieeexplore.ieee.org/document/10993167/) | 2025 | Kyohei Ueda & Koichi Adachi | University of Electro-Communications, Japan | Direction of Arrival Estimation Through Joint Phase-Time Arrays | Joint phase-time (JPTA) | Unspecified | IEEE ICOIN |
| [T100](https://ieeexplore.ieee.org/document/10934783/?arnumber=10934783&tag=1) | 2025 | Xiangrong Wang et al. | Beihang University, China +4 | Wideband Near-Field Integrated Sensing and Communications: A hybrid precoding perspective | Not applicable | Unspecified | IEEE SPM |
| [T101](https://jeit.ac.cn/en/article/doi/10.11999/JEIT240789) | 2025 | H. a. O. Wanming et al. | Zhengzhou University, China +3 | Fast Sensing Method Based on Beam Squint and Beam Split of Terahertz Reflective Intelligent Surfaces | TTD only | THz | 电子与信息学报 |
| [T103](https://ieeexplore.ieee.org/document/10931777/?arnumber=10931777&tag=1) | 2025 | Qiuyan Xu et al. | Washington State University, USA +3 | A TTD-Based Fast Precise Localization Enabled by Passive–Active Signal Combiner With Negative-Capacitance Stabilized RAMP | TTD only | sub-6 GHz | IEEE JSSC |
| [T104](https://doi.org/10.1109/WCNC61545.2025.10978809) | 2025 | Mr Chenhao Luo & Dr Aimin Tang | Shanghai Jiao Tong University, China | An Efficient Joint Angle and Range Estimation Scheme for THz ISAC Systems With Single RF Chain | Phase-only (reference) | THz | IEEE WCNC |
| [T108](https://ieeexplore.ieee.org/document/10811819/) | 2025 | Wenhao Wang et al. | East China Normal University, China +4 | Optimal Resource Allocation Design for Wideband Integrated Sensing and Communication Systems | TTD only | Unspecified | IEEE TWC |
| [T111](https://ieeexplore.ieee.org/document/10983769/) | 2025 | Aditya Wadaska et al. | University of California, Los Angeles, USA +2 | Demonstration of Fast OTA Chirp-Based Beam Training Using Analog TTD Array with Millimeter Wave Testbed for Applications in Radar Systems | TTD only | mmWave | IEEE CICC |
| [T112](https://ieeexplore.ieee.org/document/10845820/) | 2025 | Gui Zhou et al. | Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany +3 | Radar Rainbow Beams for Wideband mmWave Communication: Beam Training and Tracking | TTD only | mmWave | IEEE JSAC |
| [T118](https://ieeexplore.ieee.org/document/11143537/) | 2025 | Roman Klus et al. | Tampere University, Finland +2 | Deep Learning Based Near-Field Positioning in True-Time-Delay Array Systems | TTD only | mmWave | IEEE SPAWC |
| [T119](https://doi.org/10.1109/SPAWC66079.2025.11143514) | 2025 | Yoni Bartal et al. | Ben-Gurion University of the Negev, Israel +4 | Multiuser Localization with Leaky Wave Antennas | Quasi-TTD | THz | IEEE SPAWC |
| [T120](https://ieeexplore.ieee.org/document/11167932/) (bg) | 2025 | Qiaoyu Chen et al. | Nanjing Normal University, China +2 | Calibration for Multibeam Time-Modulated Array Antenna with Low Sidelobe Levels | Not applicable | Unspecified | IEEE iWEM |
| [T121](https://ieeexplore.ieee.org/document/11149018/) | 2025 | Qiushi Liang et al. | Shanghai Jiao Tong University, China | CFARNet: Learning-Based High-Resolution Multi-Target Detection for Rainbow Beam Radar | Joint phase-time (JPTA) | mmWave | IEEE ICC |
| [T123](https://www.nature.com/articles/s41467-025-62854-z) | 2025 | Mian Wang et al. | Tsinghua University, China +2 | Frequency-comb-steered ultrawideband quasi-true-time-delay beamformer for integrated sensing and communication | Quasi-TTD | sub-6 GHz | Nat. Commun. |
| [T124](https://ieeexplore.ieee.org/document/11146688/) | 2025 | Zhide Zhang et al. | Harbin Institute of Technology, China +3 | Cramér-Rao Bound Optimization for Near-Field Wideband ISAC: Delay-Phase Precoding for Beam Squint Mitigation | Delay-phase precoding | Unspecified | IEEE WCL |
| [T129](http://arxiv.org/abs/2509.14850) | 2025 | Aibiao Zhang et al. | Harbin Institute of Technology, China | Beam Squint Assisted Joint Angle-Distance Localization for Near-Field Communications | TTD only | Multi-band / general | arXiv |
| [T131](https://ieeexplore.ieee.org/document/11215604/) (bg) | 2025 | Tong Wu et al. | Shanghai Jiao Tong University, China | A Single-Channel FMCW Radar Based on 1-bit Time-modulated Array | Not applicable | Unspecified | IEEE TAP |
| [T135](https://doi.org/10.1109/TWC.2025.3627643) | 2025 | Natalie Lang et al. | Ben-Gurion University of the Negev, Israel +4 | Wideband THz Multi-User Downlink Communications With Leaky Wave Antennas | Quasi-TTD | THz | IEEE TWC |
| [T142](http://arxiv.org/abs/2601.03735) | 2026 | Carl Collmann et al. | Technische Universität Dresden, Germany | Cramer-Rao Bound for Angle of Arrival Estimates in True-Time-Delay Systems | TTD only | Unspecified | arXiv |
| [T154](https://ieeexplore.ieee.org/document/11464689/) | 2026 | Lei Wang et al. | Aalto University, Finland | Near-Field Wideband Beamforming for ISAC via Algorithm Unrolling | Not applicable | Unspecified | IEEE ICASSP |
| [T158](https://ieeexplore.ieee.org/document/11548540/) | 2026 | Masahiro Takigawa et al. | KDDI Research, Japan | A preliminary evaluation on uplink coverage extension in millimeter wave communication using repeater with TTD array | Joint phase-time (JPTA) | mmWave | IEICE Communications Express |
| [T162](https://www.nature.com/articles/s44459-026-00058-7) | 2026 | Vahid Yazdnian & Yasaman Ghasempour | Princeton University, USA | Wireless wavefront shaping for non-coherent few-shot near-field localization | Not applicable | Unspecified | npj Wireless Technol. |
| [T164](https://ieeexplore.ieee.org/document/11778039/) | 2026 | Ibrahim Pehlivan & Danijela Cabric | University of California, Los Angeles, USA | Homomorphic Directional Beamforming for Analog True-Time-Delay Arrays with Parameter Learning | TTD only | Unspecified | 2026 29th International Wo… |
| [T167](https://arxiv.org/abs/2605.04919) | 2026 | Ming Gao et al. | Shanghai Jiao Tong University, China | Phase-Time Array Enabled Multistatic Sensing with Multi-Level Fusion for UAV Localization | Joint phase-time (JPTA) | Unspecified | arXiv |
| [T168](https://ieeexplore.ieee.org/document/11797724/) (bg) | 2026 | Sangmok Shin et al. | Seoul National University, Korea +3 | Subarray-Based Fast Beam Management for Wideband MIMO Systems | Not applicable | mmWave | IEEE TSP |
| [T169](https://ieeexplore.ieee.org/document/11775606/) | 2026 | Mingjun Lu et al. | Asian Institute of Technology, Thailand +3 | TTD-assisted Hybrid Beamfocusing for Near-Field Wideband Integrated Sensing and Communication | TTD only | Unspecified | IEEE IoT-J |

* * *

## Field definitions

| Field | Definition |
|---|---|
| ID | `Txxx` IDs are assigned in ascending order of publication time, month by month and day by day within a year. Entries known only by year are placed at the end of that year. The tables are ordered by publication date. |
| Publication date | Journal papers use the publication date, conference papers the conference date, preprints the first public release. When both a preprint and a formal version exist, only the formal version is kept. |
| Phase-time structure | Assigned from title and abstract; a **normalized label**, not the authors' own wording. Exactly one primary label per entry. |
| Layer | Multi-valued. Device work often also involves array and system layers, so layer totals exceed the entry count. |
| Delay range | The programmable delay span declared in the source. † marks values given in the title or abstract that were not checked against the body text; values without † come from the body text. |
| Band | Numeric frequencies from the source are preferred and bucketed by range; purely qualitative wording ("mmWave", "THz") is normalized by keyword; spanning two buckets is recorded as "Multi-band"; no frequency and no classifiable wording is recorded as "Unspecified". |
| Process / area / power / bits | Filled only when the source states them. **No value is imputed**; a dash means not disclosed. |
| Document type | Normalized from publisher metadata to `journal` / `conference` / `preprint`; only the formal version of a work is kept. |
| Decade / country | Decades group publication years into 2010s / 2020s; country/region follows the first affiliation's `cc_en` / `cc_zh`, using "Taiwan, China" as the compliant English form. |
| Metric definitions | Delay-bandwidth product DBP = τ_max × B; delay resolution in bits = log2(τ_max/Δτ); area efficiency in ns/mm²; TTD density = N_TTD/N_ant. |

* * *

## Abbreviations

The table below shares `data/abbr.json` with the site's Abbreviations section (38 entries).

| Abbreviation / term | Full form & Chinese gloss |
|---|---|
| TTD | True time delay |
| TTD line | Delay line that realizes frequency-independent steering |
| PTA | Phase-time array |
| JPTA | Joint phase-time array |
| DPP | Delay-phase precoder |
| Phase-only | Phase-only array (wideband baseline) |
| Quasi-TTD | Approximate or subset-based true time delay |
| Beam squint | Frequency-dependent beam pointing deviation |
| Rainbow beam | Frequency-split beam steering over a wideband |
| Frequency-division beamforming | Beamforming with frequency-dependent directions |
| Near-field | Near-field region requiring angle and range modeling |
| Far-field | Far-field region with plane-wave approximation |
| Fresnel region | Radiative near-field region |
| Rayleigh distance | Far-field boundary 2D²/λ |
| ULA | Uniform linear array |
| UPA | Uniform planar array |
| AoA / AoD | Angle of arrival / angle of departure |
| mmWave | Millimeter wave (about 30–300 GHz) |
| THz | Terahertz (about 0.1–10 THz) |
| Sub-THz | Sub-terahertz (about 100–300 GHz) |
| RIS | Reconfigurable intelligent surface |
| IRS | Intelligent reflecting surface |
| Hybrid beamforming | Hybrid analog-digital beamforming |
| Fully digital | Fully digital array with per-element RF chains |
| Phase shifter | Phase shifter without true delay compensation |
| Switched delay line | Switched line providing discrete true delays |
| Switched capacitor | Switched-capacitor delay circuit |
| Slow-wave TL | Slow-wave transmission line delay |
| Leaky-wave | Leaky-wave structure with frequency-dependent radiation |
| Photonic TTD | Photonic true time delay using optical delay lines |
| OTTD | Optical true time delay |
| Metasurface | Metasurface controlling amplitude, phase and group delay |
| Group delay | Negative frequency derivative of phase |
| Delay spread | Multipath delay dispersion |
| ISAC | Integrated sensing and communication |
| WPT | Wireless power transfer |
| LoS / NLoS | Line-of-sight / non-line-of-sight propagation |
| Zotero key | Zotero item key for tracing source metadata |

* * *

## Full bibliography

| ID | Year | Title | First author | Venue | DOI | Scope |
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

## Scope and method

- **Scope**: devices, circuits, array architectures, signal processing and systems for phase-time array beamforming — delay elements and ICs, photonic and leaky-wave devices, hybrid beamforming architectures, beam-squint and beam-split mitigation, beam training and codebooks, delay-phase precoding, near-field wideband focusing, rainbow beams and frequency-direction mapping, sensing, localization and ISAC.
- **Data source**: entry metadata come from the maintainer's Zotero library (collection TTD), fetched by `tools/fetch_zotero.py`, normalized by `tools/build_data.py` and rendered by `tools/build_site.py`. Entries in `data/manual_additions.yml` are also normalized through the same cleaning, deduplication and numbering pipeline.
- **Deduplication**: where a work appears as preprint and formal paper, or as conference and journal version, only the formal one is kept, with priority journal > conference > preprint. **9** duplicate groups were merged; details in `data/merges.csv`.
- **Verification level**: bibliographic fields are machine-checked for every entry. Metrics marked † come from the title or abstract and were not checked line by line; metrics without † come from the body text (`verified: full` in `data/pta.json`). Any remaining blank means the source does not disclose it or it has not been reviewed yet — `data/review.csv` lists the fields still to fill.
- **Excluded**: 2 non-literature items (attachments, web snapshots) are not indexed.
- **Units**: delay in ps or ns, frequency in GHz, area in mm², power in mW.
- **Bilingual**: this file is the English version; the Chinese version is [README.md](README.md). The online site has a ZH/EN toggle at the top right and follows the browser language by default.
- **Search and sort**: the site supports space-separated multi-term queries and 11 facets (including decade, document type, country/region, affiliation and prolific authors); facets are AND-ed and counts are cross-filtered. The sort control covers year, ID, title, venue, affiliation and first author; the year sort breaks ties within a year by month, day and ID, and card/table views share one sort state that can also be toggled from table headers. IDs follow publication time (year, then month, then day); entries known only by year sit at the end of that year, with date provenance recorded in `data/pubdates.yml`.
- **Card content**: cards carry a layer badge (Devices / Arrays / Algorithms / Systems) matching the legend beside the ID, with a 4px top edge in the same color; they show a curated, expandable paper-specific highlight (not the abstract) and a "Key result" metric line, with a linked title and a `YYYY-MM` badge; the bottom offers a DOI / publisher link and a collapsed "Citation & authors" block (full citation, authors, first affiliation, DOI and Zotero key).

## Data & reproduction

The data source is `data/pta.json`, rendering lives in `assets/app.js`, and the term list in `data/abbr.json`. To add or revise an entry:

```bash
python tools/fetch_zotero.py     # 1. fetch fresh metadata from Zotero (or --csv for an export)
python tools/fetch_affiliations.py  # 1.5 fetch author affiliations from OpenAlex; rerun only when they change
python tools/build_data.py       # 2. clean, dedupe, number, infer facets -> data/pta.json
python tools/build_site.py       # 3. regenerate assets/data.js, README.md and README.en.md (incl. abbreviations)
python tools/plot_figs.py        # 4. (optional) redraw both Chinese and English figures
```

Manual overlays are keyed by Zotero item key; after editing one, rerun steps 2 and 3. Do not hand-edit `README.md`, `README.en.md` or `assets/data.js` — step 3 regenerates them:

| File | Purpose |
|---|---|
| `data/overrides.yml` | Correct inferred fields; merge versions of one work via `merge_into` |
| `data/manual_additions.yml` | Add in-scope papers absent from Zotero through the same cleaning and numbering pipeline |
| `data/pubdates.yml` | Supply year-month/day for entries known only by year, sourced from Crossref / OpenAlex / conference dates; months are never guessed |
| `data/summaries.json` | Hand-written bilingual highlights, taking precedence over generated snippets |
| `data/abbr.json` | Bilingual abbreviation list shared by the site and this section |

If IDs need to shift after an addition, run `python tools/renumber_ids.py`, then repeat build_data → renumber_ids → build_data → build_site. The single source of truth for IDs is `data/legacy_ids.json`.

## Citation

If this index helps your research or standardization work, please cite:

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

## License

Data and code are licensed separately:

| Area | Files | License |
|---|---|---|
| Data and documentation | `data/pta.json`, `data/taxonomy.yml`, `data/schema.json`, `assets/data.js`, `README.md`, `README.en.md` and all tables therein | CC BY 4.0 |
| Site code | `index.html`, `assets/app.js`, `assets/style.css`, `tools/*.py` | MIT |

**CC BY 4.0** permits copying, redistribution, adaptation and commercial use provided attribution is given and changes are indicated. **MIT** permits free use, modification and redistribution provided the copyright and license notices are retained.

> Titles, authors and publication details remain with the original authors and publishers; this license covers only the data structure, field values and descriptive text compiled in this repository.

* * *

© 2026 SJTU-WirelessAI-Lab · data current to 2026-12
