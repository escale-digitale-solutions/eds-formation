(() => {
  'use strict';
  const one = (selector, root = document) => root.querySelector(selector);
  const all = (selector, root = document) => [...root.querySelectorAll(selector)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const topics = all('.j-topic');
  const tasks = all('.j-task');
  const messages = one('#j-state');

  // Le lien de contact ne transmet que la catégorie choisie parmi les trois exemples.
  function interest(task) {
    for (const link of all('[data-intent], .header-cta, .mobile-sticky a, .j-free, .footer-top a[href*="programme=jarvis"]')) {
      const url = new URL(link.href);
      url.searchParams.set('tache', task.dataset.task);
      link.href = url.href;
    }
  }
  function showResult(task, picked) {
    interest(task);
    const result = one('.j-result:not([hidden])', task);
    messages.textContent = picked.textContent.trim() + '. ' + one('h3', result).textContent;
    if (!reduce.matches && result.animate) {
      result.animate([{ opacity: .46, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }],
        {duration: 270, easing: 'cubic-bezier(.16,.76,.35,1)'});
    }
  }
  function selectTask(i) {
    tasks.forEach((task, j) => {
      task.hidden = i !== j;
      topics[j].setAttribute('aria-pressed', String(i === j));
    });
    showResult(tasks[i], one('.long', topics[i]));
  }
  topics.forEach((button, i) => button.addEventListener('click', () => selectTask(i)));
  all('[data-go]').forEach(link => link.addEventListener('click', () => selectTask(Number(link.dataset.go))));
  tasks.forEach(task => {
    const choices = all('.j-variant', task);
    const examples = all('.j-result', task);
    choices.forEach((button, i) => button.addEventListener('click', () => {
      const open = !!one('.j-result:not([hidden]) details[open]', task);
      examples.forEach((result, j) => {
        result.hidden = i !== j;
        one('details', result).open = i === j && open;
        choices[j].setAttribute('aria-pressed', String(i === j));
      });
      showResult(task, button);
    }));
  });
  for (const button of all('.j-copy')) {
    let timer;
    button.addEventListener('click', async () => {
      const paragraph = one('p', button.parentNode);
      const label = one('span', button);
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(paragraph.textContent);
        label.textContent = 'Consigne copiée';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(paragraph);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        label.textContent = 'Texte sélectionné · Copier manuellement';
      }
      messages.textContent = label.textContent;
      timer = setTimeout(() => { label.textContent = 'Copier la consigne'; }, 3200);
    });
  }

  const check = one('.j-other-btn');
  const tools = one('#j-other');
  function setTools(open) {
    check.setAttribute('aria-expanded', String(open));
    tools.hidden = !open;
  }
  check.addEventListener('click', () => setTools(tools.hidden));
  one('.j-tools').addEventListener('keydown', ev => {
    if (ev.key === 'Escape' && !tools.hidden) {
      setTools(false);
      check.focus();
    }
  });

  // Le film se joue à l'endroit touché. Aucun lien ni changement d'URL.
  const films = all('.j-movie video');
  for (const video of films) {
    const frame = video.closest('.j-movie');
    const cover = one('.j-cover', frame);
    const alertRow = frame.closest('.j-stage')?.querySelector('.j-alerts');
    const errorPanel = one('.j-error', frame);
    const retry = one('button', errorPanel);
    const cues = frame.closest('.j-film-column')?.querySelector('.j-cues');
    let start = 0;
    let pending = null;

    function display(state) {
      video.hidden = state !== 'film';
      cover.hidden = state !== 'cover';
      errorPanel.hidden = state !== 'error';
      if (alertRow) alertRow.hidden = state !== 'cover';
    }
    function seek() {
      if (pending === null || video.readyState < 1) return;
      try {
        video.currentTime = pending;
        pending = null;
      } catch {
        // Certains lecteurs mobiles attendent les premières images.
      }
    }
    function pauseOtherFilm() {
      for (const other of films) {
        if (other !== video && !other.paused) other.pause();
      }
    }
    function fail() {
      if (video.hidden) return;
      const focus = document.activeElement === video;
      display('error');
      if (focus) retry.focus({preventScroll:true});
    }
    function launch(at, fromCover) {
      start = at;
      pauseOtherFilm();
      display('film');
      if (video.error) video.load();
      pending = at || video.currentTime ? at : null;
      seek();
      // Conserver le geste utilisateur, y compris sur iPhone.
      const playback = video.play();
      if (playback) playback.catch(err => {
        if (video.error || err.name === 'NotSupportedError') fail();
        // En cas de blocage logiciel, le bouton natif de lecture reste disponible.
      });
      if (fromCover) video.focus({preventScroll:true});
    }

    video.addEventListener('loadedmetadata', seek);
    video.addEventListener('canplay', seek);
    video.addEventListener('play', pauseOtherFilm);
    video.addEventListener('ended', () => {
      const focus = document.activeElement === video;
      display('cover');
      if (focus) cover.focus({preventScroll:true});
    });
    video.addEventListener('error', fail);
    cover.addEventListener('click', () => launch(0, true));
    retry.addEventListener('click', () => launch(start, true));
    if (cues) {
      for (const chapter of all('[data-film]', cues)) {
        chapter.addEventListener('click', () => launch(Number(chapter.dataset.film), false));
      }
      cues.hidden = false;
    }
    display('cover');
  }
  window.addEventListener('pagehide', () => films.forEach(video => video.pause()));
})();
