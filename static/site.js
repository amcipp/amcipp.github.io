/* AMCIPP site: menu drawer, search, newsletter form, home opening and À la une, drawings. */
(function () {
  var header = document.querySelector('.site-header');
  if (!header) return;
  var root = document.documentElement.getAttribute('data-root') || '';
  var assetsDir = document.documentElement.getAttribute('data-assets') || '';
  var lang = document.documentElement.lang || 'fr';
  var searchBtn = header.querySelector('.search-btn'), searchPanel = document.getElementById('search-panel');

  // search: index loaded on first use, matched without accents or Arabic short vowels
  var docs = null;
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064b-\u0652\u0670\u0640]/g, '')
      .replace(/[إأآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/[’']/g, ' ');
  }
  function load() {
    if (docs) return Promise.resolve(docs);
    return fetch(assetsDir + 'search-' + lang + '.json').then(function (r) { return r.json(); })
      .then(function (d) { docs = d.map(function (x) { x.nt = norm(x.t); x.nx = norm(x.x); return x; }); return docs; });
  }
  function snippet(text, ntext, word) {
    var i = word ? ntext.indexOf(word) : 0;
    var start = Math.max(0, i - 60);
    if (start > 0) { var sp = text.indexOf(' ', start); if (sp > -1 && sp < Math.max(i, start + 1)) start = sp + 1; }
    return (start > 0 ? '… ' : '') + text.slice(start, start + 170) + '…';
  }
  function search(value, list, noneText) {
    var words = norm(value).trim().split(/\s+/).filter(function (w) { return w.length > 1; });
    list.textContent = '';
    if (!words.length) return;
    load().then(function (d) {
      var hits = [];
      d.forEach(function (x) {
        var score = 0;
        for (var i = 0; i < words.length; i++) {
          var inT = x.nt.indexOf(words[i]) > -1, inX = x.nx.indexOf(words[i]) > -1;
          if (!inT && !inX) return;
          score += (inT ? 5 : 0) + (inX ? 1 : 0);
        }
        hits.push({ x: x, s: score });
      });
      hits.sort(function (a, b) { return b.s - a.s; });
      list.textContent = '';
      if (!hits.length) {
        var li = document.createElement('li'); li.className = 'none'; li.textContent = noneText; list.appendChild(li); return;
      }
      hits.slice(0, 8).forEach(function (h) {
        var li = document.createElement('li'), a = document.createElement('a'), t = document.createElement('span'), s = document.createElement('span');
        a.href = root + h.x.u; t.className = 'r-t'; t.textContent = h.x.t; s.className = 'r-s';
        s.textContent = snippet(h.x.x, h.x.nx, words[0]);
        a.appendChild(t); a.appendChild(s); li.appendChild(a); list.appendChild(li);
      });
    }).catch(function () {});
  }

  // search panel under the header
  function closeSearch() { if (searchBtn) { searchBtn.setAttribute('aria-expanded', 'false'); searchPanel.hidden = true; } }
  if (searchBtn) {
    var input = searchPanel.querySelector('input'), form = searchPanel.querySelector('form'), results = searchPanel.querySelector('.search-results');
    var runPanel = function () { search(input.value, results, form.getAttribute('data-none')); };
    searchBtn.addEventListener('click', function () {
      var open = searchBtn.getAttribute('aria-expanded') !== 'true';
      searchBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); searchPanel.hidden = !open;
      if (open) { load(); setTimeout(function () { input.focus(); }, 0); }
    });
    input.addEventListener('input', runPanel);
    form.addEventListener('submit', function (e) { e.preventDefault(); runPanel(); });
    searchPanel.querySelector('.search-close').addEventListener('click', function () { closeSearch(); searchBtn.focus(); });
    document.addEventListener('click', function (e) { if (!header.contains(e.target)) closeSearch(); });
  }

  // top bar: each rubric drops its panel down when the pointer rests on it, or on click (touch, keyboard)
  var navItems = [].slice.call(header.querySelectorAll('.nav-item'));
  var hoverable = window.matchMedia('(hover: hover) and (pointer: fine)');
  var openItem = null, barOpen = null, barClose = null;
  function setPanel(item, on) {
    var btn = item.querySelector('.nav-rub'), panel = item.querySelector('.mega');
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    panel.hidden = !on;
    if (on) { panel.classList.remove('enter'); void panel.offsetWidth; panel.classList.add('enter'); }
  }
  function openPanel(item) {
    clearTimeout(barClose);
    if (openItem === item) return;
    if (openItem) setPanel(openItem, false);
    closeSearch();
    setPanel(item, true); openItem = item;
  }
  function closePanel(back) {
    clearTimeout(barOpen); clearTimeout(barClose);
    if (!openItem) return;
    var item = openItem; openItem = null; setPanel(item, false);
    if (back) item.querySelector('.nav-rub').focus();
  }
  navItems.forEach(function (item) {
    var btn = item.querySelector('.nav-rub');
    btn.addEventListener('click', function (e) {
      // a pointer click never shuts a panel the pointer has just opened; Enter or Space toggles it
      if (openItem === item && (e.detail === 0 || !hoverable.matches)) closePanel(false); else openPanel(item);
    });
    item.addEventListener('mouseenter', function () {
      if (!hoverable.matches) return;
      clearTimeout(barOpen); clearTimeout(barClose);
      if (openItem) openPanel(item);
      else barOpen = setTimeout(function () { openPanel(item); }, 120);
    });
    item.addEventListener('mouseleave', function () {
      if (!hoverable.matches) return;
      clearTimeout(barOpen);
      barClose = setTimeout(function () { if (openItem === item) closePanel(false); }, 250);
    });
    item.addEventListener('focusout', function (e) { if (openItem === item && !item.contains(e.relatedTarget)) closePanel(false); });
  });
  document.addEventListener('click', function (e) { if (openItem && !openItem.contains(e.target)) closePanel(false); });

  // drawer: the menu button opens it, at the rubric of the page
  var drawer = document.getElementById('drawer');
  if (drawer) {
    var burger = header.querySelector('.burger'), openers = [burger];
    var rubs = [].slice.call(drawer.querySelectorAll('.dr-rub')), layers = [].slice.call(drawer.querySelectorAll('.dr-layer'));
    var feats = [].slice.call(drawer.querySelectorAll('.dr-feat'));
    var dForm = drawer.querySelector('.dr-search'), dInput = dForm.querySelector('input');
    var dRes = document.getElementById('dl-search'), dList = dRes.querySelector('.search-results');
    var phone = window.matchMedia('(max-width: 767px)'), fine = window.matchMedia('(hover: hover) and (pointer: fine)');
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    var opener = null, closeTimer = null, hoverTimer = null, sel = drawer.getAttribute('data-cur');
    var current = function () { return sel; };
    var visible = function (el) { return el.getClientRects().length > 0; };

    var show = function (id, intoLayer) {
      sel = id;
      rubs.forEach(function (b) { b.setAttribute('aria-expanded', b.getAttribute('data-rubric') === id ? 'true' : 'false'); });
      layers.forEach(function (l) { l.hidden = l.id !== 'dl-' + id; });
      feats.forEach(function (f) { f.hidden = f.getAttribute('data-for') !== id; });
      drawer.classList.remove('searching');
      drawer.classList.toggle('in-layer', !!intoLayer);
      var layer = document.getElementById('dl-' + id);
      layer.classList.remove('enter'); void layer.offsetWidth; layer.classList.add('enter');
      if (intoLayer) setTimeout(function () { layer.querySelector('.dr-back').focus(); }, reduce.matches ? 0 : 60);
    };
    var open = function (id, from) {
      clearTimeout(closeTimer);
      opener = from || burger;
      if (dInput.value) { dInput.value = ''; dList.textContent = ''; }
      drawer.hidden = false;
      document.documentElement.classList.add('has-drawer');
      show(id || drawer.getAttribute('data-cur'), false);
      openers.forEach(function (b) { b.setAttribute('aria-expanded', b === opener ? 'true' : 'false'); });
      closeSearch(); closePanel(false);
      void drawer.offsetWidth;
      drawer.classList.add('is-open');
      var sel = drawer.querySelector('.dr-rub[aria-expanded=true]');
      setTimeout(function () { (sel || drawer.querySelector('.dr-close')).focus(); }, 20);
    };
    var close = function () {
      if (drawer.hidden) return;
      drawer.classList.remove('is-open', 'in-layer', 'searching');
      document.documentElement.classList.remove('has-drawer');
      openers.forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
      closeTimer = setTimeout(function () { drawer.hidden = true; }, reduce.matches ? 0 : 380);
      if (opener) opener.focus();
    };

    burger.addEventListener('click', function () { open(null, burger); });
    drawer.querySelector('.dr-close').addEventListener('click', close);
    rubs.forEach(function (b) {
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-expanded') === 'true' && !phone.matches && !dInput.value) return;
        if (dInput.value) { dInput.value = ''; dList.textContent = ''; }
        show(b.getAttribute('data-rubric'), phone.matches);
      });
      b.addEventListener('mouseenter', function () {
        if (!fine.matches || phone.matches || dInput.value) return;
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { if (b.getAttribute('aria-expanded') !== 'true') show(b.getAttribute('data-rubric'), false); }, 140);
      });
      b.addEventListener('mouseleave', function () { clearTimeout(hoverTimer); });
    });
    [].slice.call(drawer.querySelectorAll('.dr-back')).forEach(function (b) {
      b.addEventListener('click', function () {
        var id = current();
        if (dInput.value) { dInput.value = ''; dList.textContent = ''; show(id, false); }
        drawer.classList.remove('in-layer');
        drawer.querySelector('.dr-rub[data-rubric="' + id + '"]').focus();
      });
    });
    var runDrawer = function () {
      if (norm(dInput.value).trim().length < 2) {
        if (!dRes.hidden) show(current(), false);
        return;
      }
      layers.forEach(function (l) { l.hidden = l !== dRes; });
      rubs.forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
      drawer.classList.remove('in-layer');
      drawer.classList.toggle('searching', phone.matches);
      if (phone.matches) drawer.style.setProperty('--dr-top', Math.round(dForm.getBoundingClientRect().bottom + 8) + 'px');
      search(dInput.value, dList, dForm.getAttribute('data-none'));
    };
    dInput.addEventListener('input', runDrawer);
    dForm.addEventListener('submit', function (e) { e.preventDefault(); runDrawer(); });
    drawer.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        e.stopPropagation();
        if (drawer.classList.contains('in-layer')) { drawer.classList.remove('in-layer'); drawer.querySelector('.dr-rub[data-rubric="' + current() + '"]').focus(); return; }
        close(); return;
      }
      if (e.key !== 'Tab') return;
      var f = [].slice.call(drawer.querySelectorAll('a[href], button, input')).filter(function (el) {
        return visible(el) && !el.closest('[hidden]') && getComputedStyle(el).visibility !== 'hidden';
      });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    drawer.addEventListener('click', function (e) { var a = e.target.closest('a[href]'); if (a && a.getAttribute('href').indexOf('#') > -1) close(); });
    phone.addEventListener('change', function () { drawer.classList.remove('in-layer', 'searching'); });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (openItem) { closePanel(true); return; }
    if (searchBtn && searchBtn.getAttribute('aria-expanded') === 'true') { closeSearch(); searchBtn.focus(); }
  });

  document.querySelectorAll('form.letter').forEach(function (f) {
    var msg = f.querySelector('.msg');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = f.querySelector('input[type=email]'), consent = f.querySelector('input[name=consent]');
      msg.className = 'msg';
      if (!email.value || !email.checkValidity()) { msg.textContent = f.dataset.errEmail; msg.classList.add('err'); email.focus(); return; }
      if (!consent.checked) { msg.textContent = f.dataset.errConsent; msg.classList.add('err'); consent.focus(); return; }
      if (f.querySelector('input[name=bot-field]').value) return;
      var body = new URLSearchParams(new FormData(f)).toString();
      var fallback = function () {
        msg.textContent = '';
        msg.appendChild(document.createTextNode(f.dataset.fallback + ' '));
        var a = document.createElement('a');
        a.href = 'mailto:' + f.dataset.mailto + '?subject=' + encodeURIComponent(f.dataset.subject) + '&body=' + encodeURIComponent(email.value);
        a.textContent = f.dataset.mailto;
        msg.appendChild(a);
      };
      fetch(f.getAttribute('action') || '/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body })
        .then(function (r) { if (!r.ok) throw new Error(r.status); msg.textContent = f.dataset.ok; msg.classList.add('ok'); f.reset(); })
        .catch(fallback);
    });
  });

  // Board: photo and name open the member's briefing in a modal dialog; Escape, the close button or a click
  // outside the panel close it, and focus goes back to the card that opened it
  document.querySelectorAll('.m-open').forEach(function (b) {
    var d = document.getElementById(b.getAttribute('aria-controls'));
    if (!d || typeof d.showModal !== 'function') return;
    b.addEventListener('click', function () { d.scrollTop = 0; d.showModal(); });
    d.addEventListener('close', function () { b.focus(); });
  });
  document.querySelectorAll('dialog.bio').forEach(function (d) {
    var x = d.querySelector('.bio-x');
    if (x) x.addEventListener('click', function () { d.close(); });
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
  });

  // Coming-up blocks: the drawing writes itself once, segment by segment at an even pace, when it comes into view; a
  // pen point leads each stroke and rests at the end of the last one. Under five seconds in all, so nothing keeps
  // moving on the page. With reduced motion, or if anything here is missing, the drawing stays finished as served.
  (function () {
    var arts = document.querySelectorAll('.soon-art');
    if (!arts.length || !Element.prototype.animate || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var SPEED = { h: 460, m: 460, t: 460, k: 160, r: 1100 }, GAP = 90, LEAD = 200, MIN = 120;
    var tr = function (x, y) { return 'translate(' + x + 'px,' + y + 'px)'; };
    function play(svg) {
      var t = LEAD, plan = [];
      Array.prototype.forEach.call(svg.querySelectorAll('[data-seg]'), function (el) {
        var x1 = +el.getAttribute('x1'), y1 = +el.getAttribute('y1'), x2 = +el.getAttribute('x2'), y2 = +el.getAttribute('y2');
        var len = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
        var dur = Math.max(MIN, len / (SPEED[el.getAttribute('data-k')] || 460) * 1000);
        plan.push({ el: el, x1: x1, y1: y1, x2: x2, y2: y2, len: len, start: t, dur: dur });
        t += dur + GAP;
      });
      if (!plan.length) return;
      var total = t - GAP;
      plan.forEach(function (p) {
        p.el.style.strokeDasharray = p.len;
        p.el.animate([{ strokeDashoffset: p.len }, { strokeDashoffset: 0 }], { duration: p.dur, delay: p.start, easing: 'linear', fill: 'both' });
      });
      var pen = svg.querySelector('.s-pen');
      if (!pen) return;
      var kf = [{ offset: 0, transform: tr(plan[0].x1, plan[0].y1), opacity: 0, easing: 'linear' }];
      plan.forEach(function (p) {
        kf.push({ offset: p.start / total, transform: tr(p.x1, p.y1), opacity: 1, easing: 'linear' });
        kf.push({ offset: (p.start + p.dur) / total, transform: tr(p.x2, p.y2), opacity: 1, easing: 'ease-in-out' });
      });
      pen.animate(kf, { duration: total, fill: 'both' });
    }
    if (!('IntersectionObserver' in window)) { Array.prototype.forEach.call(arts, play); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); play(e.target); } });
    }, { threshold: 0.6 });
    Array.prototype.forEach.call(arts, function (a) { io.observe(a); });
  })();

  // The board drawing (the fork of the logo): the pen draws what happened (the trunk, then the path after the
  // programme), marks when the programme started, draws in dashes the path that would have been kept without it,
  // then measures the gap between the two ends; each label comes in when its stroke is done, the gap fills in, and
  // the pen leaves. Returns how long it takes (ms); 0 if the stylesheet has already shown it finished.
  function drawFork(fig, anims) {
    var svg = fig && fig.querySelector('.fork-art');
    if (!svg || !Element.prototype.animate) return 0;
    var segs = Array.prototype.slice.call(svg.querySelectorAll('[data-seg]'));
    if (!segs.length || !(parseFloat(getComputedStyle(segs[0]).strokeDashoffset) > 0)) return 0;
    fig.classList.add('armed');
    var SPEED = { o: 520, k: 300, c: 420, r: 700 }, MIN = { o: 120, k: 150, c: 0, r: 90 }, LIFT = 200, LEAD = 200;
    var tr = function (p) { return 'translate(' + p.x.toFixed(1) + 'px,' + p.y.toFixed(1) + 'px)'; };
    var keep = function (a) { anims.push(a); return a; };
    function points(el) {
      if (el.tagName.toLowerCase() === 'line') {
        return [{ x: +el.getAttribute('x1'), y: +el.getAttribute('y1') }, { x: +el.getAttribute('x2'), y: +el.getAttribute('y2') }];
      }
      var len = el.getTotalLength(), n = Math.max(2, Math.ceil(len / 10)), out = [];
      for (var i = 0; i <= n; i++) { var q = el.getPointAtLength(len * i / n); out.push({ x: q.x, y: q.y }); }
      return out;
    }
    var t = LEAD, plan = [];
    segs.forEach(function (el, i) {
      var k = el.getAttribute('data-k'), lift = el.hasAttribute('data-lift'), p = points(el);
      if (i) {
        var a = plan[i - 1].p[plan[i - 1].p.length - 1], b = p[0];
        t += lift ? LIFT : Math.sqrt((b.x - a.x) * (b.x - a.x) + (b.y - a.y) * (b.y - a.y)) / SPEED[k] * 1000;
      }
      var len = parseFloat(el.style.getPropertyValue('--len')), dur = Math.max(MIN[k], len / SPEED[k] * 1000);
      plan.push({ el: el, len: len, p: p, start: t, dur: dur, lift: lift });
      t += dur;
    });
    var total = t + 320, at = function (ms) { return Math.max(0, Math.min(1, ms / total)); };
    plan.forEach(function (s) {
      keep(s.el.animate([{ strokeDashoffset: s.len }, { strokeDashoffset: 0 }], { duration: s.dur, delay: s.start, easing: 'linear', fill: 'both' }));
    });
    Array.prototype.forEach.call(fig.querySelectorAll('.f-lab'), function (l) {
      var s = plan[+l.getAttribute('data-after')];
      keep(l.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, delay: s.start + s.dur, easing: 'ease-out', fill: 'both' }));
    });
    var wedge = svg.querySelector('.f-w');
    if (wedge) keep(wedge.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, delay: t - 60, easing: 'ease-out', fill: 'both' }));
    var pen = svg.querySelector('.f-pen');
    if (pen) {
      var kf = [];
      plan.forEach(function (s, i) {
        var first = s.p[0], last = s.p[s.p.length - 1], next = plan[i + 1];
        if (!i) kf.push({ offset: 0, transform: tr(first), opacity: 0 });
        if (!i || s.lift) {  // the pen comes down at the start of this stroke
          kf.push({ offset: at(s.start - 70), transform: tr(first), opacity: 0 });
          kf.push({ offset: at(s.start), transform: tr(first), opacity: 1 });
        }
        s.p.forEach(function (q, j) { kf.push({ offset: at(s.start + s.dur * j / (s.p.length - 1)), transform: tr(q), opacity: 1 }); });
        if (!next || next.lift) kf.push({ offset: at(s.start + s.dur + (next ? 70 : 300)), transform: tr(last), opacity: 0 });  // and lifts
      });
      kf.push({ offset: 1, transform: kf[kf.length - 1].transform, opacity: 0 });
      for (var j = 1; j < kf.length; j++) if (kf[j].offset < kf[j - 1].offset) kf[j].offset = kf[j - 1].offset;
      keep(pen.animate(kf, { duration: total, fill: 'both' }));
    }
    return Math.max(total, t - 60 + 520);
  }

  // Home opening, once a session (the head script decided and marked html.intro): the board drawing full screen,
  // then the four values written in by the pen, then the page rises into view. The Skip button, Escape, a click, the
  // mouse wheel or a key that would scroll end it at once. The page behind is inert meanwhile. A script that arrives
  // late (slow connection) does not start it: the page shows at once.
  (function () {
    var html = document.documentElement, layer = document.querySelector('.intro-layer');
    if (!layer || !html.classList.contains('intro')) return;
    var anims = [], timers = [], ended = false, behind = [];
    Array.prototype.forEach.call(document.body.children, function (el) {
      if (el !== layer && el.tagName !== 'SCRIPT') { behind.push(el); el.inert = true; }
    });
    var keys = ['Escape', 'ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '];
    function onKey(e) {
      if (keys.indexOf(e.key) < 0 || (e.key === ' ' && e.target.closest && e.target.closest('button'))) return;
      e.preventDefault();
      finish(true);
    }
    function finish(fast) {
      if (ended) return;
      ended = true;
      timers.forEach(clearTimeout);
      document.removeEventListener('keydown', onKey, true);
      var hadFocus = layer.contains(document.activeElement);
      function done() {
        anims.forEach(function (a) { try { a.cancel(); } catch (e) {} });
        if (layer.parentNode) layer.parentNode.removeChild(layer);
        html.classList.remove('intro');
        behind.forEach(function (el) { el.inert = false; });
        if (hadFocus) { var h = document.getElementById('hero-h'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); } }
        window.dispatchEvent(new Event('amcipp:intro-end'));
      }
      layer.classList.add('on');
      window.dispatchEvent(new Event('amcipp:intro-lift'));
      var out = fast
        ? layer.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 260, easing: 'ease-out', fill: 'forwards' })
        : layer.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(-100%)' }], { duration: 780, easing: 'cubic-bezier(.76,0,.24,1)', fill: 'forwards' });
      out.onfinish = done;
      out.oncancel = done;
    }
    if (performance.now() > 2500) { finish(true); return; }
    layer.querySelector('.intro-skip').addEventListener('click', function (e) { e.stopPropagation(); finish(true); });
    layer.addEventListener('click', function () { finish(true); });
    layer.addEventListener('wheel', function (e) { e.preventDefault(); finish(true); }, { passive: false });
    document.addEventListener('keydown', onKey, true);
    window.addEventListener('pageshow', function (e) { if (e.persisted) finish(true); });

    function writeValues(box) {
      var rtl = html.dir === 'rtl', eye = box.querySelector('.intro-eyebrow'), STEP = 300, T0 = 150;
      box.style.visibility = 'visible';
      anims.push(eye.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, easing: 'ease-out', fill: 'both' }));
      var from = rtl ? 'inset(0 0 0 100%)' : 'inset(0 100% 0 0)', end = 0;
      Array.prototype.forEach.call(box.querySelectorAll('.iv li'), function (li, i) {
        var d = T0 + STEP * i, w = li.getBoundingClientRect().width, ease = 'cubic-bezier(.45,0,.25,1)';
        anims.push(li.querySelector('.iv-rule').animate([{ clipPath: from }, { clipPath: 'inset(0)' }], { duration: 520, delay: d, easing: ease, fill: 'both' }));
        anims.push(li.querySelector('.iv-pen').animate([  // hidden while it waits for its turn
          { offset: 0, opacity: 0, transform: 'translateX(0)' },
          { offset: 0.02, opacity: 1, transform: 'translateX(0)' },
          { offset: 0.86, opacity: 1, transform: 'translateX(' + (rtl ? -w : w) + 'px)' },
          { offset: 1, opacity: 0, transform: 'translateX(' + (rtl ? -w : w) + 'px)' }], { duration: 600, delay: d, easing: ease, fill: 'both' }));
        anims.push(li.querySelector('.iv-t').animate([
          { clipPath: from, transform: 'translateY(6px)' }, { clipPath: 'inset(0)', transform: 'none' }], { duration: 640, delay: d + 110, easing: ease, fill: 'both' }));
        end = Math.max(end, d + 110 + 640);
      });
      return end;
    }
    function start() {
      layer.classList.add('on');
      var board = layer.querySelector('.intro-board');
      var tA = drawFork(layer.querySelector('.fork'), anims) + 550;
      timers.push(setTimeout(function () {
        anims.push(board.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-12px)' }], { duration: 360, easing: 'ease-in', fill: 'forwards' }));
      }, tA));
      timers.push(setTimeout(function () {
        try {
          var tB = writeValues(layer.querySelector('.intro-vals'));
          timers.push(setTimeout(function () { finish(false); }, tB + 750));
        } catch (e) { finish(true); }
      }, tA + 360));
    }
    // whatever happens, the page is never left behind the layer: an error ends it at once, and so does a watch of 15 s
    function safeStart() {
      try { start(); } catch (e) { finish(true); return; }
      timers.push(setTimeout(function () { finish(true); }, 15000));
    }
    if (document.hidden) {
      document.addEventListener('visibilitychange', function go() {
        if (document.hidden) return;
        document.removeEventListener('visibilitychange', go);
        if (!ended) safeStart();
      });
    } else {
      safeStart();
    }
  })();

  // À la une: full-width photographs, each with its news item. Every seven seconds the next one comes in the way a
  // phone's wallpaper changes: it cross-fades in while settling from a slight zoom and drift, its text rises in, and
  // the photograph then breathes very slowly while it stays. The bar of the item fills with the time left, and its end
  // brings the next item. The arrows (shown on hover or keyboard focus), the bars, a swipe and the pause button move or
  // stop it; the pointer resting on it, keyboard focus inside or a hidden tab hold it. After the opening it rises like
  // a phone being unlocked. With reduced motion: still, a plain cross-fade by hand, until play is pressed.
  (function () {
    var une = document.querySelector('.une');
    if (!une || !Element.prototype.animate) return;
    var slides = une.querySelectorAll('.une-slide'), n = slides.length;
    if (n < 2) return;
    var html = document.documentElement, rtl = html.dir === 'rtl';
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var view = une.querySelector('.une-view'), rot = une.querySelector('.une-rot'), dots = une.querySelectorAll('.une-dot');
    var cur = 0, busy = false, playing = !reduce, prog = null, breath = null, DWELL = 7000;
    var held = { hover: false, focus: false, hidden: document.hidden, intro: html.classList.contains('intro') };
    [une.querySelector('.une-prev'), une.querySelector('.une-next'), rot, une.querySelector('.une-dots')].forEach(function (el) { el.hidden = false; });
    function holding() { return !playing || held.hover || held.focus || held.hidden || held.intro; }
    function img(i) { return slides[i].querySelector('.une-img'); }
    function txt(i) { return slides[i].querySelector('.une-txt'); }
    function startBreath(i) {
      if (reduce) return;
      breath = img(i).animate([{ transform: 'scale(1)' }, { transform: 'scale(1.045)' }], { duration: DWELL + 2500, easing: 'linear', fill: 'forwards' });
      if (holding()) breath.pause();
    }
    function startProgress(i) {
      if (prog) prog.cancel();
      prog = dots[i].querySelector('.une-fill-in').animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: DWELL, easing: 'linear', fill: 'forwards' });
      prog.onfinish = function () { if (!holding()) go(cur + 1, 1); };
      if (holding()) prog.pause();
    }
    function sync() {
      var h = holding();
      [prog, breath].forEach(function (a) { if (a && a.playState !== 'finished') { if (h) a.pause(); else a.play(); } });
      if (!h && prog && prog.playState === 'finished' && !busy) go(cur + 1, 1);
    }
    function go(to, dir) {
      to = (to + n) % n;
      if (busy || to === cur) return;
      busy = true;
      var was = cur, from = slides[was], el = slides[to], s = rtl ? -1 : 1, outText = null, inn;
      if (breath) breath.pause();
      el.classList.add('is-on');
      el.style.zIndex = 2;
      from.style.zIndex = 1;
      if (reduce) {
        inn = el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, easing: 'linear' });
      } else {
        inn = el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 1100, easing: 'cubic-bezier(.4,0,.2,1)' });
        var settle = img(to).animate([{ transform: 'translateX(' + (2.5 * dir * s) + '%) scale(1.1)' }, { transform: 'none' }], { duration: 1500, easing: 'cubic-bezier(.16,.84,.24,1)' });
        settle.onfinish = function () { if (cur === to) startBreath(to); };
        outText = txt(was).animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-12px)' }], { duration: 380, easing: 'ease-in', fill: 'forwards' });
        txt(to).animate([{ opacity: 0, transform: 'translateY(18px)' }, { opacity: 1, transform: 'none' }], { duration: 760, delay: 320, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'backwards' });
      }
      inn.onfinish = function () {
        from.classList.remove('is-on');
        from.style.zIndex = el.style.zIndex = '';
        if (outText) outText.cancel();
        img(was).getAnimations().forEach(function (a) { a.cancel(); });
        busy = false;
        if (reduce) startBreath(to);
      };
      dots[was].removeAttribute('aria-current');
      dots[to].setAttribute('aria-current', 'true');
      cur = to;
      startProgress(to);
    }
    function setPlaying(p) {
      playing = p;
      une.classList.toggle('paused', !p);
      rot.setAttribute('aria-label', rot.getAttribute(p ? 'data-stop' : 'data-play'));
      view.setAttribute('aria-live', p ? 'off' : 'polite');
      sync();
    }
    une.querySelector('.une-next').addEventListener('click', function () { go(cur + 1, 1); });
    une.querySelector('.une-prev').addEventListener('click', function () { go(cur - 1, -1); });
    Array.prototype.forEach.call(dots, function (d, i) { d.addEventListener('click', function () { go(i, i > cur ? 1 : -1); }); });
    rot.addEventListener('click', function () { setPlaying(!playing); });
    une.addEventListener('mouseenter', function () { held.hover = true; sync(); });
    une.addEventListener('mouseleave', function () { held.hover = false; sync(); });
    une.addEventListener('focusin', function (e) {  // keyboard focus only: a mouse click on an arrow does not stop it
      var kb = true;
      try { kb = e.target.matches(':focus-visible'); } catch (x) {}
      if (kb) { held.focus = true; sync(); }
    });
    une.addEventListener('focusout', function (e) { if (!une.contains(e.relatedTarget)) { held.focus = false; sync(); } });
    document.addEventListener('visibilitychange', function () { held.hidden = document.hidden; sync(); });
    window.addEventListener('amcipp:intro-lift', function () {  // the page rises: the photograph settles, like a phone unlocking
      if (reduce) return;
      if (breath) breath.cancel();
      var z = img(cur).animate([{ transform: 'scale(1.12)' }, { transform: 'none' }], { duration: 1200, easing: 'cubic-bezier(.16,.84,.24,1)' });
      z.onfinish = function () { if (!busy) startBreath(cur); };
    });
    window.addEventListener('amcipp:intro-end', function () { held.intro = false; sync(); });
    var sx = null, sy = 0;
    view.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') { sx = e.clientX; sy = e.clientY; } });
    view.addEventListener('pointerup', function (e) {
      if (sx === null) return;
      var dx = e.clientX - sx, dy = e.clientY - sy;
      sx = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) { var d = (dx < 0) !== rtl ? 1 : -1; go(cur + d, d); }
    });
    view.addEventListener('pointercancel', function () { sx = null; });
    if (!held.intro) startBreath(0);
    startProgress(0);
    setPlaying(playing);
  })();

  // À propos sub-navigation: on a narrow screen, bring the current page's link into the visible part of the row,
  // without moving the page itself (only when the row is on screen and no section anchor was asked for)
  (function () {
    var cur = document.querySelector('.subnav [aria-current]');
    if (!cur || location.hash) return;
    var row = cur.closest('ul'), r = row.getBoundingClientRect();
    if (row.scrollWidth <= row.clientWidth || r.top < 0 || r.bottom > window.innerHeight) return;
    var c = cur.getBoundingClientRect();
    row.scrollLeft += (c.left + c.width / 2) - (r.left + r.width / 2);
  })();

  // Values on Mission et valeurs: the stylesheet draws them in on load, which a value below the fold (on a phone, or
  // a low laptop screen) would do unseen. Here each value still waiting to start is held at its first frame and
  // plays when it comes into view, in page order, 0.55 s after the one before it in the same batch, so a page that
  // opens at the top looks as served. Without this script the stylesheet alone plays them on load.
  (function () {
    var vals = Array.prototype.slice.call(document.querySelectorAll('.val'));
    if (!vals.length || !Element.prototype.getAnimations || !('IntersectionObserver' in window)) return;
    var held = vals.filter(function (v) {
      var an = v.getAnimations({ subtree: true });
      if (!an.length || an.some(function (a) { return a.playState !== 'running' || (a.currentTime || 0) >= a.effect.getTiming().delay; })) return false;
      v.anims = an;
      v.base = (parseFloat(v.style.getPropertyValue('--d')) || 0) * 1000;
      an.forEach(function (a) { a.pause(); });
      return true;
    });
    if (!held.length) return;
    var io = new IntersectionObserver(function (entries) {
      var k = 0;
      entries.filter(function (e) { return e.isIntersecting; })
        .sort(function (a, b) { return vals.indexOf(a.target) - vals.indexOf(b.target); })
        .forEach(function (e) {
          var v = e.target, at = 250 + 550 * k++;
          io.unobserve(v);
          v.anims.forEach(function (a) {
            a.effect.updateTiming({ delay: a.effect.getTiming().delay - v.base + at });
            a.currentTime = 0;
            a.play();
          });
        });
    }, { threshold: 0.35 });
    held.forEach(function (v) { io.observe(v); });
  })();
})();
