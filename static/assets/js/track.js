/* BrickSub Track (follow list) — localStorage only, no backend, no cookies.
   Buttons: [data-track-btn="<slug>"][data-track-name="<Name>"] with a
   .track-star + .track-label inside. Toggles the slug in localStorage
   "bricksub:tracked" (JSON array of slugs) and keeps every button, the
   [data-track-count] badge and the home calendar (via the "bricksub:tracked"
   event) in sync. */
(function () {
  var KEY = "bricksub:tracked";
  var memory = [];
  var hasLS = false;
  try {
    window.localStorage.setItem("__bs_track_probe", "1");
    window.localStorage.removeItem("__bs_track_probe");
    hasLS = true;
  } catch (err) {
    hasLS = false;
  }

  function read() {
    if (!hasLS) return memory.slice();
    try {
      var raw = window.localStorage.getItem(KEY);
      var list = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(list)) return [];
      var out = [];
      for (var i = 0; i < list.length; i++) {
        if (typeof list[i] === "string" && list[i] && out.indexOf(list[i]) < 0) out.push(list[i]);
      }
      return out;
    } catch (err) {
      return [];
    }
  }

  function write(list) {
    memory = list.slice();
    if (!hasLS) return;
    try {
      window.localStorage.setItem(KEY, JSON.stringify(list));
    } catch (err) { /* storage full or blocked: keep the in-memory copy */ }
  }

  function sync() {
    var list = read();
    var btns = document.querySelectorAll("[data-track-btn]");
    for (var i = 0; i < btns.length; i++) {
      var btn = btns[i];
      var slug = btn.getAttribute("data-track-btn");
      var on = list.indexOf(slug) >= 0;
      var name = btn.getAttribute("data-track-name") || "this game";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.setAttribute("aria-label", on ? "Tracked: " + name + " — press to remove" : "Track " + name);
      if (on) btn.classList.add("is-tracked"); else btn.classList.remove("is-tracked");
      var star = btn.querySelector(".track-star");
      if (star) star.textContent = on ? "★" : "☆";
      var label = btn.querySelector(".track-label");
      if (label) label.textContent = on ? "Tracked" : "Track";
    }
    var counts = document.querySelectorAll("[data-track-count]");
    for (var j = 0; j < counts.length; j++) counts[j].textContent = String(list.length);
  }

  function emit(slug, list) {
    try {
      document.dispatchEvent(new CustomEvent("bricksub:tracked", { detail: { slug: slug, tracked: list.slice() } }));
    } catch (err) { /* very old browsers */ }
  }

  function toggle(slug) {
    if (!slug) return;
    var list = read();
    var i = list.indexOf(slug);
    if (i >= 0) list.splice(i, 1); else list.push(slug);
    write(list);
    sync();
    emit(slug, list);
  }

  document.addEventListener("click", function (ev) {
    var t = ev.target;
    var btn = t && t.closest ? t.closest("[data-track-btn]") : null;
    if (!btn) return;
    ev.preventDefault();
    toggle(btn.getAttribute("data-track-btn"));
  });

  window.addEventListener("storage", function (ev) {
    if (ev.key !== KEY && ev.key !== null) return;
    sync();
    emit(null, read());
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", sync);
  } else {
    sync();
  }
  window.BrickSubTrack = { list: read, toggle: toggle, key: KEY };
})();
