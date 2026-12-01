"""The agentic-development page family has a narrow worked-example exception."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKER = '**Agentic development worked-example exception:**'


def exception(filename):
    text = (ROOT / filename).read_text(encoding='utf-8')
    if MARKER not in text:
        return ''
    return re.sub(r'\s+', ' ', text.split(MARKER, 1)[1].split('\n\n', 1)[0]).strip()


class AgenticExampleExceptionTests(unittest.TestCase):
    def test_both_standards_allow_omission_in_the_parent_and_subpages(self):
        for name in ('writing.md', 'review.md'):
            with self.subTest(file=name):
                policy = exception(name).lower()
                self.assertIn('agentic development overview', policy)
                self.assertIn('subpages', policy)
                self.assertIn('ai maturity', policy)
                self.assertIn('collaboration', policy)
                self.assertIn('may omit worked examples', policy)

    def test_optional_examples_and_other_editorial_gates_are_preserved(self):
        for name in ('writing.md', 'review.md'):
            with self.subTest(file=name):
                policy = exception(name).lower()
                self.assertIn('existing examples need not be removed', policy)
                for requirement in ('sources', 'accessibility', 'safety', 'decision authority'):
                    self.assertIn(requirement, policy)


if __name__ == '__main__':
    unittest.main()
