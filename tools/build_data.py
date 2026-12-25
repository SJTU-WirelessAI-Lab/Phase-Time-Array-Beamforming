#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""build_data.py -- 归一化 Zotero 元数据，产出 data/pta.json。

流程：清洗非文献条目 -> 去重合并 -> 按发表时间排序并分配稳定 ID -> 推断 facet -> 写盘
所有推断字段在 review.csv 中标出，便于人工回填；不做任何数值推算。
"""

import argparse
import collections
import datetime
import difflib
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(ROOT, "data", "raw", "zotero-items.json")
OUT = os.path.join(ROOT, "data", "pta.json")
REVIEW = os.path.join(ROOT, "data", "review.csv")
MERGES = os.path.join(ROOT, "data", "merges.csv")
LEGACY_IDS = os.path.join(ROOT, "data", "legacy_ids.json")
MANUAL_ADD = os.path.join(ROOT, "data", "manual_additions.yml")
SUMMARIES = os.path.join(ROOT, "data", "summaries.json")
PUBDATES = os.path.join(ROOT, "data", "pubdates.yml")
ZOTERO_KEY = re.compile(r"[A-Z0-9]{8}")

TYPE_RANK = {"journalArticle": 3, "conferencePaper": 2, "preprint": 1}
TYPE_NAME = {"journalArticle": "journal", "conferencePaper": "conference", "preprint": "preprint"}

VENUE_SHORT = {
    "IEEE Transactions on Wireless Communications": "IEEE TWC",
    "IEEE Transactions on Communications": "IEEE TCOM",
    "IEEE Transactions on Signal Processing": "IEEE TSP",
    "IEEE Journal on Selected Areas in Communications": "IEEE JSAC",
    "IEEE Journal of Solid-State Circuits": "IEEE JSSC",
    "IEEE Transactions on Circuits and Systems I: Regular Papers": "IEEE TCAS-I",
    "IEEE Transactions on Circuits and Systems II: Express Briefs": "IEEE TCAS-II",
    "IEEE Transactions on Microwave Theory and Techniques": "IEEE TMTT",
    "IEEE Transactions on Antennas and Propagation": "IEEE TAP",
    "IEEE Transactions on Terahertz Science and Technology": "IEEE TTHz",
    "IEEE Transactions on Vehicular Technology": "IEEE TVT",
    "IEEE Transactions on Broadcasting": "IEEE TBC",
    "IEEE Microwave Magazine": "IEEE Microwave Mag.",
    "IEEE Communications Magazine": "IEEE Commun. Mag.",
    "IEEE Wireless Communications Letters": "IEEE WCL",
    "IEEE Communications Letters": "IEEE CL",
    "IEEE Internet of Things Journal": "IEEE IoT-J",
    "IEEE Open Journal of the Communications Society": "IEEE OJ-COMS",
    "IEEE Signal Processing Magazine": "IEEE SPM",
    "IEEE Circuits and Systems Magazine": "IEEE CAS Mag.",
    "IEEE Access": "IEEE Access",
    "Proceedings of the IEEE": "Proc. IEEE",
    "npj Wireless Technology": "npj Wireless Technol.",
    "Nature Communications": "Nat. Commun.",
    "Nature": "Nature",
    "Optics Express": "Opt. Express",
    "Science China Information Sciences": "Sci. China Inf. Sci.",
    "IEEE Transactions on Emerging Topics in Computational Intelligence": "IEEE TETCI",
    "Transactions on Emerging Telecommunications Technologies": "ETT",
    "Wireless Personal Communications": "Wireless Pers. Commun.",
    "电子与信息学报": "电子与信息学报",
    "遥测遥控": "遥测遥控",
}

CONF_PATTERNS = [
    (r"GLOBECOM", "IEEE GLOBECOM"),
    (r"\bICC\b|International Conference on Communications", "IEEE ICC"),
    (r"WCNC", "IEEE WCNC"),
    (r"VTC", "IEEE VTC"),
    (r"Asilomar", "Asilomar"),
    (r"ICASSP", "IEEE ICASSP"),
    (r"SPAWC", "IEEE SPAWC"),
    (r"INFOCOM", "IEEE INFOCOM"),
    (r"MobiCom|Mobile Computing and Networking", "ACM MobiCom"),
    (r"SenSys|Embedded Network Sensor", "ACM SenSys"),
    (r"MobiHoc|Mobile Networks and Mobile Computing", "ACM MobiHoc"),
    (r"CICC", "IEEE CICC"),
    (r"RFIC|Radio Frequency Integrated Circuits", "IEEE RFIC"),
    (r"ISSCC|Solid- State Circuits Conference", "IEEE ISSCC"),
    (r"ESSCIRC", "IEEE ESSCIRC"),
    (r"RFTT|Radio Frequency Technology", "IEEE IMS-RFTT"),
    (r"EuCAP", "EuCAP"),
    (r"COMCAS", "IEEE COMCAS"),
    (r"ICNC|Computing, Networking and Communications", "IEEE ICNC"),
    (r"ICCC", "IEEE/CIC ICCC"),
    (r"JC&S|Joint Communications & Sensing", "IEEE JC&S"),
    (r"ICOIN", "IEEE ICOIN"),
    (r"iWEM", "IEEE iWEM"),
    (r"CAMA|Antenna Measurements", "IEEE CAMA"),
    (r"AUTEEE", "IEEE AUTEEE"),
    (r"ICVADV", "IEEE ICVADV"),
    (r"ACP/POEM|Asia Communications and Photonics", "ACP/POEM"),
    (r"IWCMC", "IEEE IWCMC"),
    (r"Metamaterials", "Metamaterials Congr."),
    (r"VLSI", "IEEE Symp. VLSI Circuits"),
]

SUP = {"1": "\u00b9", "2": "\u00b2", "3": "\u00b3"}


def load_taxonomy():
    with open(os.path.join(ROOT, "data", "taxonomy.yml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_overrides():
    p = os.path.join(ROOT, "data", "overrides.yml")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def load_manual_additions():
    """data/manual_additions.yml：不在 Zotero、但属于本索引范围的补录条目。

    条目结构与 Zotero 原始 item 对齐，`override` 与 overrides.yml 同义；
    内部 key 同样须为 8 位大写字母/数字，并在 legacy_ids.json 中分配稳定编号。
    """
    if not os.path.exists(MANUAL_ADD):
        return {}
    with open(MANUAL_ADD, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def load_summaries():
    """逐篇人工要点：键为 Zotero key，值为 {zh, en}；优先级高于模板生成。"""
    if not os.path.exists(SUMMARIES):
        return {}
    with open(SUMMARIES, encoding="utf-8") as fh:
        return json.load(fh) or {}


def validate_override_keys(overrides, filename):
    for key, rule in overrides.items():
        if not isinstance(key, str) or not ZOTERO_KEY.fullmatch(key):
            raise ValueError(f"{filename}: {key!r} 应使用 Zotero 条目 key")
        target = rule.get("merge_into")
        if target is not None and (not isinstance(target, str) or not ZOTERO_KEY.fullmatch(target)):
            raise ValueError(f"{filename}: {key} 的 merge_into 应使用 Zotero 条目 key")


def load_affiliations():
    """OpenAlex 缓存 + 人工核定 + 中文校名。

    三者分开存放：缓存（data/affiliations.json）随抓取整体重写，人工补录
    （data/affiliations_manual.yml）与中文校名（data/institutions_zh.yml）是长期资产，
    重抓不会覆盖。
    """
    cache = {}
    p = os.path.join(ROOT, "data", "affiliations.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            cache = json.load(fh)
    manual, zhmap, alias = {}, {}, {}
    p = os.path.join(ROOT, "data", "affiliations_manual.yml")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            manual = yaml.safe_load(fh) or {}
    p = os.path.join(ROOT, "data", "institutions_zh.yml")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            doc = yaml.safe_load(fh) or {}
        zhmap = doc.get("names") or {}
        alias = doc.get("alias") or {}
    return cache, manual, zhmap, alias


def norm_doi(v):
    if not v:
        return ""
    v = re.sub(r"^https?://(dx\.)?doi\.org/", "", str(v).strip(), flags=re.I)
    return re.sub(r"^doi:", "", v, flags=re.I).lower()



# OpenAlex 的部分机构名自带国别后缀（如 "Samsung (South Korea)"、"Phase Sensitive
# Innovations (United States)"）。国别另有 cc 字段负责显示，故展示名去掉这层后缀，
# 免得卡片上出现「（美国）（美国）」；但 name 原样保留，避免把华为(中国)与华为(加拿大)
# 之类的同名分支合并掉。
CC_EN = (r"United States|USA|U\.S\.|China|Taiwan|Hong Kong|Macao|Canada|Japan|"
         "South Korea|Korea|Germany|UK|United Kingdom|France|Italy|Netherlands|"
         "Belgium|Spain|Finland|India|Australia|Russia|Turkey|Israel|Iran|"
         "Saudi Arabia|Thailand|Vietnam|Singapore|Switzerland|Sweden")
RE_CC_EN = re.compile(r"\s*\(\s*(?:%s)\s*\)\s*$" % CC_EN, re.I)
CC_ZH = ("中国台湾|中国香港|中国澳门|中国|美国|日本|韩国|加拿大|德国|英国|法国|瑞士|"
         "荷兰|比利时|西班牙|芬兰|印度|澳大利亚|俄罗斯|土耳其|以色列|伊朗|"
         "沙特阿拉伯|泰国|越南|新加坡|意大利|瑞典")
RE_CC_ZH = re.compile(r"\s*[（(]\s*(?:%s)\s*[)）]\s*$" % CC_ZH)


def strip_country(name, zh=""):
    en = RE_CC_EN.sub("", name or "").strip()
    cn = RE_CC_ZH.sub("", zh or "").strip() if zh else ""
    return en, cn


def affiliations_for(rec, cache, manual, zhmap, alias, ccmap):
    """给一条记录装配单位列表：人工核定优先，其次 OpenAlex，再次原始串。"""
    rid = rec["id"]
    m = manual.get(rec["zotero_key"]) or {}
    src = "manual"
    raw_insts = list(m.get("insts") or [])
    if not raw_insts:
        src = "openalex"
        doi = norm_doi(rec.get("doi"))
        works = (cache.get("works") or {})
        w = works.get(doi) if doi else None
        if not (w and w.get("insts")):
            alt = (cache.get("by_record") or {}).get(rid)
            if alt and alt.get("insts"):
                w = alt
        raw_insts = list((w or {}).get("insts") or [])

    merged, order = {}, []
    for i in raw_insts:
        name = (i.get("name") or "").strip()
        if not name:
            continue
        canon = alias.get(name, name)
        if canon in merged:
            merged[canon]["n"] += i.get("n") or 1
            merged[canon]["first"] = merged[canon]["first"] or bool(i.get("first"))
            continue
        cc = (i.get("cc") or "").upper()
        merged[canon] = {
            "name": canon,
            "zh": zhmap.get(canon, ""),
            "cc": cc,
            "type": i.get("type") or "",
            "n": i.get("n") or 1,
            "first": bool(i.get("first")),
        }
        order.append(canon)

    out = [merged[c] for c in order]
    # 排序：首作者所在单位在前；同组内教学机构先于实验室/企业，再按参与作者数。
    out.sort(key=lambda x: (0 if x["first"] else 1, 0 if x["type"] == "education" else 1, -x["n"]))
    for x in out:
        c = ccmap.get(x["cc"]) or {}
        x["cc_zh"] = c.get("zh", "")
        x["cc_en"] = c.get("en", "")
        x["disp"], x["disp_zh"] = strip_country(x["name"], x["zh"])
        if not x["disp_zh"]:
            x["disp_zh"] = zhmap.get(x["disp"], "")

    return out, (m.get("source") or "")


def clean_text(s):
    if not s:
        return ""
    s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    s = re.sub(r"<sup>\s*([123])\s*</sup>", lambda m: SUP[m.group(1)], s)
    s = re.sub(r"<sub>\s*([0-9])\s*</sub>", lambda m: m.group(1), s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("\u2009", " ").replace("\xa0", " ")
    s = re.sub(r"\s+([\u00b2\u00b3])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_title(s):
    s = clean_text(s).lower()
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
    return re.sub(r"[^a-z0-9]", "", s)


def load_pubdates():
    """data/pubdates.yml：出版日期覆盖层，键为 Zotero key，值为 "YYYY-MM" 或 "YYYY-MM-DD"。

    用于 Zotero date 字段只到年份的条目：补齐月份后，T 编号才能在同一年内
    按时间先后排列。值为空字符串表示"月份确实不可考"，排序时置于当年末尾。
    """
    if not os.path.exists(PUBDATES):
        return {}
    with open(PUBDATES, encoding="utf-8") as fh:
        raw = yaml.safe_load(fh) or {}
    out = {}
    for key, val in raw.items():
        if not isinstance(key, str) or not ZOTERO_KEY.fullmatch(key):
            raise ValueError(f"pubdates.yml: {key!r} 应使用 Zotero 条目 key")
        if val in (None, ""):
            out[key] = None
            continue
        s = str(val).strip()
        m = re.match(r"^(\d{4})-(\d{1,2})(?:-(\d{1,2}))?$", s)
        if not m:
            raise ValueError(f"pubdates.yml: {key} 的日期 {val!r} 应为 YYYY-MM 或 YYYY-MM-DD")
        out[key] = (int(m.group(1)), int(m.group(2)), int(m.group(3) or 1))
    return out


MONTH_NAMES = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12,
    "一月": 1, "二月": 2, "三月": 3, "四月": 4, "五月": 5, "六月": 6,
    "七月": 7, "八月": 8, "九月": 9, "十月": 10, "十一月": 11, "十二月": 12,
}


def parse_date(meta, data):
    """尽量解析到日：支持 2024 / 2024-03 / 2024-03-15 / 3/2024 /
    "25 January 2025" / "十月 23, 2025" 等 Zotero 常见写法。

    返回 (year, month, day)，月份不可考时为 None（不猜测）。
    """
    cands = [meta.get("parsedDate"), data.get("date"), data.get("dateAdded")]

    def norm(y, m, d):
        # Zotero 的 parsedDate 用 0 表示未知：2024-00-00 即"仅知年份"
        m = int(m) if m and 1 <= int(m) <= 12 else None
        d = int(d) if d and 1 <= int(d) <= 31 else 1
        return y, m, d

    for raw in cands:
        if not raw:
            continue
        s = str(raw).strip()
        m = re.search(r"(19|20)\d{2}", s)
        if not m:
            continue
        year = int(m.group(0))

        d = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
        if d:
            return norm(year, d.group(2), d.group(3))
        d = re.match(r"^(\d{4})[-/\.](\d{1,2})$", s)
        if d:
            return norm(year, d.group(2), 1)
        d = re.match(r"^(\d{1,2})/(\d{4})$", s)
        if d:
            return norm(year, d.group(1), 1)
        d = re.match(r"^(\d{1,2})\s+([A-Za-z]+)\.?,?\s+(\d{4})$", s)
        if d and d.group(2).lower() in MONTH_NAMES:
            return norm(year, MONTH_NAMES[d.group(2).lower()], 1)
        # 中文年月日：十月 23, 2025 / 2025年10月23日
        d = re.match(r"^([一二三四五六七八九十]+月)\s*(\d{1,2})\s*[,，]\s*(\d{4})$", s)
        if d and d.group(1) in MONTH_NAMES:
            return norm(year, MONTH_NAMES[d.group(1)], d.group(2))
        d = re.match(r"^(\d{4})\s*年\s*(\d{1,2})\s*月(?:\s*(\d{1,2})\s*日)?$", s)
        if d:
            return norm(year, d.group(2), d.group(3) or 1)
        return norm(year, None, 1)
    return None, None, None


def venue_of(data):
    t = data.get("itemType")
    if t == "journalArticle":
        return clean_text(data.get("publicationTitle") or data.get("bookTitle") or "")
    if t == "conferencePaper":
        return clean_text(data.get("proceedingsTitle") or data.get("conferenceName") or "")
    if t == "preprint":
        return clean_text(data.get("repository") or data.get("publicationTitle") or "arXiv")
    return clean_text(data.get("publicationTitle") or data.get("proceedingsTitle") or "")


def venue_short_of(venue, vtype):
    if not venue:
        return "—"
    for full, short in VENUE_SHORT.items():
        if venue.strip().lower() == full.lower():
            return short
    if vtype == "conference":
        for pat, short in CONF_PATTERNS:
            if re.search(pat, venue, re.I):
                return short
    if vtype == "preprint":
        return "arXiv"
    for full, short in VENUE_SHORT.items():
        if full.lower() in venue.lower():
            return short
    return venue if len(venue) <= 28 else venue[:26] + "…"


def creators_of(data):
    out = []
    for c in data.get("creators", []) or []:
        if c.get("creatorType") not in (None, "author"):
            continue
        name = c.get("name") or ("%s %s" % (c.get("firstName", ""), c.get("lastName", ""))).strip()
        if name:
            out.append(re.sub(r"\s+", " ", name).strip())
    return out


def doi_of(data):
    d = (data.get("DOI") or "").strip()
    if d:
        return d
    m = re.search(r"arXiv:\s*([0-9]{4}\.[0-9]{4,5})", data.get("extra", "") or "", re.I)
    if m:
        return "10.48550/arXiv." + m.group(1)
    return ""


def band_class(v):
    """单值频段归类。边界与 taxonomy.yml 的 band 段一致：
    sub-6 < 7 GHz、厘米波 7–24、毫米波 24–100、sub-THz 100–300、THz ≥ 300。"""
    if v is None:
        return None
    if v < 7:
        return "sub6"
    if v < 24:
        return "cmwave"
    if v < 100:
        return "mmwave"
    if v < 300:
        return "subthz"
    return "thz"


FREQ_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(?:[-\u2013~]|\bto\b)?\s*(\d+(?:\.\d+)?)?\s*[-\u2013]?\s*(GHz|THz)",
    re.I)
DELAY_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(?:[-\u2013~]|\bto\b)?\s*(\d+(?:\.\d+)?)?\s*[-\s]?(ps|ns|\u00b5s|us)\b",
    re.I)
AREA_RE = re.compile(r"(\d+(?:\.\d+)?)\s*[-\s]?mm\s*(\u00b2|2|\^2)")
POWER_RE = re.compile(r"(\d+(?:\.\d+)?)\s*mW\b", re.I)
BIT_RE = re.compile(r"(\d+)\s*[-\s]?[Bb]it\b")


def extract_title_metrics(title):
    """只从题名逐字摘录数值，不做任何换算推断。返回 (metrics, 字段名列表)。"""
    m, auto = {}, []
    t = (title or "").replace("\u2009", " ")

    dm = DELAY_RE.search(t)
    if dm and "/mm" not in t[dm.end():dm.end() + 4]:
        unit = dm.group(3).lower()
        scale = {"ps": 1.0, "ns": 1e3, "\u00b5s": 1e6, "us": 1e6}[unit]
        lo = float(dm.group(1)) * scale
        hi = float(dm.group(2)) * scale if dm.group(2) else lo
        m["delay_min_ps"] = round(min(lo, hi), 1)
        m["delay_max_ps"] = round(max(lo, hi), 1)
        auto += ["delay_min_ps", "delay_max_ps"]

    fr = FREQ_RE.search(t)
    if fr:
        unit = fr.group(3).lower()
        mult = 1000.0 if unit == "thz" else 1.0
        lo = float(fr.group(1)) * mult
        hi = float(fr.group(2)) * mult if fr.group(2) else lo
        m["freq_lo_ghz"] = round(min(lo, hi), 2)
        m["freq_hi_ghz"] = round(max(lo, hi), 2)
        auto += ["freq_lo_ghz", "freq_hi_ghz"]

    am = AREA_RE.search(t)
    if am:
        m["area_mm2"] = float(am.group(1))
        auto.append("area_mm2")

    pm = POWER_RE.search(t)
    if pm:
        m["power_mw"] = float(pm.group(1))
        auto.append("power_mw")

    bm = BIT_RE.search(t)
    if bm:
        m["bits"] = int(bm.group(1))
        auto.append("bits")
    return m, auto


def _numeric_band(blob):
    vals = []
    for lo, hi, unit in FREQ_RE.findall(blob or ""):
        mult = 1000.0 if unit.lower() == "thz" else 1.0
        a = float(lo) * mult
        b = float(hi) * mult if hi else a
        vals.append((min(a, b), max(a, b)))
    if not vals:
        return None
    lo = min(v[0] for v in vals)
    hi = max(v[1] for v in vals)
    ca, cb = band_class(lo), band_class(hi)
    if ca is None:
        return None
    return ca if ca == cb else "multi"


def _keyword_band(blob, bkw):
    low = squeeze(blob)
    hits = []
    for cls, words in (bkw or {}).items():
        for w in words:
            if squeeze(w) in low:
                hits.append(cls)
                break
    hits = list(dict.fromkeys(hits))
    if not hits:
        return None
    return hits[0] if len(hits) == 1 else "multi"


def infer_band(title, abstract, tax=None):
    for blob in (title, abstract):
        b = _numeric_band(blob)
        if b:
            return b
    bkw = (tax or {}).get("band_keywords") or {}
    for blob in (title, abstract):
        b = _keyword_band(blob, bkw)
        if b:
            return b
    return "na"


def squeeze(text):
    """统一连字符、大小写与空白，便于关键词命中（delay-line == delay line）。"""
    s = (text or "").lower()
    s = re.sub(r"[-/\u2010-\u2015\u2212]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def hit(text, words):
    low = squeeze(text)
    return any(squeeze(w) in low for w in words)


PHASE_ONLY_KW = ["phase shifter", "phase shifting", "phased array", "phase only",
                 "analog beamforming", "phase shifter based"]


def infer_pt_mode(text, tax):
    for mode, words in (tax.get("pt_mode_keywords") or {}).items():
        if hit(text, words):
            return mode
    if hit(text, PHASE_ONLY_KW):
        return "phase_only"
    return "na"


def infer_delay_impl(text, tax):
    out = []
    for impl, words in (tax.get("delay_impl_keywords") or {}).items():
        if hit(text, words):
            out.append(impl)
    return out


STOPWORDS = set("""a an the for with of in on and or via to using based under over
from by at as is are be its their this that into toward towards new""".split())


def sig_tokens(title):
    toks = re.findall(r"[a-z0-9]+", clean_text(title).lower())
    return {t for t in toks if t not in STOPWORDS}


def content_differs(a, b):
    """两标题是否存在实质词元差异（如 3D 与非 3D、radar 与非 radar）。"""
    ta, tb = sig_tokens(a), sig_tokens(b)
    diff = (ta - tb) | (tb - ta)
    return bool(diff)


def _tax_label(tax, group, key, lang):
    v = (tax.get(group) or {}).get(key) or {}
    return v.get(lang) or v.get("zh") or v.get("en") or str(key)


def _summary_metrics(m, lang):
    """把已核指标压成短语，只列原文披露的量，不推测。"""
    m = m or {}
    out = []
    if m.get("delay_max_ps") is not None:
        s = "%g" % m["delay_max_ps"]
        out.append("最大延时 %s ps" % s if lang == "zh" else "delay up to %s ps" % s)
    elif m.get("delay_min_ps") is not None:
        s = "%g" % m["delay_min_ps"]
        out.append("最小延时 %s ps" % s if lang == "zh" else "delay from %s ps" % s)
    if m.get("res_ps") is not None:
        s = "%g" % m["res_ps"]
        out.append("步进 %s ps" % s if lang == "zh" else "resolution %s ps" % s)
    if m.get("bits") is not None:
        s = "%g" % m["bits"]
        out.append("%s bit" % s)
    if m.get("freq_lo_ghz") is not None or m.get("freq_hi_ghz") is not None:
        lo, hi = m.get("freq_lo_ghz"), m.get("freq_hi_ghz")
        s = ("%g–%g GHz" % (lo, hi)) if lo is not None and hi is not None else \
            ("%g GHz" % (hi if hi is not None else lo))
        out.append("工作于 %s" % s if lang == "zh" else "over %s" % s)
    if m.get("n_ant") is not None:
        s = "%g" % m["n_ant"]
        out.append("%s 阵元" % s if lang == "zh" else "%s elements" % s)
    if m.get("area_mm2") is not None:
        s = "%g" % m["area_mm2"]
        out.append("面积 %s mm²" % s if lang == "zh" else "area %s mm²" % s)
    if m.get("tech") or m.get("node_nm") is not None:
        t = str(m.get("tech") or ("%g nm" % m["node_nm"]))
        out.append(t)
    return out


def make_summary(rec, tax, lang):
    """由结构化标签与已核指标生成一句话要点；不是摘要原文。"""
    f = rec.get("facets") or {}
    def lab(group, key):
        return _tax_label(tax, group, key, lang) if key else ""

    band = lab("band", f.get("band")) if f.get("band") not in (None, "", "na") else ""
    if band:
        band = band.split(" / ")[0] if lang == "en" else band.split("/")[0]
    layers = [lab("layer", k) for k in (f.get("layer") or [])[:2]]
    funcs = [lab("function", k) for k in (f.get("function") or [])[:2]]
    pt = lab("pt_mode", f.get("pt_mode")) if f.get("pt_mode") not in (None, "", "na") else ""
    impls = [lab("delay_impl", k) for k in (f.get("delay_impl") or [])
             if k and k != "na"][:2]
    bits = _summary_metrics(rec.get("metrics"), lang)

    if lang == "zh":
        scope = []
        if band: scope.append(band + "频段")
        if layers: scope.append("、".join(layers) + "层")
        head = ("面向" + "".join(scope)) if scope else "本工作"
        parts = [head]
        if funcs: parts.append("聚焦" + "／".join(funcs))
        if pt: parts.append("采用" + pt + "架构")
        if impls: parts.append("以" + "／".join(impls) + "实现")
        if bits: parts.append("披露" + "、".join(bits))
        return "，".join(parts) + "。"

    head = "A %s study" % band if band else "This work"
    if layers: head += " at the %s level" % " / ".join(layers)
    parts = [head]
    if funcs: parts.append("on %s" % " / ".join(funcs))
    if pt: parts.append("using %s" % pt)
    if impls: parts.append("with %s" % " / ".join(impls))
    if bits: parts.append("reporting %s" % ", ".join(bits))
    return " ".join(parts) + "."


def build(args):
    tax = load_taxonomy()
    ovr = load_overrides()
    summaries = load_summaries()
    pubdates = load_pubdates()
    additions = load_manual_additions()
    for key, d in additions.items():
        if not isinstance(key, str) or not ZOTERO_KEY.fullmatch(key):
            raise ValueError(f"manual_additions.yml: {key!r} 应为 8 位大写字母/数字 key")
        if not isinstance(d, dict):
            raise ValueError(f"manual_additions.yml: {key} 应为映射")
        ovr[key] = d.get("override") or {}
    aff_cache, aff_manual, aff_zh, aff_alias = load_affiliations()
    validate_override_keys(ovr, "overrides.yml / manual_additions.yml")
    validate_override_keys(aff_manual, "affiliations_manual.yml")
    with open(LEGACY_IDS, encoding="utf-8") as fh:
        legacy_ids = json.load(fh)
    if (len(set(legacy_ids.values())) != len(legacy_ids)
            or any(not re.fullmatch(r"T[0-9]{3}", value) for value in legacy_ids.values())):
        raise ValueError("legacy_ids.json: 历史 ID 格式错误或重复")
    with open(args.raw, encoding="utf-8") as fh:
        payload = json.load(fh)
    raw_items = payload["items"]
    # 人工补录条目伪装成 Zotero item，并入同一条清洗/去重/编号流水线
    for key, d in additions.items():
        t = d.get("itemType")
        if t not in TYPE_RANK:
            raise ValueError(f"manual_additions.yml: {key} 的 itemType 不受支持: {t!r}")
        venue = str(d.get("venue") or "")
        raw_items.append({
            "key": key,
            "data": {
                "itemType": t,
                "title": str(d.get("title") or ""),
                "creators": [{"creatorType": "author", "name": a}
                             for a in (d.get("authors") or [])],
                "publicationTitle": venue if t == "journalArticle" else "",
                "proceedingsTitle": venue if t == "conferencePaper" else "",
                "date": str(d.get("date") or ""),
                "DOI": str(d.get("doi") or ""),
                "url": str(d.get("url") or ""),
                "abstractNote": str(d.get("abstract") or ""),
            },
            "meta": {"parsedDate": str(d.get("date") or "")},
        })
    dropped = []

    records = []
    seen_keys = set()
    for it in raw_items:
        d = it.get("data", {})
        t = d.get("itemType", "")
        if t not in TYPE_RANK:
            dropped.append({"key": it.get("key"), "why": "非文献条目(%s)" % t,
                            "title": clean_text(d.get("title"))[:90]})
            continue
        key = it["key"]
        if not ZOTERO_KEY.fullmatch(key) or key in seen_keys:
            raise ValueError(f"Zotero 条目 key 格式错误或重复: {key!r}")
        seen_keys.add(key)
        year, month, day = parse_date(it.get("meta", {}), d)
        if key in pubdates:
            # 覆盖层优先：Zotero 只到年份时补齐月份/日期，用于编号的时间排序
            fixed = pubdates[key]
            if fixed is None:
                month, day = None, 1
            else:
                py, pm, pd = fixed
                if year and py != year:
                    raise ValueError(
                        f"pubdates.yml: {key} 的年份 {py} 与 Zotero 的 {year} 不一致")
                year, month, day = py, pm, pd
        title = clean_text(d.get("title"))
        venue = venue_of(d)
        rec = {
            "zotero_key": key,
            "title": title,
            "authors": creators_of(d),
            "venue": venue or ("arXiv" if t == "preprint" else ""),
            "venue_short": venue_short_of(venue, TYPE_NAME.get(t, "other")),
            "venue_type": TYPE_NAME.get(t, "other"),
            "year": year,
            "month": month,
            "day": day,
            "doi": doi_of(d),
            "url": (d.get("url") or "").strip(),
            "abstract": clean_text(d.get("abstractNote")),
            "zotero_collections": list(d.get("collections") or []),
            "_rank": TYPE_RANK.get(t, 0),
        }
        records.append(rec)

    # ---- 去重：同 DOI 或标题相似度 >= 0.90 ----
    n = len(records)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    norms = [norm_title(r["title"]) for r in records]
    probable = []
    for i in range(n):
        for j in range(i + 1, n):
            if records[i]["doi"] and records[i]["doi"].lower() == records[j]["doi"].lower():
                union(i, j)
                continue
            if not norms[i] or not norms[j]:
                continue
            if abs(len(norms[i]) - len(norms[j])) > 40:
                continue
            r = difflib.SequenceMatcher(None, norms[i], norms[j]).ratio()
            # 自动合并仅限可判定的情形，避免把同一作者的两篇不同工作并成一条
            if r >= 0.99:
                if content_differs(records[i]["title"], records[j]["title"]):
                    probable.append((r, records[i], records[j]))
                else:
                    union(i, j)
            elif r >= 0.90 and "preprint" in (records[i]["venue_type"], records[j]["venue_type"]):
                union(i, j)
            elif r >= 0.82:
                probable.append((r, records[i], records[j]))

    clusters = collections.defaultdict(list)
    for i in range(n):
        clusters[find(i)].append(records[i])

    merged = []
    merge_rows = []
    for root, members in clusters.items():
        members.sort(key=lambda r: (r["_rank"], r["year"] or 0, r["month"] or 0), reverse=True)
        keep = dict(members[0])
        if len(members) > 1:
            keys = [m["zotero_key"] for m in members[1:]]
            keep["merged_from"] = keys
            merge_rows.append([keep["zotero_key"], keep["venue_short"], keep["year"],
                               ";".join(keys),
                               " | ".join(m["venue_short"] + " " + str(m["year"]) for m in members[1:])])
            for m in members[1:]:
                keep["zotero_collections"] = sorted(set(keep["zotero_collections"]) | set(m["zotero_collections"]))
                for extra_field in ("doi", "url"):
                    if not keep.get(extra_field) and m.get(extra_field):
                        keep[extra_field] = m[extra_field]
                keep["authors"] = keep["authors"] or m["authors"]
        merged.append(keep)

    # ---- 人工合并：overrides.yml 中显式声明 merge_into 的条目并入目标条 ----
    by_key = {r["zotero_key"]: r for r in merged}
    drop_keys = []
    for src_key, o in ovr.items():
        if not isinstance(o, dict) or "merge_into" not in o:
            continue
        tgt, src = by_key.get(o["merge_into"]), by_key.get(src_key)
        if not tgt or not src or tgt is src:
            print("[warn] merge_into 目标或源不存在: %s -> %s" % (src_key, o["merge_into"]))
            continue
        tgt["merged_from"] = list(tgt.get("merged_from") or []) + [src_key] + list(src.get("merged_from") or [])
        tgt["zotero_collections"] = sorted(set(tgt["zotero_collections"]) | set(src["zotero_collections"]))
        for f in ("doi", "url"):
            if not tgt.get(f) and src.get(f):
                tgt[f] = src[f]
        if not tgt["authors"]:
            tgt["authors"] = src["authors"]
        if not tgt.get("year") and src.get("year"):
            tgt["year"], tgt["month"] = src["year"], src.get("month")
            tgt["day"] = src.get("day") or 1
        drop_keys.append(src_key)
        merge_rows.append([tgt["zotero_key"], tgt["venue_short"], tgt["year"], src_key,
                           "manual: " + str(o.get("merge_note", "同一工作的另一版本"))])
    if drop_keys:
        merged = [r for r in merged if r["zotero_key"] not in drop_keys]
    kept = {r["zotero_key"] for r in merged}
    probable = [p for p in probable
                if p[1]["zotero_key"] in kept and p[2]["zotero_key"] in kept]

    # ---- 排序与编号 ----
    # 按 (年, 月, 日) 升序；月份不可考的条目排在当年末尾（month=13），
    # 不猜月份，避免"2024"被当成 2024-01 插到已知 1 月条目之前。
    def sort_key(r):
        y = r["year"] or 9999
        m = r["month"] or 13
        d = r["day"] or 1
        return (y, m, d, r["title"].lower())

    merged.sort(key=sort_key)

    col2name = {}
    for c in payload.get("collections", []):
        col2name[c["key"]] = c["name"]

    zmap = tax.get("zotero_map") or {}
    core_cols = set((tax.get("scope_rules") or {}).get("core_collections") or [])
    core_kw = (tax.get("scope_rules") or {}).get("core_keywords") or []

    final, review_rows = [], []
    for r in merged:
        key = r["zotero_key"]
        o = ovr.get(key) or {}
        if o.get("drop"):
            continue
        rid = legacy_ids.get(key, f"T-{key}")
        text = " ".join([r["title"], r["abstract"]])
        layers, funcs = set(), set()
        for ck in r["zotero_collections"]:
            m = zmap.get(ck)
            if not m:
                continue
            for v in m.get("layer") or []:
                layers.add(v)
            for v in m.get("function") or []:
                funcs.add(v)
        scope = "core" if (set(r["zotero_collections"]) & core_cols or hit(text, core_kw)) else "bg"
        if not layers:
            layers = {"system"} if scope == "bg" else {"algorithm"}
        if not funcs:
            funcs = {"fundamentals"}

        pt_mode = infer_pt_mode(text, tax)
        delay_impl = infer_delay_impl(text, tax)
        tmetrics, tauto = extract_title_metrics(r["title"])
        band = infer_band(r["title"], r["abstract"], tax)

        rec = {
            "id": rid,
            "zotero_key": r["zotero_key"],
            "merged_from": r.get("merged_from", []),
            "title": r["title"],
            "authors": r["authors"],
            "first_author": r["authors"][0] if r["authors"] else "",
            "first_affiliation": "",
            "venue": r["venue"],
            "venue_short": r["venue_short"],
            "venue_type": r["venue_type"],
            "year": r["year"],
            "month": r["month"],
            "day": r["day"],
            "sort_date": ("%04d-%02d-%02d" % (r["year"], r["month"], r["day"] or 1)
                          if r["month"] else "%04d" % (r["year"] or 0)),
            "doi": r["doi"],
            "url": r["url"],
            "abstract": r["abstract"],
            "scope": scope,
            "verified": "meta",
            "facets": {
                "layer": sorted(layers),
                "function": sorted(funcs),
                "pt_mode": pt_mode,
                "delay_impl": delay_impl,
                "band": band,
            },
            "metrics": dict(tmetrics),
            "metrics_auto": list(tauto),
            "summary_zh": "",
            "summary_en": "",
            "notes": "",
            "zotero_collections": [col2name.get(c, c) for c in r["zotero_collections"]],
        }

        # 人工覆盖层
        for k in ("scope", "title", "venue", "venue_short", "venue_type", "year",
                  "month", "doi", "url", "notes",
                  "summary_zh", "summary_en", "first_affiliation", "verified"):
            if k in o:
                rec[k] = o[k]
        if "facets" in o:
            rec["facets"].update(o["facets"])
        if "metrics" in o:
            rec["metrics"].update(o["metrics"])
            # 人工补录的指标同样未经全文逐项核对，一并计入待核清单（README 标 †）
            rec["metrics_auto"] = sorted(set(rec["metrics_auto"]) | set(o["metrics"]))
        if o.get("verified") == "full":
            # 已逐项核对全文的条目不再挂 †（含题名中抽取的指标）
            rec["metrics_auto"] = []
        elif o.get("facets") or o.get("metrics"):
            rec["verified"] = "meta"

        # 卡片要点：逐篇人工要点 > 人工覆盖层 > 已核中文按语 > 模板生成。
        sm = summaries.get(rec["zotero_key"]) or {}
        if sm.get("zh"):
            rec["summary_zh"] = sm["zh"]
        if sm.get("en"):
            rec["summary_en"] = sm["en"]

        # 不取摘要原文——摘要保留在数据里供检索，卡片只显示凝练要点。
        note = clean_text(rec.get("notes"))
        if not rec["summary_zh"]:
            rec["summary_zh"] = (note[:180] + "…") if len(note) > 180 else note
        if not rec["summary_zh"]:
            rec["summary_zh"] = make_summary(rec, tax, "zh")
        if not rec["summary_en"]:
            rec["summary_en"] = make_summary(rec, tax, "en")

        # manual_additions 可直接在 override.affiliations 写单位，优先级同人工核定
        aff_manual_eff = aff_manual
        if o.get("affiliations"):
            aff_manual_eff = dict(aff_manual)
            aff_manual_eff[rec["zotero_key"]] = {
                "source": "manual_additions.yml",
                "insts": o["affiliations"],
            }
        affs, aff_src = affiliations_for(rec, aff_cache, aff_manual_eff, aff_zh, aff_alias,
                                         tax.get("country") or {})
        rec["affiliations"] = affs
        rec["affil_source"] = aff_src if affs else ""
        if affs and not rec["first_affiliation"]:
            first = affs[0]
            rec["first_affiliation"] = first["name"]

        missing, inferred = [], []
        if not rec["year"]:
            missing.append("year")
        if not rec["doi"]:
            missing.append("doi")
        if not rec["venue"]:
            missing.append("venue")
        if not rec["first_author"]:
            missing.append("author")
        if rec["facets"]["pt_mode"] == "na":
            inferred.append("pt_mode?")
        if rec["facets"]["band"] == "na":
            inferred.append("band?")
        if (not rec["facets"]["delay_impl"] and rec["scope"] == "core"
                and "device" in rec["facets"]["layer"]):
            inferred.append("delay_impl?")
        if not affs:
            missing.append("affiliation")
        if not rec["month"]:
            missing.append("pub_month")
        review_rows.append([rid, r["zotero_key"], rec["venue_short"], rec["year"] or "",
                            ";".join(missing), ";".join(inferred), rec["title"][:80].strip()])

        final.append(rec)

    # ---- 统计 ----
    def tally(keyf):
        return dict(collections.Counter(keyf(x) for x in final).most_common())

    by_year = collections.Counter()
    for x in final:
        if x["year"]:
            by_year[x["year"]] += 1

    stats = {
        "count": len(final),
        "count_core": sum(1 for x in final if x["scope"] == "core"),
        "count_bg": sum(1 for x in final if x["scope"] == "bg"),
        "year_min": min([x["year"] for x in final if x["year"]] or [0]),
        "year_max": max([x["year"] for x in final if x["year"]] or [0]),
        "years_active": len(by_year),
        "by_year": dict(sorted(by_year.items())),
        "by_venue_type": tally(lambda x: x["venue_type"]),
        "by_layer": {},
        "by_function": {},
        "by_pt_mode": tally(lambda x: x["facets"]["pt_mode"]),
        "by_band": tally(lambda x: x["facets"]["band"]),
        "by_scope": tally(lambda x: x["scope"]),
        "top_venues": dict(collections.Counter(x["venue_short"] for x in final).most_common(12)),
        "top_authors": dict(collections.Counter(x["first_author"] for x in final if x["first_author"]).most_common(12)),
        "dedup_merged": len(merge_rows),
        "dropped": len(dropped),
    }
    for x in final:
        for l in x["facets"]["layer"]:
            stats["by_layer"][l] = stats["by_layer"].get(l, 0) + 1
        for f in x["facets"]["function"]:
            stats["by_function"][f] = stats["by_function"].get(f, 0) + 1

    out = {
        "meta": {
            "name_zh": tax["meta"]["name_zh"],
            "name_en": tax["meta"]["name_en"],
            "version": tax["meta"]["version"],
            "generated": datetime.date.today().isoformat(),
            "source": "Zotero collection TTD (QI98LGJR)",
            "unit_note": "「—」表示原文未披露或尚未核校，不做推算。",
        },
        "taxonomy": {k: v for k, v in tax.items()
                     if k in ("layer", "function", "pt_mode", "delay_impl", "band",
                              "scope", "country")},
        "stats": stats,
        "records": final,
    }

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)

    with open(REVIEW, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv_writer(fh)
        w.writerow(["id", "zotero_key", "venue_short", "year", "missing", "inferred", "title"])
        w.writerows(review_rows)

    with open(MERGES, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv_writer(fh)
        w.writerow(["kept_key", "kept_venue", "kept_year", "merged_keys", "merged_versions"])
        w.writerows(merge_rows)
        for ratio, a, b in probable[:40]:
            w.writerow(["PROBABLE? %.2f" % ratio, a["venue_short"], a["year"],
                        a["zotero_key"] + " vs " + b["zotero_key"],
                        a["title"][:60] + " || " + b["title"][:60]])

    print("[ok] records=%d core=%d bg=%d merged=%d dropped=%d"
          % (stats["count"], stats["count_core"], stats["count_bg"],
             stats["dedup_merged"], stats["dropped"]))
    print("[ok] years %s-%s | pt_mode=%s" % (stats["year_min"], stats["year_max"],
                                             list(stats["by_pt_mode"].items())))
    print("[ok] ->", OUT)
    if dropped:
        print("[warn] dropped %d non-literature items (see review.csv)" % len(dropped))


def csv_writer(fh):
    import csv
    return csv.writer(fh)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=RAW)
    build(ap.parse_args())
