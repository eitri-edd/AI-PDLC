import re
import unittest
from pathlib import Path


PAGE = Path(__file__).resolve().parents[1] / 'site/dist/agentic-development.html'


class TeamLearningContentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding='utf-8')

    def test_description_does_not_promise_a_worked_handover(self):
        head = self.html.split('</head>', 1)[0].lower()
        self.assertNotRegex(head, r'worked\s+(?:git\s+)?(?:handover|example)')

    def test_page_has_general_guidance_without_worked_scenarios(self):
        for obsolete in ('learning-example', 'Worked example', 'Maya', 'asset-management application', 'tests/fixtures/agentic-learning/compare.py'):
            self.assertNotIn(obsolete, self.html)
        self.assertIn('href="#worked-example">Handover record</a>', self.html)
        self.assertIn('<section id="worked-example">', self.html)
        self.assertIn('<h2>Hand over a work item</h2>', self.html)

    def test_topic_has_navigation_and_correct_placement(self):
        self.assertIn('id="learn-from-completed-work"', self.html)
        self.assertLess(self.html.index('id="worked-example"'), self.html.index('id="learn-from-completed-work"'))
        self.assertLess(self.html.index('id="learn-from-completed-work"'), self.html.index('id="what-the-evidence-supports"'))
        self.assertGreaterEqual(self.html.count('href="#learn-from-completed-work"'), 3)

    def test_concepts_links_to_the_applied_team_learning_section(self):
        concept = (PAGE.parent / 'concept.html').read_text(encoding='utf-8')
        section = concept.split('id="shared-knowledge"', 1)[1].split('id="harness-engineering"', 1)[0]
        self.assertIn('href="agentic-development.html#learn-from-completed-work"', section)

    def test_sources_and_concept_links_are_present(self):
        for number in range(22, 26):
            self.assertIn(f'id="source-{number}"', self.html)
            self.assertIn(f'href="#source-{number}"', self.html)
        for fragment in ('shared-knowledge', 'harness-engineering', 'loop-engineering'):
            self.assertIn(f'concept.html#{fragment}', self.html)

    def test_learning_evaluation_and_safety_are_explicit(self):
        section = self.html.split('id="learn-from-completed-work"', 1)[1].split('id="what-the-evidence-supports"', 1)[0].lower()
        for phrase in ('inconclusive', 'baseline', 'candidate', 'unrelated', 'oracle', 'prompt injection', 'worktree', 'rollback', 'recipient', 'hypothesis'):
            self.assertIn(phrase, section)

    def test_handover_evidence_remains_clearly_synthetic_and_limited(self):
        section = self.html.split('id="what-the-evidence-supports"', 1)[1].split('id="sources"', 1)[0].lower()
        for detail in ('synthetic', 'scripted', 'human understanding was not studied', 'not a benchmark', 'not observed running'):
            self.assertIn(detail, section)

    def test_openai_feedback_is_qualified_as_examples(self):
        section = self.html.split('OpenAI’s cookbook offers', 1)[1].split('</p>', 1)[0]
        self.assertIn('example human feedback and model-generated feedback', section)

    def test_reported_studies_retain_their_limits(self):
        section = self.html.split('id="learn-from-completed-work"', 1)[1].split('id="what-the-evidence-supports"', 1)[0]
        for detail in ('69.7%', '77.0%', '89 Terminal-Bench 2', '30 benchmark issues', '125 proposals', '12 harness changes', '13 transfer events', 'seven events', 'not held-out', 'not a coding-team trial'):
            self.assertIn(detail, section)


if __name__ == '__main__':
    unittest.main()
