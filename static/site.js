/* AMCIPP site: menu drawer, search, newsletter form. */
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
})();
