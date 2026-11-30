# AI-SDLC Handbook — Authoring, Design, and Maintenance Guide

This repository contains the **Enterprise Digital Services (EDS) AI-SDLC Handbook** static documentation site (`site/dist/`) together with its governing editorial and design specifications:

- **[`writing.md`](./writing.md)** — Editorial guide defining voice, tone, British English conventions, house terminology, page archetypes, and the separation of requirements, recommendations, and examples.
- **[`design.md`](./design.md)** — Visual design and component guide (Version 0.5): **Editorial Enterprise Light** for topic explanations, **Matte Stone** for fictional learning examples, plus layout, typography, navigation, tables and accessible diagrams.
- **[`site/dist/`](./site/dist/)** — The published static HTML handbook, shared stylesheet (`styles.css`), and progressive enhancement script (`site.js`).

Use this README as the operational reference whenever refining existing pages, updating diagrams or tables, or adding new content to the handbook.

---

## 1. Repository & Page Inventory

All published pages live in `site/dist/` and are organised into two main navigation groups plus a cross-referenced companion page. Archived pages live in `site/archive/` and are not published (see §1.4).

### 1.1 Primary Navigation: AI-SDLC Core (`site/dist/`)

| File | Nav Title | Archetype | Primary Purpose & Scope |
| :--- | :--- | :--- | :--- |
| [`index.html`](./site/dist/index.html) | **Introduction** | Overview / Orientation | Explains why AI changes software delivery, the shifting bottleneck (from typing code to intent, verification, and context), the three handbook layers (*Principles*, *Operating requirements*, *Forge implementation*), and the 6 key pointers. |
| [`transformation.html`](./site/dist/transformation.html) | **Organisation transformation** | Concept + Operating Guide | Guides enterprise IT leaders through specialist teams, shared lifecycle learning, workforce preparation, assurance, accountability and governed agents. A fictional Enterprise Systems Department delivering enterprise systems for medical and logistics divisions measures full service costs, IT delivery responsiveness to business divisions and verified staff reassignment. Worked examples connect T-shaped context ownership, delegated routine agent reviews, informed adoption of fallible agents and enforced human gates. Specialist detail sits in an optional reference. |
| [`concept.html`](./site/dist/concept.html) | **Concepts** | Concept Reference | Defines 8 foundational concepts with animated diagrams: *Intent-driven development*, *Spec-driven development*, *Context engineering*, *Harness engineering*, *Loop engineering*, *Graph engineering* (multi-agent execution with automated decision gates), *Software factories*, and *AI models*. |
| [`agentic-development.html`](./site/dist/agentic-development.html) | **Agentic development** | Concept Reference | First topic: *collaboration and shared agent sessions*. Explains what a session leaves behind at a handover, the three separable dimensions (shared knowledge, execution state, control), five sharing patterns as alternatives, a worked Git handover and an evidence table that keeps observed, documented and unverified claims distinct. |
| [`ai-pdlc.html`](./site/dist/ai-pdlc.html) | **AI-SDLC overview** | Lifecycle Overview | Introduces the two connected loops—**Project Discovery** and **Product implementation**—joined across the middle by the *Handoff* (PRD, UI artefacts, validation and technical evidence) and shared *Context input*, with inner rework loops and production feedback. |
| [`product-discovery.html`](./site/dist/product-discovery.html) | **Project Discovery** | Lifecycle Stage | Guides **Frame → Test → Decide, then prepare delivery** through six practical steps, with research, opportunity selection, business and technical research, seven topic diagrams and a separate matte asset-workflow diagram within the continuous learning journey. Frameworks and advanced guidance are optional references. |
| [`product-implementation.html`](./site/dist/product-implementation.html) | **Product implementation** | Lifecycle Stage | Details the inner delivery loop: readiness package (PRD + UI artefacts + context), the `PRD → TRD → Tasks` artefact chain, the 6 implementation stages (*Plan*, *Slice*, *Implement*, *Verify*, *Release & observe*, *Learn*), separation of duties, and factory modes (*Co-pilot*, *Light factory*, *Dark factory*). |

