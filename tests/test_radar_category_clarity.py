"""Reader-facing category introductions and the inventory they precede."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import re
import unittest

PAGE = Path(__file__).resolve().parents[1] / 'site/dist/tech-radar.html'
CATEGORIES = {
    'models-access': ('Models and model access', 46),
    'gateways': ('AI gateways and routing', 14),
    'context-memory': ('Context and memory', 9),
    'harness-frameworks': ('Harness and agent frameworks', 15),
    'agentic-development-environments': ('Agentic development environments', 9),
    'persistent-agents': ('Persistent agents', 10),
    'verification': ('Verification', 12),
    'sandbox': ('Sandbox and execution', 12),
    'software-factories': ('Software factories', 16),
    'delivery': ('Delivery', 6),
    'skill-packs': ('AI workflow skill packs', 12),
}

# Snapshot parsed tables separately from the changing introductory prose.
# All nine product tables below moved when the issue #183/#185 targeted pass
# refreshed 20 stale version cells on 28 November 2026. Seven categories
# moved again when the issue #192 pass refreshed 9 stale version cells and
# one release-tag citation on 29 November 2026.
TABLE_DIGESTS = {
    # Moved when the Hermes Agent release date was corrected 23 Nov to
    # 24 Nov 2026 (issue #179, 27 November 2026). Moved again when the
    # OpenClaw version cell was refreshed (issue #192, 29 November 2026).
    'persistent-agents': 'fc666bc494e1ee3ce1d86e3d8f2eae336cb1076507b7fe0721411bfedd67aa3a',
    # Moved when Models and model access split into LLM model, coding tool,
    # provider and decision-model tables (20 November 2026).
    # Moved again when the Antigravity Carbon tier was corrected from
    # Ultra-only to paid Pro, Ultra and Enterprise (issue #179,
    # 27 November 2026).
    'models-access': '44cfde558e23d28d3a9b7044968b10c46e43b6d7a4d6a53e34db0f4456e9244d',  # Agent configuration condition added.
    # Moved when Teleport Machine & Workload Identity and Google Cloud Model
    # Armor rows were added (issue #199, 30 November 2026).
    'gateways': '85a9d7abff0291be70330751801f20e6ca034ea36353c2f3b7f34e526d4cc1a4',
    'context-memory': '72be025cfe577a6d4255a81010118a2baa623092de10d0e725de36587d2151b0',
    # Moved when the Microsoft Agent Framework row gained its pin condition (issue #133).
    'harness-frameworks': '43e430461de5677944b1be9ad63443574ff58117c356f6b71a66f16424b36d95',  # SDK trust condition added.
    # Moved when eight ADE products were added (Orca, T3 Code, Paradev, Paseo,
    # Orchestrator, Traycer, OpenChamber, Kepler) on 25 November 2026.
    'agentic-development-environments': '2fdaa3c9e84eec699cc38b84d06cb45e6bdf173072ce15db8a18921bf1e73f67',
    # Moved when the SonarQube Server row was added (issue #199, 30 November 2026).
    'verification': '4e7eb3a5e1f59fc50a829dd8b48596b98299eb4301328a09a6288e02522471b5',
    # Moved when the Azure Container Apps Sandboxes and Dynamic Sessions row
    # was added (issue #199, 30 November 2026).
    'sandbox': 'b083ff75a83c139e786c6c3974988d2cf4256b5e6215803c34a1a5f6a21449b3',
    # Moved when the issue #189 conditions were added to Claude Code GitHub
    # Action, GitHub Agentic Workflows and Claude Ship (29 November 2026).
    # Moved again when the Atlassian Jira Coding Agent row was added
    # (issue #199, 30 November 2026).
    'software-factories': 'bd792eeace4f9575a30e56ef343219dab518546b0dd31ee72787c8ca7fcfff31',
    'delivery': 'a0585eccb9798bd8fe4103961bbcba447b6ac5034543ce2a678fc17205e74174',
    'skill-packs': '07a7c17fbcf3697a30eb19902ed7df5a2c22eae2c641fa832561024f24f8bc71',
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
