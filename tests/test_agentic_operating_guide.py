"""Contract tests for the editorial reader paths and their safeguards."""
from pathlib import Path
import subprocess
import sys
import unittest

from test_sources import Document, normalise, statically_hidden

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "site/dist"
CHAPTERS = {
    "agentic-development-overview": "chapter-loop",
    "concept-maturity": "chapter-evidence",
    "agentic-development": "chapter-integrate-and-check",
    "knowledge-factory": "chapter-test-the-lesson",
}


def page_and_id(name, identifier):
    doc = Document((DIST / (name + ".html")).read_text())
    node = next(n for n in doc.root.elements() if n.attrs.get("id") == identifier)
    return doc, node


class AgenticOperatingGuideTests(unittest.TestCase):
    def assert_visible_text(self, name, identifier, *tokens):
        _, node = page_and_id(name, identifier)
        self.assertFalse(statically_hidden(node))
        actual = normalise(node.text())
        for token in tokens:
            with self.subTest(token=token):
                self.assertIn(token, actual)

    def test_agent_run_requires_bounded_permission_and_independent_evidence(self):
        self.assert_visible_text(
            "agentic-development-overview", "chapter-brief",
            "workspace separate from production", "ask the workspace owner",
            "read-only mode", "do not run it", "permitted files and tools",
        )
        self.assert_visible_text(
            "agentic-development-overview", "chapter-review",
            "exact candidate", "independent expectation", "Release is a separate decision",
        )

    def test_autonomy_is_per_task_and_requires_an_exit(self):
        self.assert_visible_text(
            "concept-maturity", "chapter-oversight",
            "one kind of change", "how soon a check would find it", "hard to detect or undo",
        )
        self.assert_visible_text(
            "concept-maturity", "chapter-evidence",
            "deliberately break", "exact commit", "Missing, stale, failing or author-editable",
            "reading the diff alone does not clear it",
        )
        self.assert_visible_text(
            "concept-maturity", "chapter-step-down",
            "blocks ineligible changes and failed checks", "pause the route and restore closer review",
        )

    def test_teammate_can_continue_under_their_own_identity(self):
        self.assert_visible_text(
            "agentic-development", "chapter-reproduce-checkpoint",
            "exact Git commit SHA", "it can move", "exact base commit SHA",
            "approved untracked artefacts", "own account", "work cannot be resumed yet",
        )
        self.assert_visible_text(
            "agentic-development", "chapter-integrate-and-check",
            "rerun the checks", "exact candidate revision", "do not isolate",
        )

    def test_shared_learning_requires_fair_comparison_and_transfer(self):
        self.assert_visible_text(
            "knowledge-factory", "chapter-test-the-lesson",
            "model and settings", "same retry opportunity", "total budget",
            "what improvement is enough", "use fresh holdouts", "same independent checks",
        )
        self.assert_visible_text(
            "knowledge-factory", "chapter-publish-with-a-way-back",
            "version to restore", "which version a later run actually used", "keep the change local",
        )

    def test_generated_outputs_match_their_sources(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "site/render_agentic.py"), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_each_chapter_has_an_inline_figure_and_matching_article_navigation(self):
        for name, figure_section in CHAPTERS.items():
            with self.subTest(chapter=name):
                doc, section = page_and_id(name, figure_section)
                figure = next(n for n in section.elements("figure") if n.has_class("essay-figure"))
                self.assertFalse(statically_hidden(figure))
                self.assertTrue(list(figure.elements("figcaption")))
                identifiers = [n.attrs["id"] for n in doc.root.elements() if "id" in n.attrs]
                self.assertEqual(len(identifiers), len(set(identifiers)))
                article_ids = [n.attrs["id"] for n in doc.root.elements("section")
                               if n.attrs.get("id", "").startswith("chapter-")]
                menus = [n for n in doc.root.elements("nav")
                         if n.attrs.get("aria-label") == "On this page"]
                self.assertEqual(len(menus), 2)
                for menu in menus:
                    hrefs = [a.attrs["href"] for a in menu.elements("a")]
                    self.assertEqual(hrefs[:len(article_ids)], ["#" + i for i in article_ids])
                _, appendix = page_and_id(name, "detailed-guide")
                self.assertEqual(appendix.tag, "details")
                self.assertNotIn("open", appendix.attrs)
