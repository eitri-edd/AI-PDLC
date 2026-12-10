"""Issue 213/214: actionable, independently governed learning guidance.

Uses the site's own HTML parser; checks visible sections rather than page-wide
keyword bags so unrelated text cannot satisfy an operational recommendation.
"""
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

from test_sources import Document, normalise

PAGE = Path(__file__).resolve().parents[1] / 'site/dist/knowledge-factory.html'
SOURCES = {
    'source-1': 'https://www.thoughtworks.com/en-gb/radar/techniques/feedback-flywheel',
    'source-2': 'https://arxiv.org/html/2604.25850v5',
    'source-3': 'https://arxiv.org/html/2610.34938v1',
    'source-4': 'https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop',
    'source-5': 'https://www.langchain.com/blog/knowledge-factory',
    'source-6': 'https://code.claude.com/docs/en/memory',
    'source-7': 'https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md',
    'source-8': 'https://arxiv.org/abs/2606.04329',
    'source-9': 'https://aclanthology.org/2025.realm-1.30/',
    'source-10': 'https://arxiv.org/abs/2303.11366v4',
    'source-11': 'https://arxiv.org/abs/2308.10144v3',
    'source-12': 'https://arxiv.org/abs/2507.19457v2',
    'source-13': 'https://arxiv.org/abs/2511.21654v2',
    'source-14': 'https://docs.letta.com/configuration/memory',
    'source-15': 'https://arxiv.org/abs/2406.12045v1',
}


def by_id(doc, identifier):
    return next((n for n in doc.root.elements() if n.attrs.get('id') == identifier), None)


def text(node):
    return normalise(node.text()).lower()


def has_path_contract(edges):
    """Independent evaluation and explicit approval are the only publish path."""
    required = {'candidate:eval', 'eval:stop', 'eval:review',
                'review:reject', 'review:publish'}
    if not required <= edges:
        return False
    graph = {}
    for edge in edges:
        a, b = edge.split(':', 1)
        graph.setdefault(a, set()).add(b)
    # Removing either evaluation or owner review must make publication unreachable.
    for removed in ('eval', 'review'):
        seen, pending = set(), ['candidate']
        while pending:
            node = pending.pop()
            if node == removed or node in seen:
                continue
            seen.add(node)
            pending.extend(graph.get(node, ()))
        if 'publish' in seen:
            return False
    return True


