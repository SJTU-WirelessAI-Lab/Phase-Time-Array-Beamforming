#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""build_site.py -- data/pta.json -> assets/data.js + README.md + README.en.md

所有文字与表格均由数据生成，改数据后重跑即可，不要手改 README。
README.md 为中文主版，README.en.md 为英文版；站点语言切换在 assets/app.js。
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "data", "pta.json")
README_ZH = os.path.join(ROOT, "README.md")
README_EN = os.path.join(ROOT, "README.en.md")
DATAJS = os.path.join(ROOT, "assets", "data.js")
ABBR = os.path.join(ROOT, "data", "abbr.json")
REPO_URL = "https://github.com/SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming"
SITE_URL = "https://sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming/"

PT_ORDER = ["joint_phase_time", "ttd_only", "delay_phase", "quasi_ttd", "phase_only", "na"]

# 兜底标签：priority 给 taxonomy.yml，缺失时用这里的默认值
PT_FALLBACK = {
    "ttd_only": ("纯时延阵", "TTD only"),
    "joint_phase_time": ("相时联合阵", "Joint phase-time (JPTA)"),
    "delay_phase": ("时延-相位预编码", "Delay-phase precoding"),
    "quasi_ttd": ("准真时延", "Quasi-TTD"),
    "phase_only": ("纯相移(对照)", "Phase-only (reference)"),
    "na": ("不涉及", "Not applicable"),
}
BAND_FALLBACK = {
    "sub6": ("sub-6 GHz", "sub-6 GHz"), "cmwave": ("厘米波", "cm-wave"),
    "mmwave": ("毫米波", "mmWave"), "subthz": ("sub-THz", "sub-THz"),
    "thz": ("THz", "THz"), "multi": ("跨频段", "Multi-band"), "na": ("—", "—"),
}
IMPL_FALLBACK = {
    "switched_line": ("开关线", "Switched line"),
    "switched_cap": ("开关电容", "Switched capacitor"),
    "lc": ("LC 交换/全通", "Switched LC / all-pass"),
    "slow_wave_tl": ("慢波/人工线", "Slow-wave / artificial line"),
    "var_line": ("变长线", "Variable line"),
    "photonic": ("光子", "Photonic"),
    "leaky_wave": ("漏波", "Leaky-wave"),
    "metasurface": ("超表面/透射阵", "Metasurface / transmitarray"),
    "antenna_level": ("天线级", "Antenna-level"),
    "digital_baseband": ("基带数字", "Digital baseband"),
    "na": ("不适用", "Not applicable"),
}

UI = {
    "zh": {
        "tbd": "待核", "total": "**合计**", "etc": " 等", "sep": "、",
        "empty": "_暂无已核校的器件指标。_", "empty_impl": "_暂无。_",
        "h_id": "编号", "h_year": "年份", "h_first": "首作者", "h_work": "工作",
        "h_affil": "单位", "aff_etc": "等 {n} 家",
        "h_impl": "实现方式", "h_band": "频段", "h_delay": "延时范围", "h_tech": "工艺",
        "h_area": "面积(mm²)", "h_bits": "位数", "h_venue": "出处",
        "h_pt": "相时结构", "h_nant": "天线数", "h_nttd": "TTD数",
        "h_title": "题名", "h_doi": "DOI", "h_scope": "范围",
        "h_count": "条目数", "h_mech": "机理要点", "h_rep": "代表条目",
        "h_code": "代码", "h_struct": "结构", "h_meaning": "含义",
        "h_field": "项目", "h_def": "说明", "h_area2": "范围", "h_files": "文件", "h_lic": "许可",
        "impl_title": "实现方式", "impl_count": "条数",
    },
    "en": {
        "tbd": "to verify", "total": "**Total**", "etc": " et al.", "sep": ", ",
        "empty": "_No verified device metrics yet._", "empty_impl": "_None yet._",
        "h_id": "ID", "h_year": "Year", "h_first": "First author", "h_work": "Work",
        "h_affil": "Affiliation", "aff_etc": "+{n}",
        "h_impl": "Delay implementation", "h_band": "Band", "h_delay": "Delay range",
        "h_tech": "Process", "h_area": "Area (mm²)", "h_bits": "Bits",
        "h_venue": "Venue", "h_pt": "Structure", "h_nant": "Antennas", "h_nttd": "TTDs",
        "h_title": "Title", "h_doi": "DOI", "h_scope": "Scope",
        "h_count": "Entries", "h_mech": "Mechanism", "h_rep": "Representative entries",
        "h_code": "Code", "h_struct": "Structure", "h_meaning": "Meaning",
        "h_field": "Field", "h_def": "Definition", "h_area2": "Area", "h_files": "Files",
        "h_lic": "License", "impl_title": "Implementation", "impl_count": "Entries",
    },
}

