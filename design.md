# Design system

For EDS's AI-Software Development Lifecycle knowledge site
Status: Implemented visual system · Version: 1.0 · Updated: 5 December 2026

## Design direction

Build a white-based, precision-engineering enterprise handbook. The page canvas is near-white (`#FBFCFE`) with one faint `120px` architectural grid and two soft cyan and cobalt washes behind the header. Reading surfaces, cards, tables and diagram frames are pure white, so structure comes from hairline borders, micro-elevation and a single accent family rather than from dark panels.

The accent runs cobalt (`#1D4ED8`) to sky (`#0EA5E9`) to cyan (`#38BDF8`) and carries every interactive and structural cue: links, active navigation, focus outlines, figure badges, the sticky header's `2px` top border, the reading-progress bar and diagram highlights. The sticky command header is translucent white with `backdrop-filter: blur(20px) saturate(1.5)`, a cobalt-to-cyan top border and a `2px` reading-progress bar. Table headers are light, with primary ink and a sky bottom rule. The full-screen diagram viewer uses the same light chrome. Display typography is `Space Grotesk`, body text is `Inter` and code is `JetBrains Mono`.

The experience should feel like a precision engineering console: effortless to scan, comfortable for long-form reading, and crystal clear when presenting complex multi-agent workflows, human decision gates and delivery status.

This is a project design system, not an official EDS brand standard. Confirm approved identity assets and corporate requirements before launch. Use the project title and icon mark until an approved corporate logo is available.

Pair this system with [writing.md](writing.md). Content clarity takes priority over decorative treatment.

## Principles

1. **Make reading and comprehension effortless.** Give explanations a stable, comfortable reading column (`47.5rem`, expanding to `58rem` when the left navigation rail is collapsed) on a near-white canvas (`#FBFCFE`) with pure white reading surfaces, framed by subtle cool-alabaster navigation and context panels (`#F3F6FB`).
2. **Give topic explanations and examples distinct treatments.** Reserve blue for general topic diagrams, teal for AI assistance and the shared pale lavender and plum Method first treatment for worked examples on every page. Visible labels identify their purpose without relying on colour.
3. **Create depth through crisp hairline borders and micro-elevation.** Use `1px` borders (`--border-subtle` and `--border-strong`) paired with subtle, multi-layered ambient shadows on cards, tables and diagram frames so structure is immediately legible without heavy chrome.
4. **Make structure, context and flow immediately visible.** Include an eyebrow label, lead paragraph and an at-a-glance **Page map** (`This page at a glance`). Maps usually show four reading groups; use three for a branching route where appropriate. Use diagrams and purposeful motion to explain actual loops, decision gates, parallel fan-out and feedback paths.
5. **Keep interactions predictable, fast and accessible.** Prefer familiar links, collapsible navigation rails, instant table filtering and keyboard-accessible diagram controls (`Step through` and `Pause / Play`). Always honour `prefers-reduced-motion`.

## Colour tokens

Use semantic tokens in components so the palette remains consistent across pages and diagrams.

| Token | Value | Intended use |
| --- | --- | --- |
| `background` | `#FBFCFE` | Near-white page canvas with one faint `120px` grid and two soft cyan and cobalt washes behind the header |
| `surface-card` | `#FFFFFF` | Reading surfaces, hero panels and elevated cards |
| `surface-canvas` | `#FFFFFF` | Background for technical 2D diagram grids and elevated panels |
| `surface-subtle` | `#F3F6FB` | Secondary panels, figure headers and subtle containers |
| `surface-muted` | `#E9EFF8` | Neutral badges, kickers and subtle hover states |
| `surface-selected` | `#E8F0FF` | Selected navigation, note callouts and highlighted diagram nodes |
| `surface-accent-subtle` | `#F2F7FF` | Subtle tinted backgrounds for callouts and next-step banners; page maps remain transparent |
| `surface-example` | `#F7F4FC` | Alias of `example-surface`; the shared lavender worked-example surface on every page |
| `text-primary` | `#0A1630` | Headings, primary labels and diagram node titles |
| `text-body` | `#17243F` | Long-form article body text for high-contrast reading |
| `text-secondary` | `#3D5070` | Metadata, captions, table cells and supporting descriptions |
| `text-muted` | `#5C6F8F` | De-emphasised hints, breadcrumb dividers and secondary labels |
| `border-subtle` | `rgba(15, 35, 75, 0.1)` | Hairline separators, table row borders and card outlines |
| `border-strong` | `rgba(15, 35, 75, 0.18)` | Emphasised card borders, diagram frames and input outlines |
| `border-control` | `#4A5C7C` | High-contrast diagram connectors and form controls |
| `accent` | `#1D4ED8` | Links, primary actions, active indicators and decision highlights |
| `accent-2` / `accent-cyan` | `#0EA5E9` / `#38BDF8` | Sky-cyan secondary accents for gradient hairlines, glows and highlight rings |
| `accent-hover` | `#1E40AF` | Hovered links and interactive controls |
| `accent-pressed` | `#1E3A8A` | Pressed primary controls |
| `accent-soft` | `#DBEAFE` | Soft accent badge fill and diagram pulse rings |
| `accent-2-soft` | `#E0F2FE` | Soft sky fill for highlight rings and decision gates |
| `accent-border` | `rgba(29, 78, 216, 0.3)` | Border for highlighted callouts, active cards and figure chrome |
| `gradient-accent` | `linear-gradient(90deg, #1D4ED8 0%, #0EA5E9 55%, #38BDF8 100%)` | Gradient hairlines on headings, card top rules, active nav bars and figure accents |
| `gradient-surface` | `linear-gradient(160deg, #FFFFFF 0%, #F5F9FF 100%)` | Elevated panels and the isometric diagram canvas |
| `glow-accent` | `0 12px 32px -12px rgba(29, 78, 216, 0.22), 0 0 0 1px rgba(14, 165, 233, 0.18)` | Restrained luminous elevation on primary panels such as next-step cards |
| `indigo` / `indigo-soft` | `#4338CA` / `#EEF2FF` | One-time setup pills and secondary accents |
| `focus` | `#2563EB` | Keyboard focus outline |
| `success-text` / `success-bg` | `#166534` / `#F0FDF4` | Confirmed completion or passing checks |
| `warning-text` / `warning-bg` | `#92400E` / `#FFFBEB` | Planned status, rework paths or conditions needing attention |
| `danger-text` / `danger-bg` | `#991B1B` / `#FEF2F2` | Errors, blockers or failed checks |

