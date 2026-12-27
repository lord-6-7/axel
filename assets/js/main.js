/* AXEL — site behaviour: language, theme, reveal, hover preview */
(function () {
  var root = document.documentElement;
  var params = new URLSearchParams(location.search);
  var isStatic = params.has('static');

  /* ---------- language ---------- */
  function setLang(lang) {
    root.setAttribute('data-lang', lang);
    root.setAttribute('lang', lang);
    root.setAttribute('dir', lang === 'ar' ? 'rtl' : 'ltr');
    document.querySelectorAll('[data-set-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === lang));
    });
    try { localStorage.setItem('axel.lang', lang); } catch (e) {}
  }
  var storedLang = null;
  try { storedLang = localStorage.getItem('axel.lang'); } catch (e) {}
  setLang(params.get('lang') || storedLang || 'en');

  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang')); });
  });

  /* ---------- theme ---------- */
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', t === 'dark' ? '#0a0a0a' : '#f6f5f2');
    try { localStorage.setItem('axel.theme', t); } catch (e) {}
  }
  var storedTheme = null;
  try { storedTheme = localStorage.getItem('axel.theme'); } catch (e) {}
  setTheme(params.get('theme') || storedTheme || 'light');

  var themeBtn = document.getElementById('theme-btn');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });

  /* ---------- nav + progress ---------- */
  var nav = document.getElementById('nav');
  var progress = document.getElementById('progress');
  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    if (nav) nav.classList.toggle('scrolled', y > 12);
    if (progress) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = 'scaleX(' + (h > 0 ? Math.min(y / h, 1) : 0) + ')';
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- mobile menu ---------- */
  var burger = document.getElementById('burger');
  var menu = document.getElementById('menu');
  function closeMenu() {
    if (!menu) return;
    menu.classList.remove('open');
    if (burger) burger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeMenu); });
  }

  /* ---------- reveal ---------- */
  var items = document.querySelectorAll('.reveal');
  if (isStatic || !('IntersectionObserver' in window)) {
    root.classList.add('static');
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- work hover preview ---------- */
  var peek = document.getElementById('peek');
  var peekMark = document.getElementById('peek-mark');
  var peekNum = document.getElementById('peek-num');
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (peek && canHover && !isStatic) {
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = null, active = false;
    function loop() {
      cx += (tx - cx) * 0.16;
      cy += (ty - cy) * 0.16;
      peek.style.transform = 'translate(' + (cx - 140) + 'px,' + (cy - 100) + 'px) scale(' + (active ? 1 : 0.92) + ')';
      raf = requestAnimationFrame(loop);
    }
    document.querySelectorAll('.work-row').forEach(function (row) {
      row.addEventListener('mouseenter', function () {
        if (peekMark) peekMark.textContent = row.getAttribute('data-peek') || '';
        if (peekNum) peekNum.textContent = row.getAttribute('data-num') || '';
        active = true;
        peek.classList.add('on');
        if (!raf) loop();
      });
      row.addEventListener('mouseleave', function () {
        active = false;
        peek.classList.remove('on');
      });
    });
    window.addEventListener('mousemove', function (e) {
      tx = e.clientX; ty = e.clientY;
      if (!cx && !cy) { cx = tx; cy = ty; }
    }, { passive: true });
  }
})();
