"""Targeted follow-up and inherited source-inventory regression contracts."""
import copy
import hashlib
import json
from pathlib import Path
import unittest

from test_sources import Document

ROOT = Path(__file__).resolve().parents[1]
PAGE = 'knowledge-factory.html'
NEW_URLS = [
    'https://arxiv.org/abs/2303.11366v4',
    'https://arxiv.org/abs/2308.10144v3',
    'https://arxiv.org/abs/2507.19457v2',
    'https://arxiv.org/abs/2511.21654v2',
    'https://docs.letta.com/configuration/memory',
    'https://arxiv.org/abs/2406.12045v1',
]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class FollowupInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((ROOT / 'site/reference-checks.json').read_text())

    def test_followup_sources_and_claims(self):
        refs = {r['url']: r for r in self.inventory['references']}
        claims = [
            ('reflection', 'episodic', 'weight'),
            ('cross-task', 'natural-language', 'parameter'),
            ('reflection', 'prompt', 'weight'),
            ('permissive', 'reward hacking', 'holdout'),
            ('background', 'optional', 'user approval'),
            ('all', 'independently', 'at least one'),
        ]
        for number, (url, terms) in enumerate(zip(NEW_URLS, claims), 10):
            with self.subTest(url=url):
                r = refs[url]
                self.assertEqual(r['checked_on'], '2026-12-31')
                self.assertEqual(r['targeted_checked_on'], '2026-12-05')
                self.assertEqual(r['http_status'], 200)
                self.assertEqual(r['result'], 'retrieved')
                self.assertEqual(r['hrefs'], [url])
                self.assertEqual(r['files'], [PAGE])
                self.assertEqual(r['source_entries'], [{'file': PAGE, 'id': f'source-{number}'}])
                self.assertEqual(len(r['claim_reviews']), 1)
                review = r['claim_reviews'][0]
                self.assertEqual(review['file'], PAGE)
                self.assertEqual(review['checked_on'], '2026-12-02')
                self.assertEqual(review['followup'], 'issue213-214')
                self.assertEqual(review['outcome'], 'supported')
                self.assertIn(f'source-{number}:', review['scope'])
                self.assertTrue(review['limitation'])
                for term in terms:
                    self.assertIn(term, review['evidence_summary'].lower())

    def test_new_citation_links(self):
        doc = Document((ROOT / 'site/dist' / PAGE).read_text())
        section = next(n for n in doc.root.elements('section') if n.attrs.get('id') == 'sources')
        entries = list(section.elements('li'))
        self.assertEqual(len(entries), 15)
        for number, url in enumerate(NEW_URLS, 10):
            entry = entries[number - 1]
            self.assertEqual(entry.attrs.get('id'), f'source-{number}')
            self.assertIn(url, [a.attrs.get('href') for a in entry.elements('a')])

    def test_historical_records_and_dates_preserved(self):
        inv = self.inventory
        later_urls = {'https://ae.studio/research/notes/agent-secrets', 'https://www.anthropic.com/research/agents-judgment-calls', 'https://aistudio.google.com/docs/models/gemini-decision-1'}
        later_urls.add('https://arxiv.org/abs/2612.13254v1')
        later_urls.add('https://arxiv.org/abs/2612.22175v2')
        later_urls |= {
            'https://apps.apple.com/us/app/cue-your-personal-ai-agent/id6808613358',
            'https://developer.konghq.com/ai-gateway/changelog/',
            'https://developers.openai.com/api/docs/guides/promptfoo-codex',
            'https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai-encryption.html',
            'https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai-migrate.html',
            'https://github.com/Kong/mcp-konnect/security/advisories/GHSA-7767-3m3w-2p44',
            'https://github.com/anomalyco/opencode/releases/tag/v2.5.0',
            'https://github.com/anthropics/claude-code/releases/tag/v2.1.348',
            'https://github.com/argoproj/argo-rollouts/releases/tag/v1.11.0',
            'https://github.com/e2b-dev/e2b/releases/tag/e2b%402.68.0',
            'https://github.com/entireio/cli/releases/tag/v0.14.1',
            'https://github.com/git-ai-project/git-ai/releases/tag/v1.7.8',
            'https://github.com/github/spec-kit/releases/tag/v1.5.1',
            'https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0',
            'https://github.com/gvisor/gvisor/releases/tag/release-20261207.4',
            'https://github.com/promptfoo/promptfoo/releases/tag/0.128.0',
            'https://hermesagent.com/docs',
            'https://hermesagent.com/docs/user-guide/security',
            'https://hermesagent.com/open-source-ai-agent',
            'https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214',
            'https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/'
        }
        # Open-issue backlog additions and replacements, 27 December 2026.
        later_urls |= {
            'https://claude.com/changelog/skills-from-mcp-servers-are-generally-available',
            'https://docs.aws.amazon.com/codebuild/latest/userguide/lambda-microvm.html',
            'https://docs.grok.com/build/agents-window/cloud-agent',
            'https://docs.grok.com/developers/models',
            'https://docs.grok.com/grok-bot/approvals-security-and-privacy',
            'https://docs.grok.com/grok-bot/computer-and-apps',
            'https://docs.grok.com/grok-bot/how-grok-bot-works',
            'https://docs.grok.com/grok-bot/team-bots',
            'https://docs.redhat.com/en/documentation/red_hat_openshift_ai/3.6/whats_new-red_hat_openshift_ai_3_6_release_notes',
            'https://docs.tabnine.com/main/administering-tabnine/release-notes',
            'https://docs.tabnine.com/main/getting-started/tabnine-cli',
            'https://github.com/Arize-ai/phoenix/security/advisories/GHSA-xffh-vgvr-5fpf',
            'https://github.com/Fission-AI/OpenSpec/releases/tag/v2.4.2',
            'https://github.com/IBM/mcp-context-forge/releases/tag/v1.1.4',
            'https://github.com/QwenLM/qwen-code',
            'https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0',
            'https://github.com/docker/mcp-gateway',
            'https://github.com/pingdotgg/t3code/releases/tag/v0.1.18',
            'https://grok.com/news/grok-bot-and-x',
            'https://grok.com/pricing',
            'https://huggingface.co/zai-org/GLM-5.4',
            'https://my.f5.com/manage/s/article/K000163962',
            'https://platform.claude.com/docs/en/models/opus-5-6/overview',
            'https://pydantic.dev/articles/pax-harness-1-0',
            'https://www.jetbrains.com/help/ai-assistant/switch-to-air.html',
            'https://www.linkedin.com/posts/minimax-ai_minimax-minimaxm4-activity-7540617463739305984-Nai6',
            'https://www.redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36',
            'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/',
            'https://github.com/vllm-project/vllm/releases/tag/v0.36.0',
            'https://prtimes.com/main/html/rd/p/000000142.000077879.html',
        }
        # Tech Radar status-review fixes, 1 January 2027.
        from test_issue207_source_inventory import RADAR_2027_01_01_URLS
        later_urls |= RADAR_2027_01_01_URLS
        # Tech Radar follow-up fixes, 1 January 2027 (Phoenix floor,
        # LeaderboardCoup condition rewrite).
        from test_issue207_source_inventory import RADAR_2027_01_01_FOLLOWUP_URLS
        later_urls |= RADAR_2027_01_01_FOLLOWUP_URLS
        prior = []
        for record in inv['references']:
            if record['url'] in NEW_URLS or record['url'] in later_urls:
                continue
            record = copy.deepcopy(record)
            if record['url'] == 'https://aws.amazon.com/about-aws/whats-new/2026/08/lambda-microvms-5-additional-regions/':
                record['files'] = [f for f in record['files'] if f != 'tech-scan-sandbox.html']
                record['claim_reviews'] = [r for r in record['claim_reviews'] if r.get('followup') != 'issue261']
                record['source_entries'] = [e for e in record['source_entries'] if e != {'file': 'tech-scan-sandbox.html', 'id': 'source-32'}]
            prior.append(record)
        # Prior-records digest re-pinned by the daily reference check on
        # 2 December 2026 (page-wide checked_on advance only), and again by
        # the targeted issue #218 source refresh on 3 December 2026, and
        # again by the daily reference check on 3 December 2026 (page-wide
        # checked_on advance only), and again by the issue #227 Tech Radar
        # fix on 4 December 2026 (Codex CLI 0.173.0 date corrected
        # 1 December to 2 December 2026 in the recorded claim), and again
        # for the 4 December 2026 weekly Tech Radar status review (four
        # versioned release URLs refreshed in place: google-adk, Promptfoo,
        # Entire CLI, Claude Code), and again for the same review (Codex
        # claim advanced from 0.173.0 to rust-v0.174.0, 4 December 2026,
        # GPT-6.2 Astra and Sol clause retained), and again
        # for the issue #230 addition on 5 December 2026 (two Greenlight
        # source records joined the current inventory for the AI-SDLC
        # overview, external enforcement). Re-pinned again by the daily
        # reference check on 5 December 2026 (page-wide checked_on
        # advance only). Re-pinned again by the daily
        # reference check on 6 December 2026 (page-wide checked_on
        # advance only). Re-pinned again for the issue #239 Tech Radar pass on
        # 6 December 2026 (32 primary source records appended; inherited
        # records and history unchanged). Re-pinned again by the daily
        # reference check on 7 December 2026 (page-wide checked_on advance only).
        # Re-pinned again by the daily reference check on 8 December 2026
        # (page-wide checked_on advance only). Re-pinned again for issues
        # #253/#255 on 8 December 2026: replacement records joined the
        # inventory, superseded citations moved to uncited_replacements,
        # seven radar version claims were refreshed, and ten Concepts
        # component-supply-chain citations were added or mapped.
        # Re-pinned again by the daily reference check on 9 December 2026
        # (page-wide checked_on advance only).
        # Re-pinned again by the daily reference check on 10 December 2026
        # (page-wide checked_on advance only).
        # Issue #257 updates the OpenAI catalogue and adds three Astra sources.
        # Re-pinned again on 13 December 2026 for the Lean Startup citation
        # replacement (archived copy; original TLS certificate expired), then
        # for the merge union retaining the legitimately published SpecBench record.
        # Re-pinned again on 14 December 2026 for the Tech Radar
        # status-review fixes (three status changes, security floors,
        # condition fixes and version refreshes; twelve new source records
        # 323-334, nine superseded pinned-release replacements, thirty-two
        # claim scopes refreshed; history unchanged). Re-pinned once more
        # after rebasing over PR #275 (Astra sources 320-322 retained;
        # radar sources renumbered 323-334).
        # Re-pinned again by the daily reference check on 14 December 2026
        # (page-wide checked_on advance only). Re-pinned again on 16 December
        # 2026 for the accumulated source-drift pass: replacement/genuinely new
        # citation URLs are excluded above, while inherited shared records and
        # revalidated archived evidence were refreshed; history is unchanged.
        # Re-pinned again by the daily reference check on 16 December 2026
        # (page-wide checked_on advance only). Re-pinned again by the
        # daily reference check on 17 December 2026 (page-wide checked_on
        # advance only).
        # Re-pinned again on 18 December 2026 for the Tech Radar
        # status-review fixes (Cline, Nitro Enclaves and OpenShell
        # Conditions flags, security and condition refreshes, 22
        # version/text mismatch fixes and 15-18 December version
        # refreshes; eighteen new source records 342-359, seven superseded
        # pinned-citation replacements and refreshed claim scopes;
        # history unchanged). Re-pinned again by the daily reference
        # check on 19 December 2026 (page-wide checked_on advance only).
        # Re-pinned again by the daily reference check on 21 December
        # 2026 (page-wide checked_on advance only). Re-pinned again by
        # the daily reference check on 22 December 2026 (page-wide
        # checked_on advance only). Re-pinned again by the daily
        # reference check on 23 December 2026 (page-wide checked_on
        # advance only). Re-pinned again by the daily reference
        # check on 24 December 2026 (page-wide checked_on advance
        # only). Re-pinned again by the daily reference check on
        # 27 December 2026 (page-wide checked_on advance only), including
        # the open-issue backlog pass with new/replacement URLs excluded.
        # Re-pinned again on 1 January 2027 for the Tech Radar
        # status-review fixes (Conditions-flag fixes, 44 version/text
        # mismatch fixes and 29 December 2026-1 January 2027 refreshes;
        # thirty-nine new source records 377-415, four superseded
        # pinned-citation replacements and refreshed claim scopes;
        # history unchanged).
        self.assertEqual(digest(prior), 'fbc1c4c4c1fcb0764a52f54f88f0c53d608693f5e2e87ae86a05e99627c1e47f')
        self.assertEqual(digest(inv['history']), '47f30277f2f44e8666a9853d886295e34289ec89064d532a3a918e8bcf58a9ab')
        p = inv['page_passes'][PAGE]
        self.assertEqual(p['checked_on'], '2026-12-31')
        self.assertIn('targeted', p['scope'].lower())
        self.assertIn('2 December 2026', p['scope'])
        self.assertIn('whole-page', p['scope'])


if __name__ == '__main__':
    unittest.main()
