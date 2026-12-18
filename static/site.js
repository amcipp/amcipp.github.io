/* AMCIPP site: section menus, search, phone menu, newsletter form. */
(function () {
  var header = document.querySelector('.site-header');
  if (!header) return;
  var root = document.documentElement.getAttribute('data-root') || '';
  var assetsDir = document.documentElement.getAttribute('data-assets') || '';
  var lang = document.documentElement.lang || 'fr';
  var navBtns = [].slice.call(header.querySelectorAll('.nav-btn'));
  var searchBtn = header.querySelector('.search-btn'), searchPanel = document.getElementById('search-panel');
  var menu = header.querySelector('.menu');

  function closeAll(except) {
    navBtns.forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      document.getElementById(b.getAttribute('aria-controls')).hidden = true;
    });
    if (except !== searchBtn && searchBtn) { searchBtn.setAttribute('aria-expanded', 'false'); searchPanel.hidden = true; }
  }
  function toggle(btn, panel, open) {
    closeAll(btn);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    panel.hidden = !open;
  }
  navBtns.forEach(function (b) {
    var panel = document.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click', function () { toggle(b, panel, b.getAttribute('aria-expanded') !== 'true'); });
  });

  // search: index loaded on first use, matched without accents or Arabic short vowels
  var docs = null, results = searchPanel && searchPanel.querySelector('.search-results');
  var input = searchPanel && searchPanel.querySelector('input'), form = searchPanel && searchPanel.querySelector('form');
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
    return (start > 0 ? '… ' : '') + text.slice(start, start + 170) + '…';
  }
  function run() {
    var q = norm(input.value).trim(), words = q.split(/\s+/).filter(function (w) { return w.length > 1; });
    results.textContent = '';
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
      results.textContent = '';
      if (!hits.length) {
        var li = document.createElement('li'); li.className = 'none'; li.textContent = form.getAttribute('data-none'); results.appendChild(li); return;
      }
      hits.slice(0, 8).forEach(function (h) {
        var li = document.createElement('li'), a = document.createElement('a'), t = document.createElement('span'), s = document.createElement('span');
        a.href = root + h.x.u; t.className = 'r-t'; t.textContent = h.x.t; s.className = 'r-s';
        s.textContent = snippet(h.x.x, h.x.nx, words[0]);
        a.appendChild(t); a.appendChild(s); li.appendChild(a); results.appendChild(li);
      });
    }).catch(function () {});
  }
  if (searchBtn) {
    searchBtn.addEventListener('click', function () {
      var open = searchBtn.getAttribute('aria-expanded') !== 'true';
      toggle(searchBtn, searchPanel, open);
      if (open) { load(); setTimeout(function () { input.focus(); }, 0); }
    });
    input.addEventListener('input', run);
    form.addEventListener('submit', function (e) { e.preventDefault(); run(); });
    searchPanel.querySelector('.search-close').addEventListener('click', function () { closeAll(); searchBtn.focus(); });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = navBtns.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0]
      || (searchBtn && searchBtn.getAttribute('aria-expanded') === 'true' ? searchBtn : null);
    if (open) { closeAll(); open.focus(); return; }
    if (header.classList.contains('menu-open')) { header.classList.remove('menu-open'); menu.setAttribute('aria-expanded', 'false'); menu.focus(); }
  });
  document.addEventListener('click', function (e) {
    if (!header.contains(e.target)) closeAll();
  });
  if (menu) {
    menu.addEventListener('click', function () {
      var open = !header.classList.contains('menu-open');
      header.classList.toggle('menu-open', open);
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (!open) closeAll();
    });
    window.matchMedia('(min-width: 1180px)').addEventListener('change', function (m) {
      if (m.matches) { header.classList.remove('menu-open'); menu.setAttribute('aria-expanded', 'false'); closeAll(); }
    });
  }
  header.querySelectorAll('.mega a').forEach(function (a) { a.addEventListener('click', function () { closeAll(); header.classList.remove('menu-open'); }); });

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
})();