IMPL_ORDER = ["switched_line", "var_line", "switched_cap", "lc", "slow_wave_tl",
              "digital_baseband", "photonic", "leaky_wave", "metasurface", "antenna_level"]
IMPL_NOTE = {
    "zh": {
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
    },
    "en": {
        "switched_line": "Switches select among delay-line segments; delay is discrete, resolution set by the number of segments",
        "var_line": "Line length varies continuously or quasi-continuously (trombone, reflective path); area traded for delay",
        "switched_cap": "Multi-phase clocks sample charge on capacitors; delay set by clock phase — large range, but clock-bound",
        "lc": "Switched inductor-capacitor or all-pass networks under LPTV operation; large delay with wide instantaneous bandwidth",
        "slow_wave_tl": "Slow-wave and artificial transmission lines (ATL) trade phase velocity for delay in a short length",
        "digital_baseband": "Delay realized in baseband or discrete time; scales with process, needs ADC/DAC support",
        "photonic": "Optical delay (fibre dispersion, integrated optical TTD lines, frequency combs); huge bandwidth, size and power counted separately",
        "leaky_wave": "Frequency-scanning leaky-wave antennas map frequency to angle rather than using a lumped delay line",
        "metasurface": "Delay set by stripline length inside transmitarray/metasurface cells, with spatial feeding",
        "antenna_level": "Delay formed inside the antenna element, co-designed with the radiating structure",
    },
}


# ---------------------------------------------------------------- helpers
def load():
    with open(SRC, encoding="utf-8") as fh:
        return json.load(fh)


def lab(tax, group, key, lang, fallback=None):
    """从 taxonomy 取本地化标签；taxonomy 缺 en 时回退到兜底表。"""
    t = ((tax.get(group) or {}).get(key) or {})
    v = t.get(lang) or t.get("zh")
    if v:
        return v
    fb = (fallback or {}).get(key)
    if fb:
        return fb[0] if lang == "zh" else fb[1]
    return key


def pt_label(tax, key, lang):
    return lab(tax, "pt_mode", key, lang, PT_FALLBACK)


def band_label(tax, key, lang):
    return lab(tax, "band", key, lang, BAND_FALLBACK)


def impl_label(tax, key, lang):
    return lab(tax, "delay_impl", key, lang, IMPL_FALLBACK)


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
        return "—"
    lo = lo if lo is not None else hi
    hi = hi if hi is not None else lo
    if abs(lo - hi) < 1e-9:
        return "%s GHz" % num(lo, 2)
    return "%s–%s GHz" % (num(lo, 2), num(hi, 2))


def bandcell(r, m, tax, lang):
    """B 表频段列：有数值给数值，无数值回退到 facet 频段类。"""
    s = freq_str(m)
    if s == "—":
        return esc(band_label(tax, (r.get("facets") or {}).get("band"), lang))
    return esc(s) + dagger(r, "freq_hi_ghz")


def impl_str(r, tax, lang):
    v = (r.get("facets") or {}).get("delay_impl") or []
    if not v:
        return UI[lang]["tbd"] if r.get("scope") == "core" else "—"
    return " + ".join(impl_label(tax, x, lang) for x in v)


def author_str(r):
    a = r.get("authors") or []
    if not a:
        return "—"
    first = a[0]
    return first + (" et al." if len(a) > 2 else (" & " + a[1] if len(a) == 2 else ""))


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


