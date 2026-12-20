/* BrickSub feedback form (/contact/#submit-form) — vanilla JS, static site.
   Posts application/x-www-form-urlencoded to the BrickSub-dedicated Google Apps
   Script web app "BrickSub Feedback". The endpoint host is allowed by the site's
   connect-src CSP (script.google.com + *.googleusercontent.com). */
(function () {
  var form = document.getElementById("feedback-form");
  if (!form) return;

  var EXEC_URL = "https://script.google.com/macros/s/AKfycbyI0o23eHzhEW_d6qizjacgmoSm0rV_MxkAoIkjh2DhUAZ_cuLkWKLpZQ-YZLvcnqhnlQ/exec";
  var MIN_ELAPSED_MS = 1500;
  var MAX_KIND = 40;
  var MAX_PAGE_URL = 500;
  var MAX_SOURCE_URL = 500;
  var MAX_NOTES = 1000;
  var EMAIL = "vvotzs@gmail.com";
  var loadedAt = Date.now();
  var sending = false;

  var typeEl = document.getElementById("fb-type");
  var nameEl = document.getElementById("fb-name");
  var urlEl = document.getElementById("fb-url");
  var sourceEl = document.getElementById("fb-source");
  var notesEl = document.getElementById("fb-notes");
  var hpEl = document.getElementById("fb-hp");
  var countEl = document.getElementById("fb-count");
  var statusEl = document.getElementById("fb-status");
  var submitEl = form.querySelector('button[type="submit"]');
  if (!urlEl || !notesEl) return;

  function setStatus(text, kind) {
    if (!statusEl) return;
    statusEl.textContent = text;
    statusEl.className = "feedback-status" + (kind ? " is-" + kind : "");
  }

  /* Prefill the page URL from ?page= — the guide-page link passes
     /contact/?page=<encoded permalink>#submit-form. */
  try {
    var qs = new URLSearchParams(window.location.search);
    var pump = qs.get("page");
    if (pump && !urlEl.value) {
      var page = pump.trim();
      if (/^https?:\/\//i.test(page) && page.length <= MAX_PAGE_URL) urlEl.value = page;
    }
  } catch (e) {}

  function namePrefix() {
    var name = nameEl ? nameEl.value.trim() : "";
    return name ? name + "\n\n" : "";
  }

  function updateCount() {
    var prefixLen = namePrefix().length;
    var max = Math.max(100, MAX_NOTES - prefixLen);
    if (notesEl.maxLength !== max) notesEl.maxLength = max;
    if (notesEl.value.length > max) notesEl.value = notesEl.value.slice(0, max);
    if (countEl) countEl.textContent = notesEl.value.length + " / " + max;
  }

  function buildNotes() {
    var details = notesEl.value.trim();
    if (!details) return "";
    return (namePrefix() + details).slice(0, MAX_NOTES);
  }

  function addHttpsOnBlur(el) {
    if (!el) return;
    el.addEventListener("blur", function () {
      var v = (el.value || "").trim();
      if (v && !/^[a-z][a-z0-9+.-]*:/i.test(v)) el.value = "https://" + v;
    });
  }
  addHttpsOnBlur(urlEl);
  addHttpsOnBlur(sourceEl);

  notesEl.addEventListener("input", updateCount);
  if (nameEl) nameEl.addEventListener("input", updateCount);
  updateCount();

  function send(kind, pageUrl, sourceUrl, notes) {
    var body = new URLSearchParams();
    body.set("kind", kind);
    body.set("page_url", pageUrl);
    body.set("source_url", sourceUrl);
    body.set("notes", notes);
    body.set("hp_x7", hpEl ? hpEl.value : "");
    body.set("elapsed_ms", String(Math.max(0, Date.now() - loadedAt)));

    fetch(EXEC_URL, {
      method: "POST",
      body: body,
      credentials: "omit"
    })
      .then(function (res) {
        if (!res.ok) throw new Error("http_" + res.status);
        return res.json();
      })
      .then(function (data) {
        if (data && data.ok) {
          form.reset();
          updateCount();
          setStatus("Thanks — your message was sent. We check corrections against official publisher and store pages before updating a guide.", "ok");
        } else {
          var code = data && data.error ? data.error : "unknown";
          var msg;
          if (code === "rate_limited") {
            msg = "Too many messages in a short time. Please wait a minute and try again, or use the email address below.";
          } else if (code === "missing_fields") {
            msg = "Please add the game or page URL and the details, or use the email address below.";
          } else {
            msg = "The form could not send your message right now. Please use the email address below.";
          }
          setStatus(msg, "err");
        }
      })
      .catch(function () {
        /* Opaque response or network failure: the message may still have gone
           through, so point to the email fallback below. */
        setStatus("We could not confirm the send from this browser. If you do not hear back, use the email address below.", "err");
      })
      .then(function () {
        sending = false;
        if (submitEl) submitEl.disabled = false;
      });
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (sending) return;
    setStatus("", "");

    var pageUrl = (urlEl.value || "").trim();
    if (!/^https?:\/\//i.test(pageUrl)) pageUrl = "https://" + pageUrl;
    if (pageUrl.length > MAX_PAGE_URL) {
      setStatus("That URL is too long — please use a shorter link to the page.", "err");
      urlEl.focus();
      return;
    }
    var sourceUrl = sourceEl ? (sourceEl.value || "").trim() : "";
    if (sourceUrl && !/^https?:\/\//i.test(sourceUrl)) sourceUrl = "https://" + sourceUrl;
    sourceUrl = sourceUrl.slice(0, MAX_SOURCE_URL);

    var notes = buildNotes();
    if (!notes) {
      setStatus("Please add a few details before sending.", "err");
      notesEl.focus();
      return;
    }
    var kind = ((typeEl && typeEl.value) || "General feedback").slice(0, MAX_KIND);

    sending = true;
    if (submitEl) submitEl.disabled = true;
    var wait = MIN_ELAPSED_MS - (Date.now() - loadedAt);
    if (wait > 0) {
      /* The GAS endpoint silently drops submissions under 1.5 s. */
      setStatus("One moment — sending…", "");
      window.setTimeout(function () { send(kind, pageUrl, sourceUrl, notes); }, wait + 60);
    } else {
      send(kind, pageUrl, sourceUrl, notes);
    }
  });
})();
