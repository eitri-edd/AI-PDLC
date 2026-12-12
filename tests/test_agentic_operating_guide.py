"""Contract tests for the four decision-led Agentic Development entry points."""

from pathlib import Path
import unittest

from test_sources import Document, normalise, statically_hidden

DIST = Path(__file__).resolve().parents[1] / "site/dist"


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
            "agentic-development-overview", "bounded-run",
            "Outcome and acceptance", "Enforce these outside the prompt",
            "named escalation owner", "candidate revision",
            "small change you can undo", "workspace separate from production",
            "approved files in read-only mode", "Otherwise, do not run it",
        )
        self.assert_visible_text(
            "agentic-development-overview", "review-the-run",
            "exact candidate", "independent expectation", "Release is separate",
        )

    def test_autonomy_is_per_task_and_requires_an_exit(self):
        self.assert_visible_text(
            "concept-maturity", "oversight-start",
            "Impact", "Detectability", "Recovery", "Run autonomy and release authority are different",
        )
        self.assert_visible_text(
            "concept-maturity", "prove-oversight",
            "Keep the existing review", "Stop or step down",
            "confirm that check fails", "exact candidate commit SHA",
            "older commit", "required check is missing",
            "reading the diff alone does not clear a required check",
        )

    def test_teammate_can_continue_under_their_own_identity(self):
        self.assert_visible_text(
            "agentic-development", "handoff-record",
            "Candidate and evidence", "Still unproven", "Whose decision now",
            "their own account", "exact commit SHA",
            "branch name is optional", "approved patch with its base commit SHA",
            "not tracked by Git", "work cannot be resumed yet",
        )
        self.assert_visible_text(
            "agentic-development", "collaboration-proof",
            "did not run the agent", "integrated candidate", "not security permissions",
        )

    def test_shared_learning_requires_fair_comparison_and_transfer(self):
        self.assert_visible_text(
            "knowledge-factory", "prove-transfer",
            "total budget and retry opportunities", "fresh set", "keep the lesson local",
            "same model and settings", "criteria you set in advance",
            "results are mixed or missing", "required behaviour regresses",
        )
        self.assert_visible_text(
            "knowledge-factory", "publish-the-lesson",
            "owner", "rollback or expiry", "intended version",
        )
