/**
 * Header Theme Script: New Year 2027 Countdown
 *
 * Loaded and executed ONLY when the active header theme is `new-year-2027`.
 * Never runs for `main`, `christmas`, or any other theme.
 *
 * Behaviour:
 *   - While local time is before 2027-01-01 00:00:00, renders a live
 *     countdown to 2027 in `.header-festive-tag`.
 *   - Once local time reaches 2027 (year >= 2027), switches to the
 *     celebratory "Happy New Year 2027!" message and stops the timer.
 *   - Optional admin preview query parameter: `?theme=new-year-2027&nyPreview=2027`
 *     previews the celebratory 2027 state without changing the system clock.
 */
(function registerNewYear2027ThemeScript(global) {
  const THEME_ID = 'new-year-2027';
  const TARGET_YEAR = 2027;
  const HAPPY_NEW_YEAR_MESSAGE = 'Happy New Year 2027!';

  global.AISDLC_HEADER_THEME_SCRIPTS = global.AISDLC_HEADER_THEME_SCRIPTS || {};

  function pad2(value) {
    return String(Math.max(0, value)).padStart(2, '0');
  }

  function formatCountdown(remainingMs) {
    const totalSeconds = Math.max(0, Math.floor(remainingMs / 1000));
    const days = Math.floor(totalSeconds / 86400);
    const hours = Math.floor((totalSeconds % 86400) / 3600);
    const minutes = Math.floor((totalSeconds % 3600) / 60);
    const seconds = totalSeconds % 60;

    if (days > 0) {
      return `${TARGET_YEAR} in ${days}d ${pad2(hours)}h ${pad2(minutes)}m ${pad2(seconds)}s`;
    }
    return `${TARGET_YEAR} in ${pad2(hours)}h ${pad2(minutes)}m ${pad2(seconds)}s`;
  }

  global.AISDLC_HEADER_THEME_SCRIPTS[THEME_ID] = function mountNewYear2027(ctx) {
    const header = ctx && ctx.header;
    const festiveTag = ctx && ctx.festiveTag;
    if (!header || !festiveTag) return () => {};
    if (header.getAttribute('data-header-theme') !== THEME_ID) return () => {};

    const targetDate = new Date(TARGET_YEAR, 0, 1, 0, 0, 0, 0);
    const params = new URLSearchParams(global.location ? global.location.search : '');
    const previewMode = params.get('nyPreview');
    let timerId = 0;

    // Make the countdown/greeting discoverable to assistive tech without spamming announcements
    const prevAriaHidden = festiveTag.getAttribute('aria-hidden');
    festiveTag.removeAttribute('aria-hidden');

    function stopTimer() {
      if (timerId) {
        global.clearInterval(timerId);
        timerId = 0;
      }
    }

    function update() {
      if (header.getAttribute('data-header-theme') !== THEME_ID) {
        stopTimer();
        return;
      }

      const now = new Date();
      const isAlready2027 =
        previewMode === '2027' ||
        now.getFullYear() >= TARGET_YEAR ||
        now.getTime() >= targetDate.getTime();

      if (isAlready2027) {
        festiveTag.textContent = HAPPY_NEW_YEAR_MESSAGE;
        festiveTag.setAttribute('data-ny-state', 'celebrating');
        festiveTag.setAttribute('aria-label', HAPPY_NEW_YEAR_MESSAGE);
        stopTimer();
        return;
      }

      const remainingMs = targetDate.getTime() - now.getTime();
      const text = formatCountdown(remainingMs);
      festiveTag.textContent = text;
      festiveTag.setAttribute('data-ny-state', 'countdown');
      festiveTag.setAttribute('aria-label', `New Year countdown: ${text}`);
    }

    update();
    if (festiveTag.getAttribute('data-ny-state') === 'countdown') {
      timerId = global.setInterval(update, 1000);
    }

    const onPageHide = () => stopTimer();
    if (global.addEventListener) {
      global.addEventListener('pagehide', onPageHide, { once: true });
    }

    return function cleanupNewYear2027() {
      stopTimer();
      if (global.removeEventListener) {
        global.removeEventListener('pagehide', onPageHide);
      }
      festiveTag.removeAttribute('data-ny-state');
      festiveTag.removeAttribute('aria-label');
      if (prevAriaHidden !== null) {
        festiveTag.setAttribute('aria-hidden', prevAriaHidden);
      }
    };
  };
})(window);
