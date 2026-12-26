"""Regression tests for the festive header-only theme deck."""

import json
import os
from pathlib import Path
import re
import subprocess
import unittest


DIST = Path(__file__).resolve().parents[1] / "site" / "dist"
THEMES_DIR = DIST / "themes"


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def extract_style_selectors(css: str) -> list[str]:
    """Extract top-level and @media-nested style selectors (skipping @keyframes)."""
    cleaned = strip_css_comments(css)
    # Remove @keyframes blocks completely
    cleaned = re.sub(r"@keyframes\s+[^{]+\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", cleaned, flags=re.S)
    # Unwrap @media (...) { ... }
    cleaned = re.sub(r"@media[^{]+\{", "", cleaned)
    selectors: list[str] = []
    for match in re.finditer(r"([^{}]+)\{[^{}]*\}", cleaned):
        raw = match.group(1).strip()
        if not raw:
            continue
        for part in raw.split(","):
            sel = part.strip()
            if sel:
                selectors.append(sel)
    return selectors


class HeaderThemesTests(unittest.TestCase):
    def test_themes_folder_and_starter_deck_exist(self):
        self.assertTrue(THEMES_DIR.is_dir(), "site/dist/themes/ directory must exist")
        for filename in ("themes.js", "main.css", "christmas.css", "new-year-2027.css", "new-year-2027.js"):
            self.assertTrue((THEMES_DIR / filename).is_file(), f"Missing {filename} in site/dist/themes/")

    def test_themes_manifest_has_valid_active_theme_and_registers_starter_deck(self):
        manifest = (THEMES_DIR / "themes.js").read_text(encoding="utf-8")
        registered_ids = re.findall(r"id\s*:\s*['\"]([a-z0-9-]+)['\"]", manifest)
        # Re-pinned from a static activeTheme literal to the GMT+8 scheduler:
        # defaultTheme and every active schedule rule must target registered ids,
        # and activeTheme must resolve dynamically via the explicit UTC->GMT+8 scheduler.
        default_match = re.search(r"const\s+DEFAULT_THEME\s*=\s*['\"]([a-z0-9-]+)['\"]", manifest)
        self.assertIsNotNone(default_match, "themes.js must define DEFAULT_THEME")
        self.assertEqual(default_match.group(1), "main")
        self.assertIn(default_match.group(1), registered_ids, "DEFAULT_THEME must match a registered theme id")
        self.assertIn("GMT8_OFFSET_MS = 8 * 60 * 60 * 1000", manifest)
        self.assertIn("Date.UTC(", manifest)
        self.assertIn("THEME_SCHEDULE", manifest)
        self.assertIn("2026-12-26T00:00:00+08:00", manifest)
        self.assertIn("resolveActiveTheme", manifest)
        self.assertIn("nextTransitionAt", manifest)
        self.assertIn("'activeTheme'", manifest)
        schedule_block = re.search(
            r"const\s+THEME_SCHEDULE\s*=\s*\[(.*?)\];",
            strip_css_comments(manifest),
            flags=re.S,
        )
        self.assertIsNotNone(schedule_block, "themes.js must define THEME_SCHEDULE")
        scheduled_themes = re.findall(r"theme\s*:\s*['\"]([a-z0-9-]+)['\"]", schedule_block.group(1))
        self.assertEqual(
            scheduled_themes,
            ["christmas", "new-year-2027"],
            "THEME_SCHEDULE must hold the Christmas and New Year 2027 windows",
        )
        for theme_id in scheduled_themes:
            self.assertIn(theme_id, registered_ids, f"Scheduled theme {theme_id!r} must match a registered theme id")
        self.assertIn("themes/main.css", manifest)
        self.assertIn("themes/christmas.css", manifest)
        self.assertIn("themes/new-year-2027.css", manifest)
        self.assertIn("themes/new-year-2027.js", manifest)
        self.assertIn("main", registered_ids)
        self.assertIn("christmas", registered_ids)
        self.assertIn("new-year-2027", registered_ids)

    def test_theme_scheduler_resolves_gmt8_cutoff_independent_of_local_timezone(self):
        harness = """
const fs = require('fs');
const vm = require('vm');
const code = fs.readFileSync(process.argv[1], 'utf8');
const sandbox = { window: {}, Date, Number, String, Set, Array, Object, Error, Math };
sandbox.window = sandbox;
vm.runInNewContext(code, sandbox);
const deck = sandbox.AISDLC_HEADER_THEMES;
const registered = new Set(deck.themes.map((t) => t.id));
const cutoffUtc = Date.UTC(2026, 11, 25, 16, 0, 0);
const newYearEndUtc = Date.UTC(2027, 0, 4, 16, 0, 0);

const samples = {
  parsedCutoff: deck.parseGmt8ToUtcMs('2026-12-26T00:00:00+08:00'),
  parsedNewYearEnd: deck.parseGmt8ToUtcMs('2027-01-05T00:00:00+08:00'),
  beforeCutoffTheme: deck.resolveActiveTheme(cutoffUtc - 1),
  beforeCutoffNext: deck.nextTransitionAt(cutoffUtc - 1),
  atCutoffTheme: deck.resolveActiveTheme(cutoffUtc),
  atCutoffNext: deck.nextTransitionAt(cutoffUtc),
  afterEndTheme: deck.resolveActiveTheme(newYearEndUtc),
  afterEndNext: deck.nextTransitionAt(newYearEndUtc),
};

const origNow = Date.now;
try {
  Date.now = () => cutoffUtc - 5000;
  samples.getterBefore = deck.activeTheme;
  Date.now = () => cutoffUtc;
  samples.getterAt = deck.activeTheme;
  Date.now = () => newYearEndUtc;
  samples.getterAfterEnd = deck.activeTheme;
} finally {
  Date.now = origNow;
}

samples.allRegistered = [
  samples.beforeCutoffTheme,
  samples.atCutoffTheme,
  samples.afterEndTheme,
  samples.getterBefore,
  samples.getterAt,
  samples.getterAfterEnd,
].every((id) => registered.has(id));
samples.expectedCutoff = cutoffUtc;
samples.expectedNewYearEnd = newYearEndUtc;
console.log(JSON.stringify(samples));
"""
        themes_js_path = str(THEMES_DIR / "themes.js")
        for tz in ("UTC", "America/New_York", "Pacific/Honolulu", "Asia/Singapore"):
            with self.subTest(tz=tz):
                env = os.environ.copy()
                env["TZ"] = tz
                result = subprocess.run(
                    ["node", "-e", harness, themes_js_path],
                    capture_output=True,
                    text=True,
                    check=True,
                    env=env,
                )
                data = json.loads(result.stdout)
                self.assertEqual(data["parsedCutoff"], data["expectedCutoff"])
                self.assertEqual(data["parsedNewYearEnd"], data["expectedNewYearEnd"])
                self.assertEqual(data["beforeCutoffTheme"], "christmas")
                self.assertEqual(data["beforeCutoffNext"], data["expectedCutoff"])
                self.assertEqual(data["atCutoffTheme"], "new-year-2027")
                self.assertEqual(data["atCutoffNext"], data["expectedNewYearEnd"])
                self.assertEqual(data["afterEndTheme"], "main")
                self.assertIsNone(data["afterEndNext"])
                self.assertEqual(data["getterBefore"], "christmas")
                self.assertEqual(data["getterAt"], "new-year-2027")
                self.assertEqual(data["getterAfterEnd"], "main")
                self.assertTrue(data["allRegistered"])

    def test_every_theme_stylesheet_is_strictly_scoped_to_site_header_or_landing(self):
        stylesheets = sorted(THEMES_DIR.glob("*.css"))
        self.assertGreaterEqual(len(stylesheets), 2)
        for path in stylesheets:
            theme_id = path.stem
            allowed_prefixes = (
                f'.site-header[data-header-theme="{theme_id}"]',
                f'.landing[data-festive-theme="{theme_id}"]',
            )
            css = path.read_text(encoding="utf-8")
            selectors = extract_style_selectors(css)
            self.assertGreater(len(selectors), 0, f"{path.name} must define header/landing theme rules")
            for selector in selectors:
                with self.subTest(file=path.name, selector=selector):
                    self.assertTrue(
                        any(selector.startswith(prefix) for prefix in allowed_prefixes),
                        f"{path.name} selector {selector!r} must be scoped under one of {allowed_prefixes!r}",
                    )
            self.assertNotIn(":root", strip_css_comments(css), f"{path.name} must not override :root tokens")

    def test_christmas_theme_respects_reduced_motion(self):
        css = (THEMES_DIR / "christmas.css").read_text(encoding="utf-8")
        self.assertIn("prefers-reduced-motion: reduce", css)

    def test_christmas_theme_uses_blueprint_frosted_glass_and_styles_landing(self):
        css = (THEMES_DIR / "christmas.css").read_text(encoding="utf-8")
        self.assertIn("backdrop-filter: blur(", css)
        self.assertIn("prefers-reduced-transparency: reduce", css)
        self.assertIn(".shortcuts", css)
        self.assertIn('.landing[data-festive-theme="christmas"]', css)
        manifest = (THEMES_DIR / "themes.js").read_text(encoding="utf-8")
        self.assertIn("blueprint", re.findall(r"id\s*:\s*['\"]([a-z0-9-]+)['\"]", manifest))

    def test_new_year_2027_theme_is_isolated_and_handles_countdown_and_2027_message(self):
        css = (THEMES_DIR / "new-year-2027.css").read_text(encoding="utf-8")
        self.assertIn("prefers-reduced-motion: reduce", css)
        self.assertIn("prefers-reduced-transparency: reduce", css)
        self.assertIn('.landing[data-festive-theme="new-year-2027"]', css)
        self.assertIn(".ny-hero-stage", css)
        js = (THEMES_DIR / "new-year-2027.js").read_text(encoding="utf-8")
        self.assertIn("new-year-2027", js)
        self.assertIn("2027", js)
        self.assertIn("Happy New Year 2027!", js)
        self.assertIn("data-header-theme", js)
        self.assertIn("ny-hero-stage", js)
        # Ensure main and christmas theme entries do not attach any theme script
        manifest = (THEMES_DIR / "themes.js").read_text(encoding="utf-8")
        for static_id in ("main", "christmas"):
            block_match = re.search(
                rf"\{{[^{{}}]*id\s*:\s*['\"]{static_id}['\"][^{{}}]*\}}",
                manifest,
                flags=re.S,
            )
            self.assertIsNotNone(block_match, f"Missing {static_id} block in themes.js")
            self.assertNotIn("script:", block_match.group(0), f"{static_id} must not load a theme script")

    def test_site_js_loads_theme_deck_without_on_page_selector(self):
        site_js = (DIST / "site.js").read_text(encoding="utf-8")
        self.assertIn("themes/themes.js", site_js)
        self.assertIn("data-header-theme", site_js)
        self.assertIn("data-festive-theme", site_js)
        self.assertIn("header-theme-stylesheet", site_js)
        self.assertIn("deck.activeTheme", site_js)
        self.assertIn("deck.resolveActiveTheme", site_js)
        self.assertIn("deck.nextTransitionAt", site_js)
        self.assertIn("visibilitychange", site_js)
        self.assertIn("window.addEventListener('focus'", site_js)
        self.assertIn("window.setTimeout", site_js)
        self.assertNotIn("header-theme-select", site_js)
        self.assertNotIn("header-theme-switcher", site_js)


    def test_new_year_2027_theme_replaces_countdown_with_greeting_from_2027_onwards(self):
        js = (THEMES_DIR / "new-year-2027.js").read_text(encoding="utf-8")
        # From 2027-01-01 the countdown must be replaced by a happy-new-year
        # message, and the message must follow the current year so the theme
        # keeps celebrating correctly in later years.
        self.assertIn("Happy New Year ", js)
        self.assertIn("happyNewYearMessage", js)
        self.assertIn("now >= targetTime", js)
        self.assertIn("new Date(currentTime()).getFullYear()", js)
        # The firework burst is driven by the same celebration path.
        self.assertIn("data-ny-burst", js)
        self.assertIn("celebrate", js)
        # A simulated date keeps the celebration state verifiable without
        # changing the system clock.
        self.assertIn("nyDate", js)
        self.assertIn("simulatedNow", js)

if __name__ == "__main__":
    unittest.main()
