"""Offline inventory contracts for the issue 207 targeted source review."""
import copy
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = 'agentic-development.html'
SOURCES = {
    'source-22': 'https://www.thoughtworks.com/en-gb/radar/techniques/feedback-flywheel',
    'source-23': 'https://arxiv.org/html/2604.25850v5',
    'source-24': 'https://arxiv.org/html/2610.34938v1',
    'source-25': 'https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop',
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def inherited_records_valid(inventory):
    old = [r for r in inventory['references'] if r['url'] not in SOURCES.values()]
    return (digest(old) == 'f42e8a84fbd317b05c6987e7e703a0bc69039a9b0db0b737da6584737127c1fa'
            and digest(inventory['history']) == '47f30277f2f44e8666a9853d886295e34289ec89064d532a3a918e8bcf58a9ab'
            and digest(inventory['uncited_replacements']) == '20f4b04170a90fa64b3fe11fa43640d64224907469ce1d162a36847a8c4b1100')


class Issue207InventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((ROOT / 'site/reference-checks.json').read_text())

    def test_four_targeted_source_reviews_and_mappings(self):
        refs = self.inventory['references']
        for anchor, url in SOURCES.items():
            with self.subTest(anchor=anchor):
                matches = [r for r in refs if r['url'] == url]
                self.assertEqual(len(matches), 1)
                r = matches[0]
                self.assertIn(PAGE, r['files'])
                self.assertIn(url, r['hrefs'])
                self.assertIn({'file': PAGE, 'id': anchor}, r['source_entries'])
                reviews = [v for v in r['claim_reviews'] if v['file'] == PAGE and v.get('followup') == 'issue207']
                self.assertEqual(len(reviews), 1)
                for key in ('scope', 'evidence_summary', 'limitation'):
                    self.assertTrue(reviews[0].get(key), key)
                self.assertEqual(reviews[0]['checked_on'], '2026-12-01')
                self.assertTrue(r['method'])
                self.assertEqual(r['result'], 'retrieved')

    def test_targeted_not_pagewide_review_and_counts(self):
        p = self.inventory['page_passes'][PAGE]
        self.assertEqual(p['checked_on'], '2026-11-30')
        self.assertEqual(p['source_entries'], 25)
        self.assertEqual(p['unique_fetch_destinations'], 28)
        followup = self.inventory['issue207_targeted_followup']
        self.assertEqual(followup['checked_on'], '2026-12-01')
        self.assertEqual(set(followup['added_urls']), set(SOURCES.values()))
        self.assertIn('not', followup['scope'].lower())
        refs = self.inventory['references']
        self.assertEqual(self.inventory['current_unique_urls'], len(refs))
        self.assertEqual(len(refs), len({r['url'] for r in refs}))
        self.assertEqual(self.inventory['current_unique_hrefs'], len({h for r in refs for h in r['hrefs']}))
        self.assertEqual(self.inventory['counts']['retrieved'], sum(r['result'] == 'retrieved' for r in refs))

    def test_historical_records_preserved_and_mutations_detected(self):
        self.assertTrue(inherited_records_valid(self.inventory))
        for key in ('history', 'uncited_replacements'):
            mutated = copy.deepcopy(self.inventory)
            mutated[key] = []
            self.assertFalse(inherited_records_valid(mutated))
        mutated = copy.deepcopy(self.inventory)
        mutated['references'][0]['checked_on'] = '2000-01-01'
        self.assertFalse(inherited_records_valid(mutated))


if __name__ == '__main__':
    unittest.main()
