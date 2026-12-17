# tools

数据流水线共四步，除第 1 步外都可离线重跑。

| 脚本 | 作用 | 输入 → 输出 |
|---|---|---|
| `fetch_zotero.py` | 从 Zotero 抓取 TTD 分类的完整元数据 | Zotero 本地 API 或 CSV → `data/raw/zotero-items.json` |
| `build_data.py` | 清洗、去重、分配稳定 ID、推断 facet | `data/raw/*` + `data/taxonomy.yml` + `data/overrides.yml` + `data/legacy_ids.json` → `data/pta.json`、`data/review.csv`、`data/merges.csv` |
| `build_site.py` | 生成 README 与前端数据 | `data/pta.json` + `data/abbr.json` → `README.md`、`README.en.md`、`assets/data.js`（含 `window.PTA_ABBR`） |
| `plot_figs.py` | 统计图 | `data/pta.json` → `assets/fig-*.png` |

```bash
python tools/fetch_zotero.py                 # 需 Zotero 运行且允许本机访问
python tools/fetch_zotero.py --csv x.csv     # 或改用 CSV 导出
python tools/build_data.py
python tools/build_site.py
python tools/plot_figs.py
```

依赖：`pyyaml`、`matplotlib`（绘图）、Python 3.10+。

约定：

- **不要手改 `README.md`**，它由 `build_site.py` 生成，下次重建会被覆盖。
- 修正自动推断一律写 `data/overrides.yml`，不要直接改 `data/pta.json`。
- `data/legacy_ids.json` 固定已发布的 ID。新条目使用 `T-<Zotero key>`，补录和排序时 ID 保持不变。
- `data/overrides.yml`、`data/affiliations_manual.yml` 的键和 `merge_into` 的目标均使用 Zotero 条目 key。
- 同一工作的多版本用 `merge_into` 声明，不要把条目删掉——删除会丢失可回溯性。
