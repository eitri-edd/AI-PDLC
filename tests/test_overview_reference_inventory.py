"""Offline inventory contracts for the sourced agentic overview."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = 'agentic-development-overview.html'
URL = 'https://www.anthropic.com/research/building-effective-agents'


class OverviewReferenceInventoryTests(unittest.TestCase):
    def test_sourced_overview_has_page_specific_inventory(self):
        data = json.loads((ROOT / 'site/reference-checks.json').read_text())
        page = data['page_passes'][PAGE]
        self.assertEqual(page['checked_on'], '2026-12-07')
        self.assertEqual(page['source_entries'], 1)
        self.assertEqual(page['unique_fetch_destinations'], 4)
        record = next(r for r in data['references'] if r['url'] == URL)
        self.assertIn({'file': PAGE, 'id': 'source-1'}, record['source_entries'])
        review = next(r for r in record['claim_reviews'] if r['file'] == PAGE)
        self.assertEqual(review['checked_on'], '2026-12-01')
        self.assertTrue(review['limitation'])
        self.assertIn('source-1', review['scope'])


if __name__ == '__main__':
    unittest.main()
