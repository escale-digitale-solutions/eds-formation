(() => {
  const lab = document.querySelector('[data-exercise]');
  if (!lab) return;

  const choices = [...lab.querySelectorAll('[data-choice]')];
  const next = lab.querySelector('.lab-action');
  const panels = [...lab.querySelectorAll('[data-pane]')];
  const labels = [...lab.querySelectorAll('[data-next]')];
  let step = 0;
  function show(index) {
    step = index;
    lab.dataset.state = index;
    panels.forEach((element, i) => { element.hidden = i !== index; });
    labels.forEach((element, i) => { element.hidden = i !== index; });
    choices.forEach((element, i) => element.setAttribute('aria-pressed', String(i === index)));
  }
  if (next) {
    next.addEventListener('click', () => show((step + 1) % panels.length));
    return;
  }
  if (!choices.length) return;

  const poster = lab.querySelector('.lab-poster');
  const replay = lab.querySelector('.lab-replay');
  const record = lab.querySelector('.lab-record');
  const audio = record.querySelector('button');
  const caption = audio.querySelector('span');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let stopAudio = () => {};
  let endTimer;

  function runClip() {
    clearTimeout(endTimer);
    poster.classList.remove('lab-rolling');
    replay.hidden = true;
    if (reduced.matches) return;
    void poster.offsetWidth;
    poster.classList.add('lab-rolling');
    endTimer = setTimeout(() => {
      replay.hidden = false;
      poster.classList.remove('lab-rolling');
    }, 3750);
  }
  replay.addEventListener('click', () => {
    choices[1].focus({preventScroll:true});
    runClip();
  });
  choices.forEach((button, index) => {
    button.addEventListener('click', () => {
      stopAudio();
      clearTimeout(endTimer);
      poster.classList.remove('lab-rolling');
      replay.hidden = true;
      show(index);
      record.hidden = index !== 2;
      if (index === 1) runClip();
    });
  });
  if (reduced.addEventListener) reduced.addEventListener('change', () => {
    if (step === 1) runClip();
  });

  // Short, original signature for the fictitious event. Playback only by explicit click.
  const AudioContext = window.AudioContext || window.webkitAudioContext;
  if (!AudioContext) {
    audio.hidden = true;
    return;
  }
  audio.addEventListener('click', async () => {
    if (record.classList.contains('is-playing')) {
      stopAudio();
      return;
    }
    let ctx, finished = false, finishTimer;
    const finish = () => {
      if (finished) return;
      finished = true;
      clearTimeout(finishTimer);
      if (ctx && ctx.state !== 'closed') ctx.close().catch(() => {});
      record.classList.remove('is-playing');
      caption.textContent = 'Écouter le jingle';
    };
    stopAudio = finish;
    record.classList.add('is-playing');
    caption.textContent = 'Arrêter le jingle';
    try {
      ctx = new AudioContext();
      await ctx.resume();
      if (finished) return;
      const start = ctx.currentTime + 0.025;
      const melody = [523.25, 659.25, 783.99, 987.77, 880, 659.25, 587.33, 783.99];
      function tone(hz, offset, volume, duration) {
        const osc = ctx.createOscillator(), gain = ctx.createGain();
        const t = start + offset;
        osc.frequency.value = hz;
        gain.gain.setValueAtTime(0.0001, t);
        gain.gain.exponentialRampToValueAtTime(volume, t + 0.014);
        gain.gain.exponentialRampToValueAtTime(0.0001, t + duration);
        osc.connect(gain); gain.connect(ctx.destination);
        osc.start(t); osc.stop(t + duration);
      }
      melody.forEach((note,i) => {
        tone(note, i * .29, .115, 1.15);
        tone(note * 2, i * .29, .024, .4);
      });
      [130.81,164.81,146.83,195.998].forEach((note,i) => tone(note, i * .58, .08, 1.7));
      finishTimer = setTimeout(finish, 3490);
    } catch (error) {
      finish();
      caption.textContent = 'Son indisponible · Réessayer';
    }
  });
  window.addEventListener('pagehide', () => stopAudio());
  document.addEventListener('visibilitychange', () => { if (document.hidden) stopAudio(); });
})();
