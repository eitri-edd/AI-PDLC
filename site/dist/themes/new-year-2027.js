/**
 * Header Theme Script: New Year 2027 Countdown
 *
 * Loaded and executed ONLY when the active header theme is `new-year-2027`.
 * Never runs for `main`, `christmas`, or any other theme.
 *
 * Behaviour:
 *   - While the clock is before 2027-01-01 00:00:00, renders a segmented
 *     countdown (DD : HH : MM : SS) inside `.header-festive-tag`, plus a
 *     "night sky" centrepiece with fireworks in `.header-theme-accent`.
 *   - In the final ten seconds the module switches to its gold "final" phase.
 *   - From 2027-01-01 onwards the countdown is replaced by the
 *     "Happy New Year <year>!" message and a one-shot firework burst. The
 *     message tracks the current year, so the theme keeps celebrating
 *     correctly in 2028, 2029 and beyond.
 *   - Optional admin preview query parameters:
 *       `?theme=new-year-2027&nyPreview=2027`  previews the celebratory state
 *       `?theme=new-year-2027&nyPreview=final` previews the last 10 seconds
 *       `?theme=new-year-2027&nyDate=2028-06-15` simulates a given date
 *     without changing the system clock.
 *
 * All markup built here is torn down again by the returned cleanup function,
 * because `site.js` resets the festive tag's textContent on every theme apply.
 */
