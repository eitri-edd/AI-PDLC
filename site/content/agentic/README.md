# Editing Agentic Development

The four chapter pages in `site/dist` are generated and checked in because
GitHub Pages serves static HTML. Do not edit those chapter outputs directly.

- `pages.json`: series order, public routes, titles and short descriptions.
- `overview.html`, `maturity.html`, `collaboration.html`, `knowledge.html`:
  the visible article. Add top-level sections with stable `chapter-` IDs and
  plain H2 headings; these generate the numbered contents automatically.
- `shell.html`, `identity.html`, `navigation.html`: the shared editorial
  shell and handbook links. The generator marks the active chapter in both
  navigation menus.
- `reference/`: supporting material and the source ledger for each page.
  Put technical background, version-specific comparisons and legacy diagrams
  here rather than repeating them in the main article. Section and source IDs
  stay stable so public deep links continue to work.
- `site/dist/agentic-editorial.css`: styles scoped to this four-chapter series.
  Put diagrams next to the paragraph that explains them, caption the decision
  they illustrate, and include text explaining the outcomes.

Run from the repository root:
```sh
python site/render_agentic.py
python site/render_agentic.py --check
python -m unittest discover -s tests
```

The lighter reading path takes its cue from Anthropic Engineering: make one
argument at a time, show the mechanism beside it, and keep supporting detail
below. This is an original site design, not a reproduction of Anthropic’s
branding or a claim that its product advice applies to this handbook.
