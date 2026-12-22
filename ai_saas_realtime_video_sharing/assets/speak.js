/* speak.js — read a .audio span's data-say aloud (text-to-speech). */
(function () {
  'use strict';
  document.addEventListener('click', function (e) {
    var el = e.target && e.target.closest ? e.target.closest('.audio') : null;
    if (!el) return;
    if (!('speechSynthesis' in window)) return;
    var text = el.getAttribute('data-say') || el.textContent;
    var u = new SpeechSynthesisUtterance(text);
    u.lang = document.documentElement.getAttribute('lang') || 'en-US';
    speechSynthesis.speak(u);
  });
})();
