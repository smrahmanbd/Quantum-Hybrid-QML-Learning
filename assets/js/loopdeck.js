/* Causal loop presentations (decks/loops-*.html): one slide at a time, with the arrows named in the slide's data-hl
   lit up on the diagram that loops.js has drawn. Keys: arrows, PageUp/PageDown, space, Home, End, F for full screen. */
(function () {
  var deck = document.querySelector('.ld'); if (!deck) return;
  var slides = Array.prototype.slice.call(deck.querySelectorAll('.ld-slide'));
  var svg = deck.querySelector('.cl-svg'), count = deck.querySelector('.ld-count'), dots = deck.querySelector('.ld-dots');
  var prev = deck.querySelector('.ld-prev'), next = deck.querySelector('.ld-next'), full = deck.querySelector('.ld-full');
  var i = 0;
  deck.classList.add('js');
  slides.forEach(function (s, k) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'ld-dot';
    b.setAttribute('aria-label', 'Slide ' + (k + 1) + ': ' + (s.dataset.title || ''));
    b.addEventListener('click', function () { go(k); }); dots.appendChild(b);
  });
  function light(s) {
    if (!svg) return;
    var hl = (s.dataset.hl || '').split(' ').filter(Boolean), lp = s.dataset.lp || '', nodes = {};
    hl.forEach(function (k) { var p = k.split('>'); nodes[p[0]] = 1; nodes[p[1]] = 1; });
    svg.classList.toggle('cl-focus', hl.length > 0);
    Array.prototype.forEach.call(svg.querySelectorAll('[data-e],[data-n],[data-l]'), function (el) {
      var on = el.dataset.e ? hl.indexOf(el.dataset.e) >= 0 : el.dataset.n ? !!nodes[el.dataset.n] : (lp && el.dataset.l === lp);
      el.classList.toggle('on', !!on);
    });
  }
  function go(k, quiet) {
    i = Math.max(0, Math.min(slides.length - 1, k));
    slides.forEach(function (s, j) { s.classList.toggle('on', j === i); });
    Array.prototype.forEach.call(dots.children, function (d, j) { d.classList.toggle('on', j === i); if (j === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    var s = slides[i];
    deck.dataset.kind = s.dataset.kind;
    light(s);
    count.textContent = (i + 1) + ' / ' + slides.length;
    prev.disabled = i === 0; next.disabled = i === slides.length - 1;
    if (!quiet) { try { history.replaceState(null, '', '#s' + (i + 1)); } catch (e) { } }
  }
  prev.addEventListener('click', function () { go(i - 1); });
  next.addEventListener('click', function () { go(i + 1); });
  full.addEventListener('click', toggleFull);
  function toggleFull() {
    try {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (deck.requestFullscreen) deck.requestFullscreen().catch(function () { });
    } catch (e) { }
  }
  document.addEventListener('fullscreenchange', function () { full.textContent = document.fullscreenElement ? 'Leave full screen' : 'Full screen'; });
  document.addEventListener('keydown', function (ev) {
    var t = ev.target, tag = t && t.tagName;
    if (ev.altKey || ev.ctrlKey || ev.metaKey || tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    var k = ev.key;
    if (k === 'ArrowRight' || k === 'PageDown') { go(i + 1); ev.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'PageUp') { go(i - 1); ev.preventDefault(); }
    else if (k === ' ' && tag !== 'BUTTON' && tag !== 'A') { go(i + 1); ev.preventDefault(); }
    else if (k === 'Home') { go(0); ev.preventDefault(); }
    else if (k === 'End') { go(slides.length - 1); ev.preventDefault(); }
    else if (k === 'f' || k === 'F') { toggleFull(); }
  });
  var m = /^#s(\d+)$/.exec(location.hash);
  go(m ? +m[1] - 1 : 0, true);
})();
