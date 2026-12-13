(() => {
  'use strict';
  function mount(demo) {
    const list = demo.querySelector('.xd-tabs');
    const tabs = Array.from(list.querySelectorAll('.xd-tab'));
    const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')));
    const mail = demo.classList.contains('xd-mail');
    const feedback = demo.querySelector('.xd-live');
    let index = 0;

    function choose(next, focusTarget) {
      index = (next + tabs.length) % tabs.length;
      demo.classList.remove('xd-finished');
      if (feedback) feedback.textContent = '';
      tabs.forEach((tab, i) => {
        const current = i === index;
        tab.classList.toggle('xd-past', i < index);
        tab.tabIndex = current ? 0 : -1;
        tab.setAttribute('aria-selected', String(current));
        panels[i].hidden = !current;
        panels[i].classList.toggle('xd-is-changing', current);
      });
      if (focusTarget === 'tab') tabs[index].focus({preventScroll: true});
      if (focusTarget === 'panel') panels[index].focus({preventScroll: true});
    }

    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => choose(i));
      tab.addEventListener('keydown', event => {
        const vertical = list.getAttribute('aria-orientation') === 'vertical';
        const prev = vertical ? 'ArrowUp' : 'ArrowLeft';
        const next = vertical ? 'ArrowDown' : 'ArrowRight';
        let target;
        if (event.key === next) target = i + 1;
        else if (event.key === prev) target = i - 1;
        else if (event.key === 'Home') target = 0;
        else if (event.key === 'End') target = tabs.length - 1;
        else return;
        event.preventDefault();
        choose(target, 'tab');
      });
    });

    if (!mail) return;

    function orient() {
      const row = getComputedStyle(list).flexDirection === 'row';
      list.setAttribute('aria-orientation', row ? 'horizontal' : 'vertical');
    }
    orient();
    if ('ResizeObserver' in window) new ResizeObserver(orient).observe(list);
    else window.addEventListener('resize', orient, {passive: true});

    const radios = Array.from(demo.querySelectorAll('.xd-hours input'));
    function updateHour() {
      const hour = radios.find(radio => radio.checked).value + ' h';
      demo.querySelectorAll('.xd-hour').forEach(slot => slot.textContent = hour);
      return hour;
    }
    radios.forEach(radio => radio.addEventListener('change', updateHour));
    updateHour();

    demo.querySelectorAll('.xd-next').forEach(button => {
      button.addEventListener('click', () => choose(index + 1, 'panel'));
    });
    demo.querySelector('.xd-validate').addEventListener('click', () => {
      demo.classList.add('xd-finished');
      feedback.textContent = 'Réponse validée pour jeudi à ' + updateHour() + '. Aucun message envoyé.';
      demo.querySelector('.xd-restart').focus({preventScroll: true});
    });
    demo.querySelector('.xd-restart').addEventListener('click', () => {
      radios.forEach(radio => radio.checked = radio.defaultChecked);
      updateHour();
      choose(0, 'panel');
    });
  }

  function init() {
    document.querySelectorAll('.xd-demo').forEach(mount);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once:true});
  else init();
})();
