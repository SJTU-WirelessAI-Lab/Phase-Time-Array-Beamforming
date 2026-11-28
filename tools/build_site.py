#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""build_site.py -- data/pta.json -> assets/data.js + README.md

所有文字与表格均由数据生成，改数据后重跑即可，不要手改 README。
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "data", "pta.json")
README = os.path.join(ROOT, "README.md")
DATAJS = os.path.join(ROOT, "assets", "data.js")
REPO_URL = "https://github.com/SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming"

PT_ORDER = ["joint_phase_time", "ttd_only", "delay_phase", "quasi_ttd", "phase_only", "na"]
PT_LABEL = {"ttd_only": "纯时延阵", "joint_phase_time": "相时联合阵",
            "delay_phase": "时延-相位预编码", "quasi_ttd": "准真时延",
            "phase_only": "纯相移(对照)", "na": "不涉及"}
BAND_LABEL = {"sub6": "sub-6 GHz", "cmwave": "厘米波", "mmwave": "毫米波",
              "subthz": "sub-THz", "thz": "THz", "multi": "跨频段", "na": "—"}
IMPL_LABEL = {"switched_line": "开关线", "switched_cap": "开关电容",
              "lc": "LC 交换/全通", "slow_wave_tl": "慢波/人工线",
              "var_line": "变长线", "photonic": "光子",
              "leaky_wave": "漏波", "metasurface": "超表面/透射阵",
              "antenna_level": "天线级", "digital_baseband": "基带数字"}


def bandcell(r, m):
    """B 表频段列：有数值给数值，无数值回退到 facet 频段类。"""
    s = freq_str(m)
    if s == "—":
        return esc(BAND_LABEL.get((r.get("facets") or {}).get("band"), "—"))
    return esc(s) + dagger(r, "freq_hi_ghz")


def impl_str(r):
    v = (r.get("facets") or {}).get("delay_impl") or []
    if not v:
        return "待核" if r.get("scope") == "core" else "—"
    return " + ".join(IMPL_LABEL.get(x, x) for x in v)


def load():
    with open(SRC, encoding="utf-8") as fh:
        return json.load(fh)


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def num(v, nd=1):
    if v is None or v == "":
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return esc(str(v))
    if f == int(f):
        return "%d" % int(f)
    return (("%%.%df" % nd) % f).rstrip("0").rstrip(".")


def delay_str(m):
    lo, hi = m.get("delay_min_ps"), m.get("delay_max_ps")
    if lo is None and hi is None:
        return "—"
    lo = lo if lo is not None else hi
    hi = hi if hi is not None else lo
    if hi >= 1000:
        a, b, unit = lo / 1000.0, hi / 1000.0, "ns"
    else:
        a, b, unit = lo, hi, "ps"
    if abs(a - b) < 1e-9:
        return "%s %s" % (num(a, 2), unit)
    return "%s–%s %s" % (num(a, 2), num(b, 2), unit)


def freq_str(m):
    lo, hi = m.get("freq_lo_ghz"), m.get("freq_hi_ghz")
    if lo is None and hi is None:
        s = BAND_LABEL.get(None, "—")
        return s
    lo = lo if lo is not None else hi
    hi = hi if hi is not None else lo
    if abs(lo - hi) < 1e-9:
        return "%s GHz" % num(lo, 2)
    return "%s–%s GHz" % (num(lo, 2), num(hi, 2))


def author_str(r):
    a = r.get("authors") or []
    if not a:
        return "—"
    first = a[0]
    return first + (" et al." if len(a) > 2 else (" & " + a[1] if len(a) == 2 else ""))


def venue_str(r):
    v = r.get("venue_short") or "—"
    y = r.get("year")
    return "%s %s" % (v, y) if y else v


def idcell(r):
    return link_id(r) + (" (bg)" if r.get("scope") == "bg" else "")


def link_id(r):
    u = (r.get("url") or "").strip()
    d = (r.get("doi") or "").strip()
    if not u and d:
        u = "https://doi.org/" + d
    return "[%s](%s)" % (r["id"], u) if u else r["id"]


