/* BrickSub countdown — vanilla JS, no dependencies.
   Reads every [data-countdown] element's data-release-utc attribute and updates
   its text once a second. After the release moment it shows data-released-text. */
(function () {
  var els = null;
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  var lastMinute = -1;
  function tick() {
    if (document.hidden) return;
    if (!els) els = document.querySelectorAll("[data-countdown]");
    var minute = Math.floor(Date.now() / 60000);
    var minuteChanged = minute !== lastMinute;
    lastMinute = minute;
    var now = Date.now();
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (el.closest("[hidden]")) continue;
      if (el.hasAttribute("data-no-seconds") && !minuteChanged && el.textContent !== "Calculating…") continue;
      var target = Date.parse(el.getAttribute("data-release-utc"));
      if (isNaN(target)) continue;
      var diff = target - now;
      if (diff <= 0) {
        el.textContent = el.getAttribute("data-released-text") || "Out now";
        continue;
      }
      var days = Math.floor(diff / 86400000);
      var hours = Math.floor((diff % 86400000) / 3600000);
      var mins = Math.floor((diff % 3600000) / 60000);
      var secs = Math.floor((diff % 60000) / 1000);
      if (el.hasAttribute("data-dhms")) {
        el.textContent = (days < 10 ? "0" : "") + days + ":" + pad(hours) + ":" + pad(mins) + ":" + pad(secs);
      } else if (el.hasAttribute("data-no-seconds")) {
        el.textContent = days + "d " + pad(hours) + "h " + pad(mins) + "m";
      } else {
        el.textContent = days + "d " + pad(hours) + "h " + pad(mins) + "m " + pad(secs) + "s";
      }
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", tick);
  } else {
    tick();
  }
  setInterval(tick, 1000);
})();
