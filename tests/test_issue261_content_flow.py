"""Regression checks for the issue #261 content-flow follow-on."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "site" / "dist"


def page(name):
    return (DIST / name).read_text(encoding="utf-8")


class Issue261ContentFlowTests(unittest.TestCase):
    def test_front_door_page_maps_include_the_stack_chain_and_agentic_route(self):
        for name in ("index.html", "ai-pdlc.html"):
            with self.subTest(page=name):
                html = page(name)
                start = html.index('<figure class="page-map')
                end = html.index("</figure>", start)
                page_map = html[start:end]
                for href in (
                    "concept.html#models",
                    "tech-scan.html",
                    "tech-radar.html",
                    "agentic-development-overview.html",
                ):
                    self.assertIn(f'href="{href}"', page_map)

    def test_agentic_development_has_body_handoffs_not_only_nav_entries(self):
        index = page("index.html")
        lifecycle = page("ai-pdlc.html")
        self.assertIn("Supervise several agent tasks", index)
        self.assertIn("When several agent tasks run at once", lifecycle)
        self.assertGreaterEqual(index.count('href="agentic-development-overview.html"'), 2)
        self.assertGreaterEqual(lifecycle.count('href="agentic-development-overview.html"'), 2)

    def test_implementation_retry_figure_is_numbered_in_sequence(self):
        html = page("product-implementation.html")
        self.assertIn('id="asset-retry-caption"', html)
        self.assertIn("Figure 3. Defect reproduction and retesting", html)

    def test_reinvent_recheck_flags_are_resolved(self):
        harness = page("tech-scan-harness.html")
        workflows = page("tech-scan-workflows-factories.html")
        sandbox = page("tech-scan-sandbox.html")
        self.assertIn("Current default:", harness)
        self.assertNotIn("Version ambiguity on 14 November 2026", harness)
        self.assertIn("Post-re:Invent re-check:", workflows)
        self.assertNotIn("predate re:Invent 2026", workflows)
        self.assertIn("Lambda MicroVMs are available in Singapore", sandbox)
        self.assertNotIn("Singapore availability remains unresolved", sandbox)


if __name__ == "__main__":
    unittest.main()
