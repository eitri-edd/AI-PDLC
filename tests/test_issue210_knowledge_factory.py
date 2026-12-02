"""Regression contracts for the dedicated Knowledge Factory and migration."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

from test_sources import Document, normalise

DIST = Path(__file__).resolve().parents[1] / 'site/dist'
PAGE = DIST / 'knowledge-factory.html'
COLLAB = DIST / 'agentic-development.html'
FIGURES = ('fig-learning-delivery', 'fig-learning-workflow', 'fig-learning-evaluation')
LEARNING_SOURCES = {
    'https://www.thoughtworks.com/en-gb/radar/techniques/feedback-flywheel',
    'https://arxiv.org/html/2604.25850v5',
    'https://arxiv.org/html/2610.34938v1',
    'https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop',
}


def load(path):
    return Document(path.read_text(encoding='utf-8'))


def node_id(doc, id_):
    return next((n for n in doc.root.elements() if n.attrs.get('id') == id_), None)


class KnowledgeFactoryTests(unittest.TestCase):
    def test_dedicated_page_exists(self):
        self.assertTrue(PAGE.is_file(), f'missing route: {PAGE.name}')

    def test_bridge_and_legacy_figure_deep_links_are_meaningful(self):
        collab = load(COLLAB)
        for anchor in ('learn-from-completed-work', *FIGURES):
            with self.subTest(anchor=anchor):
                node = node_id(collab, anchor)
                self.assertIsNotNone(node, f'missing legacy anchor {anchor}')
                # The transition or legacy figure anchor must contain a usable
                # forward link rather than an empty compatibility placeholder.
                links = [a for a in ([node] if node.tag == 'a' else node.elements('a'))
                         if urlsplit(a.attrs.get('href', '')).path == PAGE.name
                         and normalise(a.text())]
                self.assertTrue(links, f'{anchor} must link to the new page')
                if anchor in FIGURES:
                    self.assertTrue(any(urlsplit(a.attrs['href']).fragment == anchor for a in links))
        page = load(PAGE)
        for anchor in FIGURES:
            self.assertIsNotNone(node_id(page, anchor), anchor)
        main = next(page.root.elements('main'))
        self.assertTrue(any(urlsplit(a.attrs.get('href', '')).path == COLLAB.name
                            for a in main.elements('a')), 'return link to Collaboration')

    def test_old_figure_accessible_fragment_aliases_remain_useful(self):
        collab = load(COLLAB)
        for anchor in FIGURES:
            for suffix in ('title', 'desc'):
                with self.subTest(anchor=anchor, suffix=suffix):
                    node = node_id(collab, f'{anchor}-{suffix}')
                    self.assertIsNotNone(node, f'missing prior figure fragment {anchor}-{suffix}')
                    parent = node
                    while parent is not None and parent.tag != 'a':
                        parent = parent.parent
                    self.assertIsNotNone(parent, 'legacy fragment must be inside a meaningful link')
                    assert parent is not None
                    self.assertEqual(parent.attrs.get('href'), f'{PAGE.name}#{anchor}')
                    self.assertTrue(normalise(parent.text()))

    def test_local_links_and_fragments_resolve(self):
        doc = load(PAGE)
        for link in doc.root.elements('a'):
            href = link.attrs.get('href', '')
            parts = urlsplit(href)
            if not href or parts.scheme or parts.netloc or href.startswith('//'):
                continue
            target = PAGE.parent / unquote(parts.path) if parts.path else PAGE
            with self.subTest(href=href):
                self.assertTrue(target.is_file(), href)
                if parts.fragment and target.is_file() and target.suffix == '.html':
                    self.assertIsNotNone(node_id(load(target), unquote(parts.fragment)), href)

    def test_no_scenario_or_worked_example(self):
        main = next(load(PAGE).root.elements('main'))
        example_figures = []
        for node in main.elements():
            classes = set(node.attrs.get('class', '').lower().split())
            self.assertFalse(classes & {'learning-example', 'worked-example', 'scenario'}, classes)
            if 'concept-figure--example' in classes:
                example_figures.append(node.attrs.get('id'))
            self.assertNotRegex(' '.join((node.attrs.get('title', ''), node.attrs.get('aria-label', ''))).lower(),
                                r'worked example|fictional example|learning example')
        self.assertEqual(example_figures, ['example-learning-record'])
        self.assertNotRegex(normalise(main.text()).lower(), r'\bmaya\b|worked example|fictional example|learning example')

    def test_transferred_research_has_a_canonical_source_list(self):
        doc = load(PAGE)
        sources = node_id(doc, 'sources')
        self.assertIsNotNone(sources)
        lists = [n for n in sources.elements('ol') if 'source-list' in n.attrs.get('class', '').split()]
        self.assertEqual(len(lists), 1)
        urls = [a.attrs.get('href') for a in lists[0].elements('a')
                if urlsplit(a.attrs.get('href', '')).scheme in ('http', 'https')]
        self.assertFalse(LEARNING_SOURCES - set(urls), LEARNING_SOURCES - set(urls))
        self.assertEqual(len(urls), len(set(urls)), 'canonical sources must not be duplicated')

    def test_semantic_tables_and_learning_maturity(self):
        main = next(load(PAGE).root.elements('main'))
        tables = list(main.elements('table'))
        self.assertGreaterEqual(len(tables), 3, 'comparison, knowledge and maturity need data tables')
        for table in tables:
            with self.subTest(table=normalise(table.text())[:80]):
                self.assertTrue(list(table.elements('th')), 'table needs semantic headers')
                self.assertTrue(list(table.elements('td')), 'table needs data cells')
        text = normalise(main.text()).lower()
        for level in range(6):
            self.assertRegex(text, rf'\bl{level}\b')

    def test_general_learning_and_assurance_concepts(self):
        text = normalise(next(load(PAGE).root.elements('main')).text()).lower()
        for description, expression in {
            'different factory outputs': r'software factory.*knowledge factory|knowledge factory.*software factory',
            'training distinct from harness adaptation': r'(model|weight|reinforcement learning).*(harness|fixed model)|(harness|fixed model).*(model|weight|reinforcement learning)',
            'scope': r'\bscope\b',
            'prompt injection': r'prompt.injection|memory.poison',
            'owner approval': r'\b(approv\w*|authori[sz]\w*)\b',
            'independent evaluation': r'independent.{0,80}(evaluat|verif|check)|(evaluat|verif|check).{0,80}independent',
            'failure handling': r'\b(reject|fail|inconclusive)',
            'rollback': r'rollback|roll.back|revert',
            'protected holdout': r'hold.?out',
        }.items():
            with self.subTest(concept=description):
                self.assertRegex(text, expression)
        self.assertNotRegex(text, r'vector (?:database|store|index) (?:is )?(?:mandatory|required|essential|necessary)')


if __name__ == '__main__':
    unittest.main()
