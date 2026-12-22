/**
 * Festive Theme Deck (Header + Landing Page)
 *
 * Each theme is a separate CSS reference stored in this `themes/` folder and
 * scoped strictly to `.site-header` (`data-header-theme`) and `.landing`
 * (`data-festive-theme`) so article reading and diagram pages stay unchanged.
 *
 * ADMIN SWITCH:
 * Change `activeTheme` below to switch the site-wide festive theme across all
 * pages (e.g. 'blueprint' -> 'christmas', and back to 'blueprint' after).
 *
 * To add a new festive theme (for example: chinese-new-year, hari-raya,
 * national-day, deepavali):
 *   1. Create `themes/<id>.css` with all rules scoped under
 *      `.site-header[data-header-theme="<id>"]` and/or
 *      `.landing[data-festive-theme="<id>"]`.
 *   2. Register its entry in `themes` below pointing to `themes/<id>.css`.
 *   3. Set `activeTheme` to `<id>` when ready to activate it.
 */
(function registerHeaderThemeDeck(global) {
  global.AISDLC_HEADER_THEMES = {
    activeTheme: 'christmas',
    themes: [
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
    ],
  };
})(window);