# ---------------------------------------------------------------- tables
def build_table_a(R, S, tax, lang, years):
    mat = {y: {k: 0 for k in PT_ORDER} for y in years}
    for r in R:
        if r["year"] in mat:
            mat[r["year"]][r["facets"]["pt_mode"]] += 1
    rows = []
    for y in years:
        cells = [str(mat[y][k]) if mat[y][k] else "·" for k in PT_ORDER]
        rows.append([str(y)] + cells + [str(sum(mat[y].values()))])
    rows.append([UI[lang]["total"]] + ["**%d**" % sum(mat[y][k] for y in years) for k in PT_ORDER]
                + ["**%d**" % len(R)])
    head = ([("年份" if lang == "zh" else "Year")]
            + [pt_label(tax, k, lang) for k in PT_ORDER]
            + [("合计" if lang == "zh" else "Total")])
    return rows_table(head, rows)


def aff_cell(r, lang):
    """README 表格里的单位：只列首作者单位，多单位时补计数，避免把表格撑爆。"""
    u = UI[lang]
    a = r.get("affiliations") or []
    if not a:
        return "—"
    first = a[0]
    if lang == "zh":
        name = (first.get("disp_zh") or first.get("zh") or first.get("disp")
                or first.get("name") or "")
        cc = first.get("cc_zh") or ""
        out = esc(name) + ("（%s）" % esc(cc) if cc else "")
    else:
        name = first.get("disp") or first.get("name") or ""
        cc = first.get("cc_en") or ""
        out = esc(name) + (", " + esc(cc) if cc else "")
    if len(a) > 1:
        # 中文紧贴（不留空格），英文用空格分隔
        out += ("" if lang == "zh" else " ") + u["aff_etc"].format(n=len(a))
    return out


def build_table_b(recs, tax, lang):
    u = UI[lang]
    rows = []
    for r in sorted(recs, key=lambda x: x["year"] or 0):
        m = r.get("metrics") or {}
        rows.append([
            idcell(r), str(r["year"] or "—"), esc(author_str(r)),
            aff_cell(r, lang),
            esc(r["title"]),
            impl_str(r, tax, lang),
            bandcell(r, m, tax, lang),
            esc(delay_str(m)) + dagger(r, "delay_max_ps"),
            esc(m.get("tech") or "—"),
            num(m.get("area_mm2"), 3) + dagger(r, "area_mm2"),
            num(m.get("bits"), 0) + dagger(r, "bits"),
            esc(r["venue_short"]),
        ])
    head = [u["h_id"], u["h_year"], u["h_first"], u["h_affil"], u["h_work"], u["h_impl"],
            u["h_band"], u["h_delay"], u["h_tech"], u["h_area"], u["h_bits"], u["h_venue"]]
    return rows_table(head, rows) if rows else u["empty"]


def build_table_impl(recs, tax, lang):
    u = UI[lang]
    rows = []
    for k in IMPL_ORDER:
        hit = [r for r in recs if k in ((r.get("facets") or {}).get("delay_impl") or [])]
        if not hit:
            continue
        ids = u["sep"].join(r["id"] for r in hit[:6])
        if len(hit) > 6:
            ids += u["etc"]
        rows.append([impl_label(tax, k, lang), str(len(hit)), IMPL_NOTE[lang].get(k, ""), ids])
    head = [u["impl_title"], u["impl_count"], u["h_mech"], u["h_rep"]]
    return rows_table(head, rows) if rows else u["empty_impl"]


def build_lit_table(recs, tax, lang, with_counts=False):
    u = UI[lang]
    rows = []
    for r in sorted(recs, key=lambda x: x["year"] or 0):
        m = r.get("metrics") or {}
        if with_counts:
            rows.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)),
                         aff_cell(r, lang),
                         esc(r["title"]), pt_label(tax, r["facets"]["pt_mode"], lang),
                         band_label(tax, r["facets"]["band"], lang),
                         num(m.get("n_ant"), 0), num(m.get("n_ttd"), 0),
                         esc(r["venue_short"])])
        else:
            rows.append([idcell(r), str(r["year"] or "—"), esc(author_str(r)),
                         aff_cell(r, lang), esc(r["title"]),
                         pt_label(tax, r["facets"]["pt_mode"], lang),
                         band_label(tax, r["facets"]["band"], lang), esc(r["venue_short"])])
    if with_counts:
        head = [u["h_id"], u["h_year"], u["h_first"], u["h_affil"], u["h_work"], u["h_pt"],
                u["h_band"], u["h_nant"], u["h_nttd"], u["h_venue"]]
    else:
        head = [u["h_id"], u["h_year"], u["h_first"], u["h_affil"], u["h_work"], u["h_pt"],
                u["h_band"], u["h_venue"]]
    return rows_table(head, rows)


