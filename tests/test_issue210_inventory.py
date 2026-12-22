"""Issue 210 inventory and historical-preservation contracts; offline only."""
import copy
import hashlib
import json
from pathlib import Path
import unittest
from urllib.parse import urldefrag, urlsplit

from test_sources import Document
from test_issue207_source_inventory import SOURCES, inherited_records_valid

ROOT = Path(__file__).resolve().parents[1]
PAGE = 'knowledge-factory.html'
URLS = [
    'https://www.thoughtworks.com/en-gb/radar/techniques/feedback-flywheel',
    'https://arxiv.org/html/2604.25850v5',
    'https://arxiv.org/html/2610.34938v1',
    'https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop',
    'https://www.langchain.com/blog/knowledge-factory',
    'https://code.claude.com/docs/en/memory',
    'https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md',
    'https://arxiv.org/abs/2606.04329',
    'https://aclanthology.org/2025.realm-1.30/',
]


def issue207_projection_valid(inventory):
    # Projection digest re-pinned by the daily reference check on
    # 2 December 2026 (page-wide checked_on advance only), and again
    # on 3 December 2026 for the same reason, and again
    # on 5 December 2026 for the same reason, and again
    # on 6 December 2026 for the same reason, and again
    # on 7 December 2026 for the same reason, and again
    # on 8 December 2026 for the same reason, and again
    # on 9 December 2026 for the same reason, and again
    # on 10 December 2026 for the same reason, and again
    # on 14 December 2026 for the same reason.
    # Re-pinned again by the daily reference check on 16 December 2026
    # (page-wide checked_on advance only).
    # Re-pinned again by the daily reference check on 17 December 2026
    # (page-wide checked_on advance only).
    # Re-pinned again by the daily reference check on 19 December 2026
    # (page-wide checked_on advance only).
    records = []
    for r in inventory['references']:
        if r['url'] not in SOURCES.values():
            continue
        r = copy.deepcopy(r)
        r['files'] = [v for v in r['files'] if v != PAGE]
        r['claim_reviews'] = [v for v in r['claim_reviews'] if v.get('file') != PAGE]
        r['source_entries'] = [v for v in r['source_entries'] if v.get('file') != PAGE]
        records.append(r)
    digest = hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return digest == '0c7fe52ad41fc603ff443144741cc95b85b82064289f7e3affe50609e4a7f341'


class Issue210InventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((ROOT / 'site/reference-checks.json').read_text())
        cls.doc = Document((ROOT / 'site/dist' / PAGE).read_text())

    def test_exact_citations_mapping_and_review(self):
        refs = {r['url']: r for r in self.inventory['references']}
        section = next(n for n in self.doc.root.elements('section') if n.attrs.get('id') == 'sources')
        entries = list(section.elements('li'))
        self.assertEqual(len(entries), len(URLS) + 6)
        for number, (entry, url) in enumerate(zip(entries[:len(URLS)], URLS), 1):
            anchor = f'source-{number}'
            with self.subTest(anchor=anchor):
                self.assertEqual(entry.attrs.get('id'), anchor)
                self.assertIn(url, [a.attrs.get('href') for a in entry.elements('a')])
                r = refs[url]
                self.assertIn(PAGE, r['files'])
                self.assertIn({'file': PAGE, 'id': anchor}, r['source_entries'])
                reviews = [v for v in r['claim_reviews'] if v.get('file') == PAGE]
                self.assertEqual(len(reviews), 1)
                review = reviews[0]
                self.assertEqual(review['checked_on'], '2026-12-01')
                self.assertEqual(review['followup'], 'issue210')
                self.assertEqual(review['outcome'], 'supported')
                self.assertIn(anchor + ':', review['scope'])
                self.assertTrue(review['evidence_summary'])
                self.assertTrue(review['limitation'])

    def test_pass_date_and_exact_external_census(self):
        p = self.inventory['page_passes'][PAGE]
        self.assertEqual(p['checked_on'], '2026-12-22')
        self.assertEqual(p['source_entries'], len(URLS) + 6)
        external = {urldefrag(node.attrs[attr])[0]
                    for node in self.doc.root.elements() for attr in ('href', 'src')
                    if urlsplit(node.attrs.get(attr, '')).scheme in ('http', 'https')}
        self.assertEqual(len(external), 18)
        self.assertEqual(p['unique_fetch_destinations'], len(external))
        self.assertIn('not re-fetched', p['scope'])
        checked = next(n for n in self.doc.root.elements('p') if n.has_class('source-check-date'))
        self.assertEqual(next(checked.elements('time')).attrs['datetime'], p['checked_on'])
        self.assertEqual(self.inventory['current_unique_urls'], len(self.inventory['references']))
        self.assertEqual(self.inventory['current_unique_hrefs'], len({h for r in self.inventory['references'] for h in r['hrefs']}))
        self.assertEqual(self.inventory['counts']['retrieved'], sum(r['result'] == 'retrieved' for r in self.inventory['references']))

    def test_prior_source_history_projection_and_mutations(self):
        self.assertTrue(inherited_records_valid(self.inventory))
        self.assertTrue(issue207_projection_valid(self.inventory))
        self.assertEqual(self.inventory['page_passes']['agentic-development.html']['checked_on'], '2026-12-22')
        altered = copy.deepcopy(self.inventory)
        r = next(r for r in altered['references'] if r['url'] == URLS[0])
        r['source_entries'].remove({'file': 'agentic-development.html', 'id': 'source-22'})
        self.assertFalse(issue207_projection_valid(altered))
        altered = copy.deepcopy(self.inventory)
        r = next(r for r in altered['references'] if r['url'] == URLS[4])
        r['claim_reviews'][0]['scope'] = 'tampered'
        self.assertFalse(inherited_records_valid(altered))


if __name__ == '__main__':
    unittest.main()
