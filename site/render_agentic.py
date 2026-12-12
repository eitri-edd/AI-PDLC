"""Render the four checked-in Agentic Development articles; no dependencies."""
import argparse
from html import escape, unescape
import json
from pathlib import Path
import re
from string import Template

SITE = Path(__file__).resolve().parent
CONTENT = SITE / "content/agentic"
DIST = SITE / "dist"

# Public aliases from the previous first-reading layer. The detailed appendix
# already carries its own original IDs; keep aliases next to their new topic.
ALIASES = {
    "overview": {
        "chapter-choose": ["choose-the-work", "choose-the-work-title"],
        "chapter-brief": ["bounded-run", "bounded-run-title"],
        "chapter-loop": ["how-it-works"],
        "chapter-review": ["review-the-run", "review-the-run-title"],
        "next": ["agent-practices", "agent-practices-title"],
    },
    "maturity": {
        "chapter-oversight": ["oversight-start", "oversight-start-title"],
        "chapter-levels": ["oversight-modes", "oversight-modes-title"],
        "chapter-evidence": ["prove-oversight", "prove-oversight-title"],
    },
    "collaboration": {
        "chapter-work-before-session": ["collaboration-start", "collaboration-start-title"],
        "chapter-reproduce-checkpoint": ["handoff-record", "handoff-record-title"],
        "chapter-integrate-and-check": ["collaboration-proof", "collaboration-proof-title"],
    },
    "knowledge": {
        "chapter-work-that-outlasts-the-run": ["learning-start", "learning-start-title"],
        "chapter-test-the-lesson": ["prove-transfer", "prove-transfer-title"],
        "chapter-publish-with-a-way-back": ["publish-the-lesson", "publish-the-lesson-title"],
    },
}


def alias_nodes(ids):
    return "".join(f'<span class="essay-anchor" id="{i}" aria-hidden="true"></span>' for i in ids)


def read(name):
    return (CONTENT / name).read_text(encoding="utf-8")


def build(page, pages, current):
    key = page["key"]
    aliases = ALIASES[key]
    story = read(key + ".html")
    headings = re.findall(r'<section id="(chapter-[a-z0-9-]+)">\s*<h2>([^<]+)</h2>', story)
    if len(headings) < 3 or len({identifier for identifier, _ in headings}) != len(headings):
        raise ValueError(f"{key}: use unique section IDs and plain H2 headings")
    for identifier, ids in aliases.items():
        if identifier != "next":
            original = f'<section id="{identifier}">'
            if original not in story:
                raise ValueError(f"{key}: unknown destination for public aliases: {identifier}")
            story = story.replace(original, original + alias_nodes(ids), 1)
    contents = "".join(f'<li><a href="#{i}">{escape(unescape(label))}</a></li>' for i, label in headings)
    if key == "knowledge":
        contents += '<li><a href="#operating-model">Operate a bounded learning loop</a></li>'
    current_attr = ' aria-current="page"'
    series = "".join(
        f'<li><a href="{p["slug"]}.html"{current_attr if j == current else ""}>'
        f'<span class="essay-number" aria-hidden="true">{j + 1:02}</span> {escape(p["label"])}</a></li>'
        for j, p in enumerate(pages)
    )
    neighbours = pages[1:] if current == 0 else ([pages[current+1]] if current+1 < len(pages) else [pages[0]])
    next_links = alias_nodes(aliases.get("next", [])) + '<p class="essay-kicker">CONTINUE READING</p>'
    next_links += "".join(
        f'<a href="{p["slug"]}.html"><strong>{escape(p["name"])}</strong>'
        f'<span>{escape(p["summary"])}</span></a>' for p in neighbours
    )
    file_href = f'href="{page["slug"]}.html"'
    site_navigation = read("navigation.html").replace(file_href, file_href + ' aria-current="page"', 1)
    if current:
        site_navigation = site_navigation.replace('href="agentic-development-overview.html"', 'href="agentic-development-overview.html" class="nav-parent-active"', 1)
    return Template(read("shell.html")).substitute(
        description=escape(page["dek"], quote=True),
        title=escape(page["name"]),
        headline=escape(page["headline"]),
        chapter=f"{current+1:02}",
        identity=read("identity.html"),
        site_navigation=site_navigation,
        series=series,
        contents=contents,
        story=story,
        next=next_links,
        reference=read(f"reference/{key}.html"),
        sources=read(f"reference/{key}-sources.html"),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if a published chapter is stale")
    check = parser.parse_args().check
    pages = json.loads(read("pages.json"))
    stale = []
    for i, page in enumerate(pages):
        path = DIST / (page["slug"] + ".html")
        rendered = build(page, pages, i)
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != rendered:
                stale.append(path.name)
        else:
            path.write_text(rendered, encoding="utf-8")
    if stale:
        parser.exit(1, "Regenerate Agentic Development: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