def dagger(r, key):
    return "†" if key in (r.get("metrics_auto") or []) else ""


def rows_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out)


def build_table_b(recs):
    rows = []
    for r in sorted(recs, key=lambda x: (x["year"] or 0, x["id"])):
        m = r.get("metrics") or {}
        rows.append([
            idcell(r), str(r["year"] or "—"), esc(author_str(r)),
            esc(r["title"]),
            impl_str(r),
            bandcell(r, m),
            esc(delay_str(m)) + dagger(r, "delay_max_ps"),
            esc(m.get("tech") or "—"),
            num(m.get("area_mm2"), 3) + dagger(r, "area_mm2"),
            num(m.get("bits"), 0) + dagger(r, "bits"),
            esc(r["venue_short"]),
        ])
    head = ["编号", "年份", "首作者", "工作", "实现方式", "频段", "延时范围", "工艺", "面积(mm²)", "位数", "出处"]
    return rows_table(head, rows) if rows else "_暂无已核校的器件指标。_"


IMPL_ORDER = ["switched_line", "var_line", "switched_cap", "lc", "slow_wave_tl",
              "digital_baseband", "photonic", "leaky_wave", "metasurface", "antenna_level"]
IMPL_NOTE = {
    "switched_line": "以开关在若干段延时线间选路，延时离散、位数由段数决定",
    "var_line": "线长连续或准连续可变（伸缩线、反射式可变路径），面积换延时",
    "switched_cap": "多相时钟对电容充放电取样，延时由时钟相位决定，易做大延时但受时钟约束",
    "lc": "交换电感-电容或全通网络，LPTV 工作，兼顾大延时与瞬时带宽",
    "slow_wave_tl": "慢波线、人工传输线（ATL），靠减慢相速在有限长度内换取延时",
    "digital_baseband": "延时在基带或离散时间域完成，随工艺缩放，需 ADC/DAC 支撑",
    "photonic": "光域延时（光纤色散、集成光真时延线、频率梳），带宽极大、体积与功耗另计",
    "leaky_wave": "漏波天线的频扫特性把频率映射到角度，非集总延时线",
    "metasurface": "透射阵/超表面单元内以带状线长度设定延时，空间馈电",
    "antenna_level": "延时在阵元内部成型，与辐射结构一体设计",
}


def build_table_impl(recs):
    rows = []
    for k in IMPL_ORDER:
        hit = [r for r in recs if k in ((r.get("facets") or {}).get("delay_impl") or [])]
        if not hit:
            continue
        ids = "、".join(r["id"] for r in hit[:6])
        if len(hit) > 6:
            ids += " 等"
        rows.append([IMPL_LABEL.get(k, k), str(len(hit)), IMPL_NOTE.get(k, ""), ids])
    head = ["实现方式", "条数", "机理要点", "代表条目"]
    return rows_table(head, rows) if rows else "_暂无。_"


def slim(r):
    o = {k: v for k, v in r.items() if k != "abstract"}
    ab = (r.get("abstract") or "").strip()
    o["abstract_snip"] = (ab[:260] + "…") if len(ab) > 260 else ab
    return o


