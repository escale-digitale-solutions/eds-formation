/* CSS handles continuous movement. Gestures adjust an independent offset. */
(function () {
  'use strict';
  var el = document.getElementById('clients-reel');
  if (!el) return;
  var group = el.querySelector('.reel-group');
  if (!group || !group.firstElementChild) return;

  var pointer = null, x = 0, offset = 0, timer;
  function shift(px) {
    var width = group.getBoundingClientRect().width;
    if (!width || !px) return;
    offset = ((offset + px / width) % 1 + 1) % 1;
    el.style.setProperty('--drag-shift', (-100 * offset) + '%');
  }
  function hold() {
    clearTimeout(timer);
    el.setAttribute('data-held', '');
  }
  function release() {
    clearTimeout(timer);
    el.removeAttribute('data-held');
    pointer = null;
  }
  function resume(delay) {
    clearTimeout(timer);
    timer = setTimeout(function () { if (pointer === null) release(); }, delay);
  }
  function begin(id, clientX) {
    if (pointer !== null) return;
    pointer = id;
    x = clientX;
    el.removeAttribute('data-keyboard-pause');
    hold();
  }
  function move(id, clientX) {
    if (pointer !== id) return;
    shift(x - clientX);
    x = clientX;
  }
  function end(id) {
    if (pointer !== id) return;
    pointer = null;
    resume(350);
  }
  if (window.PointerEvent) {
    el.addEventListener('pointerdown', function (e) {
      if (!e.isPrimary || e.button !== 0 || pointer !== null) return;
      begin(e.pointerId, e.clientX);
      try { el.setPointerCapture(e.pointerId); } catch (_) { /* Window handlers remain active. */ }
    });
    window.addEventListener('pointermove', function (e) {
      if (pointer !== e.pointerId) return;
      if (e.pointerType === 'mouse' && !e.buttons) return end(e.pointerId);
      move(e.pointerId, e.clientX);
    }, {passive:true});
    function finish(e) { end(e.pointerId); }
    window.addEventListener('pointerup', finish, true);
    window.addEventListener('pointercancel', finish, true);
    el.addEventListener('lostpointercapture', finish);
  } else {
    // Older touch browsers without Pointer Events.
    el.addEventListener('touchstart', function (e) {
      if (e.touches.length === 1) begin('touch', e.touches[0].clientX);
    }, {passive:true});
    el.addEventListener('touchmove', function (e) {
      if (e.touches.length === 1) move('touch', e.touches[0].clientX);
    }, {passive:true});
    function endTouch() { end('touch'); }
    window.addEventListener('touchend', endTouch, true);
    window.addEventListener('touchcancel', endTouch, true);
    el.addEventListener('mousedown', function (e) {
      if (!e.button) begin('mouse', e.clientX);
    });
    window.addEventListener('mousemove', function (e) { move('mouse', e.clientX); });
    window.addEventListener('mouseup', function () { end('mouse'); });
  }
  el.addEventListener('wheel', function (e) {
    if (e.ctrlKey || pointer !== null) return;
    var dx = e.shiftKey && !e.deltaX ? e.deltaY : e.deltaX;
    if (!dx || (!e.shiftKey && Math.abs(dx) <= Math.abs(e.deltaY))) return;
    e.preventDefault();
    hold();
    shift(dx * (e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? el.clientWidth : 1));
    resume(350);
  }, {passive:false});
  el.addEventListener('keydown', function (e) {
    if (e.key === ' ') {
      e.preventDefault();
      if (e.repeat) return;
      if (el.hasAttribute('data-keyboard-pause')) el.removeAttribute('data-keyboard-pause');
      else el.setAttribute('data-keyboard-pause', '');
    } else if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      e.preventDefault();
      hold();
      shift((e.key === 'ArrowLeft' ? -1 : 1) * group.getBoundingClientRect().width / group.children.length);
      resume(850);
    }
  });
  function reset() {
    release();
    el.removeAttribute('data-keyboard-pause');
  }
  el.addEventListener('blur', function () { el.removeAttribute('data-keyboard-pause'); });
  window.addEventListener('blur', reset);
  window.addEventListener('pageshow', reset);
  document.addEventListener('visibilitychange', reset);
  el.setAttribute('data-controls', '');
}());
