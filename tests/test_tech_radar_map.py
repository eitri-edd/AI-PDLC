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

    def test_tech_radar_has_fourteen_product_tables(self):
        html = (DIST / "tech-radar.html").read_text(encoding="utf-8")
        sections = re.findall(r'<section id="([^"]+)">(.*?)</section>', html, re.S)
        table_count = sum(
            len(re.findall(r'<div class="table-scroll"', body))
            for sid, body in sections
            if sid not in ("how-to-read", "sources")
        )
        self.assertEqual(table_count, 14)


if __name__ == "__main__":
    unittest.main()
