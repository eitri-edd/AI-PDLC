"""Regression tests for the Tech Radar per-table 3-band visual wave map popup."""

from pathlib import Path
import re
import unittest


DIST = Path(__file__).resolve().parents[1] / "site" / "dist"


class TechRadarVisualMapTests(unittest.TestCase):
    def test_assets_exist_and_are_linked_from_tech_radar(self):
        self.assertTrue((DIST / "tech-radar-map.css").is_file())
        self.assertTrue((DIST / "tech-radar-map.js").is_file())
        html = (DIST / "tech-radar.html").read_text(encoding="utf-8")
        self.assertIn('href="tech-radar-map.css"', html)
        self.assertIn('src="tech-radar-map.js"', html)

    def test_js_implements_three_bands_zoom_pan_close_and_per_table_triggers(self):
        js = (DIST / "tech-radar-map.js").read_text(encoding="utf-8")
        for token in (
            "Hold / Do not use",
            "Emerging",
            "Available",
            "data-rm-action=\"zoom-in\"",
            "data-rm-action=\"zoom-out\"",
            "data-rm-action=\"reset\"",
            "data-rm-action=\"close\"",
            "radar-map-open-btn",
            "radar-wave-svg",
            "pointerdown",
            "wheel",
            "Escape",
        ):
            self.assertIn(token, js)

    def test_tech_radar_has_sixteen_product_tables(self):
        html = (DIST / "tech-radar.html").read_text(encoding="utf-8")
        sections = re.findall(r'<section id="([^"]+)">(.*?)</section>', html, re.S)
        table_count = sum(
            len(re.findall(r'<div class="table-scroll"', body))
            for sid, body in sections
            if sid not in ("how-to-read", "sources")
        )
        self.assertEqual(table_count, 16)

    def test_js_implements_multipointer_pinch_zoom_and_safari_guards(self):
        js = (DIST / "tech-radar-map.js").read_text(encoding="utf-8")
        for token in (
            "activePointers",
            "new Map()",
            "pointermove",
            "pointerup",
            "pointercancel",
            "Math.hypot",
            "gesturestart",
            "scale(",
            "MIN_SCALE",
            "MAX_SCALE",
        ):
            self.assertIn(token, js)

        apply_match = re.search(r"function applyTransform\(\)\s*\{([\s\S]*?)\n  \}", js)
        self.assertIsNotNone(apply_match)
        apply_body = apply_match.group(1)
        self.assertNotIn("baseWidth * scale", apply_body)
        self.assertNotIn("activeSvg.style.width", apply_body)
        self.assertIn("scale(", apply_body)

        reset_match = re.search(r"function resetView\(\)\s*\{([\s\S]*?)\n  \}", js)
        self.assertIsNotNone(reset_match)
        floor_match = re.search(r"Math\.max\(\s*(0\.\d+)\s*,\s*ratio\s*\)", reset_match.group(1))
        self.assertIsNotNone(floor_match)
        self.assertLess(float(floor_match.group(1)), 0.4)

    def test_css_enforces_touch_action_mobile_targets_and_dvh(self):
        css = (DIST / "tech-radar-map.css").read_text(encoding="utf-8")
        for pattern in (
            r"\.radar-map-stage\s*\{[^}]*touch-action\s*:\s*none\s*;",
            r"\.radar-wave-svg\s*\{[^}]*touch-action\s*:\s*none\s*;",
            r"\.radar-map-modal\s*\{[^}]*overscroll-behavior\s*:\s*contain\s*;",
            r"\.radar-map-modal\s*\{[^}]*height\s*:\s*100dvh\s*;",
            r"@media\s*\(any-pointer:\s*coarse\)[\s\S]*min-width\s*:\s*2\.75rem\s*;",
            r"@media\s*\(any-pointer:\s*coarse\)[\s\S]*min-height\s*:\s*2\.75rem\s*;",
        ):
            self.assertRegex(css, pattern)

    def test_html_viewport_does_not_disable_page_zoom(self):
        html = (DIST / "tech-radar.html").read_text(encoding="utf-8")
        meta_match = re.search(
            r'<meta\s+name="viewport"\s+content="([^"]+)"', html, re.I
        )
        self.assertIsNotNone(meta_match)
        content = meta_match.group(1).lower()
        self.assertIn("width=device-width", content)
        self.assertNotIn("user-scalable=no", content)
        self.assertNotIn("maximum-scale=1", content)


if __name__ == "__main__":
    unittest.main()
