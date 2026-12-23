/* ryanbourke.github.io — theme switch, wave banner, tap-to-reveal tiles, service anchors. */
(function () {
  "use strict";
  var root = document.documentElement;

  /* ---------- light / dark ---------- */
  function setTheme(t) {
    root.dataset.theme = t;
    try { localStorage.setItem("theme", t); } catch (e) {}
  }

  /* ---------- wave banner ----------
     Shape after bennettlittlejohn.com (Squarespace marquee: wave frequency 4,
     intensity 30, direction right). Pace after heavy-trip.com (Cargo marquee speed 2,
     measured ≈12 px/s at 23 px type → ~0.52 em/s), scaled to our type size. */
  var SPEED_EM = 0.52;
  var FREQ = 2;          // full waves across the viewport (desktop)

  function initWave(nav) {
    var svg = nav.querySelector(".wave-svg");
    var path = nav.querySelector(".wave-path");
    var tp = nav.querySelector("textPath");
    var unit = Array.prototype.slice.call(tp.childNodes);   // one set of items
    var unitLen = 0, offset = 0, last = 0, raf = 0, running = false;
    var reduce = matchMedia("(prefers-reduced-motion: reduce)");

    function layout() {
      var w = nav.clientWidth, h = nav.clientHeight;
      var fs = parseFloat(getComputedStyle(svg.querySelector(".wave-text")).fontSize);
      var amp = Math.min(fs * 0.45, Math.max(4, (h - fs * 1.3) / 2));
      var freq = w < 720 ? 1 : FREQ;
      var mid = h / 2 + fs * 0.35;
      svg.setAttribute("viewBox", "0 0 " + w + " " + h);
      // Smooth sine from cubic Béziers (one per quarter wave) — no straight
      // segments, so glyph rotation changes continuously instead of in steps.
      var q = w / freq / 4;                       // quarter-wave length in px
      var k1 = 0.512286623256592 / (Math.PI / 2), k2 = 1.002313685767899 / (Math.PI / 2);
      var start = -Math.ceil((fs * 3) / (4 * q)) * 4 * q;   // whole waves left of 0
      var d = "M" + start.toFixed(2) + " " + mid.toFixed(2);
      for (var x = start, n = 0; x < w + fs * 3; x += q, n++) {
        var fromPeak = n % 2 === 1;               // quarter starts at a crest/trough
        var sgn = (n % 4 < 2) ? -1 : 1;           // SVG y grows downward
        var c1x, c1y, c2x, c2y;
        if (!fromPeak) { c1x = x + q * k1; c1y = mid + sgn * amp * 0.512286623256592; c2x = x + q * k2; c2y = mid + sgn * amp; }
        else { c1x = x + q * (1 - k2); c1y = mid + sgn * amp; c2x = x + q * (1 - k1); c2y = mid + sgn * amp * 0.512286623256592; }
        var ex = x + q, ey = fromPeak ? mid : mid + sgn * amp;
        d += "C" + [c1x, c1y, c2x, c2y, ex, ey].map(function (v) { return v.toFixed(2); }).join(" ");
      }
      path.setAttribute("d", d);
      var pathLen = path.getTotalLength();

      // measure one set on a straight line
      while (tp.firstChild) tp.removeChild(tp.firstChild);
      unit.forEach(function (n) { tp.appendChild(n.cloneNode(true)); });
      var probe = document.createElementNS("http://www.w3.org/2000/svg", "text");
      probe.setAttribute("class", "wave-text");
      probe.textContent = tp.textContent;
      svg.appendChild(probe);
      unitLen = probe.getComputedTextLength() || 600;
      svg.removeChild(probe);

      var copies = Math.ceil(pathLen / unitLen) + 2;
      for (var i = 1; i < copies; i++) {
        unit.forEach(function (n) {
          var c = n.cloneNode(true);
          if (c.nodeName.toLowerCase() === "a") { c.setAttribute("tabindex", "-1"); c.setAttribute("aria-hidden", "true"); }
          tp.appendChild(c);
        });
      }
      speed = fs * SPEED_EM;
      draw();
    }
    var speed = 15;

    function draw() {
      // left → right: offset grows; start one unit behind so the left edge is covered
      tp.setAttribute("startOffset", (offset % unitLen) - unitLen);
    }
    function tick(t) {
      if (!running) return;
      if (last) offset += ((t - last) / 1000) * speed;
      last = t;
      draw();
      raf = requestAnimationFrame(tick);
    }
    function start() {
      if (running || reduce.matches) return;
      running = true; last = 0; raf = requestAnimationFrame(tick);
    }
    function stop() { running = false; cancelAnimationFrame(raf); }

    var rt;
    window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(layout, 120); });
    document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
    if (reduce.addEventListener) reduce.addEventListener("change", function () { reduce.matches ? stop() : start(); });

    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () {
      layout();
      start();
    });
  }

  /* ---------- services: open the section a link points at ---------- */
  function openFromHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") {
      el.open = true;
      requestAnimationFrame(function () { el.scrollIntoView({ block: "start" }); });
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.querySelector(".theme");
    if (btn) btn.addEventListener("click", function () {
      setTheme(root.dataset.theme === "dark" ? "light" : "dark");
    });

    var wave = document.querySelector(".wave");
    if (wave) initWave(wave);

    // Touch: tap a cover to reveal its details; tap again (or another) to hide.
    var tiles = document.querySelectorAll(".tile figure");
    var hoverable = matchMedia("(hover: hover)").matches;
    if (!hoverable) {
      tiles.forEach(function (f) {
        f.addEventListener("click", function () {
          var open = f.classList.contains("is-open");
          tiles.forEach(function (o) { o.classList.remove("is-open"); });
          if (!open) f.classList.add("is-open");
        });
      });
    }

    openFromHash();
    window.addEventListener("hashchange", openFromHash);
  });
})();
