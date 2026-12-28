/* AXEL — hosting page: theme, nav, mobile menu, reveal */
(function () {
  var root = document.documentElement;

  /* ---------- WhatsApp link: change the number HERE only ----------
     The hero button, the four package buttons and the contact link all
     read this one constant. */
  var WA_URL = 'https://wa.me/TX0.0?s=t';
  document.querySelectorAll('[data-wa]').forEach(function (a) {
    a.setAttribute('href', WA_URL);
    a.setAttribute('target', '_blank');
    a.setAttribute('rel', 'noopener');
  });

  function setTheme(t) {
    root.setAttribute('data-theme', t);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', t === 'dark' ? '#0a0a0a' : '#f6f5f2');
    try { localStorage.setItem('axel.theme', t); } catch (e) {}
  }
  var stored = null;
  try { stored = localStorage.getItem('axel.theme'); } catch (e) {}
  var params = new URLSearchParams(location.search);
  setTheme(params.get('theme') || stored || 'light');

  var themeBtn = document.getElementById('theme-btn');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });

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

  /* ---------- tab bar swipe: horizontal changes page, vertical scrolls ---------- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tabbar .tab'));
  var curIndex = tabs.findIndex(function (t) { return t.classList.contains('on'); });
  if (tabs.length && curIndex > -1) {
    var sx = 0, sy = 0, tracking = false, horiz = false;
    var MIN = 64;      /* px of travel before a swipe counts */
    var SLOPE = 1.4;   /* horizontal must beat vertical by this factor */

    window.addEventListener('touchstart', function (e) {
      if (e.touches.length !== 1) { tracking = false; return; }
      sx = e.touches[0].clientX; sy = e.touches[0].clientY;
      tracking = true; horiz = false;
    }, { passive: true });

    window.addEventListener('touchmove', function (e) {
      if (!tracking || e.touches.length !== 1) return;
      var dx = e.touches[0].clientX - sx, dy = e.touches[0].clientY - sy;
      if (!horiz) {
        if (Math.abs(dx) < 10 && Math.abs(dy) < 10) return;
        horiz = Math.abs(dx) > Math.abs(dy) * SLOPE;
        if (!horiz) tracking = false;   /* it is a scroll: hands off */
      }
      /* horizontal: claim the gesture so the browser does not treat a
         rightward swipe as its own back navigation */
      if (horiz && e.cancelable) e.preventDefault();
    }, { passive: false });

    window.addEventListener('touchend', function (e) {
      if (!tracking) return;
      tracking = false;
      var t = e.changedTouches[0];
      var dx = t.clientX - sx, dy = t.clientY - sy;
      if (Math.abs(dx) < MIN) return;
      if (Math.abs(dx) < Math.abs(dy) * SLOPE) return;
      /* RTL: swiping right brings in the page that sits to the left = next tab */
      var next = dx > 0 ? curIndex + 1 : curIndex - 1;
      if (next < 0 || next >= tabs.length) return;
      location.href = tabs[next].getAttribute('href');
    }, { passive: true });
  }

  var items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  }
})();
