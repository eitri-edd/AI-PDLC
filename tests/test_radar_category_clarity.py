"""Reader-facing category introductions and the inventory they precede."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import re
import unittest

PAGE = Path(__file__).resolve().parents[1] / 'site/dist/tech-radar.html'
CATEGORIES = {
    'models-access': ('Models and model access', 52),
    'gateways': ('AI gateways and routing', 18),
    'context-memory': ('Context and memory', 10),
    'harness-frameworks': ('Harness and agent frameworks', 16),
    'observability': ('Observability', 3),
    'agentic-development-environments': ('Agentic development environments', 9),
    'persistent-agents': ('Persistent agents', 10),
    'verification': ('Verification', 13),
    'sandbox': ('Sandbox and execution', 13),
    'software-factories': ('Software factories', 16),
    'delivery': ('Delivery and operations', 8),
    'skill-packs': ('AI workflow skill packs', 14),
}

# Snapshot parsed tables separately from the changing introductory prose.
# All nine product tables below moved when the issue #183/#185 targeted pass
# refreshed 20 stale version cells on 28 November 2026. Seven categories
# moved again when the issue #192 pass refreshed 9 stale version cells and
# one release-tag citation on 29 November 2026. All eleven pinned categories
# moved again when the full product refresh updated 25 stale version cells
# on 1 December 2026. Nine categories moved again when the targeted
# issue #218 pass refreshed 24 version/availability cells on 3 December 2026;
# context-memory and delivery were unchanged.
# All eleven categories moved again when the 4 December 2026 weekly Tech Radar
# status review applied 1 status change, 13 version corrections and 25 version
# refreshes.
# Issue #239 (6 December 2026) updated ten existing categories (leaving
# agentic-development-environments untouched) and split Observability out of
# Harness and agent frameworks: red flags R1 (LiteLLM GHSA-mr5r-2ffj-28wp) and
# R2 (MIOU MCP server sourcing), AI code review sub-group under Verification,
# widened Delivery and operations, candidates C1-C13, and row updates R3-R6.
# Issue #253 (8 December 2026) refreshed the affected version rows. The
# models-access product count is corrected from a stale 49 to the actual 51;
# no product rows were added in that pass.
# All twelve categories moved again on 14 December 2026 when the Tech
# Radar status-review fixes applied the 11 December 2026 review: three
# Emerging-to-Available status changes (Redis Iris, Hermes Agent,
# Vercel Labs skills CLI; Amazon Ergo and Devin Bots stay Emerging),
# security floors (gVisor, vLLM, Pydantic AI Harness, GitHub Agentic
# Workflows), condition fixes, and version refreshes re-verified live
# on 14 December 2026. No product rows were added or removed.
# Eight categories moved once more when the fixes were rebased over
# PR #275: the new radar sources were renumbered 323-334 (Astra took
# 320-322) and the two table-date captions kept the 'unless the row
# gives a later date' qualifier; gateways, observability, delivery
# and skill-packs were unchanged by the rebase.
# All twelve categories moved again on 16 December 2026 for the accumulated
# source-drift pass: live version/status/condition refreshes, the Cue and
# Strands naming corrections, OpenCode and Kong security conditions, and
# Bedrock Managed Agents capability drift, corrected dots plan availability,
# Microsoft Agent Framework pinning wording and the SonarQube LTA/release-stream
# distinction. Every table caption now keeps the "unless the row gives a
# later date" qualifier because this targeted pass post-dates the 14 December
# full status review.
# All twelve categories moved again on 18 December 2026 when the Tech
# Radar status-review fixes applied the 18 December 2026 review: the Cline
# Conditions flag after the Replit acquisition, Nitro Enclaves and
# OpenShell Conditions flags, security and condition refreshes, 22
# version/text mismatch fixes and 15-18 December version refreshes
# re-verified live on 18 December 2026. No product rows were added or
# removed; sources 342-360 were added to the Sources list.
# Eleven categories moved again on 27 December 2026 for the open-issue
# backlog pass: Qwen Code joined models-access, F5 AI Guardrails/AI Red Team
# and Red Hat AI 3.6 joined gateways, and live drift/security corrections
# refreshed the other affected rows; the same pass applied the Cursor/xAI canonical move and naming correction; a follow-up completed the Gemini Helium, vLLM, ContextForge and Devin Bot corrections. Delivery and operations was unchanged.
# All twelve categories moved again on 1 January 2027 when the Tech
# Radar status-review fixes applied the 1 January 2027 review: no
# status-label changes, Conditions-flag fixes (Docker MCP Gateway
# loses the flag; AG2, Langfuse, Muse, GLM, Kimi, Mistral Large 4,
# Envoy and LangGraph gain it), 44 version/text mismatch fixes and
# 29 December 2026-1 January 2027 refreshes. No product rows were
# added or removed; sources 377-415 were added to the Sources list.
# Observability and skill-packs moved again on 1 January 2027 for the
# follow-up pass: the Arize Phoenix security floor (23.1.0 or later,
# CVE-2026-157865 mitigation, evals/client SDK floors) and the Vercel
# Labs skills CLI LeaderboardCoup condition rewrite. No product rows
# were added or removed; sources 416-420 were added to the Sources list.
TABLE_DIGESTS = {
    # Moved when the Hermes Agent release date was corrected 23 Nov to
    # 24 Nov 2026 (issue #179, 27 November 2026). Moved again when the
    # OpenClaw version cell was refreshed (issue #192, 29 November 2026).
    # Moved again when the full product refresh updated the OpenClaw
    # version cell to v2026.11.13 (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (Devin Security Bot update R5, 6 Dec 2026).
    'persistent-agents': '240391f3dc51eeff1c95064d757afdee0ba1f2f94da7d1dd27c883c15c768d2a',
    # Moved when Models and model access split into LLM model, coding tool,
    # provider and decision-model tables (20 November 2026).
    # Moved again when the Antigravity Carbon tier was corrected from
    # Ultra-only to paid Pro, Ultra and Enterprise (issue #179,
    # 27 November 2026). Moved again when the full product refresh updated
    # the Claude Code, Kiro CLI, Droid and Copilot CLI version cells
    # (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (C1 AWS AI Factories, C5 Pydantic Pax, 6 Dec 2026).
    # Issue #257 updates GPT and OpenAI API for Astra and clarifies the two table dates.
    'models-access': 'ac7df405df711ef24bf3d24a7eca4167fe06a707eeca55865654144038b643a2',
    # Moved when Teleport Machine & Workload Identity and Google Cloud Model
    # Armor rows were added (issue #199, 30 November 2026). Moved again when
    # the agentgateway version cell was refreshed to v1.8.0
    # (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (R1 LiteLLM GHSA-mr5r-2ffj-28wp, R2 Docker MCP
    # Gateway sourcing condition, C9 Microsoft MCP Gateway, 6 Dec 2026).
    'gateways': '2878096202267fa03ba278c1e51e103a40d8368ab01a2db2d1752045baad9bcb',
    # Moved when the Context7 version cell was refreshed to 4.9.2
    # (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (C11 Redis Iris Context Gateway and Agent Memory, 6 Dec 2026).
    'context-memory': '449037fe1fd5ce13b9951ca675a55196e69898717b44c9d3a5c1c4b1a58f3b4c',
    # Moved when the Microsoft Agent Framework row gained its pin condition (issue #133).
    # Moved again when the AI SDK, OpenAI Agents SDK, CrewAI and Claude Agent
    # SDK version cells were refreshed (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (Langfuse/Phoenix split to Observability, R3 OpenAI
    # Agents SDK 1.0 alpha, R4 Pydantic AI Harness condition, C3 Anthropic Terraform
    # provider, C4 Mistral Managed Agents, 6 Dec 2026).
    'harness-frameworks': '4c4d649a59ca8a426d032cdc233db64b1597bb2a2dc4f5eaa720059b6f1795ce',
    # Added for issue #239 (6 December 2026): split out of Harness and agent
    # frameworks with Langfuse, Arize Phoenix and C6 Grafana agento11y.
    # Moved again for the 1 January 2027 follow-up (Arize Phoenix security
    # floor and CVE-2026-157865 mitigation).
    'observability': '4871a42acec32e5d0599994c534be01467f087356e170ecc6bd7d7ed0ae607ce',
    # Moved when eight ADE products were added (Orca, T3 Code, Paradev, Paseo,
    # Orchestrator, Traycer, OpenChamber, Kepler) on 25 November 2026.
    # Moved again when the Orca, Paradev, Paseo, OpenChamber and Kepler
    # version cells were refreshed (issue-radar-refresh, 1 December 2026).
    # Moved again when the issue #227 fix corrected the Paradev
    # cloud-workspaces condition (4 December 2026).
    # Moved again when the issue #233 fix corrected the Paradev
    # cloud-workspaces GA date from 19 Nov to 8 Nov 2026 (5 December 2026).
    'agentic-development-environments': 'c02c659cf045c2752599dd42c1e355b260d162d9c99a8349c307c2f99f40c6c7',
    # Moved when the SonarQube Server row was added (issue #199, 30 November 2026).
    # Moved again when the Cisco MCP Scanner and Apache DevLake version cells
    # were refreshed (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (AI code review sub-group with C2 GitHub Copilot
    # code review, 6 Dec 2026).
    'verification': '0dac94404ad74922b1f19d082be5b317dde83661d692baf03110b96a3f65117f',
    # Moved when the Azure Container Apps Sandboxes and Dynamic Sessions row
    # was added (issue #199, 30 November 2026). Moved again when the E2B and
    # Modal version cells were refreshed (issue-radar-refresh, 1 December 2026).
    # Moved again when the issue #227 fix changed the Azure Container Apps
    # Sandboxes and Dynamic Sessions status from Emerging to Available
    # (4 December 2026).
    # Moved again for issue #239 (C10 OpenShell, 6 Dec 2026).
    'sandbox': 'd0263581ef1cab4cfbc62f030d056e6f6ac1ffc395f8917093ca7fefc791d2eb',
    # Moved when the issue #189 conditions were added to Claude Code GitHub
    # Action, GitHub Agentic Workflows and Claude Ship (29 November 2026).
    # Moved again when the Atlassian Jira Coding Agent row was added
    # (issue #199, 30 November 2026). Moved again when the Claude Code
    # GitHub Action, pstack and gstack version cells were refreshed
    # (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (R6 Copilot cloud agent untrusted-input condition
    # and Claude Ship cross-reference to AI code review, 6 Dec 2026).
    'software-factories': 'c679a885f6c229c56f9f465620c7b1566d7e557870c8cee92c0ca03d9af9df97',
    # Moved when the Git AI version cell was refreshed to v1.7.7
    # (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (widened to Delivery and operations with C7
    # Honeycomb Goal Agents and Personal Agents and C8 Traversal Workers, 6 Dec 2026).
    'delivery': '024c892c19fc5811eb3ef3fdbda2ac54d65b886c34a562cd69ca8fc6437ba8ee',
    # Moved when the Agent Package Manager version cell was refreshed to
    # v0.39.2 (issue-radar-refresh, 1 December 2026).
    # Moved again for issue #239 (R2 Skills over MCP sourcing condition, C12 NVIDIA
    # SkillEvaluator, C13 Vercel Labs skills CLI, 6 Dec 2026).
    # Moved again for the 1 January 2027 follow-up (Vercel Labs skills CLI
    # LeaderboardCoup condition rewrite).
    'skill-packs': '7e9b8eb80423f5ce0fe9b0922327685d850425e0f08b108dee21ad70bb7621c4',
}


class Radar(HTMLParser):
    """Collect each section's heading, pre-table paragraphs and table markup."""
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.sections = {}
        self.section = None
        self.element = None
        self.table_depth = 0
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        if tag == 'section':
            ident = dict(attrs).get('id')
            if ident in CATEGORIES:
                if ident in self.sections:
                    raise ValueError('duplicate category: ' + ident)
                self.section = ident
                self.sections[ident] = {'heading': '', 'paragraphs': [], 'table': '', 'rows': 0, 'tables': 0}
        if self.section is None:
            return
        data = self.sections[self.section]
        if tag == 'table':
            self.table_depth += 1
            if self.table_depth == 1:
                data['tables'] += 1
        if self.table_depth:
            data['table'] += self.get_starttag_text()
            if tag == 'tr':
                data['rows'] += 1
        elif tag == 'h2':
            self.element = 'heading'
        elif tag == 'p' and not data['table']:
            self.element = 'paragraphs'
            data['paragraphs'].append('')

    def handle_endtag(self, tag):
        if self.section is None:
            return
        if self.table_depth:
            self.sections[self.section]['table'] += f'</{tag}>'
            if tag == 'table':
                self.table_depth -= 1
        elif tag in ('h2', 'p'):
            self.element = None
        if tag == 'section':
            self.section = None
            self.element = None

    def handle_data(self, data):
        if self.section is None:
            return
        section = self.sections[self.section]
        if self.table_depth:
            section['table'] += data
        elif self.element == 'heading':
            section['heading'] += data
        elif self.element == 'paragraphs':
            section['paragraphs'][-1] += data