def build_table_z(R, lang):
    u = UI[lang]
    rows = []
    for r in R:
        doi = r.get("doi") or ""
        dolink = "[%s](https://doi.org/%s)" % (doi, doi) if doi else "—"
        rows.append([link_id(r), str(r["year"] or "—"), esc(r["title"]), esc(author_str(r)),
                     "%s %s" % (esc(r["venue_short"]), r["year"] or ""), dolink,
                     esc(r["scope"])])
    head = [u["h_id"], u["h_year"], u["h_title"], u["h_first"], u["h_venue"], u["h_doi"], u["h_scope"]]
    return rows_table(head, rows)


def build_table_pt(S, tax, lang):
    u = UI[lang]
    rows = []
    for k in PT_ORDER:
        t = (tax.get("pt_mode") or {}).get(k) or {}
        desc = t.get("desc_en") if lang == "en" else t.get("desc")
        rows.append(["`%s`" % k, pt_label(tax, k, lang), str(S["by_pt_mode"].get(k, 0)),
                     esc(desc or "")])
    head = [u["h_code"], u["h_struct"], u["h_count"], u["h_meaning"]]
    return rows_table(head, rows)


AFF_KEYS = ("name", "disp", "disp_zh", "cc_zh", "cc_en")


def slim(r):
    o = {k: v for k, v in r.items() if k != "abstract"}
    o["summary_zh"] = r.get("summary_zh") or ""
    o["summary_en"] = r.get("summary_en") or ""
    ab = (r.get("abstract") or "").strip()
    o["abstract_snip"] = (ab[:260] + "…") if len(ab) > 260 else ab
    # 单位只带前端要用的字段（排序用的 n/first/type 留在 pta.json 里），
    # 免得 data.js 为了 161 条记录多背几十 KB。
    o["affiliations"] = [
        {k: a.get(k, "") for k in AFF_KEYS} for a in (r.get("affiliations") or [])
    ]
    return o


