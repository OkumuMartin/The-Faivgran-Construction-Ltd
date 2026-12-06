/* The Faiv Gran Construction Ltd — interactions (no dependencies) */
(function () {
  "use strict";
  var d = document, root = d.documentElement, w = window;
  root.classList.add("js");
  var mq = function (q) { return w.matchMedia(q).matches; };
  var calm = mq("(prefers-reduced-motion: reduce)");
  var fine = mq("(hover: hover) and (pointer: fine)");
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* ---------- Header: solid after the hero, hides on scroll down ---------- */
  var header = $(".header");
  var lastY = w.scrollY, ticking = false;
  var heroEnd = function () {
    var h = $(".hero, .page-hero");
    return h ? h.offsetHeight - 90 : 10;
  };
  var limit = heroEnd();
  var onScroll = function () {
    var y = w.scrollY;
    if (header && !header.classList.contains("menu-open")) {
      header.classList.toggle("is-solid", y > limit);
      header.classList.toggle("is-hidden", y > lastY && y > limit + 200);
    }
    lastY = y; ticking = false;
  };
  w.addEventListener("scroll", function () { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  w.addEventListener("resize", function () { limit = heroEnd(); }, { passive: true });
  onScroll();

  /* ---------- Mobile menu ---------- */
  var menuBtn = $(".menu-btn");
  if (menuBtn && header) {
    var setMenu = function (open) {
      header.classList.toggle("menu-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.querySelector(".menu-btn__txt").textContent = open ? "Close" : "Menu";
      d.body.style.overflow = open ? "hidden" : "";
      if (!open) onScroll();
      else header.classList.remove("is-hidden");
    };
    menuBtn.addEventListener("click", function () { setMenu(menuBtn.getAttribute("aria-expanded") !== "true"); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && header.classList.contains("menu-open")) { setMenu(false); menuBtn.focus(); } });
    $$(".nav a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  }

  /* ---------- Split headings into masked lines (after fonts load, so lines are measured correctly) ---------- */
  var splitHeading = function (el) {
    var original = el.innerHTML;
    var nodes = Array.prototype.slice.call(el.childNodes), parts = [];
    nodes.forEach(function (n) {
      if (n.nodeType === 3) n.textContent.split(/(\s+)/).forEach(function (t) { if (t.trim()) parts.push({ t: t }); });
      else if (n.nodeName !== "BR") parts.push({ el: n });
    });
    el.textContent = "";
    var spans = parts.map(function (o, k) {
      var s = d.createElement("span");
      s.style.display = "inline-block";
      if (o.el) s.appendChild(o.el); else s.textContent = o.t;
      el.appendChild(s);
      if (k < parts.length - 1) el.appendChild(d.createTextNode(" "));
      return s;
    });
    var lines = [], top = null;
    spans.forEach(function (s) {
      var t = s.offsetTop;
      if (top === null || Math.abs(t - top) > 4) { lines.push([]); top = t; }
      lines[lines.length - 1].push(s);
    });
    el.textContent = "";
    lines.forEach(function (ln, i) {
      var outer = d.createElement("span"), inner = d.createElement("span");
      outer.className = "ln"; inner.style.setProperty("--i", i);
      ln.forEach(function (s, k) { inner.appendChild(s); if (k < ln.length - 1) inner.appendChild(d.createTextNode(" ")); });
      outer.appendChild(inner); el.appendChild(outer);
    });
    el._restore = function () { setTimeout(function () { el.innerHTML = original; }, 1400 + lines.length * 90); };
  };

  /* ---------- Statement: wrap each word so it can fill in on scroll ---------- */
  $$("[data-fill]").forEach(function (el) {
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (t) {
            if (!t) return;
            if (!t.trim()) { frag.appendChild(d.createTextNode(t)); return; }
            var s = d.createElement("span"); s.className = "w"; s.textContent = t; frag.appendChild(s);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) { walk(n); }
      });
    };
    walk(el);
  });

  /* ---------- Reveal on scroll ---------- */
  var observe = function (els) {
    if (!("IntersectionObserver" in w) || calm) { els.forEach(function (el) { el.classList.add("in"); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("in"); io.unobserve(en.target);
        if (en.target._restore) en.target._restore();
      });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.01 });
    els.forEach(function (el) { io.observe(el); });
  };
  // While the intro curtain is up, hold reveals back so they play as it lifts
  var introEl = $(".intro"), introOn = root.classList.contains("intro-on");
  var hold = introOn ? 1500 : 0;
  if (introEl) {
    if (introOn) setTimeout(function () { introEl.remove(); }, 2700);
    else introEl.remove();
  }
  setTimeout(function () { observe($$("[data-reveal], .reveal-img, [data-draw]")); }, hold);
  var splits = $$("[data-split]");
  if (splits.length) {
    if (calm) splits.forEach(function (el) { el.classList.add("in"); });
    else (d.fonts && d.fonts.ready ? d.fonts.ready : Promise.resolve()).then(function () {
      setTimeout(function () { splits.forEach(splitHeading); observe(splits); }, hold);
    });
  }

  /* ---------- Count-up numbers ---------- */
  var counters = $$("[data-count]");
  if (counters.length && !calm && "IntersectionObserver" in w) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        cio.unobserve(en.target);
        var el = en.target, to = +el.getAttribute("data-count"), suf = el.getAttribute("data-suffix") || "", t0 = null;
        var tick = function (t) {
          if (t0 === null) t0 = t;
          var p = Math.min((t - t0) / 1600, 1), e = 1 - Math.pow(1 - p, 4);
          el.textContent = Math.round(to * e) + (p === 1 ? suf : "");
          if (p < 1) requestAnimationFrame(tick);
        };
        el.textContent = "0";
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { cio.observe(el); });
  }

  /* ---------- Before / after slider ---------- */
  var baStage = $("[data-ba]");
  if (baStage) {
    var baTabs = $$(".ba-tab"), baPanels = $$(".ba", baStage);
    baPanels.forEach(function (ba) {
      var range = $(".ba__range", ba);
      var set = function (v) { ba.style.setProperty("--pos", v + "%"); };
      range.addEventListener("input", function () { set(range.value); ba.hinted = true; });
      range.addEventListener("pointerdown", function () { ba.classList.add("is-drag"); ba.hinted = true; });
      ["pointerup", "pointercancel", "blur"].forEach(function (ev) { range.addEventListener(ev, function () { ba.classList.remove("is-drag"); }); });
      // A gentle sweep the first time each panel is seen, so people know it moves
      ba.hint = function () {
        if (calm || ba.hinted) return;
        ba.hinted = true;
        var t0 = null;
        var step = function (t) {
          if (t0 === null) t0 = t;
          var p = Math.min((t - t0) / 1800, 1);
          var v = 50 + Math.sin(p * Math.PI * 2) * 22 * (1 - p);
          set(v.toFixed(2)); range.value = v;
          if (p < 1 && !ba.classList.contains("is-drag")) requestAnimationFrame(step);
          else if (p >= 1) { set(50); range.value = 50; }
        };
        requestAnimationFrame(step);
      };
    });
    var selectTab = function (i, focus) {
      baTabs.forEach(function (t, k) {
        var on = k === i;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        baPanels[k].hidden = !on;
        if (on) { baPanels[k].classList.remove("is-in"); void baPanels[k].offsetWidth; baPanels[k].classList.add("is-in"); }
      });
      if (focus) baTabs[i].focus();
      setTimeout(baPanels[i].hint, 450);
    };
    baTabs.forEach(function (t, i) {
      t.addEventListener("click", function () { selectTab(i); });
      t.addEventListener("keydown", function (e) {
        var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (!k) return;
        e.preventDefault();
        selectTab((i + k + baTabs.length) % baTabs.length, true);
      });
    });
    if ("IntersectionObserver" in w) {
      var bio = new IntersectionObserver(function (entries) {
        if (entries[0].isIntersecting) { bio.disconnect(); setTimeout(baPanels[0].hint, 700); }
      }, { threshold: 0.5 });
      bio.observe(baStage);
    }
  }

  /* ---------- Brief builder → WhatsApp ---------- */
  var brief = $("[data-brief]");
  if (brief) {
    var bForm = $("form", brief), send = $("[data-brief-send]", brief);
    var keys = ["type", "where", "stage", "time"];
    var update = function () {
      var vals = {}, n = 0;
      keys.forEach(function (k) {
        var el = k === "where" ? bForm.elements.where : bForm.querySelector('input[name="' + k + '"]:checked');
        var v = el ? el.value.trim() : "";
        vals[k] = v;
        if (v) n++;
        var out = $('[data-brief-field="' + k + '"]', brief);
        var txt = v || "—";
        if (out.textContent !== txt) { out.textContent = txt; out.classList.toggle("is-set", !!v); }
      });
      $("[data-brief-count]", brief).textContent = n;
      $("[data-brief-bar]", brief).style.setProperty("--p", n / keys.length);
      var msg = "Hello The Faiv Gran Construction, I'd like a free site visit and quote.";
      if (n) {
        msg += "\n\nMy project brief:";
        if (vals.type) msg += "\n• Project: " + vals.type;
        if (vals.where) msg += "\n• Location: " + vals.where;
        if (vals.stage) msg += "\n• Stage: " + vals.stage;
        if (vals.time) msg += "\n• Start: " + vals.time;
      }
      send.href = "https://wa.me/254713955456?text=" + encodeURIComponent(msg);
    };
    bForm.addEventListener("change", update);
    bForm.addEventListener("input", update);
    update();
  }

  /* ---------- Desktop pointer effects ---------- */
  if (fine && !calm) {
    // Floating preview image on the services list
    var list = $("[data-svc-list]"), float = $(".svc-float");
    if (list && float) {
      var imgs = $$("img", float), fx = 0, fy = 0, cx = 0, cy = 0, running = false;
      // Load the preview images only when the list comes near the screen
      var loadPreviews = function () { imgs.forEach(function (im) { if (!im.src) im.src = im.dataset.src; }); };
      if ("IntersectionObserver" in w) {
        var pio = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { loadPreviews(); pio.disconnect(); } }, { rootMargin: "400px 0px" });
        pio.observe(list);
      } else loadPreviews();
      var loop = function () {
        cx += (fx - cx) * 0.14; cy += (fy - cy) * 0.14;
        float.style.left = cx + "px"; float.style.top = cy + "px";
        if (running) requestAnimationFrame(loop);
      };
      $$(".svc-row", list).forEach(function (row, i) {
        row.addEventListener("pointerenter", function () {
          imgs.forEach(function (im, k) { im.classList.toggle("on", k === i); });
        });
      });
      list.addEventListener("pointerenter", function (e) { cx = fx = e.clientX; cy = fy = e.clientY; float.classList.add("on"); running = true; loop(); });
      list.addEventListener("pointermove", function (e) { fx = e.clientX; fy = e.clientY; });
      list.addEventListener("pointerleave", function () { float.classList.remove("on"); running = false; });
    }

    // "View" cursor bubble over project images
    var targets = $$("[data-cursor]");
    if (targets.length) {
      var cur = d.createElement("div"); cur.className = "cursor"; cur.setAttribute("aria-hidden", "true"); d.body.appendChild(cur);
      var tx = 0, ty = 0, kx = 0, ky = 0, on = false;
      var tick = function () { kx += (tx - kx) * 0.2; ky += (ty - ky) * 0.2; cur.style.transform = "translate(" + kx + "px," + ky + "px) scale(" + (on ? 1 : 0) + ")"; requestAnimationFrame(tick); };
      d.addEventListener("pointermove", function (e) { tx = e.clientX; ty = e.clientY; }, { passive: true });
      targets.forEach(function (t) {
        t.addEventListener("pointerenter", function () { cur.textContent = t.getAttribute("data-cursor"); on = true; });
        t.addEventListener("pointerleave", function () { on = false; });
      });
      cur.style.transition = "none"; tick();
    }

    // Magnetic buttons
    $$("[data-magnetic]").forEach(function (b) {
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * 0.25, y = (e.clientY - r.top - r.height / 2) * 0.35;
        b.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px)";
      });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });

    // Soft spotlight that follows the cursor across cards
    $$("[data-spot]").forEach(function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty("--mx", (e.clientX - r.left).toFixed(0) + "px");
        c.style.setProperty("--my", (e.clientY - r.top).toFixed(0) + "px");
      });
    });
  }

  /* ---------- Gallery: filter + lightbox ---------- */
  var gallery = $("[data-gallery]");
  if (gallery) {
    var tiles = $$(".tile", gallery);
    var filters = $$(".filter");
    var applyFilter = function (cat) {
      tiles.forEach(function (t) { t.hidden = !(cat === "all" || t.dataset.cat === cat); });
      filters.forEach(function (f) { f.setAttribute("aria-pressed", String(f.dataset.filter === cat)); });
    };
    filters.forEach(function (f) {
      f.addEventListener("click", function () {
        var run = function () { applyFilter(f.dataset.filter); };
        if (d.startViewTransition && !calm) {
          tiles.forEach(function (t, i) { t.style.viewTransitionName = "t" + i; });
          var vt = d.startViewTransition(run);
          vt.finished.then(function () { tiles.forEach(function (t) { t.style.viewTransitionName = ""; }); });
        } else run();
        if (history.replaceState) history.replaceState(null, "", f.dataset.filter === "all" ? location.pathname : "#" + f.dataset.filter);
      });
    });
    var hash = location.hash.slice(1);
    if (hash && filters.some(function (f) { return f.dataset.filter === hash; })) applyFilter(hash);

    var lb = $("#lightbox");
    if (lb) {
      var lbImg = $(".lb-stage img", lb), lbCap = $(".lb-cap", lb), lbCount = $(".lb-count", lb);
      var visible = function () { return tiles.filter(function (t) { return !t.hidden; }); };
      var current = 0, set = [], lastFocus = null;
      var show = function (i) {
        current = (i + set.length) % set.length;
        var t = set[current];
        lbImg.src = t.dataset.full;
        lbImg.alt = t.querySelector("img").alt;
        lbCap.textContent = t.querySelector("img").alt;
        lbCount.textContent = String(current + 1).padStart(2, "0") + " / " + String(set.length).padStart(2, "0");
        var nx = set[(current + 1) % set.length];
        if (nx) { var pre = new Image(); pre.src = nx.dataset.full; }
      };
      var open = function (t) {
        set = visible(); lastFocus = d.activeElement;
        show(set.indexOf(t));
        lb.classList.add("is-open"); lb.setAttribute("aria-hidden", "false");
        d.body.style.overflow = "hidden";
        $(".lb-close", lb).focus();
      };
      var close = function () {
        lb.classList.remove("is-open"); lb.setAttribute("aria-hidden", "true");
        d.body.style.overflow = "";
        if (lastFocus) lastFocus.focus();
      };
      tiles.forEach(function (t) { t.addEventListener("click", function () { open(t); }); });
      $(".lb-close", lb).addEventListener("click", close);
      $(".lb-prev", lb).addEventListener("click", function () { show(current - 1); });
      $(".lb-next", lb).addEventListener("click", function () { show(current + 1); });
      lb.addEventListener("click", function (e) { if (e.target === lb || e.target.classList.contains("lb-stage")) close(); });
      d.addEventListener("keydown", function (e) {
        if (!lb.classList.contains("is-open")) return;
        if (e.key === "Escape") close();
        else if (e.key === "ArrowLeft") show(current - 1);
        else if (e.key === "ArrowRight") show(current + 1);
        else if (e.key === "Tab") {
          var f = $$("button", lb), first = f[0], last = f[f.length - 1];
          if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
          else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
        }
      });
      var sx = null;
      lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
      lb.addEventListener("touchend", function (e) {
        if (sx === null) return;
        var dx = e.changedTouches[0].clientX - sx;
        if (Math.abs(dx) > 50) show(current + (dx < 0 ? 1 : -1));
        sx = null;
      });
    }
  }

  /* ---------- Contact form → contact.php, WhatsApp fallback ---------- */
  var form = $("[data-contact-form]");
  if (form && w.fetch) {
    var status = $(".form-status", form), submit = $("button[type=submit]", form), label = $(".btn__t", submit);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = new FormData(form);
      submit.disabled = true; if (label) label.textContent = "Sending…";
      status.className = "form-status"; status.textContent = "";
      var waFallback = function () {
        var text = "Hello, I'm " + data.get("name") + " (" + data.get("phone") + ", " + data.get("email") + ")." +
          (data.get("service") ? " Project: " + data.get("service") + "." : "") +
          (data.get("location") ? " Location: " + data.get("location") + "." : "") +
          (data.get("visit_date") ? " Preferred visit date: " + data.get("visit_date") + "." : "") +
          (data.get("budget") ? " Budget: " + data.get("budget") + "." : "") + " " + data.get("message");
        status.className = "form-status is-err";
        status.innerHTML = "We couldn't send your message right now. <a href=\"https://wa.me/254713955456?text=" + encodeURIComponent(text) + "\" target=\"_blank\" rel=\"noopener\">Send it on WhatsApp instead</a>.";
      };
      fetch(form.action, { method: "POST", body: data, headers: { Accept: "text/plain" } })
        .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
        .then(function (txt) {
          txt = (txt || "").trim();
          if (/success|saved/i.test(txt)) { status.className = "form-status is-ok"; status.textContent = txt; form.reset(); }
          else if (txt && txt.length < 200 && !/</.test(txt)) { status.className = "form-status is-err"; status.textContent = txt; }
          else waFallback();
        })
        .catch(waFallback)
        .then(function () { submit.disabled = false; if (label) label.textContent = "Send message"; });
    });
  }

  /* ---------- Visit date: no dates in the past ---------- */
  var visit = $("#f-date");
  if (visit) {
    var now = new Date(), pad = function (n) { return (n < 10 ? "0" : "") + n; };
    visit.min = now.getFullYear() + "-" + pad(now.getMonth() + 1) + "-" + pad(now.getDate());
  }

  /* ---------- Cost estimator ---------- */
  var est = $("[data-estimator]");
  if (est) {
    var cfg = JSON.parse(est.getAttribute("data-estimator"));
    var ef = $("form", est), range = ef.elements.area, num = ef.elements.area_n;
    var card = $(".est__card", est), sendEst = $("[data-est-send]", est);
    var fmtN = function (n) { return Math.round(n).toLocaleString("en-KE"); };
    var shortN = function (n) { return n >= 1e6 ? (n / 1e6).toFixed(1) + "M" : fmtN(n / 1000) + "k"; };
    var calc = function () {
      var type = ef.querySelector("input[name=type]:checked").value;
      var fin = ef.querySelector("input[name=finish]:checked").value;
      var area = Math.max(10, Math.min(20000, +num.value || 0));
      var r = cfg.rates[type][fin], lo = r[0] * area, hi = r[1] * area;
      $("[data-est-lo]", est).textContent = shortN(lo);
      $("[data-est-hi]", est).textContent = shortN(hi);
      $("[data-est-per]", est).textContent = "KES " + fmtN(r[0]) + "–" + fmtN(r[1]) + " per m² · " + fmtN(area) + " m²";
      card.classList.remove("is-bump"); void card.offsetWidth; card.classList.add("is-bump");
      var msg = "Hello The Faiv Gran Construction, I used your cost estimator:\n\n• Project: " + cfg.labels[type] +
        "\n• Floor area: " + fmtN(area) + " m²\n• Finish: " + cfg.labels[fin] +
        "\n• Indicative cost: KES " + shortN(lo) + " – " + shortN(hi) + "\n\nI'd like a free site visit and an exact quote.";
      sendEst.href = "https://wa.me/" + cfg.wa + "?text=" + encodeURIComponent(msg);
    };
    range.addEventListener("input", function () { num.value = range.value; calc(); });
    num.addEventListener("input", function () { if (+num.value >= 20 && +num.value <= 1500) range.value = num.value; calc(); });
    ef.addEventListener("change", calc);
    calc();
  }

  /* ---------- Pre-select the service when arriving from a service link ---------- */
  var sel = $("#f-service");
  if (sel && w.URLSearchParams) {
    var want = new URLSearchParams(location.search).get("service");
    if (want) $$("option", sel).forEach(function (o) { if (o.dataset.slug === want) sel.value = o.value; });
  }

  /* ---------- Nairobi local time in the footer ---------- */
  var clock = $("[data-clock]");
  if (clock && w.Intl) {
    var fmt = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: "Africa/Nairobi" });
    var upd = function () { clock.textContent = "Nairobi " + fmt.format(new Date()) + " EAT"; };
    upd(); setInterval(upd, 30000);
  }

  /* ---------- Footer year ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
