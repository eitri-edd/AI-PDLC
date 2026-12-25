/**
 * Festive Theme Deck (Header + Landing Page)
 *
 * Each theme is a separate CSS reference stored in this `themes/` folder and
 * scoped strictly to `.site-header` (`data-header-theme`) and `.landing`
 * (`data-festive-theme`) so article reading and diagram pages stay unchanged.
 *
 * ADMIN SWITCH (GMT+8 SCHEDULE):
 * The active theme is resolved automatically from UTC against GMT+8
 * (Asia/Singapore, UTC+08:00 — never the viewer's local timezone) using the
 * `THEME_SCHEDULE` rule table below, falling back to `DEFAULT_THEME` ('main')
 * when no scheduled window matches:
 *   - 'christmas' runs while now < 2026-12-26T00:00:00+08:00 (2026-12-25T16:00:00Z)
 *   - 'main' takes over from 2026-12-26T00:00:00+08:00 onwards
 *
 * To schedule a future festive window (for example: 'new-year-2027'), add an
 * entry to `THEME_SCHEDULE` with a registered `theme` id and optional GMT+8
 * `from` (inclusive) / `until` (exclusive) timestamps. Open pages flip
 * automatically when a scheduled boundary is crossed.
 *
 * To add a new festive theme (for example: chinese-new-year, hari-raya,
 * national-day, deepavali):
 *   1. Create `themes/<id>.css` with all rules scoped under
 *      `.site-header[data-header-theme="<id>"]` and/or
 *      `.landing[data-festive-theme="<id>"]`.
 *   2. Register its entry in `THEMES` below pointing to `themes/<id>.css`.
 *   3. Add a scheduled window in `THEME_SCHEDULE` (or update `DEFAULT_THEME`).
 */
