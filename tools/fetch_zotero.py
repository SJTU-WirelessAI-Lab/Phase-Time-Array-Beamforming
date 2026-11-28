#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""fetch_zotero.py -- 抓取 TTD collection 的完整元数据。

两种数据源，按优先级自动选择：
  1. Zotero 本地 API（Zotero 7 设置中需勾选“允许本机其他应用访问”）
     http://localhost:23119/api/users/0/collections/<KEY>/items/top
  2. Zotero CSV 导出（文件 → 导出文库 → 格式 CSV，含子集信息请勾选“导出笔记”无关项）

用法：
  python tools/fetch_zotero.py                       # 默认走本地 API
  python tools/fetch_zotero.py --csv data/raw/zotero-TTD.csv
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

COLLECTION = "QI98LGJR"
BASE = "http://localhost:23119/api/users/0"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw")


def _get(url, timeout=60):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_api(collection=COLLECTION):
    items, start = [], 0
    while True:
        url = "%s/collections/%s/items/top?limit=100&start=%d&format=json" % (
            BASE, collection, start)
        page = _get(url)
        if not page:
            break
        items.extend(page)
        print("  page start=%d -> %d" % (start, len(page)))
        if len(page) < 100:
            break
        start += 100
    collections = _get("%s/collections?limit=100&format=json" % BASE)
    return items, collections


def fetch_csv(path):
    """把 Zotero CSV 导出转成与 API 相同的骨架。"""
    items = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            key = (row.get("Key") or "").strip()
            if not key:
                continue
            authors = [a.strip() for a in (row.get("Author") or "").split(";") if a.strip()]
            data = {
                "key": key,
                "itemType": (row.get("Item Type") or "").strip(),
                "title": (row.get("Title") or "").strip(),
                "creators": [{"name": a, "creatorType": "author"} for a in authors],
                "date": (row.get("Date") or "").strip(),
                "DOI": (row.get("DOI") or "").strip(),
                "url": (row.get("Url") or "").strip(),
                "abstractNote": (row.get("Abstract Note") or "").strip(),
                "extra": (row.get("Extra") or "").strip(),
                "publicationTitle": (row.get("Publication Title") or "").strip(),
                "proceedingsTitle": (row.get("Conference Name") or "").strip(),
                "collections": [],
            }
            items.append({"key": key, "data": data, "meta": {}})
    print("  csv rows -> %d" % len(items))
    return items, []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="Zotero CSV 导出路径（不给则用本地 API）")
    ap.add_argument("--collection", default=COLLECTION)
    ap.add_argument("--out", default=os.path.join(RAW, "zotero-items.json"))
    args = ap.parse_args()

    os.makedirs(RAW, exist_ok=True)
    if args.csv:
        print("[src] csv: %s" % args.csv)
        items, collections = fetch_csv(args.csv)
    else:
        print("[src] zotero local api: %s" % args.collection)
        try:
            items, collections = fetch_api(args.collection)
        except (urllib.error.URLError, OSError) as exc:
            sys.exit("[err] 本地 API 不可用(%s)。请在 Zotero 设置中允许本机应用访问，"
                     "或改用 --csv 指定导出文件。" % exc)

    payload = {"items": items,
               "collections": [{"key": c["key"], "name": c["data"]["name"],
                                "parent": c["data"].get("parentCollection", False)}
                               for c in collections]}
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    print("[ok] %d items, %d collections -> %s" % (len(items), len(collections), args.out))


if __name__ == "__main__":
    main()
