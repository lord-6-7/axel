/* Work index filter — progressive, no dependencies */
(function () {
  var bar = document.querySelector('.filter-bar');
  var list = document.getElementById('work-list');
  if (!bar || !list) return;
  var empty = document.getElementById('empty-note');
  var rows = Array.prototype.slice.call(list.querySelectorAll('.work-row'));

  function apply(cat) {
    var shown = 0;
    rows.forEach(function (r) {
      var ok = cat === 'all' || r.getAttribute('data-cat') === cat;
      r.classList.toggle('hide', !ok);
      if (ok) shown++;
    });
    if (empty) empty.classList.toggle('show', shown === 0);
    Array.prototype.forEach.call(bar.querySelectorAll('.chip'), function (b) {
      b.classList.toggle('on', b.getAttribute('data-filter') === cat);
    });
    if (history.replaceState) {
      var u = location.pathname + (cat === 'all' ? '' : '?cat=' + cat);
      history.replaceState(null, '', u);
    }
  }

  bar.addEventListener('click', function (e) {
    var b = e.target.closest('.chip');
    if (b) apply(b.getAttribute('data-filter'));
  });

  var q = new URLSearchParams(location.search).get('cat');
  if (q) apply(q);
})();