# ---------------------------------------------------------------- README
TEMPLATE_ZH = """# 相时阵波束赋形索引 · Phase Time Array Beamforming: An Index

> [!IMPORTANT]
> **在线浏览（建议优先使用网页版）**
>
> **[sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming]({site})**
>
> 五个锚点区块、11 个筛选维度、8 项排序、卡片／表格双视图，中英双语可切换；下文 Markdown 表格为静态版本。

**中文** ｜ [English](README.en.md)

面向**相时阵（phase-time array）波束赋形**的文献索引：系统汇编 **{y0}–{y1}** 年间公开发表的 **{n}** 篇工作，统一给出**发表时间、首作者、所在单位、所在层级（器件／阵列／算法／系统）、相时结构、延时实现方式、工作频段**与**已披露的硬件指标**，并附完整文献出处。

本索引区分两类条目：**核心（core，{nc} 篇）**为直接研究相时阵／真时延（TTD）的器件、架构、算法与系统工作；**背景（bg，{nb} 篇）**为宽带毫米波、太赫兹与相控阵的相关文献，提供问题背景，不计入核心统计。

站点导航：[文献清单]({site}#catalog) · [技术路线矩阵]({site}#matrix) · [分布与趋势]({site}#trends) · [术语缩写]({site}#abbr) · [关于本索引]({site}#about)

* * *

## Abstract

This repository indexes **{n}** publications (2016–2026) on phase-time array beamforming. It covers true-time-delay (TTD) delay elements and circuits, array architectures ranging from full-TTD and sparse-TTD to subarray and joint phase-time (JPTA) topologies, delay-phase precoding, rainbow-beam training and frequency-direction mapping, near-field wideband focusing, and sensing/localization applications. Every entry is normalized into one record with a stable identifier, four orthogonal facets — hardware layer, function, phase-time structure and band — and a set of hardware metrics where reported. Bibliographic fields are machine-verified against the Zotero library. Hardware metrics are quoted **verbatim from titles or abstracts** and marked for review (†); entries whose delay cell was adjudicated against the **full text** carry no dagger and `verified: full` in the data. The delay-implementation facet is adjudicated by reading each title and abstract, and is left blank rather than inferred when the source does not disclose it. No value is imputed: an em dash means the original text does not disclose it. Data are released under CC BY 4.0, site code under MIT.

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

## 站点功能

在线站点把同一份数据组织为五个可跳转区块，所有统计与清单同源，不另设数据源：

1. **文献清单**：11 个筛选维度（层级、相时结构、功能、实现方式、频段、关联度、文献类型、年代、国家／地区、单位、作者）。每个维度点击切换一个取值（再次点击取消），维度间取交集；每行计数在排除本维度后的结果上计算，筛选区显示「已选 N 项」并可一键清除。搜索覆盖题名、作者、单位、出处、编号、双语要点、标签双语名、国家／地区与 Zotero key，多词需同时出现。
2. **技术路线矩阵**：按器件／阵列／算法／系统四组横向对照编号、年月、频段、相时结构、功能、实现方式与首单位；一篇可跨多层。
3. **分布与趋势**：四张发现卡与九个纯 CSS 条形面板，全部由页面加载时的数据实时计算；多值维度按标签出现次数计数。
4. **术语缩写**：{nab} 条双语术语，带搜索框，词表见下节。
5. **关于本索引**：收录范围、字段口径、数据与复现、引用与许可四面板。

排序提供八个选项：年份与编号可升可降，题名／出处／单位／首作者按字母升序；表格表头点击亦可切换方向。年份排序在同一年内按月、日与编号细排——编号越大越新，因此「年份（新→旧）」时同年内编号也递减。卡片与表格共用排序状态，表头可点击切换；卡片右上角与表格第二列统一显示 `YYYY-MM`（月份不可考时只给年份），卡片内可展开完整出处、作者、第一作者单位、DOI 与 Zotero key。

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

下表与在线站点「术语缩写」区共用 `data/abbr.json`，共 {nab} 条，涵盖频段、相时结构、阵列架构与近场等常用术语。

{table_abbr}

* * *

## 文献总表

{table_z}

* * *

## 收录说明

- **范围**：相时阵波束赋形的器件、电路、阵列架构、信号处理与系统研究，含延时单元与芯片、光子与漏波器件、混合波束赋形架构、波束斜视与分裂抑制、波束训练与码本、时延-相位预编码、近场宽带赋形、彩虹波束与频向映射、感知定位与通感一体化。
- **数据来源**：条目元数据取自维护者的 Zotero 文献库（TTD 分类），经 `tools/fetch_zotero.py` 抓取、`tools/build_data.py` 归一后由 `tools/build_site.py` 生成本文；另有 `data/manual_additions.yml` 补录不在 Zotero 中但属本索引范围的论文，与 Zotero 条目走同一条清洗、去重与编号流水线。
- **去重**：同一工作若同时存在预印本与正式版、会议版与期刊版，只保留正式发表的一条，优先级为期刊 > 会议 > 预印本。共合并 {nm} 组重复，明细见 `data/merges.csv`。
- **核验层级**：所有条目题录信息已核；标 † 的硬件指标取自题名或摘要、未与全文逐项核对；无 † 者取自原文正文（对应 `verified: full`，见 `data/pta.json`）；其余指标空缺表示原文未披露或尚未核校，`data/review.csv` 给出待补字段清单。
- **剔除**：{nd} 条非文献条目（附件、网页快照）未计入索引。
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
| 数据与文档 | `data/pta.json`、`data/taxonomy.yml`、`data/schema.json`、`assets/data.js`、`README.md`、`README.en.md` 及文内各表 | CC BY 4.0 |
| 站点代码 | `index.html`、`assets/app.js`、`assets/style.css`、`tools/*.py` | MIT |

**CC BY 4.0** 允许复制、再分发、改编并用于商业目的，条件是署名并注明是否作出修改。**MIT** 允许在保留版权与许可声明的前提下自由使用、修改与再分发。

> 条目中的论文题目、作者、出版信息等事实性内容，其权利仍归各原文作者与出版方；本许可仅覆盖本仓库自行整理的数据结构、字段取值与文字说明。

* * *

© 2026 SJTU-WirelessAI-Lab · 数据截至 {y1}-12
"""

