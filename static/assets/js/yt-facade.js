/* Click-to-load YouTube facade — no YouTube request until the visitor presses play.
   Markup: .yt-facade > a.yt-facade-link[data-yt-id][data-yt-title] > img + .yt-play
   On click, replaces the static cover with a youtube-nocookie.com iframe. */
(function () {
  function load(link) {
    var facade = link.closest(".yt-facade");
    if (!facade) return;
    var id = facade.getAttribute("data-yt-id") || link.getAttribute("data-yt-id");
    if (!id) return;
    var title = facade.getAttribute("data-yt-title") || link.getAttribute("data-yt-title") || "YouTube video";
    var frame = document.createElement("div");
    frame.className = "yt-frame";
    var iframe = document.createElement("iframe");
    iframe.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0";
    iframe.title = title;
    iframe.loading = "lazy";
    iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
    iframe.referrerPolicy = "strict-origin-when-cross-origin";
    iframe.allowFullscreen = true;
    frame.appendChild(iframe);
    facade.innerHTML = "";
    facade.appendChild(frame);
  }

  document.addEventListener("click", function (e) {
    var link = e.target && e.target.closest ? e.target.closest(".yt-facade-link") : null;
    if (!link) return;
    e.preventDefault();
    load(link);
  });
})();
