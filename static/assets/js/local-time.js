/* Convert an official UTC release moment into the visitor's local time.
   Markup: [data-local-time][data-release-utc="2027-01-07T17:00:00Z"]
   Output: "Thursday, January 7, 2027 at 1:00 AM (your time)" */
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
        hour12: true
      });
      var parts = {};
      dtf.formatToParts(date).forEach(function (p) { parts[p.type] = p.value; });
      return parts.weekday + ", " + parts.month + " " + parts.day + ", " + parts.year +
        " at " + parts.hour + ":" + parts.minute + " " + parts.dayPeriod + " (your time)";
    } catch (err) {
      return date.toLocaleString() + " (your time)";
    }
  }

  function update() {
    var els = document.querySelectorAll("[data-local-time]");
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      var utc = el.getAttribute("data-release-utc");
      var date = new Date(utc);
      if (isNaN(date.getTime())) continue;
      el.textContent = formatLocal(date);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", update);
  } else {
    update();
  }
})();