TEMPLATE_EN = """# Phase Time Array Beamforming: An Index

> [!IMPORTANT]
> **Browse online (web version recommended)**
>
> **[sjtu-wirelessai-lab.github.io/Phase-Time-Array-Beamforming]({site})**
>
> Five linked sections, 11 facets, 8 sort keys, card/table views, Chinese/English toggle; the Markdown tables below are the static version.

[中文](README.md) ｜ **English**

A literature index for **phase-time array beamforming**: **{n}** works published between **{y0}** and **{y1}**, each normalized to publication date, first author, first-author affiliation, hardware layer (device / array / algorithm / system), phase-time structure, delay implementation, operating band and the hardware metrics disclosed in the source, with a full citation.

Entries come in two scopes: **core ({nc})** — work that directly studies phase-time arrays or true-time delay (TTD), whether device, circuit, architecture, algorithm or system; and **background ({nb})** — related wideband, millimetre-wave, THz and phased-array literature that supplies context and is excluded from core counts.

Site map: [Catalog]({site}#catalog) · [Roadmap matrix]({site}#matrix) · [Distribution & trends]({site}#trends) · [Abbreviations]({site}#abbr) · [About]({site}#about)

* * *

## 摘要

本仓库索引 **{n}** 篇相时阵波束赋形文献（{y0}–{y1}），覆盖真时延器件与电路、从全时延与稀疏时延到子阵混合及相时联合（JPTA）的阵列架构、时延-相位预编码、彩虹波束训练与频向映射、近场宽带聚焦，以及感知定位应用。每条记录具有稳定 ID，归入硬件层级、功能、相时结构与频段四个正交维度，并附原文披露的硬件指标。题录信息与 Zotero 库机器核对；硬件指标按题名或摘要原文照录并标 † 待核，已逐项核对正文者不标 †（`verified: full`）；原文未披露者一律留空，不做推算。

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

- **{n}** entries (core {nc} / background {nb}) spanning **{y0} – {y1}**, i.e. **{ya}** active years.
- Venue types: **{vj}** journal, **{vc}** conference, **{vp}** preprint.
- Layer distribution: device and circuit **{ld}**, array architecture **{la}**, algorithm **{ll}**, system and theory **{ls}** (layers are multi-valued, so the sum exceeds the entry count).
- Most frequent venues: {topv}.
- Most prolific first authors: {topa}.

The cross-tabulation below counts entries by year and phase-time structure. "TTD only" means elements carry true delay with no phase shifter; "Joint phase-time (JPTA)" corresponds to architectures that place both a phase shifter and a delay unit at every element or subarray; "Delay-phase precoding" covers joint optimisation of phase and delay codewords in baseband or RF; "Quasi-TTD" gathers photonic, leaky-wave and dispersive approximations; "Phase-only" is the conventional phased array usually used as the beam-squint reference.

{table_a}

![Entries per year and cumulative total](assets/fig-cumulative-en.png)

![Yearly composition by phase-time structure](assets/fig-structure-en.png)

* * *

## Site features

The online site organizes the same data into five linked sections; all figures and the catalog share one source:

1. **Catalog** — 11 facets (layer, phase-time structure, function, implementation, band, scope, document type, decade, country/region, affiliation, author). Each facet selects one value at a time (click again to clear) and facets are AND-ed; each count is computed with that facet excluded, with a selected-count badge and a clear button. Search spans titles, authors, affiliations, venues, IDs, bilingual highlights, facet labels, country/region and Zotero keys; all terms must match.
2. **Roadmap matrix** — four side-by-side tracks (devices, arrays, algorithms, systems) listing ID, year-month, band, structure, function, implementation and first affiliation; one paper may appear in several tracks.
3. **Distribution & trends** — four finding cards and nine pure-CSS bar panels, all computed live on page load; multi-value facets count tag occurrences.
4. **Abbreviations** — {nab} bilingual terms with a search box; see the next section.
5. **About** — four panels on scope, field definitions, data & reproduction, citation & license.

Eight sort options are available: year and ID in both directions, title, venue, affiliation and first author ascending; table headers also toggle direction. Within a year, the year sort compares month, day and ID: a larger ID is newer, so year-descending also puts larger IDs first. Cards and the table share one sort state, and table headers are clickable. The card badge and the table's second column both show `YYYY-MM` (year only when the month is unknown); each card can expand to reveal the full citation, authors, first affiliation, DOI and Zotero key.

* * *

## Phase-time structure taxonomy

{table_pt}

* * *

## Delay devices and circuits

All entries at the device and circuit layer, background items included (marked bg). The delay implementation is adjudicated by hand from the mechanism readable in the title and abstract, and only the stage where the delay is actually formed is recorded. Where the source does not disclose it the cell reads "to verify" — the journal name is never used as a proxy. Fields marked **†** are quoted from the title or abstract and have not been checked against the full text; entries without a dagger have been verified against the body text (`verified: full`). Delay ranges are the programmable spans declared in the source, with no processing beyond unit conversion.

{table_b}

Where the delay is formed determines how a family of work should be judged: devices by delay-bandwidth product and area efficiency, arrays by control dimensions, algorithms by training overhead. The table below groups entries by mechanism; a paper may appear in several groups.

{table_impl}

* * *

## Array architectures

RF front-end topologies for phase-time arrays: fully connected TTD, sparse TTD, subarray hybrids, joint phase-time (JPTA) and phase-only references. Antenna count, TTD count and RF chain count are filled only when the source states them explicitly.

{table_c}

* * *

## Beam training and rainbow beams

Frequency-direction mapping (rainbow beams) turns wideband beam squint from a defect into a resource: a single sweep covers the whole angle-frequency plane. This family is judged by training overhead, codebook structure and multi-user access.

{table_d}

* * *

## Precoding, squint mitigation and near field

Joint delay-phase precoding, beam-split suppression, and the range-angle coupling and beam defocusing that appear in wideband near-field scenarios.

{table_e}

* * *

## Sensing, localization and system theory

Sensing and ISAC work that exploits beam squint as a source of position information, together with system-level studies of capacity, bounds, waveforms and protocols.

{table_f}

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

The table below shares `data/abbr.json` with the site's Abbreviations section ({nab} entries).

{table_abbr}

* * *

## Full bibliography

{table_z}

* * *

## Scope and method

- **Scope**: devices, circuits, array architectures, signal processing and systems for phase-time array beamforming — delay elements and ICs, photonic and leaky-wave devices, hybrid beamforming architectures, beam-squint and beam-split mitigation, beam training and codebooks, delay-phase precoding, near-field wideband focusing, rainbow beams and frequency-direction mapping, sensing, localization and ISAC.
- **Data source**: entry metadata come from the maintainer's Zotero library (collection TTD), fetched by `tools/fetch_zotero.py`, normalized by `tools/build_data.py` and rendered by `tools/build_site.py`. Entries in `data/manual_additions.yml` are also normalized through the same cleaning, deduplication and numbering pipeline.
- **Deduplication**: where a work appears as preprint and formal paper, or as conference and journal version, only the formal one is kept, with priority journal > conference > preprint. **{nm}** duplicate groups were merged; details in `data/merges.csv`.
- **Verification level**: bibliographic fields are machine-checked for every entry. Metrics marked † come from the title or abstract and were not checked line by line; metrics without † come from the body text (`verified: full` in `data/pta.json`). Any remaining blank means the source does not disclose it or it has not been reviewed yet — `data/review.csv` lists the fields still to fill.
- **Excluded**: {nd} non-literature items (attachments, web snapshots) are not indexed.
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
@misc{{pta2026index,
  title  = {{Phase Time Array Beamforming: An Index}},
  author = {{Mo, Jianhua and {{SJTU Wireless AI Lab}}}},
  year   = {{2026}},
  note   = {{An index of phase-time array beamforming: delay devices,
            array architectures, precoding and rainbow-beam training}},
  url    = {{{url}}}
}}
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

© 2026 SJTU-WirelessAI-Lab · data current to {y1}-12
"""



