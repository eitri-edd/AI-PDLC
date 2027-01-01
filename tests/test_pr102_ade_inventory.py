"""Offline contracts for PR 102's targeted ADE source follow-up."""
import copy
import hashlib
import json
from pathlib import Path
import unittest
from urllib.parse import urldefrag, urlsplit
from test_sources import Document

ROOT = Path(__file__).resolve().parents[1]

class ADEInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((ROOT / 'site/reference-checks.json').read_text())
        cls.by_url = {r['url']: r for r in cls.inventory['references']}

    def test_targeted_page_source_reviews_are_recorded(self):
        required = {
            ('concept.html', 'https://git-scm.com/docs/git-worktree'),
            ('concept.html', 'https://code.claude.com/docs/en/sandboxing'),
            ('tech-scan-agents.html', 'https://code.claude.com/docs/en/worktrees'),
            ('tech-scan-agents.html', 'https://code.claude.com/docs/en/sandboxing'),
        }
        reviews = self.inventory.get('pr102_targeted_followup', {}).get('reviews', [])
        self.assertEqual({(r['file'], r['url']) for r in reviews}, required)
        captures = {
            'https://git-scm.com/docs/git-worktree': ('https://git-scm.com/docs/git-worktree', 'a9c89ae3bf0f6ee142347a5b7b3eba46b1f0e9291c18a721c52b90e4fcc52f97'),
            'https://code.claude.com/docs/en/worktrees': ('https://code.claude.com/docs/en/worktrees.md', '66f5501dc74194bc0b5db1a4df1806394f66da5d473fa79cb2638379d74c9922'),
            'https://code.claude.com/docs/en/sandboxing': ('https://code.claude.com/docs/en/sandboxing.md', '2df1b27e787a5c7919c328a565ee08e5cb34a706d0b89e1390f70c39a915e447'),
        }
        for review in reviews:
            with self.subTest(review=review['url'], page=review['file']):
                self.assertEqual((review['capture_url'], review['capture_sha256']), captures[review['url']])
                self.assertTrue(review['evidence_excerpts'])
                self.assertTrue(review['limitation'])
                self.assertIn(review['file'], self.by_url[review['url']]['files'])
                self.assertIn(review['file'], {r['file'] for r in self.by_url[review['url']]['claim_reviews']})

    def test_current_href_census_and_target_source_entries(self):
        expected = {}
        for path in (ROOT / 'site/dist').rglob('*.html'):
            page = path.relative_to(ROOT / 'site/dist').as_posix()
            doc = Document(path.read_text())
            for node in doc.root.elements():
                for attribute in ('href', 'src'):
                    url = node.attrs.get(attribute, '')
                    if urlsplit(url).scheme in ('http', 'https'):
                        expected.setdefault(urldefrag(url)[0], set()).add(url)
        self.assertEqual(set(expected), set(self.by_url))
        self.assertEqual(self.inventory['current_unique_urls'], len(expected))
        self.assertEqual(self.inventory['current_unique_hrefs'], len(set().union(*expected.values())))
        for url, hrefs in expected.items():
            self.assertEqual(set(self.by_url[url]['hrefs']), hrefs, url)
        for url, page, source in [
            ('https://git-scm.com/docs/git-worktree', 'concept.html', 'source-46'),
            ('https://code.claude.com/docs/en/sandboxing', 'concept.html', 'source-47'),
            ('https://code.claude.com/docs/en/worktrees', 'tech-scan-agents.html', 'source-35'),
            ('https://code.claude.com/docs/en/sandboxing', 'tech-scan-agents.html', 'source-36'),
        ]:
            self.assertIn({'file': page, 'id': source}, self.by_url[url]['source_entries'])
            doc = Document((ROOT / 'site/dist' / page).read_text())
            entries = [n for n in doc.root.elements('li') if n.attrs.get('id') == source]
            self.assertEqual(len(entries), 1)
            self.assertIn(url, [n.attrs.get('href') for n in entries[0].elements('a')])

    def test_inherited_reviews_history_and_page_passes_preserved(self):
        new_urls = {'https://git-scm.com/docs/git-worktree', 'https://code.claude.com/docs/en/worktrees',
                    'https://orca.dev/docs/agents/supported',
                    'https://code.claude.com/docs/en/agent-view',
                    'https://www.conductor.build/announcement',
                    'https://www.conductor.build/changelog/0.93.0-conductor-is-joining-meta',
                    'https://www.conductor.build/changelog/0.94.2-conductor-is-back',
                    'https://platform.claude.com/docs/en/managed-agents/dreams',
                    'https://claude.com/resources/articles/new-in-claude-managed-agents',
                    'https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/'}
        # Later pages add their own pass, source and shared-link reviews; exclude
        # only those additions so inherited records stay pinned.
        later_pages = {'tech-scan-ai-workflows.html', 'tech-radar.html', 'concept-maturity.html',
                       'training-maintenance.html', 'agentic-development.html',
                       'agentic-development-overview.html', 'knowledge-factory.html'}
        # URLs that exist only for the AI workflows page are part of that page's
        # source pass, not the inherited inventory this digest pins.
        new_urls |= {r['url'] for r in self.inventory['references'] if set(r['files']) <= later_pages}
        new_urls |= {'https://github.com/eitri-edd/AI-PDLC/issues/60'}
        # Issue 122 adds only these four records; inherited records remain pinned.
        new_urls |= {
            'https://kiro.dev/docs/specs/correctness/',
            'https://www.anthropic.com/research/formal-verification',
            'https://www.microsoft.com/en-us/research/blog/formally-verifying-agent-written-full-stack-web-apps-with-pdd-kit/',
            'https://aws.amazon.com/blogs/migration-and-modernization/from-mainframes-to-microservices-specification-driven-mainframe-modernization-with-ai-agents/',
        }
        # PR 125 review: the OpenRouter completion release is cited from the
        # gateway page as well as the radar. Exclude it so the inherited digest
        # stays pinned to records that predate this pass.
        new_urls |= {
            'https://prtimes.jp/main/html/rd/p/000000142.000077879.html',
        }
        # Follow-up on the same PR: these URLs are newly cited from Sandbox,
        # Verification or Workflows, or were previously only on the radar.
        new_urls |= {
            'https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-microvms-x86-architecture/',
            'https://aws.amazon.com/about-aws/whats-new/2026/08/lambda-microvms-5-additional-regions/',
            'https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/codeguru-reviewer-availability-change.html',
            'https://docs.aws.amazon.com/codecatalyst/latest/userguide/migration.html',
            'https://github.com/Aider-AI/aider',
            'https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html',
            'https://github.com/SWE-agent/SWE-agent',
            'https://github.com/RooCodeInc/Roo-Code',
            'https://github.com/sweepai/sweep',
            'https://github.com/continuedev/continue',
            'https://github.com/cursor/plugins/blob/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/.cursor-plugin/plugin.json',
        }
        # Issue 136: the Concepts persistent-agent sources are a targeted
        # addition; the Devin Bots announcement's new Concepts review is
        # tagged followup 'issue136' and excluded below.
        new_urls |= {
            'https://docs.devin.ai/work-with-devin/bots',
            'https://openai.com/index/introducing-dots/',
            'https://learn.chatgpt.com/docs/dots',
            'https://docs.x.ai/grok-bot/computer-and-apps',
            'https://www.rickblalock.dev/scratch-notes/learnings-from-moving-my-grok-bots-to-devin-bots/',
        }
        # Issue 136 follow-up: persistent-agent types on Tech Scan agents and
        # the radar's persistent-agents category; new reviews carry followup 'issue136'.
        new_urls |= {
            'https://docs.x.ai/grok-bot/how-grok-bot-works',
            'https://docs.x.ai/grok-bot/approvals-security-and-privacy',
            'https://docs.x.ai/grok-bot/team-bots',
            'https://kiro.dev/docs/crew/',
        }
        # Issue 136 follow-up: Muse, Cue by Manus and OpenClaw sources.
        new_urls |= {
            'https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse',
            'https://muse.ai/blog/how-we-designed-muse',
            'https://muse.ai/',
            'https://manus.im/blog/introducing-manus-2-0',
            'https://help.manus.im/en/articles/17190150-what-is-new-in-manus-2-0',
            'https://apps.apple.com/us/app/cue-by-manus/id6808613358',
            'https://docs.openclaw.ai/gateway/security',
            'https://github.com/openclaw/openclaw',
            'https://github.com/nousresearch/hermes-agent',
            'https://hermes-agent.nousresearch.com/docs',
            'https://hermes-agent.nousresearch.com/docs/user-guide/security',
            'https://hermes-agent.nousresearch.com/open-source-ai-agent',
        }
        # Issue 161: the Concepts shared-knowledge sources are a targeted
        # addition; inherited records remain pinned.
        new_urls |= {
            'https://www.langchain.com/blog/knowledge-factory',
            'https://hex.tech/blog/knowledge-engine/',
            'https://deliverd.dev/blog/who-confirmed-what-your-agent-knows',
            'https://arxiv.org/abs/2510.04618',
            'https://learn.hex.tech/docs/hex-4-0/knowledge-engine',
            'https://romielwillautomate.dev/blog/langchain-knowledge-factory-curator-agent-2026-11-22',
            'https://dev.to/affineofficial/your-llm-wiki-should-collect-the-questions-it-cant-answer-i-wrote-a-gap-queue-for-that-5i0',
        }
        # Issue 181: the PRECEPT pre-print on the AI-SDLC page is a targeted
        # addition; inherited records remain pinned.
        new_urls |= {
            'https://arxiv.org/abs/2611.33519',
        }
        # Issue 230: the two AWS Greenlight sources on the AI-SDLC page are
        # targeted additions; inherited records remain pinned.
        new_urls |= {
            'https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates',
            'https://builder.aws.com/content/3MuNtz03mAm1nJTjE8ZNtcQapfv/aws-greenlight-iam-for-agents-aws-context-breaking-down-swamis-reinvent-keynote',
        }
        # Issue 185: the Entire CLI release-tag citation moved to v0.13.5;
        # the v0.13.4 record moved to uncited_replacements.
        new_urls |= {
            'https://github.com/entireio/cli/releases/tag/v0.13.5',
        }
        # Issue 192: the gVisor release-tag citation moved to
        # release-20261123.2; the release-20261123.1 record moved to
        # uncited_replacements.
        new_urls |= {
            'https://github.com/gvisor/gvisor/releases/tag/release-20261123.2',
        }
        # Issues 188/189: the Concepts action-approval, retry-reconciliation
        # and protect-the-workflow sources, the two Maturity incident sources
        # and the four Radar software-factories sources are targeted
        # additions; inherited records remain pinned.
        new_urls |= {
            'https://arxiv.org/abs/2610.21063',
            'https://microsoft.github.io/agent-governance-toolkit/adr/0030-action-bound-approval-protocol/',
            'https://docs.temporal.io/activity-definition',
            'https://arxiv.org/abs/2611.23353',
            'https://arxiv.org/abs/2611.31554',
            'https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU',
            'https://www.doist.dev/inside-doistbots-review-pipeline',
            'https://1password.com/blog/update-on-nov-2026-security-incident',
            'https://therecord.media/sap-Germany-cyberattack-github',
            'https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions',
            'https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions',
            'https://x.com/amix3k/status/2126620966612529395',
            'https://x.com/amix3k/status/2126944916873822608',
            'https://x.com/goncalossilva/status/2126689851890176338',
        }
        # Issue 199: the nine product-example sources cited from the radar and
        # the verification, gateway, sandbox and workflows-factories pages are
        # targeted additions; inherited records remain pinned.
        new_urls |= {
            'https://docs.sonarsource.com/sonarqube-server/quality-standards-administration/ai-code-assurance',
            'https://docs.sonarsource.com/sonarqube-server/instance-administration/ai-features/autodetect-ai-code',
            'https://goteleport.com/docs/machine-workload-identity/workload-identity/introduction/',
            'https://goteleport.com/docs/agentic-identity-framework/',
            'https://docs.cloud.google.com/security-command-center/docs/model-armor',
            'https://docs.cloud.google.com/model-armor/feature-availability-by-region',
            'https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-overview',
            'https://learn.microsoft.com/en-us/azure/container-apps/sessions',
            'https://support.atlassian.com/jira-software-cloud/docs/generate-code-from-a-work-item-in-jira/',
        }
        # Issues 217/218: replacement citations for fast-moving releases, moved
        # GitHub Blog content and the two refreshed Concepts model examples
        # are targeted additions; inherited records remain pinned.
        new_urls |= {
            'https://github.com/anthropics/claude-code/releases/tag/v2.1.335',
            'https://github.com/google-gemini/gemini-cli/releases/tag/v0.72.0',
            'https://github.com/gvisor/gvisor/releases/tag/release-20261130.0',
            'https://github.com/github/spec-kit/releases/tag/v1.4.7',
            'https://blog.github.com/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/',
            'https://blog.github.com/changelog/2025-09-25-copilot-coding-agent-is-now-generally-available/',
            'https://blog.github.com/changelog/2026-02-04-claude-and-codex-are-now-available-in-public-preview-on-github/',
            'https://blog.github.com/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/',
            'https://blog.github.com/changelog/2026-10-28-github-agentic-workflows-generally-available/',
            'https://developers.openai.com/api/docs/models/gpt-6.2-astra',
            'https://developers.openai.com/api/docs/models/gpt-6.2-sol',
        }
        # PR 223: the five re:Invent and Grok Build radar sources are targeted
        # additions; inherited records remain pinned.
        new_urls |= {
            'https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html',
            'https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html',
            'https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/',
            'https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-limitations.html',
            'https://grok.com/news/cursor-is-now-grok-build',
        }
        # Issue 239: the 32 primary Tech Radar sources added for red flags R1-R2,
        # category review, candidates C1-C13 and row updates R3-R6 are targeted
        # additions; inherited records remain pinned.
        new_urls |= {
            'https://github.com/BerriAI/litellm/security/advisories/GHSA-mr5r-2ffj-28wp',
            'https://pypi.org/project/litellm/',
            'https://apiiro.com/blog/malicious-mcp-servers-miou',
            'https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure',
            'https://labs.cloudsecurityalliance.org/research/csa-research-note-miou-mcp-server-pre-approval-execution-202/',
            'https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories',
            'https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/',
            'https://aws.amazon.com/about-aws/global-infrastructure/ai-factories/faqs/',
            'https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents',
            'https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/',
            'https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review',
            'https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/',
            'https://claude.com/changelog/manage-claude-platform-with-terraform',
            'https://registry.terraform.io/providers/anthropics/anthropic/latest/docs',
            'https://github.com/anthropics/terraform-provider-anthropic',
            'https://docs.mistral.ai/studio/agents/',
            'https://docs.mistral.ai/studio/agents/learn/where-it-runs/serve',
            'https://pydantic.dev/articles/pax-harness-beta',
            'https://pydantic.dev/docs/ai/pax/',
            'https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-g87v-g79r-whvj',
            'https://github.com/openai/openai-agents-python/releases',
            'https://grafana.com/blog/agento11y-open-source-safety-and-observability-for-local-coding-agents-by-grafana-labs/',
            'https://github.com/grafana/agento11y',
            'https://github.com/microsoft/mcp-gateway/releases',
            'https://github.com/ai-openshell/openshell',
            'https://www.honeycomb.io/blog/honeycomb-ai-sre-agents-generally-available',
            'https://www.traversal.com/blog/traversal-closes-the-outer-loop-of-the-sdlc-powering-reliability-end-to-end',
            'https://docs.devin.ai/security/security-bot',
            'https://redis.io/press/redis-expands-redis-iris-to-give-ai-agents-the-memory-context-and-messaging-they-need-to-get-to-production/',
            'https://github.com/NVIDIA/SkillEvaluator',
            'https://github.com/vercel-labs/skills',
            'https://oddguan.com/blog/comment-and-control-prompt-injection-credential-theft-claude-code-gemini-cli-github-copilot/',
            # Issue #253 documentation-move and version-supersession replacements.
            'https://docs.cloud.google.com/gemini/platform/name-changes',
            'https://docs.cloud.google.com/gemini/platform',
            'https://github.com/gvisor/gvisor/releases/tag/release-20261207.1',
            # Issue #255 Concepts component-supply-chain evidence.
            'https://x.com/i/article/2129600947257245696',
            'https://openattacks.ai/timeline/',
            'https://breachidents.com/incidents/termix-dec-2026-quant-server-skills-wallet-drain',
            'https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0',
            'https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3r4g-w7c3-fqrx',
            'https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-j4hr-p3xr-v32q',
            'https://arxiv.org/abs/2611.26553',
            'https://arxiv.org/abs/2601.10338',
        }
        new_urls |= {'https://ae.studio/research/notes/agent-secrets', 'https://www.anthropic.com/research/agents-judgment-calls', 'https://aistudio.google.com/docs/models/gemini-decision-1'}
        new_urls.add('https://arxiv.org/abs/2612.13254v1')
        new_urls.add('https://arxiv.org/abs/2612.22175v2')
        # Tech Radar status-review fixes, 14 December 2026: twelve new
        # source records (323-334, renumbered after PR #275 took 320-322)
        # and nine replacement pinned-release
        # records are targeted additions, excluded from the inherited
        # baseline; the nine superseded records left the inventory for
        # uncited_replacements and thirty-two inherited claim scopes were
        # refreshed, which advances both digests below.
        new_urls |= {
            'https://github.com/NousResearch/hermes-agent/releases',
            'https://thehackernews.com/2026/12/researchers-chain-four-gvisor-flaws-to.html',
            'https://github.com/vllm-project/vllm/security/advisories/GHSA-4fjg-j32f-7j47',
            'https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw',
            'https://github.com/pgvector/pgvector/issues/1036',
            'https://github.github.io/gh-aw/blog/2026-12-05-release-notes-v1-4-8/',
            'https://www.cve.org/CVERecord?id=CVE-2026-115726',
            'https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/',
            'https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/',
            'https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/',
            'https://github.com/ag2ai/ag2',
            'https://help.gitkraken.com/kepler/release-notes-current/',
            'https://pypi.org/project/google-adk/2.16.1/',
            'https://github.com/IBM/mcp-context-forge/releases/tag/v1.1.3',
            'https://github.com/gvisor/gvisor/releases/tag/release-20261207.3',
            'https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0',
            'https://github.com/aaif-goose/goose/releases/tag/v1.63.0',
            'https://github.com/github/spec-kit/releases/tag/v1.5.0',
            'https://github.com/entireio/cli/releases/tag/v0.13.7',
            'https://github.com/pingdotgg/t3code/releases/tag/v0.1.16',
            'https://github.com/anthropics/claude-code/releases/tag/v2.1.346',
        }
        # Accumulated source drift, 16 December 2026: replacement and genuinely
        # new citations are targeted additions; superseded records remain in
        # uncited_replacements rather than being deleted.
        new_urls |= {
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
            'https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/',
        }
        # Open-issue backlog pass, 27 December 2026: weekly-radar candidate
        # sources, drift replacements and evidence corrections are targeted
        # additions; superseded citations remain in uncited_replacements.
        new_urls |= {
            'https://claude.com/changelog/skills-from-mcp-servers-are-generally-available',
            'https://docs.aws.amazon.com/codebuild/latest/userguide/lambda-microvm.html',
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
            'https://huggingface.co/zai-org/GLM-5.4',
            'https://my.f5.com/manage/s/article/K000163962',
            'https://platform.claude.com/docs/en/models/opus-5-6/overview',
            'https://pydantic.dev/articles/pax-harness-1-0',
            'https://www.jetbrains.com/help/ai-assistant/switch-to-air.html',
            'https://www.linkedin.com/posts/minimax-ai_minimax-minimaxm4-activity-7540617463739305984-Nai6',
            'https://www.redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36',
            # Cursor/xAI rebrand canonical moves.
            'https://docs.grok.com/build/agents-window/cloud-agent',
            'https://docs.grok.com/developers/models',
            'https://docs.grok.com/grok-bot/approvals-security-and-privacy',
            'https://docs.grok.com/grok-bot/computer-and-apps',
            'https://docs.grok.com/grok-bot/how-grok-bot-works',
            'https://docs.grok.com/grok-bot/team-bots',
            'https://grok.com/news/grok-bot-and-x',
            'https://grok.com/pricing',
            'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/',
            'https://github.com/vllm-project/vllm/releases/tag/v0.36.0',
            'https://prtimes.com/main/html/rd/p/000000142.000077879.html',
        }
        baseline = {'page_passes': {k: v for k, v in self.inventory['page_passes'].items() if k not in later_pages},
                    'history': self.inventory['history'],
                    'reviews': {r['url']: [v for v in r['claim_reviews']
                                           if v.get('followup') not in {'pr102', 'issue136'} and v.get('file') not in later_pages]
                                for r in self.inventory['references'] if r['url'] not in new_urls}}
        sandbox_pass = copy.deepcopy(baseline['page_passes']['tech-scan-sandbox.html'])
        sandbox_pass['scope'] = sandbox_pass['scope'].replace(' A targeted issue #261 re-check on 27 December 2026 added the Lambda MicroVMs Singapore availability source.', '')
        sandbox_pass['source_entries'] -= 1
        sandbox_pass['unique_fetch_destinations'] -= 1
        baseline['page_passes']['tech-scan-sandbox.html'] = sandbox_pass
        # Issue 188: the Builders' Library retry guidance is newly cited from
        # concept.html; keep the inherited product-implementation review pinned.
        baseline['reviews']['https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/'] = [
            v for v in baseline['reviews']['https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/']
            if v.get('file') != 'concept.html']
        baseline['reviews']['https://orca.dev/docs/model/worktrees'] = [v for v in baseline['reviews']['https://orca.dev/docs/model/worktrees'] if v.get('followup') != 'ade-tech-scan']
        # The 16 December drift pass maps the already inherited Strands README
        # to tech-scan-models.html. Remove only that later per-page review so
        # the shared inherited record stays pinned.
        baseline['reviews']['https://raw.githubusercontent.com/strands-labs/strands-decider/main/README.md'] = [
            v for v in baseline['reviews']['https://raw.githubusercontent.com/strands-labs/strands-decider/main/README.md']
            if v.get('file') != 'tech-scan-models.html']
        digest = hashlib.sha256(json.dumps(baseline, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        # Digests advanced by the daily reference check on 28 November 2026,
        # which legitimately advances page_passes dates and per-entry
        # checked_on/http_status/final_url/method. (Previously advanced
        # on 26 November 2026 for the same reason.) The reviews digest also
        # moved on 22 November 2026 when the Lambda MicroVMs x86 date and the
        # CodeGuru Reviewer wording were corrected on the cited pages, and
        # again on 29 November 2026 with the issue #192 fix (deleted Postman
        # issue replaced by Notebookcheck + DEV Community sources), and again
        # on 30 November 2026 with the daily reference check, and again on
        # 2 December 2026 with the daily reference check, and again on
        # 3 December 2026 with the daily reference check, and again on
        # 5 December 2026 with the daily reference check, and again on
        # 6 December 2026 with the daily reference check, and again on
        # 7 December 2026 with the daily reference check, and again on
        # 8 December 2026 with the daily reference check, and again on
        # 9 December 2026 with the daily reference check, and again on
        # 10 December 2026 with the daily reference check, and again on
        # 13 December 2026 for the Lean Startup citation replacement
        # (archived copy; original TLS certificate expired).
        # Issue 133 review: targeted market-research additions advance the
        # inherited digests for gateway, harness, agents, workflows and sandbox sources.
        # Issue 131 review: targeted discovery-evidence additions advance the
        # inherited digest for product-discovery sources.
        # Issue 137 fix: the KEV LiteLLM count moves from three to four
        # (CVE-2026-40217 added 18 November 2026), so the two KEV
        # claim_reviews scope strings advance the reviews digest.
        # Then advanced again on 24 November 2026, after the daily reference
        # check above, by the EDS workflow refactor. Archive: eds-path-to-production, eds-team-context
        # and eds-skills-catalogue moved to site/archive/. Their page passes and
        # per-page reviews leave the inventory (recorded under archived_pages),
        # which advances both digests without changing any other record.
        # Also on 24 November 2026: the guide navigation Training entry moved
        # to training-maintenance.html, so the self-paced course URL keeps
        # only its three EDS page reviews (removed reviews are recorded under
        # training_nav_repoint).
        # Also on 24 November 2026: eds-developer-harness.html moved to the Eitri
        # v1.0 six-stage cycle. Its page pass and per-page reviews changed and
        # citations for retired tools left the page (recorded under
        # developer_harness_v1_redesign); no other page's records changed.
        # Issue 183/185 pass on 28 November 2026: the Continue repository review
        # (pushed date) and the workflows-factories page pass scope advance the
        # reviews digest; all other refreshed records are radar-only URLs.
        # Issues 188/189 pass on 29 November 2026: the concept.html page pass
        # scope and entry/destination counts advance the reviews digest.
        # Issue 197 pass on 30 November 2026: the Harness context source gains
        # an agentic-development mapping and the daily reference check advances
        # the reviews digest.
        # Issue 199 pass on 30 November 2026: the verification, gateway,
        # sandbox and workflows-factories page pass scopes and
        # entry/destination counts advance the reviews digest.
        # Issues 217/218 pass on 3 December 2026: the concept page-pass scope and
        # the replacement of its two inherited OpenAI model citations advance
        # this digest; the page-wide checked_on date remains the 2 December
        # full check, and replacement URLs are excluded above rather than
        # merged into the inherited review baseline. Issue #255 on
        # 8 December 2026 extends the Concepts page-pass scope for the
        # component-supply-chain guidance and advances this digest.
        # Advanced again on 14 December 2026 by the Tech Radar
        # status-review fixes: nine superseded pinned-release records
        # left the inherited baseline for uncited_replacements,
        # thirty-two inherited claim scopes were refreshed, and the
        # tech-radar page-pass scope gained the targeted-pass sentence.
        # Advanced again by the daily reference check on 14 December 2026
        # (page-wide checked_on advance only). Advanced again on 16 December
        # 2026 by the accumulated source-drift pass: replacement/genuinely new
        # citation URLs are excluded above, while shared non-radar records,
        # revalidated archived evidence and the gateway/agents/models page
        # passes advance the inherited baseline.
        # Advanced again by the daily reference check on 16 December 2026
        # (page-wide checked_on advance only). Advanced again by the
        # daily reference check on 17 December 2026 (page-wide checked_on
        # advance only). Advanced again by the daily reference check on
        # 19 December 2026 (page-wide checked_on advance only). Advanced
        # again by the daily reference check on 21 December 2026
        # (page-wide checked_on advance only). Advanced again by the
        # daily reference check on 22 December 2026 (page-wide
        # checked_on advance only). Advanced again by the daily
        # reference check on 23 December 2026 (page-wide checked_on
        # advance only). Advanced again by the daily reference
        # check on 24 December 2026 (page-wide checked_on advance
        # only). Advanced again by the daily reference check on
        # 25 December 2026 (page-wide checked_on advance only). Advanced
        # again by the daily reference check on 27 December 2026 and by
        # the open-issue backlog pass (new/replacement URLs excluded above).
        self.assertEqual(digest, '70327428237457aeb7409cf5a104f14086afc7bc1ca0c2fcb997ad3a812844b4')
        # Compare inherited retrieval metadata and source mappings to a digest
        # of the PR's original inventory. New page mappings are excluded only
        # from the one inherited URL to which this follow-up adds entries.
        fields = ('checked_on', 'result', 'http_status', 'final_url', 'method', 'source_entries', 'evidence_digests')
        metadata = {r['url']: {k: copy.deepcopy(r[k]) for k in fields if k in r}
                    for r in self.inventory['references'] if r['url'] not in new_urls}
        for entry in metadata.values():
            if 'source_entries' in entry:
                entry['source_entries'] = [e for e in entry['source_entries'] if e.get('file') not in {'tech-radar.html', 'knowledge-factory.html'}]
        sandbox = metadata['https://code.claude.com/docs/en/sandboxing']
        for entry in ({'file': 'concept.html', 'id': 'source-47'},
                      {'file': 'tech-scan-agents.html', 'id': 'source-36'}):
            sandbox['source_entries'].remove(entry)
        metadata['https://orca.dev/docs/model/worktrees']['source_entries'].remove(
            {'file': 'tech-scan-agents.html', 'id': 'source-37'})
        metadata['https://devin.ai/blog/introducing-devin-bots']['source_entries'].remove(
            {'file': 'concept.html', 'id': 'source-48'})
        # The maturity follow-up adds one mapping to an inherited DORA source;
        # remove only that mapping when projecting the historical metadata.
        metadata['https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model']['source_entries'].remove(
            {'file': 'concept-maturity.html', 'id': 'source-5'})
        # Issue 188 adds one mapping to the inherited Builders' Library
        # source; remove only that mapping for the projection.
        metadata['https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/']['source_entries'].remove(
            {'file': 'concept.html', 'id': 'source-63'})
        # Issue 197 adds one mapping to the inherited Harness context source;
        # remove only that mapping for the projection. git-worktree is already
        # excluded through new_urls.
        metadata['https://www.harness.io/blog/why-ai-coding-agents-lose-context-after-pr']['source_entries'].remove(
            {'file': 'agentic-development.html', 'id': 'source-1'})
        # The new overview adds one mapping to this inherited source only.
        metadata['https://www.anthropic.com/research/building-effective-agents']['source_entries'].remove(
            {'file': 'agentic-development-overview.html', 'id': 'source-1'})
        # The same 16 December drift pass adds only this per-page mapping to
        # the already inherited Strands README; remove it for the projection.
        metadata['https://raw.githubusercontent.com/strands-labs/strands-decider/main/README.md']['source_entries'].remove(
            {'file': 'tech-scan-models.html', 'id': 'source-12'})
        actual = hashlib.sha256(json.dumps(metadata, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        # Advanced by the 24 November 2026 archive and developer harness
        # redesign; see the notes above. Advanced again by the daily
        # reference check on 25 November 2026 (page_passes dates and
        # per-entry checked_on/method), and again on 26 November 2026
        # for the same reason, and again on 28 November 2026. Both
        # digests moved again on 29 November 2026 with the issue #192
        # fix: the deleted Postman GitHub issue left the inventory and
        # the Notebookcheck + DEV Community replacements joined it, and
        # again on 30 November 2026 with the daily reference check, and
        # again on 2 December 2026 with the daily reference check, and
        # again on 3 December 2026 with the daily reference check, and
        # again on 5 December 2026 with the daily reference check, and again on
        # 6 December 2026 with the daily reference check, and again on
        # 7 December 2026 with the daily reference check, and again on
        # 8 December 2026 with the daily reference check, and again on
        # 9 December 2026 with the daily reference check, and again on
        # 10 December 2026 with the daily reference check, and again on
        # 13 December 2026 for the Lean Startup citation replacement
        # (archived copy; original TLS certificate expired), and again on
        # 14 December 2026 with the daily reference check.
        # Issues 217/218 pass on 3 December 2026: the two inherited OpenAI model
        # documentation URLs moved to uncited_replacements when the Concepts
        # examples advanced to GPT-6.2, so this metadata digest advances. The
        # new replacement URLs are excluded above. Advanced again on
        # 16 December 2026 by the accumulated source-drift pass: retrieval
        # metadata and evidence captures for inherited non-radar sources were
        # refreshed; the new Tech Scan models mapping on the inherited Strands
        # README is excluded above rather than merged into the projection.
        # Advanced again by the daily reference check on 16 December 2026
        # (page-wide checked_on advance only). Advanced again by the
        # daily reference check on 17 December 2026 (page-wide checked_on
        # advance only). Advanced again by the daily reference check on
        # 19 December 2026 (page-wide checked_on advance only). Advanced
        # again by the daily reference check on 21 December 2026
        # (page-wide checked_on advance only). Advanced again by the
        # daily reference check on 22 December 2026 (page-wide
        # checked_on advance only). Advanced again by the daily
        # reference check on 23 December 2026 (page-wide checked_on
        # advance only). Advanced again by the daily reference
        # check on 24 December 2026 (page-wide checked_on advance
        # only). Advanced again by the daily reference check on
        # 25 December 2026 (page-wide checked_on advance only). Advanced
        # again by the daily reference check on 27 December 2026 and the
        # open-issue backlog evidence refresh. Advanced again on
        # 1 January 2027 by the Tech Radar status-review fixes: refreshed
        # claim scopes and checked dates on inherited radar sources.
        self.assertEqual(actual, '3537d30a3a5046efabe084c438db476326a72304c577a1724183b684cd2f0cdc')

    def test_misidentified_issue101_review_scopes_match_source_entries(self):
        for url, source_id in [('https://x.com/aparnadhinak/status/2109040646627721384', 'source-41'), ('https://claude.com/resources/articles/auto-mode-default-in-claude-code', 'source-42')]:
            record = self.by_url[url]
            self.assertIn({'file': 'concept.html', 'id': source_id}, record['source_entries'])
            self.assertIn('('+source_id+')', record['claim_reviews'][0]['scope'])

class ADEInventoryMutationTests(ADEInventoryTests):
    def mutated_validator(self, method):
        case = ADEInventoryTests(method)
        case.inventory = copy.deepcopy(self.inventory)
        case.by_url = {r['url']: r for r in case.inventory['references']}
        return case

    def test_rejects_wrong_unique_url_census(self):
        case = self.mutated_validator('test_current_href_census_and_target_source_entries')
        case.inventory['current_unique_urls'] += 1
        with self.assertRaises(AssertionError):
            case.test_current_href_census_and_target_source_entries()

    def test_rejects_fake_capture_digest(self):
        case = self.mutated_validator('test_targeted_page_source_reviews_are_recorded')
        case.inventory['pr102_targeted_followup']['reviews'][0]['capture_sha256'] = '0' * 64
        with self.assertRaises(AssertionError):
            case.test_targeted_page_source_reviews_are_recorded()

    def test_rejects_removed_inherited_source_entries(self):
        case = self.mutated_validator('test_inherited_reviews_history_and_page_passes_preserved')
        record = next(r for r in case.inventory['references'] if r.get('source_entries'))
        del record['source_entries']
        with self.assertRaises(AssertionError):
            case.test_inherited_reviews_history_and_page_passes_preserved()

if __name__ == '__main__':
    unittest.main()