### 1.2 Primary Navigation: EDS AI Workflow (`site/dist/`)

| File | Nav Title | Archetype | Primary Purpose & Scope |
| :--- | :--- | :--- | :--- |
| [`eds-ai-workflow.html`](./site/dist/eds-ai-workflow.html) | **EDS AI Workflow (Forge)** | Implementation Overview | Maps the AI-SDLC operating model onto Forge v1.0 (formerly Eitri v1.0): the six-stage cycle from PRD handoff to a verified change, the installed-version check, artefact ownership, working principles, harness diagnosis and workflow-health measures. |
| [`eds-po-ba-harness.html`](./site/dist/eds-po-ba-harness.html) | **PO/BA harness** | Procedure / Harness Guide | Explains the 3 paths to produce a structured PRD before engineering begins: *Path 1 (SpecKit)*, *Path 2 (Socratic workflow)*, and *Path 3 (CLARA research)*. |
| [`eds-developer-harness.html`](./site/dist/eds-developer-harness.html) | **Developer harness** | Procedure / Stage Reference | Walks through the Forge v1.0 six-stage cycle: **Clarify**, **Specify**, **Slice**, **Implement**, **Verify** and **Retrospect**, with human sign-offs after Specify and after Slice. Legacy anchors (`#plan`, `#check`, `#do-work`, `#closeout`) still resolve to the matching stages. |

### 1.3 Companion Page (`site/dist/`)

This page shares the same shell and navigation but is no longer linked from the site:

| File | Title | Archetype | Primary Purpose & Scope |
| :--- | :--- | :--- | :--- |
| [`training.html`](./site/dist/training.html) | **Training companion guide** | Training / Curriculum | Practical onboarding guide covering Prerequisites and Lessons 0–2 (foundations, memory stores, RAG/OKF/MCP, and 5-phase context injection). |

The sidebar **Training** entry on every page links to [`training-maintenance.html`](./site/dist/training-maintenance.html), a notice that the training material is under refinement. It has no Sources section, so it is treated as an orientation-only page alongside `index.html`.

### 1.4 Archived Pages (`site/archive/`)

These pages were moved out of the published site on 24 November 2026, ahead of the EDS AI Workflow refactor. The 19-step developer harness and overview were archived the same day, when the live pages moved to the Forge v1.0 six-stage cycle. They are kept for reference only: they are not published, linked or covered by tests, and their shared stylesheet and script links no longer resolve. Their reference-inventory records are kept under `archived_pages` in [`site/reference-checks.json`](./site/reference-checks.json).

| File | Former nav title |
| :--- | :--- |
| [`eds-path-to-production.html`](./site/archive/eds-path-to-production.html) | Path to production |
| [`eds-team-context.html`](./site/archive/eds-team-context.html) | Team context |
| [`eds-skills-catalogue.html`](./site/archive/eds-skills-catalogue.html) | Skills catalogue |
| [`eds-developer-harness-pre-v1.html`](./site/archive/eds-developer-harness-pre-v1.html) | Developer harness (19-step version, kept for reference after the Eitri v1.0 redesign) |
| [`eds-ai-workflow-pre-v1.html`](./site/archive/eds-ai-workflow-pre-v1.html) | EDS AI Workflow overview (19-step version, kept for reference after the Eitri v1.0 update) |

---

## 2. Editorial & Writing Standards (from `writing.md`)

Every content update must follow the rules in [`writing.md`](./writing.md).

### 2.1 Audience & Layer Separation
Write for mixed delivery squads (Product Owners, Business Analysts, Engineers, QA, Security, Risk, and Engineering Managers). Keep the three content layers distinct:
1. **Principles and concepts** — Why the practice matters and what problem it solves (`index.html`, `transformation.html`, `concept.html`).
2. **Operating requirements** — What artefacts, checks, roles, and handoffs must exist (`ai-pdlc.html`, `product-discovery.html`, `product-implementation.html`).
3. **Forge implementation** — How EDS implements those requirements today with specific skills, commands, and pipeline gates (`eds-*.html`, `training.html`).

