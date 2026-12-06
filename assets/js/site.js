/* The Faiv Gran Construction Ltd — site behaviour */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  // Mobile menu
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      nav.classList.toggle("is-open", open);
      var h = document.querySelector(".header");
      if (h) h.classList.toggle("menu-open", open);
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
  }

  // Header shadow + scroll-to-top button
  var header = document.querySelector(".header");
  var topBtn = document.getElementById("scrollTopBtn");
  var ticking = false;
  var max = 1;
  var measure = function () { max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight); };
  measure();
  window.addEventListener("resize", measure, { passive: true });
  window.addEventListener("load", measure);
  var onScroll = function () {
    var y = window.scrollY;
    doc.style.setProperty("--p", Math.min(1, y / max).toFixed(4));
    if (header) header.classList.toggle("is-scrolled", y > 8);
    if (topBtn) topBtn.classList.toggle("show", y > 300);
    ticking = false;
  };
  window.addEventListener("scroll", function () {
    if (!ticking) { window.requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });
  onScroll();
  if (topBtn) topBtn.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  // Reveal on scroll
  var items = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window && items.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el, i) {
      el.style.transitionDelay = (el.dataset.delay || 0) + "ms";
      io.observe(el);
    });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // Premium pointer effects (only on devices with a real mouse)
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (finePointer) {
    document.querySelectorAll(".spot").forEach(function (el) {
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect();
        el.style.setProperty("--mx", (e.clientX - r.left) + "px");
        el.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
    });
    if (!calm) {
      document.querySelectorAll(".project").forEach(function (el) {
        var raf = null;
        el.addEventListener("pointermove", function (e) {
          var r = el.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5;
          var y = (e.clientY - r.top) / r.height - 0.5;
          if (raf) cancelAnimationFrame(raf);
          raf = requestAnimationFrame(function () {
            el.style.transform = "rotateX(" + (-y * 6).toFixed(2) + "deg) rotateY(" + (x * 8).toFixed(2) + "deg) translateY(-4px)";
          });
        });
        el.addEventListener("pointerleave", function () {
          if (raf) cancelAnimationFrame(raf);
          el.style.transform = "";
        });
      });
    }
  }

  // Blog "Read More"
  document.querySelectorAll(".read-more-btn").forEach(function (btn) {
    var panel = document.getElementById(btn.getAttribute("aria-controls"));
    var label = btn.querySelector("span");
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") !== "true";
      btn.setAttribute("aria-expanded", String(open));
      if (panel) panel.classList.toggle("is-open", open);
      if (label) label.textContent = open ? "Read Less" : "Read More";
    });
  });

  // Gallery lightbox
  var gallery = document.querySelector("[data-gallery]");
  var lb = document.getElementById("lightbox");
  if (gallery && lb) {
    var buttons = Array.prototype.slice.call(gallery.querySelectorAll("[data-full]"));
    var lbImg = lb.querySelector("img");
    var lbCount = lb.querySelector(".lb-count");
    var current = 0, lastFocus = null;
    var show = function (i) {
      current = (i + buttons.length) % buttons.length;
      var b = buttons[current];
      lbImg.src = b.dataset.full;
      lbImg.alt = b.querySelector("img").alt;
      lbCount.textContent = (current + 1) + " / " + buttons.length;
    };
    var open = function (i) {
      lastFocus = document.activeElement;
      show(i);
      lb.classList.add("is-open");
      lb.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
      lb.querySelector(".lb-close").focus();
    };
    var close = function () {
      lb.classList.remove("is-open");
      lb.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
      if (lastFocus) lastFocus.focus();
    };
    buttons.forEach(function (b, i) { b.addEventListener("click", function () { open(i); }); });
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", function () { show(current - 1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { show(current + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") show(current - 1);
      else if (e.key === "ArrowRight") show(current + 1);
      else if (e.key === "Tab") {
        var f = lb.querySelectorAll("button");
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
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

  // Contact form: send to contact.php, fall back to WhatsApp if the server can't take it
  var form = document.querySelector("[data-contact-form]");
  if (form && window.fetch) {
    var status = form.querySelector(".form-status");
    var submit = form.querySelector("button[type=submit]");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = new FormData(form);
      submit.disabled = true;
      status.className = "form-status";
      status.textContent = "Sending…";
      var waFallback = function () {
        var text = "Hello, I'm " + data.get("name") + " (" + data.get("phone") + ", " + data.get("email") + "). " + data.get("message");
        status.className = "form-status is-err";
        status.innerHTML = "We couldn't send your message right now. <a href=\"https://wa.me/254713955456?text=" + encodeURIComponent(text) + "\" target=\"_blank\" rel=\"noopener\">Send it on WhatsApp instead</a>.";
      };
      fetch(form.action, { method: "POST", body: data, headers: { "Accept": "text/plain" } })
        .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
        .then(function (txt) {
          txt = (txt || "").trim();
          if (/success|saved/i.test(txt)) {
            status.className = "form-status is-ok";
            status.textContent = txt;
            form.reset();
          } else if (txt && txt.length < 200 && !/</.test(txt)) {
            status.className = "form-status is-err";
            status.textContent = txt;
          } else { waFallback(); }
        })
        .catch(waFallback)
        .then(function () { submit.disabled = false; });
    });
  }
})();