def build_table_abbr(abbr, lang):
    """由 data/abbr.json 生成 README 缩写表；与站点术语区共用同一词表。"""
    if lang == "zh":
        head = ["| 缩写 / 术语 | 英文全称与中文释义 |", "|---|---|"]
        body = ["| %s | %s |" % (a["abbr"], a["zh"]) for a in abbr]
    else:
        head = ["| Abbreviation / term | Full form & Chinese gloss |", "|---|---|"]
        body = ["| %s | %s |" % (a["abbr"], a["en"]) for a in abbr]
    return "\n".join(head + body)

def main():
    # 缩写表是人工维护的静态词表，与 Zotero 数据无关；读不到时给空表，README 与站点都不报错。
    try:
        with open(ABBR, "r", encoding="utf-8") as fh:
            abbr = json.load(fh)
    except (OSError, ValueError):
        abbr = []
    d = load()
    R = d["records"]
    S = d["stats"]
    tax = d["taxonomy"]

    years = list(range(S["year_min"], S["year_max"] + 1))
    core = [r for r in R if r["scope"] == "core"]
    bg = [r for r in R if r["scope"] == "bg"]

    dev = [r for r in R if "device" in r["facets"]["layer"] or
           set(r["facets"]["function"]) & {"delay_circuit", "photonic_device", "hardware_sys"}]
    arr = [r for r in R if "array" in r["facets"]["layer"] or "architecture" in r["facets"]["function"]]
    tr = [r for r in R if set(r["facets"]["function"]) & {"beam_training", "rainbow"}]
    pr = [r for r in R if set(r["facets"]["function"]) & {"precoding", "squint_mitigation", "nearfield"}]
    se = [r for r in R if set(r["facets"]["function"]) & {"sensing", "fundamentals"}]

    common = dict(
        n=len(R), nc=len(core), nb=len(bg),
        y0=S["year_min"], y1=S["year_max"], ya=S["years_active"],
        vj=S["by_venue_type"].get("journal", 0),
        vc=S["by_venue_type"].get("conference", 0),
        vp=S["by_venue_type"].get("preprint", 0),
        ld=S["by_layer"].get("device", 0), la=S["by_layer"].get("array", 0),
        ll=S["by_layer"].get("algorithm", 0), ls=S["by_layer"].get("system", 0),
        nm=S["dedup_merged"], nd=S["dropped"], nab=len(abbr), url=REPO_URL, site=SITE_URL,
    )

    out = {}
    for lang, path, tpl in (("zh", README_ZH, TEMPLATE_ZH), ("en", README_EN, TEMPLATE_EN)):
        joiner = "、" if lang == "zh" else ", "
        ctx = dict(common)
        ctx.update(
            topv=joiner.join("%s(%d)" % (k, v) for k, v in list(S["top_venues"].items())[:6]),
            topa=joiner.join("%s(%d)" % (k, v) for k, v in list(S["top_authors"].items())[:6]),
            table_a=build_table_a(R, S, tax, lang, years),
            table_pt=build_table_pt(S, tax, lang),
            table_b=build_table_b(dev, tax, lang),
            table_impl=build_table_impl(dev, tax, lang),
            table_c=build_lit_table(arr, tax, lang, with_counts=True),
            table_d=build_lit_table(tr, tax, lang),
            table_e=build_lit_table(pr, tax, lang),
            table_f=build_lit_table(se, tax, lang),
            table_z=build_table_z(R, lang),
            table_abbr=build_table_abbr(abbr, lang),
        )
        md = tpl.format(**ctx)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(md)
        out[lang] = len(md)

    payload = {
        "meta": d["meta"],
        "taxonomy": d["taxonomy"],
        "stats": d["stats"],
        "records": [slim(r) for r in R],    }
    with open(DATAJS, "w", encoding="utf-8") as fh:
        fh.write("window.PTA_DATA = ")
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")
        fh.write("window.PTA_ABBR = ")
        json.dump(abbr, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    print("[ok] README.md %d chars, %d records" % (out["zh"], len(R)))
    print("[ok] README.en.md %d chars" % out["en"])
    print("[ok] assets/data.js %d KB" % (os.path.getsize(DATAJS) // 1024))


if __name__ == "__main__":
    main()
