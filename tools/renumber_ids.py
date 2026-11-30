#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按发表时间（年 → 月 → 日）重排 T 编号，并同步所有引用。

排序键与 tools/build_data.py 保持一致：月份不可考的条目排在当年末尾。
运行顺序：build_data.py → 本脚本 → build_data.py（后者按新编号落盘）→ build_site.py。
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def P(*p):
    return os.path.join(ROOT, *p)


def main():
    recs = json.load(open(P("data", "pta.json"), encoding="utf-8"))["records"]

    def key(r):
        return (r.get("year") or 9999,
                r.get("month") or 13,      # 未知月份 → 当年末尾
                r.get("day") or 1,
                (r.get("title") or "").lower())

    ordered = sorted(recs, key=key)
    old2new = {r["id"]: "T%03d" % (i + 1) for i, r in enumerate(ordered)}
    changed = sum(1 for k, v in old2new.items() if k != v)
    print("[ok] reordered: %d / %d ids changed" % (changed, len(ordered)))
    print("[ok] first:", [(r["id"], old2new[r["id"]], key(r)[:3]) for r in ordered[:4]])
    print("[ok] last: ", [(r["id"], old2new[r["id"]], key(r)[:3]) for r in ordered[-4:]])
    missing = [old2new[r["id"]] for r in ordered if not r.get("month")]
    print("[ok] month-unknown:", missing)

    # 1) legacy_ids.json
    lp = P("data", "legacy_ids.json")
    leg = json.load(open(lp, encoding="utf-8"))
    for k in list(leg):
        leg[k] = old2new.get(leg[k], leg[k])
    with open(lp, "w", encoding="utf-8") as fh:
        json.dump(leg, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    # 2) affiliations.json 的 by_record 键
    ap = P("data", "affiliations.json")
    aff = json.load(open(ap, encoding="utf-8"))
    aff["by_record"] = {old2new.get(k, k): v for k, v in (aff.get("by_record") or {}).items()}
    with open(ap, "w", encoding="utf-8") as fh:
        json.dump(aff, fh, ensure_ascii=False, indent=1)
        fh.write("\n")

    # 3) 文本中的编号引用（覆盖层注释、说明文档、模板）
    pat = re.compile(r"(?<!\d)T\d{3}(?!\d)")
    for rel in ["data/overrides.yml", "CLEANING.md", "tools/build_site.py", "data/schema.json"]:
        p = P(rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        n = pat.sub(lambda m: old2new.get(m.group(0), m.group(0)), s)
        if n != s:
            open(p, "w", encoding="utf-8").write(n)
            print("[ok] rewrote %s (%d refs)" % (rel, len(pat.findall(s))))

    with open(P(".workbuddy", "tmp", "id_map.json"), "w", encoding="utf-8") as fh:
        json.dump(old2new, fh, ensure_ascii=False, indent=2)
    print("[ok] mapping saved")


if __name__ == "__main__":
    main()
