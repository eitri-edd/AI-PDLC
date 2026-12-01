"""Independent expected outcomes for the synthetic guard example."""
import importlib.util
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / 'tests/fixtures/agentic-learning/compare.py'


class GuardFixtureTests(unittest.TestCase):
    def test_baseline_and_candidate_against_independent_oracle(self):
        self.assertTrue(FIXTURE.is_file(), 'comparison fixture is missing')
        spec = importlib.util.spec_from_file_location('learning_fixture', FIXTURE)
        assert spec is not None and spec.loader is not None
        fixture = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fixture)
        # These expectations are defined here, not by either guard.
        cases = [
            ({'action': 'acknowledge', 'actor': 'lee', 'recipient': 'lee'}, True, True),
            ({'action': 'acknowledge', 'actor': 'sam', 'recipient': 'lee'}, False, False),
            ({'action': 'inspect', 'actor': 'sam', 'recipient': 'lee'}, True, False),
        ]
        for task, baseline_expected, candidate_expected in cases:
            with self.subTest(task=task):
                self.assertEqual(fixture.baseline(task.copy()), baseline_expected)
                self.assertEqual(fixture.candidate(task.copy()), candidate_expected)


if __name__ == '__main__':
    unittest.main()