class Issue213And214(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = Document(PAGE.read_text(encoding='utf-8'))

    def section(self, identifier):
        node = by_id(self.doc, identifier)
        self.assertIsNotNone(node, identifier)
        assert node is not None
        return node

    def assert_concepts(self, content, concepts):
        for label, pattern in concepts.items():
            with self.subTest(concept=label):
                self.assertRegex(content, pattern, label)

    def test_early_decision_aid_qualifies_and_routes(self):
        early = self.section('learn-from-completed-work')
        t = text(early)
        self.assert_concepts(t, {
            'recurring or significant risk': r'(recurr\w*|repeat\w*).{0,120}\bor\b.{0,120}(significant|material|high).{0,35}risk|(significant|material|high).{0,35}risk.{0,120}\bor\b.{0,120}(recurr\w*|repeat\w*)',
            'named owner': r'(named|identified|assign\w*)\s+(\w+\s+){0,3}owner|owner.{0,30}(named|identified|assign)',
            'unsettled rule route': r'(unsettled|unknown|disput\w*|uncertain).{0,120}(rule|authorit\w*|owner)|(rule|definition).{0,120}(unsettled|unknown|disput\w*|uncertain)',
            'defer without credible evaluation': r'(defer|wait|stop|do not publish|no publication).{0,140}(evaluat|evidence|test)|(evaluat|evidence|test).{0,140}(defer|wait|stop|do not publish|no publication)',
            'no mandatory new platform': r'(no|not|without).{0,60}(new|dedicated).{0,40}(platform|tool|store)',
        })
        self.assertTrue(any(a.attrs.get('href') == '#operating-model' for a in early.elements('a')))
        self.assertNotRegex(t, r'(must|only|requires?)\s+(?:have\s+)?(?:at least\s+)?\d+\s+(?:occurrences|repeats|incidents)')

    def test_mechanisms_explain_and_cite_primary_research(self):
        node = self.section('mechanisms')
        t = text(node)
        self.assert_concepts(t, {
            'reflection': r'reflect\w*',
            'episodic memory': r'episodic.{0,35}(memor\w*|experience)',
            'retrieved experience': r'(retriev\w*|recall\w*).{0,90}(experience|memor\w*)|(experience|memor\w*).{0,90}(retriev\w*|recall\w*)',
            'prompt evolution distinct from weight updates': r'(prompt|instruction).{0,180}(weight|parameter)|(weight|parameter).{0,180}(prompt|instruction)',
        })
        refs = {a.attrs.get('href') for a in node.elements('a')}
        self.assertTrue({'#source-10', '#source-11', '#source-12'} <= refs, 'cite all three mechanism studies alongside their descriptions')
        self.assertIn('#source-13', {a.attrs.get('href') for a in self.section('operating-model').elements('a')})
        self.assertIn('#source-14', {a.attrs.get('href') for a in self.section('sharing').elements('a')})

    def test_paired_measures_cover_transfer_regressions_and_variance(self):
        t = text(self.section('operating-model'))
        self.assert_concepts(t, {
            'paired baseline/candidate': r'baseline.{0,100}candidate|candidate.{0,100}baseline',
            'target transfer': r'(target\w*|related).{0,80}(transfer|future|unseen|distinct|new task)|(transfer|future|unseen|distinct).{0,80}(target\w*|related)',
            'unrelated regressions': r'unrelated.{0,40}regression',
            'repeat variability': r'(repeat|runs).{0,100}(vari\w*|variance)|(vari\w*|variance).{0,100}(repeat|runs)',
            'cost': r'\bcosts?\b',
            'denominator': r'denominators?',
        })
        self.assertNotRegex(t, r'(must|required|mandatory)\s+(?:use\s+|report\s+)?pass\s*@\s*3')
        self.assertRegex(t, r'pass\s*@\s*k.{0,100}at least one')
        self.assertRegex(t, r'pass\s*\^\s*k.{0,100}all\s+k')
        self.assertIn('#source-15', {a.attrs.get('href') for a in self.section('operating-model').elements('a')})

    def test_lifecycle_actions_and_authorised_history(self):
        t = text(self.section('knowledge-stores')) + ' ' + text(self.section('operating-model'))
        self.assert_concepts(t, {
            'four actions': r'keep.{0,100}revis\w*.{0,100}supersed\w*.{0,100}retir\w*',
            'retired no longer retrieved by default': r'retir\w*.{0,140}(default|normal).{0,60}(retriev\w*|search)|(default|normal).{0,60}(retriev\w*|search).{0,140}retir\w*',
            'authorised history retained': r'(authori[sz]\w*|permitted).{0,100}(histor\w*|prior version)|(histor\w*|prior version).{0,100}(authori[sz]\w*|permitted)',
            'no fixed expiry': r'(no|not|without).{0,50}(fixed|universal|mandatory).{0,40}(expir\w*|duration)',
        })

    def test_rewrites_need_reapproval(self):
        t = text(self.section('knowledge-stores')) + ' ' + text(self.section('sharing'))
        self.assertRegex(t, r'(rewrite|rewritten|background).{0,180}(re.?approv\w*|new approval|review.{0,50}approv)|(re.?approv\w*|new approval).{0,180}(rewrite|rewritten|background)')

    def test_holdouts_not_sufficient_and_criteria_review_versioned(self):
        t = text(self.section('operating-model'))
        self.assert_concepts(t, {
            'reward hacking': r'reward.hack\w*|gaming.{0,30}(metric|score|reward)',
            'holdouts alone insufficient': r'hold.?outs?.{0,100}(alone|not sufficient|not enough)|(alone|not sufficient|not enough).{0,100}hold.?outs?',
            'independent review of criteria': r'independent\w*.{0,80}review.{0,100}(criteria|oracle|rubric)|(criteria|oracle|rubric).{0,100}independent\w*.{0,80}review',
            'versioned criteria': r'version\w*.{0,60}(criteria|oracle|rubric)|(criteria|oracle|rubric).{0,60}version\w*',
        })

    def test_approval_and_rejection_paths_and_negative_controls(self):
        figure = self.section('fig-learning-workflow')
        edges = {n.attrs['data-edge'] for n in figure.elements() if 'data-edge' in n.attrs}
        self.assertTrue(has_path_contract(edges))
        for mutation in (edges - {'eval:stop'}, edges - {'review:reject'},
                         edges | {'candidate:publish'}, edges | {'eval:publish'}):
            self.assertFalse(has_path_contract(mutation), mutation)

    def test_contents_label_matches_heading_and_fragment_survives(self):
        section = self.section('operating-model')
        heading = text(next(section.elements('h2')))
        navs = [n for n in self.doc.root.elements('nav') if n.attrs.get('aria-label') == 'On this page']
        self.assertTrue(navs)
        for nav in navs:
            links = [a for a in nav.elements('a') if a.attrs.get('href') == '#operating-model']
            self.assertTrue(links)
            self.assertEqual(text(links[0]), heading)

    def test_source_links_stable_and_dates_are_targeted(self):
        for identifier, url in SOURCES.items():
            with self.subTest(source=identifier):
                node = self.section(identifier)
                self.assertIn(url, [a.attrs.get('href') for a in node.elements('a')])
        sources = self.section('sources')
        times = [(n.attrs.get('datetime'), n.parent) for n in sources.elements('time') if n.parent is not None]
        self.assertTrue(any(date == '2026-12-10' and 'source-check-date' in parent.attrs.get('class', '')
                            for date, parent in times), 'preserve page-wide 10 December check date')
        notes = [n for n in sources.elements('span') if n.parent is not None
                 and n.parent.tag == 'p' and n.parent.parent is sources]
        self.assertTrue(any('additional source verification for sources 10–15: 2 december 2026' in text(n)
                            for n in notes), 'targeted check date must introduce the source list, not appear inside a source entry')

    def test_exception_explicitly_names_knowledge_factory_in_both_guides(self):
        root = PAGE.parents[2]
        for name in ('writing.md', 'review.md'):
            with self.subTest(guide=name):
                content = (root / name).read_text(encoding='utf-8')
                match = re.search(r'\*\*Agentic development worked-example exception:\*\*([^\n]+)', content)
                self.assertIsNotNone(match, 'existing worked-example exception missing')
                self.assertRegex(match.group(1).lower(), r'knowledge[ -]factory')
                self.assertRegex(match.group(1).lower(), r'may omit worked examples')

    def test_no_worked_example_or_mandatory_numeric_duration(self):
        main = next(self.doc.root.elements('main'))
        self.assertNotRegex(text(main), r'\bmaya\b|worked example|fictional example|learning example')
        for n in main.elements():
            self.assertFalse(set(n.attrs.get('class', '').lower().split()) & {'worked-example', 'learning-example', 'scenario'})
        self.assertNotRegex(text(main), r'\b(?:must|required|mandatory)\s+(?:expire|review|retain|keep)\w*\s+(?:after|every|for|within)\s+\d+\s+(?:days?|weeks?|months?|years?)')


if __name__ == '__main__':
    unittest.main()
