(function () {
  "use strict";
  var D = window.DATA;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(s, el) { return (el || document).querySelector(s); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function ord(n) { var s = ["th", "st", "nd", "rd"], v = n % 100; return n + (s[(v - 20) % 10] || s[v] || s[0]); }
  function fmt(n, d) { return Number(n).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }); }

  if ($("#bars")) (function () {
  /* ================= HERO: 19 banks ================= */
  var METRICS = {
    cpd: { d: 1, unit: "", better: "low", label: "complaints per $1B of deposits",
      say: function (b, v, r, n) {
        return who(b) + " gets " + num(v) + " complaints for every $1 billion it holds in deposits, " +
          rk(r, n, "fewest", "most", "fewest", "most") + " of the " + n + " biggest consumer banks.";
      } },
    card: { d: 1, unit: "", better: "low", label: "card complaints per $1B of card loans",
      say: function (b, v, r, n) {
        if (v == null) return who(b) + " doesn't have a big credit card business, so there's nothing to compare here. Pick another bank.";
        var tail = r === 1 ? "No other big card issuer gets fewer." : r === n ? "That's more than any other big card issuer." :
          r === 2 ? "Only one of the " + n + " big card issuers gets fewer." :
          (r - 1) + " of the " + n + " big card issuers get fewer.";
        return who(b) + " gets " + num(v) + " credit card complaints per $1 billion of card loans. " + tail;
      } },
    mb: { d: 1, unit: "%", better: "high", label: "complaints that ended with money back",
      say: function (b, v, r, n) {
        return num(v + "%") + " of complaints about " + who(b) + " ended with the customer getting money back, " +
          rk(r, n, "highest", "lowest", "highest", "lowest") + " of the " + n + ".";
      } },
    roa: { d: 2, unit: "%", better: "high", label: "return on assets, annualized",
      say: function (b, v, r, n) {
        return who(b) + " earns " + num(v + "%") + " a year on its assets, " +
          rk(r, n, "highest", "lowest", "highest", "lowest") + " of the " + n + ".";
      } },
    nco: { d: 2, unit: "%", better: "low", label: "loans written off as losses, annualized",
      say: function (b, v, r, n) {
        return who(b) + " is writing off " + num(v + "%") + " of its loans a year as losses, " +
          rk(r, n, "lowest", "highest", "lowest", "highest") + " of the " + n + ".";
      } }
  };
  function rk(r, n, best, worst, bestWord, worstWord) {
    if (r === 1) return "the " + best;
    if (r === n) return "the " + worst;
    return r <= (n + 1) / 2 ? "the " + ord(r) + " " + bestWord : "the " + ord(n - r + 1) + " " + worstWord;
  }
  function who(b) { return '<span class="who">' + esc(b) + "</span>"; }
  function num(v) { return '<span class="num">' + v + "</span>"; }

  var state = { m: "cpd", bank: "JPMorgan Chase" };
  var bars = $("#bars"), claim = $("#claim");

  function sorted(m) {
    var cfg = METRICS[m];
    var have = D.banks.filter(function (b) { return b[m] != null; });
    var none = D.banks.filter(function (b) { return b[m] == null; });
    have.sort(function (a, b) { return cfg.better === "low" ? a[m] - b[m] : b[m] - a[m]; });
    return { list: have.concat(none), n: have.length };
  }

  function median(arr) { var s = arr.slice().sort(function (a, b) { return a - b; }), h = s.length >> 1; return s.length % 2 ? s[h] : (s[h - 1] + s[h]) / 2; }

  function drawHero(animate) {
    var m = state.m, cfg = METRICS[m], s = sorted(m);
    var vals = s.list.filter(function (b) { return b[m] != null; }).map(function (b) { return b[m]; });
    var max = Math.max.apply(null, vals) * 1.12, med = median(vals);
    bars.innerHTML = "";
    var rows = [];
    s.list.forEach(function (b) {
      var btn = document.createElement("button");
      btn.className = "row" + (b.n === state.bank ? " sel" : "") + (b[m] == null ? " na" : "");
      btn.type = "button";
      var v = b[m];
      btn.setAttribute("aria-pressed", b.n === state.bank ? "true" : "false");
      btn.setAttribute("aria-label", b.n + ": " + (v == null ? "no large card business" : fmt(v, cfg.d) + cfg.unit + " " + cfg.label));
      var w = v == null ? 0 : (v / max) * 100;
      btn.innerHTML = '<span class="name">' + esc(b.n) + '</span><span class="track"><span class="fill"></span><span class="val">' +
        (v == null ? "no big card business" : fmt(v, cfg.d) + cfg.unit) + "</span></span>";
      btn.addEventListener("click", function () { state.bank = b.n; drawHero(false); });
      bars.appendChild(btn);
      rows.push([btn, w]);
    });
    var medEl = document.createElement("span");
    medEl.className = "median";
    var lab = document.createElement("p");
    lab.className = "medlab";
    lab.textContent = "Dashed line: the middle bank, " + fmt(med, cfg.d) + cfg.unit;
    bars.appendChild(lab);

    function place(scale) {
      rows.forEach(function (r) {
        var w = r[1] * scale;
        $(".fill", r[0]).style.width = w + "%";
        $(".val", r[0]).style.left = "calc(" + w + "% + 6px)";
      });
      var track = $(".track", rows[0][0]);
      track.appendChild(medEl);
      medEl.style.left = ((med / max) * 100 * scale) + "%";
    }
    // the median marker is drawn in the first row's track and stretched to cover the whole chart
    if (animate && !reduce) {
      place(0);
      requestAnimationFrame(function () { requestAnimationFrame(function () { place(1); }); });
    } else { place(1); }
    sizeMedian(rows);

    var me = D.banks.filter(function (b) { return b.n === state.bank; })[0];
    var rank = s.list.indexOf(me) + 1;
    claim.innerHTML = cfg.say(me.n, me[m] == null ? null : fmt(me[m], cfg.d), rank, s.n);

    Array.prototype.forEach.call(document.querySelectorAll(".metrics button"), function (b) {
      b.setAttribute("aria-checked", b.dataset.m === m ? "true" : "false");
      b.tabIndex = b.dataset.m === m ? 0 : -1;
    });
  }
  function sizeMedian(rows) {
    var first = rows[0][0], have = rows.filter(function (r) { return !r[0].classList.contains("na"); }), last = have[have.length - 1][0];
    var med = $(".median", bars);
    if (!med) return;
    var h = last.getBoundingClientRect().bottom - first.getBoundingClientRect().top;
    med.style.bottom = "auto";
    med.style.height = (h - 2) + "px";
  }

  var metricBtns = document.querySelectorAll(".metrics button");
  Array.prototype.forEach.call(metricBtns, function (b, i) {
    b.addEventListener("click", function () { state.m = b.dataset.m; drawHero(true); });
    b.addEventListener("keydown", function (e) {
      var k = e.key, j = null;
      if (k === "ArrowRight" || k === "ArrowDown") j = (i + 1) % metricBtns.length;
      if (k === "ArrowLeft" || k === "ArrowUp") j = (i - 1 + metricBtns.length) % metricBtns.length;
      if (j !== null) { e.preventDefault(); metricBtns[j].click(); metricBtns[j].focus(); }
    });
  });
  drawHero(true);
  window.addEventListener("resize", function () { drawHero(false); });

  })();

  if ($("#merger")) (function () {
  /* ================= MERGER ================= */
  var M = null, selA = $("#mA"), selB = $("#mB");
  fetch("merger.json").then(function (r) { return r.json(); }).then(function (j) {
    M = j;
    M.banks.forEach(function (n, i) {
      selA.add(new Option(n, i)); selB.add(new Option(n, i));
    });
    selA.value = M.banks.indexOf("PNC"); selB.value = M.banks.indexOf("Truist");
    selA.addEventListener("change", merge); selB.addEventListener("change", merge);
    merge();
  }).catch(function () { $("#mOut").textContent = "The merger data didn't load. Try refreshing the page."; });

  function merge() {
    var a = +selA.value, b = +selB.value, out = $("#mOut"), list = $("#mList");
    if (a === b) { out.textContent = "Pick two different banks."; list.innerHTML = ""; return; }
    var hits = [];
    M.counties.forEach(function (c) {
      var sa = c[4][a], sb = c[4][b];
      if (sa && sb) {
        var add = 2 * sa * sb, after = c[2] + add;
        hits.push({ name: c[0], st: c[1], before: c[2], after: after, add: add, dep: c[3], flag: after > 1800 && add > 200 });
      }
    });
    var A = esc(M.banks[a]), B = esc(M.banks[b]);
    if (!hits.length) {
      out.innerHTML = A + " and " + B + " don't have branches in any of the same counties, so this merger wouldn't reduce competition anywhere.";
      list.innerHTML = ""; return;
    }
    var flagged = hits.filter(function (h) { return h.flag; }).length;
    hits.sort(function (x, y) { return y.add - x.add; });
    out.innerHTML = A + " and " + B + " both have branches in <b>" + fmt(hits.length, 0) + "</b> " + (hits.length === 1 ? "county" : "counties") + ". " +
      (flagged ? "In <b class=\"flag\">" + flagged + "</b> of them, the merger would fail the competition screen." : "None of them would fail the competition screen.") +
      " These counties change the most:";
    var top = hits.slice(0, 6);
    var html = '<div class="mlegend"><span><span class="key before"></span>HHI before</span><span><span class="key after"></span>Added by merger</span><span><span class="key screen"></span>1,800 screen</span></div>';
    top.forEach(function (h) {
      var bw = Math.min(h.before, 10000) / 100, aw = Math.min(h.after, 10000) / 100;
      html += '<div class="county"><div class="cn">' + esc(h.name) + ", " + esc(h.st) +
        '<small>HHI ' + fmt(h.before, 0) + " to " + fmt(h.after, 0) + (h.flag ? ' <span class="flag">flagged</span>' : "") + '</small></div>' +
        '<div class="hhibar" role="img" aria-label="HHI rises from ' + fmt(h.before, 0) + " to " + fmt(h.after, 0) + '"><span class="a" style="width:' + aw + '%"></span><span class="b" style="width:' + bw + '%"></span><span class="line" style="left:18%"></span></div></div>';
    });
    list.innerHTML = html;
  }

  })();

  if ($("#cutoff")) (function () {
  /* ================= CUTOFF ================= */
  var C = D.cc, cut = $("#cut"), hist = $("#hist");
  var lastBin = C.bins.length - 2;
  while (lastBin > 0 && C.bad[lastBin] + C.good[lastBin] === 0) lastBin--;
  var nb = lastBin + 1, totBad = C.bad.reduce(function (a, b) { return a + b; }, 0), totGood = C.good.reduce(function (a, b) { return a + b; }, 0);
  var maxStack = 0;
  for (var i = 0; i < nb; i++) maxStack = Math.max(maxStack, C.bad[i] + C.good[i]);
  var xMax = C.bins[nb];
  cut.max = Math.min(+cut.max, xMax - 0.02);

  function drawHist() {
    var W = 520, H = 200, pad = 22, cw = (W - 8) / nb, c = +cut.value;
    var svg = '<svg viewBox="0 0 ' + W + " " + (H + pad) + '" role="img" aria-label="Predicted default risk for 9,000 test customers, split by whether they defaulted">';
    var cx = (c / xMax) * (W - 8) + 4;
    svg += '<rect x="' + cx + '" y="0" width="' + (W - 4 - cx) + '" height="' + H + '" fill="#b8770f" opacity="0.07"/>';
    for (var i = 0; i < nb; i++) {
      var x = 4 + i * cw, g = C.good[i], b = C.bad[i];
      var hg = (g / maxStack) * (H - 10), hb = (b / maxStack) * (H - 10);
      var dim = C.bins[i] < c - 1e-9 ? ' opacity="0.45"' : "";
      if (hg > 0) svg += '<rect x="' + (x + 1) + '" y="' + (H - hg) + '" width="' + (cw - 2) + '" height="' + hg + '" fill="#008a9e"' + dim + "/>";
      if (hb > 0) svg += '<rect x="' + (x + 1) + '" y="' + (H - hg - hb - (hg > 0 ? 2 : 0)) + '" width="' + (cw - 2) + '" height="' + hb + '" fill="#b8770f"' + dim + "/>";
    }
    svg += '<line x1="4" x2="' + (W - 4) + '" y1="' + H + '" y2="' + H + '" stroke="#d8ddd8"/>';
    [0, 0.2, 0.4, 0.6, 0.8].forEach(function (t) {
      if (t > xMax) return;
      var tx = (t / xMax) * (W - 8) + 4;
      svg += '<text x="' + tx + '" y="' + (H + 16) + '" font-size="11" fill="#6f7a84" text-anchor="' + (t === 0 ? "start" : "middle") + '">' + Math.round(t * 100) + "%</text>";
    });
    svg += '<line x1="' + cx + '" x2="' + cx + '" y1="0" y2="' + H + '" stroke="#18212b" stroke-width="2"/>';
    svg += '<rect x="' + (cx - 5) + '" y="0" width="10" height="16" rx="3" fill="#18212b"/>';
    svg += "</svg>";
    hist.innerHTML = svg;

    var fb = 0, fg = 0;
    for (var j = 0; j < nb; j++) if (C.bins[j] >= c - 1e-9) { fb += C.bad[j]; fg += C.good[j]; }
    var flagged = fb + fg;
    $("#cutVal").textContent = Math.round(c * 100) + "%";
    var out = $("#cutOut");
    if (!flagged) { out.textContent = "Nobody is above this line."; return; }
    var caught = Math.round((fb / totBad) * 100), share = Math.round((flagged / (totBad + totGood)) * 100);
    var wrong = Math.round((fg / flagged) * 10);
    out.innerHTML = "You'd flag <b>" + fmt(flagged, 0) + "</b> customers (" + share + "%) and catch <b>" + caught + "%</b> of the people who went on to default. " +
      "But " + (wrong === 0 ? "almost none" : "<b>" + wrong + " in 10</b>") + " of the people you flag would have paid on time.";
  }
  cut.addEventListener("input", drawHist);
  function dragTo(e) {
    var svg = $("svg", hist); if (!svg) return;
    var r = svg.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 520;
    var v = Math.round(((x - 4) / 512 * xMax) / 0.02) * 0.02;
    v = Math.max(+cut.min, Math.min(+cut.max, v));
    cut.value = v.toFixed(2); drawHist();
  }
  var dragging = false;
  hist.addEventListener("pointerdown", function (e) { dragging = true; hist.setPointerCapture(e.pointerId); dragTo(e); });
  hist.addEventListener("pointermove", function (e) { if (dragging) dragTo(e); });
  hist.addEventListener("pointerup", function () { dragging = false; });
  drawHist();

  })();

  if ($("#search")) (function () {
  /* ================= SEARCH (BM25) ================= */
  var STOP = "a an the and or but if of to in on at for with from by as is was were be been being it its this that these those i me my we our you your they them their he she his her not no so do did does have has had can could would should will just than then there here about into over after before again also am are what when which who how all any some more most other such only own same too very s t don now out up off".split(" ");
  var stopSet = {}; STOP.forEach(function (w) { stopSet[w] = 1; });
  function stem(w) {
    if (w.length > 5 && /ing$/.test(w)) return w.slice(0, -3);
    if (w.length > 4 && /ed$/.test(w)) return w.slice(0, -2);
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + "y";
    if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) return w.slice(0, -1);
    return w;
  }
  function toks(t) {
    return (t.toLowerCase().match(/[a-z0-9]+/g) || []).filter(function (w) { return !stopSet[w] && w !== "redacted"; }).map(stem);
  }
  var docs = null, df = {}, avgdl = 0;
  fetch("complaints.json").then(function (r) { return r.json(); }).then(function (j) {
    docs = j.map(function (d) {
      var tf = {}, tk = toks(d.t + " " + d.i);
      tk.forEach(function (w) { tf[w] = (tf[w] || 0) + 1; });
      Object.keys(tf).forEach(function (w) { df[w] = (df[w] || 0) + 1; });
      avgdl += tk.length;
      return { d: d, tf: tf, len: tk.length };
    });
    avgdl /= docs.length;
    run("charged a late fee after I paid");
  }).catch(function () { $("#sOut").textContent = "The complaints didn't load. Try refreshing the page."; });

  function run(q) {
    if (!docs) return;
    $("#q").value = q;
    var qt = toks(q).filter(function (w, i, a) { return a.indexOf(w) === i; });
    var out = $("#sOut"), list = $("#sList");
    if (!qt.length) { out.textContent = "Type a few words about a banking problem."; list.innerHTML = ""; return; }
    var N = docs.length, k1 = 1.5, b = 0.75;
    var scored = docs.map(function (x) {
      var s = 0;
      qt.forEach(function (w) {
        var f = x.tf[w]; if (!f) return;
        var idf = Math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5));
        s += idf * (f * (k1 + 1)) / (f + k1 * (1 - b + b * x.len / avgdl));
      });
      return { x: x, s: s };
    }).filter(function (r) { return r.s > 0; }).sort(function (p, q2) { return q2.s - p.s; });
    var top = scored.slice(0, 6);
    if (!top.length) { out.textContent = "None of the 600 sample complaints use those words. Try different ones."; list.innerHTML = ""; return; }
    var money = top.filter(function (r) { return r.x.d.m; }).length;
    out.innerHTML = "<b>" + fmt(scored.length, 0) + "</b> of 600 complaints use at least one of these words. Here are the closest " + top.length + ". " +
      (money ? money + " of them ended with money back." : "None of them ended with money back.");
    var qs = {}; qt.forEach(function (w) { qs[w] = 1; });
    list.innerHTML = top.map(function (r) {
      var d = r.x.d;
      var text = esc(d.t).replace(/[A-Za-z0-9]+/g, function (w) { return qs[stem(w.toLowerCase())] ? "<mark>" + w + "</mark>" : w; });
      return '<li><div class="meta"><strong>' + esc(d.b) + "</strong>, " + esc(d.p.toLowerCase()) + ", " + esc(d.i.charAt(0).toLowerCase() + d.i.slice(1)) +
        (d.m ? ' <span class="got">(money back)</span>' : "") + "</div><blockquote>" + text + '</blockquote><a class="more-link" href="https://www.consumerfinance.gov/data-research/consumer-complaints/search/detail/' + d.id + '">Complaint ' + d.id + " on the CFPB site</a></li>";
    }).join("");
  }
  $("#sForm").addEventListener("submit", function (e) { e.preventDefault(); run($("#q").value); });
  Array.prototype.forEach.call(document.querySelectorAll(".tries button"), function (b) {
    b.addEventListener("click", function () { run(b.dataset.q); });
  });
  })();

  /* ================= HOME: pipeline replay ================= */
  if ($("#pRows")) (function () {
    var B = D.stream, rowsEl = $("#pRows"), weekEl = $("#pWeek"), badEl = $("#pBad"), st = $("#pState");
    var stages = document.querySelectorAll(".stages li");
    var M = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    function day(d) { var p = d.split("-"); return M[+p[1] - 1] + " " + (+p[2]) + ", " + p[0]; }
    var total = 0, bad = 0, i = 0;
    function finish() {
      total = B.reduce(function (a, b) { return a + b[2]; }, 0);
      bad = B.reduce(function (a, b) { return a + b[3]; }, 0);
      rowsEl.textContent = fmt(total, 0); weekEl.textContent = day(B[B.length - 1][1]); badEl.textContent = fmt(bad, 0);
      st.classList.add("done"); st.lastChild.textContent = "Up to date";
      Array.prototype.forEach.call(stages, function (s) { s.classList.add("on"); });
    }
    if (reduce) { finish(); return; }
    var step = 0;
    var flow = setInterval(function () {
      Array.prototype.forEach.call(stages, function (s, k) { s.classList.toggle("on", k === step % stages.length); });
      step++;
    }, 260);
    var tick = setInterval(function () {
      if (i >= B.length) { clearInterval(tick); clearInterval(flow); finish(); return; }
      total += B[i][2]; bad += B[i][3];
      rowsEl.textContent = fmt(total, 0); weekEl.textContent = day(B[i][0]); badEl.textContent = fmt(bad, 0);
      i++;
    }, 190);
  })();

  /* ================= HOME: journey ================= */
  if ($(".journey")) (function () {
    var chs = document.querySelectorAll(".ch"), body = $(".j-body"), fill = $(".rail-fill");
    if (!("IntersectionObserver" in window) || reduce) {
      Array.prototype.forEach.call(chs, function (c) { c.classList.add("seen"); });
      if (fill) fill.style.height = "100%";
      return;
    }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) e.target.classList.add("seen"); });
    }, { rootMargin: "0px 0px -30% 0px" });
    Array.prototype.forEach.call(chs, function (c) { io.observe(c); });
    function prog() {
      var r = body.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (vh * 0.7 - r.top) / r.height));
      fill.style.height = (p * 100) + "%";
    }
    window.addEventListener("scroll", prog, { passive: true });
    window.addEventListener("resize", prog);
    prog();
  })();

  /* ================= PROJECTS: filters ================= */
  if ($(".filters")) (function () {
    var btns = document.querySelectorAll(".filters button");
    var items = document.querySelectorAll(".fitem, .pgroup .rows li");
    function apply(f) {
      Array.prototype.forEach.call(btns, function (b) { b.setAttribute("aria-pressed", b.dataset.f === f ? "true" : "false"); });
      var shown = 0;
      Array.prototype.forEach.call(items, function (it) {
        var ok = f === "all" || (" " + it.dataset.cat + " ").indexOf(" " + f + " ") > -1;
        it.hidden = !ok; if (ok) shown++;
      });
      Array.prototype.forEach.call(document.querySelectorAll(".pgroup"), function (g) {
        g.hidden = !g.querySelector(".rows li:not([hidden])");
      });
      $(".empty").hidden = shown > 0;
    }
    Array.prototype.forEach.call(btns, function (b) { b.addEventListener("click", function () { apply(b.dataset.f); }); });
  })();

})();
