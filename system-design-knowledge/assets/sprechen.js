/* sprechen.js — read-aloud recognition for .sprechen-item targets. */
(function () {
  'use strict';
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) return;
  function norm(s) {
    return String(s || '').toLowerCase().replace(/[^a-z0-9']/g, ' ').replace(/\s+/g, ' ').trim();
  }
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest ? e.target.closest('.speak-btn') : null;
    if (!b) return;
    var item = b.closest('.sprechen-item');
    if (!item) return;
    var target = item.getAttribute('data-say') || '';
    var rec = new SR();
    rec.lang = document.documentElement.getAttribute('lang') || 'en-US';
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    rec.onresult = function (ev) {
      var text = ev.results[0][0].transcript;
      item.setAttribute('data-heard', text);
      item.classList.toggle('ok', norm(text) === norm(target));
    };
    rec.onerror = function () {};
    try { rec.start(); } catch (err) {}
  });
})();