### 2.2 Voice, Tone, and Language Rules
- **British English**: Use British spelling throughout (*organisation*, *artefact*, *standardise*, *behaviour*, *prioritise*, *catalogue*, *analyse*).
- **Direct, active voice**: Address the reader as *you* or name the specific role (*the Product Owner*, *the tech lead*, *the developer*, *the release owner*).
- **Sentence & paragraph length**: Aim for **15–25 words** per sentence and usually **two to four sentences** per paragraph, following [`writing.md`](./writing.md#sentence-and-paragraph-rules). Keep one main idea per paragraph and connect the explanation naturally.
- **Concrete verbs over buzzwords**: Prefer *specify, test, review, approve, deploy, measure, roll back*. Avoid *unlock, supercharge, revolutionary, seamless, paradigm, game-changing*.
- **Personification boundary**: Describe what a model or agent *generates*, *retrieves*, *checks*, or *executes*. Never write that an AI *believes*, *understands*, *cares*, or *takes responsibility*.

### 2.3 House Terminology

Always use the preferred term consistently across all pages:

| Preferred Term | Usage Rule | Avoid |
| :--- | :--- | :--- |
| **AI-Software Development Lifecycle** (`AI-SDLC`) | Expand on first mention on top-level pages, then use `AI-SDLC`. Keep the repository name and existing URL paths unchanged. | Unexplained switching between `AI-PDLC` and `AI-SDLC` |
| **AI-assisted development** | Use when AI tools help teams design, write, test, or document software. | Confusing with an *AI product* |
| **AI product** or **AI feature** | Use when the delivered software itself uses AI at runtime. | Calling every project an "AI project" |
| **AI agent** | A system that plans or executes multi-step tasks using tools within defined bounds. | Using *agent* for a simple prompt or autocomplete |
| **Artefact** | Any durable output: PRD, TRD, task list, test report, threat model, runbook. | Vague references to "outputs" |
| **Evaluation** | Structured testing of model, prompt, or agent quality against defined criteria. | Calling ad-hoc spot checks "evaluation" |
| **Review** vs **Approval** | **Review** = examining work and giving feedback; **Approval** = formal sign-off by a named role to pass a gate. | Using *review* when a gate requires formal sign-off |

### 2.4 Requirements vs Recommendations vs Examples

Never blur mandatory policy with advice or illustrative scenarios:

1. **Requirements (`must` / `required`)**:
   - Use **only** when backed by a confirmed EDS source document or mandatory gate.
   - Always state **who** is accountable, **what** action is required, **when** it happens, and **what artefact** proves completion.
2. **Recommendations (`should` / `recommended`)**:
   - Use for good practice that teams may adapt. State the trade-off or condition when teams adapt it.
3. **Examples (`Example` callout or explicit label)**:
   - Label clearly as an example. Use neutral, realistic software delivery scenarios (such as an internal service-request portal or CSV export feature).
   - **Never** invent EDS policy names, committee names, mandatory roles, metrics, or approval boards inside an example.
   - Keep fictional application panels, tables and diagrams in the separate Matte Stone theme. Reserve the existing blue diagram treatment for general topic explanations. Follow the [topic and example rules](./writing.md#separate-topic-explanations-from-learning-examples).

Use descriptive names for requirements, findings, decisions and checks throughout reader-facing content. Keep traceability through links and technical records, rather than invented pointer codes. See [descriptive reference names](./writing.md#use-descriptive-names-for-references).

### 2.5 Page Archetype Templates

When creating or refactoring a page, follow its archetype structure from `writing.md`:

- **Concept Page (`concept.html`, `transformation.html`)**:
  1. **Summary** (2–3 sentences: what it is and why it matters)
  2. **Why it matters** (risk reduced or delivery problem solved)
  3. **How it works** (steps, loops, inputs/outputs, animated SVG diagram)
  4. **In practice at EDS** (how roles apply it)
  5. **Common pitfalls** (3–5 specific failure modes and fixes)
  6. **Related pages**
- **Lifecycle Stage Page (`ai-pdlc.html`, `product-discovery.html`, `product-implementation.html`)**:
  Answer in order: *Purpose*, *Entry criteria*, *Activities* (human vs AI tasks), *Outputs & artefacts*, *Exit criteria & approval gates*, *Risks & controls*, and *Hand-off to the next stage*.
- **Procedure / Harness Page (`eds-*.html`)**:
  Include *Goal*, *When to use*, *Prerequisites*, *Numbered steps* (one action per step + expected output), *Verification*, and *Owner / review cycle*.

---

## 3. Visual Design & Technical Standards (from `design.md`)

All pages share [`site/dist/styles.css`](./site/dist/styles.css) and [`site/dist/site.js`](./site/dist/site.js). The current authoring specification is [design.md](./design.md); verify each page against it rather than assuming existing styles already implement every rule.

### 3.1 Colour Palette & Contrast Rules
- **Surfaces**: Crisp alabaster page canvas (`--bg-canvas: #fafcff`), pure white elevated cards and tables (`--bg-surface: #ffffff`), cool slate headers/code blocks (`--bg-subtle: #f3f6fb`), and soft blue active highlights (`--bg-muted: #e8eef7`).
- **Typography**: Deep navy-slate primary ink (`--text-primary: #0f172a`), secondary prose (`--text-secondary: #334155`), and muted captions (`--text-muted: #475569`).
- **Accents & Status Badges**:
  - Royal cobalt primary (`--accent-primary: #1d4ed8`) and indigo secondary (`--accent-secondary: #4338ca`).
  - Semantic status pills (`.status-badge`):
    - `.status-implemented` / `.status-complete` — Emerald (`#047857` on `#ecfdf5`)
    - `.status-planned` — Amber (`#b45309` on `#fffbeb`)
    - `.status-evaluation` — Indigo (`#4338ca` on `#eef2ff`)
    - `.status-draft` — Slate (`#334155` on `#f1f5f9`)
- **Accessibility**: Maintain **WCAG 2.2 AA** minimum contrast (`4.5:1` for body text, `7:1+` target for prose, `3:1` for borders and diagram connectors). Never use colour alone to communicate status.

### 3.2 Page Shell & Collapsible Left Navigation

Every HTML page in `site/dist/` must use the standard 3-zone layout inside `<div class="page-layout">`:

1. **Skip link & Sticky Header** (`<a class="skip-link" href="#main-content">`, `<header class="site-header">`).
2. **Collapsible Left Navigation** (`<aside class="sidebar-left" aria-label="Primary">`):
   - Wrap the navigation in `<details class="site-navigation" open>` so it is **open by default** on all viewports and collapsible into a `3.25rem` slim rail on desktop (`≥ 64rem`).
   - Place `aria-current="page"` on the link for the current page.
   - `site.js` automatically binds `.site-navigation` to toggle `.page-layout.sidebar-collapsed` and updates the `title` and `aria-label`.
3. **Main Article** (`<main id="main-content"> <article>`):
   - Breadcrumb (`<nav class="breadcrumbs" aria-label="Breadcrumb">`)
   - Article header (`<header class="article-header">` with `<p class="eyebrow">`, `<h1>` and `<p class="lead">`; use `<ul class="metadata-bar">` for dates or ownership where useful, without a page status field)
   - Page summary box (`<aside class="page-map" aria-label="Page summary">` with *What this page covers*, *Key takeaways*, and *Read time*)
   - Mobile table of contents (`<details class="mobile-contents">`)
   - Body sections (`<section id="..."><h2>...</h2>...</section>`)
   - Next-step card (`<aside class="next-step" aria-label="Next step">`) and `<footer class="article-footer">`
4. **Right On-Page Contents** (`<aside class="page-contents" aria-label="On this page">`).

### 3.3 Tables & First-Column Width System

Wide multi-column tables must be wrapped in `<div class="table-wrap" role="region" aria-label="..." tabindex="0">` so they scroll horizontally on small screens without breaking the layout.

To prevent the first column from wrapping prematurely on multi-word labels, steps, or skill names, apply the appropriate semantic table class from `styles.css`:

| Table Class | First-Column Width | When to Use |
| :--- | :--- | :--- |
| *(default `table`)* | `min-width: 13.5rem` (`22%–30%`) | Standard 2-to-4 column comparison and reference tables. |
| `.wide-col-first` | `min-width: 15.5rem` (`25%–32%`) | Tables with multi-word stage names, role titles, or artefact labels in column 1. |
| `.step-table` | `min-width: 5.5rem` (col 1), `14rem` (col 2) | Numbered workflow tables where column 1 is a step badge (`Step 1`) and column 2 is the step or command name (`eds-developer-harness.html`). |
| `.skills-table` | `min-width: 15.5rem` (`24%–30%`) | Tables listing hyphenated skill identifiers or slash commands in column 1 (`eds-skills-catalogue.html`, `eds-po-ba-harness.html`). |
| `.pipeline-table` | `min-width: 14.5rem` (`23%–28%`) | CI/CD and release gate tables (`eds-path-to-production.html`). |
| `.stage-table` | `min-width: 14.5rem` (`23%–28%`) | Lifecycle stage breakdown tables (`product-discovery.html`, `product-implementation.html`). |
| `.competency-table` | `min-width: 15rem` (`24%–30%`) | Role and competency matrices (`transformation.html`). |
| `.wide-table` | `min-width: 44rem` overall table | Combine with any class above when a table has 4+ dense columns. |

### 3.4 Animated & Interactive SVG Diagrams

All conceptual and workflow diagrams must be authored as accessible inline SVGs inside `<figure class="concept-figure">` and follow these rules:

Classify the content first. The blue blueprint treatment explains general topics and processes; a fictional application uses the [Matte Stone example treatment](./design.md#topic-diagrams-and-fictional-learning-examples), with an explicit example wrapper/modifier and visible label. Shared figure structure does not imply shared colours or motion. Use descriptive action and decision names in both modes; split mixed topic/example visuals.

1. **Top Caption & Reading Guide**:
   - Place `<figcaption>` **at the top** of `<figure class="concept-figure">` with a `<span class="figure-number">Figure N</span>` badge and title.
   - Immediately follow with a collapsed `<details class="figure-reading"><summary>How to read this diagram</summary>...</details>`.
2. **Interactive SVG Container**:
   - Place the `<svg>` inside `<details class="diagram-detail" open>` and `<div class="diagram-scroll">`.
   - Include `<title id="...">` and `<desc id="...">` linked via `aria-labelledby` on the `<svg>`.
3. **Standard SVG Classes (`styles.css` + `site.js`)**:
   - **Containers & boundaries**: `.d-boundary` (outer loop/system container, `#f8fafc` fill, dashed border) and `.d-group` (inner stage/loop container).
   - **Nodes**: `.d-node`, `.d-node-accent` and `.d-decision` identify standard steps, emphasis and decisions. Topic diagrams use the blue styling in `design.md`; example diagrams override fills, outlines and effects with Matte Stone. Add `data-step="1"`, `data-step="2"`, etc. on `<g>` nodes when a reader-controlled **Step through** action helps explain sequence.
   - **Connectors & Animation**:
     - `.d-line` and `.d-line-accent` show forward paths; `.d-dash` shows feedback, rework or conditional paths. Explain their meaning in text.
     - Topic diagrams can use flow animation when it teaches the relationship. Learning examples are still by default; ensure the shared enhancer does not add blue gradients, glows, elevation or automatic pulses to them. Follow the theme-specific behaviour in `design.md`.
   - **High-Contrast Typography**:
     - `.d-title` (`13.5px`, weight `700`, `#0f172a`) for node headings.
     - `.d-sub` (`11.5px`, weight `500`, `#1e293b`) for node subtitles.
     - `.d-label` (`11.5px`, weight `600`, `#0f172a` with a `3px` `#fafcff` paint-order halo so labels remain legible even when crossing connector lines).
4. **Reduced Motion**:
   - All CSS keyframe animations and JS flow pulses automatically respect `@media (prefers-reduced-motion: reduce)` and can be paused at any time via the diagram toolbar.

---

## 4. Step-by-Step Workflow for Updating or Adding Content

### Step 1: Plan the Change Against the Three Layers
1. Identify whether the change belongs to **Principles & concepts** (`index.html`, `transformation.html`, `concept.html`), **Operating requirements** (`ai-pdlc.html`, `product-discovery.html`, `product-implementation.html`), or **Forge implementation** (`eds-*.html`, `training.html`).
2. Check whether the update introduces a **Requirement** (`must`—requires a confirmed EDS source), a **Recommendation** (`should`), or an **Example** (must be explicitly labelled and use fictional product scenarios).

### Step 2: Author or Update the HTML Structure
1. Use semantic headings (`<h2>` with a kebab-case `id`, followed by `<h3>` where needed). Never skip heading levels.
2. Update both the `<details class="mobile-contents">` list and the right-hand `<aside class="page-contents">` list whenever you add, rename, or remove an `<h2>` section.
3. If adding a new page, add its link to `<details class="site-navigation" open>` across **all** HTML files in `site/dist/` so navigation stays identical site-wide.
4. Update the *Last updated* date after a substantive review, where displayed. Page status metadata is not required; do not add editorial status fields or badges to page headers or description metadata.

### Step 3: Add or Refine Callouts, Tables, and Diagrams
- **Callouts**: Use `<aside class="callout callout-note|callout-tip|callout-warning|callout-danger|callout-example">` with `<p class="callout-title">`. Keep callouts to 2–4 sentences and never stack two callouts back-to-back.
- **Tables**: Wrap in `<div class="table-wrap" role="region" aria-label="..." tabindex="0">` and apply the appropriate first-column width class (`.wide-col-first`, `.step-table`, `.skills-table`, `.pipeline-table`, `.stage-table`, or `.competency-table`).
- **Diagrams**: Follow the shared figure structure and readable text classes, then apply the topic or example theme according to content. Verify that loops are visually enclosed where relevant and that labels explain their meaning without invented reference codes. See [diagram purpose and styling](./design.md#diagrams-icons-and-purposeful-motion).

### Step 4: Run the Pre-Publication Checklist

Before considering any content or design update complete, verify every item below:

- [ ] **Layer & source accuracy (`writing.md`)**: Requirements (`must`), recommendations (`should`), and examples are clearly separated; no EDS committees, roles, or policies are invented inside examples.
- [ ] **Language & tone (`writing.md`)**: British English spelling is used throughout; sentences average 15–25 words; active voice and house terminology (`AI-SDLC`, `artefact`, `evaluation`, `review` vs `approval`) are used consistently.
- [ ] **Readable references (`writing.md`)**: Pointers use descriptive names across text, tables, diagrams and links; existing anchors and technical traceability are preserved.
- [ ] **Topic versus example (`design.md`)**: Blue diagrams explain general content. Fictional application content uses the labelled Matte Stone treatment throughout its panels, tables and diagrams, with static default presentation.
- [ ] **Navigation & ToC sync (`design.md`)**: `<details class="site-navigation" open>` is present and collapsible on all pages; `aria-current="page"` is set on the active page; mobile and desktop "On this page" links match all `<h2>` IDs.
- [ ] **Table readability (`design.md`)**: Every multi-column table is inside `.table-wrap` and uses the appropriate table class so first-column labels do not wrap awkwardly.
- [ ] **Diagram legibility & motion (`design.md`)**: Each SVG has `<title>`, `<desc>`, a text equivalent and high-contrast labels. Motion/controls fit its purpose and theme; the enhancer respects example styling and reduced motion.
