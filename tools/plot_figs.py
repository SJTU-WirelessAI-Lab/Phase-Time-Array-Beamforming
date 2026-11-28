#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""plot_figs.py -- 由 data/pta.json 生成统计图到 assets/。

fig-cumulative.png  年度新增与累积条目
fig-structure.png   相时结构随年份的构成变化
"""

import collections
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "data", "pta.json")
OUT = os.path.join(ROOT, "assets")

INK = "#1a1a19"
INK2 = "#54534f"
GRID = "#e3e2dd"
BLUE = "#185fa5"
TEAL = "#0f6e56"

PT_ORDER = ["joint_phase_time", "ttd_only", "delay_phase", "quasi_ttd", "phase_only", "na"]
PT_LABEL = {"ttd_only": "纯时延阵", "joint_phase_time": "相时联合阵",
            "delay_phase": "时延-相位预编码", "quasi_ttd": "准真时延",
            "phase_only": "纯相移（对照）", "na": "不涉及"}
PT_COLOR = {"joint_phase_time": "#185fa5", "ttd_only": "#5dcaa5",
            "delay_phase": "#f0997b", "quasi_ttd": "#afA9ec",
            "phase_only": "#d3d1c7", "na": "#e8e7e2"}


def setup():
    plt.rcParams.update({
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC",
                            "Source Han Sans SC", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "font.size": 9,
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "text.color": INK,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })


def main():
    setup()
    with open(SRC, encoding="utf-8") as fh:
        d = json.load(fh)
    R = d["records"]
    years = list(range(d["stats"]["year_min"], d["stats"]["year_max"] + 1))

    per_year = collections.Counter(r["year"] for r in R if r["year"])
    new = [per_year.get(y, 0) for y in years]
    cum, acc = [], 0
    for v in new:
        acc += v
        cum.append(acc)

    # ---- 图1：年度新增与累积 ----
    fig, ax = plt.subplots(figsize=(8.0, 3.4), dpi=170)
    ax.bar(years, new, color="#cfe3f6", edgecolor="none", width=0.62, label="年度新增")
    ax.set_ylabel("年度新增（篇）")
    ax.set_ylim(0, max(new) * 1.35 + 1)
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))

    ax2 = ax.twinx()
    ax2.plot(years, cum, color=BLUE, linewidth=1.8, marker="o", markersize=3.5, label="累积")
    ax2.set_ylabel("累积（篇）")
    ax2.set_ylim(0, max(cum) * 1.12)
    ax2.spines["top"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=8)
    ax.set_title("相时阵波束赋形文献增长（%d–%d，共 %d 篇）" % (years[0], years[-1], len(R)),
                 loc="left", fontsize=10.5, color=INK, pad=10)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left", frameon=False, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig-cumulative.png"), bbox_inches="tight")
    plt.close(fig)

    # ---- 图2：相时结构构成 ----
    mat = {k: [0] * len(years) for k in PT_ORDER}
    for r in R:
        if r["year"] in years:
            mat[r["facets"]["pt_mode"]][years.index(r["year"])] += 1
    fig, ax = plt.subplots(figsize=(8.0, 3.4), dpi=170)
    bottom = [0] * len(years)
    for k in PT_ORDER:
        vals = mat[k]
        ax.bar(years, vals, bottom=bottom, color=PT_COLOR[k], edgecolor="white",
               linewidth=0.4, width=0.62, label=PT_LABEL[k])
        bottom = [b + v for b, v in zip(bottom, vals)]

    ax.set_ylabel("条目数（篇）")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=8)
    ax.set_title("按相时结构的年度构成", loc="left", fontsize=10.5, color=INK, pad=10)
    ax.legend(loc="upper left", frameon=False, fontsize=8, ncol=3, handlelength=1.2,
              columnspacing=1.1)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig-structure.png"), bbox_inches="tight")
    plt.close(fig)

    print("[ok] fig-cumulative.png (peak %d in %d)" % (max(new), years[new.index(max(new))]))
    print("[ok] fig-structure.png")


if __name__ == "__main__":
    main()