(function registerHeaderThemeDeck(global) {
  const GMT8_OFFSET_MS = 8 * 60 * 60 * 1000;
  const DEFAULT_THEME = 'main';

  const THEMES = [
    { id: 'blueprint', label: 'Software Factory Blueprint', stylesheet: 'themes/blueprint.css', greeting: '' },
    {
      id: 'main',
      label: 'Main',
      stylesheet: 'themes/main.css',
      greeting: '',
      description: 'Default white-glass cobalt-to-cyan engineering header.',
    },
    {
      id: 'christmas',
      label: 'White Christmas',
      stylesheet: 'themes/christmas.css',
      greeting: "Season's Greetings",
      description: 'Snowy frosted-glass Christmas theme across both the header and landing page, with falling snow, frosted pine silhouettes, crimson-and-evergreen accents and Blueprint translucency.',
    },
    {
      id: 'new-year-2027',
      label: 'New Year 2027 Countdown',
      stylesheet: 'themes/new-year-2027.css',
      script: 'themes/new-year-2027.js',
      greeting: 'Countdown to 2027',
      description: 'Pearl-white header with a midnight firework centrepiece and a quiet built-in countdown readout to 2027 that switches to Happy New Year 2027! once 2027 arrives.',
    },
    /*
     * Future festive deck examples (uncomment after adding themes/<id>.css):
     *
     * {
     *   id: 'chinese-new-year',
     *   label: 'Chinese New Year',
     *   stylesheet: 'themes/chinese-new-year.css',
     *   greeting: 'Gong Xi Fa Cai',
     *   description: 'Crisp white-and-crimson header with warm gold lantern accents.',
     * },
     * {
     *   id: 'hari-raya',
     *   label: 'Hari Raya',
     *   stylesheet: 'themes/hari-raya.css',
     *   greeting: 'Selamat Hari Raya',
     *   description: 'White glass header with emerald and antique gold songket accents.',
     * },
     * {
     *   id: 'national-day',
     *   label: 'Singapore National Day',
     *   stylesheet: 'themes/national-day.css',
     *   greeting: 'Happy National Day',
     *   description: 'Crisp white header with Singapore red accents and subtle starbursts.',
     * },
     * {
     *   id: 'deepavali',
     *   label: 'Deepavali',
     *   stylesheet: 'themes/deepavali.css',
     *   greeting: 'Happy Deepavali',
     *   description: 'White glass header with royal indigo and marigold gold diya glow.',
     * },
     */
  ];

  /**
   * Date-based festive theme schedule in GMT+8 (Asia/Singapore, UTC+08:00).
   * Each rule targets a registered `theme` id with optional GMT+8 bounds:
   *   - `from`:  inclusive start (`YYYY-MM-DDTHH:MM[:SS]+08:00`)
   *   - `until`: exclusive end   (`YYYY-MM-DDTHH:MM[:SS]+08:00`)
   * Rules are checked in order; the first matching rule wins, otherwise
   * `DEFAULT_THEME` ('main') applies.
   */
  const THEME_SCHEDULE = [
    {
      theme: 'christmas',
      until: '2026-12-26T00:00:00+08:00',
    },
    /*
     * Example future window (uncomment and adjust dates when ready):
     * {
     *   theme: 'new-year-2027',
     *   from: '2026-12-30T00:00:00+08:00',
     *   until: '2027-01-04T00:00:00+08:00',
     * },
     */
  ];

  const REGISTERED_IDS = new Set(THEMES.map((theme) => theme.id));

  /**
   * Convert a GMT+8 (UTC+08:00) wall-clock timestamp to UTC epoch milliseconds
   * using explicit UTC math so the viewer's local timezone is never consulted.
   */
  function parseGmt8ToUtcMs(timestamp) {
    if (timestamp == null) return null;
    const match = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?\+08:00$/.exec(
      String(timestamp).trim()
    );
    if (!match) {
      throw new Error('Expected GMT+8 timestamp (YYYY-MM-DDTHH:MM[:SS]+08:00), got: ' + timestamp);
    }
    return (
      Date.UTC(
        Number(match[1]),
        Number(match[2]) - 1,
        Number(match[3]),
        Number(match[4]),
        Number(match[5]),
        match[6] ? Number(match[6]) : 0
      ) - GMT8_OFFSET_MS
    );
  }

  const COMPILED_SCHEDULE = THEME_SCHEDULE.map((rule) => ({
    theme: rule.theme,
    from: rule.from || null,
    until: rule.until || null,
    fromMs: parseGmt8ToUtcMs(rule.from),
    untilMs: parseGmt8ToUtcMs(rule.until),
  }));

  function toEpochMs(now) {
    if (typeof now === 'number' && Number.isFinite(now)) return now;
    if (now && typeof now.getTime === 'function' && Number.isFinite(now.getTime())) {
      return now.getTime();
    }
    return Date.now();
  }

  function resolveActiveTheme(now) {
    const nowMs = toEpochMs(now);
    for (let i = 0; i < COMPILED_SCHEDULE.length; i += 1) {
      const rule = COMPILED_SCHEDULE[i];
      const afterStart = rule.fromMs === null || nowMs >= rule.fromMs;
      const beforeEnd = rule.untilMs === null || nowMs < rule.untilMs;
      if (afterStart && beforeEnd && REGISTERED_IDS.has(rule.theme)) {
        return rule.theme;
      }
    }
    return REGISTERED_IDS.has(DEFAULT_THEME) ? DEFAULT_THEME : THEMES[0].id;
  }

  function nextTransitionAt(now) {
    const nowMs = toEpochMs(now);
    let nextMs = null;
    for (let i = 0; i < COMPILED_SCHEDULE.length; i += 1) {
      const rule = COMPILED_SCHEDULE[i];
      if (rule.fromMs !== null && rule.fromMs > nowMs && (nextMs === null || rule.fromMs < nextMs)) {
        nextMs = rule.fromMs;
      }
      if (rule.untilMs !== null && rule.untilMs > nowMs && (nextMs === null || rule.untilMs < nextMs)) {
        nextMs = rule.untilMs;
      }
    }
    return nextMs;
  }

  const deck = {
    defaultTheme: DEFAULT_THEME,
    timezone: 'Asia/Singapore',
    timezoneOffsetMs: GMT8_OFFSET_MS,
    schedule: THEME_SCHEDULE,
    parseGmt8ToUtcMs,
    resolveActiveTheme,
    nextTransitionAt,
    themes: THEMES,
  };

  Object.defineProperty(deck, 'activeTheme', {
    enumerable: true,
    configurable: false,
    get: () => resolveActiveTheme(),
  });

  global.AISDLC_HEADER_THEMES = deck;
})(window);
