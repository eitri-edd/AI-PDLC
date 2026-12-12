"""Contracts for the agentic-development parent and its two legacy children."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

from test_sources import Document, normalise, statically_hidden

DIST = Path(__file__).resolve().parents[1] / 'site/dist'
PARENT = 'agentic-development-overview.html'
MATURITY = 'concept-maturity.html'
COLLABORATION = 'agentic-development.html'
KNOWLEDGE = 'knowledge-factory.html'
PAGES = (PARENT, MATURITY, COLLABORATION, KNOWLEDGE)

# Public section/figure anchors in the two existing pages, before the split.
LEGACY_ANCHORS = {
    MATURITY: {'main', 'start-here', 'fig-ladder-overview', 'ladder',
               *(f'fig-level-{n}' for n in range(6)), 'verification-gate',
               'plateaus', 'per-task', 'delivery-system', 'l5-direction',
               'step-down', 'sources', *(f'source-{n}' for n in range(1, 16))},
    COLLABORATION: {'main', 'handover-problem', 'three-dimensions', 'fig-handover',
                    'choose-a-pattern', 'collaboration-workflows', 'fig-team-session',
                    'fig-cloud-handoff', 'fig-team-orchestration', 'product-capabilities',
                    'team-operating-model', 'worked-example', 'what-the-evidence-supports',
                    'sources', *(f'source-{n}' for n in range(1, 22))},
}


def document(name):
    return Document((DIST / name).read_text(encoding='utf-8'))


def guide(doc):
    return [n for n in doc.root.elements('nav') if n.attrs.get('aria-label') == 'Guide']


def source_urls(doc):
    sections = [n for n in doc.root.elements('section') if n.attrs.get('id') == 'sources']
    if len(sections) != 1:
        return set()
    return {a.attrs['href'] for a in sections[0].elements('a')
            if urlsplit(a.attrs.get('href', '')).scheme in ('http', 'https')}


LEGACY_SOURCES = {'agentic-development.html': {'https://code.claude.com/docs/en/agent-teams',
                              'https://code.claude.com/docs/en/claude-code-on-the-web',
                              'https://code.claude.com/docs/en/cli-reference',
                              'https://code.claude.com/docs/en/overview',
                              'https://code.claude.com/docs/en/share-sessions',
                              'https://developers.openai.com/blog/skills-agents-sdk',
                              'https://docs.devin.ai/integrations/slack',
                              'https://docs.devin.ai/work-with-devin/devin-handoff',
                              'https://docs.factory.com/factory-app/multiplayer-sessions',
                              'https://git-scm.com/docs/git-apply',
                              'https://git-scm.com/docs/git-diff',
                              'https://git-scm.com/docs/git-worktree',
                              'https://github.com/eitri-edd/AI-PDLC/issues/197',
                              'https://github.com/omnigent-ai/omnigent',
                              'https://help.openai.com/en/articles/20001545-using-codex-cloud',
                              'https://omnigent.ai/docs/collaborate',
                              'https://omnigent.ai/docs/collaborate/auth',
                              'https://omnigent.ai/docs/deploy/overview',
                              'https://openai.com/index/introducing-the-codex-app/',
                              'https://openai.com/index/open-source-codex-orchestration-symphony/',
                              'https://www.harness.io/blog/why-ai-coding-agents-lose-context-after-pr'},
 'concept-maturity.html': {'https://1password.com/blog/update-on-nov-2026-security-incident',
                           'https://addyosmani.com/blog/agentic-autonomy-levels/',
                           'https://arxiv.org/abs/2507.09089',
                           'https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report',
                           'https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model',
                           'https://codex.danielvaughan.com/2026/04/21/ai-codebase-maturity-model-codex-cli-five-levels-self-sustaining-systems/',
                           'https://dev.to/dominik_ddd/the-oversight-ladder-the-five-levels-of-ai-coding-autonomy-1d94',
                           'https://futurumgroup.com/insights/qodo-builds-the-governance-layer-agentic-sdlc-has-been-missing/',
                           'https://gametime.co/blog/how-gametime-engineering-hit-level-3-and-why-the-real-work-starts-now/',
                           'https://knightcolumbia.org/research/levels-of-autonomy-for-ai-agents',
                           'https://martinfowler.com/bliki/MaturityModel.html',
                           'https://www.anthropic.com/research/measuring-agent-autonomy',
                           'https://www.augmentcode.com/guides/steve-yegge-8-levels-ai-assisted-development',
                           'https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/',
                           'https://www.danshapiro.com/blog/2026/03/dark-factories-rise-of-the-trycycle/',
                           'https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU'}}

class AgenticPageHierarchyTests(unittest.TestCase):
    def test_four_routes_exist(self):
        for name in PAGES:
            with self.subTest(page=name):
                self.assertTrue((DIST / name).is_file(), f'missing published route: {name}')

    def test_every_published_guide_has_ordered_nested_hierarchy(self):
        for path in sorted(DIST.rglob('*.html')):
            with self.subTest(page=path.relative_to(DIST)):
                doc = Document(path.read_text(encoding='utf-8'))
                navs = guide(doc)
                self.assertEqual(len(navs), 1)
                nav = navs[0]
                links = list(nav.elements('a'))
                hrefs = [a.attrs.get('href') for a in links]
                for name in PAGES:
                    self.assertEqual(hrefs.count(name), 1, (path.name, name))
                index = hrefs.index(PARENT)
                self.assertEqual(hrefs[index:index + 4], list(PAGES))
                parent, maturity, collaboration, knowledge = links[index:index + 4]
                self.assertIs(maturity.parent, collaboration.parent)
                self.assertIs(maturity.parent, knowledge.parent)
                self.assertIsNot(maturity.parent, parent.parent, 'children must be grouped beneath the overview')
                self.assertIs(maturity.parent.parent, parent.parent)
                self.assertLess(parent.parent.children.index(parent), parent.parent.children.index(maturity.parent))
                self.assertRegex(normalise(parent.text()).lower(), r'agentic.*development')
                self.assertRegex(normalise(maturity.text()).lower(), r'maturity')
                self.assertRegex(normalise(collaboration.text()).lower(), r'collaborat')
                self.assertRegex(normalise(knowledge.text()).lower(), r'knowledge.*factory')
                for link in (parent, maturity, collaboration, knowledge):
                    self.assertTrue(normalise(link.text()))
                    if path.name in PAGES:
                        # Compact editorial pages disclose the global guide.
                        menu = next(n for n in doc.root.elements('details') if n.has_class('essay-menu'))
                        self.assertIn(link, list(menu.elements('a')))
                        self.assertTrue(list(menu.elements('summary')))
                        menu.attrs['open'] = ''
                        self.assertFalse(statically_hidden(link))
                        del menu.attrs['open']
                    else:
                        self.assertFalse(statically_hidden(link))

    def test_current_page_is_unique_and_correct_in_each_guide(self):
        for path in sorted(DIST.rglob('*.html')):
            with self.subTest(page=path.relative_to(DIST)):
                navs = guide(Document(path.read_text(encoding='utf-8')))
                self.assertEqual(len(navs), 1)
                links = list(navs[0].elements('a'))
                current = [a for a in links if a.attrs.get('aria-current') == 'page']
                matches = [a for a in links if a.attrs.get('href') == path.relative_to(DIST).as_posix()]
                self.assertLessEqual(len(current), 1)
                if matches:
                    self.assertEqual(current, matches, 'linked page must mark itself current exactly once')
                else:
                    self.assertEqual(current, [])

    def test_overview_links_to_all_children_with_existing_local_targets(self):
        self.assertTrue((DIST / PARENT).is_file(), 'overview route missing')
        doc = document(PARENT)
        mains = list(doc.root.elements('main'))
        self.assertEqual(len(mains), 1)
        links = [a.attrs.get('href', '') for a in mains[0].elements('a')]
        for child in (MATURITY, COLLABORATION, KNOWLEDGE):
            with self.subTest(child=child):
                self.assertTrue(any(urlsplit(href).path == child for href in links))
        for href in links:
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path.endswith('.html'):
                continue
            target = DIST / unquote(parts.path)
            self.assertTrue(target.is_file(), href)
            if parts.fragment and target.is_file():
                ids = {n.attrs.get('id') for n in Document(target.read_text()).root.elements()}
                self.assertIn(unquote(parts.fragment), ids, href)

    def test_child_legacy_anchors_and_sources_survive(self):
        for name in (MATURITY, COLLABORATION):
            with self.subTest(page=name):
                doc = document(name)
                ids = {n.attrs['id'] for n in doc.root.elements() if 'id' in n.attrs}
                self.assertFalse(LEGACY_ANCHORS[name] - ids, LEGACY_ANCHORS[name] - ids)
                self.assertFalse(LEGACY_SOURCES[name] - source_urls(doc),
                                 LEGACY_SOURCES[name] - source_urls(doc))

    def test_children_keep_their_distinct_subjects_and_handover_anchor(self):
        maturity = document(MATURITY)
        collab = document(COLLABORATION)
        for level in range(6):
            self.assertRegex(normalise(maturity.root.text()), rf'\bL{level}\b')
        self.assertRegex(normalise(maturity.root.text()).lower(), r'verification')
        self.assertRegex(normalise(collab.root.text()).lower(), r'hand.?off|handover')
        self.assertRegex(normalise(collab.root.text()).lower(), r'collaborat')
        worked = [n for n in collab.root.elements('section') if n.attrs.get('id') == 'worked-example']
        self.assertEqual(len(worked), 1)
        self.assertGreater(len(normalise(worked[0].text())), 100)

    def test_diagram_shows_stop_from_action_and_observation_with_readable_labels(self):
        page = (DIST / PARENT).read_text(encoding='utf-8')
        diagram = next(n for n in document(PARENT).root.elements('svg')
                       if n.attrs.get('aria-labelledby') == 'flow-title flow-desc')
        routes = {n.attrs.get('data-flow') for n in diagram.elements('path') if n.attrs.get('d')}
        self.assertTrue({'act-to-stop', 'observe-to-stop', 'observe-to-act',
                         'observe-to-review'} <= routes)
        self.assertIn('It can stop during either action or observation.', normalise(diagram.text()))
        css = (DIST / "agentic-editorial.css").read_text()
        self.assertIn('href="agentic-editorial.css"', page)
        self.assertRegex(css, r'\.essay-loop text \{[^}]*font:\s*650\s+17px')

    def test_overview_keeps_policy_decisions_and_human_responsibility_distinct(self):
        main = next(document(PARENT).root.elements('main'))
        content = normalise(main.text()).lower()
        self.assertRegex(content, r'authori[sz]ed\s+(?:person|people).*\bpolicy\b|\bpolicy\b.*authori[sz]ed\s+(?:person|people)')
        self.assertRegex(content, r'person|people|human')

    def test_no_worked_examples_in_any_agentic_development_page(self):
        for name in PAGES:
            with self.subTest(page=name):
                main = next(document(name).root.elements('main'))
                for node in main.elements():
                    classes = set(node.attrs.get('class', '').split())
                    self.assertFalse(classes & {'learning-example', 'worked-example', 'concept-figure--example'}, (name, classes))
                    label = ' '.join((node.attrs.get('aria-label', ''), node.attrs.get('title', '')))
                    self.assertNotRegex(label.lower(), r'fictional example|worked example|learning example')
                text = normalise(main.text()).lower()
                self.assertNotRegex(text, r'\bmaya\b|fictional example|worked example|learning example')

    def test_overview_contains_no_worked_example(self):
        self.assertTrue((DIST / PARENT).is_file(), 'overview route missing')
        main = next(document(PARENT).root.elements('main'))
        for node in main.elements():
            if node.tag in {'section', 'article', 'h1', 'h2', 'h3', 'h4'}:
                label = ' '.join((node.attrs.get('id', ''), node.attrs.get('class', ''),
                                  normalise(node.text()) if node.tag.startswith('h') else ''))
                self.assertNotRegex(label.lower(), r'worked[\s_-]+example')
        self.assertFalse(list(main.elements('example')))

    def test_overview_has_one_informative_accessible_diagram(self):
        self.assertTrue((DIST / PARENT).is_file(), 'overview route missing')
        main = next(document(PARENT).root.elements('main'))
        # Decorative SVGs (including icons) are not diagrams.
        diagrams = [n for n in main.elements() if n.tag in ('svg', 'img')
                    and n.attrs.get('aria-hidden', '').lower() != 'true'
                    and n.attrs.get('role', '').lower() not in ('presentation', 'none')]
        self.assertEqual(len(diagrams), 1, 'overview needs exactly one informative diagram')
        diagram = diagrams[0]
        self.assertFalse(statically_hidden(diagram))
        ids = {n.attrs['id']: n for n in main.elements() if 'id' in n.attrs}
        alt = diagram.attrs.get('alt', '') or diagram.attrs.get('aria-label', '')
        labels = diagram.attrs.get('aria-labelledby', '').split()
        for label in labels:
            self.assertIn(label, ids)
        alt += ' ' + ' '.join(normalise(ids[label].text()) for label in labels if label in ids)
        descriptions = diagram.attrs.get('aria-describedby', '').split()
        for label in descriptions:
            self.assertIn(label, ids)
        alt += ' ' + ' '.join(normalise(ids[label].text()) for label in descriptions if label in ids)
        if diagram.tag == 'svg':
            self.assertEqual(diagram.attrs.get('role'), 'img')
        self.assertGreaterEqual(len(normalise(alt).split()), 5, 'diagram needs a meaningful text alternative')


if __name__ == '__main__':
    unittest.main()
