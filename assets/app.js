(function () {
  "use strict";

  var DATA = window.PTA_DATA;
  if (!DATA) return;

  var R = DATA.records;
  var TAX = DATA.taxonomy || {};
  var S = DATA.stats || {};

  var state = { q: "", layer: null, pt: null, func: null, band: null, impl: null, scope: null,
    decade: null, doctype: null, country: null, team: null, author: null,
    view: "card", sort: "year", dir: -1, limit: 48 };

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
      sec_catalog_p: "逐条给出发表时间、首作者、所在单位、层级、相时结构、实现方式与频段；搜索覆盖题名、作者、单位、出处、编号、要点与全部标签，支持多维筛选、排序与卡片/表格双视图。",
      kicker: "SJTU Wireless AI Lab · 文献索引",
      h1: "相时阵波束赋形索引",
      subtitle: "Phase Time Array Beamforming: An Index",
      lede: "系统汇编相时阵（true time delay / 时延-相位预编码）相关文献 168 篇：从 2016 年的真时延波束赋形工作到 2026 年最新进展，按器件、阵列、算法与系统四条路线组织，统一标注发表时间、出处、相时结构、实现方式、频段与核心贡献。",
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
      nav_matrix: "路线矩阵",
      nav_trends: "分布与趋势",
      nav_abbr: "术语缩写",
      nav_about: "关于",
      hero_btn1: "浏览文献 ↓",
      hero_btn2: "查看技术路线矩阵",
      hero_btn3: "下载数据 (JSON)",
      facet_hint: "各维度内点击切换选中；多个关键词用空格分隔，需同时出现。计数随其他维度的筛选结果变化。",
      legend_device: "器件",
      legend_array: "阵列",
      legend_algorithm: "算法",
      legend_system: "系统",
      legend_core: "核心文献",
      legend_bg: "背景文献",
      f_decade: "年代",
      f_doctype: "文献类型",
      f_country: "国家 / 地区",
      doctype_journal: "期刊论文",
      doctype_conference: "会议论文",
      doctype_preprint: "预印本",
      active_count: "已选 <b>{n}</b> 项",
      sec_matrix: "技术路线矩阵",
      sec_matrix_p: "按器件、阵列、算法与系统四条路线横向对照；每条记录给出编号、年月、频段、相时结构、功能与首单位，取值直接来自同一份数据标注，不做二次推断。",
      mx_note: "矩阵与清单同源；完整题名、要点与出处见上方文献清单。",
      mx_ref: "文献",
      mx_band: "频段",
      mx_pt: "相时结构",
      mx_func: "功能",
      mx_impl: "实现方式",
      mx_org: "首单位",
      mx_count: "篇",
      mx_device_h: "器件层",
      mx_device_p: "真时延器件与电路：开关时延线、慢波线、光子延迟、超表面等，关注延时范围、带宽、插损与集成度。",
      mx_array_h: "阵列层",
      mx_array_p: "阵列架构与相时联合阵：比较纯相移、准真时延与真时延阵在宽带指向、栅瓣与硬件复杂度上的取舍。",
      mx_algorithm_h: "算法层",
      mx_algorithm_p: "波束训练、彩虹波束与预编码算法：面向宽带、多用户与近场场景的赋形与估计方法。",
      mx_system_h: "系统层",
      mx_system_p: "通信、感知定位与系统验证：把相时结构放入链路、通感一体与实测平台中评估。",
      sec_trends: "分布与趋势",
      sec_trends_p: "全部统计由页面加载时的数据实时计算：单值维度按条目计数，多值维度按标签出现次数计数，同一条目可计入多个取值。",
      dist_single: "单值维度：按条目计数",
      dist_multi: "多值维度：按标签出现次数计数",
      dist_org: "仅列首单位前 10 家",
      find1_h: "算法与系统是主战场",
      find1_p: "算法 {alg} 篇、系统 {sys} 篇，合计占全库 {pct}%；器件 {dev} 篇、阵列 {arr} 篇。",
      find2_h: "毫米波与太赫兹是主要频段",
      find2_p: "毫米波 {mm} 篇、太赫兹 {thz} 篇，两者合计 {sum} 篇（{pct}%）；另有跨频段 {multi} 篇。",
      find3_h: "研究重心明显后移",
      find3_p: "2020 年以来 {late} 篇（{pct}%），最早一篇为 {first} 年；近场与宽带相时赋形是主要增长点。",
      find4_h: "纯时延结构仍是主流",
      find4_p: "纯时延 {ttd} 篇、相时联合 {joint} 篇、时延-相位 {dp} 篇、准真时延 {quasi} 篇；纯相移对照 {po} 篇。",
      sec_abbr: "术语与缩写",
      sec_abbr_p: "正文、表格与标签中出现的技术缩写、英文全称与中文释义。",
      abbr_ph: "筛选缩写或释义…",
      abbr_abbr: "缩写",
      abbr_desc: "释义",
      abbr_count: "{hit} / {total} 条",
      abbr_none: "未找到匹配的术语。",
      sec_about: "关于本索引",
      sec_about_p: "收录范围、字段口径、数据来源与许可。",
      about_scope_h: "收录范围",
      about_scope_p: "以相时阵（true time delay、时延-相位预编码、彩虹波束等）为研究对象或关键候选方案的公开文献，覆盖器件、阵列、算法与系统四条路线，兼顾少量作为对比基线或综述背景的关联文献。",
      about_scope_l1: "时间跨度 2016–2026，共 168 篇；核心文献 153 篇、背景文献 15 篇。",
      about_scope_l2: "首作者单位 78 家；编号按发表时间从旧到新编排，T001 最早，与 Zotero 条目键一一对应。",
      about_scope_l3: "“—” 表示原文未注明或不适用，不做补全或推断；月份不可考的条目只标年份。",
      about_fields_h: "字段口径",
      about_fields_p1: "<strong>发表时间</strong>：期刊取卷期或在线发表时间，会议取会期，预印本取首次提交时间；月份不可考者排在当年末尾，不猜 1 月。",
      about_fields_p2: "<strong>相时结构</strong>区分纯真时延、准时延、时延-相位联合与纯相移对照；<strong>层级</strong>按主要贡献归入器件 / 阵列 / 算法 / 系统。<strong>关联度</strong>区分以相时阵为研究对象的核心文献与作为背景的关联文献。",
      about_fields_p3: "<strong>频段</strong>按原文载频归入微波 / 厘米波 / 毫米波 / 太赫兹 / 多频段；「不限频段」用于未指定载频的理论工作。要点与关键结果均为整理者依据原文归纳，非逐字翻译。",
      about_data_h: "数据与复现",
      about_data_p: "数据有两层来源：<code>data/raw/zotero-items.json</code> 是从 Zotero 分类「TTD」抓取的原始元数据，<code>data/overrides.yml</code> 等覆盖层是人工标注；两者由 <code>tools/build_data.py</code> 合并、校验，再由 <code>tools/build_site.py</code> 生成 <code>assets/data.js</code> 与中英文 README。",
      about_cite_h: "引用与许可",
      about_cite_p1: "条目信息取自各论文原文与出版方记录，题名、作者、出处与 DOI 均可回溯至论文页面；规范化后的数据以 <code>data/pta.json</code> 发布。",
      about_cite_p2: "若发现遗漏、错标或新的文献条目，欢迎提交 Issue 或 Pull Request。",
      about_cite_p3: "数据与文档以 CC BY 4.0 授权，站点代码以 MIT 授权；署名并注明修改即可自由复制、改编与再分发。",
      foot_data: "数据 (JSON)",
      foot_license: "CC BY 4.0",
      foot_code: "MIT",
      foot_copy: "相时阵波束赋形索引 · 由 SJTU Wireless AI Lab 维护 · 维护者：莫建华（上海交通大学集成电路学院）",
      lbl_highlight: "关键结果",
      more_summary: "出处与作者",
      more_authors: "作者",
      more_affil: "第一作者单位",
      more_doi: "DOI",
      more_zotero: "Zotero 条目",
      about_data_l1: "<code>python tools/fetch_zotero.py</code>：Zotero 本地 API → <code>data/raw/zotero-items.json</code>",
      about_data_l2: "<code>python tools/build_data.py</code>：合并覆盖层 → <code>data/pta.json</code>（含一致性校验）",
      about_data_l3: "<code>python tools/build_site.py</code>：JSON → <code>assets/data.js</code> + <code>README.md</code> + <code>README.en.md</code>",
      about_data_repo: "仓库：<a href=\"https://github.com/SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming\" target=\"_blank\" rel=\"noopener\">SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming</a>",
      about_fields_p4: "若发现遗漏、错标或新的文献条目，欢迎提交 Issue 或 Pull Request。",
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
      sec_catalog_p: "Each entry records publication date, first author, affiliation, layer, structure, implementation and band. Search spans titles, authors, affiliations, venues, IDs, highlights and all facet labels; filter, sort and switch between cards and table.",
      kicker: "SJTU Wireless AI Lab · Literature index",
      h1: "Phase Time Array Beamforming",
      subtitle: "An Index · 相时阵波束赋形索引",
      lede: "A curated index of 168 works on phase-time arrays (true time delay / delay-phase precoding), from early true-time-delay beamforming in 2016 to the latest work in 2026, organized along devices, arrays, algorithms and systems with publication date, venue, structure, implementation, band and contributions.",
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
      nav_matrix: "Roadmap matrix",
      nav_trends: "Distribution & trends",
      nav_abbr: "Abbreviations",
      nav_about: "About",
      hero_btn1: "Browse the literature ↓",
      hero_btn2: "Explore the roadmap matrix",
      hero_btn3: "Download data (JSON)",
      facet_hint: "Click a chip to toggle it. Separate search terms with spaces (all must match). Counts update with the other filters.",
      legend_device: "Devices",
      legend_array: "Arrays",
      legend_algorithm: "Algorithms",
      legend_system: "Systems",
      legend_core: "Core papers",
      legend_bg: "Background papers",
      f_decade: "Decade",
      f_doctype: "Document type",
      f_country: "Country / region",
      doctype_journal: "Journal article",
      doctype_conference: "Conference paper",
      doctype_preprint: "Preprint",
      active_count: "已选 <b>{n}</b> 项",
      sec_matrix: "Roadmap matrix",
      sec_matrix_p: "Four parallel tracks — devices, arrays, algorithms and systems — compared side by side. Each row uses the same labels as the catalog; no second inference is made.",
      mx_note: "The matrix shares its source with the catalog; see the catalog for full titles, highlights and citations.",
      mx_ref: "Reference",
      mx_band: "Band",
      mx_pt: "Structure",
      mx_func: "Function",
      mx_impl: "Implementation",
      mx_org: "Affiliation",
      mx_count: "papers",
      mx_device_h: "Devices",
      mx_device_p: "True-delay devices and circuits: switched lines, slow-wave lines, photonic delays and metasurfaces, with delay range, bandwidth, loss and integration in view.",
      mx_array_h: "Arrays",
      mx_array_p: "Array architectures and joint phase-time arrays: phase-only, quasi-TTD and TTD arrays compared on wideband steering, grating lobes and hardware cost.",
      mx_algorithm_h: "Algorithms",
      mx_algorithm_p: "Beam training, rainbow beams and precoding algorithms for wideband, multiuser and near-field scenarios.",
      mx_system_h: "Systems",
      mx_system_p: "Communication, sensing/localization and system validation: phase-time structures evaluated in links, ISAC and measurement platforms.",
      sec_trends: "Distribution & trends",
      sec_trends_p: "All figures are computed live from the loaded data: single-value facets count entries, multi-value facets count tag occurrences, so one entry may appear in several bins.",
      dist_single: "Single-value facet: counted by entry",
      dist_multi: "Multi-value facet: counted by tag occurrence",
      dist_org: "Top 10 first affiliations only",
      find1_h: "Algorithms and systems dominate",
      find1_p: "Algorithms ({alg}) and systems ({sys}) together make up {pct}% of {total} entries; devices {dev}, arrays {arr}.",
      find2_h: "mmWave and THz are the leading bands",
      find2_p: "mmWave ({mm}) plus THz ({thz}) gives {sum} entries ({pct}%); {multi} more span multiple bands.",
      find3_h: "The field is recent",
      find3_p: "{late} entries ({pct}%) date from 2020 onward; the earliest is from {first}. Near-field and wideband phase-time shaping drive the growth.",
      find4_h: "TTD-only remains the mainstream",
      find4_p: "TTD-only {ttd}, joint phase-time {joint}, delay-phase {dp} and quasi-TTD {quasi}; phase-only baselines {po}.",
      sec_abbr: "Abbreviations",
      sec_abbr_p: "Technical abbreviations, their full English forms and Chinese explanations used throughout the site.",
      abbr_ph: "Filter abbreviations or descriptions…",
      abbr_abbr: "Abbreviation",
      abbr_desc: "Description",
      abbr_count: "{hit} / {total} 条",
      abbr_none: "未找到匹配的术语。",
      sec_about: "About this index",
      sec_about_p: "Scope, field definitions, data sources and licensing.",
      about_scope_h: "Scope",
      about_scope_p: "Open literature that studies phase-time arrays (true time delay, delay-phase precoding, rainbow beams) or uses them as a key candidate, spanning devices, arrays, algorithms and systems, with a few contextual baselines and surveys.",
      about_scope_l1: "2016–2026, 168 entries in total: 153 core papers and 15 background papers.",
      about_scope_l2: "78 first affiliations; IDs run oldest to newest (T001 earliest), mapped one-to-one to Zotero item keys.",
      about_scope_l3: "“—” means not stated or not applicable; no month is guessed when only a year is known.",
      about_fields_h: "Field definitions",
      about_fields_p1: "<strong>Publication date</strong>: issue or online date for journals, conference dates for papers, first submission for preprints. Unknown months are placed at the end of the year, never guessed as January.",
      about_fields_p2: "<strong>Structure</strong> separates TTD-only, quasi-TTD, delay-phase and phase-only baselines; <strong>layer</strong> assigns the main contribution to devices / arrays / algorithms / systems. <strong>Scope</strong> distinguishes core from background papers.",
      about_fields_p3: "<strong>Band</strong> follows the carrier stated in the paper (microwave / cmWave / mmWave / THz / multi-band); “unspecified” marks theory without a carrier. Highlights and key results are curated summaries, not verbatim abstracts.",
      about_data_h: "Data & reproduction",
      about_data_p: "Data has two layers: <code>data/raw/zotero-items.json</code> is raw metadata from the Zotero collection “TTD”; overlay files such as <code>data/overrides.yml</code> are manual annotations. <code>tools/build_data.py</code> merges and validates them, then <code>tools/build_site.py</code> emits <code>assets/data.js</code> and both READMEs.",
      about_cite_h: "Citation & license",
      about_cite_p1: "Bibliographic data come from the papers and publisher records; titles, authors, venues and DOIs are traceable. The normalized dataset is published as <code>data/pta.json</code>.",
      about_cite_p2: "Please open an issue or pull request for missing entries, mislabels or new papers.",
      about_cite_p3: "Data and documentation are under CC BY 4.0 and the site code under MIT; reuse with attribution and an indication of changes.",
      foot_data: "Data (JSON)",
      foot_license: "CC BY 4.0",
      foot_code: "MIT",
      foot_copy: "Phase-Time Array Beamforming Index · maintained by SJTU Wireless AI Lab · Jianhua Mo (School of Integrated Circuits, Shanghai Jiao Tong University)",
      lbl_highlight: "Key result",
      more_summary: "Citation & authors",
      more_authors: "Authors",
      more_affil: "First affiliation",
      more_doi: "DOI",
      more_zotero: "Zotero item",
      about_data_l1: "<code>python tools/fetch_zotero.py</code>: Zotero local API → <code>data/raw/zotero-items.json</code>",
      about_data_l2: "<code>python tools/build_data.py</code>: merge overlays → <code>data/pta.json</code> (with consistency checks)",
      about_data_l3: "<code>python tools/build_site.py</code>: JSON → <code>assets/data.js</code> + <code>README.md</code> + <code>README.en.md</code>",
      about_data_repo: "Repository: <a href=\"https://github.com/SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming\" target=\"_blank\" rel=\"noopener\">SJTU-WirelessAI-Lab/Phase-Time-Array-Beamforming</a>",
      about_fields_p4: "Please open an issue or pull request for missing entries, mislabels or new papers.",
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

  // 派生维度：年代、文献类型、国家/地区。国家地区用首单位的 cc_en 做稳定键，
  // 中文显示用数据里的 cc_zh；台湾按「中国台湾 / Taiwan, China」表述。
  function decadeOf(r) { return String(Math.floor((Number(r.year) || 0) / 10) * 10); }
  function docTypeOf(r) { return r.venue_type || "journal"; }
  function countryOf(r) {
    var a = (r.affiliations || [])[0];
    return a && a.cc_en ? a.cc_en : "";
  }
  function countryName(k) {
    if (LANG === "zh") {
      var a = R.find(function (x) { return countryOf(x) === k; });
      var f = a && (a.affiliations || [])[0];
      return (f && f.cc_zh) || k;
    }
    if (k === "Taiwan") return "Taiwan, China";
    return k;
  }
  function docTypeName(k) {
    return T(k === "conference" ? "doctype_conference" : k === "preprint" ? "doctype_preprint" : "doctype_journal");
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
    // 需要内嵌 <strong>/<code> 的静态文案走 innerHTML，避免被当成纯文本
    Array.prototype.forEach.call(document.querySelectorAll("[data-i18n-html]"), function (el) {
      el.innerHTML = T(el.getAttribute("data-i18n-html"));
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
    renderMatrix();
    renderTrends();
    renderAbbr();
    var yn = $("year-now");
    if (yn) yn.textContent = String(new Date().getFullYear());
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
  function has(group, r, key) {
    var f = r.facets || {};
    if (group === "layer" || group === "function" || group === "delay_impl") return (f[group] || []).indexOf(key) >= 0;
    if (group === "scope") return r.scope === key;
    if (group === "team") return !!((r.affiliations || [])[0]) && r.affiliations[0].name === key;
    if (group === "author") return (r.authors || []).indexOf(key) >= 0;
    if (group === "decade") return decadeOf(r) === key;
    if (group === "doctype") return docTypeOf(r) === key;
    if (group === "country") return countryOf(r) === key;
    return f[group] === key;
  }

  var FACETS = [
    ["layer", "f_layer"], ["pt_mode", "f_pt"], ["function", "f_func"],
    ["delay_impl", "f_impl"], ["band", "f_band"], ["scope", "f_scope"],
    ["doctype", "f_doctype"], ["decade", "f_decade"], ["country", "f_country"],
    ["team", "f_team"], ["author", "f_author"]
  ];
  // 取值多的维度单行超过此数即折叠，避免筛选区过长。
  // 作者只列撰写 >=3 篇相关工作的高频作者，避免把一次性作者铺满整屏。
  var FACET_MAX = 10;
  var AUTHOR_MIN = 3;
  var EXPANDED = {};
  var FOLDABLE = { team: 1, author: 1, country: 1 };

  function countBy(group, key, pool) {
    return (pool || R).filter(function (r) { return has(group, r, key); }).length;
  }

  function facetName(group, k) {
    if (group === "scope") return k === "core" ? T("scope_core") : T("scope_bg");
    if (group === "team") return teamName(k);
    if (group === "author") return k;
    if (group === "decade") return k + "s";
    if (group === "doctype") return docTypeName(k);
    if (group === "country") return countryName(k);
    return label(group, k);
  }

  function renderFacets() {
    var html = FACETS.map(function (pair) {
      var group = pair[0], labelKey = pair[1];
      // 计数只在本维度之外的筛选结果上计算：选了别的维度后，本行计数随之变化。
      var pool = R.filter(function (r) { return matchExcept(r, group); });
      var keys = [];
      if (group === "scope") {
        keys = ["core", "bg"];
      } else if (group === "doctype") {
        keys = ["journal", "conference", "preprint"];
      } else if (group === "decade" || group === "country" || group === "team" || group === "author") {
        var seen = {};
        pool.forEach(function (r) {
          var vals = group === "team" ? [((r.affiliations || [])[0] || {}).name]
            : group === "author" ? (r.authors || [])
            : group === "decade" ? [decadeOf(r)] : [countryOf(r)];
          vals.forEach(function (k) { if (k) seen[k] = 1; });
        });
        keys = Object.keys(seen).filter(function (k) {
          return group !== "author" || countBy(group, k, pool) >= AUTHOR_MIN;
        });
      } else {
        Object.keys(TAX[group] || {}).forEach(function (k) {
          if (countBy(group, k, pool) > 0) keys.push(k);
        });
      }
      keys = keys.filter(function (k) { return countBy(group, k, pool) > 0; });
      keys.sort(function (a, b) {
        return (countBy(group, b, pool) - countBy(group, a, pool)) || String(a).localeCompare(String(b));
      });
      var cur = currentOf(group);
      var folded = FOLDABLE[group] && keys.length > FACET_MAX && !EXPANDED[group];
      var shown = folded ? keys.slice(0, FACET_MAX) : keys;
      if (cur && shown.indexOf(cur) < 0) shown = [cur].concat(shown);
      var chips = shown.map(function (k) {
        var on = cur === k ? " on" : "";
        return '<button class="chip' + on + '" data-group="' + group + '" data-key="' + esc(k) + '">' +
          esc(facetName(group, k)) + "<i>" + countBy(group, k, pool) + "</i></button>";
      }).join("");
      if (FOLDABLE[group] && keys.length > FACET_MAX) {
        chips += '<button class="chip chip-more" data-more="' + group + '">' +
          esc(EXPANDED[group] ? T("facet_less") : T("facet_more").replace("{n}", keys.length - FACET_MAX)) + "</button>";
      }
      return '<div class="frow"><span class="flabel">' + esc(T(labelKey)) + "</span>" + chips + "</div>";
    }).join("");
    $("facets").innerHTML = html;
    var n = 0;
    FACETS.forEach(function (p) { if (currentOf(p[0])) n++; });
    var ac = $("active-count");
    if (ac) ac.innerHTML = n ? T("active_count").replace("{n}", n) : "";
  }

  function currentOf(group) {
    if (group === "pt_mode") return state.pt;
    if (group === "function") return state.func;
    if (group === "delay_impl") return state.impl;
    return state[group];
  }

  function setFacet(group, key) {
    if (group === "pt_mode") state.pt = state.pt === key ? null : key;
    else if (group === "function") state.func = state.func === key ? null : key;
    else if (group === "delay_impl") state.impl = state.impl === key ? null : key;
    else state[group] = state[group] === key ? null : key;
    state.limit = 48;
    renderFacets();
    render();
  }

  // ---------- 过滤 ----------
  var hayCache = {};
  function haystack(r) {
    var ck = LANG + ":" + r.id;
    if (hayCache[ck]) return hayCache[ck];
    var bits = [r.id, r.zotero_key, r.title, r.venue, r.venue_short, r.first_author,
      (r.authors || []).join(" "), r.doi || "", r.abstract_snip || "",
      r.summary_zh || "", r.summary_en || "", r.scope || "", docTypeName(docTypeOf(r)),
      decadeOf(r), ymText(r), countryName(countryOf(r))];
    (r.affiliations || []).forEach(function (a) {
      if (a) bits.push(a.name, a.disp || "", a.zh || "", a.disp_zh || "", a.cc_zh || "", a.cc_en || "");
    });
    function pushLabel(g, k) {
      bits.push(String(k));
      var v = (TAX[g] || {})[k];
      if (v && typeof v === "object") bits.push(v.zh || "", v.en || "");
    }
    ["layer", "function", "delay_impl"].forEach(function (g) {
      ((r.facets || {})[g] || []).forEach(function (k) { pushLabel(g, k); });
    });
    pushLabel("pt_mode", (r.facets || {}).pt_mode);
    pushLabel("band", (r.facets || {}).band);
    hayCache[ck] = bits.join(" ").toLowerCase();
    return hayCache[ck];
  }

  function matchExcept(r, except) {
    if (except !== "layer" && state.layer && !has("layer", r, state.layer)) return false;
    if (except !== "pt_mode" && state.pt && !has("pt_mode", r, state.pt)) return false;
    if (except !== "function" && state.func && !has("function", r, state.func)) return false;
    if (except !== "band" && state.band && !has("band", r, state.band)) return false;
    if (except !== "delay_impl" && state.impl && !has("delay_impl", r, state.impl)) return false;
    if (except !== "scope" && state.scope && !has("scope", r, state.scope)) return false;
    if (except !== "doctype" && state.doctype && !has("doctype", r, state.doctype)) return false;
    if (except !== "decade" && state.decade && !has("decade", r, state.decade)) return false;
    if (except !== "country" && state.country && !has("country", r, state.country)) return false;
    if (except !== "team" && state.team && !has("team", r, state.team)) return false;
    if (except !== "author" && state.author && !has("author", r, state.author)) return false;
    if (state.q) {
      var hay = haystack(r);
      var terms = state.q.toLowerCase().split(/[\s\u3000]+/).filter(Boolean);
      for (var i = 0; i < terms.length; i++) if (hay.indexOf(terms[i]) < 0) return false;
    }
    return true;
  }

  function match(r) { return matchExcept(r, null); }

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

  // 层级徽章：文字取图例同源键，颜色由 .l-* 类与卡片顶边共用同一组层级变量。
  function layerBadge(r) {
    var layers = (r.facets || {}).layer || [];
    if (!layers.length) return "";
    var p = layers[0];
    var k = "legend_" + p;
    var txt = T(k);
    if (!txt || txt === k) txt = label("layer", p);
    if (layers.length > 1) txt += LANG === "zh" ? " 等" + layers.length + "类" : " +" + (layers.length - 1);
    return '<span class="layer-badge l-' + esc(p) + '">' + esc(txt) + "</span>";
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
    var metricLine = bits.length
      ? '<p class="metrics"><span class="lbl">' + esc(T("lbl_highlight")) + "</span>" + esc(bits.join(" · ")) + "</p>"
      : "";
    var sum = LANG === "zh" ? (r.summary_zh || r.summary_en) : (r.summary_en || r.summary_zh);
    var sumLine = sum
      ? '<p class="summary"><span class="lbl">' + esc(T("lbl_summary")) + "</span>" + esc(sum) + "</p>"
      : "";
    var linkLine = h
      ? '<p class="paperlink"><a href="' + esc(h) + '" target="_blank" rel="noopener">' +
        esc(T("lbl_link")) + ' ↗</a>' + (r.doi ? '<span class="doi">' + esc(r.doi) + "</span>" : "") + "</p>"
      : '<p class="paperlink muted">' + esc(T("no_link")) + "</p>";

    // 展开区放完整引用信息，默认收起，避免把卡片撑高
    var firstAff = (r.affiliations || [])[0] || {};
    var cite = (r.authors || []).join(", ") + ". " + r.title + ". " + (r.venue || "") + ", " + ymText(r) + ".";
    var more = '<details class="more"><summary>' + esc(T("more_summary")) + "</summary><div class=\"more-body\">" +
      '<p><span class="lbl">' + esc(T("more_summary")) + "</span>" + esc(cite) + "</p>" +
      '<p><span class="lbl">' + esc(T("more_authors")) + "</span>" + esc((r.authors || []).join(", ")) + "</p>" +
      (firstAff.name ? '<p><span class="lbl">' + esc(T("more_affil")) + "</span>" + esc(firstAff.name) + "</p>" : "") +
      (r.doi ? '<p><span class="lbl">' + esc(T("more_doi")) + "</span>" + esc(r.doi) + "</p>" : "") +
      '<p><span class="lbl">' + esc(T("more_zotero")) + "</span>" + esc(r.zotero_key || "") + "</p>" +
      "</div></details>";
    var layer0 = ((r.facets || {}).layer || [])[0] || "";
    var titleHTML = h
      ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.title) + "</a>"
      : esc(r.title);

    return '<article class="card layer-' + esc(layer0) + '">' +
      '<div class="top"><span class="idwrap"><span class="id">' +
      (h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.id) + "</a>" : esc(r.id)) +
      '</span>' + layerBadge(r) + '</span>' + ymBadge(r) + "</div>" +
      "<h3>" + titleHTML + "</h3>" +
      '<p class="by">' + authorStr(r) + "</p>" +
      affilHTML(r) +
      '<p class="venue">' + esc(r.venue_short || "—") + "</p>" +
      sumLine +
      '<div class="tags">' + ptTag + band + tags + bgTag + "</div>" +
      metricLine +
      linkLine +
      more +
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

  // ---------- 技术路线矩阵 ----------
  var MATRIX_LAYERS = [
    ["device", "mx_device_h", "mx_device_p"],
    ["array", "mx_array_h", "mx_array_p"],
    ["algorithm", "mx_algorithm_h", "mx_algorithm_p"],
    ["system", "mx_system_h", "mx_system_p"]
  ];

  function renderMatrix() {
    var host = $("matrix-groups");
    if (!host) return;
    host.innerHTML = MATRIX_LAYERS.map(function (m) {
      var rows = R.filter(function (r) {
        return ((r.facets || {}).layer || []).indexOf(m[0]) >= 0;
      }).sort(function (a, b) { return String(a.id).localeCompare(String(b.id)); });
      var head = "<thead><tr><th>" + esc(T("mx_ref")) + "</th><th>" + esc(T("mx_band")) +
        "</th><th>" + esc(T("mx_pt")) + "</th><th>" + esc(T("mx_func")) +
        "</th><th>" + esc(T("mx_impl")) + "</th><th>" + esc(T("mx_org")) + "</th></tr></thead>";
      var body = rows.map(function (r) {
        var h = hrefOf(r);
        var title = h
          ? '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(r.title) + "</a>"
          : esc(r.title);
        var a = (r.affiliations || [])[0];
        return "<tr><td class=\"mx-name\"><span class=\"code\">" + esc(r.id) + "</span>" + title +
          '<span class="yr">' + esc(ymText(r)) + "</span></td>" +
          "<td>" + esc(label("band", (r.facets || {}).band)) + "</td>" +
          "<td>" + esc(label("pt_mode", (r.facets || {}).pt_mode)) + "</td>" +
          "<td>" + esc(((r.facets || {}).function || []).map(function (k) { return label("function", k); }).join("、")) + "</td>" +
          "<td>" + esc(((r.facets || {}).delay_impl || []).map(function (k) { return label("delay_impl", k); }).join("、")) + "</td>" +
          "<td>" + esc(a ? affName(a) : "—") + "</td></tr>";
      }).join("");
      return '<div class="mx-group"><div class="mx-head g-' + m[0] + '"><h3>' + esc(T(m[1])) +
        ' <span class="cnt">' + rows.length + " " + esc(T("mx_count")) + "</span></h3><p>" + esc(T(m[2])) +
        '</p></div><div class="matrix-wrap"><div class="matrix-scroll"><table class="matrix">' +
        head + "<tbody>" + body + "</tbody></table></div></div></div>";
    }).join("");
  }

  // ---------- 分布与趋势 ----------
  function fillTpl(tpl, obj) {
    return String(tpl).replace(/\{(\w+)\}/g, function (_, k) {
      return obj[k] == null ? "" : obj[k];
    });
  }

  function pairsFrom(counter, order) {
    return Object.keys(counter).map(function (k) { return [k, counter[k]]; }).sort(function (a, b) {
      if (order) {
        var ia = order.indexOf(a[0]), ib = order.indexOf(b[0]);
        return ((ia < 0 ? 999 : ia) - (ib < 0 ? 999 : ib)) || (b[1] - a[1]);
      }
      return (b[1] - a[1]) || String(a[0]).localeCompare(String(b[0]));
    });
  }

  function distPanel(title, sub, pairs, tagFn, fillFn) {
    var max = pairs.reduce(function (m, p) { return Math.max(m, p[1]); }, 1);
    var rows = pairs.map(function (p) {
      var w = Math.max(2, Math.round(p[1] / max * 100));
      return '<div class="dist-row"><span class="dist-label" title="' + esc(tagFn(p[0])) + '">' +
        esc(tagFn(p[0])) + '</span><span class="dist-bar"><span class="dist-fill' +
        (fillFn ? " " + fillFn(p[0]) : "") + '" style="width:' + w + '%"></span></span>' +
        '<span class="dist-num">' + p[1] + "</span></div>";
    }).join("");
    return '<div class="dist-panel"><h3>' + esc(title) + '</h3><p class="sub">' + esc(sub) +
      "</p>" + rows + "</div>";
  }

  function renderTrends() {
    var fh = $("findings"), dg = $("dist-grid");
    if (!fh || !dg) return;
    var total = R.length || 1;
    var pct = function (n) { return Math.round(n / total * 100); };
    var cAlg = countBy("layer", "algorithm"), cSys = countBy("layer", "system");
    var cDev = countBy("layer", "device"), cArr = countBy("layer", "array");
    var cMm = countBy("band", "mmwave"), cThz = countBy("band", "thz");
    var cMulti = countBy("band", "multi");
    var late = R.filter(function (r) { return Number(r.year) >= 2020; }).length;
    var y0 = R.reduce(function (m, r) { return Math.min(m, Number(r.year) || m); }, 9999);
    var pt = function (k) { return countBy("pt_mode", k); };
    var findings = [
      { cls: "", num: cAlg + cSys, small: "/" + total, h: T("find1_h"),
        p: fillTpl(T("find1_p"), { alg: cAlg, sys: cSys, dev: cDev, arr: cArr, pct: pct(cAlg + cSys), total: total }) },
      { cls: "alt", num: cMm + cThz, small: "/" + total, h: T("find2_h"),
        p: fillTpl(T("find2_p"), { mm: cMm, thz: cThz, multi: cMulti, sum: cMm + cThz, pct: pct(cMm + cThz) }) },
      { cls: "warn", num: late, small: "/" + total, h: T("find3_h"),
        p: fillTpl(T("find3_p"), { late: late, pct: pct(late), first: y0 }) },
      { cls: "", num: pt("ttd_only"), small: "/" + total, h: T("find4_h"),
        p: fillTpl(T("find4_p"), { ttd: pt("ttd_only"), joint: pt("joint_phase_time"), dp: pt("delay_phase"),
          quasi: pt("quasi_ttd"), po: pt("phase_only") }) }
    ];
    fh.innerHTML = findings.map(function (f) {
      return '<div class="finding ' + f.cls + '"><div class="fnum">' + f.num +
        "<small>" + esc(f.small) + '</small></div><h4>' + esc(f.h) + "</h4><p>" + esc(f.p) + "</p></div>";
    }).join("");

    function counterFor(fn) {
      var c = {};
      R.forEach(function (r) { fn(r).forEach(function (k) { if (k) c[k] = (c[k] || 0) + 1; }); });
      return c;
    }
    var one = function (g) { return function (r) { return [(r.facets || {})[g]]; }; };
    var multi = function (g) { return function (r) { return (r.facets || {})[g] || []; }; };
    var orgCounter = counterFor(function (r) { return [((r.affiliations || [])[0] || {}).name]; });
    var panels = [
      distPanel(T("f_layer"), T("dist_single"), pairsFrom(counterFor(multi("layer")), ["device", "array", "algorithm", "system"]),
        function (k) { return label("layer", k); }, function (k) { return "f-" + k; }),
      distPanel(T("f_decade"), T("dist_single"), pairsFrom(counterFor(function (r) { return [decadeOf(r)]; })),
        function (k) { return k + "s"; }),
      distPanel(T("f_band"), T("dist_single"), pairsFrom(counterFor(one("band")), Object.keys(TAX.band || {})),
        function (k) { return label("band", k); }),
      distPanel(T("f_pt"), T("dist_single"), pairsFrom(counterFor(one("pt_mode")), Object.keys(TAX.pt_mode || {})),
        function (k) { return label("pt_mode", k); }),
      distPanel(T("f_func"), T("dist_multi"), pairsFrom(counterFor(multi("function"))),
        function (k) { return label("function", k); }),
      distPanel(T("f_impl"), T("dist_multi"), pairsFrom(counterFor(multi("delay_impl"))),
        function (k) { return label("delay_impl", k); }),
      distPanel(T("f_doctype"), T("dist_single"), pairsFrom(counterFor(function (r) { return [docTypeOf(r)]; })),
        docTypeName),
      distPanel(T("f_country"), T("dist_single"), pairsFrom(counterFor(function (r) { return [countryOf(r)]; })),
        countryName),
      distPanel(T("f_team"), T("dist_org"), pairsFrom(orgCounter).slice(0, 10), function (k) { return k; })
    ];
    dg.innerHTML = panels.join("");
  }

  // ---------- 术语缩写 ----------
  var ABBR = window.PTA_ABBR || [];
  var abbrQ = "";
  function renderAbbr() {
    var tbl = $("abbr-table");
    if (!tbl) return;
    var q = abbrQ.toLowerCase().trim();
    var hit = ABBR.filter(function (a) {
      return !q || (a.abbr + " " + a.zh + " " + a.en).toLowerCase().indexOf(q) >= 0;
    });
    tbl.innerHTML = "<thead><tr><th>" + esc(T("abbr_abbr")) + "</th><th>" + esc(T("abbr_desc")) +
      "</th></tr></thead><tbody>" + (hit.length
        ? hit.map(function (a) {
            return "<tr><td>" + esc(a.abbr) + "</td><td>" + esc(LANG === "en" ? a.en : a.zh) + "</td></tr>";
          }).join("")
        : '<tr><td colspan="2" class="abbr-none">' + esc(T("abbr_none")) + "</td></tr>") + "</tbody>";
    var c = $("abbr-count");
    if (c) c.textContent = fillTpl(T("abbr_count"), { hit: hit.length, total: ABBR.length });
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

  var abbrInput = $("abbr-search");
  if (abbrInput) abbrInput.addEventListener("input", function (e) {
    abbrQ = e.target.value.trim();
    renderAbbr();
  });

  $("sort").addEventListener("change", function (e) {
    var p = e.target.value.split("_");
    state.sort = p[0];
    state.dir = p[1] === "desc" ? -1 : 1;
    render();
  });

  function resetAll() {
    state.q = ""; state.layer = state.pt = state.func = state.band = state.impl = state.scope =
      state.doctype = state.decade = state.country = state.team = state.author = null;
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
