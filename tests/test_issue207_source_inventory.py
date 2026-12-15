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
    # Remove only issue 210 page additions before comparing the issue 207
    # snapshot; retain every earlier field, including empty lists and history.
    old = []
    for record in inventory['references']:
        if record['url'] in SOURCES.values() or record['url'] in {'https://ae.studio/research/notes/agent-secrets', 'https://www.anthropic.com/research/agents-judgment-calls', 'https://aistudio.google.com/docs/models/gemini-decision-1', 'https://arxiv.org/abs/2612.13254v1'} or set(record['files']) == {'knowledge-factory.html'}:
            continue
        record = copy.deepcopy(record)
        record['files'] = [f for f in record['files'] if f != 'knowledge-factory.html']
        if 'claim_reviews' in record:
            record['claim_reviews'] = [r for r in record['claim_reviews'] if r.get('file') != 'knowledge-factory.html']
        if 'source_entries' in record:
            record['source_entries'] = [e for e in record['source_entries'] if e.get('file') != 'knowledge-factory.html']
        old.append(record)
    # Re-pinned for the 1 December 2026 full Tech Radar product refresh:
    # twenty references records were refreshed in place, four superseded
    # release-tag or pinned-release records moved to uncited_replacements
    # and four replacement records were added; history is unchanged.
    # Re-pinned again by the daily reference check on 2 December 2026
    # (page-wide checked_on advance; history and uncited_replacements
    # unchanged). Re-pinned for the targeted issue #218 pass on
    # 3 December 2026: twenty-four version/availability claims were refreshed,
    # eleven superseded or moved citations entered uncited_replacements and
    # replacement records joined the current inventory; history is unchanged.
    # Re-pinned again by the daily reference check on 3 December 2026
    # (page-wide checked_on advance only). Re-pinned again by the issue #227
    # Tech Radar fix on 4 December 2026: the Codex CLI 0.173.0 date in the
    # recorded claim was corrected from 1 December to 2 December 2026
    # (scope and evidence_summary); history and uncited_replacements unchanged.
    # Re-pinned again for the 4 December 2026 weekly Tech Radar status review:
    # four versioned release URLs refreshed in place (google-adk, Promptfoo,
    # Entire CLI, Claude Code) and four superseded records moved to
    # uncited_replacements; history is unchanged.
    # Re-pinned again for the same review: the Codex inventory claim was
    # advanced from 0.173.0 (2 December) to rust-v0.174.0 (4 December 2026),
    # keeping the GPT-6.2 Astra and Sol clause; history and
    # uncited_replacements unchanged.
    # Re-pinned again for the issue #230 addition on 5 December 2026:
    # two Greenlight source records joined the current inventory for the
    # AI-SDLC overview (external enforcement); history and
    # uncited_replacements unchanged. Re-pinned again by the daily
    # reference check on 5 December 2026 (page-wide checked_on
    # advance only). Re-pinned again by the daily reference check on
    # 6 December 2026 (page-wide checked_on advance only). Re-pinned again
    # for the issue #239 Tech Radar pass on 6 December 2026 (32 primary
    # source records appended for red flags R1-R2, category review,
    # candidates C1-C13 and row updates R3-R6; inherited records, history
    # and uncited_replacements unchanged). Re-pinned again by the daily
    # reference check on 7 December 2026 (page-wide checked_on advance only).
    # Re-pinned again by the daily reference check on 8 December 2026
    # (page-wide checked_on advance only). Re-pinned again for issues
    # #253/#255 on 8 December 2026: the two permanent Google Cloud moves and
    # the superseded gVisor release entered uncited_replacements, replacement
    # records joined the inventory, seven radar version claims were refreshed,
    # and ten Concepts component-supply-chain citations were added or mapped.
    # Re-pinned again by the daily reference check on 9 December 2026
    # (page-wide checked_on advance only).
    # Re-pinned again by the daily reference check on 10 December 2026
    # (page-wide checked_on advance only).
    # Issue #257 updates the OpenAI catalogue and adds three Astra sources.
    # Re-pinned again on 13 December 2026 for the Lean Startup citation
    # replacement (archived copy; the original site's TLS certificate expired,
    # so the old record moved to uncited_replacements), then for the merge
    # union retaining the legitimately published SpecBench record.
    # Re-pinned again on 14 December 2026 for the Tech Radar status-review
    # fixes: three status changes, security floors, condition fixes and
    # version refreshes from the 11 December 2026 review, re-verified live
    # on 14 December 2026; twelve new source records (323-334, renumbered
    # after PR #275 took 320-322) joined the inventory, nine superseded
    # pinned-release records moved to uncited_replacements with replacement
    # records added, and thirty-two claim scopes were refreshed; history
    # is unchanged. Re-pinned once more after rebasing over PR #275,
    # which had taken sources 320-322 for GPT-6.3 Astra; the radar
    # sources were renumbered 323-334 and the Astra records retained.
    # Re-pinned again by the daily reference check on 14 December 2026
    # (page-wide checked_on advance only; history and
    # uncited_replacements unchanged).
    return (digest(old) == '7aa889c728144e493d0738dfa799ec5d6d1dd5ecc89fd36d48cd9ffe532b6fad'
            and digest(inventory['history']) == '47f30277f2f44e8666a9853d886295e34289ec89064d532a3a918e8bcf58a9ab'
            and digest(inventory['uncited_replacements']) == '2342568dc80d4a0050bb1978fecefa1b2277d62e4357144d76b2f98510f790c6')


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
        self.assertEqual(p['checked_on'], '2026-12-14')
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
