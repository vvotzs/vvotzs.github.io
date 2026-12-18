/* BrickSub calendar tabs + platform filter — lightweight vanilla JS, no backend. */
(function () {
  var tabs = [].slice.call(document.querySelectorAll("[data-month-tab]"));
  var filters = [].slice.call(document.querySelectorAll("[data-platform-filter]"));
  var weeks = [].slice.call(document.querySelectorAll(".cal-week"));
  var empty = document.querySelector("[data-cal-empty]");
  if (!tabs.length && !filters.length) return;

  var state = {
    month: tabs.length ? tabs[0].getAttribute("data-month-tab") : "",
    platform: "all"
  };
  var monthLabels = {
    "2027-01": "January 2027",
    "2027-02": "February 2027",
    "2027-03": "March 2027"
  };

  function apply() {
    var visible = 0;
    weeks.forEach(function (w) {
      var wm = w.getAttribute("data-month");
      var rows = [].slice.call(w.querySelectorAll(".cal-row"));
      var any = false;
      rows.forEach(function (r) {
        var plats = (r.getAttribute("data-platforms") || "").split(",");
        var show = wm === state.month && (state.platform === "all" || plats.indexOf(state.platform) >= 0);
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

    if (empty) {
      if (visible === 0) {
        var label = monthLabels[state.month] || "this month";
        empty.textContent = state.platform === "all"
          ? "No tracked releases in " + label + " yet."
          : "No " + state.platform + " releases in " + label + " yet.";
        empty.removeAttribute("hidden");
      } else {
        empty.setAttribute("hidden", "");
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
  apply();
})();
