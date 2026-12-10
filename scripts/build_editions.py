from argparse import ArgumentParser
from datetime import date, timedelta
from pathlib import Path


SITE_URL = "https://ezitsu.github.io/undercurrent"
ARCHIVE_MARKER = "<!--__ARCHIVE__-->"
EDITION_PATTERN = "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].html"


def render_archive(edition, recent_editions):
    links = []
    for published in recent_editions:
        current = ' aria-current="page"' if published == edition else ""
        links.append(
            f'<li><a href="{published}.html"{current}>'
            f'<time datetime="{published}">{published}</time></a></li>'
        )
    return (
        '<nav class="edition-archive" aria-labelledby="edition-archive-title">\n'
        '        <h2 id="edition-archive-title">최근 7일 발행본</h2>\n'
        f'        <ul>{"".join(links)}</ul>\n'
        '      </nav>'
    )


def main():
    parser = ArgumentParser(description="Build dated editions, the recent-edition footer, and the homepage.")
    parser.add_argument("edition", nargs="?", type=date.fromisoformat, help="Date of a new edition to publish")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    editions = {date.fromisoformat(path.stem) for path in root.glob(EDITION_PATTERN)}
    if args.edition:
        editions.add(args.edition)
    if not editions:
        parser.error("Specify the date of the first edition.")

    latest = max(editions)
    start = latest - timedelta(days=6)
    recent = sorted((edition for edition in editions if edition >= start), reverse=True)
    pages = {}
    for edition in sorted(editions):
        template = root / "_src" / f"{edition}.html"
        if not template.is_file():
            parser.error(f"Missing edition source: {template.relative_to(root)}")
        source = template.read_text(encoding="utf-8")
        if source.count(ARCHIVE_MARKER) != 1:
            parser.error(f"Expected one archive marker in {template.relative_to(root)}")
        pages[root / f"{edition}.html"] = source.replace(
            "__OG_BASE__", f"{SITE_URL}/{edition}."
        ).replace(ARCHIVE_MARKER, render_archive(edition, recent))
    pages[root / "index.html"] = pages[root / f"{latest}.html"]

    for path, content in pages.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
