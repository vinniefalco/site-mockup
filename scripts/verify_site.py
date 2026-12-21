#!/usr/bin/env python3
"""End-to-end zero-boilerplate, asset, and link verifier across wg21-news and wg21-website-mockup."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

from PIL import Image

SITE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_NEWS_ROOT = SITE_ROOT.parent / "wg21-news"

FORBIDDEN_BOILERPLATE = (
    "archive index placeholder",
    "committee archive",
    "author of c++ standards proposals tracked",
    "external contributor tracked in the community wire",
    "historical archive entry illustrating",
    "historical archive entry demonstrating",
)

ALLOWED_TAGS = {
    "html", "head", "meta", "title", "link", "script", "body", "div", "span",
    "strong", "a", "header", "img", "h1", "h2", "h3", "h4", "button", "svg",
    "circle", "path", "nav", "main", "section", "aside", "article", "p", "ul",
    "ol", "li", "small", "br", "hr", "em", "code", "pre", "blockquote", "cite",
    "table", "thead", "tbody", "tr", "th", "td", "footer", "input", "select",
    "option", "textarea", "label", "sub", "sup",
}


class SiteHtmlInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.unknown_tags: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        low = tag.lower()
        if low not in ALLOWED_TAGS:
            self.unknown_tags.append(tag)
        attr_map = dict(attrs)
        if low in ("a", "link") and attr_map.get("href"):
            self.hrefs.append(attr_map["href"] or "")
        if low in ("img", "script") and attr_map.get("src"):
            self.srcs.append(attr_map["src"] or "")


def verify_all(news_root: Path, site_root: Path) -> int:
    scripts_dir = news_root / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from frontmatter import CATEGORIES, split_document, validate_frontmatter_document  # type: ignore
    from people import validate_person_document  # type: ignore

    errors: list[str] = []

    # 1. Verify wg21-news people records, synthetic desk disclosures, and 1:1 portraits
    people_dir = news_root / "people"
    person_files = sorted(people_dir.glob("*.md"))
    synthetic_desks: set[str] = set()
    if not person_files:
        errors.append("Zero contributor markdown files found in wg21-news/people/")
    for p_path in person_files:
        raw = p_path.read_text(encoding="utf-8")
        try:
            meta, _ = validate_person_document(raw, people_dir=people_dir)
            if meta["kind"] == "synthetic-desk":
                synthetic_desks.add(str(meta["slug"]))
            if meta["kind"] in ("person", "synthetic-desk"):
                img_path = people_dir / str(meta["portrait"])
                with Image.open(img_path) as im:
                    w, h = im.size
                    if im.format != "JPEG" or abs((w / float(h)) - 1.0) > 0.10:
                        errors.append(f"Invalid portrait dimensions/format on {img_path}: {im.format} {w}x{h}")
        except Exception as exc:
            errors.append(f"Person validation failed ({p_path.name}): {exc}")

    # 2. Verify wg21-news editorials and 16:9 artworks (including optional .<desk-route>.md variants)
    ed_files = sorted((news_root / "output").glob("*/*.md"))
    if not ed_files:
        errors.append("Zero editorial markdown files found in wg21-news/output/")
    for md_path in ed_files:
        raw = md_path.read_text(encoding="utf-8")
        is_alt_desk = "." in md_path.stem
        try:
            meta, _ = validate_frontmatter_document(raw, require_supplement=True, require_artwork=not is_alt_desk)
            ed_desk = str(meta.get("desk_slug") or "")
            if ed_desk and ed_desk not in synthetic_desks:
                errors.append(f"Editorial {md_path.name}: desk_slug {ed_desk!r} does not match a verified synthetic-desk in people/")
            art_val = str(meta.get("artwork") or "")
            if art_val:
                img_path = md_path.parent / art_val
                with Image.open(img_path) as im:
                    w, h = im.size
                    if im.format != "JPEG" or abs((w / float(h)) - (16.0 / 9.0)) > 0.15:
                        errors.append(f"Invalid artwork dimensions/format on {img_path}: {im.format} {w}x{h}")
        except Exception as exc:
            errors.append(f"Editorial validation failed ({md_path.name}): {exc}")

    # 2b. Verify wg21-news talks, desk_slug links, 16:9 thumbnails, and transcripts
    talks_dir = news_root / "talks"
    talk_files = sorted(talks_dir.glob("*.md")) if talks_dir.is_dir() else []
    for t_path in talk_files:
        raw = t_path.read_text(encoding="utf-8")
        try:
            t_meta, t_body, t_supp = split_document(raw)
            for req_k in ("talk_slug", "desk_slug", "desk_route", "talk_title", "speakers", "conference", "conference_slug", "category", "canonical_url", "transcript", "published_at", "model", "artwork", "artwork_alt"):
                if not t_meta.get(req_k):
                    errors.append(f"Talk {t_path.name}: missing required frontmatter key {req_k!r}")
            d_slug = str(t_meta.get("desk_slug") or "")
            if d_slug and d_slug not in synthetic_desks:
                errors.append(f"Talk {t_path.name}: desk_slug {d_slug!r} does not match a verified synthetic-desk in people/")
            if t_meta.get("category") not in CATEGORIES:
                errors.append(f"Talk {t_path.name}: invalid category {t_meta.get('category')!r}")
            if not t_body.startswith("# ") or len(t_supp) != 4:
                errors.append(f"Talk {t_path.name}: invalid body H1 or missing 4-tag XML supplement")
            t_img = talks_dir / str(t_meta.get("artwork") or "")
            with Image.open(t_img) as im:
                w, h = im.size
                if im.format != "JPEG" or abs((w / float(h)) - (16.0 / 9.0)) > 0.15:
                    errors.append(f"Invalid talk thumbnail dimensions/format on {t_img}: {im.format} {w}x{h}")
            t_tx = talks_dir / str(t_meta.get("transcript") or "")
            if not t_tx.is_file():
                errors.append(f"Talk {t_path.name}: missing paired transcript {t_tx}")
        except Exception as exc:
            errors.append(f"Talk validation failed ({t_path.name}): {exc}")

    # 3. Verify every HTML file in wg21-website-mockup (links, img srcs, boilerplate, C++ tag escaping)
    html_files = sorted(site_root.rglob("*.html"))
    if not html_files:
        errors.append("Zero HTML files found in wg21-website-mockup")

    for html_path in html_files:
        rel_html = html_path.relative_to(site_root).as_posix()
        txt = html_path.read_text(encoding="utf-8")
        low_txt = txt.lower()
        for phrase in FORBIDDEN_BOILERPLATE:
            if phrase in low_txt:
                errors.append(f"{rel_html}: contains forbidden boilerplate {phrase!r}")

        inspector = SiteHtmlInspector()
        inspector.feed(txt)
        if inspector.unknown_tags:
            errors.append(f"{rel_html}: unescaped C++ angle bracket / unknown HTML tag(s): {inspector.unknown_tags[:5]}")

        for src in inspector.srcs:
            if src.startswith(("http://", "https://")):
                continue
            clean_src = src.split("?", 1)[0].split("#", 1)[0]
            target = (html_path.parent / clean_src).resolve()
            if not target.is_file():
                errors.append(f"{rel_html}: broken asset src {src!r} -> {target}")

        for href in inspector.hrefs:
            if href.startswith("#") or href.startswith("?"):
                if href.startswith("#") and len(href) > 1:
                    anchor = href[1:]
                    if f'id="{anchor}"' not in txt:
                        errors.append(f"{rel_html}: missing in-page anchor #{anchor}")
                continue
            if href.startswith(("http://", "https://")):
                parsed = urlparse(href)
                if not parsed.scheme or not parsed.netloc:
                    errors.append(f"{rel_html}: malformed external URL {href!r}")
                continue
            clean_href = href.split("?", 1)[0].split("#", 1)[0]
            if not clean_href or clean_href == "./":
                target = html_path.parent / "index.html" if clean_href == "./" else html_path
            else:
                cand = (html_path.parent / clean_href).resolve()
                target = (cand / "index.html") if (href.endswith("/") or cand.is_dir()) else cand
            if not target.is_file():
                errors.append(f"{rel_html}: broken internal href {href!r} -> {target}")

    if errors:
        print(f"VERIFICATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors[:40]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VERIFICATION PASSED: {len(ed_files)} editorials + artworks, "
        f"{len(talk_files)} talk reviews + thumbnails, "
        f"{len(person_files)} people records, {len(html_files)} HTML pages (0 broken links, 0 boilerplate strings).",
        flush=True,
    )
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify wg21-news and wg21-website-mockup integrity.")
    parser.add_argument("--news-root", default=str(DEFAULT_NEWS_ROOT))
    parser.add_argument("--site-root", default=str(SITE_ROOT))
    args = parser.parse_args()
    raise SystemExit(verify_all(Path(args.news_root), Path(args.site_root)))


if __name__ == "__main__":
    main()
