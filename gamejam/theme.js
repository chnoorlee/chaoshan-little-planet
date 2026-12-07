/* ============================================================
   潮汕小星球 · Game Jam Edition — Fate / 缘
   主题层：开场「缘起」、六条缘线面板、主题说明
   只读取游戏自己的 localStorage 存档，不修改游戏逻辑
   ============================================================ */
(function () {
  "use strict";

  var STORY_KEY = "chaoshan:story:v1";
  var LANG_KEY = "chaoshan:language:v1";
  var SEEN_KEY = "gj:prologue:seen";

  var FRIENDS = [
    { id: "ahong", zh: "阿鸿", en: "Ahong", zhRole: "头槌 · 过完元宵去深圳", enRole: "Lead drummer · leaves after the festival", color: "#c8402f" },
    { id: "ahao",  zh: "阿豪", en: "Ahao",  zhRole: "骑楼二楼 · 被作业困住", enRole: "Upstairs · trapped by homework", color: "#e0a62e" },
    { id: "ayan",  zh: "阿炎", en: "Ayan",  zhRole: "牛肉丸店 · 手劲最大", enRole: "Beef-ball shop · the strongest hands", color: "#3b3b44" },
    { id: "ahai",  zh: "阿海", en: "Ahai",  zhRole: "渔港 · 在找狮头鹅", enRole: "Harbour · looking for the goose", color: "#2f6f9e" },
    { id: "ajuan", zh: "阿娟", en: "Ajuan", zhRole: "祠堂 · 练对槌", enRole: "Ancestral hall · practising sticks", color: "#d6382e" },
    { id: "arui",  zh: "阿蕊", en: "Arui",  zhRole: "榕树下 · 队里最小", enRole: "Under the banyan · the youngest", color: "#e86f8f" }
  ];

  var prevRecruited = [];
  var refs = null;
  var panelOpen = false;

  function safeGet(key) {
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }

  function getLang() {
    var v = safeGet(LANG_KEY);
    if (v === "zh" || v === "en") return v;
    var htmlLang = (document.documentElement.lang || "").toLowerCase();
    if (htmlLang.indexOf("zh") === 0) return "zh";
    return "en";
  }

  function isZh() { return getLang() === "zh"; }

  function t(zh, en) { return isZh() ? zh : en; }

  function readRecruited() {
    try {
      var raw = safeGet(STORY_KEY);
      if (!raw) return [];
      var data = JSON.parse(raw);
      if (!data || !Array.isArray(data.recruited)) return [];
      return data.recruited.filter(function (id) {
        return FRIENDS.some(function (f) { return f.id === id; });
      });
    } catch (e) {
      return [];
    }
  }

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  /* ---------------- 开场「缘起」 ---------------- */

  function buildPrologue() {
    var root = el("div", "gj-root gj-prologue");
    root.setAttribute("role", "dialog");
    root.setAttribute("aria-modal", "true");
    root.setAttribute("aria-label", t("缘起", "Where the threads meet"));

    var card = el("div", "gj-prologue-card");

    card.appendChild(el("p", "gj-kicker", "2026 WENZHOU-KEAN GAME LAB GAME JAM · THEME: FATE"));
    card.appendChild(el("h1", "gj-title", t("缘起", "Where the Threads Meet")));
    card.appendChild(el("p", "gj-title-en", t("潮汕小星球 · GAME JAM EDITION", "CHAOSHAN LITTLE PLANET · GAME JAM EDITION")));

    var rule = el("div", "gj-rule");
    rule.appendChild(el("span", "", t("命 · 缘", "FATE")));
    card.appendChild(rule);

    card.appendChild(el("p", "gj-prologue-body", t(
      "潮汕人说，人跟人是有缘的。",
      "In Chaoshan they say people are tied by yuanfen — a thread of fate."
    )));
    card.appendChild(el("p", "gj-prologue-body", t(
      "阿鸿过完元宵就要去深圳了。今晚，是他最后一次站在少年英歌队的头槌位置。天黑之前，把散落在小星球上的六个人一个个喊回来——这不是任务，是缘分最后一次把大家牵到一起。",
      "After the Lantern Festival, Ahong leaves for Shenzhen. Tonight is his last time leading the youth yingge troupe. Before dark, call the six of them back, one by one. It is not a quest; it is fate pulling everyone together one last time."
    )));

    var begin = el("button", "gj-begin", t("出门去", "Head out"));
    begin.type = "button";
    begin.addEventListener("click", hidePrologue);
    card.appendChild(begin);

    card.appendChild(el("p", "gj-prologue-note", t("建议戴上耳机 · 约 10–15 分钟", "Best with headphones · about 10–15 minutes")));
    root.appendChild(card);

    root.addEventListener("click", function (e) {
      if (e.target === root) hidePrologue();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && root.classList.contains("gj-show")) hidePrologue();
    });

    root.style.display = "none";
    document.body.appendChild(root);
    return root;
  }

  function showPrologue() {
    if (!refs || !refs.prologue) return;
    hidePanel();
    refs.prologue.style.display = "grid";
    void refs.prologue.offsetWidth;
    refs.prologue.classList.add("gj-show");
    refs.prologue.classList.remove("gj-hide");
    try { sessionStorage.setItem(SEEN_KEY, "1"); } catch (e) {}
    var btn = refs.prologue.querySelector(".gj-begin");
    if (btn && btn.focus) btn.focus();
  }

  function hidePrologue() {
    if (!refs || !refs.prologue) return;
    var node = refs.prologue;
    node.classList.remove("gj-show");
    node.classList.add("gj-hide");
    setTimeout(function () {
      node.style.display = "none";
      node.classList.remove("gj-hide");
    }, 720);
  }

  /* ---------------- 六条缘线面板 ---------------- */

  function buildPanel() {
    var tab = el("button", "gj-tab");
    tab.type = "button";
    tab.setAttribute("aria-label", t("打开六条缘线", "Open the six threads of fate"));
    tab.innerHTML = "";
    var char = el("span", "gj-tab-char", t("缘", "缘"));
    var count = el("span", "gj-tab-count", "0/6");
    tab.appendChild(char);
    tab.appendChild(count);
    tab.addEventListener("click", function () {
      if (panelOpen) hidePanel(); else showPanel();
    });

    var mask = el("div", "gj-panel-mask");
    mask.addEventListener("click", hidePanel);

    var panel = el("aside", "gj-panel");
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-modal", "true");
    panel.setAttribute("aria-label", t("六条缘线", "Six Threads of Fate"));

    var head = el("div", "gj-panel-head");
    head.appendChild(el("p", "gj-panel-kicker", "2026 WKU GAME JAM · FATE / 缘"));
    head.appendChild(el("h2", "gj-panel-title", t("六条缘线", "Six Threads of Fate")));
    head.appendChild(el("p", "gj-panel-sub", t(
      "天黑前，把散落的人一个个喊回来。",
      "Before dark, call each of them home, one by one."
    )));

    var close = el("button", "gj-close", "×");
    close.type = "button";
    close.setAttribute("aria-label", t("关闭", "Close"));
    close.addEventListener("click", hidePanel);
    head.appendChild(close);
    panel.appendChild(head);

    var list = el("ul", "gj-threads");
    FRIENDS.forEach(function (f) {
      var li = el("li", "gj-thread");
      li.setAttribute("data-friend", f.id);
      li.style.setProperty("--gj-thread-color", f.color);

      var node = el("span", "gj-node");
      var body = el("div", "gj-thread-body");
      var name = el("span", "gj-thread-name", isZh() ? f.zh : f.en);
      var role = el("span", "gj-thread-role", isZh() ? f.zhRole : f.enRole);
      body.appendChild(name);
      body.appendChild(role);
      var state = el("span", "gj-thread-state", t("未到", "away"));

      li.appendChild(node);
      li.appendChild(body);
      li.appendChild(state);
      list.appendChild(li);
    });
    panel.appendChild(list);

    var foot = el("div", "gj-panel-foot");
    var note = el("p", "gj-theme-note");
    note.setAttribute("data-gj-note", "1");
    foot.appendChild(note);

    var replay = el("button", "gj-replay", t("再看一遍缘起", "Replay the opening"));
    replay.type = "button";
    replay.addEventListener("click", showPrologue);
    foot.appendChild(replay);
    panel.appendChild(foot);

    document.body.appendChild(mask);
    document.body.appendChild(panel);
    document.body.appendChild(tab);

    return { tab: tab, count: count, char: char, mask: mask, panel: panel, list: list, note: note };
  }

  function showPanel() {
    if (!refs) return;
    panelOpen = true;
    updatePanel(true);
    refs.mask.classList.add("gj-open");
    refs.panel.classList.add("gj-open");
    refs.panel.setAttribute("aria-hidden", "false");
    var close = refs.panel.querySelector(".gj-close");
    if (close && close.focus) close.focus();
  }

  function hidePanel() {
    if (!refs) return;
    panelOpen = false;
    refs.mask.classList.remove("gj-open");
    refs.panel.classList.remove("gj-open");
    refs.panel.setAttribute("aria-hidden", "true");
  }

  function updatePanel(force) {
    if (!refs) return;
    var recruited = readRecruited();
    var n = recruited.length;

    refs.count.textContent = n + "/6";
    refs.tab.classList.toggle("gj-all", n >= 6);

    var litIds = {};
    recruited.forEach(function (id) { litIds[id] = true; });

    FRIENDS.forEach(function (f) {
      var li = refs.list.querySelector('[data-friend="' + f.id + '"]');
      if (!li) return;
      var lit = !!litIds[f.id];
      var wasLit = li.classList.contains("gj-lit");
      li.classList.toggle("gj-lit", lit);
      var state = li.querySelector(".gj-thread-state");
      if (state) state.textContent = lit ? t("已到", "here") : t("未到", "away");

      if (lit && !wasLit && prevRecruited.indexOf(f.id) < 0) {
        li.classList.remove("gj-just");
        void li.offsetWidth;
        li.classList.add("gj-just");
      }
    });

    var all = n >= 6;
    refs.note.innerHTML = "";
    if (all) {
      var seal = el("span", "gj-seal", t("缘圆", "FULL CIRCLE"));
      refs.note.appendChild(seal);
      refs.note.appendChild(document.createTextNode(t(
        " 六个人都到齐了。今晚的鼓，是打给彼此的。",
        " All six are here. Tonight's drums are for each other."
      )));
    } else {
      refs.note.appendChild(document.createTextNode(t(
        "《潮汕小星球》把「命运」放进一天里：阿鸿要离开，英歌队要最后一次聚齐。你喊的每一声、帮的每一个忙、喝下的每一杯茶，都是在把散开的缘重新系上。",
        "Chaoshan Little Planet folds fate into a single day: Ahong is leaving, and the troupe must gather one last time. Every call, every favour, every cup of tea ties the loose threads back together."
      )));
    }

    if (force || getLang() !== refs.lastLang) {
      refs.lastLang = getLang();
      refs.char.textContent = t("缘", "缘");
      refs.tab.setAttribute("aria-label", t("打开六条缘线", "Open the six threads of fate"));
      refs.panel.setAttribute("aria-label", t("六条缘线", "Six Threads of Fate"));
      refs.panel.querySelector(".gj-panel-title").textContent = t("六条缘线", "Six Threads of Fate");
      refs.panel.querySelector(".gj-panel-sub").textContent = t(
        "天黑前，把散落的人一个个喊回来。",
        "Before dark, call each of them home, one by one."
      );
      var close = refs.panel.querySelector(".gj-close");
      if (close) close.setAttribute("aria-label", t("关闭", "Close"));
      refs.list.querySelectorAll(".gj-thread").forEach(function (li) {
        var f = FRIENDS.filter(function (x) { return x.id === li.getAttribute("data-friend"); })[0];
        if (!f) return;
        li.querySelector(".gj-thread-name").textContent = isZh() ? f.zh : f.en;
        li.querySelector(".gj-thread-role").textContent = isZh() ? f.zhRole : f.enRole;
      });
      refs.panel.querySelector(".gj-replay").textContent = t("再看一遍缘起", "Replay the opening");
      if (refs.prologue) {
        refs.prologue.setAttribute("aria-label", t("缘起", "Where the threads meet"));
        refs.prologue.querySelector(".gj-title").textContent = t("缘起", "Where the Threads Meet");
        refs.prologue.querySelector(".gj-title-en").textContent = t("潮汕小星球 · GAME JAM EDITION", "CHAOSHAN LITTLE PLANET · GAME JAM EDITION");
        refs.prologue.querySelector(".gj-rule span").textContent = t("命 · 缘", "FATE");
        var bodies = refs.prologue.querySelectorAll(".gj-prologue-body");
        if (bodies[0]) bodies[0].textContent = t(
          "潮汕人说，人跟人是有缘的。",
          "In Chaoshan they say people are tied by yuanfen — a thread of fate."
        );
        if (bodies[1]) bodies[1].textContent = t(
          "阿鸿过完元宵就要去深圳了。今晚，是他最后一次站在少年英歌队的头槌位置。天黑之前，把散落在小星球上的六个人一个个喊回来——这不是任务，是缘分最后一次把大家牵到一起。",
          "After the Lantern Festival, Ahong leaves for Shenzhen. Tonight is his last time leading the youth yingge troupe. Before dark, call the six of them back, one by one. It is not a quest; it is fate pulling everyone together one last time."
        );
        var begin = refs.prologue.querySelector(".gj-begin");
        if (begin) begin.textContent = t("出门去", "Head out");
        var noteEl = refs.prologue.querySelector(".gj-prologue-note");
        if (noteEl) noteEl.textContent = t("建议戴上耳机 · 约 10–15 分钟", "Best with headphones · about 10–15 minutes");
      }
      prevRecruited = recruited.slice();
    }
  }

  /* ---------------- 启动 ---------------- */

  function init() {
    if (document.querySelector(".gj-prologue")) return;

    refs = { prologue: buildPrologue() };
    var panelRefs = buildPanel();
    Object.keys(panelRefs).forEach(function (k) { refs[k] = panelRefs[k]; });
    refs.lastLang = getLang();

    updatePanel(true);

    // 存档/语言变化时刷新（同一页面内 storage 事件不会触发，用轻量轮询）
    setInterval(function () {
      if (panelOpen) updatePanel(false);
      else {
        var n = readRecruited().length;
        if (refs.count.textContent !== n + "/6") updatePanel(false);
        else if (getLang() !== refs.lastLang) updatePanel(true);
      }
    }, 800);

    // 等游戏加载层结束后再显示缘起，避免被 loading 遮住
    var firstLoad = document.getElementById("first-load");
    var shown = false;
    var reveal = function () {
      if (shown) return;
      shown = true;
      var seen = false;
      try { seen = sessionStorage.getItem(SEEN_KEY) === "1"; } catch (e) {}
      var skip = /[?&]skipintro=1/.test(location.search);
      if (!seen && !skip) showPrologue();
    };

    if (!firstLoad) {
      setTimeout(reveal, 1200);
      return;
    }
    if (firstLoad.classList.contains("done")) {
      setTimeout(reveal, 600);
    } else {
      var mo = new MutationObserver(function () {
        if (firstLoad.classList.contains("done")) {
          mo.disconnect();
          setTimeout(reveal, 900);
        }
      });
      mo.observe(firstLoad, { attributes: true, attributeFilter: ["class"] });
      // 兜底：加载层一直不消失也要能看到主题
      setTimeout(reveal, 20000);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  // 便于自动化测试 / 手动调试
  window.__GJ__ = {
    open: showPanel,
    close: hidePanel,
    intro: showPrologue,
    friends: FRIENDS,
    recruited: readRecruited
  };
})();