(function registerNewYear2027ThemeScript(global) {
  const THEME_ID = 'new-year-2027';
  const TARGET_YEAR = 2027;
  const HAPPY_NEW_YEAR_MESSAGE = 'Happy New Year 2027!';
  const FINAL_PHASE_MS = 10000;
  const BURST_HOLD_MS = 2600;
  const UNITS = [
    { key: 'days', short: 'D', long: 'days', cells: 3, trimLeadingZeros: true },
    { key: 'hours', short: 'H', long: 'hours', cells: 2, trimLeadingZeros: false },
    { key: 'minutes', short: 'M', long: 'minutes', cells: 2, trimLeadingZeros: false },
    { key: 'seconds', short: 'S', long: 'seconds', cells: 2, trimLeadingZeros: false },
  ];

  global.AISDLC_HEADER_THEME_SCRIPTS = global.AISDLC_HEADER_THEME_SCRIPTS || {};

  function pad(value, size) {
    return String(Math.max(0, value)).padStart(size, '0');
  }

  function splitRemaining(remainingMs) {
    const totalSeconds = Math.max(0, Math.floor(remainingMs / 1000));
    return {
      days: Math.floor(totalSeconds / 86400),
      hours: Math.floor((totalSeconds % 86400) / 3600),
      minutes: Math.floor((totalSeconds % 3600) / 60),
      seconds: totalSeconds % 60,
    };
  }

  function describeCountdown(parts) {
    return (
      'New Year countdown: ' +
      UNITS.map(function (unit) {
        return parts[unit.key] + ' ' + unit.long;
      }).join(' ')
    );
  }

  function happyNewYearMessage(year) {
    if (year === TARGET_YEAR) return HAPPY_NEW_YEAR_MESSAGE;
    return 'Happy New Year ' + year + '!';
  }

  function createSpan(doc, className, text) {
    const node = doc.createElement('span');
    node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function buildClock(doc) {
    const moduleEl = createSpan(doc, 'ny-module');
    moduleEl.setAttribute('aria-hidden', 'true');

    const row = createSpan(doc, 'ny-row');
    row.appendChild(createSpan(doc, 'ny-label', 'TO ' + TARGET_YEAR));

    const clock = createSpan(doc, 'ny-clock');
    const cells = {};

    UNITS.forEach(function (unit, index) {
      if (index > 0) clock.appendChild(createSpan(doc, 'ny-sep'));

      const group = createSpan(doc, 'ny-group');
      group.setAttribute('data-ny-unit', unit.key);

      const digits = [];
      for (let i = 0; i < unit.cells; i += 1) {
        const cell = createSpan(doc, 'ny-cell');
        const digit = createSpan(doc, 'ny-digit', '0');
        cell.appendChild(digit);
        group.appendChild(cell);
        digits.push(digit);
      }

      group.appendChild(createSpan(doc, 'ny-unit', unit.short));
      clock.appendChild(group);
      cells[unit.key] = digits;
    });

    row.appendChild(clock);
    moduleEl.appendChild(row);

    const progress = createSpan(doc, 'ny-progress');
    const fill = createSpan(doc, 'ny-progress-fill');
    progress.appendChild(fill);
    moduleEl.appendChild(progress);

    return { moduleEl: moduleEl, clock: clock, cells: cells, fill: fill };
  }

  function buildSky(doc, accentEl) {
    const sky = doc.createElement('div');
    sky.className = 'ny-sky';
    sky.setAttribute('aria-hidden', 'true');
    ['gold', 'sky', 'white'].forEach(function (tone) {
      sky.appendChild(createSpan(doc, 'ny-burst ny-burst-' + tone));
    });
    sky.appendChild(createSpan(doc, 'ny-numeral', String(TARGET_YEAR)));
    accentEl.appendChild(sky);
    return sky;
  }

  global.AISDLC_HEADER_THEME_SCRIPTS[THEME_ID] = function mountNewYear2027(ctx) {
    const header = ctx && ctx.header;
    const festiveTag = ctx && ctx.festiveTag;
    if (!header || !festiveTag) return () => {};
    if (header.getAttribute('data-header-theme') !== THEME_ID) return () => {};

    const doc = festiveTag.ownerDocument;
    const params = new URLSearchParams(global.location ? global.location.search : '');
    const previewMode = params.get('nyPreview');
    const syntheticFinal = previewMode === 'final';

    // Optional simulated date so admins (and tests) can preview any moment
    let simulatedNow = null;
    const previewDate = params.get('nyDate');
    if (previewDate) {
      const parsed = new Date(previewDate);
      if (!isNaN(parsed.getTime())) simulatedNow = parsed.getTime();
    }

    function currentTime() {
      return simulatedNow === null ? Date.now() : simulatedNow;
    }

    const realTarget = new Date(TARGET_YEAR, 0, 1, 0, 0, 0, 0).getTime();
    const yearStart = new Date(TARGET_YEAR - 1, 0, 1, 0, 0, 0, 0).getTime();
    const targetTime = syntheticFinal ? currentTime() + FINAL_PHASE_MS : realTarget;
    const yearSpan = realTarget - yearStart;

    let timerId = 0;
    let burstTimerId = 0;
    let clock = null;
    let sky = null;

    // Make the countdown/greeting discoverable to assistive tech without spamming announcements
    const prevAriaHidden = festiveTag.getAttribute('aria-hidden');
    festiveTag.removeAttribute('aria-hidden');

    const accentEl = header.querySelector('.header-theme-accent');
    if (accentEl && !accentEl.querySelector('.ny-sky')) {
      sky = buildSky(doc, accentEl);
    }

    function stopTimer() {
      if (timerId) {
        global.clearTimeout(timerId);
        timerId = 0;
      }
    }

    function stopBurst() {
      if (burstTimerId) {
        global.clearTimeout(burstTimerId);
        burstTimerId = 0;
      }
    }

    function ensureClock() {
      if (clock) return clock;
      festiveTag.textContent = '';
      clock = buildClock(doc);
      festiveTag.appendChild(clock.moduleEl);
      return clock;
    }

    function setDigit(node, value) {
      if (node.textContent === value) return;
      node.textContent = value;
      node.classList.remove('ny-roll');
      void node.offsetWidth;
      node.classList.add('ny-roll');
    }

    function setGroup(digits, value, trimLeadingZeros) {
      const text = pad(value, digits.length);
      for (let i = 0; i < digits.length; i += 1) {
        setDigit(digits[i], text.charAt(i));
        const cell = digits[i].parentNode;
        const isLeadingZero =
          trimLeadingZeros && i < digits.length - 1 && text.slice(0, i + 1).replace(/0/g, '') === '';
        if (isLeadingZero) {
          cell.setAttribute('data-ny-empty', 'true');
        } else {
          cell.removeAttribute('data-ny-empty');
        }
      }
    }

    function celebrate() {
      stopTimer();
      const celebrationYear = Math.max(TARGET_YEAR, new Date(currentTime()).getFullYear());
      const message = happyNewYearMessage(celebrationYear);

      // Keep the centrepiece numeral in step with the greeting year.
      const numeral = sky && sky.querySelector('.ny-numeral');
      if (numeral) numeral.textContent = String(celebrationYear);

      festiveTag.textContent = message;
      festiveTag.setAttribute('data-ny-state', 'celebrating');
      festiveTag.removeAttribute('data-ny-phase');
      festiveTag.setAttribute('aria-label', message);
      clock = null;

      header.setAttribute('data-ny-burst', 'true');
      stopBurst();
      if (global.setTimeout) {
        burstTimerId = global.setTimeout(function () {
          burstTimerId = 0;
          header.removeAttribute('data-ny-burst');
        }, BURST_HOLD_MS);
      }
    }

    function update() {
      if (header.getAttribute('data-header-theme') !== THEME_ID) {
        stopTimer();
        return;
      }

      const now = currentTime();
      const already2027 =
        previewMode === '2027' ||
        now >= targetTime ||
        (!syntheticFinal && new Date(now).getFullYear() >= TARGET_YEAR);

      if (already2027) {
        celebrate();
        return;
      }

      const remainingMs = targetTime - now;
      const parts = splitRemaining(remainingMs);
      const activeClock = ensureClock();

      UNITS.forEach(function (unit) {
        setGroup(activeClock.cells[unit.key], parts[unit.key], unit.trimLeadingZeros);
      });

      activeClock.clock.setAttribute('data-ny-blink', Math.floor(now / 1000) % 2 === 0 ? 'on' : 'off');

      const ratio = syntheticFinal
        ? 1
        : Math.min(1, Math.max(0, (now - yearStart) / yearSpan));
      activeClock.fill.style.width = (ratio * 100).toFixed(2) + '%';

      festiveTag.setAttribute('data-ny-state', 'countdown');
      festiveTag.setAttribute('data-ny-phase', remainingMs <= FINAL_PHASE_MS ? 'final' : 'normal');
      festiveTag.setAttribute('aria-label', describeCountdown(parts));
    }

    function schedule() {
      const delay = 1000 - (Date.now() % 1000) + 15;
      timerId = global.setTimeout(function tick() {
        update();
        if (timerId) schedule();
      }, delay);
    }

    update();
    if (festiveTag.getAttribute('data-ny-state') === 'countdown') {
      schedule();
    }

    const onPageHide = function () {
      stopTimer();
    };
    if (global.addEventListener) {
      global.addEventListener('pagehide', onPageHide, { once: true });
    }

    return function cleanupNewYear2027() {
      stopTimer();
      stopBurst();
      if (global.removeEventListener) {
        global.removeEventListener('pagehide', onPageHide);
      }
      if (sky && sky.parentNode) {
        sky.parentNode.removeChild(sky);
      }
      festiveTag.removeAttribute('data-ny-state');
      festiveTag.removeAttribute('data-ny-phase');
      festiveTag.removeAttribute('aria-label');
      header.removeAttribute('data-ny-burst');
      if (prevAriaHidden !== null) {
        festiveTag.setAttribute('aria-hidden', prevAriaHidden);
      }
    };
  };
})(window);
