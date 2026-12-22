/* drill.js — reveal drill-gap answers on click. */
(function () {
  'use strict';
  function toggle(g) {
    g.classList.toggle('open');
    var a = g.querySelector('.drill-answer');
    var x = g.querySelector('.drill-explain');
    if (a) a.textContent = g.getAttribute('data-answer') || '';
    if (x) x.textContent = g.getAttribute('data-explain') || '';
  }
  document.addEventListener('click', function (e) {
    var g = null;
    if (e.target && e.target.classList && e.target.classList.contains('drill-gap')) g = e.target;
    else if (e.target && e.target.closest) g = e.target.closest('.drill-gap');
    if (g) toggle(g);
  });
})();
