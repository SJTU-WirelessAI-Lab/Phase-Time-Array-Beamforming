#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch author affiliations for every catalog record from OpenAlex.

Zotero does not carry affiliations, and Crossref coverage for IEEE conference
papers is patchy, so OpenAlex is used as the source.  Results are cached in
``data/affiliations.json`` keyed by DOI (plus record id for the few entries
without a DOI); ``build_data.py`` reads that file and never touches the network.

Usage::

    python tools/fetch_affiliations.py            # refresh everything
    python tools/fetch_affiliations.py --missing  # only records still without data
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CACHE = DATA / "affiliations.json"
MAILTO = "mojianhua@sjtu.edu.cn"
BASE = "https://api.openalex.org"

# OpenAlex returns "https://doi.org/10.1109/XYZ"; normalise both sides to the
# bare, lower-cased DOI so lookups are stable.
def norm_doi(v: str | None) -> str:
    if not v:
        return ""
    v = v.strip()
    v = re.sub(r"^https?://(dx\.)?doi\.org/", "", v, flags=re.I)
    v = re.sub(r"^doi:", "", v, flags=re.I)
    return v.lower()


def get(url: str, tries: int = 4) -> dict:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": f"PTA-index/1.0 (mailto:{MAILTO})"})
            with urllib.request.urlopen(req, timeout=45) as fh:
                return json.load(fh)
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503) and i + 1 < tries:
                time.sleep(2 * (i + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if i + 1 < tries:
                time.sleep(2 * (i + 1))
                continue
            raise
    raise RuntimeError("unreachable")


def collect(work: dict) -> dict:
    """Reduce an OpenAlex work to the affiliation facts the site needs."""
    authors = work.get("authorships") or []
    insts: list[dict] = []
    index: dict[str, dict] = {}
    for pos, au in enumerate(authors):
        raw = [s for s in (au.get("raw_affiliation_strings") or []) if s]
        for inst in au.get("institutions") or []:
            name = (inst.get("display_name") or "").strip()
            if not name:
                continue
            key = name.lower()
            if key in index:
                index[key]["n"] += 1
                if pos == 0:
                    index[key]["first"] = True
                continue
            rec = {
                "name": name,
                "cc": (inst.get("country_code") or "").upper(),
                "type": inst.get("type") or "",
                "n": 1,
                "first": pos == 0,
                # OpenAlex sometimes resolves an institution while leaving the
                # raw string empty; keep the first non-empty one for context.
                "raw": raw[0] if raw else "",
            }
            index[key] = rec
            insts.append(rec)

    first_raw = ""
    for au in authors:
        raws = [s for s in (au.get("raw_affiliation_strings") or []) if s]
        if raws:
            first_raw = raws[0].strip()
            break

    return {
        "title": work.get("title") or "",
        "year": work.get("publication_year"),
        "openalex": work.get("id"),
        "n_authors": len(authors),
        "insts": insts,
        "first_raw": first_raw,
    }


def fetch_by_doi(dois: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for i in range(0, len(dois), 40):
        chunk = dois[i : i + 40]
        flt = "doi:" + "|".join(chunk)
        url = f"{BASE}/works?filter={urllib.parse.quote(flt, safe=':|/')}&per-page=50&mailto={MAILTO}"
        page = get(url)
        for work in page.get("results", []):
            d = norm_doi(work.get("doi"))
            if d:
                out[d] = collect(work)
        print(f"  DOI batch {i // 40 + 1}: asked {len(chunk)}, got {len(page.get('results', []))}", flush=True)
        time.sleep(0.4)
    return out


def fetch_by_title(title: str, year: int | None) -> dict | None:
    q = re.sub(r"[^\w\s\-]", " ", title)
    q = re.sub(r"\s+", " ", q).strip()[:190]
    url = f"{BASE}/works?filter=title.search:{urllib.parse.quote(q)}&per-page=10&mailto={MAILTO}"
    try:
        page = get(url)
    except Exception as exc:  # noqa: BLE001 - network hiccup must not kill the run
        print(f"    title search failed: {exc}", flush=True)
        return None
    best, best_score = None, 0.0
    for work in page.get("results", []):
        cand = (work.get("title") or "").lower()
        score = difflib_ratio(cand, title.lower())
        if year and work.get("publication_year") and abs(work["publication_year"] - year) > 1:
            score -= 0.15
        if score > best_score:
            best, best_score = work, score
    if best is not None and best_score >= 0.92:
        res = collect(best)
        res["matched_by"] = "title"
        res["match_score"] = round(best_score, 3)
        return res
    return None


def difflib_ratio(a: str, b: str) -> float:
    import difflib

    return difflib.SequenceMatcher(None, a, b).ratio()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--missing", action="store_true", help="only refetch records absent from the cache")
    args = ap.parse_args()

    records = json.loads((DATA / "pta.json").read_text(encoding="utf-8"))["records"]
    old: dict = {}
    if CACHE.exists():
        old = json.loads(CACHE.read_text(encoding="utf-8"))
    works: dict[str, dict] = dict(old.get("works") or {})
    # Records the DOI lookup could not resolve (arXiv-only entries, Chinese
    # journals, pre-DOI conference papers) are keyed by catalog id instead.
    by_id: dict[str, dict] = dict(old.get("by_record") or old.get("without_doi") or {})

    dois = sorted({norm_doi(r.get("doi")) for r in records if r.get("doi")})
    if args.missing:
        dois = [d for d in dois if d not in works]
    print(f"records {len(records)} · DOIs {len(dois)}", flush=True)
    if dois:
        works.update(fetch_by_doi(dois))

    def resolved(rec: dict) -> dict | None:
        k = norm_doi(rec.get("doi"))
        w = works.get(k) if k else None
        if w and w.get("insts"):
            return w
        w2 = by_id.get(rec["id"])
        if w2 and w2.get("insts"):
            return w2
        return w or w2

    todo = [r for r in records if not (resolved(r) or {}).get("insts")]
    if args.missing:
        todo = [r for r in todo if r["id"] not in by_id]
    print(f"title-search fallback for {len(todo)} record(s)", flush=True)
    for r in todo:
        hit = fetch_by_title(r["title"], r.get("year"))
        if hit and hit.get("insts"):
            by_id[r["id"]] = hit
            print(f"  {r['id']} matched by title ({hit['match_score']}) → {hit['insts'][0]['name']}", flush=True)
        else:
            by_id[r["id"]] = hit or {"insts": [], "first_raw": "", "matched_by": "title", "match_score": 0}
            print(f"  {r['id']} no affiliation found", flush=True)
        time.sleep(0.4)

    payload = {
        "source": "OpenAlex works API",
        "generated": time.strftime("%Y-%m-%d"),
        "works": dict(sorted(works.items())),
        "by_record": dict(sorted(by_id.items())),
    }
    CACHE.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # Coverage report, so a thin result is visible instead of silent.
    hit = miss = empty = 0
    for r in records:
        w = resolved(r)
        if not w:
            miss += 1
        elif not w.get("insts"):
            empty += 1
        else:
            hit += 1
    print(f"cache → {CACHE.relative_to(ROOT)}")
    print(f"with institutions {hit} · matched but no institution {empty} · unmatched {miss}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
