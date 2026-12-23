/* Lite click-to-play YouTube facade.
   No YouTube request, iframe or cookie happens until the visitor clicks Play.
   Loaded only on pages that contain a .yt-facade block. */
(function () {
  var facades = document.querySelectorAll('.yt-facade');
  if (!facades.length) return;

  var warmed = false;
  function warm() {
    if (warmed) return;
    warmed = true;
    [
      ['preconnect', 'https://www.youtube-nocookie.com'],
      ['preconnect', 'https://i.ytimg.com'],
      ['dns-prefetch', 'https://www.youtube-nocookie.com'],
      ['dns-prefetch', 'https://i.ytimg.com']
    ].forEach(function (item) {
      var link = document.createElement('link');
      link.rel = item[0];
      link.href = item[1];
      if (item[0] === 'preconnect') link.crossOrigin = '';
      document.head.appendChild(link);
    });
  }

  function play(facade) {
    if (facade.classList.contains('is-loading') || facade.classList.contains('is-playing')) return;
    var id = facade.getAttribute('data-yt-id');
    if (!id) return;
    var title = facade.getAttribute('data-yt-title') || 'YouTube video player';
    var iframe = document.createElement('iframe');
    iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
    iframe.title = title;
    iframe.setAttribute('loading', 'lazy');
    iframe.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
    iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
    iframe.setAttribute('allowfullscreen', '');
    /* Keep the local poster visible underneath until the player document is ready. */
    var settled = false;
    function reveal() {
      if (settled) return;
      settled = true;
      facade.classList.remove('is-loading');
      facade.classList.add('is-ready', 'is-playing');
      if (iframe.focus) iframe.focus();
    }
    iframe.addEventListener('load', reveal);
    setTimeout(reveal, 6000);
    facade.classList.add('is-loading');
    facade.appendChild(iframe);
    warm();
  }

  Array.prototype.forEach.call(facades, function (facade) {
    facade.addEventListener('pointerenter', warm, { once: true, passive: true });
    facade.addEventListener('touchstart', warm, { once: true, passive: true });
    facade.addEventListener('focusin', warm, { once: true });
    facade.addEventListener('click', function (ev) {
      /* Let modified clicks / middle-click open YouTube in a new tab. */
      if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
      var target = ev.target;
      var link = target && target.closest ? target.closest('.yt-facade-link') : null;
      if (!link) return;
      if (facade.classList.contains('is-loading') || facade.classList.contains('is-playing')) return;
      ev.preventDefault();
      play(facade);
    });
  });
})();
