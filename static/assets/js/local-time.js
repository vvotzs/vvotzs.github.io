/* Convert an official UTC release moment into the visitor's local time.
   Markup: [data-local-time][data-release-utc="2027-01-07T17:00:00Z"]
   The element keeps its server-rendered UTC fallback text when JS is off;
   with JS on it becomes: "Thursday, January 7, 2027 at 1:00 AM SGT (your time)" */
(function () {
  function formatLocal(date) {
    try {
      var dtf = new Intl.DateTimeFormat("en-US", {
        weekday: "long",
        month: "long",
        day: "numeric",
        year: "numeric",
        hour: "numeric",
        minute: "2-digit",
        hour12: true,
        timeZoneName: "short"
      });
      var parts = {};
      dtf.formatToParts(date).forEach(function (p) { parts[p.type] = p.value; });
      var zone = parts.timeZoneName ? " " + parts.timeZoneName : "";
      return parts.weekday + ", " + parts.month + " " + parts.day + ", " + parts.year +
        " at " + parts.hour + ":" + parts.minute + " " + parts.dayPeriod + zone + " (your time)";
    } catch (err) {
      return date.toLocaleString() + " (your time)";
    }
  }

  function formatLocalShort(date) {
    try {
      var dtf = new Intl.DateTimeFormat("en-US", {
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit",
        hour12: true,
        timeZoneName: "short"
      });
      var parts = {};
      dtf.formatToParts(date).forEach(function (p) { parts[p.type] = p.value; });
      var zone = parts.timeZoneName ? " " + parts.timeZoneName : "";
      return parts.month + " " + parts.day + " · " + parts.hour + ":" + parts.minute + " " + parts.dayPeriod + zone;
    } catch (err) {
      return date.toLocaleString();
    }
  }

  function update() {
    var els = document.querySelectorAll("[data-local-time]");
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      var utc = el.getAttribute("data-release-utc");
      var date = new Date(utc);
      if (isNaN(date.getTime())) continue;
      el.textContent = el.getAttribute("data-local-time") === "short" ? formatLocalShort(date) : formatLocal(date);
      el.classList.add("is-localized");
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", update);
  } else {
    update();
  }
})();
