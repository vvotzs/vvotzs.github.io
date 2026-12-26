/* Small UX helpers (no dependencies, no network).
   1. Keeps the current subpage chip visible on narrow screens when the
      subpage navigation bar overflows horizontally.
   2. Compact fold on single-page game hubs: clamps the "What is" intro to
      four lines with a Read more toggle (the full text stays in the DOM),
      and makes the jump pill strip open + smooth-scroll to its <details>. */
(function () {
  function centerCurrentChip() {
    var nav = document.querySelector(".subpage-nav");
    if (!nav) return;
    var cur = nav.querySelector('a[aria-current="page"]');
    if (!cur || nav.scrollWidth <= nav.clientWidth) return;
    var navRect = nav.getBoundingClientRect();
    var curRect = cur.getBoundingClientRect();
    var delta = (curRect.left - navRect.left) - (nav.clientWidth - curRect.width) / 2;
    nav.scrollLeft = Math.max(0, nav.scrollLeft + delta);
  }

  function setupLeadClamp() {
    var els = document.querySelectorAll("[data-lead-clamp]");
    Array.prototype.forEach.call(els, function (el) {
      var section = el.closest(".hub-lead") || el.parentNode;
      var btn = section ? section.querySelector(".hub-lead-toggle") : null;
      if (!btn) return;
      var target = el.querySelector("p") || el;
      el.classList.add("is-clamped");
      if (target.scrollHeight <= target.clientHeight + 2) {
        el.classList.remove("is-clamped");
        return;
      }
      btn.hidden = false;
      btn.textContent = "Read more";
      btn.setAttribute("aria-expanded", "false");
      btn.addEventListener("click", function () {
        var clamped = el.classList.toggle("is-clamped");
        btn.setAttribute("aria-expanded", clamped ? "false" : "true");
        btn.textContent = clamped ? "Read more" : "Show less";
      });
    });
  }

  function openFold(target) {
    if (!target || !target.closest) return;
    var fold = target.closest("details.hub-fold");
    if (fold) fold.open = true;
  }

  function setupJumpStrip() {
    var pills = document.querySelectorAll(".hub-jump-pill[data-fold-target]");
    Array.prototype.forEach.call(pills, function (pill) {
      pill.addEventListener("click", function (ev) {
        var id = pill.getAttribute("data-fold-target");
        var target = id ? document.getElementById(id) : null;
        if (!target) return;
        ev.preventDefault();
        openFold(target);
        var fold = target.closest("details.hub-fold");
        var top = (fold || target).getBoundingClientRect().top + window.pageYOffset - 70;
        try {
          window.scrollTo({ top: top, behavior: "smooth" });
        } catch (e) {
          window.scrollTo(0, top);
        }
        Array.prototype.forEach.call(pills, function (p) { p.removeAttribute("aria-current"); });
        pill.setAttribute("aria-current", "true");
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, "", "#" + id);
        }
      });
    });
  }

  function openFoldFromHash() {
    var id = "";
    try { id = decodeURIComponent(window.location.hash.slice(1)); } catch (e) { id = ""; }
    if (!id) return;
    var target = document.getElementById(id);
    if (!target || !target.closest) return;
    var fold = target.closest("details.hub-fold");
    if (!fold) return;
    var wasOpen = fold.open;
    fold.open = true;
    if (!wasOpen) {
      var top = fold.getBoundingClientRect().top + window.pageYOffset - 70;
      try { window.scrollTo(0, top); } catch (e) {}
    }
  }

  function init() {
    centerCurrentChip();
    setupLeadClamp();
    setupJumpStrip();
    openFoldFromHash();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
  window.addEventListener("hashchange", openFoldFromHash);
})();
