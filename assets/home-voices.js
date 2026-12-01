(() => {
  const section = document.querySelector('.voices');
  if (!section) return;

  const pages = section.querySelector('.reader-pages');
  const stories = Array.from(pages.querySelectorAll('.reader-quote'));
  if (stories.length < 2) return;

  const controls = section.querySelector('.reader-controls');
  const marks = Array.from(controls.querySelectorAll('.reader-marks i'));
  const status = section.querySelector('.reader-status');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let active = 0;
  let timer = 0;
  let visible = false;
  let hovering = false;
  let focused = false;
  let gesture = null;

  function schedule() {
    window.clearTimeout(timer);
    if (!visible || reduced.matches || document.hidden || focused || hovering || gesture) return;
    const words = stories[active].querySelector('blockquote').textContent.trim().split(/\s+/).length;
    // Leave time to read the entire quotation and the attribution.
    const dwell = Math.max(10000, 3000 + words * 390);
    timer = window.setTimeout(() => select(1), dwell);
  }

  function show() {
    stories.forEach((story, index) => {
      const current = index === active;
      story.classList.toggle('is-current', current);
      story.inert = !current;
      story.setAttribute('aria-hidden', String(!current));
      marks[index].classList.toggle('is-current', current);
    });
  }

  function select(step, announce = false) {
    active = (active + step + stories.length) % stories.length;
    pages.style.setProperty('--reader-shift', step < 0 ? '-10px' : '10px');
    show();
    if (announce) {
      status.textContent = 'Avis ' + (active + 1) + ' sur ' + stories.length + ', ' +
        stories[active].querySelector('figcaption strong').textContent + '.';
    }
    schedule();
  }

  show();
  section.classList.add('voices-ready');
  controls.hidden = false;
  controls.addEventListener('click', event => {
    const button = event.target.closest('button[data-step]');
    if (button) select(Number(button.dataset.step), true);
  });
  controls.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    select(event.key === 'ArrowLeft' ? -1 : 1, true);
  });
  section.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse') { hovering = true; schedule(); }
  });
  section.addEventListener('pointerleave', () => { hovering = false; schedule(); });
  section.addEventListener('focusin', () => { focused = true; schedule(); });
  section.addEventListener('focusout', event => {
    focused = section.contains(event.relatedTarget);
    schedule();
  });

  // Preserve native vertical scrolling, text selection and links within each story.
  pages.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.pointerType === 'mouse' || event.target.closest('a')) return;
    gesture = { id: event.pointerId, x: event.clientX, y: event.clientY };
    schedule();
  });
  function endGesture(event) {
    if (!gesture || event.pointerId !== gesture.id) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    gesture = null;
    if (event.type === 'pointerup' && Math.abs(dx) >= 38 && Math.abs(dx) > 1.4 * Math.abs(dy)) {
      select(dx < 0 ? 1 : -1, true);
    } else {
      schedule();
    }
  }
  window.addEventListener('pointerup', endGesture);
  window.addEventListener('pointercancel', endGesture);
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', schedule);
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      schedule();
    }, {threshold: 0.15});
    observer.observe(section);
  } else {
    visible = true;
    schedule();
  }
})();