def prose(section):
    return ' '.join(section['paragraphs']).lower()


class RadarCategoryClarityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = Radar(PAGE.read_text(encoding='utf-8'))

    def assert_concepts(self, ident, *patterns):
        text = prose(self.doc.sections[ident])
        for pattern in patterns:
            with self.subTest(category=ident, concept=pattern):
                self.assertRegex(text, pattern)

    def test_category_headings_and_introductions_precede_tables(self):
        self.assertEqual(set(self.doc.sections), set(CATEGORIES))
        for ident, (heading, count) in CATEGORIES.items():
            with self.subTest(category=ident):
                section = self.doc.sections[ident]
                self.assertEqual(section['heading'].strip(), heading)
                self.assertTrue(section['paragraphs'], 'missing introductory prose')
                self.assertGreaterEqual(len(section['paragraphs'][0].split()), 10)
                self.assertTrue(section['table'])
                self.assertEqual(section['rows'], count + section['tables'])  # one header per table plus products

    def test_introductions_are_concise_and_avoid_prescribing_a_product_choice(self):
        for ident, section in self.doc.sections.items():
            with self.subTest(category=ident):
                text = prose(section)
                self.assertLessEqual(len(text.split()), 60, 'avoid an overly long category introduction')
                self.assertNotRegex(text, r'\bconsider (?:a|an|the|using)\b',
                                    'describe the category rather than prescribe a choice')

    def test_product_tables_are_preserved(self):
        for ident, expected in TABLE_DIGESTS.items():
            with self.subTest(category=ident):
                actual = hashlib.sha256(self.doc.sections[ident]['table'].encode()).hexdigest()
                self.assertEqual(actual, expected, 'product rows or table markup changed')

    def test_models_access_distinguishes_service_clients_and_decision_models(self):
        self.assert_concepts('models-access', r'\b(service|platform|provider)\b',
                             r'\b(client|clients|agent|agents)\b',
                             r'\b(decision|probabilit\w*)\b')

    def test_gateways_describe_optional_routing_features(self):
        text = prose(self.doc.sections['gateways'])
        self.assertRegex(text, r'\b(gateway|router)\b')
        self.assertRegex(text, r'\b(rout\w*|endpoint|api)\b')
        # Qualify capabilities rather than assigning every feature to every product.
        definition = ' '.join(re.split(r'(?<=[.!?])\s+', text)[:2])
        self.assertRegex(definition, r'\b(some|may|can|might|depending|vary|varies|optional)\b')

    def test_context_explains_retrieval_and_memory(self):
        self.assert_concepts('context-memory', r'\b(retriev\w*|search)\b',
                             r'\b(memory|memories)\b')

    def test_harness_explains_model_tool_loop(self):
        self.assert_concepts('harness-frameworks', r'\b(loop|orchestrat\w*)\b',
                             r'\bmodel\b', r'\btools?\b')

    def test_observability_separates_local_and_hosted_telemetry(self):
        self.assert_concepts('observability', r'\b(traces?|telemetry)\b',
                             r'\blocal\b', r'\bresidency\b')

    def test_development_environment_distinguishes_worktrees_from_sandboxes(self):
        self.assert_concepts('agentic-development-environments',
                             r'\b(parallel|several|multiple)\b',
                             r'\b(workspace\w*|worktree\w*)\b',
                             r'\b(person|human|review\w*|steer\w*)\b')
        text = prose(self.doc.sections['agentic-development-environments'])
        self.assertRegex(text, r'worktree[^.]*\b(not|isn.t|does not)\b[^.]*sandbox')
        self.assertNotIn('a coding client running several worktree sessions is not the same thing', text)
        self.assertRegex(text, r'\b(client|coding agent)\b[^.]*\b(may|can|some)\b')

    def test_persistent_agents_separate_ongoing_ownership_from_access(self):
        self.assert_concepts('persistent-agents', r'\bongoing\b', r'\bmemory\b',
                             r'\b(schedule|event)\b', r'\b(identity|secrets?|access)\b')

    def test_verification_distinguishes_evaluation_from_code_checks(self):
        self.assert_concepts('verification', r'\b(check\w*|verif\w*|evaluat\w*)\b',
                             r'\b(code|software)\b', r'\b(agent|model|ai)\b')
        text = prose(self.doc.sections['verification'])
        self.assertRegex(text, r'for agent-produced work, use checks independent of (its author|the producing agent)')

    def test_sandbox_does_not_equate_isolation_with_access_controls(self):
        self.assert_concepts('sandbox', r'\b(isolat\w*|bound\w*)\b',
                             r'\b(code|execution|workload)\b')
        text = prose(self.doc.sections['sandbox'])
        self.assertRegex(text, r'\b(not|separate|additional|independent)\b[^.]*\b(credentials|identity|network|egress|access)\b')

    def test_software_factory_includes_more_than_cloud_agents(self):
        self.assert_concepts('software-factories', r'\b(code|software|work|development)\b',
                             r'\b(review|pull request|workflow)\b')
        text = prose(self.doc.sections['software-factories'])
        self.assertRegex(text, r'\b(local|terminal|cli|orchestrat\w*|platform)\b[^.]*\b(agent|tool|client|work|task|platform|run\w*)\b|\b(agent|tool|client|work|task|platform|run\w*)\b[^.]*\b(local|terminal|cli|orchestrat\w*|platform)\b')

    def test_delivery_covers_release_operations_and_agent_evidence(self):
        self.assert_concepts('delivery', r'\b(release|rollout)\b', r'\b(incident|monitor)\b',
                             r'\bmetric\w*\b', r'\bagent-produced\b')

    def test_skill_packs_are_reusable_agent_workflows(self):
        self.assert_concepts('skill-packs', r'\b(reusable|repeatable|reuse)\b',
                             r'\b(agent|agents)\b', r'\b(procedure\w*|workflow\w*|instructions|skills)\b')


if __name__ == '__main__':
    unittest.main()