Use primary, body or secondary ink on white and tinted surfaces. Pair semantic status colours only with their designated light backgrounds and borders. Always include a text status label; colour alone does not convey meaning.

Keep blue purposeful and maintain high legibility across every surface. Preserve the distinct lavender worked-example treatment and teal AI-help panels. The theme is light throughout: no page style uses a dark surface, and the former dark HUD tokens (`--hud-navy`, `--hud-cyan`, `--gradient-hud`, `--glow-cyan`) are removed rather than left as dead definitions.

## Topic diagrams and fictional learning examples

Use one Method first worked-example treatment across every handbook page, including Organisation transformation, Concepts, Project Discovery, Product implementation, EDS AI Workflow and Training. A pale lavender surface and muted plum rule give examples the same visual weight as the teal AI-help panels. The book mark and visible label identify learning content without relying on colour. These colours communicate a teaching purpose, not risk, approval or implementation status.

| Content | Treatment | What belongs in it |
| --- | --- | --- |
| Topic explanation | White surfaces and the blue diagram theme | General actions, roles, choices, dependencies and feedback |
| Worked example | Method first header, lavender panel and plum book mark and left rule | A concrete application, scenario, illustrative evidence and the resulting decision |
| AI assistance | Teal “How AI can help” treatment | How AI supports a delivery task and what people check |

