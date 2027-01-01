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
    if (on) {
      panel.classList.remove('enter'); void panel.offsetWidth; panel.classList.add('enter');
      var here = panel.querySelector('.dd-item.here');   // À propos opens on the page being read, its parts already to the side
      if (here && hoverable.matches) here.classList.add('open');
    }
    else [].forEach.call(panel.querySelectorAll('.dd-item.open'), function (d) { d.classList.remove('open'); });
  }
  // Domaines: the group under the pointer opens its committees to the side; a short pause lets the pointer cross the other group on its way there
  [].forEach.call(header.querySelectorAll('.dd'), function (dd) {
    var rows = [].slice.call(dd.querySelectorAll('.dd-item')), ddTimer = null;
    var openRow = function (it) { rows.forEach(function (d) { d.classList.toggle('open', d === it); }); };
    rows.forEach(function (it) {
      it.addEventListener('mouseenter', function () {
        if (!hoverable.matches) return;
        clearTimeout(ddTimer);
        if (rows.some(function (d) { return d.classList.contains('open'); })) ddTimer = setTimeout(function () { openRow(it); }, 160);
        else openRow(it);
      });
      it.addEventListener('mouseleave', function () { clearTimeout(ddTimer); });
      it.addEventListener('focusin', function () { clearTimeout(ddTimer); openRow(it); });   // from the keyboard, the row in focus is the only one open
    });
  });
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

  // Home opening, for visitors arriving from outside the site (the head script decided and marked html.intro): the logo's own drawing. A pen
  // draws the line until the programme starts and the path that rises after it; a scan uncovers the path that would
  // have been kept without it, never observed (dashed); the gap between them is hatched and measured. Then the lines
  // thicken into the mark's bands, the square turns navy and the gap orange, the real logo takes over and opens out,
  // the four values come in, and the logo flies to its place in the header as the page appears. Three sentences carry
  // the meaning. Skip, Escape, a click, the wheel or a scrolling key end it at once; the page behind is inert. A
  // script that arrives late (slow connection) does not start it, and nothing can leave the page hidden.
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
      window.removeEventListener('resize', onResize);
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
      if (!fast) { done(); return; }
      window.dispatchEvent(new Event('amcipp:intro-lift'));
      var out = layer.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 260, easing: 'ease-out', fill: 'forwards' });
      out.onfinish = done;
      out.oncancel = done;
    }
    function onResize() { finish(true); }
    if (performance.now() > 2500) { finish(true); return; }
    layer.querySelector('.intro-skip').addEventListener('click', function (e) { e.stopPropagation(); finish(true); });
    layer.addEventListener('click', function () { finish(true); });
    layer.addEventListener('wheel', function (e) { e.preventDefault(); finish(true); }, { passive: false });
    document.addEventListener('keydown', onKey, true);
    window.addEventListener('pageshow', function (e) { if (e.persisted) finish(true); });

    var q = function (s) { return layer.querySelector(s); };
    var qa = function (s) { return Array.prototype.slice.call(layer.querySelectorAll(s)); };
    var A = function (el, kf, o) { var a = el.animate(kf, o); anims.push(a); return a; };
    var at = function (ms, fn) { timers.push(setTimeout(function () { if (ended) return; try { fn(); } catch (e) { finish(true); } }, ms)); };
    var EASE = 'cubic-bezier(.45,0,.25,1)', OUT = 'cubic-bezier(.16,.84,.24,1)';
    var fig = q('.ifig'), cam = q('.icam'), svg = q('.im'), logo = q('.ilogo'), vals = q('.ivals');
    var lines = qa('.iq-l'), lab = {}, lead = {};
    qa('.im-l').forEach(function (l) { lab[l.getAttribute('data-k')] = l; });
    qa('.im-r').forEach(function (l) { lead[l.getAttribute('data-r')] = l; });
    var len = function (el) { return parseFloat(el.style.getPropertyValue('--len')); };
    function draw(el, start, dur, ease) {
      return A(el, [{ strokeDashoffset: len(el) }, { strokeDashoffset: 0 }], { duration: dur, delay: start, easing: ease || EASE, fill: 'both' });
    }
    // a fade-in holds its first frame while it waits; a fade-out must not, or it would show the element from the start
    function fade(el, start, dur, a, b) { return A(el, [{ opacity: a }, { opacity: b }], { duration: dur, delay: start, easing: 'ease-out', fill: a < b ? 'both' : 'forwards' }); }
    function lineIn(i, t) {
      A(lines[i], [{ opacity: 0, transform: 'translateY(28px)', clipPath: 'inset(0 0 100% 0)' }, { opacity: 1, transform: 'none', clipPath: 'inset(0)' }],
        { duration: 780, delay: t, easing: OUT, fill: 'both' });
    }
    function lineOut(i, t) { A(lines[i], [{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-18px)' }], { duration: 380, delay: t, easing: 'ease-in', fill: 'forwards' }); }
    function points(el, from, to) {
      var n = el.getTotalLength(), k = Math.max(2, Math.ceil(n / 12)), out = [];
      for (var i = 0; i <= k; i++) { var p = el.getPointAtLength(n * i / k); out.push({ x: p.x, y: p.y, t: from + (to - from) * i / k }); }
      return out;
    }
    var tr = function (p) { return 'translate(' + p.x.toFixed(1) + 'px,' + p.y.toFixed(1) + 'px)'; };

    function start() {
      layer.classList.add('on');
      window.addEventListener('resize', onResize);
      var trunk = q('.im-trunk'), up = q('.im-up'), F = trunk.getPointAtLength(trunk.getTotalLength());
      // 1. the question; the pen draws the line until the programme starts, the camera pulling back
      lineIn(0, 150);
      A(cam, [{ transform: 'scale(1.5)' }, { transform: 'none' }], { duration: 2100, delay: 150, easing: 'cubic-bezier(.55,0,.2,1)', fill: 'both' });
      draw(trunk, 300, 760);
      // the comparison group, drawn with the treated line and parallel to it: first until the programme, then on
      var cmp = q('.im-c');
      if (cmp) {
        var cl = len(cmp), pre = parseFloat(cmp.getAttribute('data-pre'));
        A(cmp, [{ strokeDashoffset: cl, offset: 0, easing: EASE }, { strokeDashoffset: cl - pre, offset: 760 / 1880 },
                { strokeDashoffset: cl - pre, offset: 980 / 1880, easing: EASE }, { strokeDashoffset: 0, offset: 1 }],
          { duration: 1880, delay: 300, fill: 'both' });
      }
      draw(q('.im-k'), 1080, 220);
      fade(lab.prog, 1220, 360, 0, 1);
      draw(up, 1280, 900);
      draw(lead.up, 2180, 200, 'linear');
      fade(lab.up, 2230, 360, 0, 1);
      var p1 = points(trunk, 300, 1060), p2 = points(up, 1280, 2180), kf = [], total = 2380;
      kf.push({ offset: 0, transform: tr(p1[0]), opacity: 0 }, { offset: 280 / total, transform: tr(p1[0]), opacity: 0 });
      p1.concat(p2).forEach(function (p) { kf.push({ offset: p.t / total, transform: tr(p), opacity: 1 }); });
      kf.push({ offset: 1, transform: tr(p2[p2.length - 1]), opacity: 0 });
      A(q('.im-pen'), kf, { duration: total, fill: 'both' });
      // 2. what would have happened without it cannot be seen: a scan uncovers the dashed path
      lineOut(0, 2500);
      lineIn(1, 2660);
      var scan = q('.im-scan'), cfm = q('.im-cfm'), end = q('.im-low').getPointAtLength(q('.im-low').getTotalLength());
      fade(scan, 2820, 200, 0, 1);
      // the hidden path is the comparison group's trend carried up: a link of fixed length rides both, with the scan
      if (lead.cmp) draw(lead.cmp, 2640, 200, 'linear');
      if (lab.cmp) fade(lab.cmp, 2690, 360, 0, 1);
      var lift = q('.im-lift'), lowP = q('.im-low');
      if (lift && cmp) {
        var xEnd = Math.min(end.x, 1000), nl = lowP.getTotalLength(), kfL = [], prev = null;
        for (var j = 0; j <= 120; j++) {
          var pt = lowP.getPointAtLength(nl * j / 120);
          if (pt.x >= xEnd) {
            if (prev) { var u = (xEnd - prev.x) / (pt.x - prev.x); pt = { x: xEnd, y: prev.y + (pt.y - prev.y) * u }; }
            kfL.push({ offset: 1, transform: tr(pt) }); break;
          }
          kfL.push({ offset: Math.max(0, (pt.x - F.x) / (xEnd - F.x)), transform: tr(pt) }); prev = pt;
        }
        kfL[kfL.length - 1].offset = 1;
        // the link rises from the comparison group to the fork, then rides on: the trend is carried up, never seen
        fade(lift, 2690, 120, 0, 1);
        A(q('.im-lc'), [{ transform: 'scaleY(0)' }, { transform: 'none' }], { duration: 170, delay: 2690, easing: 'cubic-bezier(.3,0,.2,1)', fill: 'both' });
        fade(q('.im-ld:not(.im-ld2)'), 2830, 90, 0, 1);
        A(lift, kfL, { duration: 900, delay: 2860, easing: 'cubic-bezier(.4,0,.55,1)', fill: 'both' });
        fade(lift, 3760, 240, 1, 0);
      }
      A(scan, [{ transform: 'translateX(' + F.x.toFixed(1) + 'px)' }, { transform: 'translateX(' + Math.min(end.x, 1000).toFixed(1) + 'px)' }],
        { duration: 900, delay: 2860, easing: 'cubic-bezier(.4,0,.55,1)', fill: 'both' });
      A(cfm, [{ strokeDashoffset: len(cfm) }, { strokeDashoffset: len(cfm) * 0.06 }], { duration: 900, delay: 2860, easing: 'cubic-bezier(.4,0,.55,1)', fill: 'both' });
      at(3760, function () { A(cfm, [{ strokeDashoffset: len(cfm) * 0.06 }, { strokeDashoffset: 0 }], { duration: 120, fill: 'forwards' }); });
      fade(scan, 3760, 240, 1, 0);
      draw(lead.low, 3780, 200, 'linear');
      fade(lab.low, 3830, 360, 0, 1);
      // 3. the gap between the two is their impact: hatched from the fork outward, then measured
      lineOut(1, 4300);
      lineIn(2, 4460);
      qa('.im-h').forEach(function (h, i) { draw(h, 4500 + i * 16, 240, 'cubic-bezier(.3,0,.3,1)'); });
      var m = qa('.im-m');
      draw(m[0], 5250, 100, 'linear');
      draw(m[1], 5330, 280);
      draw(m[2], 5590, 100, 'linear');
      draw(lead.mid, 5660, 200, 'linear');
      fade(lab.mid, 5700, 360, 0, 1);
      // 4. the drawing becomes the mark: navy, white bands and the orange gap open out from the fork, where the
      //    programme starts, and cover the lines; then the real logo takes over
      lineOut(2, 6150);
      qa('.im-l, .im-r, .im-k, .im-m').forEach(function (el) { fade(el, 6150, 300, 1, 0); });
      A(q('.im-rvc'), [{ transform: 'scale(0)' }, { transform: 'scale(1300)' }], { duration: 820, delay: 6250, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'forwards' });
      var mk = (logo.getAttribute('data-mark') || '0 0 0 0').split(' ');
      var markClip = 'inset(' + mk[0] + '% ' + mk[1] + '% ' + mk[2] + '% ' + mk[3] + '%)';
      logo.style.clipPath = markClip;
      fade(logo, 7060, 300, 0, 1);
      fade(svg, 7120, 300, 1, 0);
      // 5. the logo opens out, centred, and the four values come in under it
      var r0 = fig.getBoundingClientRect(), s = r0.width, vw = window.innerWidth, vh = window.innerHeight;
      var Wt = Math.min(820, vw * 0.86), f = Wt / logo.offsetWidth, Ht = Wt * 419 / 1640;
      var ox = logo.offsetLeft, oy = logo.offsetTop, L0 = (vw - Wt) / 2, T0 = vh * 0.42 - Ht / 2;
      // the move and the unfolding name are computed together, frame by frame, so that the visible width grows evenly
      // from the mark alone to the whole logo and never runs past the edge of a small screen
      var tx = L0 - r0.left - f * ox, ty = T0 - r0.top - f * oy, ins = mk.map(parseFloat), a0 = 1 - (ins[1] + ins[3]) / 100;
      var easeIO = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
      var kfT = [], kfC = [], N = 24, unfold = '';
      for (var i = 0; i <= N; i++) {
        var t = i / N, e = easeIO(t), sc = 1 + (f - 1) * e, vis = Math.min(1 - ins[3] / 100, (a0 + (f - a0) * e) / sc);
        unfold = 'translate(' + (tx * e).toFixed(2) + 'px,' + (ty * e).toFixed(2) + 'px) scale(' + sc.toFixed(5) + ')';
        kfT.push({ offset: t, transform: unfold });
        kfC.push({ offset: t, clipPath: 'inset(' + (ins[0] * (1 - e)).toFixed(3) + '% ' + Math.max(0, (1 - ins[3] / 100 - vis) * 100).toFixed(3) + '% '
                   + (ins[2] * (1 - e)).toFixed(3) + '% ' + (ins[3] * (1 - e)).toFixed(3) + '%)' });
      }
      A(fig, kfT, { duration: 950, delay: 7380, fill: 'forwards' });
      A(logo, kfC, { duration: 950, delay: 7380, fill: 'forwards' });
      at(8150, function () {
        vals.style.top = (T0 + Ht + 46).toFixed(0) + 'px';
        vals.style.visibility = 'visible';
        fade(q('.ivals-h'), 0, 320, 0, 1);
        qa('.ivals li').forEach(function (li, i) {
          A(li, [{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 90 + i * 90, easing: OUT, fill: 'both' });
        });
      });
      // 6. the logo flies to its place in the header as the page appears
      at(9250, function () {
        var hd = document.querySelector('.site-header .logo img'), lr = logo.getBoundingClientRect();
        fade(vals, 0, 260, 1, 0);
        fade(q('.intro-skip'), 0, 200, 1, 0);
        window.dispatchEvent(new Event('amcipp:intro-lift'));
        A(q('.ibg'), [{ opacity: 1 }, { opacity: 0 }], { duration: 700, delay: 120, easing: 'ease-in-out', fill: 'forwards' });
        if (!hd || !lr.width) { timers.push(setTimeout(function () { finish(true); }, 300)); return; }
        var h = hd.getBoundingClientRect(), g = f * h.width / lr.width;
        var fly = 'translate(' + (h.left - r0.left - g * ox).toFixed(1) + 'px,' + (h.top - r0.top - g * oy).toFixed(1) + 'px) scale(' + g.toFixed(5) + ')';
        var a = A(fig, [{ transform: unfold }, { transform: fly }], { duration: 820, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' });
        a.onfinish = function () { finish(false); };
      });
    }
    function safeStart() {
      try { start(); } catch (e) { finish(true); return; }
      timers.push(setTimeout(function () { finish(true); }, 18000));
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

  // Sub-navigation rows (À propos, the conference and its second row of tabs): on a narrow screen, bring the current
  // page's link into the visible part of each row, without moving the page itself (only when the row is on screen and
  // no section anchor was asked for)
  (function () {
    if (location.hash) return;
    Array.prototype.forEach.call(document.querySelectorAll('.subnav [aria-current]'), function (cur) {
      var row = cur.closest('ul'), r = row.getBoundingClientRect();
      if (row.scrollWidth <= row.clientWidth || r.top < 0 || r.bottom > window.innerHeight) return;
      var c = cur.getBoundingClientRect();
      row.scrollLeft += (c.left + c.width / 2) - (r.left + r.width / 2);
    });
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

// Actualités: filter the posts by topic and year. The choice is kept in the address (?topic=maroc&year=2026), so a
// filtered list can be bookmarked or shared; without scripts every post shows and the filters stay hidden.
(function () {
  var blog = document.querySelector('.blog');
  if (!blog) return;
  var bar = blog.querySelector('.blog-bar'), none = blog.querySelector('.blog-none'), count = blog.querySelector('.bf-count');
  var selT = bar.querySelector('#bf-topic'), selY = bar.querySelector('#bf-year');
  var cards = [].slice.call(blog.querySelectorAll('.post-card'));
  var forms = JSON.parse(count.getAttribute('data-forms'));
  var plural = window.Intl && Intl.PluralRules ? new Intl.PluralRules(document.documentElement.lang) : null;
  function words(n) {
    var k = n === 0 && forms.zero ? 'zero' : (plural ? plural.select(n) : (n === 1 ? 'one' : 'other'));
    return (forms[k] || forms.other).replace('{n}', String(n));
  }
  function pick(sel, v) {
    for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === v) { sel.value = v; return; }
  }
  function apply(keep) {
    var t = selT.value, y = selY.value, n = 0;
    cards.forEach(function (c) {
      var on = (!t || c.getAttribute('data-topic') === t) && (!y || c.getAttribute('data-year') === y);
      c.hidden = !on;
      if (on) n++;
    });
    none.hidden = n > 0;
    count.textContent = words(n);
    if (keep === true) return;
    var q = new URLSearchParams(location.search);
    if (t) q.set('topic', t); else q.delete('topic');
    if (y) q.set('year', y); else q.delete('year');
    var s = q.toString();
    history.replaceState(history.state, '', location.pathname + (s ? '?' + s : '') + location.hash);
  }
  var q = new URLSearchParams(location.search);
  pick(selT, q.get('topic') || '');
  pick(selY, q.get('year') || '');
  bar.hidden = false;
  apply(true);
  selT.addEventListener('change', apply);
  selY.addEventListener('change', apply);
  bar.addEventListener('submit', function (e) { e.preventDefault(); });
  none.querySelector('button').addEventListener('click', function () {
    selT.value = ''; selY.value = ''; apply(); selT.focus();
  });
})();

// A post's "copy the link" button, shown only where the browser lets the page write to the clipboard
(function () {
  var b = document.querySelector('.sh-copy');
  if (!b || !navigator.clipboard || !window.isSecureContext) return;
  var msg = document.querySelector('.sh-msg'), timer;
  b.hidden = false;
  b.addEventListener('click', function () {
    navigator.clipboard.writeText(b.getAttribute('data-url')).then(function () {
      msg.textContent = b.getAttribute('data-done');
      clearTimeout(timer);
      timer = setTimeout(function () { msg.textContent = ''; }, 4000);
    });
  });
})();

// The conference home's countdown: a split-flap clock in days, hours, minutes and seconds to the conference day in Rabat.
// A digit that changes flips like the panels of an old station board; with reduced motion it simply changes.
(function () {
  var box = document.querySelector('.cd');
  if (!box) return;
  var to = Date.parse(box.getAttribute('data-to')), reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var note = document.querySelector('.cd-left'), units = {};
  ['d', 'h', 'm', 's'].forEach(function (k) {
    var u = box.querySelector('.cd-' + k + ' .cd-card');
    units[k] = {card: u, t: u.querySelector('.cd-t b'), b: u.querySelector('.cd-b b'), ft: u.querySelector('.cd-ft b'), fb: u.querySelector('.cd-fb b'), v: null};
  });
  function show(k, v) {
    var u = units[k];
    if (u.v === v) return;
    if (u.v === null || reduce) {
      u.t.textContent = u.b.textContent = u.ft.textContent = u.fb.textContent = v;
    } else {
      u.ft.textContent = u.v; u.b.textContent = u.v;     // the old value folds away from the top
      u.t.textContent = v; u.fb.textContent = v;         // the new one falls into the bottom half
      u.card.classList.remove('flip'); void u.card.offsetWidth; u.card.classList.add('flip');
    }
    u.v = v;
  }
  function done() { box.hidden = true; if (note) note.textContent = box.getAttribute('data-today'); }
  Object.keys(units).forEach(function (k) {
    units[k].card.querySelector('.cd-fb').addEventListener('animationend', function () { var u = units[k]; u.b.textContent = u.ft.textContent = u.v; u.card.classList.remove('flip'); });
  });
  var pad = function (n) { return n < 10 ? '0' + n : String(n); }, timer;
  function tick() {
    var left = Math.floor((to - Date.now()) / 1000);
    if (left <= 0) { clearInterval(timer); done(); return; }
    var d = Math.floor(left / 86400); left -= d * 86400;
    var h = Math.floor(left / 3600); left -= h * 3600;
    var m = Math.floor(left / 60), s = left - m * 60;
    show('d', d < 10 ? '0' + d : String(d)); show('h', pad(h)); show('m', pad(m)); show('s', pad(s));
  }
  if (to - Date.now() <= 0) { done(); return; }
  box.hidden = false;
  if (note) note.hidden = true;
  tick();
  timer = setInterval(tick, 1000);
})();
