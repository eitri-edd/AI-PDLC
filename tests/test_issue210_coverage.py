"""Coverage of bounded learning guidance and its negative evidence."""
import unittest
from pathlib import Path
from test_issue210_knowledge_factory import PAGE, load, node_id
from test_sources import normalise


class Issue210CoverageTests(unittest.TestCase):
    def setUp(self):
        self.doc = load(PAGE)

    def table(self, section, label):
        node = node_id(self.doc, section)
        return next((t for t in node.elements('table')
                     if label in normalise(t.text()).lower()), None)

    def test_sensor_categories_have_observation_limits_and_owner_action(self):
        table = self.table('sensors', 'agent cost')
        self.assertIsNotNone(table, 'sensor categories need a structured comparison')
        text = normalise(table.text()).lower()
        for term in ('functional', 'architecture', 'security', 'human', 'model',
                     'operational', 'product', 'agent cost', 'observed', 'limit', 'owner action'):
            self.assertIn(term, text)
        self.assertEqual(len(list(table.elements('tr'))), 6)

    def test_maturity_has_cross_dimension_capability_matrix(self):
        table = self.table('maturity', 'retention and scope')
        self.assertIsNotNone(table, 'capability matrix missing')
        text = normalise(table.text()).lower()
        for term in ('evidence and transfer', 'controls and authority', 'improvement target',
                     'local', 'shared', 'adaptive'):
            self.assertIn(term, text)

    def test_distinct_loop_targets(self):
        table = self.table('mechanisms', 'loop target')
        self.assertIsNotNone(table, 'distinct loop targets missing')
        text = normalise(table.text()).lower()
        for term in ('current task', 'product', 'harness', 'learning method', 'output', 'requirements', 'outcomes'):
            self.assertIn(term, text)

    def test_five_learning_patterns_have_accessible_nonsequential_figure(self):
        figure = node_id(self.doc, 'fig-knowledge-patterns')
        self.assertIsNotNone(figure, 'five-panel visual missing')
        text = normalise(figure.text()).lower()
        for term in ('correction', 'personal memory', 'shared knowledge', 'skill', 'sensor',
                     'harness', 'learning method', 'owner', 'independent', 'not sequential'):
            self.assertIn(term, text)
        svg = next(figure.elements('svg'))
        self.assertEqual(svg.attrs.get('role'), 'img')
        self.assertTrue(svg.attrs.get('aria-labelledby'))
        self.assertTrue(svg.attrs.get('aria-describedby'))
        self.assertEqual(len([g for g in svg.elements('g') if g.attrs.get('data-pattern')]), 5)
        self.assertTrue(list(figure.elements('details')), 'equivalent text required')

    def test_store_diagram_distinguishes_automatic_personal_memory_from_shared_approval(self):
        figure = node_id(self.doc, 'fig-three-stores')
        self.assertIsNotNone(figure)
        assert figure is not None
        content = normalise(figure.text()).lower()
        self.assertIn('personal memory may be written automatically', content)
        self.assertIn('promotion into approved shared knowledge requires', content)

    def test_comparative_pattern_arrows_connect_three_distinct_nodes_per_row(self):
        figure = node_id(self.doc, 'fig-knowledge-patterns')
        self.assertIsNotNone(figure)
        assert figure is not None
        svg = next(figure.elements('svg'))
        groups = [g for g in svg.elements('g') if g.attrs.get('data-pattern')]
        self.assertEqual({g.attrs['data-pattern'] for g in groups}, {'correction', 'memory', 'knowledge', 'skill', 'harness'})
        for group in groups:
            with self.subTest(pattern=group.attrs['data-pattern']):
                rectangles = list(group.elements('rect'))
                labels = list(group.elements('text'))
                self.assertEqual(len(rectangles), 3)
                self.assertEqual(len(labels), 5)
                self.assertEqual([normalise(labels[i].text()) for i in (1, 3)], ['→', '→'])
                bounds = [(float(r.attrs['x']), float(r.attrs['x']) + float(r.attrs['width'])) for r in rectangles]
                x = [float(t.attrs['x']) for t in labels]
                self.assertTrue(bounds[0][0] < x[0] < bounds[0][1] < x[1] < bounds[1][0] < x[2] < bounds[1][1] < x[3] < bounds[2][0] < x[4] < bounds[2][1])

    def test_pattern_panel_labels_fit_their_nodes_when_rendered(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest('Playwright not installed')
        import os
        from glob import glob
        browser_path = os.environ.get('CHROMIUM_PATH')
        if not browser_path:
            candidates = glob(str(Path.home() / '.cache/ms-playwright/chromium-*/chrome-linux*/chrome'))
            browser_path = sorted(candidates)[-1] if candidates else None
        with sync_playwright() as pw:
            try:
                browser = pw.chromium.launch(headless=True, executable_path=browser_path, args=['--no-sandbox'])
            except Exception as exc:
                self.skipTest('Chromium unavailable: ' + str(exc)[:150])
            try:
                for width in (320, 1440):
                    page = browser.new_page(viewport={'width': width, 'height': 900}, java_script_enabled=False)
                    page.route('https://**/*', lambda route: route.abort())
                    page.goto(PAGE.as_uri(), wait_until='load')
                    outside = page.evaluate('''() => [...document.querySelectorAll('#fig-knowledge-patterns g[data-pattern]')].flatMap(g => {
                      let r=[...g.querySelectorAll('rect')], t=[...g.querySelectorAll('text')];
                      return [0,2,4].map((j,i) => {let b=t[j].getBBox(), q=r[i].getBBox();
                        return b.x<q.x || b.x+b.width>q.x+q.width || b.y<q.y || b.y+b.height>q.y+q.height ? t[j].textContent : null;}).filter(Boolean);
                    })''')
                    self.assertEqual([], outside, f'width={width}')
                    page.close()
            finally:
                browser.close()

    def test_ctim_negative_evidence_links_to_canonical_source_and_back(self):
        research = node_id(self.doc, 'research')
        text = normalise(research.text()).lower()
        self.assertIn('ctim-rover', text)
        self.assertIn('autocoderover', text)
        self.assertIn('did not outperform', text)
        self.assertTrue(any(a.attrs.get('href') == '#source-9' and a.attrs.get('aria-label', '').startswith('Source 9:') for a in research.elements('a')))
        source = node_id(self.doc, 'source-9')
        self.assertIsNotNone(source)
        links = [a.attrs.get('href') for a in source.elements('a')]
        self.assertIn('https://aclanthology.org/2025.realm-1.30/', links)
        self.assertIn('#research', links)


if __name__ == '__main__':
    unittest.main()
