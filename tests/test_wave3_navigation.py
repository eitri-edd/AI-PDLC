"""Wave 3 hub and grouped guide-navigation contracts."""
from pathlib import Path
import unittest
from test_sources import Document, normalise

DIST = Path(__file__).resolve().parents[1] / 'site/dist'
GROUPS = ['models-access', 'agent-environment', 'agents-workflows', 'verification-delivery']
REFERENCES = {
    'models-access': {'tech-scan-models.html', 'tech-scan-gateway.html'},
    'agent-environment': {'tech-scan-harness.html', 'tech-scan-sandbox.html', 'tech-scan-context.html'},
    'agents-workflows': {'tech-scan-agents.html', 'tech-scan-workflows-factories.html'},
    'verification-delivery': {'tech-scan-verification.html', 'tech-scan-delivery.html'},
}

class Wave3NavigationTests(unittest.TestCase):
    def test_guide_navigation_promotes_tech_radar_and_hides_tech_scan(self):
        # Tech Radar is a first-level guide entry; the Tech Scan hub is hidden from the guide navigation.
        for name in sorted(p.name for p in DIST.glob('*.html')):
            with self.subTest(page=name):
                doc = Document((DIST / name).read_text())
                nav = next(n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'Guide')
                hrefs = [a.attrs.get('href') for a in nav.elements('a')]
                self.assertFalse([h for h in hrefs if h and h.startswith('tech-scan.html')], name)
                self.assertEqual(hrefs.count('tech-radar.html'), 1, name)
                radar_index = hrefs.index('tech-radar.html')
                self.assertEqual(hrefs[radar_index - 1], 'knowledge-factory.html', name)
                self.assertEqual(hrefs[:4], ['index.html', 'ai-pdlc.html', 'product-discovery.html', 'product-implementation.html'], name)
                self.assertEqual(hrefs[radar_index + 1], 'transformation.html', name)
                radar = next(a for a in nav.elements('a') if a.attrs.get('href') == 'tech-radar.html')
                self.assertEqual(normalise(radar.text()), 'Tech Radar', name)
                self.assertFalse(any(a.attrs.get('aria-current') == 'location' for a in nav.elements('a')), name)
                current = [a.attrs.get('href') for a in nav.elements('a') if a.attrs.get('aria-current') == 'page']
                self.assertLessEqual(len(current), 1, name)
                if current:
                    self.assertEqual(current, [name], name)

    def test_guide_navigation_has_agentic_subnav(self):
        # Agentic development follows Concepts and contains both children.
        for name in sorted(p.name for p in DIST.glob('*.html')):
            with self.subTest(page=name):
                doc = Document((DIST / name).read_text())
                nav = next(n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'Guide')
                hrefs = [a.attrs.get('href') for a in nav.elements('a')]
                self.assertEqual(hrefs.count('concept.html'), 1, name)
                concept_index = hrefs.index('concept.html')
                self.assertEqual(hrefs[concept_index + 1:concept_index + 5],
                                 ['agentic-development-overview.html', 'concept-maturity.html', 'agentic-development.html', 'knowledge-factory.html'], name)

    def test_agentic_child_page_keeps_parent_active(self):
        doc = Document((DIST / 'concept-maturity.html').read_text())
        nav = next(n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'Guide')
        parent = next(a for a in nav.elements('a') if a.attrs.get('href') == 'agentic-development-overview.html')
        self.assertIn('nav-parent-active', parent.attrs.get('class', '').split())
        current = [a.attrs.get('href') for a in nav.elements('a') if a.attrs.get('aria-current') == 'page']
        self.assertEqual(current, ['concept-maturity.html'])

    def test_tech_scan_pages_have_no_guide_nav_entry(self):
        # The Tech Scan hub and spokes are hidden from the guide navigation.
        for name in sorted(p.name for p in DIST.glob('tech-scan*.html')):
            with self.subTest(page=name):
                doc = Document((DIST / name).read_text())
                nav = next(n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'Guide')
                self.assertFalse(any(a.attrs.get('href') == 'tech-scan.html' for a in nav.elements('a')), name)
                self.assertFalse(any(a.attrs.get('aria-current') == 'page' for a in nav.elements('a')), name)

    def test_hub_groups_offer_direct_reference_choices(self):
        doc = Document((DIST / 'tech-scan.html').read_text())
        for group, expected in REFERENCES.items():
            with self.subTest(group=group):
                node = next((n for n in doc.root.elements() if n.attrs.get('id') == group), None)
                self.assertIsNotNone(node)
                self.assertTrue(expected <= {a.attrs.get('href') for a in node.elements('a')})
        links = {a.attrs.get('href') for a in doc.root.elements('a')}
        self.assertTrue({'tech-scan-stack-views.html#languages', 'tech-scan-stack-views.html#aws-platform'} <= links)

    def test_hub_contents_are_short_matching_and_valid(self):
        doc = Document((DIST / 'tech-scan.html').read_text())
        ids = {n.attrs['id'] for n in doc.root.elements() if 'id' in n.attrs}
        contents = [n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'On this page']
        self.assertEqual(len(contents), 2)
        links = [[a.attrs.get('href') for a in nav.elements('a')] for nav in contents]
        self.assertEqual(*links)
        self.assertEqual(links[0], [
            '#published-spokes', '#purpose', '#research-signals', '#how-to-read',
            '#planned-spokes', '#cross-cutting-views', '#gaps', '#layer-map', '#sources',
        ])
        self.assertTrue(all(link.startswith('#') and link[1:] in ids for link in links[0]))

if __name__ == '__main__':
    unittest.main()
