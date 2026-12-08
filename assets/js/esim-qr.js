/* eSIM 激活码 / LPA → 站内风格二维码（2026-12-08）
 *
 * 纯前端、零上传：激活码只在浏览器里拼、在 canvas 上画，页面不发任何请求
 * （「全部下载 ZIP」时才按需加载本地打包的 jszip.min.js）。
 * 二维码矩阵来自本地 assets/js/qrcode.js（qrcode-generator 1.4.4，MIT），
 * 像素由这里自绘：深棕橙圆角模块 + 品牌橙定位角 + 米白底 + 可选底注 + 站名 + 批量编号。
 *
 * 两种模式：
 *   eSIM 模式（默认）：SM-DP+ 地址 + 激活码 → LPA:1$地址$激活码；批量能从不规整文字里挑码。
 *   普通模式：任意文字 / 链接直接变二维码；批量每行一条，空行跳过。
 * 页面结构由 build_site.esim_qr_html 生成，参数来自指南 frontmatter（data-max / data-cols / 三色）。
 */
(function () {
  'use strict';

  var MAX_HISTORY = 5;
  var HIST_KEY = 'esimqr:history:v2';

  var T = {
    zh: {
      need_both: '请填好 SM-DP+ 地址和激活码，或者直接粘贴完整的 LPA 字符串。',
      bad_lpa: 'LPA 字符串格式不对，应形如 LPA:1$地址$激活码。',
      bad_addr: 'SM-DP+ 地址看着不像域名，例如 dp.esimdigi.com。',
      bad_code: '激活码太短了，至少 6 位（可以带连字符）。',
      need_text: '先写点要变成二维码的文字或链接。',
      ok_single: '已生成。装 eSIM 用另一台设备扫；同一台手机可以长按图片识别。',
      empty_bulk: '先粘贴一段文字：eSIM 模式要 LPA 串或「地址 + 激活码」。',
      empty_plain: '先把要转成二维码的文字按行粘贴进来（空行会跳过）。',
      none: '没识别到激活码。可以直接粘贴 LPA:1$…$… 这样的完整字符串。',
      found: '识别到 {n} 条，下面可以直接改地址、激活码和文字，删掉不要的行再生成。',
      found_plain: '读到 {n} 行，空行已跳过；删掉不要的行再生成。',
      over: '识别到 {n} 条，每次最多生成 {max} 条：清单照列全部，本次只生成前 {max} 条。',
      generated: '已生成 {n} 条（编号 QR_01 起，与上面清单的行号一致）。',
      no_rows: '清单是空的，先识别或手动填一条。',
      no_addr: '清单里的码还没有 SM-DP+ 地址，补上地址再生成。',
      no_addr_n: '有 {n} 条缺 SM-DP+ 地址，没有生成。',
      zip_none: '还没有生成的二维码，先生成再打包下载。',
      downloading: '正在打包 {n} 张 PNG…',
      pasted: '已从剪贴板贴入，点「生成二维码」即可。',
      pasted_many: '剪贴板里有 {n} 条，已切到批量模式并识别好了。',
      paste_empty: '剪贴板里没有找到可用的内容，手动粘贴到下面也行。',
      paste_denied: '浏览器不让直接读剪贴板：在下面的输入框里长按，选「粘贴」即可。',
      copied: '已复制。',
      copy_fail: '复制没成功，手动选中文字复制吧。',
      saved: '图片已保存。',
      mode_switched: '已切到{mode}。',
      hist: '上次生成的码',
      hist_use: '重新打开',
      hist_dl: '存图',
      dl_one: '保存图片',
      copy_one: '复制',
      share: '分享',
      row_text: '每行一条'
    },
    en: {
      need_both: 'Fill in both the SM-DP+ address and the activation code, or paste a full LPA string.',
      bad_lpa: 'That LPA string is malformed: it should look like LPA:1$address$code.',
      bad_addr: 'That SM-DP+ address does not look like a domain, e.g. dp.esimdigi.com.',
      bad_code: 'The activation code is too short: at least 6 characters, hyphens allowed.',
      need_text: 'Type the text or link you want as a QR code first.',
      ok_single: 'Done. Scan it from another device, or touch and hold the image on this phone.',
      empty_bulk: 'Paste some text first: eSIM mode needs LPA strings or an address plus code.',
      empty_plain: 'Paste the lines you want as QR codes first; blank lines are skipped.',
      none: 'No activation data found. Paste the complete LPA:1$…$… string instead.',
      found: '{n} found. Edit the address, code or caption below, delete rows you do not need, then generate.',
      found_plain: '{n} lines read, blank lines skipped. Delete what you do not need, then generate.',
      over: '{n} found, but each run makes at most {max}: all are listed, the first {max} are generated.',
      generated: '{n} generated, numbered QR_01 upwards to match the list above.',
      no_rows: 'The list is empty: detect again or add a row by hand.',
      no_addr: 'Those codes have no SM-DP+ address yet: fill it in, then generate.',
      no_addr_n: '{n} rows have no SM-DP+ address and were skipped.',
      zip_none: 'Nothing generated yet. Generate the codes first.',
      downloading: 'Packing {n} PNGs…',
      pasted: 'Pasted from the clipboard. Press the button.',
      pasted_many: '{n} found in the clipboard: switched to batch and listed them.',
      paste_empty: 'Nothing usable in the clipboard. Paste it into the box below instead.',
      paste_denied: 'This browser will not let the page read the clipboard: long-press the field and choose Paste.',
      copied: 'Copied.',
      copy_fail: 'Copying failed: select the text and copy it by hand.',
      saved: 'Image save started.',
      mode_switched: 'Switched to {mode}.',
      hist: 'Recently generated',
      hist_use: 'Open again',
      hist_dl: 'Save',
      dl_one: 'Save image',
      copy_one: 'Copy',
      share: 'Share',
      row_text: 'one per line'
    }
  };

  function langOf(root) { return (root.getAttribute('data-lang') || 'zh') === 'en' ? 'en' : 'zh'; }
  function t(root, key, fmt) {
    var s = (T[langOf(root)] || T.zh)[key] || key;
    if (fmt) for (var k in fmt) if (Object.prototype.hasOwnProperty.call(fmt, k)) s = s.split('{' + k + '}').join(fmt[k]);
    return s;
  }
  function num(root, attr, dflt) {
    var v = parseInt(root.getAttribute(attr) || '', 10);
    return isNaN(v) || v <= 0 ? dflt : v;
  }
  function color(root, attr, dflt) {
    var v = String(root.getAttribute(attr) || '').trim();
    return /^#[0-9a-fA-F]{6}$/.test(v) ? v : dflt;
  }
  function q(sel, root) { return (root || document).querySelector(sel); }
  function qa(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function field(root, name) { return q('[data-f="' + name + '"]', root); }
  function val(root, name) { var el = field(root, name); return el ? String(el.value || '').trim() : ''; }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function qrLabel(i) { return 'QR_' + pad2(i + 1); }

  /* ---------------------------------------------------------------- 二维码矩阵 */
  /* qrcode-generator 自带的 stringToBytes 是按 UTF-16 码位截成 1 字节，中文会编成错内容；
     这里换成 UTF-8 编码（只影响本站页面加载的这个实例，非 ASCII 文本才用得上）。 */
  function utf8Bytes(s) {
    var out = [], i, c;
    for (i = 0; i < s.length; i++) {
      c = s.charCodeAt(i);
      if (c < 0x80) out.push(c);
      else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
      else if (c < 0xd800 || c >= 0xe000) {
        out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
      } else {
        i++;
        c = 0x10000 + (((c & 0x3ff) << 10) | (s.charCodeAt(i) & 0x3ff));
        out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 0x3f), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
      }
    }
    return out;
  }

  function matrixOf(text) {
    if (window.qrcode && window.qrcode.stringToBytes !== utf8Bytes) window.qrcode.stringToBytes = utf8Bytes;
    var qq = window.qrcode(0, 'M');   // 0 = 自动版本；M 级纠错
    qq.addData(text, 'Byte');
    qq.make();
    var n = qq.getModuleCount();
    var rows = [];
    for (var r = 0; r < n; r++) {
      var row = [];
      for (var c = 0; c < n; c++) row.push(qq.isDark(r, c) ? 1 : 0);
      rows.push(row);
    }
    return { n: n, rows: rows };
  }

  function roundRect(ctx, x, y, w, h, r) {
    r = Math.max(0, Math.min(r, w / 2, h / 2));
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function inFinder(r, c, n) {
    return (r < 7 && c < 7) || (r < 7 && c >= n - 7) || (r >= n - 7 && c < 7);
  }

  /* 模块圆角比例（× 模块边长）：0.5 = 圆形。验收脚本会扫不同半径看 cv2 能不能解码。 */
  var RAD = 0.5;
  /* 静区（模块数）与卡片内边距（× 模块边长）：两者一起决定码四周留多少米白，
     cv2 的自适应阈值对留白敏感，验收脚本会扫这组参数。 */
  var QUIET = 4;
  var PAD_MUL = 2.0;
  /* 定位角三层的圆角（× 模块边长）：外框 / 镂空 / 内芯 */
  var FINDER = [0.5, 0.35, 0.2];   // 定位角外框 / 镂空 / 内芯的圆角（× 模块边长）
  /* 圆角不能太大：实测 1.2 以上的定位角圆角会让 cv2.QRCodeDetector 解不出来，
     0.5 既能看出圆角、又稳过解码（见 qs-verify/ 下的验收记录）。 */

  /* 一张卡片：米白底 + 圆角模块 + 橙色定位角 + 可选编号 / 底注 / 站名。
     label 是批量编号（QR_01…），画在卡片左上角、二维码静区之外，不压码。 */
  function drawCard(canvas, text, caption, target, col, label) {
    var m = matrixOf(text);
    var n = m.n, quiet = QUIET;
    var cell = Math.max(4, Math.floor(target / (n + quiet * 2)));
    var qr = (n + quiet * 2) * cell;
    var pad = Math.round(cell * PAD_MUL);
    /* 底注与站名字号（× 模块边长）。2026-12-08 站长：卡片文字偏小——
       底注上调约 45%（1.2 → 1.75），水印同比小幅上调（0.92 → 1.1）但不抢码面。
       capH / brandH 跟着字号走，卡片总高变大；3 列网格里 canvas 走 width:100%，不会被拉变形。*/
    var fs = Math.max(16, Math.round(cell * 1.75));
    var capH = caption ? Math.round(fs * 1.75) : 0;
    var brandFs = Math.max(12, Math.round(cell * 1.1));
    var brandH = Math.round(brandFs * 2.1);
    var labelFs = Math.max(12, Math.round(cell * 0.95));
    var labelH = label ? Math.round(labelFs * 1.9) : 0;
    var W = qr + pad * 2, H = qr + pad * 2 + capH + brandH + labelH;
    canvas.width = W;
    canvas.height = H;
    var ctx = canvas.getContext('2d');
    ctx.fillStyle = col.bg;
    ctx.fillRect(0, 0, W, H);

    var ox = pad + quiet * cell, oy = pad + labelH + quiet * cell;
    ctx.fillStyle = col.dark;
    for (var r = 0; r < n; r++) {
      for (var c2 = 0; c2 < n; c2++) {
        if (!m.rows[r][c2] || inFinder(r, c2, n)) continue;
        roundRect(ctx, ox + c2 * cell, oy + r * cell, cell, cell, cell * RAD);
        ctx.fill();
      }
    }
    // 三个定位角：橙色圆角外框 + 米白镂空 + 深棕橙实心内芯
    var corners = [[0, 0], [0, n - 7], [n - 7, 0]];
    for (var i = 0; i < corners.length; i++) {
      var x = ox + corners[i][1] * cell, y = oy + corners[i][0] * cell;
      ctx.fillStyle = col.accent;
      roundRect(ctx, x, y, 7 * cell, 7 * cell, cell * FINDER[0]);
      ctx.fill();
      ctx.fillStyle = col.bg;
      roundRect(ctx, x + cell, y + cell, 5 * cell, 5 * cell, cell * FINDER[1]);
      ctx.fill();
      ctx.fillStyle = col.dark;
      roundRect(ctx, x + 2 * cell, y + 2 * cell, 3 * cell, 3 * cell, cell * FINDER[2]);
      ctx.fill();
    }

    var family = '"PingFang SC","Noto Sans SC","Microsoft YaHei",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif';
    if (label) {
      // 编号徽标：左上角，橙色实底 + 米白字，与清单行号一致（QR_01 = 第 1 条）
      ctx.font = '700 ' + labelFs + 'px ' + family;
      var tw = ctx.measureText(label).width;
      var bx = pad * 0.75, by = labelH * 0.2, bh = labelFs * 1.45;
      ctx.fillStyle = col.accent;
      roundRect(ctx, bx, by, tw + labelFs * 0.9, bh, bh / 2);
      ctx.fill();
      ctx.fillStyle = col.bg;
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(label, bx + labelFs * 0.45, by + bh / 2 + labelFs * 0.04);
    }
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    if (caption) {
      ctx.fillStyle = col.dark;
      ctx.font = '600 ' + fs + 'px ' + family;
      var maxW = W - pad * 2;
      var txt = caption;
      if (ctx.measureText(txt).width > maxW) {
        while (txt.length > 2 && ctx.measureText(txt + '…').width > maxW) txt = txt.slice(0, -1);
        txt += '…';
      }
      ctx.fillText(txt, W / 2, pad + labelH + qr + capH * 0.5);
    }
    ctx.fillStyle = 'rgba(154,74,16,.62)';
    ctx.font = '600 ' + brandFs + 'px ' + family;
    ctx.fillText('BrickSub.com', W / 2, pad + labelH + qr + capH + brandH * 0.42);
    return { w: W, h: H };
  }

  /* ---------------------------------------------------------------- LPA 解析 / 校验 */
  var LPA_RE = /LPA\s*[:：]\s*1\s*\$\s*([^$\s]+?)\s*\$\s*([^$\s]+)/gi;
  var DOMAIN_RE = /(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}/g;
  var CODE_RE = /[A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9]/g;
  var TAIL = /[.,;:，。；、)\]】"'”’。]+$/;

  function isDomain(s) {
    return /^(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}$/.test(String(s || '').trim());
  }
  /* 裸激活码：≥16 位字母数字（可带连字符）、至少含一个字母与一个数字。
     纯数字（手机号 / ICCID）不要；纯字母的随机单词也不要（url 里的 slug 就属于这种）。 */
  function bareCodeOK(s) {
    var alnum = String(s || '').replace(/-/g, '');
    return alnum.length >= 16 && /[A-Za-z]/.test(alnum) && /\d/.test(alnum) && /^[A-Za-z0-9]+$/.test(alnum);
  }
  function pairCodeOK(s) {
    var alnum = String(s || '').replace(/-/g, '');
    return alnum.length >= 6 && /[A-Za-z]/.test(alnum) && /\d/.test(alnum) && /^[A-Za-z0-9-]+$/.test(s);
  }
  function parseLPA(raw) {
    var s = String(raw || '').trim().replace(TAIL, '');
    var m = /^LPA\s*[:：]\s*1\s*\$\s*([^$\s]+)\s*\$\s*([^$\s]+)$/i.exec(s);
    if (!m) return null;
    var addr = m[1].trim().replace(TAIL, '');
    var code = m[2].trim().replace(TAIL, '');
    if (!isDomain(addr) || code.replace(/-/g, '').length < 6) return null;
    return { addr: addr, code: code };
  }

  /* 一段杂乱文字 → 激活信息清单：
     优先级：完整 LPA → 域名 + 附近的激活码 → 裸激活码（排除手机号 / ICCID / 网址路径段）。 */
  function parseBulk(text) {
    var src = String(text || '');
    var items = [], used = {}, spans = [];

    function overlap(a, b) {
      for (var i = 0; i < spans.length; i++) if (a < spans[i][1] && b > spans[i][0]) return true;
      return false;
    }
    function add(addr, code, at) {
      var key = (addr || '') + '|' + code;
      if (used[key] || used['code|' + code]) return;
      used[key] = 1;
      used['code|' + code] = 1;
      items.push({ mode: 'esim', addr: addr || '', code: code, note: '', at: at });
    }

    var m;
    LPA_RE.lastIndex = 0;
    while ((m = LPA_RE.exec(src))) {
      var addr = m[1].trim().replace(TAIL, '');
      var code = m[2].trim().replace(TAIL, '');
      spans.push([m.index, m.index + m[0].length]);
      if (isDomain(addr) && code.replace(/-/g, '').length >= 6) add(addr, code, m.index);
    }

    var lines = [], pos = 0;
    src.split('\n').forEach(function (line) {
      lines.push({ text: line, at: pos });
      pos += line.length + 1;
    });
    for (var li = 0; li < lines.length; li++) {
      var line = lines[li].text;
      if (!line || overlap(lines[li].at, lines[li].at + line.length)) continue;
      var dm;
      DOMAIN_RE.lastIndex = 0;
      while ((dm = DOMAIN_RE.exec(line))) {
        var domain = dm[1] || dm[0];
        var after = line.slice(dm.index + dm[0].length);
        // 同一行里域名之后出现的第一个「像激活码」的串（允许前面隔着「激活码：」这种中文）
        var cm = /[A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9]/.exec(after);
        if (cm) {
          var cand2 = cm[0];
          var pre = after.charAt(cm.index - 1);
          if (/[\/.@_]/.test(pre) || /\/\//.test(after.slice(0, cm.index + 1))) cm = null;   // 网址路径段不要
        }
        if (!cm && li + 1 < lines.length) {
          var nxt = lines[li + 1].text.replace(/^[^A-Za-z0-9]+/, '');
          var cm2 = /^([A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9])(?=$|[\s,;，。；|)\]】"'])/.exec(nxt);
          if (cm2 && pairCodeOK(cm2[1])) add(domain, cm2[1], lines[li].at + dm.index);
          continue;
        }
        if (cm && pairCodeOK(cm[0])) add(domain, cm[0], lines[li].at + dm.index);
      }
    }

    CODE_RE.lastIndex = 0;
    while ((m = CODE_RE.exec(src))) {
      var cand = m[0];
      var s0 = m.index, s1 = m.index + cand.length;
      if (overlap(s0, s1) || !bareCodeOK(cand)) continue;
      var before = s0 > 0 ? src.charAt(s0 - 1) : '';
      var after2 = s1 < src.length ? src.charAt(s1) : '';
      if (/[\/.@:_-]/.test(before) || /[\/.@_]/.test(after2)) continue;
      add('', cand, s0);
    }

    items.sort(function (a, b) { return a.at - b.at; });
    return items;   // 地址识别不到就留空：不猜、不拿上一条的地址顶替（顶替会把码拼错）
  }

  /* ---------------------------------------------------------------- 下载 */
  function fileStem(code, i) {
    return 'bricksub-esim-qr-' + String(i + 1).replace(/^(\d)$/, '0$1') + '-' +
      String(code).replace(/[^A-Za-z0-9-]/g, '').slice(0, 24);
  }
  function saveBlob(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }
  function canvasBlob(canvas) {
    return new Promise(function (res) {
      if (canvas.toBlob) canvas.toBlob(res, 'image/png');
      else {
        var bin = atob(canvas.toDataURL('image/png').split(',')[1]);
        var arr = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
        res(new Blob([arr], { type: 'image/png' }));
      }
    });
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (res, rej) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      ok ? res() : rej(new Error('copy'));
    });
  }

  /* ---------------------------------------------------------------- 历史（本机） */
  function readHistory() {
    try {
      var raw = localStorage.getItem(HIST_KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr.filter(function (x) { return x && x.payload; }).slice(0, MAX_HISTORY) : [];
    } catch (e) { return []; }
  }
  function pushHistory(rec) {
    try {
      var arr = readHistory().filter(function (x) { return x.payload !== rec.payload; });
      arr.unshift({ mode: rec.mode, payload: rec.payload, note: rec.note || '', at: Date.now() });
      localStorage.setItem(HIST_KEY, JSON.stringify(arr.slice(0, MAX_HISTORY)));
    } catch (e) { /* 隐私模式 / 存储被禁：降级，不影响生成 */ }
  }

  /* ---------------------------------------------------------------- 实例 */
  function init(root) {
    var compact = (root.getAttribute('data-mode') || 'full') === 'compact';
    var MAX_BATCH = num(root, 'data-max', 30);
    var col = {
      dark: color(root, 'data-dark', '#9A4A10'),
      accent: color(root, 'data-accent', '#F38020'),
      bg: color(root, 'data-bg', '#FFF1E6')
    };
    var singleCanvas = q('[data-canvas]', root);
    var cur = null;
    var items = [];
    var made = [];
    var outEl = q('[data-out]', root);
    var emode = 'esim';
    root.setAttribute('data-eq-mode', emode);   // 首屏就把状态写明（点击代理只认 .esimqr-mode[data-emode]）

    function say(text, isErr) {
      var el = q('.esimqr-pane:not([hidden]) [data-msg]', root) || q('[data-msg]', root);
      if (!el) return;
      el.textContent = text || '';
      el.className = 'esimqr-msg' + (isErr ? ' is-err' : ' is-ok');
    }
    function payloadOf(item) {
      return item.mode === 'plain' ? item.text : 'LPA:1$' + item.addr + '$' + item.code;
    }

    function setMode(mode) {
      emode = mode === 'plain' ? 'plain' : 'esim';
      // 状态写在 data-eq-mode 上：绝不能再叫 data-emode，否则根元素自己会命中
      // 点击代理里的 closest('[data-emode]')，把工具块内所有点击当成模式切换吞掉
      // （2026-12-08 站长报的「普通→eSIM 点不了批量 / 生成没反应」就是这个）。
      root.setAttribute('data-eq-mode', emode);
      qa('.esimqr-mode[data-emode]', root).forEach(function (b) {
        var on = b.getAttribute('data-emode') === emode;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      qa('[data-group]', root).forEach(function (g) {
        g.hidden = g.getAttribute('data-group') !== emode;
      });
      var bulk = field(root, 'bulk');
      if (bulk) bulk.setAttribute('placeholder', emode === 'plain'
        ? (langOf(root) === 'en' ? 'https://bricksub.com/\nAny text, one item per line' : 'https://bricksub.com/\n任意文字，一行一条')
        : (langOf(root) === 'en'
          ? 'Chat logs, emails, a dozen codes in a row all work, e.g.:\nLPA:1$dp.esimdigi.com$029LV-4THJ9-RFA21-D927R'
          : '聊天记录、邮件、十几条混排都行，例如：\nLPA:1$dp.esimdigi.com$029LV-4THJ9-RFA21-D927R'));
      var active = root.querySelector('.esimqr-mode[data-emode="' + emode + '"]');
      say(t(root, 'mode_switched', { mode: active ? active.textContent : emode }), false);
    }

    /* --- 清空（生成按钮旁的次级按钮） --- */
    function clearMsg() {
      qa('[data-msg]', root).forEach(function (el) {
        el.textContent = '';
        el.className = 'esimqr-msg';
      });
    }
    function clearSingle() {
      ['addr', 'code', 'lpa', 'text', 'caption'].forEach(function (name) {
        var el = field(root, name);
        if (el) el.value = '';
      });
      cur = null;
      if (singleCanvas && singleCanvas.getContext) {
        var ctx = singleCanvas.getContext('2d');
        ctx.clearRect(0, 0, singleCanvas.width, singleCanvas.height);
      }
      if (outEl) outEl.hidden = true;
      clearMsg();
    }
    function clearBatch() {
      var bulk = field(root, 'bulk');
      if (bulk) bulk.value = '';
      items = [];
      made = [];
      var grid = q('[data-grid]', root);
      if (grid) grid.innerHTML = '';
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = true;
      renderList();
      clearMsg();
    }

    /* --- 单条 --- */
    function buildSingle() {
      if (emode === 'plain') {
        var txt = val(root, 'text');
        if (!txt) return { err: 'need_text' };
        return { mode: 'plain', text: txt };
      }
      var lpa = val(root, 'lpa');
      if (lpa) {
        var p = parseLPA(lpa);
        if (!p) return { err: 'bad_lpa' };
        return { mode: 'esim', addr: p.addr, code: p.code };
      }
      var addr = val(root, 'addr'), code = val(root, 'code');
      if (!addr || !code) return { err: 'need_both' };
      if (!isDomain(addr)) return { err: 'bad_addr' };
      if (code.replace(/-/g, '').length < 6) return { err: 'bad_code' };
      return { mode: 'esim', addr: addr, code: code };
    }

    function genSingle() {
      var r = buildSingle();
      if (r.err) { say(t(root, r.err), true); if (outEl) outEl.hidden = true; cur = null; return; }
      var cap = val(root, 'caption').slice(0, 40);
      r.note = cap;
      drawCard(singleCanvas, payloadOf(r), cap, 760, col, null);   // 单条不带编号
      cur = r;
      pushHistory({ mode: r.mode, payload: payloadOf(r), note: cap });
      renderHistory();
      if (outEl) outEl.hidden = false;
      say(t(root, 'ok_single'), false);
    }
    function saveCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      var name = cur.mode === 'plain' ? 'bricksub-qr.png' : fileStem(cur.code, 0) + '.png';
      canvasBlob(singleCanvas).then(function (b) { saveBlob(b, name); say(t(root, 'saved'), false); });
    }
    function copyCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      copyText(payloadOf(cur)).then(function () { say(t(root, 'copied'), false); },
        function () { say(t(root, 'copy_fail'), true); });
    }
    function shareCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      canvasBlob(singleCanvas).then(function (b) {
        var name = cur.mode === 'plain' ? 'bricksub-qr.png' : fileStem(cur.code, 0) + '.png';
        var file = null;
        try { file = new File([b], name, { type: 'image/png' }); } catch (e) { file = null; }
        var payload = { title: 'BrickSub.com', text: payloadOf(cur) };
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) payload.files = [file];
        if (navigator.share) navigator.share(payload).catch(function () { saveBlob(b, name); });
        else saveBlob(b, name);
      });
    }

    /* --- 批量 --- */
    function renderList() {
      var list = q('[data-list]', root);
      if (!list) return;
      var zh = langOf(root) !== 'en';
      list.innerHTML = '';
      items.forEach(function (it, i) {
        var li = document.createElement('li');
        li.className = 'esimqr-row' + (it.mode === 'plain' ? ' is-plain' : '');
        li.setAttribute('data-i', String(i));
        var no = document.createElement('span');
        no.className = 'esimqr-row-n';
        no.textContent = qrLabel(i);
        li.appendChild(no);
        var keys = it.mode === 'plain'
          ? [['text', zh ? '每行一条' : 'one per line'], ['note', zh ? '文字（可选）' : 'Caption (optional)']]
          : [['addr', zh ? 'SM-DP+ 地址' : 'SM-DP+ address'],
             ['code', zh ? '激活码' : 'Activation code'],
             ['note', zh ? '文字（可选）' : 'Caption (optional)']];
        keys.forEach(function (pair) {
          var f = document.createElement('input');
          f.type = 'text';
          f.className = 'esimqr-row-f' + (pair[0] === 'note' ? ' is-note' : '') + (pair[0] === 'text' ? ' is-wide' : '');
          f.setAttribute('data-k', pair[0]);
          f.setAttribute('aria-label', qrLabel(i) + ' ' + pair[1]);
          if (pair[0] === 'note') f.setAttribute('maxlength', '40');
          f.spellcheck = false;
          f.value = it[pair[0]] || '';
          li.appendChild(f);
        });
        var del = document.createElement('button');
        del.type = 'button';
        del.className = 'esimqr-row-x';
        del.setAttribute('data-act', 'row-del');
        del.setAttribute('aria-label', zh ? '删掉这一行' : 'Remove this row');
        del.textContent = '×';
        li.appendChild(del);
        list.appendChild(li);
      });
      var count = q('[data-count]', root);
      var wrap = q('[data-count-wrap]', root);
      if (count) count.textContent = items.length ? String(items.length) : '';
      if (wrap) wrap.hidden = !items.length;
    }

    function readList() {
      var rows = qa('[data-i]', root);
      if (!rows.length) return;
      var next = [];
      rows.forEach(function (row) {
        var rec = { mode: emode, addr: '', code: '', text: '', note: '' };
        qa('[data-k]', row).forEach(function (f) { rec[f.getAttribute('data-k')] = String(f.value || '').trim(); });
        if (rec.mode === 'plain' ? rec.text : rec.code) next.push(rec);
      });
      items = next;
    }

    function parseNow() {
      if (emode === 'plain') {
        var raw = val(root, 'bulk');
        if (!raw) { say(t(root, 'empty_plain'), true); return; }
        items = raw.split('\n').map(function (line, i) {
          return { mode: 'plain', text: line.trim(), note: '', at: i };
        }).filter(function (it) { return it.text; });   // 空行跳过，其余原样
        made = [];
        var grid0 = q('[data-grid]', root);
        if (grid0) grid0.innerHTML = '';
        var zip0 = q('[data-act="zip"]', root);
        if (zip0) zip0.hidden = true;
        renderList();
        if (!items.length) { say(t(root, 'empty_plain'), true); return; }
        say(items.length > MAX_BATCH
          ? t(root, 'over', { n: items.length, max: MAX_BATCH })
          : t(root, 'found_plain', { n: items.length }), items.length > MAX_BATCH);
        return;
      }
      var text = val(root, 'bulk');
      if (!text) { say(t(root, 'empty_bulk'), true); return; }
      items = parseBulk(text);
      made = [];
      var grid = q('[data-grid]', root);
      if (grid) grid.innerHTML = '';
      renderList();
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = true;
      if (!items.length) { say(t(root, 'none'), true); return; }
      say(t(root, items.length > MAX_BATCH ? 'over' : 'found', { n: items.length, max: MAX_BATCH }), items.length > MAX_BATCH);
    }

    function genBatch() {
      readList();
      if (!items.length) { say(t(root, 'no_rows'), true); return; }
      var grid = q('[data-grid]', root);
      if (!grid) return;
      grid.innerHTML = '';
      made = [];
      var queue = [];
      var zh = langOf(root) !== 'en';
      // 缺地址的行（eSIM 模式）不生成，但编号仍按清单行号走：清单第 9 行就是 QR_09
      var take = [];
      for (var k = 0; k < items.length && take.length < MAX_BATCH; k++) {
        if (emode === 'esim' && !items[k].addr) continue;
        take.push({ item: items[k], idx: k });
      }
      var skippedAddr = (emode === 'esim' ? items.filter(function (it) { return !it.addr; }).length : 0);
      if (!take.length) { say(t(root, 'no_addr'), true); return; }
      take.forEach(function (pair, i) {
        var item = pair.item, idx = pair.idx;
        item.mode = emode;
        var tile = document.createElement('div');
        tile.className = 'esimqr-tile';
        var cardBtn = document.createElement('button');
        cardBtn.type = 'button';
        cardBtn.className = 'esimqr-tile-btn';
        cardBtn.setAttribute('data-act', 'tile');
        cardBtn.setAttribute('data-i', String(i));
        cardBtn.setAttribute('aria-label', (zh ? '放大 ' : 'Enlarge ') + qrLabel(idx));
        var cv = document.createElement('canvas');
        cardBtn.appendChild(cv);
        var acts = document.createElement('span');
        acts.className = 'esimqr-tile-acts';
        var dl = document.createElement('button');
        dl.type = 'button';
        dl.setAttribute('data-act', 'tile-dl');
        dl.setAttribute('data-i', String(i));
        dl.textContent = zh ? '存图' : 'Save';
        var cp = document.createElement('button');
        cp.type = 'button';
        cp.setAttribute('data-act', 'tile-copy');
        cp.setAttribute('data-i', String(i));
        cp.textContent = zh ? '复制' : 'Copy';
        acts.appendChild(dl);
        acts.appendChild(cp);
        tile.appendChild(cardBtn);
        tile.appendChild(acts);
        grid.appendChild(tile);
        queue.push({ item: item, canvas: cv, idx: idx });
        made.push({ item: item, canvas: cv, label: qrLabel(idx) });
      });
      // 先画 6 张，其余按帧分批画：30 张也不卡手机
      var at = 0;
      (function step() {
        var end = Math.min(queue.length, at + 6);
        for (; at < end; at++) {
          drawTile(queue[at].canvas, queue[at].item, queue[at].idx);
          pushHistory({ mode: queue[at].item.mode, payload: payloadOf(queue[at].item), note: queue[at].item.note });
        }
        if (at < queue.length) requestAnimationFrame(step);
        else renderHistory();
      })();
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = false;
      say(t(root, 'generated', { n: take.length }) +
        (skippedAddr ? ' ' + t(root, 'no_addr_n', { n: skippedAddr }) : '') +
        (items.length > MAX_BATCH ? ' ' + t(root, 'over', { n: items.length, max: MAX_BATCH }) : ''),
        items.length > MAX_BATCH || skippedAddr > 0);
    }

    function drawTile(canvas, item, i) { drawCard(canvas, payloadOf(item), item.note || '', 600, col, qrLabel(i)); }

    function saveTile(i) {
      var rec = made[i];
      if (!rec) return;
      var off = document.createElement('canvas');
      drawCard(off, payloadOf(rec.item), rec.item.note || '', 900, col, rec.label);
      canvasBlob(off).then(function (b) { saveBlob(b, rec.label + '.png'); say(t(root, 'saved'), false); });
    }
    function copyTile(i) {
      var rec = made[i];
      if (!rec) return;
      copyText(payloadOf(rec.item)).then(function () { say(t(root, 'copied'), false); },
        function () { say(t(root, 'copy_fail'), true); });
    }

    function ensureZip() {
      return new Promise(function (res) {
        if (window.JSZip) return res(true);
        var s = document.createElement('script');
        s.src = '/assets/js/jszip.min.js';
        s.onload = function () { res(!!window.JSZip); };
        s.onerror = function () { res(false); };
        document.head.appendChild(s);
      });
    }

    function zipAll() {
      if (!made.length) { say(t(root, 'zip_none'), true); return; }
      say(t(root, 'downloading', { n: made.length }), false);
      var jobs = made.map(function (rec, i) {
        var off = document.createElement('canvas');
        drawCard(off, payloadOf(rec.item), rec.item.note || '', 900, col, rec.label);
        return canvasBlob(off).then(function (b) { return { name: rec.label + '.png', blob: b }; });
      });
      Promise.all(jobs).then(function (files) {
        var txt = 'BrickSub.com — QR codes\n' + made.map(function (rec) {
          return rec.label + '  ' + payloadOf(rec.item) + (rec.item.note ? '  # ' + rec.item.note : '');
        }).join('\n') + '\n';
        return ensureZip().then(function (hasZip) {
          if (!hasZip) {
            files.forEach(function (f, i) { setTimeout(function () { saveBlob(f.blob, f.name); }, i * 450); });
            return;
          }
          var zip = new window.JSZip();
          files.forEach(function (f) { zip.file(f.name, f.blob); });
          zip.file('qr-list.txt', txt);
          return zip.generateAsync({ type: 'blob', compression: 'STORE' }).then(function (b) {
            saveBlob(b, 'bricksub-qr-' + made.length + '.zip');
          });
        });
      });
    }

    /* --- 大图 --- */
    function bigBox() { return q('[data-big]', root) || q('[data-big]'); }
    function openBig(i) {
      var rec = made[i];
      var box = bigBox();
      if (!rec || !box) return;
      drawCard(q('canvas', box), payloadOf(rec.item), rec.item.note || '', 720, col, rec.label);
      var dl = q('[data-act="big-dl"]', box);
      var cp = q('[data-act="big-copy"]', box);
      if (dl) dl.textContent = t(root, 'dl_one');
      if (cp) cp.textContent = t(root, 'copy_one');
      box.hidden = false;
      box.setAttribute('data-cur', String(i));
      document.body.classList.add('esimqr-lock');
      var close = q('[data-act="big-close"]', box);
      if (close) close.focus();
    }
    function closeBig() {
      var box = bigBox();
      if (!box) return;
      box.hidden = true;
      document.body.classList.remove('esimqr-lock');
    }

    /* --- 剪贴板一键粘贴 --- */
    function pasteFromClipboard() {
      if (!navigator.clipboard || !navigator.clipboard.readText) { say(t(root, 'paste_denied'), true); return; }
      var batchVisible = (function () {
        var p = q('[data-pane="batch"]', root);
        return !!(p && !p.hidden);
      })();
      navigator.clipboard.readText().then(function (text) {
        var raw = String(text || '');
        if (emode === 'plain') {
          var lines = raw.split('\n').map(function (x) { return x.trim(); }).filter(Boolean);
          if (!lines.length) { say(t(root, 'paste_empty'), true); return; }
          // 普通模式的批量页签：整段贴进 textarea 并直接识别（单行也一样，别再塞回单条输入框）
          if (batchVisible && field(root, 'bulk')) {
            field(root, 'bulk').value = raw;
            parseNow();
            return;
          }
          if (lines.length === 1 && field(root, 'text')) {
            field(root, 'text').value = lines[0];
            say(t(root, 'pasted'), false);
            return;
          }
          var bulkP = field(root, 'bulk');
          if (bulkP) {
            var tabP = q('[data-tab="batch"]', root);
            if (tabP) tabP.click();
            bulkP.value = raw;
            parseNow();
          }
          return;
        }
        var found = parseBulk(raw);
        if (!found.length) { say(t(root, 'paste_empty'), true); return; }
        if (batchVisible) {
          var bulkB = field(root, 'bulk');
          if (bulkB) { bulkB.value = raw; parseNow(); return; }
        }
        if (found.length === 1 || compact) {
          if (field(root, 'addr')) field(root, 'addr').value = found[0].addr;
          if (field(root, 'code')) field(root, 'code').value = found[0].code;
          if (field(root, 'lpa')) field(root, 'lpa').value = payloadOf(found[0]);
          say(t(root, 'pasted'), false);
          return;
        }
        var bulk = field(root, 'bulk');
        if (!bulk) {
          if (field(root, 'addr')) field(root, 'addr').value = found[0].addr;
          if (field(root, 'code')) field(root, 'code').value = found[0].code;
          say(t(root, 'pasted'), false);
          return;
        }
        var tab = q('[data-tab="batch"]', root);
        if (tab) tab.click();
        bulk.value = raw;
        parseNow();
        say(t(root, 'pasted_many', { n: found.length }), false);
      }, function () { say(t(root, 'paste_denied'), true); });
    }

    /* --- 历史 --- */
    function renderHistory() {
      var box = q('[data-hist]', root);
      if (!box) return;
      var list = q('[data-hist-list]', box);
      var empty = q('[data-hist-empty]', box);
      if (!list) return;
      var hist = readHistory();
      list.innerHTML = '';
      if (empty) empty.hidden = !!hist.length;
      hist.forEach(function (rec, i) {
        var li = document.createElement('li');
        li.className = 'esimqr-hist-row';
        var tx = document.createElement('span');
        tx.className = 'esimqr-hist-t';
        tx.textContent = rec.note ? rec.note + ' · ' + rec.payload : rec.payload;
        var use = document.createElement('button');
        use.type = 'button';
        use.className = 'esimqr-btn ghost small';
        use.setAttribute('data-act', 'hist-use');
        use.setAttribute('data-i', String(i));
        use.textContent = t(root, 'hist_use');
        var dl = document.createElement('button');
        dl.type = 'button';
        dl.className = 'esimqr-btn ghost small';
        dl.setAttribute('data-act', 'hist-dl');
        dl.setAttribute('data-i', String(i));
        dl.textContent = t(root, 'hist_dl');
        li.appendChild(tx);
        li.appendChild(use);
        li.appendChild(dl);
        list.appendChild(li);
      });
    }
    function histRec(i) { return readHistory()[i]; }

    /* --- 事件 --- */
    root.addEventListener('click', function (ev) {
      var el = ev.target;
      var mbtn = el.closest ? el.closest('.esimqr-mode[data-emode]') : null;
      if (mbtn && root.contains(mbtn)) { setMode(mbtn.getAttribute('data-emode')); return; }
      var tab = el.closest ? el.closest('[data-tab]') : null;
      if (tab && root.contains(tab)) {
        qa('[data-tab]', root).forEach(function (b) {
          var on = b === tab;
          b.classList.toggle('is-on', on);
          b.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        qa('[data-pane]', root).forEach(function (p) {
          p.hidden = p.getAttribute('data-pane') !== tab.getAttribute('data-tab');
        });
        return;
      }
      var btn = el.closest ? el.closest('[data-act]') : null;
      if (!btn || !root.contains(btn)) return;
      var act = btn.getAttribute('data-act');
      var i = parseInt(btn.getAttribute('data-i'), 10);
      if (act === 'single-go') genSingle();
      else if (act === 'single-clear') clearSingle();
      else if (act === 'batch-clear') clearBatch();
      else if (act === 'single-dl') saveCurrent();
      else if (act === 'single-copy') copyCurrent();
      else if (act === 'single-share') shareCurrent();
      else if (act === 'paste') pasteFromClipboard();
      else if (act === 'parse') parseNow();
      else if (act === 'batch-go') genBatch();
      else if (act === 'zip') zipAll();
      else if (act === 'tile') openBig(i);
      else if (act === 'tile-dl') saveTile(i);
      else if (act === 'tile-copy') copyTile(i);
      else if (act === 'row-del') {
        var row = btn.closest('[data-i]');
        if (row) row.parentNode.removeChild(row);
        readList();
      } else if (act === 'hist-use') {
        var h = histRec(i);
        if (!h) return;
        if (h.mode === 'plain') {
          setMode('plain');
          if (field(root, 'text')) field(root, 'text').value = h.payload;
        } else {
          setMode('esim');
          var pp = parseLPA(h.payload) || { addr: '', code: h.payload };
          if (field(root, 'addr')) field(root, 'addr').value = pp.addr;
          if (field(root, 'code')) field(root, 'code').value = pp.code;
          if (field(root, 'lpa')) field(root, 'lpa').value = h.payload;
        }
        if (field(root, 'caption') && h.note) field(root, 'caption').value = h.note;
        var tabS = q('[data-tab="single"]', root);
        if (tabS) tabS.click();
        genSingle();
      } else if (act === 'hist-dl') {
        var h2 = histRec(i);
        if (!h2) return;
        var off = document.createElement('canvas');
        drawCard(off, h2.payload, h2.note || '', 900, col, null);
        canvasBlob(off).then(function (b) { saveBlob(b, 'bricksub-qr-' + (i + 1) + '.png'); });
      }
    });

    root.addEventListener('input', function (ev) {
      var f = ev.target;
      if (!f || !f.getAttribute) return;
      if (f.getAttribute('data-k') && f.closest('[data-i]')) readList();
      if (f.getAttribute('data-f') === 'lpa' && f.value.trim()) {
        var p = parseLPA(f.value);
        if (p) {
          if (field(root, 'addr')) field(root, 'addr').value = p.addr;
          if (field(root, 'code')) field(root, 'code').value = p.code;
        }
      }
    });

    root.addEventListener('keydown', function (ev) {
      var f = ev.target;
      if (ev.key === 'Enter' && f && f.getAttribute && f.getAttribute('data-f') === 'code') {
        ev.preventDefault();
        genSingle();
      }
    });

    var big = bigBox();
    if (big) {
      big.addEventListener('click', function (ev) {
        var el = ev.target;
        var act = el.getAttribute ? el.getAttribute('data-act') : '';
        if (el === big || act === 'big-close') closeBig();
        else if (act === 'big-dl') saveTile(parseInt(big.getAttribute('data-cur'), 10));
        else if (act === 'big-copy') copyTile(parseInt(big.getAttribute('data-cur'), 10));
      });
      document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape' && !big.hidden) closeBig();
      });
    }

    var def = root.getAttribute('data-default') || '';
    if (def && field(root, 'caption') && !field(root, 'caption').value) field(root, 'caption').value = def;
    renderHistory();
  }

  function boot() {
    if (typeof window.qrcode !== 'function') return;   // 库没加载成功就静默退出，页面其余部分照常
    qa('[data-esimqr]').forEach(init);
  }

  // 给验收脚本一个入口：识别 / 绘制两段纯函数可以在无浏览器环境里直接跑（本地实测用，页面不依赖）
  window.BrickSubEsimQR = { parseBulk: parseBulk, parseLPA: parseLPA, drawCard: drawCard, matrixOf: matrixOf,
    setRadius: function (v) { RAD = Math.max(0, Math.min(0.5, Number(v) || 0)); return RAD; },
    setLayout: function (quiet, padMul) { QUIET = quiet || QUIET; PAD_MUL = padMul || PAD_MUL; return [QUIET, PAD_MUL]; },
    setFinder: function (a, b, c) { FINDER = [a, b, c]; return FINDER; } };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
