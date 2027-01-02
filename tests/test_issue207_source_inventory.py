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


DRIFT_2026_12_16_URLS = {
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

BACKLOG_2026_12_27_URLS = {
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

RADAR_2027_01_01_URLS = {
    'https://github.com/ag2ai/ag2/security/advisories/GHSA-jffg-pp8h-952r',
    'https://github.com/langfuse/langfuse/security/advisories/GHSA-5mpv-cwg9-33cp',
    'https://www.getreadyforagents.com/agentfailures',
    'https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html',
    'https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE',
    'https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3-2-flash.html',
    'https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE',
    'https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE',
    'https://www.notebookcheck.net/Anthropic-mandates-30-day-data-retention-on-Claude-Opus-5-6-even-for-ZDR-customers.1486906.0.html',
    'https://openai.com/index/introducing-gpt-6-2-cyber/',
    'https://axorail.com/tools/mem0/',
    'https://beyondthe.news/dossiers/stripe-reportedly-agrees-to-buy-openrouter',
    'https://servernewshub.com/aws-aurora-postgresql-18-7-17-12-december-2026/',
    'https://aitooltier.com/tools/langgraph',
    'https://docs.factory.com/changelog/release-notes',
    'https://grok.com/product/changelog',
    'https://github.com/github/copilot-cli/releases/tag/v1.0.129',
    'https://plugins.jetbrains.com/plugin/26104-junie-the-ai-coding-agent-by-jetbrains/versions/stable/1033617',
    'https://github.com/ollama/ollama/releases',
    'https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-pq-tls-checks/',
    'https://github.com/argoproj/argo-rollouts/issues/5330',
    'https://github.com/microsoft/apm/releases',
    'https://plugolis.com/servers/context7/',
    'https://packagetrack.dev/npm/ai',
    'https://github.com/addyosmani/agent-skills/commit/abeb209c43eb9fff62ab078d48c16d8d11d6257c',
    'https://github.com/garrytan/gstack/commit/1ec93813b05036cc3e3d9121818985d8acf0cbfd',
    'https://raw.githubusercontent.com/kirodotdev/KiroCrew/master/CHANGELOG.md',
    'https://grok.com/product/bot/changelog',
    'https://help.cue.im/en/articles/18457300-how-can-i-sign-up-or-sign-in-to-cue',
    'https://tesseract.dev/reports/coding-agents/openclaw/',
    'https://tesseract.dev/reports/coding-agents/hermes-agent/',
    'https://github.com/leinardi/ai-code-review/issues/55',
    'https://tesseract.dev/reports/coding-agents/antigravity-cli/',
    'https://opencode.ai/changelog',
    'https://axorail.com/tools/graphiti/',
    'https://techcommunity.microsoft.com/blog/agent-365-blog/how-microsoft-agent-365-brings-third-party-agents-into-view/4582058',
    'https://help.openai.com/en/articles/20001641-pricing-and-billing-for-dots-in-chatgpt-enterprise',
    'https://newreleases.io/project/github/traycerai/traycer/release/host-v2.0.0',
    'https://verificationtools.app/tools/stryker-js',
    'https://github.com/QwenLM/qwen-code/releases/tag/v0.36.0',
    'https://e2b.dev/product-updates',
    'https://github.com/gvisor/gvisor/releases/tag/release-20261231.0',
    'https://github.com/Fission-AI/OpenSpec/releases/tag/v2.5.0',
}

RADAR_2027_01_01_FOLLOWUP_URLS = {
    'https://github.com/Arize-ai/phoenix/security/advisories/GHSA-4fr3-cj6w-hcw9',
    'https://www.cve.org/CVERecord?id=CVE-2026-157865',
    'https://github.com/Arize-ai/phoenix/security/advisories/GHSA-v23v-388x-r946',
    'https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/',
    'https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh',
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def inherited_records_valid(inventory):
    # Remove only issue 210 page additions before comparing the issue 207
    # snapshot; retain every earlier field, including empty lists and history.
    old = []
    for record in inventory['references']:
        if record['url'] == 'https://arxiv.org/abs/2612.22175v2':  # Added for issue 286.
            continue
        if record['url'] in SOURCES.values() or record['url'] in DRIFT_2026_12_16_URLS or record['url'] in BACKLOG_2026_12_27_URLS or record['url'] in RADAR_2027_01_01_URLS or record['url'] in RADAR_2027_01_01_FOLLOWUP_URLS or record['url'] in {'https://ae.studio/research/notes/agent-secrets', 'https://www.anthropic.com/research/agents-judgment-calls', 'https://aistudio.google.com/docs/models/gemini-decision-1', 'https://arxiv.org/abs/2612.13254v1'} or set(record['files']) == {'knowledge-factory.html'}:
            continue
        record = copy.deepcopy(record)
        record['files'] = [f for f in record['files'] if f != 'knowledge-factory.html']
        if 'claim_reviews' in record:
            record['claim_reviews'] = [r for r in record['claim_reviews'] if r.get('file') != 'knowledge-factory.html']
        if 'source_entries' in record:
            record['source_entries'] = [e for e in record['source_entries'] if e.get('file') != 'knowledge-factory.html']
        if record['url'] == 'https://aws.amazon.com/about-aws/whats-new/2026/08/lambda-microvms-5-additional-regions/':
            record['files'] = [f for f in record['files'] if f != 'tech-scan-sandbox.html']
            record['claim_reviews'] = [r for r in record['claim_reviews'] if r.get('followup') != 'issue261']
            record['source_entries'] = [e for e in record['source_entries'] if e != {'file': 'tech-scan-sandbox.html', 'id': 'source-32'}]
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
    # uncited_replacements unchanged). Re-pinned again on 16 December 2026
    # for the accumulated source-drift pass: the 21 replacement or genuinely
    # new citation URLs are excluded above, inherited shared records were
    # refreshed for the corrected Cue/dots/Strands/Langfuse/gateway claims,
    # superseded records were appended to uncited_replacements, and history
    # is unchanged.
    # Re-pinned again by the daily reference check on 16 December 2026
    # (page-wide checked_on advance only). Re-pinned again by the
    # daily reference check on 17 December 2026
    # (page-wide checked_on advance only).
    # Re-pinned again on 18 December 2026 for the Tech Radar status-review
    # fixes: the Cline Conditions flag after the Replit acquisition, Nitro
    # Enclaves and OpenShell Conditions flags, security and condition
    # refreshes, 22 version/text mismatch fixes and 15-18 December version
    # refreshes re-verified live on 18 December 2026; eighteen new source
    # records (342-359) joined the inventory, the Kong AI Gateway changelog
    # record gained the tech-radar source-360 mapping, seven superseded
    # pinned citations moved to uncited_replacements with replacement
    # records updated in place, and the refreshed claim scopes were
    # recorded; history is unchanged. Re-pinned again by the daily
    # reference check on 19 December 2026 (page-wide checked_on
    # advance only). Re-pinned again by the daily reference check on
    # 21 December 2026 (page-wide checked_on advance only). Re-pinned
    # again by the daily reference check on 22 December 2026
    # (page-wide checked_on advance only). Re-pinned again by the
    # daily reference check on 23 December 2026 (page-wide
    # checked_on advance only). Re-pinned again by the daily
    # reference check on 24 December 2026 (page-wide checked_on
    # advance only). Re-pinned again by the daily reference
    # check on 27 December 2026 (page-wide checked_on advance
    # only). Re-pinned for the 27 December 2026 open-issue backlog pass;
    # its new and replacement URLs are excluded above, while six
    # superseded citations, eight rebrand moves and the PRTimes canonical
    # move entered uncited_replacements; shared Unkey/Agent Framework,
    # Todoist, Gemini, ContextForge and related evidence records were
    # refreshed for the remaining findings.
    # Re-pinned again on 1 January 2027 for the Tech Radar status-review
    # fixes: no status-label changes, Conditions-flag fixes, 44
    # version/text mismatch fixes and 29 December 2026-1 January 2027
    # refreshes; thirty-nine new source records (377-415) joined the
    # inventory (excluded above), four superseded pinned citations
    # moved to uncited_replacements with replacement records updated
    # in place, and the refreshed claim scopes were recorded; history
    # is unchanged.
    return (digest(old) == 'aa089515ecaabea6e39dfbb652b785ec802de5e7c191455c1cbc124cadbb2f63'
            and digest(inventory['history']) == '47f30277f2f44e8666a9853d886295e34289ec89064d532a3a918e8bcf58a9ab'
            and digest(inventory['uncited_replacements']) == '92c1f98e9a507363dd37ad03e0033c3f90a62fea331ba30731bd93935346e9bb')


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
        self.assertEqual(p['checked_on'], '2027-01-02')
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