def main():
    d = load()
    R = d["records"]
    S = d["stats"]
    tax = d["taxonomy"]

    years = list(range(S["year_min"], S["year_max"] + 1))
    core = [r for r in R if r["scope"] == "core"]
    bg = [r for r in R if r["scope"] == "bg"]

    # ---- 表A：年份 × 相时结构 ----
    mat = {y: {k: 0 for k in PT_ORDER} for y in years}
    for r in R:
        if r["year"] in mat:
            mat[r["year"]][r["facets"]["pt_mode"]] += 1
    rows_a = []
    for y in years:
        cells = [str(mat[y][k]) if mat[y][k] else "·" for k in PT_ORDER]
        rows_a.append([str(y)] + cells + [str(sum(mat[y].values()))])
    rows_a.append(["**合计**"] + ["**%d**" % sum(mat[y][k] for y in years) for k in PT_ORDER]
                  + ["**%d**" % len(R)])
    table_a = rows_table(["年份"] + [PT_LABEL[k] for k in PT_ORDER] + ["合计"], rows_a)

    # ---- 表B：器件与电路指标 ----
    dev = [r for r in R if "device" in r["facets"]["layer"] or
           set(r["facets"]["function"]) & {"delay_circuit", "photonic_device", "hardware_sys"}]
    table_b = build_table_b(dev)
    table_impl = build_table_impl(dev)

    # ---- 表C：阵列架构 ----
    arr = [r for r in R if "array" in r["facets"]["layer"] or "architecture" in r["facets"]["function"]]
    rows_c = []
    for r in sorted(arr, key=lambda x: (x["year"] or 0, x["id"])):
        m = r.get("metrics") or {}
        rows_c.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)),
                       esc(r["title"]), PT_LABEL.get(r["facets"]["pt_mode"], "—"),
                       BAND_LABEL.get(r["facets"]["band"], "—"),
                       num(m.get("n_ant"), 0), num(m.get("n_ttd"), 0),
                       esc(r["venue_short"])])
    table_c = rows_table(["编号", "年份", "首作者", "工作", "相时结构", "频段", "天线数", "TTD数", "出处"], rows_c)

    # ---- 表D：波束训练与彩虹波束 ----
    tr = [r for r in R if set(r["facets"]["function"]) & {"beam_training", "rainbow"}]
    rows_d = []
    for r in sorted(tr, key=lambda x: (x["year"] or 0, x["id"])):
        rows_d.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)), esc(r["title"]),
                       PT_LABEL.get(r["facets"]["pt_mode"], "—"),
                       BAND_LABEL.get(r["facets"]["band"], "—"), esc(r["venue_short"])])
    table_d = rows_table(["编号", "年份", "首作者", "工作", "相时结构", "频段", "出处"], rows_d)

    # ---- 表E：预编码、斜视抑制与近场 ----
    pr = [r for r in R if set(r["facets"]["function"]) & {"precoding", "squint_mitigation", "nearfield"}]
    rows_e = []
    for r in sorted(pr, key=lambda x: (x["year"] or 0, x["id"])):
        rows_e.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)), esc(r["title"]),
                       PT_LABEL.get(r["facets"]["pt_mode"], "—"),
                       BAND_LABEL.get(r["facets"]["band"], "—"), esc(r["venue_short"])])
    table_e = rows_table(["编号", "年份", "首作者", "工作", "相时结构", "频段", "出处"], rows_e)

    # ---- 表F：感知定位与系统理论 ----
    se = [r for r in R if set(r["facets"]["function"]) & {"sensing", "fundamentals"}]
    rows_f = []
    for r in sorted(se, key=lambda x: (x["year"] or 0, x["id"])):
        rows_f.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)), esc(r["title"]),
                       PT_LABEL.get(r["facets"]["pt_mode"], "—"),
                       BAND_LABEL.get(r["facets"]["band"], "—"), esc(r["venue_short"])])
    table_f = rows_table(["编号", "年份", "首作者", "工作", "相时结构", "频段", "出处"], rows_f)

    # ---- 表Z：文献总表 ----
    rows_z = []
    for r in R:
        doi = r.get("doi") or ""
        dolink = "[%s](https://doi.org/%s)" % (doi, doi) if doi else "—"
        rows_z.append([link_id(r), str(r["year"] or "—"), esc(r["title"]), esc(author_str(r)),
                       "%s %s" % (esc(r["venue_short"]), r["year"] or ""), dolink,
                       esc(r["scope"])])
    table_z = rows_table(["编号", "年份", "题名", "首作者", "出处", "DOI", "范围"], rows_z)

    # ---- 相时结构谱系表 ----
    rows_pt = []
    for k in PT_ORDER:
        rows_pt.append(["`%s`" % k, PT_LABEL[k], str(S["by_pt_mode"].get(k, 0)),
                        esc((tax["pt_mode"].get(k) or {}).get("desc", ""))])
    table_pt = rows_table(["代码", "结构", "条目数", "含义"], rows_pt)

    top_v = "、".join("%s(%d)" % (k, v) for k, v in list(S["top_venues"].items())[:6])
    top_a = "、".join("%s(%d)" % (k, v) for k, v in list(S["top_authors"].items())[:6])

    md = """# 相时阵波束赋形索引 · Phase Time Array Beamforming: An Index

面向**相时阵（phase-time array）波束赋形**的文献索引：系统汇编 **{y0}–{y1}** 年间公开发表的 **{n}** 篇工作，统一给出**发表时间、首作者、所在层级（器件／阵列／算法／系统）、相时结构、延时实现方式、工作频段**与**已披露的硬件指标**，并附完整文献出处。

本索引区分两类条目：**核心（core，{nc} 篇）**为直接研究相时阵／真时延（TTD）的器件、架构、算法与系统工作；**背景（bg，{nb} 篇）**为宽带毫米波、太赫兹与相控阵的相关文献，提供问题背景，不计入核心统计。

在线浏览（可搜索、按五个维度筛选）：<https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/>

* * *

## Abstract

This repository indexes **{n}** publications (2016–2026) on phase-time array beamforming. It covers true-time-delay (TTD) delay elements and circuits, array architectures ranging from full-TTD and sparse-TTD to subarray and joint phase-time (JPTA) topologies, delay-phase precoding, rainbow-beam training and frequency-direction mapping, near-field wideband focusing, and sensing/localization applications. Every entry is normalized into one record with a single identifier (**T001–{last_id}**), four orthogonal facets — hardware layer, function, phase-time structure and band — and a set of hardware metrics where reported. Bibliographic fields are machine-verified against the Zotero library. Hardware metrics are quoted **verbatim from titles or abstracts** and marked for review (†); entries whose delay cell was adjudicated against the **full text** carry no dagger and `verified: full` in the data. The delay-implementation facet is adjudicated by reading each title and abstract, and is left blank rather than inferred when the source does not disclose it. No value is imputed: an em dash means the original text does not disclose it. Data are released under CC BY 4.0, site code under MIT.

* * *

## 目录

- [索引速览](#索引速览)
- [相时结构谱系](#相时结构谱系)
- [延时器件与电路](#延时器件与电路)
- [阵列架构](#阵列架构)
- [波束训练与彩虹波束](#波束训练与彩虹波束)
- [预编码、斜视抑制与近场](#预编码斜视抑制与近场)
- [感知定位与系统理论](#感知定位与系统理论)
- [统计口径](#统计口径)
- [文献总表](#文献总表)
- [收录说明](#收录说明)
- [贡献方式](#贡献方式)
- [引用](#引用)
- [许可](#许可)

* * *

## 索引速览

- 条目总数 **{n}**（核心 {nc} / 背景 {nb}），时间跨度 **{y0} – {y1}**，覆盖 **{ya}** 个年份。
- 出处类型：期刊 **{vj}** 篇、会议 **{vc}** 篇、预印本 **{vp}** 篇。
- 层级分布：器件与电路 **{ld}** 篇、阵列架构 **{la}** 篇、算法与处理 **{ll}** 篇、系统与理论 **{ls}** 篇（一篇可跨层，故合计大于总数）。
- 高频出处：{topv}。
- 高产首作者：{topa}。

按年份与相时结构交叉统计如下。“纯时延阵”指阵元仅做真时延、不含相移器；“相时联合阵”对应 JPTA 一类同时在每个单元配置相移器与时延器的结构；“时延-相位预编码”指在基带或射频域联合优化相位与延时码字；“准真时延”涵盖光子延时、漏波与色散器件；“纯相移（对照）”为传统相控阵，通常在文中作为波束斜视问题的参照。

{table_a}

![年度增长与累积](assets/fig-cumulative.png)

![按相时结构的年度构成](assets/fig-structure.png)

* * *

## 相时结构谱系

{table_pt}

* * *

## 延时器件与电路

器件与电路层的全部条目，含背景条目（标 bg）。实现方式按原文题名与摘要可判读的机理人工核定，一类工作只记其延时真正成型的环节；摘要未披露者记「待核」，不据期刊名或常识推测。标 **†** 的字段取自题名或摘要原文，尚未与全文逐项核对；无 † 者已按正文逐项核校（`verified: full`）。延时范围为原文声明的可编程区间，未做换算以外的加工。

{table_b}

延时在哪个环节成型，决定了这一族工作的评价口径——器件看延迟带宽积与面积效率，阵列看控制维度，算法看训练开销。下表按实现机理归类，一篇工作可跨多类。

{table_impl}

* * *

## 阵列架构

相时阵的射频前端拓扑：全连接 TTD、稀疏 TTD、子阵混合、相时联合（JPTA）以及纯相移对照。天线数、TTD 数与 RF 链数仅在原文明确给出时填写。

{table_c}

* * *

## 波束训练与彩虹波束

利用频率-方向映射（rainbow beam）把宽带波束斜视从缺陷转为资源：一次扫描即可覆盖整个角度-频率平面。该类工作关注训练开销、码本结构与多用户接入。

{table_d}

* * *

## 预编码、斜视抑制与近场

时延-相位联合预编码、波束分裂抑制，以及近场宽带场景下的距离-角度耦合与波束散焦问题。

{table_e}

* * *

## 感知定位与系统理论

以波束斜视作为定位信息来源的感知与通感一体化工作，以及容量、界、波形与协议层面的系统研究。

{table_f}

* * *

## 统计口径

| 项目 | 说明 |
|---|---|
| 编号 | T001–{last_id}，按发表时间从旧到新排列。时间只精确到年或月时，以该年/该月首日作为排序值。 |
| 发表时间 | 正式发表取出版时间；会议取会议时间；预印本取首版公开时间。同一工作存在预印本与正式版时只保留正式版。 |
| 相时结构 | 依据题名与摘要判定，属**归一化标签**而非原文用语；一条工作只取一个主标签。 |
| 层级 | 多值。器件类工作常同时涉及阵列与系统，故各层合计大于条目总数。 |
| 延时范围 | 原文声明的可编程延时区间。标 † 者为题名或摘要中给出的数值，未与正文核对；无 † 者取自正文。 |
| 频段 | 优先取原文给出的频率数值并按区间归类；仅作定性表述（“毫米波”“太赫兹”）时按键词归一；跨两个区间记「跨频段」。 |
| 工艺／面积／功耗／位数 | 仅在原文明确给出时填写。**不做推算**，空缺以「—」表示。 |
| 范围 | `core` 为直接研究相时阵/真时延的工作；`bg` 为提供背景的相关文献。 |
| 指标定义 | 延迟带宽积 DBP = τ_max × B；延迟分辨率位数 = log2(τ_max/Δτ)；面积效率以 ns/mm² 计；TTD 密度 = N_TTD/N_ant。 |

* * *

## 文献总表

{table_z}

* * *

## 收录说明

- **范围**：相时阵波束赋形的器件、电路、阵列架构、信号处理与系统研究，含延时单元与芯片、光子与漏波器件、混合波束赋形架构、波束斜视与分裂抑制、波束训练与码本、时延-相位预编码、近场宽带赋形、彩虹波束与频向映射、感知定位与通感一体化。
- **数据来源**：条目元数据取自维护者的 Zotero 文献库（TTD 分类），经 `tools/fetch_zotero.py` 抓取、`tools/build_data.py` 归一后由 `tools/build_site.py` 生成本文。
- **去重**：同一工作若同时存在预印本与正式版、会议版与期刊版，只保留正式发表的一条，优先级为期刊 > 会议 > 预印本。共合并 {nm} 组重复，明细见 `data/merges.csv`。
- **核验层级**：所有条目题录信息已核；标 † 的硬件指标取自题名或摘要、未与全文逐项核对；无 † 者取自原文正文（对应 `verified: full`，见 `data/pta.json`）；其余指标空缺表示原文未披露或尚未核校，`data/review.csv` 给出待补字段清单。
- **剔除**：{nd} 条非文献条目（附件、网页快照）未计入索引。
- **单位**：延时以 ps 或 ns 计、频率以 GHz 计、面积以 mm² 计、功耗以 mW 计。

## 贡献方式

数据源在 `data/pta.json`，页面渲染在 `assets/app.js`。新增或修订条目的路径：

```bash
python tools/fetch_zotero.py     # 1. 从 Zotero 抓取最新元数据（或 --csv 指定导出文件）
python tools/build_data.py       # 2. 清洗、去重、编号、推断 facet -> data/pta.json
python tools/build_site.py       # 3. 生成 assets/data.js 与 README.md
python tools/plot_figs.py        # 4.（可选）重绘统计图
```

需要修正自动推断时，写入 `data/overrides.yml` 后重跑第 2、3 步；同一工作的多版本合并用 `merge_into` 声明。

## 引用

若本索引对你的研究或标准化工作有帮助，请引用：

```
@misc{{pta2026index,
  title  = {{Phase Time Array Beamforming: An Index}},
  author = {{Mo, Jianhua and {{SJTU Wireless AI Lab}}}},
  year   = {{2026}},
  note   = {{An index of phase-time array beamforming: delay devices,
            array architectures, precoding and rainbow-beam training}},
  url    = {{{url}}}
}}
```

## 许可

本仓库采用**数据与代码分离**的双许可：

| 范围 | 文件 | 许可 |
|---|---|---|
| 数据与文档 | `data/pta.json`、`data/taxonomy.yml`、`data/schema.json`、`assets/data.js`、`README.md` 及文内各表 | CC BY 4.0 |
| 站点代码 | `index.html`、`assets/app.js`、`assets/style.css`、`tools/*.py` | MIT |

**CC BY 4.0** 允许复制、再分发、改编并用于商业目的，条件是署名并注明是否作出修改。**MIT** 允许在保留版权与许可声明的前提下自由使用、修改与再分发。

> 条目中的论文题目、作者、出版信息等事实性内容，其权利仍归各原文作者与出版方；本许可仅覆盖本仓库自行整理的数据结构、字段取值与文字说明。

* * *

© 2026 SJTU-WirelessAI-Lab · 数据截至 {y1}-12
""".format(
        n=len(R), nc=len(core), nb=len(bg), last_id="T%03d" % len(R),
        y0=S["year_min"], y1=S["year_max"], ya=S["years_active"],
        vj=S["by_venue_type"].get("journal", 0),
        vc=S["by_venue_type"].get("conference", 0),
        vp=S["by_venue_type"].get("preprint", 0),
        ld=S["by_layer"].get("device", 0), la=S["by_layer"].get("array", 0),
        ll=S["by_layer"].get("algorithm", 0), ls=S["by_layer"].get("system", 0),
        topv=top_v, topa=top_a,
        table_a=table_a, table_pt=table_pt, table_b=table_b, table_c=table_c,
        table_impl=table_impl,
        table_d=table_d, table_e=table_e, table_f=table_f,
        table_z=table_z, nm=S["dedup_merged"], nd=S["dropped"], url=REPO_URL,
    )

    with open(README, "w", encoding="utf-8") as fh:
        fh.write(md)

    payload = {
        "meta": d["meta"],
        "taxonomy": d["taxonomy"],
        "stats": d["stats"],
        "records": [slim(r) for r in R],    }
    with open(DATAJS, "w", encoding="utf-8") as fh:
        fh.write("window.PTA_DATA = ")
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    print("[ok] README.md %d chars, %d records" % (len(md), len(R)))
    print("[ok] assets/data.js %d KB" % (os.path.getsize(DATAJS) // 1024))


if __name__ == "__main__":
    main()
