"""Regression tests for the festive header-only theme deck."""

from pathlib import Path
import re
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
        match = re.search(r"activeTheme\s*:\s*['\"]([a-z0-9-]+)['\"]", manifest)
        self.assertIsNotNone(match, "themes.js must define an activeTheme flag")
        self.assertIn(match.group(1), registered_ids, "activeTheme must match a registered theme id")
        self.assertIn("themes/main.css", manifest)
        self.assertIn("themes/christmas.css", manifest)
        self.assertIn("themes/new-year-2027.css", manifest)
        self.assertIn("themes/new-year-2027.js", manifest)
        self.assertIn("main", registered_ids)
        self.assertIn("christmas", registered_ids)
        self.assertIn("new-year-2027", registered_ids)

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
        js = (THEMES_DIR / "new-year-2027.js").read_text(encoding="utf-8")
        self.assertIn("new-year-2027", js)
        self.assertIn("2027", js)
        self.assertIn("Happy New Year 2027!", js)
        self.assertIn("data-header-theme", js)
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
