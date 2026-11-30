(function () {
  "use strict";

  var DATA = window.PTA_DATA;
  if (!DATA) return;

  var R = DATA.records;
  var TAX = DATA.taxonomy || {};
  var S = DATA.stats || {};

  var state = { q: "", layer: null, pt: null, func: null, band: null, impl: null, scope: null, team: null, author: null, view: "card", sort: "year", dir: -1, limit: 48 };

  // 研究团队：按首作者单位归并。key 用 OpenAlex 原名（跨语言稳定），
  // 显示名取自数据里的 disp_zh / disp（与卡片单位行同源）。
  var TEAM = {};
  R.forEach(function (r) {
    var a = (r.affiliations || [])[0];
    if (!a || !a.name) return;
    TEAM[a.name] = { zh: a.disp_zh || a.zh || a.disp || a.name, en: a.disp || a.name };
  });
  function teamName(key) {
    var t = TEAM[key];
    return t ? (LANG === "zh" ? t.zh : t.en) : key;
  }

  // 作者名按原文拼接，先聚成去重清单，再按出现次数取高频者。
  var AUTHOR = [];
  (function () {
    var seen = {};
    R.forEach(function (r) {
      (r.authors || []).forEach(function (a) {
        var n = String(a || "").trim();
        if (n && !seen[n]) { seen[n] = 1; AUTHOR.push(n); }
      });
    });
  })();

  var $ = function (id) { return document.getElementById(id); };

  // ---------- 语言 ----------
  var I18N = {
    zh: {
      title: "相时阵波束赋形索引 · Phase Time Array Beamforming",
      desc: "相时阵（TTD / JPTA / 时延-相位预编码）波束赋形文献索引：器件、阵列架构、算法与系统。",
      brand_name: "相时阵波束赋形",
      brand_sub: "SJTU Wireless AI Lab",
      nav_catalog: "文献清单",
      sec_catalog: "文献清单",
      sec_catalog_p: "逐条给出发表时间、首作者、所在单位、层级、相时结构、实现方式与频段；支持搜索与多维筛选，可按单位追溯文献。",
      kicker: "SJTU Wireless AI Lab · 文献索引",
      h1: "相时阵波束赋形索引",
      subtitle: "Phase Time Array Beamforming: An Index",
      lede: "统一编号、四个正交维度，覆盖真时延器件与电路、阵列架构、波束训练与彩虹波束、时延-相位预编码、近场宽带赋形与感知定位。",
      search_ph: "搜索题名、作者、单位、出处、编号…（空格分隔多词）",
      view_card: "卡片",
      view_table: "表格",
      reset: "清除筛选",
      reset_all: "重置",
      sort_label: "排序",
      sort_year_desc: "年份（新→旧）",
      sort_year_asc: "年份（旧→新）",
      sort_id_asc: "编号（升序）",
      sort_id_desc: "编号（降序）",
      sort_title_asc: "题名（A→Z）",
      sort_venue_asc: "出处（A→Z）",
      sort_affil_asc: "单位（A→Z）",
      sort_author_asc: "首作者（A→Z）",
      more: "显示更多",
      more_left: "显示更多（还剩 {n} 条）",
      count: "共 {n} 条",
      count_partial: "共 {n} 条（全库 {m}）",
      empty: "没有符合当前筛选的条目。",
      st_total: "条目总数",
      st_core: "核心",
      st_years: "年份跨度",
      st_journal: "期刊",
      st_conf: "会议",
      f_layer: "层级",
      f_pt: "相时结构",
      f_func: "功能",
      f_impl: "实现方式",
      f_band: "频段",
      f_scope: "范围",
      f_team: "单位",
      f_author: "作者",
      facet_more: "更多 +{n}",
      facet_less: "收起",
      scope_core: "核心",
      scope_bg: "背景",
      tag_bg: "背景",
      m_delay: "延时",
      m_area: "面积",
      m_power: "功耗",
      c_id: "编号",
      c_year: "年月",
      c_title: "题名",
      c_author: "首作者",
      c_affil: "单位",
      c_venue: "出处",
      c_pt: "相时结构",
      c_impl: "实现方式",
      c_band: "频段",
      lbl_affil: "单位",
      lbl_summary: "要点",
      lbl_link: "论文链接",
      no_link: "暂无公开链接",
      affil_more: "等 {n} 个单位",
      tbd: "待核",
      cite: "<strong>引用</strong>　Mo, Jianhua &amp; SJTU Wireless AI Lab, <em>Phase Time Array Beamforming: An Index</em> (2026).",
      meta: "数据 CC BY 4.0 · 站点代码 MIT · 标 † 的指标取自论文题名，待与全文核对；“—” 表示原文未披露或尚未核校。"
    },
    en: {
      title: "Phase Time Array Beamforming: An Index · 相时阵波束赋形索引",
      desc: "An index of phase-time array beamforming (TTD / JPTA / delay-phase precoding): devices, array architectures, algorithms and systems.",
      brand_name: "Phase-Time Array Beamforming",
      brand_sub: "SJTU Wireless AI Lab",
      nav_catalog: "Catalog",
      sec_catalog: "Literature index",
      sec_catalog_p: "Each entry records publication date, first author, affiliation, layer, structure, delay implementation and band. Search and filter across dimensions, including by affiliation.",
      kicker: "SJTU Wireless AI Lab · Literature index",
      h1: "Phase Time Array Beamforming",
      subtitle: "An Index · 相时阵波束赋形索引",
      lede: "One identifier per work, four orthogonal facets, covering true-time-delay devices and circuits, array architectures, beam training and rainbow beams, delay-phase precoding, near-field wideband focusing and sensing/localization.",
      search_ph: "Search title, author, affiliation, venue, ID… (space-separated terms)",
      view_card: "Cards",
      view_table: "Table",
      reset: "Clear filters",
      reset_all: "Reset",
      sort_label: "Sort",
      sort_year_desc: "Year (newest first)",
      sort_year_asc: "Year (oldest first)",
      sort_id_asc: "ID (ascending)",
      sort_id_desc: "ID (descending)",
      sort_title_asc: "Title (A–Z)",
      sort_venue_asc: "Venue (A–Z)",
      sort_affil_asc: "Affiliation (A–Z)",
      sort_author_asc: "First author (A–Z)",
      more: "Show more",
      more_left: "Show more ({n} left)",
      count: "{n} entries",
      count_partial: "{n} entries (of {m} in total)",
      empty: "No entry matches the current filters.",
      st_total: "Entries",
      st_core: "Core",
      st_years: "Years",
      st_journal: "Journals",
      st_conf: "Conferences",
      f_layer: "Layer",
      f_pt: "Structure",
      f_func: "Function",
      f_impl: "Implementation",
      f_band: "Band",
      f_scope: "Scope",
      f_team: "Affiliation",
      f_author: "Author",
      facet_more: "more +{n}",
      facet_less: "less",
      scope_core: "Core",
      scope_bg: "Background",
      tag_bg: "bg",
      m_delay: "Delay",
      m_area: "Area",
      m_power: "Power",
      c_id: "ID",
      c_year: "Date",
      c_title: "Title",
      c_author: "First author",
      c_affil: "Affiliation",
      c_venue: "Venue",
      c_pt: "Structure",
      c_impl: "Implementation",
      c_band: "Band",
      lbl_affil: "Affiliation",
      lbl_summary: "Highlights",
      lbl_link: "Paper",
      no_link: "No public link",
      affil_more: "+{n} more",
      tbd: "to verify",
      cite: "<strong>Cite</strong>　Mo, Jianhua &amp; SJTU Wireless AI Lab, <em>Phase Time Array Beamforming: An Index</em> (2026).",
      meta: "Data CC BY 4.0 · site code MIT · metrics marked † are quoted from titles and await full-text checks; “—” means not disclosed by the source or not yet reviewed."
    }
  };

  var LANG = "zh";
  function T(k) {
    return (I18N[LANG] && I18N[LANG][k]) || I18N.zh[k] || k;
  }

  function detectLang() {
    try {
      var q = new URLSearchParams(location.search).get("lang");
      if (q === "zh" || q === "en") return q;
      var saved = localStorage.getItem("pta-lang");
      if (saved === "zh" || saved === "en") return saved;
      var nav = (navigator.language || "zh").toLowerCase();
      return nav.indexOf("zh") === 0 ? "zh" : "en";
    } catch (e) { return "zh"; }
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function num(v, nd) {
    if (v == null || v === "") return "—";
    var f = Number(v);
    if (!isFinite(f)) return esc(v);
    if (f === Math.round(f)) return String(Math.round(f));
    return f.toFixed(nd == null ? 1 : nd).replace(/0+$/, "").replace(/\.$/, "");
  }

  function delayStr(m) {
    var lo = m.delay_min_ps, hi = m.delay_max_ps;
    if (lo == null && hi == null) return null;
    if (lo == null) lo = hi;
    if (hi == null) hi = lo;
    var unit = "ps", a = lo, b = hi;
    if (hi >= 1000) { unit = "ns"; a = lo / 1000; b = hi / 1000; }
    return (Math.abs(a - b) < 1e-9 ? num(a, 2) : num(a, 2) + "–" + num(b, 2)) + " " + unit;
  }

  function freqStr(m) {
    var lo = m.freq_lo_ghz, hi = m.freq_hi_ghz;
    if (lo == null && hi == null) return null;
    if (lo == null) lo = hi;
    if (hi == null) hi = lo;
    return (Math.abs(lo - hi) < 1e-9 ? num(lo, 2) : num(lo, 2) + "–" + num(hi, 2)) + " GHz";
  }

  function label(group, key) {
    var t = TAX[group] && TAX[group][key];
    if (!t) return key;
    return t[LANG] || t.zh || key;
  }

  function implStr(r) {
    var v = (r.facets && r.facets.delay_impl) || [];
    if (!v.length) return r.scope === "core" ? esc(T("tbd")) : "—";
    return v.map(function (k) { return esc(label("delay_impl", k)); }).join(" + ");
  }

  function authorStr(r) {
    var a = r.authors || [];
    if (!a.length) return "—";
    return esc(a[0]) + (a.length > 2 ? " et al." : (a.length === 2 ? " &amp; " + esc(a[1]) : ""));
  }

  // 单位：中文界面优先用中文校名（data/institutions_zh.yml），缺译名时回退原名。
  var AFF_LIMIT = 2;
  function affName(a) {
    if (LANG === "zh") return a.disp_zh || a.zh || a.disp || a.name;
    return a.disp || a.name;
  }

  // 排序键：年份取数值，其余取当前语言下的显示文本（忽略大小写）
  function sortVal(r, key) {
    if (key === "year") return Number(r.year || 0);
    if (key === "title") return String(r.title || "").toLowerCase();
    if (key === "venue") return String(r.venue_short || "").toLowerCase();
    if (key === "affil") {
      var a = (r.affiliations || [])[0];
      return a ? String(affName(a)).toLowerCase() : "";
    }
    if (key === "first_author") return String((r.authors || [])[0] || "").toLowerCase();
    return String(r.id || "").toLowerCase();
  }

  // 下拉框与表格表头共用同一状态，切换后始终同步
  function syncSort() {
    var sel = $("sort");
    if (!sel) return;
    var v = state.sort + "_" + (state.dir === -1 ? "desc" : "asc");
    if (Array.prototype.some.call(sel.options, function (o) { return o.value === v; })) sel.value = v;
  }

  // 表格里只放首单位，多单位补计数——列宽有限，全名单交给卡片与 tooltip。
  function affilCell(r) {
    var list = r.affiliations || [];
    if (!list.length) return "—";
    var a = list[0];
    var cc = LANG === "zh" ? a.cc_zh : a.cc_en;
    var s = esc(affName(a)) + (cc ? '<span class="cc">' + esc(cc) + "</span>" : "");
    if (list.length > 1) {
      s += '<span class="more">' + esc(T("affil_more").replace("{n}", list.length)) + "</span>";
    }
    return s;
  }

  function affilHTML(r) {
    var list = r.affiliations || [];
    if (!list.length) return "";
    var shown = list.slice(0, AFF_LIMIT).map(function (a) {
      var cc = LANG === "zh" ? a.cc_zh : a.cc_en;
      return esc(affName(a)) + (cc ? '<span class="cc">' + esc(cc) + "</span>" : "");
    }).join('<span class="sep">·</span>');
    var rest = list.length - AFF_LIMIT;
    // 中文「等 N 个单位」的 N 是总数，英文的 "+N more" 是未列出的数量
    var n = LANG === "zh" ? list.length : rest;
    var sepBefore = LANG === "zh" ? "" : '<span class="sep">·</span>';
    var more = rest > 0
      ? sepBefore + '<span class="more">' + esc(T("affil_more").replace("{n}", n)) + "</span>"
      : "";
    var full = list.map(function (a) {
      var cc = LANG === "zh" ? a.cc_zh : a.cc_en;
      return affName(a) + (cc ? "（" + cc + "）" : "");
    }).join("；");
    return '<p class="affil" title="' + esc(full) + '"><span class="lbl">' +
      esc(T("lbl_affil")) + "</span>" + shown + more + "</p>";
  }

  function hrefOf(r) {
    var u = String(r.url || "").trim();
    if (/^https?:\/\//i.test(u)) return u;
    if (r.doi) return "https://doi.org/" + String(r.doi).trim();
    return null;
  }

  // ---------- 语言切换 ----------
  function applyLang() {
    document.documentElement.lang = LANG === "zh" ? "zh-CN" : "en";
    document.title = T("title");
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute("content", T("desc"));

    Array.prototype.forEach.call(document.querySelectorAll("[data-i18n]"), function (el) {
      var k = el.getAttribute("data-i18n");
      if (k === "cite") { el.innerHTML = T("cite"); return; }
      el.textContent = T(k);
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-i18n-ph]"), function (el) {
      el.setAttribute("placeholder", T(el.getAttribute("data-i18n-ph")));
    });
    Array.prototype.forEach.call(document.querySelectorAll(".langtoggle button"), function (b) {
      var on = b.getAttribute("data-lang") === LANG;
      b.classList.toggle("on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    renderStats();
    renderFacets();
    render();
  }

  function setLang(l) {
    if (l !== "zh" && l !== "en") return;
    LANG = l;
    try { localStorage.setItem("pta-lang", l); } catch (e) {}
    applyLang();
  }

  // ---------- 头部统计 ----------
  function renderStats() {
    var years = R.map(function (r) { return r.year; }).filter(Boolean);
    var items = [
      [S.count || R.length, T("st_total")],
      [S.count_core || 0, T("st_core")],
      [(Math.min.apply(null, years) || "") + "–" + (Math.max.apply(null, years) || ""), T("st_years")],
      [(S.by_venue_type && S.by_venue_type.journal) || 0, T("st_journal")],
      [(S.by_venue_type && S.by_venue_type.conference) || 0, T("st_conf")]
    ];
    $("stats").innerHTML = items.map(function (it) {
      return "<li><b>" + esc(it[0]) + "</b><span>" + esc(it[1]) + "</span></li>";
    }).join("");
  }

  // ---------- 筛选项 ----------
  function countBy(group, key) {
    return R.filter(function (r) {
      var f = r.facets || {};
      if (group === "layer" || group === "function" || group === "delay_impl") return (f[group] || []).indexOf(key) >= 0;
      if (group === "scope") return r.scope === key;
      if (group === "team") return !!((r.affiliations || [])[0]) && r.affiliations[0].name === key;
      if (group === "author") return (r.authors || []).indexOf(key) >= 0;
      return f[group] === key;
    }).length;
  }

  var FACETS = [
    ["layer", "f_layer"], ["pt_mode", "f_pt"], ["function", "f_func"],
    ["delay_impl", "f_impl"], ["band", "f_band"], ["scope", "f_scope"],
    ["team", "f_team"], ["author", "f_author"]
  ];
  // 团队与作者取值多，单行超过此数即折叠，避免筛选区过长。
  // 作者只列撰写 >=3 篇相关工作的高频作者，避免把一次性作者铺满整屏。
  var FACET_MAX = 10;
  var AUTHOR_MIN = 3;
  var EXPANDED = {};

  function renderFacets() {
    var html = FACETS.map(function (pair) {
      var group = pair[0], labelKey = pair[1];
      var dict = TAX[group] || {};
      var keys = [];
      if (group === "scope") {
        keys = ["core", "bg"];
      } else if (group === "team" || group === "author") {
        // 团队/作者取值来自数据本身，按出现次数降序；已选中的即使被折叠也保留可见。
        var pool = group === "team" ? Object.keys(TEAM) : AUTHOR;
        pool.forEach(function (k) {
          var n = countBy(group, k);
          if (n > 0 && (group !== "author" || n >= AUTHOR_MIN)) keys.push(k);
        });
        keys.sort(function (a, b) {
          var d = countBy(group, b) - countBy(group, a);
          return d || String(a).localeCompare(String(b));
        });
      } else {
        Object.keys(dict).forEach(function (k) {
          if (countBy(group, k) > 0) keys.push(k);
        });
        keys.sort(function (a, b) { return countBy(group, b) - countBy(group, a); });
      }
      var cur = currentOf(group);
      var folded = (group === "team" || group === "author") &&
        keys.length > FACET_MAX && !EXPANDED[group];
      var shown = folded ? keys.slice(0, FACET_MAX) : keys;
      if (cur && shown.indexOf(cur) < 0) shown = [cur].concat(shown);
      var chips = shown.map(function (k) {
        var nm = group === "scope"
          ? (k === "core" ? T("scope_core") : T("scope_bg"))
          : (group === "team" ? teamName(k) : (group === "author" ? k : label(group, k)));
        var on = cur === k ? " on" : "";
        return '<button class="chip' + on + '" data-group="' + group + '" data-key="' + esc(k) + '">' +
          esc(nm) + "<i>" + countBy(group, k) + "</i></button>";
      }).join("");
      if ((group === "team" || group === "author") && keys.length > FACET_MAX) {
        chips += '<button class="chip chip-more" data-more="' + group + '">' +
          esc(EXPANDED[group] ? T("facet_less") : T("facet_more").replace("{n}", keys.length - FACET_MAX)) + "</button>";
      }
      return '<div class="frow"><span class="flabel">' + esc(T(labelKey)) + "</span>" + chips + "</div>";
    }).join("");
    $("facets").innerHTML = html;
  }

  function currentOf(group) {
    if (group === "pt_mode") return state.pt;
    if (group === "function") return state.func;
    if (group === "delay_impl") return state.impl;
    if (group === "scope") return state.scope;
    return state[group];
  }

  function setFacet(group, key) {
    if (group === "pt_mode") state.pt = state.pt === key ? null : key;
    else if (group === "function") state.func = state.func === key ? null : key;
    else if (group === "delay_impl") state.impl = state.impl === key ? null : key;
    else if (group === "scope") state.scope = state.scope === key ? null : key;
    else if (group === "team") state.team = state.team === key ? null : key;
    else if (group === "author") state.author = state.author === key ? null : key;
    else state[group] = state[group] === key ? null : key;
    state.limit = 48;
    renderFacets();
    render();
  }

  // ---------- 过滤 ----------
  function match(r) {
    if (state.layer && (r.facets.layer || []).indexOf(state.layer) < 0) return false;
    if (state.pt && r.facets.pt_mode !== state.pt) return false;
    if (state.func && (r.facets.function || []).indexOf(state.func) < 0) return false;
    if (state.band && r.facets.band !== state.band) return false;
    if (state.impl && (r.facets.delay_impl || []).indexOf(state.impl) < 0) return false;
    if (state.scope && r.scope !== state.scope) return false;
    if (state.team && (!r.affiliations || !r.affiliations[0] || r.affiliations[0].name !== state.team)) return false;
    if (state.author && (r.authors || []).indexOf(state.author) < 0) return false;
    if (state.q) {
      var aff = (r.affiliations || []).map(function (a) {
        return [a.name, a.disp || "", a.zh || "", a.disp_zh || "", a.cc_zh || "", a.cc_en || ""].join(" ");
      }).join(" ");
      var hay = [r.id, r.title, r.venue, r.venue_short, (r.authors || []).join(" "),
        aff, r.abstract_snip || "", r.doi || ""].join(" ").toLowerCase();
      var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
      for (var i = 0; i < terms.length; i++) {
        if (hay.indexOf(terms[i]) < 0) return false;
      }
    }
    return true;
  }

  // 年内细排：编号与发表时间同向（T001 最旧、编号越大越新），
  // 故按「年」排序时，同年内先按月日、再按编号，方向与该列保持一致——
  // 「年份（新→旧）」下同年里编号大的（更新的）排前面。
  function monthKey(r) {
    var m = Number(r.month) || 13;   // 月份不可考 → 按惯例排到当年末尾
    var d = Number(r.day) || 1;
    return (m < 10 ? "0" + m : "" + m) + "-" + (d < 10 ? "0" + d : "" + d);
  }
  function idNum(r) { return parseInt(String(r.id).replace(/\D/g, ""), 10) || 0; }

  function filtered() {
    var list = R.filter(match);
    var key = state.sort;
    if (!key) return list;
    list.sort(function (a, b) {
      var va = sortVal(a, key), vb = sortVal(b, key);
      if (va !== vb) return (va > vb ? 1 : -1) * state.dir;
      if (key === "year") {
        var ka = monthKey(a), kb = monthKey(b);
        if (ka !== kb) return (ka > kb ? 1 : -1) * state.dir;
        var ia = idNum(a), ib = idNum(b);
        if (ia !== ib) return (ia > ib ? 1 : -1) * state.dir;
        return 0;
      }
      // 其他列同值按编号升序兜底，保证排序稳定
      return a.id < b.id ? -1 : (a.id > b.id ? 1 : 0);
    });
    return list;
  }

  // ---------- 卡片 ----------
  // 年月文本：YYYY-MM；月份不可考时只给年份，不猜 1 月。卡片徽标与表格列共用。
  function ymText(r) {
    var y = r.year ? String(r.year) : "";
    var mi = Number(r.month) || 0;
    if (!y) return "—";
    return mi ? y + "-" + (mi < 10 ? "0" + mi : "" + mi) : y;
  }

  function ymBadge(r) {
    var txt = ymText(r);
    var mi = Number(r.month) || 0;
    var di = Number(r.day) || 0;
    // 完整到日的日期只放进 title；月份未知时连日期一起不猜
    var tip = mi ? txt + (di ? "-" + (di < 10 ? "0" + di : "" + di) : "") : txt;
    return '<span class="ym" title="' + esc(tip) + '">' + esc(txt) + "</span>";
  }

  function cardHTML(r) {
    var h = hrefOf(r);
    var ptTag = '<span class="tag pt">' + esc(label("pt_mode", r.facets.pt_mode)) + "</span>";
    var tags = (r.facets.function || []).slice(0, 3).map(function (f) {
      return '<span class="tag">' + esc(label("function", f)) + "</span>";
    }).join("");
    var band = r.facets.band && r.facets.band !== "na"
      ? '<span class="tag">' + esc(label("band", r.facets.band)) + "</span>" : "";
    var bgTag = r.scope === "bg" ? '<span class="tag bg">' + esc(T("tag_bg")) + "</span>" : "";
    var m = r.metrics || {};
    var bits = [];
    var d = delayStr(m); if (d) bits.push(T("m_delay") + " " + d);
    var fq = freqStr(m); if (fq) bits.push(fq);
    if (m.area_mm2 != null) bits.push(T("m_area") + " " + num(m.area_mm2, 3) + " mm²");
    if (m.power_mw != null) bits.push(T("m_power") + " " + num(m.power_mw, 1) + " mW");
    if (m.bits != null) bits.push(num(m.bits, 0) + " bit");
    var metricLine = bits.length ? '<p class="metrics">' + esc(bits.join(" · ")) + "</p>" : "";
    var sum = LANG === "zh" ? (r.summary_zh || r.summary_en) : (r.summary_en || r.summary_zh);
    var sumLine = sum
      ? '<p class="summary"><span class="lbl">' + esc(T("lbl_summary")) + "</span>" + esc(sum) + "</p>"
      : "";
    var linkLine = h
      ? '<p class="paperlink"><a href="' + esc(h) + '" target="_blank" rel="noopener">' +
        esc(T("lbl_link")) + ' ↗</a>' + (r.doi ? '<span class="doi">' + esc(r.doi) + "</span>" : "") + "</p>"
      : '<p class="paperlink muted">' + esc(T("no_link")) + "</p>";

    return '<article class="card">' +
      '<div class="top"><span class="id">' +
      (h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.id) + "</a>" : esc(r.id)) +
      '</span>' + ymBadge(r) + "</div>" +
      "<h3>" + esc(r.title) + "</h3>" +
      '<p class="by">' + authorStr(r) + "</p>" +
      affilHTML(r) +
      '<p class="venue">' + esc(r.venue_short || "—") + "</p>" +
      sumLine +
      '<div class="tags">' + ptTag + band + tags + bgTag + "</div>" +
      metricLine +
      linkLine +
      "</article>";
  }

  // ---------- 表格 ----------
  function cols() {
    return [
      ["id", T("c_id"), "mono"], ["year", T("c_year"), "mono"], ["title", T("c_title"), ""],
      ["first_author", T("c_author"), ""], ["affil", T("c_affil"), ""],
      ["venue", T("c_venue"), ""],
      ["pt", T("c_pt"), ""], ["impl", T("c_impl"), ""], ["band", T("c_band"), ""]
    ];
  }

  function tableHTML(list) {
    var head = cols().map(function (c) {
      var sortable = ["id", "year", "title", "first_author", "affil", "venue"].indexOf(c[0]) >= 0;
      var cls = (c[2] ? c[2] + " " : "") + (sortable ? "sortable" : "");
      if (sortable && c[0] === state.sort) cls += " sorted";
      var aria = sortable
        ? ' aria-sort="' + (c[0] === state.sort ? (state.dir === -1 ? "descending" : "ascending") : "none") + '"'
        : "";
      return '<th class="' + cls + '" data-sort="' + c[0] + '"' + aria + ">" + esc(c[1]) + "</th>";
    }).join("");
    var body = list.map(function (r) {
      var h = hrefOf(r);
      return "<tr>" +
        '<td class="mono">' + (h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.id) + "</a>" : esc(r.id)) + "</td>" +
        '<td class="mono">' + esc(ymText(r)) + "</td>" +
        "<td>" + esc(r.title) + "</td>" +
        "<td>" + authorStr(r) + "</td>" +
        "<td>" + affilCell(r) + "</td>" +
        "<td>" + esc(r.venue_short || "—") + "</td>" +
        "<td>" + esc(label("pt_mode", r.facets.pt_mode)) + "</td>" +
        "<td>" + implStr(r) + "</td>" +
        "<td>" + esc(r.facets.band === "na" ? "—" : label("band", r.facets.band)) + "</td>" +
        "</tr>";
    }).join("");
    return "<table><thead><tr>" + head + "</tr></thead><tbody>" + body + "</tbody></table>";
  }

  // ---------- 主渲染 ----------
  function render() {
    var list = filtered();
    $("count").textContent = (list.length !== R.length
      ? T("count_partial").replace("{n}", list.length).replace("{m}", R.length)
      : T("count").replace("{n}", list.length));
    var card = state.view === "card";
    $("grid").hidden = !card;
    $("tablewrap").hidden = card;
    $("view-card").classList.toggle("on", card);
    $("view-table").classList.toggle("on", !card);
    $("view-card").setAttribute("aria-selected", card);
    $("view-table").setAttribute("aria-selected", !card);
    if (!list.length) {
      var empty = '<p class="empty">' + esc(T("empty")) + "</p>";
      $("grid").innerHTML = empty;
      $("tablewrap").innerHTML = empty;
      $("morewrap").hidden = true;
      return;
    }
    if (card) {
      var shown = list.slice(0, state.limit);
      $("grid").innerHTML = shown.map(cardHTML).join("");
      var rest = list.length - shown.length;
      $("morewrap").hidden = rest <= 0;
      if (rest > 0) $("more").textContent = T("more_left").replace("{n}", rest);
    } else {
      $("tablewrap").innerHTML = tableHTML(list);
      $("morewrap").hidden = true;
    }
  }

  // ---------- 事件 ----------
  document.addEventListener("click", function (e) {
    var lb = e.target.closest && e.target.closest("[data-lang]");
    if (lb) { setLang(lb.getAttribute("data-lang")); return; }
    var more = e.target.closest && e.target.closest(".chip[data-more]");
    if (more) {
      var g = more.getAttribute("data-more");
      EXPANDED[g] = !EXPANDED[g];
      renderFacets();
      return;
    }
    var chip = e.target.closest && e.target.closest(".chip[data-group]");
    if (chip) { setFacet(chip.getAttribute("data-group"), chip.getAttribute("data-key")); return; }
    var th = e.target.closest && e.target.closest("th.sortable");
    if (th) {
      var k = th.getAttribute("data-sort");
      state.dir = (state.sort === k) ? -state.dir : (k === "year" ? -1 : 1);
      state.sort = k;
      syncSort();
      render();
    }
  });

  var t;
  $("q").addEventListener("input", function (e) {
    clearTimeout(t);
    t = setTimeout(function () { state.q = e.target.value.trim(); state.limit = 48; render(); }, 120);
  });

  $("view-card").addEventListener("click", function () { state.view = "card"; render(); });
  $("view-table").addEventListener("click", function () { state.view = "table"; render(); });

  $("more").addEventListener("click", function () { state.limit += 48; render(); });

  $("sort").addEventListener("change", function (e) {
    var p = e.target.value.split("_");
    state.sort = p[0];
    state.dir = p[1] === "desc" ? -1 : 1;
    render();
  });

  function resetAll() {
    state.q = ""; state.layer = state.pt = state.func = state.band = state.impl = state.scope = state.team = state.author = null;
    state.sort = "year"; state.dir = -1; state.limit = 48;
    EXPANDED = {};
    $("q").value = "";
    syncSort();
    renderFacets(); render();
  }

  $("reset").addEventListener("click", resetAll);
  $("reset-all").addEventListener("click", resetAll);

  LANG = detectLang();
  applyLang();
})();