Keep the AI-SDLC overview focused on the lifecycle, responsibilities, evidence and feedback. Place the continuous application journey in the product chapters. Split a figure that mixes general teaching and fictional evidence into distinct topic and example figures. Use [descriptive reference names](writing.md#use-descriptive-names-for-references) in nodes, captions and links.

### Shared lavender learning palette

Define these tokens once in the shared stylesheet. Do not create page-specific palettes or override them on an article wrapper.

| Token | Value | Use |
| --- | --- | --- |
| `example-surface` / `surface-example` | `#F7F4FC` | Pale lavender panel body and collapsed accordion surface |
| `example-canvas` | `#F0EAF8` | Diagram canvas, caption band and table header |
| `example-card` | `#FFFFFF` | Diagram nodes, table cells and the book mark background |
| `example-ink` | `#241B35` | Titles and body text |
| `example-secondary` | `#5D506D` | Supporting copy and captions |
| `example-accent` | `#704699` | Book icon, learning label and interaction cues |
| `example-rule` | `#8056A4` | Three-pixel left rule and framed book mark |
| `example-border` | `#D9CCE8` | Decorative panel and table separators |
| `example-line` | `#786785` | Meaningful diagram connectors, arrowheads and node outlines |

Keep the panel surface pale and static, with a fine outline, a three-pixel plum left rule, restrained shadow and the same spacing as AI-help panels. Keep body copy graphite and links and keyboard focus blue. Do not use a coloured text badge as the sole learning identifier. The decorative border is not a sufficient diagram stroke: verify at least 3:1 contrast for meaningful lines against adjacent fills, and at least 4.5:1 for normal text. Keep applied diagram fills flat, with no dot grid, glow, raised hover effect or decorative motion.

### One permanent Method first header

Use the same hierarchy on standalone, compact and accordion examples:

1. An outlined, decorative book mark and the visible label “Worked example”. Use “Worked examples” for a group.
2. A prominent, descriptive method or topic title in sentence case.
3. A short, concrete learning benefit for standalone examples and main journey chapters. Compact supplements can omit this when their descriptive title and immediate content make the purpose clear.

Keep the scenario name or question in the body. Identify a fictional scenario once at the case entry and retain a short fictional marker on independently readable examples and diagrams. A sourced training example keeps its source identity. “Worked example” names the teaching format; it does not establish whether the scenario is real.

Use `.learning-example-header` for the shared hierarchy and `.learning-summary` for accordion headers. Put the full header, benefit, optional step number and expand/collapse cue inside the native `summary`, so the learning purpose remains visible when closed. Supplementary groups name the subjects they cover before expansion; a count alone does not explain their purpose. Use the existing book icon and mark it decorative. Do not require JavaScript to render headers or toggle disclosures.

### Scope the complete example

Apply the same palette to the whole example: header, disclosure body, tables, captions, applied diagrams and legends. Use `.learning-example` for an explicit wrapper; `.example` and `.worked-example` share the same treatment. The shared classes work on every page without an article-level opt-in. There are no chapter-specific example themes.

Mark applied figures with `.concept-figure--example`, including independently placed figures. Retain the shared accessible figure structure, text equivalent and descriptive caption. The diagram enhancer must preserve the example palette and still presentation. AI assistance within a fictional case remains inside its example boundary; teal panels continue to describe general delivery assistance.

Wrap header text on narrow screens and preserve native keyboard operation and visible focus. Direct links into collapsed content reveal all enclosing disclosures when JavaScript is available. Print reveals example bodies and supplements, hides expand/collapse cues and restores the reader's disclosure state afterwards. Check standalone and compact examples, collapsed and expanded views, diagram contrast, desktop/mobile reading, no-JavaScript operation and print readability on every affected page.

## How AI can help

Use this treatment to make AI assistance recognisable within the activity it supports. Keep the existing white reading surface, typography, navigation and status colours. Teal identifies AI assistance; it does not indicate that work is implemented, correct or approved.

| Token | Value | Use |
| --- | --- | --- |
| `ai-ink` | `#0F666A` | AI assistance labels and field headings; contrast exceeds 6:1 on white and the AI surface |
| `ai-rule` | `#147D82` | Recognisable left rule and framed AI text mark |
| `ai-surface` | `#EEFAFA` | Pale surface for a substantive AI task explanation |
| `ai-border` | `#A7D7D9` | Quiet dividers inside that explanation |

Apply the pattern at three scales:

- **Chapter orientation (`.ai-chapter-map`):** after the existing page map, show “How AI can help in this chapter” with two to four descriptive links to the relevant passages. Keep the existing table of contents as the complete reading route.
- **Task explanation (`.ai-help`):** place a pale teal panel beside the relevant activity. Use the literal label “How AI can help”, a descriptive task heading, and enough detail to identify the inputs, AI action, human checks and retained evidence. Use `.ai-help-facts` for “Give AI”, “AI helps by”, “People check” and “Keep as evidence” when a task needs structured explanation. Highlight existing useful passages rather than repeating them.
- **Short guidance (`.ai-help.ai-help--inline`):** use a slim teal rule and the same label when a short paragraph can explain the assistance and how its result is checked. Keep it on the white reading surface.

Use semantic asides for supporting guidance and preserve existing section anchors, sources, examples, status labels and decision authority. The framed “AI” mark is decorative; the visible text label communicates meaning without colour. Keep links and focus rings blue. Stack structured fields on narrow screens and retain labels and rules in print. The treatment needs no animation or JavaScript.

Reserve this treatment for AI helping the team perform delivery work. Keep guidance about AI inside the delivered product in its existing reference or example treatment, with an explicit explanation of when it applies. Deterministic tests, scanners and pipeline gates retain their own meanings, even when an agent invokes them or summarises their results. Describe proposed benefits as work AI can help with; measure improvements locally.

### Chapter-link alignment and responsive behaviour

Keep the chapter label on its own line, followed by a semantic list of links. Align the label and link list to the same left edge inside the teal rule.

- Above `40rem`, use a wrapping flex row with `align-items: baseline`. Links on the same row share a text baseline. Use `0.25rem` between rows and `1.25rem` between items; let links wrap naturally when the reading column narrows.
- Reset every direct list item with `.ai-chapter-map ul > li { margin: 0; min-width: 0; }`. This selector overrides the article's general `.concept-article li + li` spacing rule. Otherwise, later links inherit a top margin and appear lower than the first link.
- At `40rem` and below, stack the links vertically. Use `0.5rem` vertical padding on each link for comfortable touch spacing; keep list-item margins at zero.
- Preserve blue, underlined links and visible keyboard focus. Use real section anchors so navigation works without JavaScript. In the skills catalogue, following an AI-help link clears active filters when necessary to reveal its target.

Check alignment across all 13 handbook pages at `1440px`, `768px`, `375px` and `320px`. Confirm that links on the same row align, wrapped rows retain consistent spacing, mobile links stack without horizontal overflow and every link reveals its destination. Keep this adjustment in the shared stylesheet rather than adding page-specific offsets.

## Typography

Use a modern enterprise sans-serif stack: `"Inter", "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif` for body text, loaded from Google Fonts (variable, `opsz` + `wght` axes) with `font-feature-settings: "cv02", "cv03", "cv04", "cv11"`. Use `"Space Grotesk", "Inter", "Segoe UI", system-ui, sans-serif` (Google Fonts, `wght 300–700`) for display roles: page/section/subsection headings, the brand identity, eyebrow and figure-number pills, uppercase system labels (page contents heading, status-key intro, page-map captions, table headers, kickers) and task-entry / learning-path card titles. Use `"JetBrains Mono", "Cascadia Code", Consolas, "SFMono-Regular", monospace` (Google Fonts, `wght 400–600`) for code and skill identifiers.

| Role | Desktop size / line height | Weight & styling |
| --- | --- | --- |
| Eyebrow label | 12 / 18 px (`0.75rem`) | 700, uppercase, `0.055em` letter-spacing, accent pill with leading dot |
| Page title (`h1`) | 40 / 46 px (`2.5rem`) | Space Grotesk, 700, `-0.035em` letter-spacing, navy-to-cobalt text gradient |
| Section heading (`h2`) | 27 / 35 px (`1.6875rem`) | Space Grotesk, 700, `-0.025em` letter-spacing, hairline rule with a short gradient accent |
| Subsection heading (`h3`) | 20 / 28 px (`1.25rem`) | Space Grotesk, 650, `-0.015em` letter-spacing |
| Small heading (`h4`) | 17 / 24 px (`1.0625rem`) | 650 |
| Introductory lead (`.lead`) | 19.5 / 32 px (`1.21875rem`) | 400, `--text-secondary` |
| Article body | 17 / 29 px (`1.0625rem`) | 400, `--text-body` |
| Navigation and controls | 14.5 / 22 px (`0.90625rem`) | 500; 600 when selected |
| Metadata and captions | 13.5 / 21 px (`0.84375rem`) | 500 |
| Code and skill tokens | 13.5 / 20 px (`0.84375rem`) | 550 |

At narrow widths, reduce the page title to `2rem` (32 px) and article body to `1rem` (16 px). Implement sizes in `rem` and line heights as unitless ratios so text responds to user settings.

Limit article paragraphs to 65–75 characters per line. Use sentence case for headings and navigation.

## Spacing, elevation and shape

Use a 4 px base with the scale `4, 8, 12, 16, 24, 32, 48, 64` px. Use 8 px between an icon and label, 16 px between paragraphs, 24 px inside panels, and 48 px between major article sections. Reduce section gaps to 36 px on mobile.

Use `6px` (`0.375rem`) corner radii for controls, `10px` (`0.625rem`) for callouts and status panels, `12px` (`0.75rem`) for tables and Method first panels, and `16px` (`1rem`) for diagram frames. Page maps have square edges and no elevation. Reserve pill shapes (`999px`) for status badges, figure numbers and eyebrow tags.

Pair `1px solid var(--border-subtle)` borders with restrained, sleek elevation tokens:
- `--shadow-xs`: `0 1px 2px rgba(15, 35, 75, 0.05), 0 1px 1px rgba(14, 165, 233, 0.04)` for cards, inputs and status keys.
- `--shadow-sm`: `0 8px 22px -8px rgba(15, 35, 75, 0.1), 0 2px 6px -2px rgba(14, 165, 233, 0.07)` for tables, diagram containers and hovered task cards; page maps remain unshadowed.
- `--shadow-md`: `0 16px 38px -12px rgba(15, 35, 75, 0.14), 0 4px 14px -4px rgba(14, 165, 233, 0.1)` for hovered diagram cards and active interactive focus.
- `--shadow-3d`: `0 24px 50px -16px rgba(15, 35, 75, 0.18), 0 8px 20px -8px rgba(14, 165, 233, 0.14)` for the isometric diagram canvas.

## Responsive page layout

Centre the site within a maximum width of `1440px` (`90rem`), including outer padding. Use `32px` outer padding on desktop, `24px` on tablet and `16px` on mobile.

| Viewport | Layout |
| --- | --- |
| `1400px` and wider | Collapsible `248px` (`15.5rem`) left sidebar (collapses to a `52px` / `3.25rem` slim rail), flexible article up to `760px` (`47.5rem`, expanding to `58rem` when sidebar is collapsed), `208px` (`13rem`) right-hand page contents; `40px` (`2.5rem`) column gaps. |
| `1100–1399px` | Collapsible `232px` (`14.5rem`) left sidebar plus flexible article; move "On this page" above the article body in a compact disclosure card. |
| Below `1100px` | Single column; navigation opens from a labelled disclosure bar at the top; "On this page" stays above the article body. |

Use a `64px` sticky translucent white command header (`rgba(255, 255, 255, 0.94)` to `0.86` with `backdrop-filter: blur(20px) saturate(1.5)`), a `2px` cobalt-to-cyan top border accent, a cobalt identity emblem, an organisation pill, and a dynamic `2px` reading-progress bar (`.reading-progress`) along its bottom edge.

## Information architecture and page templates

Every page across the handbook follows a unified, predictable visual order:

1. **Breadcrumb trail** with subtle chevron separators (on all interior pages).
2. **Article header** (`.article-header`) with an uppercase **Eyebrow badge** (`.eyebrow`), **Page title** (`h1`), **Lead summary** (`.lead`) and supporting context.
3. **At-a-glance Page map** (`.page-map`) grouping the main reading destinations with direct links. Its numbers describe reading order, not extra lifecycle stages or approval gates.
4. **Mobile table of contents** (`details.mobile-contents`) for viewports below `1400px`.
5. **Article sections** (`section`) with crisp `h2` dividers, structured `.table-scroll` tables, interactive `.concept-figure` SVG diagrams, and distinct `.callout` (Note) and `.example` (Worked example) panels.
6. **Next-step action card** (`.next-step`) and a consistent **Article footer** (`.article-footer`).

**Tech Scan hub lookup exception:** `tech-scan.html` may replace the separate at-a-glance Page map with its question-led component index immediately after the header and compact mobile contents. Keep direct links to the four component references, the local contents navigation and existing deep-link IDs. This avoids repeating the same route before readers reach the actual choices. Retain page maps on component pages where they organise several decisions; this is not a general exemption for lifecycle or learning pages. Check desktop and mobile reading, keyboard links and preserved fragment positions before accepting the exception.

## Component specifications

| Component | Appearance and behaviour |
| --- | --- |
| Text link | Royal blue (`--accent`), underlined with subtle offset and `1px` thickness. Darkens on hover with stronger underline. |
| Sidebar item | Comfortable `42px` row target with `18px` outline icon. Selected item uses a pure white card (`#FFFFFF`), `--accent` text, a `3px` left bar with a vertical `--accent` → `--accent-2` gradient, `--shadow-xs` and `aria-current="page"`. |
| Page contents | Right-hand sticky rail (`On this page`). Active section uses `--accent` text, font-weight `600`, a `2px` blue left indicator bar and soft blue tint. |
| Page map (`.page-map`) | Editorial ledger with a `1.5px` top rule, `1px` bottom rule, square edges, transparent background and no shadow. Use four columns by default or three for `.page-map--branches`. Hairline dividers separate monospace slate numerals (JetBrains Mono, no pill), bold Space Grotesk headings and direct links. At a reading-container width of `680px` or less, stack items in the same order with horizontal dividers. |
| Task entry & learning path cards (`.task-entry`, `.discovery-path-card`, `.implementation-path-card`) | Responsive card grids on white-to-alabaster surfaces (`#FFFFFF` → `#F8FAFC`) with `1px` border, subtle shadow, bold title in Space Grotesk with animated trailing arrow, and clear workflow descriptions. Learning path cards use a unified, understated cool-slate palette at rest (soft slate pill kicker, `#CBD5E1` top rule, deep navy-slate heading) that highlights to royal blue on hover/focus. |
| Note Callout (`.callout`) | White-to-ice-blue panel (`#FFFFFF` to `#F5F8FF`) with `1px solid var(--accent-border)` and a `4px` solid `--accent` left rule. Includes a royal-blue uppercase pill label (`Note`). |
| Learning example (`.learning-example`, `.example`, `.worked-example`) | Shared Method first header, pale lavender surface, fine outline, plum left rule and framed book mark. Use the same treatment across every page and related tables and applied diagrams. |
| Applied example figure (`.concept-figure--example`) | Shared accessible figure structure with the scoped example palette; flat nodes/canvas, descriptive labels and static default presentation. Keep the application caption and illustrative status visible, with sufficient connector contrast. |
| Sources (`#sources`, `.source-list`) | One final visible numbered list. Keep each work's attribution, adaptation, caveats and links to supported sections inside its canonical entry, not in a separate panel or bibliography. Place the single `.source-check-date` immediately after the Sources heading. Follow [the source-listing standard](writing.md#standardise-source-listings). |
| Status badge (`.status`) | Pill badge (`999px` radius) with `1px` semantic border and subtle fill: `Core` (slate dark), `HITL` (royal blue), `Planned` (amber), `Optional · Recommended` (dashed blue-slate), `One-time setup` (indigo), `Available` (emerald green). |
| Table (`.table-scroll`) | Wrapped in a rounded white card (`0.85rem` radius) with a hairline border and `--shadow-sm`. Features a generous first-column width system (`13.5rem`–`17.5rem` minimum widths depending on content, `white-space: nowrap` for code slugs/stage badges, `overflow-wrap: break-word`), a light header band (`#F7FAFF` → `--surface-selected`) with uppercase primary ink (including `thead th:first-child`) and a `1.5px` `--accent-2` bottom rule, and soft blue row hover highlighting. Worked-example tables inside `.learning-example` override the header band back to lavender (`--example-canvas` / `--example-ink`). |
| Code token (`code`) | Monospace font on pale blue glass (`rgba(219, 234, 254, 0.55)`) with `#0B2454` ink, `1px solid rgba(56, 189, 248, 0.45)` border and `0.35rem` radius. |
| Next-step panel (`.next-step`) | Rounded call-to-action card with a soft blue-tinted surface, `1px solid var(--accent-border)`, subtle shadow and clear action links. |

## Diagrams, icons and purposeful motion

A diagram earns its place by making the topic easier to understand. Choose a clear relationship, sequence or decision to explain, then use the smallest readable visual that conveys it. The blue blueprint styling below is reserved for general topic explanations. Fictional applications follow the scoped example specification above, while sharing accessible markup, legible geometry and text equivalents.

1. **Visual styling of topic SVG diagrams**:
   - **Figure container (`.concept-figure`)**: Pure white card (`#FFFFFF`) with `16px` border radius, `1px solid var(--border-strong)` border, a `2px` cobalt-to-cyan top rule and `--shadow-sm` (lifting to `--shadow-md` on hover).
   - **Figure header (`figcaption`)**: White-to-alabaster top bar with an automatic pill badge (`Figure 1`, `Figure 2`, etc. in royal blue), clear title text, and the right-aligned interactive `.figure-toolbar`.
   - **Technical canvas (`.figure-scroll`)**: Pure white surface with a delicate `18px` dot grid (`radial-gradient(rgba(100, 116, 139, 0.16) 0.85px, transparent 0.85px)`) and `24px` (`1.5rem`) padding. All SVG `viewBox` dimensions include a safe outer margin so node borders and drop shadows never clip.
   - **Standard process nodes (`.d-node`)**: Crisp white cards (`url(#d-grad-node)`: `#FFFFFF` to `#F8FAFC`) with `8px` corner radius, `#64748B` border (`1.5px`), and a soft architectural drop shadow.
   - **Highlighted nodes (`.d-node-accent`)**: Soft blue gradient fill (`url(#d-grad-accent)`: `#EFF6FF` to `#DBEAFE`), `2px` royal blue stroke (`#1D4ED8`), and a subtle pulsing focus glow (`@keyframes d-gate-pulse`).
   - **Decision gates (`.d-decision`)**: Cut-corner octagon shapes with a dedicated decision fill (`url(#d-grad-decision)`: `#F0F7FF` to `#E0F2FE`) and `2px` `#2563EB` stroke so decision points stand out clearly from standard rectangular steps.
   - **Enclosing loops and phase swimlanes (`.d-group`, `.d-boundary`)**: Rounded containers with a tinted fill for groups and a dashed slate border for boundaries, so a dashed line always reads as a boundary rather than a route.
   - **High-contrast SVG typography**:
     - `.d-title`: `15px` bold (`700`) in deep navy-slate (`#0F172A`).
     - `.d-sub`: `13px` medium (`500`) in slate (`#334155`).
     - `.d-label` and `.d-label-accent`: `12.75px` semi-bold/bold (`#1E293B` / `#1D4ED8`) with a `6px` pure white (`#FFFFFF`) stroke halo (`paint-order: stroke fill`) so connector lines never cut through label text.
   - **Connector ink and arrowheads**: Connectors use `#475569` at `1.75px` (`--accent` at `2.25px` for accent routes). Arrowheads take the ink of the line they end, so direction reads as strongly as the route.
   - **Diagram legend footer (`.diagram-key`)**: Explain the line styles, symbols and decision highlights actually used in the figure. Keep the legend concise; do not add decorative keys for relationships the diagram does not contain.
   - **2D legibility floor**: SVG text scales with the drawing, so `site.js` measures the smallest label in each 2D figure and publishes the width that keeps it at `12px` rendered (`--figure-legible-width`, capped at `1.6×` the drawing width). The stylesheet applies it as a screen-only minimum width, so a dense diagram scrolls inside its own `.figure-scroll` frame instead of shrinking its labels. Print resets figure widths.

2. **2D and 3D Isometric Architecture View (`2D` | `3D` switch)**:
   - Every topic diagram (`.concept-figure` and `.agent-flow`, including `data-diagram="static"` figures) provides a segmented **`2D` | `3D`** view switch in its `.figure-toolbar`.
   - **`2D` view**: Preserves the exact, untouched original 2D SVG diagram for clean flat reading and print parity.
   - **`3D` view**: Dynamically generates a true 2:1 isometric architecture SVG (`.iso-3d-svg`):
     - A bounded **floor plate** carries a per-figure isometric grid aligned to the plate corner, with a soft plate shadow, so the drawing sits on a defined surface instead of an endless grid.
     - Enclosing zones (`.d-group`, `.d-boundary`, `.frame`) project flat onto the floor with solid group strokes and dashed boundary strokes, mirroring the 2D semantics, plus wrapped zone titles of at most two lines.
     - Process nodes render as Painter's-algorithm depth-sorted shaded 3D rectangular prisms; highlighted blocks rise higher in cobalt and sky; decision gates render as chamfered 8-sided prisms with a decision badge.
     - Connectors project onto the floor plane and snap to prism footprint edges, with explicit arrowhead polygons drawn above the prisms so direction is never hidden.
     - Node labels render in upright callout cards with leader pins placed by a cost-ordered slot search, so text stays unskewed, never sits behind a neighbouring prism and never crosses the diagram.
     - A generated **legend** lists only the treatments present in that figure (step, highlighted step, decision gate, planned step, dashed route).
     - A density-driven **type scale** (`--iso-type`) keeps labels readable in dense figures.
   - **Defaults and static contract**: Animated topic diagrams default to `3D` (unless `prefers-reduced-motion: reduce` is enabled or the figure is an ultra-wide matrix such as `.fig-ladder-svg`, which defaults to `2D`). Figures marked `data-diagram="static"` receive the `2D | 3D` switch and `Full screen` without forced flow pulses or `Step through` playback. Worked-example figures (`.concept-figure--example`) retain their static flat lavender/plum presentation.

3. **Full-Screen Zoom & Pan Lightbox (`.diagram-lightbox`)**:
   - Every topic diagram toolbar includes a **`Full screen`** button (and double-clicking the diagram canvas opens the same viewer).
   - The light chrome modal provides a synced **`2D` | `3D`** toggle, **`−` / `+`** zoom buttons, live percentage readout, **`Reset`** button, and a dedicated **`Close ✕`** button (plus `Esc` keyboard dismissal).
   - **Dynamic HiDPI vector zoom (`50%`–`400%`)**: Zooming resizes the cloned `<svg>` vector width and height directly (`shape-rendering: geometricPrecision`, `text-rendering: geometricPrecision`) rather than using CSS `transform: scale()`, keeping text and prism edges razor-sharp at every zoom level.
   - **Non-interfering pan**: Click-and-drag pans smoothly via 1:1 `translate(...)` across the stage; clicking or dragging on the canvas or backdrop never closes the modal, only the dedicated `Close ✕` button or `Esc` closes it.

4. **Purposeful animation and interactivity for topic diagrams**:
   - Use motion only when it helps explain sequence, direction, feedback or a decision. Static explanatory figures (`data-diagram="static"`) and worked examples remain calm without automatic playback.
   - **Animated flow signals (`.d-flow-pulse`, `.iso-flow-pulse`, `.iso-signal-orb`)**: Forward connectors on animated diagrams display directional flow pulses and travelling signal orbs in `3D` mode.
   - **Interactive node focus & Step-through**: Hovering or clicking a node highlights it (lifting the 3D prism and callout card); clicking **Step through** steps through nodes and connectors in sequence with a live progress pill (`Step N/M · Label`). While stepping, everything that is not the current step recedes (`0.4` opacity in 2D, `0.38` in 3D) so the reader can see where they are.
   - **User control & Accessibility**: Animated diagrams include a **Pause / Play** control (pausing both CSS animations and SVG `animateMotion`). Pause animations and default to `2D` when `prefers-reduced-motion: reduce` is enabled; print always renders the crisp `2D` diagram and hides the lightbox and toolbars.

5. **Readable labels and references**:
   - Describe actions, decisions and evidence in words. A node reading “Check yearly workflow retries” is understandable without a legend of pointer codes.
   - Apply the same names in the text equivalent, legend, caption, tables and links. Keep machine identifiers in anchors or linked technical records; do not expose them as the diagram's main vocabulary.
   - Retain meaningful step/figure numbers for navigation. Define established method/document abbreviations before using them; shorten or wrap descriptive labels before reducing text size.

## Accessibility target

Target WCAG 2.2 Level AA:
- Minimum text contrast of 4.5:1 for normal text (7:1+ achieved on body prose and diagram titles) and 3:1 for large text and non-text UI/diagram indicators.
- Diagram text renders at `12px` or larger in the 2D view at every viewport, because dense diagrams scroll inside their own frame rather than shrinking.
- Full keyboard navigation, visible `2px` focus outlines with `2px` white offset, skip-to-content link and semantic landmarks.
- Respect `prefers-reduced-motion: reduce` across all CSS transitions and SVG diagram animations.
- Clean print output that expands text equivalents, removes navigation chrome and disables animations.

## Starter implementation tokens

```css
:root {
  color-scheme: light;
  --background: #fbfcfe;
  --surface-card: #ffffff;
  --surface-canvas: #ffffff;
  --surface-subtle: #f3f6fb;
  --surface-muted: #e9eff8;
  --surface-selected: #e8f0ff;
  --surface-accent-subtle: #f2f7ff;
  --example-surface: #f7f4fc;
  --example-canvas: #f0eaf8;
  --example-card: #ffffff;
  --example-ink: #241b35;
  --example-secondary: #5d506d;
  --example-accent: #704699;
  --example-border: #d9cce8;
  --example-rule: #8056a4;
  --example-line: #786785;
  --surface-example: var(--example-surface);
  --text-primary: #0a1630;
  --text-body: #17243f;
  --text-secondary: #3d5070;
  --text-muted: #5c6f8f;
  --border-subtle: rgba(15, 35, 75, 0.1);
  --border-strong: rgba(15, 35, 75, 0.18);
  --border-control: #4a5c7c;
  --accent: #1d4ed8;
  --accent-hover: #1e40af;
  --accent-pressed: #1e3a8a;
  --accent-2: #0ea5e9;
  --accent-cyan: #38bdf8;
  --accent-soft: #dbeafe;
  --accent-2-soft: #e0f2fe;
  --accent-border: rgba(29, 78, 216, 0.3);
  --gradient-accent: linear-gradient(90deg, #1d4ed8 0%, #0ea5e9 55%, #38bdf8 100%);
  --gradient-surface: linear-gradient(160deg, #ffffff 0%, #f5f9ff 100%);
  --glow-accent: 0 12px 32px -12px rgba(29, 78, 216, 0.22), 0 0 0 1px rgba(14, 165, 233, 0.18);
  --indigo: #4338ca;
  --indigo-soft: #eef2ff;
  --indigo-border: #c7d2fe;
  --focus: #2563eb;
  --success-text: #166534;
  --success-bg: #f0fdf4;
  --success-border: #bbf7d0;
  --warning-text: #92400e;
  --warning-bg: #fffbeb;
  --warning-border: #fcd34d;
  --danger-text: #991b1b;
  --danger-bg: #fef2f2;
  --ai-ink: #0f666a;
  --ai-rule: #147d82;
  --ai-surface: #eefafa;
  --ai-border: #a7d7d9;
  --decision-ink: #7c4a03;
  --check-ink: #4c2d85;
  --shadow-xs: 0 1px 2px rgba(15, 35, 75, 0.05), 0 1px 1px rgba(14, 165, 233, 0.04);
  --shadow-sm: 0 8px 22px -8px rgba(15, 35, 75, 0.1), 0 2px 6px -2px rgba(14, 165, 233, 0.07);
  --shadow-md: 0 16px 38px -12px rgba(15, 35, 75, 0.14), 0 4px 14px -4px rgba(14, 165, 233, 0.1);
  --shadow-3d: 0 24px 50px -16px rgba(15, 35, 75, 0.18), 0 8px 20px -8px rgba(14, 165, 233, 0.14);
}
```

## Festive header themes

To celebrate seasonal and cultural occasions (such as Christmas, Chinese New Year, Hari Raya, Singapore National Day and Deepavali) without disturbing long-form reading or diagram legibility, the handbook supports a modular **header-only theme deck** stored in `site/dist/themes/`.

### Isolation rule

Every festive theme **must only affect `.site-header` and its descendants** (`.header-theme-decor`, `.header-inner`, `.identity`, `.identity-icon`, `.header-festive-tag`, `.organisation`, `.reading-progress`). Theme stylesheets must never override `:root`, `body`, `main`, `.sidebar`, `.page-layout`, cards, tables, diagrams or worked examples.

### Folder structure and separate references

Each theme lives as its own separate CSS reference inside `site/dist/themes/`, registered in `site/dist/themes/themes.js`:

| File | Role |
| --- | --- |
| `site/dist/themes/themes.js` | Theme deck manifest defining the admin `activeTheme` flag and the list of available themes (`id`, `label`, `stylesheet`, `greeting`). |
| `site/dist/themes/main.css` | Default white-glass cobalt-to-cyan header theme (`data-header-theme="main"`). |
| `site/dist/themes/christmas.css` | White Christmas festive header theme (`data-header-theme="christmas"`): frosted snow-white glass harmonised with the cool cobalt body using ice-blue/liquid-silver snowflakes, berry-crimson (`#BE123C`) identity emblem and `Season's Greetings` pill, champagne-gold (`#D4AF37`) accents on the EDS pill and top/progress rules, and an animated Santa sleigh and winter-slate reindeer accent. |

### Switching and adding themes

1. **Admin code flag switch:** Change `activeTheme` in `site/dist/themes/themes.js` (for example, `'main'` → `'christmas'`). All handbook pages pick it up automatically via `site.js` without editing HTML files or showing any theme selector UI to readers.
2. **Admin URL preview:** Before flipping `activeTheme`, admins can preview any registered theme on any page via `?theme=<id>` (for example, `?theme=christmas`).
3. **Adding a new festive theme:** Create `site/dist/themes/<id>.css` with every selector scoped under `.site-header[data-header-theme="<id>"]` (honouring `prefers-reduced-motion: reduce` for any decorative motion), then register it in `site/dist/themes/themes.js`.

## Design acceptance checklist

Use this checklist for each changed page; mark items only after verification.

- [ ] The white-based theme explains general topics and processes; each figure improves understanding of the surrounding content.
- [ ] All worked examples use the shared lavender Method first treatment, visible book mark and label, descriptive topic title and appropriate learning benefit; collapsed headers retain the learning purpose.
- [ ] Method first headers retain the method/topic and main journey learning benefit when collapsed; supplementary groups preview their contents.
- [ ] Page maps use the transparent ledger treatment, stack at narrow container widths and link to the intended destinations.
- [ ] Decorative silver borders are not used for meaningful diagram connectors or essential control boundaries; those elements meet the contrast target.
- [ ] No example-specific records or invented results appear in a blue topic diagram; mixed visuals are separated.
- [ ] Diagram labels, captions, accessible descriptions and links use descriptive names rather than invented pointer codes.
- [ ] Shared page chrome, navigation, focus indicators and genuine semantic statuses retain their intended roles.
- [ ] Reading width, typography, wrapping and diagrams remain legible on desktop, tablet, mobile and enlarged text settings.
- [ ] 2D diagram text renders at `12px` or larger at every viewport; dense diagrams scroll inside their own frame with no page-level horizontal overflow.
- [ ] SVG content is unclipped, has an accurate text equivalent and explains connector/decision meanings where needed.
- [ ] Motion serves explanation, has controls where used, honours reduced motion and prints cleanly; learning examples are still by default.
- [ ] The diagram enhancer respects example scope rather than reapplying blueprint effects.
- [ ] The white-based header, canvas, figure chrome, light table headers (including `thead th:first-child`) and light diagram viewer meet WCAG 2.2 AA contrast without overriding worked-example lavender tables.
- [ ] Topic diagrams support clean `2D` (untouched original SVG) and `3D` isometric views via the `2D | 3D` switch; `data-diagram="static"` figures stay non-animated, and `.concept-figure--example` figures keep their static lavender presentation.
- [ ] Full-screen diagram lightbox zooms crisply (`50%`–`400%` via dynamic vector sizing), pans smoothly without accidentally closing on click/drag, syncs `2D | 3D`, and closes cleanly via `Close ✕` or `Esc`.
- [ ] Examples remain distinguishable without colour, without JavaScript and in print; direct links reveal hidden targets with JavaScript, and printing restores disclosure states afterwards.
