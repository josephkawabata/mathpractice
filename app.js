(function () {
  var DATA = window.STILLMATH;
  var QS = DATA.questions, GROUPS = DATA.groups;
  var COURSES = [
    { id: "348", name: "MATH 348", full: "Numerical Methods" },
    { id: "365", name: "ECON 365", full: "Econometrics I" },
    { id: "366", name: "ECON 366", full: "Econometrics II" },
    { id: "468", name: "ECON 468", full: "Financial Econometrics" },
    { id: "457", name: "STAT 457", full: "Time Series Analysis" },
    { id: "450", name: "STAT 450", full: "Mathematical Statistics II" }
  ];
  var KEY = "stillmath.progress.v1", FKEY = "stillmath.filter.v1";
  var app = document.getElementById("app");
  var byId = {};
  QS.forEach(function (q) { byId[q.id] = q; });

  /* ---------- storage ---------- */
  function load(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private mode */ } }
  var progress = load(KEY, {});
  var filter = load(FKEY, "all");
  if (filter !== "all" && !COURSES.some(function (c) { return c.id === filter; })) filter = "all";

  function status(id) { return (progress[id] && progress[id].s) || "new"; }
  function setStatus(id, s, tried) {
    var p = progress[id] || { s: "new", n: 0 };
    if (tried) p.n++;
    var rank = { "new": 0, tried: 1, revealed: 2, solved: 3 };
    if (rank[s] > rank[p.s]) p.s = s;
    progress[id] = p; save(KEY, progress);
  }

  /* ---------- helpers ---------- */
  function el(tag, attrs, html) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "class") n.className = attrs[k]; else n.setAttribute(k, attrs[k]);
    });
    if (html != null) n.innerHTML = html;
    return n;
  }
  function typeset(node) {
    if (window.renderMathInElement) {
      window.renderMathInElement(node, {
        delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }],
        throwOnError: false
      });
    }
  }
  function inFilter(q) { return filter === "all" || q.tags.indexOf(filter) >= 0; }
  function groupQs(gid) { return QS.filter(function (q) { return q.g === gid; }); }
  // Strings always apply. Objects apply only when tags or courses include the filter.
  function coreApplies(item) {
    if (filter === "all" || !item || typeof item !== "object") return true;
    var tags = item.tags || item.courses;
    if (!tags || !tags.length) return true;
    return tags.indexOf(filter) >= 0;
  }
  function coreHtml(item) { return typeof item === "string" ? item : (item.text || ""); }
  function placement(q) {
    var all = groupQs(q.g);
    var list = all.filter(inFilter);
    if (list.indexOf(q) < 0) list = all;
    return { list: list, idx: list.indexOf(q) + 1, total: list.length };
  }
  function courseChip(id) {
    var c = COURSES.filter(function (x) { return x.id === id; })[0];
    return '<span class="chip" title="' + c.name + ' ' + c.full + '">' + c.name.replace(" ", "&nbsp;") + "</span>";
  }
  function groupTitle(gid) { return GROUPS.filter(function (g) { return g.id === gid; })[0].title; }

  /* ---------- checking ---------- */
  function mulberry(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function parseNumber(s) {
    var v = MathParse.parse(s, [])({});
    if (typeof v !== "number" || !isFinite(v)) throw new Error("value");
    return v;
  }
  function checkExpr(q, s) {
    var ref = MathParse.parse(q.answer, q.vars);
    var usr = MathParse.parse(s, q.vars);
    var rnd = mulberry(12345), good = 0;
    for (var i = 0; i < 24; i++) {
      var env = {};
      q.vars.forEach(function (v) { env[v] = q.dom[0] + (q.dom[1] - q.dom[0]) * rnd(); });
      var a = ref(env), b = usr(env);
      if (!isFinite(a)) continue;
      if (typeof b !== "number" || !isFinite(b)) return false;
      if (Math.abs(a - b) > 1e-6 * (1 + Math.abs(a))) return false;
      good++;
    }
    return good >= 6;
  }
  // returns true / false / throws on unreadable input
  function check(q, input) {
    if (q.type === "num") return Math.abs(parseNumber(input) - q.answer) <= q.tol + 1e-12;
    if (q.type === "expr") return checkExpr(q, input);
    if (q.type === "mat") {
      var ok = true;
      for (var i = 0; i < q.rows; i++) for (var j = 0; j < q.cols; j++) {
        var v = parseNumber(input[i][j]);
        if (Math.abs(v - q.answer[i][j]) > q.tol + 1e-12) ok = false;
      }
      return ok;
    }
    if (q.type === "choice") return input === q.answer;
    return false;
  }

  /* ---------- views ---------- */
  function renderHome() {
    document.title = "All the math you should still be able to do";
    app.innerHTML = "";
    var intro = el("section", { class: "intro" });
    intro.innerHTML =
      "<h1>All the math you should still be able to do</h1>" +
      "<p>In Calculus II you learn many special ways to solve integrals. Later, you only need a few. " +
      "This site keeps the math that stays useful for the last five courses of a Financial Mathematics and Economics degree. " +
      "Each group has a short list of core skills, a note on what is safe to forget, and practice questions.</p>";
    app.appendChild(intro);

    var bar = el("section", { class: "filterbar", "aria-label": "Course filter" });
    bar.appendChild(el("div", { class: "label" }, "Show exercises for"));
    var chips = el("div", { class: "filters" });
    function mk(id, label, title) {
      var b = el("button", { type: "button", class: "fbtn" + (filter === id ? " on" : ""), "data-course": id, title: title || label }, label);
      b.addEventListener("click", function () { filter = id; save(FKEY, filter); renderHome(); window.scrollTo(0, 0); });
      chips.appendChild(b);
    }
    mk("all", "All courses");
    COURSES.forEach(function (c) { mk(c.id, c.name.replace(" ", "\u00a0"), c.name + " " + c.full); });
    bar.appendChild(chips);
    var shown = QS.filter(inFilter), solved = shown.filter(function (q) { return status(q.id) === "solved"; }).length;
    bar.appendChild(el("div", { class: "count", id: "filter-count" }, shown.length + " exercises shown, " + solved + " solved"));
    if (filter !== "all") {
      var c = COURSES.filter(function (x) { return x.id === filter; })[0];
      bar.appendChild(el("div", { class: "coursename" }, c.name + ": " + c.full));
    }
    app.appendChild(bar);

    var toc = el("nav", { class: "toc", "aria-label": "Skill groups" });
    var visible = GROUPS.filter(function (g) { return groupQs(g.id).some(inFilter); });
    visible.forEach(function (g, gi) {
      toc.appendChild(el("a", { href: "#/g" + g.id }, (gi + 1) + ". " + g.title));
    });
    app.appendChild(toc);

    visible.forEach(function (g, gi) {
      var sec = el("section", { class: "group", id: "g" + g.id });
      sec.appendChild(el("h2", null, '<span class="num">' + (gi + 1) + "</span> " + g.title));
      var cards = el("div", { class: "cards" });
      var bullets = g.core.filter(coreApplies);
      if (bullets.length) {
        var core = el("div", { class: "card core" }, "<h3>What you should still be able to do</h3>");
        var ul = el("ul");
        bullets.forEach(function (c) { ul.appendChild(el("li", null, coreHtml(c))); });
        core.appendChild(ul);
        cards.appendChild(core);
      }
      cards.appendChild(el("div", { class: "card forget" }, "<h3>Safe to forget</h3><p>" + g.forget + "</p>"));
      sec.appendChild(cards);
      var list = groupQs(g.id).filter(inFilter);
      var grid = el("div", { class: "grid", role: "list" });
      list.forEach(function (q, i) {
        var n = i + 1;
        var a = el("a", { href: "#/q/" + q.id, role: "listitem", class: "sq s-" + status(q.id),
          "aria-label": "Exercise " + n + ", " + status(q.id) + ", courses " + q.tags.join(" ") },
          '<span class="n">' + n + '</span><span class="t">' + q.tags.join(" ") + "</span>");
        grid.appendChild(a);
      });
      sec.appendChild(grid);
      app.appendChild(sec);
    });
    typeset(app);
    updateFooter();
  }

  function renderQuestion(id) {
    var q = byId[id];
    if (!q) { location.hash = "#/"; return; }
    app.innerHTML = "";
    var place = placement(q);
    var idx = place.idx, total = place.total, list = place.list;
    document.title = "Exercise " + idx + ": " + groupTitle(q.g);
    var back = el("a", { class: "back", href: "#/g" + q.g }, "\u2190 " + groupTitle(q.g));
    app.appendChild(back);

    var box = el("section", { class: "qbox" });
    box.appendChild(el("div", { class: "qmeta" },
      "<span>Exercise " + idx + " of " + total + "</span>" + q.tags.map(courseChip).join(" ")));
    var prompt = el("div", { class: "prompt", id: "prompt" }, q.prompt);
    box.appendChild(prompt);

    var form = el("form", { class: "answer", autocomplete: "off", novalidate: "novalidate" });
    var inputs = [];
    var fmt = "";
    if (q.type === "num") {
      var i1 = el("input", { type: "text", inputmode: "text", id: "ans", "aria-label": "Your answer", autocapitalize: "off", autocorrect: "off", spellcheck: "false" });
      form.appendChild(i1); inputs.push(i1);
      fmt = "Enter a number. Fractions such as 3/4 and constants such as pi and e are accepted.";
    } else if (q.type === "expr") {
      var i2 = el("input", { type: "text", id: "ans", "aria-label": "Your answer", autocapitalize: "off", autocorrect: "off", spellcheck: "false", class: "wide" });
      form.appendChild(i2); inputs.push(i2);
      fmt = "Enter an expression in " + q.vars.join(", ") + ". Use ^ for powers, * for products, ln() or log() for the natural log, and exp() for $e^x$.";
    } else if (q.type === "mat") {
      var mwrap = el("div", { class: "matrix", style: "grid-template-columns: repeat(" + q.cols + ", minmax(3.2rem, 5.5rem))" });
      for (var i = 0; i < q.rows; i++) for (var j = 0; j < q.cols; j++) {
        var cell = el("input", { type: "text", "aria-label": "Row " + (i + 1) + ", column " + (j + 1), autocapitalize: "off", autocorrect: "off", spellcheck: "false", "data-r": i, "data-c": j });
        mwrap.appendChild(cell); inputs.push(cell);
      }
      form.appendChild(el("div", { class: "bracket" })).appendChild(mwrap);
      fmt = "Fill every box. Numbers, decimals and fractions such as 3/4 are accepted.";
    } else if (q.type === "choice") {
      var ch = el("div", { class: "choices", role: "radiogroup" });
      q.options.forEach(function (o, k) {
        var lab = el("label", { class: "opt" });
        var r = el("input", { type: "radio", name: "opt", value: k });
        lab.appendChild(r); lab.appendChild(el("span", { class: "otext" }, o));
        ch.appendChild(lab); inputs.push(r);
      });
      form.appendChild(ch);
      fmt = "Choose one answer.";
    }
    var btns = el("div", { class: "btns" });
    var checkBtn = el("button", { type: "submit", class: "primary", id: "check" }, "Check");
    var showBtn = el("button", { type: "button", class: "secondary", id: "show" }, "Show answer");
    btns.appendChild(checkBtn); btns.appendChild(showBtn);
    form.appendChild(btns);
    box.appendChild(form);
    box.appendChild(el("p", { class: "fmt" }, fmt));
    var fb = el("div", { class: "feedback", id: "feedback", role: "status", "aria-live": "polite" });
    box.appendChild(fb);
    var reveal = el("div", { class: "reveal", id: "reveal", hidden: "hidden" });
    box.appendChild(reveal);

    var pos = idx - 1;
    var nav = el("div", { class: "qnav" });
    var prev = pos > 0 ? list[pos - 1] : null, next = pos < list.length - 1 ? list[pos + 1] : null;
    nav.appendChild(prev ? el("a", { href: "#/q/" + prev.id, class: "navbtn", id: "prev" }, "\u2190 Previous") : el("span"));
    nav.appendChild(next ? el("a", { href: "#/q/" + next.id, class: "navbtn", id: "next" }, "Next \u2192") :
      el("a", { href: "#/g" + q.g, class: "navbtn" }, "Back to the list"));
    box.appendChild(nav);
    app.appendChild(box);

    function setFeedback(kind, text) { fb.className = "feedback " + kind; fb.textContent = text; }
    function readInput() {
      if (q.type === "mat") {
        var m = [];
        for (var i = 0; i < q.rows; i++) { m.push([]); for (var j = 0; j < q.cols; j++) m[i].push(inputs[i * q.cols + j].value); }
        for (var a = 0; a < m.length; a++) for (var b = 0; b < m[a].length; b++) if (!m[a][b].trim()) return null;
        return m;
      }
      if (q.type === "choice") {
        var sel = inputs.filter(function (r) { return r.checked; })[0];
        return sel ? parseInt(sel.value, 10) : null;
      }
      var v = inputs[0].value;
      return v.trim() ? v : null;
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var val = readInput();
      if (val === null) { setFeedback("note", q.type === "choice" ? "Choose an answer first." : "Type an answer first."); return; }
      var ok;
      try { ok = check(q, val); }
      catch (e) { setFeedback("note", "I cannot read that answer. Check the format below."); return; }
      if (ok) { setStatus(q.id, "solved", true); setFeedback("good", "Correct."); }
      else { setStatus(q.id, "tried", true); setFeedback("bad", "Not correct. Try again."); }
      updateFooter();
    });
    showBtn.addEventListener("click", function () {
      setStatus(q.id, "revealed", false);
      reveal.hidden = false;
      reveal.innerHTML = "<h3>Answer</h3><div class=\"ansline\">" + (q.type === "choice" ? q.show : "$$" + q.show + "$$") + "</div>" +
        (q.sol ? "<h3>Why</h3><p>" + q.sol + "</p>" : "");
      typeset(reveal);
      showBtn.disabled = true;
      updateFooter();
    });
    typeset(box);
    if (inputs[0] && q.type !== "choice") inputs[0].focus({ preventScroll: true });
    updateFooter();
  }

  function updateFooter() {
    var s = QS.filter(function (q) { return status(q.id) === "solved"; }).length;
    var f = document.getElementById("progress-total");
    if (f) f.textContent = s + " of " + QS.length + " exercises solved";
  }

  /* ---------- routing ---------- */
  function route() {
    var h = location.hash || "#/";
    var m;
    if ((m = /^#\/q\/([\w-]+)$/.exec(h))) { renderQuestion(m[1]); window.scrollTo(0, 0); return; }
    renderHome();
    if ((m = /^#\/g(\d+)$/.exec(h))) {
      var t = document.getElementById("g" + m[1]);
      if (t) t.scrollIntoView();
    }
  }
  window.addEventListener("hashchange", route);
  document.getElementById("reset").addEventListener("click", function () {
    if (confirm("Clear all saved progress on this device?")) { progress = {}; save(KEY, progress); route(); }
  });
  route();
})();
