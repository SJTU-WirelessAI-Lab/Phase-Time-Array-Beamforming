(function () {
  "use strict";

  var DATA = window.PTA_DATA;
  if (!DATA) return;

  var R = DATA.records;
  var TAX = DATA.taxonomy || {};
  var S = DATA.stats || {};

  var state = { q: "", layer: null, pt: null, func: null, band: null, impl: null, scope: null, view: "card", sort: "id", dir: 1, limit: 48 };

  var $ = function (id) { return document.getElementById(id); };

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
    return (t && (t.zh || t)) || key;
  }

  function implStr(r) {
    var v = (r.facets && r.facets.delay_impl) || [];
    if (!v.length) return "—";
    return v.map(function (k) { return esc(label("delay_impl", k)); }).join(" + ");
  }

  function authorStr(r) {
    var a = r.authors || [];
    if (!a.length) return "—";
    return esc(a[0]) + (a.length > 2 ? " et al." : (a.length === 2 ? " &amp; " + esc(a[1]) : ""));
  }

  function hrefOf(r) {
    if (r.url) return r.url;
    if (r.doi) return "https://doi.org/" + r.doi;
    return null;
  }

  // ---------- 头部统计 ----------
  function renderStats() {
    var years = R.map(function (r) { return r.year; }).filter(Boolean);
    var items = [
      [S.count || R.length, "条目总数"],
      [S.count_core || 0, "核心"],
      [(Math.min.apply(null, years) || "") + "–" + (Math.max.apply(null, years) || ""), "年份跨度"],
      [(S.by_venue_type && S.by_venue_type.journal) || 0, "期刊"],
      [(S.by_venue_type && S.by_venue_type.conference) || 0, "会议"]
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
      return f[group] === key;
    }).length;
  }

  var FACETS = [
    ["layer", "层级"], ["pt_mode", "相时结构"], ["function", "功能"],
    ["delay_impl", "实现方式"], ["band", "频段"], ["scope", "范围"]
  ];

  function renderFacets() {
    var html = FACETS.map(function (pair) {
      var group = pair[0], labelZh = pair[1];
      var dict = TAX[group] || {};
      var keys = [];
      if (group === "scope") {
        keys = ["core", "bg"];
      } else {
        Object.keys(dict).forEach(function (k) {
          if (countBy(group, k) > 0) keys.push(k);
        });
        keys.sort(function (a, b) { return countBy(group, b) - countBy(group, a); });
      }
      var cur = currentOf(group);
      var chips = keys.map(function (k) {
        var nm = group === "scope" ? (k === "core" ? "核心" : "背景") : label(group, k);
        var on = cur === k ? " on" : "";
        return '<button class="chip' + on + '" data-group="' + group + '" data-key="' + esc(k) + '">' +
          esc(nm) + "<i>" + countBy(group, k) + "</i></button>";
      }).join("");
      return '<div class="frow"><span class="flabel">' + esc(labelZh) + "</span>" + chips + "</div>";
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
    if (state.q) {
      var hay = [r.id, r.title, r.venue, r.venue_short, (r.authors || []).join(" "),
        r.abstract_snip || "", r.doi || ""].join(" ").toLowerCase();
      var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
      for (var i = 0; i < terms.length; i++) {
        if (hay.indexOf(terms[i]) < 0) return false;
      }
    }
    return true;
  }

  function filtered() {
    var list = R.filter(match);
    var key = state.sort;
    list.sort(function (a, b) {
      var va, vb;
      if (key === "year") { va = a.year || 0; vb = b.year || 0; }
      else if (key === "venue") { va = a.venue_short || ""; vb = b.venue_short || ""; }
      else { va = a.id; vb = b.id; }
      if (va === vb) return 0;
      return (va > vb ? 1 : -1) * state.dir;
    });
    return list;
  }

  // ---------- 卡片 ----------
  function cardHTML(r) {
    var h = hrefOf(r);
    var ptTag = '<span class="tag pt">' + esc(label("pt_mode", r.facets.pt_mode)) + "</span>";
    var tags = (r.facets.function || []).slice(0, 3).map(function (f) {
      return '<span class="tag">' + esc(label("function", f)) + "</span>";
    }).join("");
    var band = r.facets.band && r.facets.band !== "na"
      ? '<span class="tag">' + esc(label("band", r.facets.band)) + "</span>" : "";
    var bgTag = r.scope === "bg" ? '<span class="tag bg">背景</span>' : "";
    var m = r.metrics || {};
    var bits = [];
    var d = delayStr(m); if (d) bits.push("延时 " + d);
    var fq = freqStr(m); if (fq) bits.push(fq);
    if (m.area_mm2 != null) bits.push("面积 " + num(m.area_mm2, 3) + " mm²");
    if (m.power_mw != null) bits.push("功耗 " + num(m.power_mw, 1) + " mW");
    if (m.bits != null) bits.push(num(m.bits, 0) + " bit");
    var metricLine = bits.length ? '<p class="metrics">' + esc(bits.join(" · ")) + "</p>" : "";

    return '<article class="card">' +
      '<div class="top"><span class="id">' +
      (h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.id) + "</a>" : esc(r.id)) +
      '</span><span class="year">' + esc(r.year || "—") + "</span></div>" +
      "<h3>" + esc(r.title) + "</h3>" +
      '<p class="by">' + authorStr(r) + "</p>" +
      '<p class="venue">' + esc(r.venue_short || "—") + "</p>" +
      (r.abstract_snip ? '<p class="snip">' + esc(r.abstract_snip) + "</p>" : "") +
      '<div class="tags">' + ptTag + band + tags + bgTag + "</div>" +
      metricLine +
      "</article>";
  }

  // ---------- 表格 ----------
  var COLS = [
    ["id", "编号", "mono"], ["year", "年份", "mono"], ["title", "题名", ""],
    ["first_author", "首作者", ""], ["venue_short", "出处", ""],
    ["pt", "相时结构", ""], ["impl", "实现方式", ""], ["band", "频段", ""]
  ];

  function tableHTML(list) {
    var head = COLS.map(function (c) {
      var cls = (c[2] ? c[2] + " " : "") + (c[0] === "id" || c[0] === "year" || c[0] === "venue" ? "sortable" : "");
      return '<th class="' + cls + '" data-sort="' + c[0] + '">' + esc(c[1]) + "</th>";
    }).join("");
    var body = list.map(function (r) {
      var h = hrefOf(r);
      return "<tr>" +
        '<td class="mono">' + (h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.id) + "</a>" : esc(r.id)) + "</td>" +
        '<td class="mono">' + esc(r.year || "—") + "</td>" +
        "<td>" + esc(r.title) + "</td>" +
        "<td>" + authorStr(r) + "</td>" +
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
    $("count").textContent = "共 " + list.length + " 条" + (list.length !== R.length ? "（全库 " + R.length + "）" : "");
    var card = state.view === "card";
    $("grid").hidden = !card;
    $("tablewrap").hidden = card;
    $("view-card").classList.toggle("on", card);
    $("view-table").classList.toggle("on", !card);
    $("view-card").setAttribute("aria-selected", card);
    $("view-table").setAttribute("aria-selected", !card);
    if (!list.length) {
      var empty = '<p class="empty">没有符合当前筛选的条目。</p>';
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
      if (rest > 0) $("more").textContent = "显示更多（还剩 " + rest + " 条）";
    } else {
      $("tablewrap").innerHTML = tableHTML(list);
      $("morewrap").hidden = true;
    }
  }

  // ---------- 事件 ----------
  document.addEventListener("click", function (e) {
    var chip = e.target.closest && e.target.closest(".chip");
    if (chip) { setFacet(chip.getAttribute("data-group"), chip.getAttribute("data-key")); return; }
    var th = e.target.closest && e.target.closest("th.sortable");
    if (th) {
      var k = th.getAttribute("data-sort");
      state.dir = (state.sort === k) ? -state.dir : 1;
      state.sort = k;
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

  $("reset").addEventListener("click", function () {
    state.q = ""; state.layer = state.pt = state.func = state.band = state.impl = state.scope = null;
    state.limit = 48;
    $("q").value = "";
    renderFacets(); render();
  });

  renderStats();
  renderFacets();
  render();
})();
