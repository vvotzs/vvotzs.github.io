/* BrickSub calendar tabs + platform / genre / tracked filters — lightweight vanilla JS, no backend.
   Tracked filter reads localStorage "bricksub:tracked" (written by track.js). */
(function () {
  var tabs = [].slice.call(document.querySelectorAll("[data-month-tab]"));
  var filters = [].slice.call(document.querySelectorAll("[data-platform-filter]"));
  var genreFilters = [].slice.call(document.querySelectorAll("[data-genre-filter]"));
  var trackedBtn = document.querySelector("[data-tracked-filter]");
  var weeks = [].slice.call(document.querySelectorAll(".cal-week"));
  var emptyBox = document.querySelector("[data-cal-empty]");
  var emptyText = document.querySelector("[data-cal-empty-text]");
  var resetBtn = document.querySelector("[data-cal-reset]");
  if (!tabs.length && !filters.length && !genreFilters.length) return;

  var TRACK_KEY = "bricksub:tracked";
  function readTracked() {
    try {
      var raw = window.localStorage.getItem(TRACK_KEY);
      var list = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(list)) return [];
      return list.filter(function (s) { return typeof s === "string"; });
    } catch (err) {
      return [];
    }
  }

  var state = {
    month: tabs.length ? tabs[0].getAttribute("data-month-tab") : "",
    platform: "all",
    genre: "all",
    tracked: false
  };
  var monthLabels = {
    "2027-01": "January 2027",
    "2027-02": "February 2027",
    "2027-03": "March 2027"
  };

  function apply() {
    var tracked = state.tracked ? readTracked() : null;
    var visible = 0;
    weeks.forEach(function (w) {
      var wm = w.getAttribute("data-month");
      var rows = [].slice.call(w.querySelectorAll(".cal-row"));
      var any = false;
      rows.forEach(function (r) {
        var plats = (r.getAttribute("data-platforms") || "").split(",");
        var genres = (r.getAttribute("data-genres") || "").split(",");
        var slug = r.getAttribute("data-slug") || "";
        var show = wm === state.month &&
          (state.platform === "all" || plats.indexOf(state.platform) >= 0) &&
          (state.genre === "all" || genres.indexOf(state.genre) >= 0) &&
          (!state.tracked || tracked.indexOf(slug) >= 0);
        if (show) {
          r.removeAttribute("hidden");
          any = true;
          visible++;
        } else {
          r.setAttribute("hidden", "");
        }
      });
      if (any) w.removeAttribute("hidden");
      else w.setAttribute("hidden", "");
    });

    tabs.forEach(function (t) {
      var on = t.getAttribute("data-month-tab") === state.month;
      t.classList.toggle("is-active", on);
      t.setAttribute("aria-selected", on ? "true" : "false");
    });
    filters.forEach(function (f) {
      var on = f.getAttribute("data-platform-filter") === state.platform;
      f.classList.toggle("is-active", on);
      f.setAttribute("aria-pressed", on ? "true" : "false");
    });
    genreFilters.forEach(function (f) {
      var on = f.getAttribute("data-genre-filter") === state.genre;
      f.classList.toggle("is-active", on);
      f.setAttribute("aria-pressed", on ? "true" : "false");
    });
    if (trackedBtn) {
      trackedBtn.classList.toggle("is-active", state.tracked);
      trackedBtn.setAttribute("aria-pressed", state.tracked ? "true" : "false");
    }

    if (emptyBox) {
      if (visible === 0) {
        var label = monthLabels[state.month] || "this month";
        var msg;
        if (state.tracked && tracked.length === 0) {
          msg = "No tracked games yet. Tap ☆ Track on any game to save it here — your tracked list stays in this browser only.";
        } else if (state.tracked) {
          msg = "None of your tracked games match these filters in " + label + ". Try another month or clear the filters.";
        } else {
          var what = "";
          if (state.genre !== "all") what += state.genre + " ";
          if (state.platform !== "all") what += state.platform + " ";
          msg = "No " + what + "releases in " + label + " yet.";
        }
        if (emptyText) emptyText.textContent = msg; else emptyBox.textContent = msg;
        emptyBox.removeAttribute("hidden");
        if (resetBtn) {
          var canReset = state.platform !== "all" || state.genre !== "all" || (state.tracked && tracked.length > 0);
          if (canReset) resetBtn.removeAttribute("hidden"); else resetBtn.setAttribute("hidden", "");
        }
      } else {
        emptyBox.setAttribute("hidden", "");
      }
    }
  }

  tabs.forEach(function (t) {
    t.addEventListener("click", function () {
      state.month = t.getAttribute("data-month-tab");
      apply();
    });
  });
  filters.forEach(function (f) {
    f.addEventListener("click", function () {
      state.platform = f.getAttribute("data-platform-filter");
      apply();
    });
  });
  genreFilters.forEach(function (f) {
    f.addEventListener("click", function () {
      state.genre = f.getAttribute("data-genre-filter");
      apply();
    });
  });
  if (trackedBtn) {
    trackedBtn.addEventListener("click", function () {
      state.tracked = !state.tracked;
      apply();
    });
  }
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      state.platform = "all";
      state.genre = "all";
      state.tracked = false;
      apply();
    });
  }
  document.addEventListener("bricksub:tracked", function () {
    if (state.tracked) apply();
  });
  window.addEventListener("storage", function (ev) {
    if (ev.key === TRACK_KEY || ev.key === null) { if (state.tracked) apply(); }
  });
  apply();
})();
