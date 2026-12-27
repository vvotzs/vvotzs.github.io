/* BrickSub — Ragnarok Online 3 hub interactions (2026-12-27). Vanilla JS, no inline
   script, CSP-safe (loaded from /assets/js/ro3-hub.js).
   1) Convert the two GMT+8 key times to the visitor's time zone (Intl).
   2) Build .ics calendar files client-side (Blob) for the two key dates.
   3) 3-question playstyle quiz that matches the 7 job lines covered on /ragnarok-online-3/classes/.
   Only confirmed facts are used: no multipliers, no tier claims. */
(function () {
  "use strict";

  function pad2(n) { return (n < 10 ? "0" : "") + n; }

  /* ---------- 1. Local time ---------- */
  var zone = "";
  try {
    zone = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
  } catch (err) { zone = ""; }

  function formatLocal(date) {
    var opts = {
      weekday: "short", month: "short", day: "numeric", year: "numeric",
      hour: "numeric", minute: "2-digit", hour12: true, timeZoneName: "short"
    };
    if (zone) opts.timeZone = zone;
    try {
      var parts = {};
      new Intl.DateTimeFormat("en-US", opts).formatToParts(date).forEach(function (p) {
        parts[p.type] = p.value;
      });
      var tzName = parts.timeZoneName ? " " + parts.timeZoneName : "";
      return parts.weekday + ", " + parts.month + " " + parts.day + ", " + parts.year +
        " · " + parts.hour + ":" + parts.minute + " " + parts.dayPeriod + tzName;
    } catch (err) {
      return date.toLocaleString();
    }
  }

  function localize() {
    var els = document.querySelectorAll("[data-ro3-local]");
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      var iso = el.getAttribute("data-ro3-utc");
      if (!iso) continue;
      var d = new Date(iso);
      if (isNaN(d.getTime())) continue;
      el.textContent = formatLocal(d);
      if (zone) el.setAttribute("title", "Your time zone: " + zone);
    }
    var note = document.querySelector("[data-ro3-tz-note]");
    var nameEl = document.querySelector("[data-ro3-tzname]");
    if (note && nameEl && zone) {
      nameEl.textContent = zone;
      note.hidden = false;
    }
  }

  /* ---------- 2. .ics downloads (Blob, no server) ---------- */
  var ICS = {
    results: {
      filename: "ro3-eligibility-results-2027-01-05.ics",
      uid: "ro3-eligibility-results-2027-01-05@bricksub.com",
      start: "20270105T020000Z", /* Jan 5, 2027 10:00 GMT+8 */
      end: "20270105T023000Z",
      summary: "Ragnarok Online 3: Evolution Test eligibility results (Jan 5, 10:00 GMT+8)",
      description: "Ragnarok Online 3 (RO3) Evolution Test eligibility results are announced Jan 5, 2027 at 10:00 GMT+8 (02:00 UTC). Registration closed Dec 25, 2026 at 18:00 GMT+8.\nGuide: https://bricksub.com/ragnarok-online-3/evolution-test/\nOfficial site: https://ro3global.com/"
    },
    test: {
      filename: "ro3-evolution-test-opens-2027-01-08.ics",
      uid: "ro3-evolution-test-opens-2027-01-08@bricksub.com",
      start: "20270107T160000Z", /* Jan 8, 2027 00:00 GMT+8 */
      end: "20270107T163000Z",
      summary: "Ragnarok Online 3: Evolution Test opens (Jan 8, 00:00 GMT+8)",
      description: "The paid, wiped Ragnarok Online 3 (RO3) Evolution Test opens Jan 8, 2027 at 00:00 GMT+8 (Jan 7, 16:00 UTC) and runs to Feb 7, 2027.\nGuide: https://bricksub.com/ragnarok-online-3/evolution-test/\nOfficial site: https://ro3global.com/"
    }
  };

  function esc(s) {
    return String(s)
      .replace(/\\/g, "\\\\")
      .replace(/;/g, "\\;")
      .replace(/,/g, "\\,")
      .replace(/\r?\n/g, "\\n");
  }

  function fold(line) {
    /* RFC 5545: max 75 octets per line, continuation lines start with a space. */
    var out = [], cur = "", bytes = 0;
    for (var i = 0; i < line.length; i++) {
      var ch = line.charAt(i);
      var c = line.charCodeAt(i);
      var len = c < 0x80 ? 1 : (c < 0x800 ? 2 : 3);
      if (bytes + len > 75) {
        out.push(cur);
        cur = " " + ch;
        bytes = 1 + len;
      } else {
        cur += ch;
        bytes += len;
      }
    }
    out.push(cur);
    return out.join("\r\n");
  }

  function utcStamp() {
    var d = new Date();
    return d.getUTCFullYear() + pad2(d.getUTCMonth() + 1) + pad2(d.getUTCDate()) + "T" +
      pad2(d.getUTCHours()) + pad2(d.getUTCMinutes()) + pad2(d.getUTCSeconds()) + "Z";
  }

  function buildIcs(ev) {
    var lines = [
      "BEGIN:VCALENDAR",
      "VERSION:2.0",
      "PRODID:-//BrickSub//Ragnarok Online 3 Hub//EN",
      "CALSCALE:GREGORIAN",
      "METHOD:PUBLISH",
      "BEGIN:VEVENT",
      "UID:" + ev.uid,
      "DTSTAMP:" + utcStamp(),
      "DTSTART:" + ev.start,
      "DTEND:" + ev.end,
      "SUMMARY:" + esc(ev.summary),
      "DESCRIPTION:" + esc(ev.description),
      "URL:https://bricksub.com/ragnarok-online-3/evolution-test/",
      "END:VEVENT",
      "END:VCALENDAR",
      ""
    ];
    return lines.map(fold).join("\r\n");
  }

  function downloadIcs(key) {
    var ev = ICS[key];
    if (!ev) return;
    var blob = new Blob([buildIcs(ev)], { type: "text/calendar;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = ev.filename;
    a.rel = "noopener";
    a.style.display = "none";
    document.body.appendChild(a);
    a.click();
    if (a.parentNode) a.parentNode.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }

  var icsBtns = document.querySelectorAll("[data-ro3-ics]");
  for (var b = 0; b < icsBtns.length; b++) {
    icsBtns[b].addEventListener("click", function () {
      downloadIcs(this.getAttribute("data-ro3-ics"));
    });
  }

  /* ---------- 3. 3-question job match quiz ---------- */
  var JOBS = {
    "rune-knight": {
      name: "Rune Knight",
      blurb: "Melee burst and off-tank: a spear-heavy kit with dragon skills, and it rides a dragon."
    },
    "royal-guard": {
      name: "Royal Guard",
      blurb: "Main tank: defence plus holy damage."
    },
    "warlock": {
      name: "Warlock",
      blurb: "Ranged area damage; Meteor Storm arrives at High Wizard."
    },
    "archbishop": {
      name: "Archbishop",
      blurb: "Healer and support with offensive holy skills."
    },
    "ranger": {
      name: "Ranger",
      blurb: "Long-range critical hits, traps, a falcon and a combat pet called Fenrir."
    },
    "guillotine-cross": {
      name: "Guillotine Cross",
      blurb: "Dual-blade combos and poison; the only line that can wield a weapon in each hand."
    },
    "mechanic": {
      name: "Mechanic",
      blurb: "Pilots a Madogear mech or swings a battle-axe; trading and crafting utility."
    }
  };
  var ORDER = ["ranger", "warlock", "royal-guard", "rune-knight", "archbishop", "guillotine-cross", "mechanic"];
  var SCORES = {
    role: {
      tank: { "royal-guard": 5, "rune-knight": 4, "mechanic": 1 },
      ranged: { "warlock": 5, "ranger": 5, "archbishop": 1 },
      support: { "archbishop": 6, "royal-guard": 1 },
      solo: { "ranger": 3, "rune-knight": 3, "guillotine-cross": 3, "mechanic": 3, "warlock": 2, "archbishop": 1, "royal-guard": 1 }
    },
    ctrl: {
      easy: { "royal-guard": 2, "ranger": 2, "warlock": 2, "archbishop": 2, "mechanic": 1 },
      active: { "guillotine-cross": 2, "rune-knight": 2, "warlock": 1, "ranger": 1 }
    },
    team: {
      solo: { "ranger": 2, "mechanic": 2, "rune-knight": 1, "guillotine-cross": 1, "warlock": 1 },
      party: { "archbishop": 2, "royal-guard": 2, "rune-knight": 1, "warlock": 1 }
    }
  };
  var PHRASE = {
    role: { tank: "front-line tank", ranged: "ranged damage", support: "healer / support", solo: "flexible solo" },
    ctrl: { easy: "easy, steady controls", active: "active positioning" },
    team: { solo: "solo-friendly", party: "fixed-party ready" }
  };

  function pickJobs(role, ctrl, team) {
    var total = {};
    ORDER.forEach(function (k) { total[k] = 0; });
    [SCORES.role[role], SCORES.ctrl[ctrl], SCORES.team[team]].forEach(function (map) {
      if (!map) return;
      Object.keys(map).forEach(function (k) {
        if (Object.prototype.hasOwnProperty.call(total, k)) total[k] += map[k];
      });
    });
    return ORDER.slice().sort(function (a, b) {
      if (total[b] !== total[a]) return total[b] - total[a];
      return ORDER.indexOf(a) - ORDER.indexOf(b);
    }).slice(0, 2);
  }

  function node(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  var form = document.querySelector("[data-ro3-quiz]");
  var resultEl = document.querySelector("[data-ro3-quiz-result]");

  function showProgress() {
    if (!resultEl) return;
    var n = form ? form.querySelectorAll('input[type="radio"]:checked').length : 0;
    var msg;
    if (n === 0) msg = "0/3 selected — answer all three questions to see your match.";
    else if (n === 1) msg = "1/3 selected — answer 2 more";
    else msg = "2/3 selected — 1 more";
    resultEl.textContent = "";
    resultEl.classList.add("is-empty");
    resultEl.appendChild(node("p", "ro3-quiz-empty ro3-quiz-progress" + (n ? " is-partial" : ""), msg));
  }

  function syncQuestions() {
    if (!form) return;
    var sets = form.querySelectorAll(".ro3-q");
    for (var i = 0; i < sets.length; i++) {
      var answered = !!sets[i].querySelector('input[type="radio"]:checked');
      sets[i].classList.toggle("is-answered", answered);
    }
  }

  function renderResult(role, ctrl, team) {
    if (!resultEl) return;
    var picks = pickJobs(role, ctrl, team);
    var fits = [PHRASE.role[role], PHRASE.ctrl[ctrl], PHRASE.team[team]].join(" · ");
    resultEl.textContent = "";
    resultEl.classList.remove("is-empty");
    picks.forEach(function (key, idx) {
      var job = JOBS[key];
      if (!job) return;
      var block = node("div", "ro3-res" + (idx ? " ro3-res-alt" : ""));
      block.appendChild(node("p", "ro3-res-tag" + (idx ? " ro3-res-tag-alt" : ""), idx ? "Also a good fit" : "Best match"));
      block.appendChild(node("h3", "ro3-res-name", job.name));
      var why = node("p", "ro3-res-why", job.blurb);
      why.appendChild(node("span", "ro3-res-fits", "Fits: " + fits));
      block.appendChild(why);
      resultEl.appendChild(block);
    });
    var foot = node("div", "ro3-res-foot");
    var link = node("a", "ro3-res-link", "Compare all 7 job lines →");
    link.href = "/ragnarok-online-3/classes/";
    foot.appendChild(link);
    var reset = node("button", "ro3-res-reset", "Start over");
    reset.type = "button";
    reset.addEventListener("click", function () {
      if (form) form.reset();
      syncQuestions();
      showProgress();
    });
    foot.appendChild(reset);
    resultEl.appendChild(foot);
  }

  if (form) {
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("change", function () {
      syncQuestions();
      var r = form.querySelector('input[name="ro3-role"]:checked');
      var c = form.querySelector('input[name="ro3-ctrl"]:checked');
      var t = form.querySelector('input[name="ro3-team"]:checked');
      if (!r || !c || !t) { showProgress(); return; }
      renderResult(r.value, c.value, t.value);
    });
    syncQuestions();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", localize);
  } else {
    localize();
  }
})();
