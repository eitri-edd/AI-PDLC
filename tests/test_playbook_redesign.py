"""Reader paths and evidence boundaries for the redesigned primary guides."""

from pathlib import Path
import unittest

from test_sources import Document, normalise, statically_hidden

DIST = Path(__file__).resolve().parents[1] / "site/dist"


def section(page, section_id):
    doc = Document((DIST / page).read_text(encoding="utf-8"))
    return next(n for n in doc.root.elements() if n.attrs.get("id") == section_id)


def links(node):
    return [a.attrs["href"] for a in node.elements("a")]


class PlaybookRedesignTests(unittest.TestCase):
    def test_discovery_handoff_implementation_are_a_visible_ordered_path(self):
        home = section("index.html", "playbook-path")
        self.assertFalse(statically_hidden(home))
        self.assertEqual(links(home), [
            "product-discovery.html",
            "ai-pdlc.html#delivery-agreement",
            "product-implementation.html",
        ])
        handoff = section("product-discovery.html", "discovery-agreement")
        self.assertIn("product-implementation.html", links(handoff))
        self.assertFalse(statically_hidden(handoff))
        self.assertIn("Repeat", normalise(section("product-discovery.html", "discovery-start").text()))
        self.assertIn("reopen Discovery", normalise(section("product-implementation.html", "implementation-start").text()))

    def test_acceptance_is_not_release_authority(self):
        for page, section_id in (
            ("ai-pdlc.html", "delivery-agreement"),
            ("product-implementation.html", "implementation-start"),
        ):
            with self.subTest(page=page):
                text = normalise(section(page, section_id).text())
                self.assertIn("Release is a separate decision.", text)
                self.assertIn("policy explicitly delegates", text)
                self.assertIn("permission to merge do not grant permission to deploy", text)

    def test_concepts_link_to_specific_diagnostics(self):
        node = section("concept.html", "diagnose-agent-work")
        self.assertFalse(statically_hidden(node))
        self.assertEqual(links(node), [
            "#intent-driven-development", "#spec-driven-development",
            "#context-engineering", "#harness-engineering",
            "#loop-engineering", "#verification-engineering",
        ])

    def test_radar_separates_dated_signals_from_catalogue(self):
        signals = section("tech-radar.html", "radar-signals")
        self.assertIn("not deployment results", normalise(signals.text()))
        self.assertEqual(len(list(signals.elements("li"))), 3)
        for href in links(signals):
            if href.startswith("#"):
                self.assertFalse(statically_hidden(section("tech-radar.html", href[1:])))
        search = section("tech-radar.html", "radar-catalogue-search")
        self.assertIn("hidden", search.attrs, "No inert search without JavaScript")
        self.assertFalse(statically_hidden(section("tech-radar.html", "gateways")))
