/* BrickSub — Ragnarok Online 3 hub interactions (2026-12-27 v4). Vanilla JS, no inline
   script, CSP-safe (loaded from /assets/js/ro3-hub.js).
   1) Convert the GMT+8 key dates to the visitor's time zone (Intl). The countdown bars
      show the short local date; the note line explains the official GMT+8 schedule.
   2) Build .ics calendar files client-side (Blob) for the two key dates.
   3) 3-question playstyle quiz: grouped question cards with aria-pressed chips, a live
      x/3 counter, a disabled-until-complete submit, and a result card with #1 match %,
      Why it fits (3 bullets from the actual answers), runner-up and Start over.
   Only confirmed facts are used: no multipliers, no tier claims. */
(function () {
  "use strict";

  function pad2(n) { return (n < 10 ? "0" : "") + n; }

  /* ---------- 1. Local time ---------- */
  var zone = "";
  try {
    zone = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
  } catch (err) { zone = ""; }

  function formatLocal(date, short) {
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
      if (short) {
        return parts.weekday + ", " + parts.month + " " + parts.day +
          " · " + parts.hour + ":" + parts.minute + " " + parts.dayPeriod + tzName;
      }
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
      el.textContent = formatLocal(d, el.hasAttribute("data-ro3-short"));
      if (zone) el.setAttribute("title", "Your time zone: " + zone + " · " + formatLocal(d, false));
    }
    var note = document.querySelector("[data-ro3-tz-note]");
    if (note && zone) {
      note.textContent = "Times shown in your local timezone; official schedule is GMT+8.";
      note.setAttribute("title", "Your time zone: " + zone);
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
      name: "Rune Knight", role: "Off-tank · melee burst", diff: 2, diffLabel: "Medium", beginner: false,
      blurb: "Spear-heavy knight with dragon skills — and it rides a dragon."
    },
    "royal-guard": {
      name: "Royal Guard", role: "Main tank", diff: 1, diffLabel: "Easy", beginner: true,
      blurb: "Defence plus holy damage; the party's main tank."
    },
    "warlock": {
      name: "Warlock", role: "Ranged area damage", diff: 2, diffLabel: "Medium", beginner: false,
      blurb: "Ranged area damage; Meteor Storm arrives at High Wizard."
    },
    "archbishop": {
      name: "Archbishop", role: "Healer · support", diff: 1, diffLabel: "Easy", beginner: true,
      blurb: "Healer and support with offensive holy skills."
    },
    "ranger": {
      name: "Ranger", role: "Long-range damage", diff: 1, diffLabel: "Easy", beginner: true,
      blurb: "Long-range criticals, traps, a falcon and the combat pet Fenrir."
    },
    "guillotine-cross": {
      name: "Guillotine Cross", role: "Melee combo · poison", diff: 3, diffLabel: "Hard", beginner: false,
      blurb: "Dual-blade combos and poison; the only line that wields a weapon in each hand."
    },
    "mechanic": {
      name: "Mechanic", role: "Utility · mech damage", diff: 2, diffLabel: "Medium", beginner: false,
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
  var OPT_LABEL = {
    role: { tank: "Front-line tank", ranged: "Ranged damage", support: "Healer / support", solo: "Flexible solo" },
    ctrl: { easy: "Easy & steady", active: "Active positioning" },
    team: { solo: "Solo / pickup groups", party: "Fixed party" }
  };
  /* Why-it-fits bullets: one per question, written for the matched job line.
     Facts come from /ragnarok-online-3/classes/ (roles, test notes). */
  var WHY = {
    role: {
      tank: {
        "royal-guard": "You picked front-line tank → Royal Guard is the main tank, built on defence plus holy damage.",
        "rune-knight": "You picked front-line tank → Rune Knight is the melee off-tank with spear burst and dragon skills.",
        "mechanic": "You picked front-line tank → Mechanic can stand up front swinging a battle-axe."
      },
      ranged: {
        "warlock": "You picked ranged damage → Warlock deals ranged area damage from the back line.",
        "ranger": "You picked ranged damage → Ranger deals long-range critical damage.",
        "archbishop": "You picked ranged damage → Archbishop adds offensive holy skills to a healer kit."
      },
      support: {
        "archbishop": "You picked healer / support → Archbishop is the healer, with offensive holy skills too.",
        "royal-guard": "You picked healer / support → Royal Guard holds the front line so the party stays alive."
      },
      solo: {
        "ranger": "You picked flexible solo → Ranger has traps, a falcon and the combat pet Fenrir for self-reliant runs.",
        "rune-knight": "You picked flexible solo → Rune Knight is self-sufficient melee burst and off-tank.",
        "guillotine-cross": "You picked flexible solo → Guillotine Cross is a combo-and-poison melee pick that plays alone.",
        "mechanic": "You picked flexible solo → Mechanic brings trading and crafting utility for solo time.",
        "warlock": "You picked flexible solo → Warlock clears groups by itself with ranged area damage.",
        "archbishop": "You picked flexible solo → Archbishop keeps itself alive with heals and holy skills.",
        "royal-guard": "You picked flexible solo → Royal Guard is the hard-to-kill tank pick."
      }
    },
    ctrl: {
      easy: {
        "royal-guard": "You like easy, steady controls → testers rated Royal Guard one of the most forgiving picks.",
        "ranger": "You like easy, steady controls → testers rated Ranger one of the most forgiving picks.",
        "archbishop": "You like easy, steady controls → testers rated Archbishop one of the most forgiving picks.",
        "warlock": "You like easy, steady controls → Warlock's area damage is straightforward from range.",
        "mechanic": "You like easy, steady controls → Mechanic trades combo precision for mech and crafting options."
      },
      active: {
        "guillotine-cross": "You chose active positioning → Guillotine Cross chains dual-blade combos and poison.",
        "rune-knight": "You chose active positioning → Rune Knight dives in with spear burst and dragon skills.",
        "warlock": "You chose active positioning → Warlock's Meteor Storm rewards active positioning.",
        "ranger": "You chose active positioning → Ranger places traps and repositions at range.",
        "royal-guard": "You chose active positioning → Royal Guard moves in to hold boss mechanics at the front.",
        "archbishop": "You chose active positioning → Archbishop moves between heals and offensive holy skills.",
        "mechanic": "You chose active positioning → Mechanic drives a Madogear mech into the fight."
      }
    },
    team: {
      solo: {
        "ranger": "You play solo / pickup groups → Ranger is self-reliant with traps, a falcon and pet Fenrir.",
        "mechanic": "You play solo / pickup groups → Mechanic's trading and crafting utility pays off alone.",
        "rune-knight": "You play solo / pickup groups → Rune Knight holds its own in pickup groups.",
        "guillotine-cross": "You play solo / pickup groups → Guillotine Cross works well in solo runs.",
        "warlock": "You play solo / pickup groups → Warlock clears groups alone with ranged area damage.",
        "archbishop": "You play solo / pickup groups → Archbishop can heal through solo fights.",
        "royal-guard": "You play solo / pickup groups → Royal Guard can take hits alone as the tank."
      },
      party: {
        "archbishop": "You play with a fixed party → Archbishop is the healer in the 5-player dungeon setup.",
        "royal-guard": "You play with a fixed party → Royal Guard is the main tank for 5-player dungeons.",
        "rune-knight": "You play with a fixed party → Rune Knight is the off-tank with weaker threat generation.",
        "warlock": "You play with a fixed party → Warlock is the area-damage pick for party clears.",
        "ranger": "You play with a fixed party → Ranger adds long-range single-target damage to a party.",
        "guillotine-cross": "You play with a fixed party → Guillotine Cross adds combo-and-poison melee damage.",
        "mechanic": "You play with a fixed party → Mechanic adds utility damage and economy perks."
      }
    }
  };

  function whyFor(question, option, jobKey) {
    var job = JOBS[jobKey];
    var map = WHY[question] && WHY[question][option];
    if (map && map[jobKey]) return map[jobKey];
    return "You picked " + OPT_LABEL[question][option].toLowerCase() + " → " + job.name + " is " + job.role.toLowerCase() + ".";
  }

  function pickJobs(role, ctrl, team) {
    var total = {};
    ORDER.forEach(function (k) { total[k] = 0; });
    [SCORES.role[role], SCORES.ctrl[ctrl], SCORES.team[team]].forEach(function (map) {
      if (!map) return;
      Object.keys(map).forEach(function (k) {
        if (Object.prototype.hasOwnProperty.call(total, k)) total[k] += map[k];
      });
    });
    var sorted = ORDER.slice().sort(function (a, b) {
      if (total[b] !== total[a]) return total[b] - total[a];
      return ORDER.indexOf(a) - ORDER.indexOf(b);
    });
    var max = 0;
    [SCORES.role[role], SCORES.ctrl[ctrl], SCORES.team[team]].forEach(function (map) {
      if (!map) return;
      var top = 0;
      Object.keys(map).forEach(function (k) { if (map[k] > top) top = map[k]; });
      max += top;
    });
    function pct(k) { return max > 0 ? Math.round((total[k] / max) * 100) : 0; }
    return { first: sorted[0], second: sorted[1], pct: pct };
  }

  function node(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function dots(n) {
    var out = "";
    for (var i = 0; i < 3; i++) out += i < n ? "●" : "○";
    return out;
  }

  var form = document.querySelector("[data-ro3-quiz]");
  var progressEl = document.querySelector("[data-ro3-quiz-progress]");
  var submitBtn = document.querySelector("[data-ro3-quiz-submit]");
  var hintEl = document.querySelector("[data-ro3-quiz-hint]");
  var resultEl = document.querySelector("[data-ro3-quiz-result]");
  var quizH = document.getElementById("ro3-quiz-h");
  var state = { role: null, ctrl: null, team: null };
  var submitted = false;

  function answeredCount() {
    return (state.role ? 1 : 0) + (state.ctrl ? 1 : 0) + (state.team ? 1 : 0);
  }

  function syncUi() {
    var n = answeredCount();
    if (form) {
      var cards = form.querySelectorAll(".ro3-q[data-ro3-q]");
      for (var i = 0; i < cards.length; i++) {
        var q = cards[i].getAttribute("data-ro3-q");
        cards[i].classList.toggle("is-answered", !!state[q]);
      }
    }
    if (progressEl) {
      progressEl.textContent = n + "/3 answered";
      progressEl.classList.toggle("is-partial", n > 0 && n < 3);
      progressEl.classList.toggle("is-ready", n === 3);
    }
    if (submitBtn) submitBtn.disabled = n < 3;
    if (hintEl) hintEl.hidden = n >= 3;
    if (submitted && n === 3) renderResult(false);
  }

  function renderResult(doScroll) {
    if (!resultEl) return;
    if (answeredCount() < 3) return;
    var res = pickJobs(state.role, state.ctrl, state.team);
    var first = res.first, second = res.second;
    var job = JOBS[first], alt = JOBS[second];
    if (!job || !alt) return;
    resultEl.textContent = "";

    var card = node("div", "ro3-res-card");

    var eyebrow = node("p", "ro3-res-eyebrow");
    eyebrow.appendChild(node("span", "ro3-res-badge", "#1 · " + res.pct(first) + "% match"));
    eyebrow.appendChild(node("span", "ro3-res-kicker", "Your best fit"));
    card.appendChild(eyebrow);

    var name = node("h3", "ro3-res-name", job.name);
    name.id = "ro3-result-name";
    name.setAttribute("tabindex", "-1");
    card.appendChild(name);

    card.appendChild(node("p", "ro3-res-blurb", job.blurb));

    var tags = node("ul", "ro3-res-tags");
    tags.appendChild(node("li", "ro3-res-tag", job.role));
    var diffTag = node("li", "ro3-res-tag");
    diffTag.appendChild(document.createTextNode("Difficulty: "));
    var dotEl = node("span", "ro3-res-dots", dots(job.diff));
    dotEl.setAttribute("aria-hidden", "true");
    diffTag.appendChild(dotEl);
    diffTag.appendChild(document.createTextNode(" " + job.diffLabel));
    tags.appendChild(diffTag);
    if (job.beginner) tags.appendChild(node("li", "ro3-res-tag ro3-res-tag-good", "Beginner-friendly"));
    card.appendChild(tags);

    card.appendChild(node("p", "ro3-why-h", "Why it fits"));
    var why = node("ul", "ro3-why");
    [whyFor("role", state.role, first), whyFor("ctrl", state.ctrl, first), whyFor("team", state.team, first)].forEach(function (text) {
      var li = node("li");
      var tick = node("span", "ro3-why-tick", "✓");
      tick.setAttribute("aria-hidden", "true");
      li.appendChild(tick);
      li.appendChild(node("span", "ro3-why-text", text));
      why.appendChild(li);
    });
    card.appendChild(why);

    var altBox = node("div", "ro3-res-alt");
    altBox.appendChild(node("p", "ro3-res-alt-eyebrow", "Also a good fit · #2 · " + res.pct(second) + "% match"));
    altBox.appendChild(node("p", "ro3-res-alt-name", alt.name));
    altBox.appendChild(node("p", "ro3-res-alt-text", alt.role + " — " + alt.blurb));
    card.appendChild(altBox);

    var cta = node("div", "ro3-res-cta");
    var link = node("a", "ro3-res-link", "Compare all 7 job lines →");
    link.href = "/ragnarok-online-3/classes/";
    cta.appendChild(link);
    var reset = node("button", "ro3-res-reset", "Start over");
    reset.type = "button";
    reset.addEventListener("click", resetQuiz);
    cta.appendChild(reset);
    card.appendChild(cta);

    resultEl.appendChild(card);

    if (doScroll) {
      try { card.scrollIntoView({ behavior: "smooth", block: "start" }); } catch (err) { card.scrollIntoView(); }
      try { name.focus({ preventScroll: true }); } catch (err) { name.focus(); }
    }
  }

  function resetQuiz() {
    state.role = null;
    state.ctrl = null;
    state.team = null;
    submitted = false;
    if (form) {
      var chips = form.querySelectorAll(".ro3-chip");
      for (var i = 0; i < chips.length; i++) chips[i].setAttribute("aria-pressed", "false");
    }
    for (var r = 0; r < chipRails.length; r++) {
      chipRails[r].scrollLeft = 0;
      syncRail(chipRails[r]);
    }
    if (resultEl) resultEl.textContent = "";
    syncUi();
    if (quizH) {
      try { quizH.scrollIntoView({ behavior: "smooth", block: "start" }); } catch (err) { quizH.scrollIntoView(); }
    }
    var firstChip = form ? form.querySelector(".ro3-chip") : null;
    if (firstChip) {
      try { firstChip.focus({ preventScroll: true }); } catch (err) { firstChip.focus(); }
    }
  }

  /* Mobile (<720px) chip rails are single-row horizontal swipes. Toggle the edge-fade
     hint classes from real overflow, and only move the rail when a selected chip sits
     off-screen or under the fade. With scroll-snap-align:start, inline:nearest gets
     pulled back by proximity snap and leaves the chip under the fade, so align the
     clipped chip to the rail's start (its own snap point); block:nearest never moves
     the page vertically. */
  var chipRails = [].slice.call(document.querySelectorAll(".ro3-chips"));
  function syncRail(rail) {
    var max = rail.scrollWidth - rail.clientWidth;
    rail.classList.toggle("can-scroll-left", max > 2 && rail.scrollLeft > 2);
    rail.classList.toggle("can-scroll-right", max - rail.scrollLeft > 2);
  }
  function syncRails() {
    for (var r = 0; r < chipRails.length; r++) syncRail(chipRails[r]);
  }
  function revealChip(chip) {
    var rail = chip.parentNode;
    if (!rail || rail.scrollWidth - rail.clientWidth <= 2) return;
    var rr = rail.getBoundingClientRect();
    var cr = chip.getBoundingClientRect();
    var clearRight = rr.right - 22;
    if (cr.left >= rr.left - 0.5 && cr.right <= clearRight + 0.5) return;
    try {
      chip.scrollIntoView({ behavior: "smooth", inline: "start", block: "nearest" });
    } catch (err) {
      chip.scrollIntoView(false);
    }
  }
  for (var railIdx = 0; railIdx < chipRails.length; railIdx++) {
    (function (rail) {
      rail.addEventListener("scroll", function () { syncRail(rail); }, { passive: true });
    })(chipRails[railIdx]);
  }
  window.addEventListener("resize", syncRails);
  window.addEventListener("load", syncRails);
  syncRails();

  function onChipClick(e) {
    var chip = e.currentTarget;
    var q = chip.getAttribute("data-ro3-q");
    var v = chip.getAttribute("data-ro3-value");
    if (!q || !v) return;
    var group = chip.parentNode ? chip.parentNode.querySelectorAll(".ro3-chip") : [];
    for (var i = 0; i < group.length; i++) {
      group[i].setAttribute("aria-pressed", group[i] === chip ? "true" : "false");
    }
    state[q] = v;
    syncUi();
    revealChip(chip);
  }

  function onChipKey(e) {
    var dir = 0;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") dir = 1;
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") dir = -1;
    else return;
    var parent = e.currentTarget.parentNode;
    if (!parent) return;
    var chips = [].slice.call(parent.querySelectorAll(".ro3-chip"));
    var idx = chips.indexOf(e.currentTarget);
    if (idx < 0) return;
    e.preventDefault();
    var next = chips[(idx + dir + chips.length) % chips.length];
    if (next) { next.focus(); revealChip(next); }
  }

  if (form) {
    var chipList = form.querySelectorAll(".ro3-chip");
    for (var c = 0; c < chipList.length; c++) {
      chipList[c].addEventListener("click", onChipClick);
      chipList[c].addEventListener("keydown", onChipKey);
    }
    syncUi();
  }
  if (submitBtn) {
    submitBtn.addEventListener("click", function () {
      if (answeredCount() < 3) return;
      submitted = true;
      renderResult(true);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", localize);
  } else {
    localize();
  }
})();
