#!/usr/bin/env python3
"""Deterministic zero-boilerplate static site builder for wg21-website-mockup.

Reads all monthly editorials, 16:9 graphite artwork, root people/ contributor
profiles + 1:1 portraits, monthly curation manifests (mailing-index.yaml), and
live-polled Community Wire RSS items directly from sibling repository wg21-news.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from typing import Any

import yaml

SITE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_NEWS_ROOT = SITE_ROOT.parent / "wg21-news"

EDITORIAL_DISCLAIMER_TEXT = (
    "Written by a synthetic WG21 National Body representative - a composite persona "
    "modeled through an automated, machine-assisted pipeline. Opinions expressed belong "
    "to the persona rather than any real person or organization, and machine-assisted "
    "analysis may contain errors."
)

CATEGORY_SLUGS: dict[str, str] = {
    "Core Language": "core-language",
    "Standard Library": "standard-library",
    "Concurrency & Async": "concurrency-and-async",
    "Contracts & Safety": "contracts-and-safety",
    "Reflection & Compile-Time": "reflection-and-compile-time",
    "Unicode & Text": "unicode-and-text",
    "Numerics & Performance": "numerics-and-performance",
    "Tooling, Modules & ABI": "tooling-modules-and-abi",
    "Committee & ISO Process": "committee-and-iso-process",
    "C Compatibility": "c-compatibility",
}

DISPOSITION_MAP: dict[str, tuple[str, str]] = {
    "adopted": ("Adopted", "pill-green"),
    "forwarded": ("Forwarded", "pill-blue"),
    "rejected": ("Rejected", "pill-red"),
    "in-review": ("In Review", "pill-blue"),
}

TABLE_SEP_RE = re.compile(r"^\|?[\s:|-]+\|[\s:|-]*$")
PAPER_CITATION_RE = re.compile(r"\b([PN]\d{4}(?:R\d+)?)\b")


def slugify(name: str) -> str:
    norm = unicodedata.normalize("NFD", str(name or ""))
    folded = "".join(ch for ch in norm if unicodedata.category(ch) != "Mn")
    folded = folded.replace("'", "").replace("\u2019", "").lower()
    return re.sub(r"[^a-z0-9]+", "-", folded).strip("-")


def esc(text: str) -> str:
    return (
        str(text or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )


def format_short_date(iso_date: str) -> str:
    try:
        d = dt.date.fromisoformat(str(iso_date)[:10])
        return f"{d.strftime('%b')} {d.day}"
    except Exception:
        return str(iso_date)


def format_long_date(iso_date: str) -> str:
    try:
        d = dt.date.fromisoformat(str(iso_date)[:10])
        return f"{d.strftime('%b')} {d.day}, {d.year}"
    except Exception:
        return str(iso_date)


def format_masthead_date(iso_date: str) -> str:
    try:
        d = dt.date.fromisoformat(str(iso_date)[:10])
        return f"{d.strftime('%b').upper()} {d.day}, {d.year}"
    except Exception:
        return "DEC 19, 2026"


def wg_pill_info(wg: str) -> tuple[str, str]:
    u = (wg or "").strip().upper()
    if u == "EWG":
        return "pill-ewg", "EWG"
    if u == "LEWG":
        return "pill-lewg", "LEWG"
    if u == "CWG":
        return "pill-cwg", "CWG"
    if u == "LWG":
        return "pill-lwg", "LWG"
    if u.startswith("SG"):
        return "pill-sg", u
    return "pill-wg21", "Plenary"


def render_wg_pills_html(groups: list[str]) -> str:
    items = groups if groups else ["WG21"]
    seen: list[str] = []
    parts: list[str] = []
    for g in items:
        cls, lbl = wg_pill_info(g)
        if lbl not in seen:
            seen.append(lbl)
            parts.append(f'<span class="pill {cls}">{esc(lbl)}</span>')
    return "".join(parts)


def load_news_corpus(news_root: Path) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]], dict[str, dict[str, Any]], list[dict[str, Any]]]:
    scripts_dir = news_root / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from frontmatter import extract_headline, split_document  # type: ignore

    people_by_slug: dict[str, dict[str, Any]] = {}
    alias_to_slug: dict[str, str] = {}
    people_dir = news_root / "people"
    for md_path in sorted(people_dir.glob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        if not raw.startswith("---\n"):
            continue
        end_idx = raw.find("\n---\n", 4)
        if end_idx == -1:
            continue
        meta = yaml.safe_load(raw[4:end_idx]) or {}
        bio = raw[end_idx + 5 :].strip()
        sl = str(meta.get("slug") or md_path.stem).strip()
        meta["slug"] = sl
        meta["bio"] = bio
        people_by_slug[sl] = meta
        alias_to_slug[sl] = sl
        alias_to_slug[slugify(meta.get("name", ""))] = sl
        for al in meta.get("aliases") or []:
            alias_to_slug[slugify(str(al))] = sl

    feeds_path = news_root / "feeds" / "community-wire.yaml"
    feed_items: list[dict[str, Any]] = []
    if feeds_path.is_file():
        loaded_feeds = yaml.safe_load(feeds_path.read_text(encoding="utf-8")) or {}
        for item in loaded_feeds.get("items") or []:
            it = dict(item)
            raw_sl = slugify(it.get("author", ""))
            resolved_sl = alias_to_slug.get(raw_sl) or alias_to_slug.get(it.get("author_slug", ""), raw_sl)
            it["author_slug"] = resolved_sl
            if resolved_sl in people_by_slug:
                it["author"] = people_by_slug[resolved_sl]["name"]
            feed_items.append(it)

    out_root = news_root / "output"
    mailing_dirs = sorted([d for d in out_root.iterdir() if d.is_dir()], key=lambda p: p.name, reverse=True)
    mailing_manifests: dict[str, dict[str, Any]] = {}
    all_editorials: list[dict[str, Any]] = []

    for m_dir in mailing_dirs:
        m_id = m_dir.name
        idx_file = m_dir / "mailing-index.yaml"
        manifest = yaml.safe_load(idx_file.read_text(encoding="utf-8")) if idx_file.is_file() else {"mailing": m_id}
        mailing_manifests[m_id] = manifest

        priority_order: list[str] = []
        for k in ("lead_paper",):
            if manifest.get(k):
                priority_order.append(str(manifest[k]).upper())
        for k in ("sublead_papers", "most_debated_papers", "desk_papers"):
            for p in manifest.get(k) or []:
                pu = str(p).upper()
                if pu not in priority_order:
                    priority_order.append(pu)

        month_items: list[dict[str, Any]] = []
        for md_path in sorted(m_dir.glob("*.md")):
            raw_doc = md_path.read_text(encoding="utf-8")
            meta, body, supp = split_document(raw_doc)
            pid = str(meta["paper_id"]).strip().upper()
            cat_label = str(meta["category"]).strip()
            cat_slug = CATEGORY_SLUGS.get(cat_label, slugify(cat_label))
            disp_raw = str(meta.get("disposition") or "in-review").strip().lower()
            disp_key = disp_raw if disp_raw in DISPOSITION_MAP else "in-review"
            disp_label, disp_cls = DISPOSITION_MAP[disp_key]

            canon_authors: list[str] = []
            author_slugs: list[str] = []
            for a in meta.get("paper_authors") or []:
                a_sl = alias_to_slug.get(slugify(str(a)), slugify(str(a)))
                a_name = people_by_slug[a_sl]["name"] if a_sl in people_by_slug else str(a).strip()
                if a_sl not in author_slugs:
                    author_slugs.append(a_sl)
                    canon_authors.append(a_name)

            raw_takeaways = [ln.strip() for ln in (supp.get("takeaways") or "").splitlines() if ln.strip()]
            clean_takeaways = [re.sub(r"^-\s+", "", ln) for ln in raw_takeaways]

            art_rel = str(meta.get("artwork") or "").strip()
            has_art = bool(art_rel and (m_dir / art_rel).is_file())
            site_art_rel = f"assets/artwork/{pid.lower()}-artwork.jpg" if has_art else ""

            month_items.append(
                {
                    "paperId": pid,
                    "mailing": m_id,
                    "paperTitle": str(meta.get("paper_title") or pid),
                    "authors": canon_authors,
                    "authorSlugs": author_slugs,
                    "groups": [str(g) for g in (meta.get("groups") or ["WG21"])],
                    "disposition": disp_key,
                    "dispositionLabel": disp_label,
                    "dispositionClass": disp_cls,
                    "category": cat_slug,
                    "categoryLabel": cat_label,
                    "wg21Url": str(meta.get("wg21_url") or f"https://wg21.org/mailing/{m_id}/{pid}/"),
                    "canonicalUrl": str(meta.get("canonical_url") or ""),
                    "publishedAt": str(meta.get("published_at") or ""),
                    "model": str(meta.get("model") or ""),
                    "headline": extract_headline(body),
                    "wireHeadline": supp.get("wire-headline") or extract_headline(body),
                    "summary": supp.get("summary") or "",
                    "takeaways": clean_takeaways,
                    "artworkCaption": supp.get("artwork-caption") or "",
                    "artwork": site_art_rel,
                    "artworkAlt": str(meta.get("artwork_alt") or f"Graphite editorial illustration for {pid}"),
                    "srcArtworkPath": str((m_dir / art_rel).resolve()) if has_art else "",
                    "bodyMarkdown": body,
                }
            )

        rank_lookup = {pid: idx for idx, pid in enumerate(priority_order)}
        month_items.sort(key=lambda item: (rank_lookup.get(item["paperId"], 9999), item["paperId"]))
        all_editorials.extend(month_items)

    return all_editorials, people_by_slug, mailing_manifests, feed_items


def sync_binary_assets(
    editorials: list[dict[str, Any]],
    people_by_slug: dict[str, dict[str, Any]],
    news_root: Path,
    site_root: Path,
) -> tuple[int, int]:
    art_dest_dir = site_root / "assets" / "artwork"
    port_dest_dir = site_root / "assets" / "portraits"
    art_dest_dir.mkdir(parents=True, exist_ok=True)
    port_dest_dir.mkdir(parents=True, exist_ok=True)

    art_count = 0
    for ed in editorials:
        src = ed.get("srcArtworkPath")
        if src and Path(src).is_file():
            dest = art_dest_dir / f"{ed['paperId'].lower()}-artwork.jpg"
            shutil.copy2(src, dest)
            art_count += 1

    port_count = 0
    for sl, rec in sorted(people_by_slug.items()):
        rel_p = str(rec.get("portrait") or "").strip()
        if not rel_p:
            continue
        src_p = news_root / "people" / rel_p
        if src_p.is_file():
            dest_p = port_dest_dir / f"{sl}-graphite-portrait.jpg"
            shutil.copy2(src_p, dest_p)
            port_count += 1

    return art_count, port_count


class RichTextFormatter:
    """Escape HTML safely and render inline Markdown, paper links, and contributor links."""

    def __init__(
        self,
        editorials: list[dict[str, Any]],
        people_by_slug: dict[str, dict[str, Any]],
    ) -> None:
        self.paper_urls: dict[str, str] = {e["paperId"]: e["wg21Url"] for e in editorials}
        self.base_paper_urls: dict[str, str] = {}
        for e in editorials:
            m_base = re.match(r"^([PN]\d{4})R\d+$", e["paperId"])
            if m_base and m_base.group(1) not in self.base_paper_urls:
                self.base_paper_urls[m_base.group(1)] = e["wg21Url"]
        # Sort person names longest-first for clean non-overlapping matching
        person_pairs: list[tuple[str, str]] = []
        for sl, rec in people_by_slug.items():
            if rec.get("kind") == "person":
                nm = str(rec["name"]).strip()
                if len(nm) >= 5:
                    person_pairs.append((nm, sl))
        person_pairs.sort(key=lambda pair: len(pair[0]), reverse=True)
        self.person_pairs = person_pairs

    def paper_href(self, pid: str) -> str:
        u = pid.upper()
        if u in self.paper_urls:
            return self.paper_urls[u]
        if u in self.base_paper_urls:
            return self.base_paper_urls[u]
        return f"https://wg21.link/{u.lower()}"

    def format_inline(
        self,
        text: str,
        *,
        rel_prefix: str = "",
        link_people: bool = False,
    ) -> str:
        placeholders: list[str] = []

        def _stash(html_frag: str) -> str:
            placeholders.append(html_frag)
            return f"\x00P{len(placeholders) - 1}\x00"

        escaped = esc(text)

        # 1. Stash inline code spans first so symbols/IDs inside backticks stay untouched
        escaped = re.sub(
            r"`([^`]+)`",
            lambda m: _stash(f"<code>{m.group(1)}</code>"),
            escaped,
        )

        # 2. Bold and italic
        escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
        escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)

        # 3. Link paper/document IDs (P####R#, P####, N####)
        def _replace_pid(m: re.Match[str]) -> str:
            pid = m.group(1)
            href = self.paper_href(pid)
            return _stash(f'<a class="paper-id-link" href="{esc(href)}" target="_blank" rel="noopener">{esc(pid)}</a>')

        escaped = PAPER_CITATION_RE.sub(_replace_pid, escaped)

        # 4. Optionally link known contributor names once per block (summaries/captions)
        if link_people:
            for nm, sl in self.person_pairs:
                esc_nm = esc(nm)
                pat = re.compile(rf"(?<![\w/])({re.escape(esc_nm)})(?![\w/])")
                if pat.search(escaped):
                    link_html = f'<a class="person-link" href="{rel_prefix}people/{sl}/">{esc_nm}</a>'
                    escaped = pat.sub(lambda _: _stash(link_html), escaped, count=1)

        return re.sub(r"\x00P(\d+)\x00", lambda m: placeholders[int(m.group(1))], escaped)

    def render_prose(self, body_md: str, *, rel_prefix: str) -> str:
        lines = body_md.replace("\r\n", "\n").splitlines()
        if lines and lines[0].startswith("# "):
            lines = lines[1:]

        out_blocks: list[str] = []
        i = 0
        after_hr = False
        n = len(lines)

        while i < n:
            line = lines[i].strip()
            if not line:
                i += 1
                continue

            if line == "---":
                out_blocks.append('<hr class="editorial-hr">')
                after_hr = True
                i += 1
                continue

            # Bullet list block
            if line.startswith("- ") or line.startswith("* "):
                items: list[str] = []
                while i < n and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("* ")):
                    item_txt = lines[i].strip()[2:].strip()
                    items.append(f"<li>{self.format_inline(item_txt, rel_prefix=rel_prefix)}</li>")
                    i += 1
                out_blocks.append("<ul>" + "".join(items) + "</ul>")
                continue

            # Pipe table block
            if line.startswith("|") and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()):
                header_cells = [c.strip() for c in line.strip("|").split("|")]
                i += 2
                body_rows: list[list[str]] = []
                while i < n and lines[i].strip().startswith("|"):
                    r_line = lines[i].strip()
                    if TABLE_SEP_RE.match(r_line):
                        i += 1
                        continue
                    body_rows.append([c.strip() for c in r_line.strip("|").split("|")])
                    i += 1
                thead_html = "<thead><tr>" + "".join(
                    f"<th>{self.format_inline(c, rel_prefix=rel_prefix)}</th>" for c in header_cells
                ) + "</tr></thead>"
                tbody_html = "<tbody>" + "".join(
                    "<tr>" + "".join(f"<td>{self.format_inline(c, rel_prefix=rel_prefix)}</td>" for c in row) + "</tr>"
                    for row in body_rows
                ) + "</tbody>"
                out_blocks.append(f'<div class="editorial-table-wrap"><table>{thead_html}{tbody_html}</table></div>')
                continue

            # Paragraph (collect contiguous non-blank, non-special lines)
            para_lines = [line]
            i += 1
            while i < n:
                nxt = lines[i].strip()
                if not nxt or nxt == "---" or nxt.startswith("- ") or nxt.startswith("* ") or (
                    nxt.startswith("|") and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip())
                ):
                    break
                para_lines.append(nxt)
                i += 1
            para_txt = " ".join(para_lines)

            if after_hr:
                out_blocks.append(f'<p class="editorial-colophon">{self.format_inline(para_txt, rel_prefix=rel_prefix)}</p>')
            elif para_txt.startswith("**") and para_txt.endswith("**") and "**" not in para_txt[2:-2]:
                inner = para_txt[2:-2].strip()
                out_blocks.append(f'<p class="lead-in"><strong>{self.format_inline(inner, rel_prefix=rel_prefix)}</strong></p>')
            else:
                out_blocks.append(f"<p>{self.format_inline(para_txt, rel_prefix=rel_prefix)}</p>")

        return "\n".join(out_blocks)


def render_shell_header(
    *,
    rel_prefix: str,
    active_nav: str,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
) -> str:
    home_cls = ' class="active"' if active_nav == "home" else ""
    ed_cls = ' class="active"' if active_nav == "editorials" else ""
    home_href = "./" if rel_prefix == "" else rel_prefix
    ed_href = f"{rel_prefix}monitor/"

    b_links = "\n        &nbsp;&bull;&nbsp;\n        ".join(
        f'<a href="{rel_prefix}monitor/{esc(it["mailing"])}/{esc(it["paperId"])}/">{esc(it["wireHeadline"])}</a>'
        for it in breaking_items
    )

    return f"""  <div class="breaking-bar">
    <div class="container breaking-inner">
      <span class="breaking-badge"><span class="pulse-dot"></span> {esc(active_mailing)} Mailing</span>
      <div class="breaking-text">
        <strong>LATEST:</strong>
        {b_links}
      </div>
    </div>
  </div>

  <header class="topbar">
    <div class="masthead-wrap">
      <div class="masthead-frame" aria-hidden="true"></div>
      <div class="container">
        <div class="masthead-row">
          <div class="brand">
            <img src="{rel_prefix}assets/wg21-gold-logo.svg" alt="The WG21 Monitor">
            <div>
              <div class="brand-line">
                <h1 class="brand-name">The <span>WG21</span> Monitor:</h1>
                <span class="brand-tag">machine-assisted analysis of C++ standardization</span>
              </div>
              <div class="brand-disclosure"><strong>Independent of ISO &amp; the Committee</strong><span class="disclosure-pub"> &middot; Published by <a href="https://cppalliance.org" target="_blank" rel="noopener">The C++ Alliance</a></span><span class="disclosure-end"> &middot; No Endorsement, No Control</span></div>
            </div>
          </div>
          <div class="masthead-meta">
            <span>{esc(masthead_date)}</span>
            <span>&bull;</span>
            <span>DRAFT: C++29</span>
            <span>&bull;</span>
            <span>JAN 14 CUTOFF (25D 19H)</span>
            <button class="btn-nav btn-icon" id="themeToggle" type="button" aria-label="Switch to dark theme" title="Switch to dark theme">
              <svg class="icon-sun" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <circle cx="12" cy="12" r="4"></circle>
                <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"></path>
              </svg>
              <svg class="icon-moon" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79z"></path>
              </svg>
            </button>
            <button class="btn-nav" type="button">Sign In</button>
          </div>
        </div>
      </div>
    </div>

    <div class="container">
      <nav class="nav-row" aria-label="Main navigation">
        <div class="nav-links">
          <a href="{home_href}"{home_cls}>Home</a>
          <a href="{ed_href}"{ed_cls}>Editorials</a>
          <a href="https://wg21.org/mailing/" target="_blank" rel="noopener">Papers</a>
          <a href="https://lists.wg21.org" target="_blank" rel="noopener">Discussion</a>
          <a href="https://wg21.org/a/" target="_blank" rel="noopener">Agora</a>
          <a href="https://wg21.org/books/" target="_blank" rel="noopener">Books</a>
          <a href="https://wg21.org/community/" target="_blank" rel="noopener">Community</a>
          <a href="https://wg21.org/about/" target="_blank" rel="noopener">About</a>
        </div>
        <a class="btn-gold" href="https://wg21.org/mailing/" target="_blank" rel="noopener">Enhanced Mailings &rarr;</a>
      </nav>
    </div>
  </header>"""


FOOTER_HTML = """  <footer>
    <div class="container">
      <div>This site is not affiliated with ISO or the C++ Standards Committee. This site is an independent project by the C++ Alliance. &copy; 2026 All rights reserved.</div>
      <div class="footer-links">
        <a href="https://wg21.org/terms-of-service/" target="_blank" rel="noopener">Terms of Service</a>
        <a href="https://wg21.org/privacy-policy/" target="_blank" rel="noopener">Privacy Policy</a>
        <a href="https://wg21.org/terms-of-service/#attributions" target="_blank" rel="noopener">Attributions</a>
      </div>
    </div>
  </footer>"""

THEME_SCRIPT_HTML = """  <script>
    const themeBtn = document.getElementById('themeToggle');
    themeBtn.addEventListener('click', () => {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      if (isDark) {
        document.documentElement.removeAttribute('data-theme');
        try { localStorage.setItem('wg21-theme', 'light'); } catch(e) {}
        themeBtn.setAttribute('aria-label', 'Switch to dark theme');
        themeBtn.setAttribute('title', 'Switch to dark theme');
      } else {
        document.documentElement.setAttribute('data-theme', 'dark');
        try { localStorage.setItem('wg21-theme', 'dark'); } catch(e) {}
        themeBtn.setAttribute('aria-label', 'Switch to light theme');
        themeBtn.setAttribute('title', 'Switch to light theme');
      }
    });
  </script>"""


def format_author_links_html(authors: list[str], slugs: list[str], rel_prefix: str) -> str:
    return ", ".join(
        f'<a class="person-link" href="{rel_prefix}people/{esc(sl)}/">{esc(nm)}</a>'
        for nm, sl in zip(authors, slugs)
    )


def write_editorials_data_js(editorials: list[dict[str, Any]], site_root: Path) -> None:
    exported = []
    for ed in editorials:
        exported.append(
            {
                "paperId": ed["paperId"],
                "mailing": ed["mailing"],
                "paperTitle": ed["paperTitle"],
                "authors": ed["authors"],
                "authorSlugs": ed["authorSlugs"],
                "groups": ed["groups"],
                "disposition": ed["disposition"],
                "dispositionLabel": ed["dispositionLabel"],
                "category": ed["category"],
                "categoryLabel": ed["categoryLabel"],
                "wg21Url": ed["wg21Url"],
                "canonicalUrl": ed["canonicalUrl"],
                "publishedAt": ed["publishedAt"],
                "model": ed["model"],
                "headline": ed["headline"],
                "wireHeadline": ed["wireHeadline"],
                "summary": ed["summary"],
                "takeaways": ed["takeaways"],
                "artworkCaption": ed["artworkCaption"],
                "artwork": ed["artwork"],
                "artworkAlt": ed["artworkAlt"],
            }
        )
    payload = "window.WG21_EDITORIALS = " + json.dumps(exported, ensure_ascii=False, indent=2) + ";\n"
    (site_root / "editorials-data.js").write_text(payload, encoding="utf-8", newline="\n")


def write_editorial_detail_pages(
    editorials: list[dict[str, Any]],
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> int:
    rel_prefix = "../../../"
    shell = render_shell_header(
        rel_prefix=rel_prefix,
        active_nav="editorials",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    count = 0
    for ed in editorials:
        m_id = ed["mailing"]
        pid = ed["paperId"]
        dest_dir = site_root / "monitor" / m_id / pid
        dest_dir.mkdir(parents=True, exist_ok=True)

        canon_btn = (
            f'<a class="btn-nav" href="{esc(ed["canonicalUrl"])}" target="_blank" rel="noopener" style="color: var(--text); border-color: var(--border);">open-std.org Source &nearr;</a>'
            if ed["canonicalUrl"]
            else ""
        )
        canon_docket = (
            f'<a href="{esc(ed["canonicalUrl"])}" target="_blank" rel="noopener">open-std.org Source &nearr;</a>'
            if ed["canonicalUrl"]
            else ""
        )

        hero_media_html = ""
        if ed["artwork"]:
            cap_html = fmt.format_inline(ed["artworkCaption"], rel_prefix=rel_prefix, link_people=True)
            hero_media_html = (
                f'<div class="hero-media" style="margin-bottom: 20px;">'
                f'<img src="{rel_prefix}{esc(ed["artwork"])}" alt="{esc(ed["artworkAlt"])}">'
                f'<div class="hero-caption">{cap_html}</div>'
                f"</div>"
            )

        takeaways_html = ""
        if ed["takeaways"]:
            lis = "".join(f"<li>{fmt.format_inline(t, rel_prefix=rel_prefix)}</li>" for t in ed["takeaways"])
            takeaways_html = f'<ul class="hero-bullets" style="margin-bottom: 20px;">{lis}</ul>'

        prose_html = fmt.render_prose(ed["bodyMarkdown"], rel_prefix=rel_prefix)
        colophon_parts = [
            '<hr class="editorial-hr">',
            f'<p class="editorial-colophon"><em>{esc(EDITORIAL_DISCLAIMER_TEXT)}</em></p>',
        ]
        if ed["publishedAt"] and ed["model"]:
            colophon_parts.append(
                f'<p class="editorial-colophon"><em>{esc(ed["publishedAt"])} - {esc(ed["model"])}</em></p>'
            )
        elif ed["publishedAt"] or ed["model"]:
            colophon_parts.append(
                f'<p class="editorial-colophon"><em>{esc(ed["publishedAt"] or ed["model"])}</em></p>'
            )
        prose_with_colophon_html = prose_html + "\n" + "\n".join(colophon_parts)
        authors_html = format_author_links_html(ed["authors"], ed["authorSlugs"], rel_prefix)
        wg_pills_html = render_wg_pills_html(ed["groups"])
        title_html = fmt.format_inline(ed["paperTitle"], rel_prefix=rel_prefix)

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(pid)}: {esc(ed["headline"])} - The WG21 Monitor</title>
  <link rel="stylesheet" href="{rel_prefix}styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <div class="editorial-topbar">
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-nav" href="{rel_prefix}" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
        <a class="btn-nav" href="{rel_prefix}monitor/" style="color: var(--text); border-color: var(--border);">Editorials</a>
      </div>
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        {canon_btn}
        <a class="btn-gold" href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">Paper {esc(pid)} on wg21.org &nearr;</a>
      </div>
    </div>

    <div class="editorial-layout">
      <article class="editorial-article">
        <div class="card-meta-row" style="margin-bottom: 6px;">
          <div class="card-meta-left">
            <span class="pill pill-ai">Synthetic Editorial</span>
            {wg_pills_html}
            <span class="pill {esc(ed["dispositionClass"])}">{esc(ed["dispositionLabel"])}</span>
            <a class="paper-id-link" href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">{esc(pid)}</a>
          </div>
          <span class="card-category">
            <a class="cat-link" href="{rel_prefix}monitor/?category={esc(ed["category"])}">{esc(ed["categoryLabel"])}</a>
          </span>
        </div>

        <h2 class="editorial-title">{esc(ed["headline"])}</h2>

        <div class="editorial-byline">
          <span>By <a class="person-link" href="{rel_prefix}people/synthetic-nb-desk/">Synthetic NB Desk</a></span>
          <span>&middot;</span>
          <span>Published {esc(ed["publishedAt"])}</span>
          <span>&middot;</span>
          <span>Paper authors: {authors_html}</span>
        </div>

        {hero_media_html}
        {takeaways_html}

        <div class="editorial-prose">
{prose_with_colophon_html}
        </div>
      </article>

      <aside class="editorial-docket" aria-label="Paper docket">
        <div class="panel-head gold-rule">
          <h3 class="panel-title">Paper Docket</h3>
          <a class="paper-id-link" href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">{esc(pid)} &nearr;</a>
        </div>
        <div class="docket-row">
          <div class="docket-label">Official Title</div>
          <div class="docket-val">{title_html}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Authors</div>
          <div class="docket-val">{authors_html}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Subgroup(s)</div>
          <div class="docket-val" style="display: flex; gap: 6px; flex-wrap: wrap;">{wg_pills_html}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Category</div>
          <div class="docket-val"><a class="cat-link" href="{rel_prefix}monitor/?category={esc(ed["category"])}">{esc(ed["categoryLabel"])}</a></div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Disposition &amp; Mailing</div>
          <div class="docket-val" style="display: flex; gap: 6px; align-items: center; flex-wrap: wrap;">
            <span class="pill {esc(ed["dispositionClass"])}">{esc(ed["dispositionLabel"])}</span>
            <span class="pill pill-wg21">{esc(m_id)}</span>
          </div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Editorial Desk</div>
          <div class="docket-val">
            <a class="person-link" href="{rel_prefix}people/synthetic-nb-desk/">Synthetic NB Desk</a>
            <br><small style="color: var(--text-dim); font-family: var(--mono);">{esc(ed["model"])}</small>
          </div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Primary Record</div>
          <div class="docket-val" style="display: flex; flex-direction: column; gap: 5px;">
            <a href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">wg21.org Paper Page &nearr;</a>
            {canon_docket}
          </div>
        </div>
      </aside>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
        (dest_dir / "index.html").write_text(page_html, encoding="utf-8", newline="\n")
        count += 1
    return count


def write_monitor_archive_page(
    *,
    mailing_manifests: dict[str, dict[str, Any]],
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    editorials: list[dict[str, Any]],
    site_root: Path,
) -> None:
    rel_prefix = "../"
    shell = render_shell_header(
        rel_prefix=rel_prefix,
        active_nav="editorials",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    mailing_options = ['          <option value="all">All Mailings</option>']
    for m_id in sorted(mailing_manifests.keys(), reverse=True):
        lbl = str(mailing_manifests[m_id].get("label") or "").strip()
        opt_txt = f"{m_id} ({lbl})" if lbl else m_id
        mailing_options.append(f'          <option value="{esc(m_id)}">{esc(opt_txt)}</option>')
    mailing_opts_html = "\n".join(mailing_options)

    known_paper_urls = {e["paperId"]: e["wg21Url"] for e in editorials}
    paper_urls_json = json.dumps(known_paper_urls, ensure_ascii=False)

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Paper Editorials - The WG21 Monitor</title>
  <link rel="stylesheet" href="../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="panel-title">Editorial Archive &middot; All Mailings</div>
          <h2 class="archive-title">Paper Editorials</h2>
          <p class="archive-sub">
            A single chronological list of synthetic National Body journalist editorials across monthly mailings. Filter by mailing month, working group, predefined topic category, or committee disposition.
          </p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-gold" href="https://wg21.org/mailing/{esc(active_mailing)}/" target="_blank" rel="noopener">Raw Mailing {esc(active_mailing)} &nearr;</a>
        </div>
      </div>
    </section>

    <section class="archive-controls" aria-label="Filter editorials">
      <div class="archive-inputs">
        <input class="field-input" id="searchInput" type="search" placeholder="Search paper ID, headline, or author (e.g. P2688, Park, contracts)...">
        <select class="field-select" id="mailingSelect" aria-label="Filter by mailing">
{mailing_opts_html}
        </select>
        <select class="field-select" id="categorySelect" aria-label="Filter by category">
          <option value="all">All Categories</option>
          <option value="core-language">Core Language</option>
          <option value="standard-library">Standard Library</option>
          <option value="concurrency-and-async">Concurrency &amp; Async</option>
          <option value="contracts-and-safety">Contracts &amp; Safety</option>
          <option value="reflection-and-compile-time">Reflection &amp; Compile-Time</option>
          <option value="unicode-and-text">Unicode &amp; Text</option>
          <option value="numerics-and-performance">Numerics &amp; Performance</option>
          <option value="tooling-modules-and-abi">Tooling, Modules &amp; ABI</option>
          <option value="committee-and-iso-process">Committee &amp; ISO Process</option>
          <option value="c-compatibility">C Compatibility</option>
        </select>
        <select class="field-select" id="dispSelect" aria-label="Filter by disposition">
          <option value="all">All Dispositions</option>
          <option value="adopted">Adopted</option>
          <option value="forwarded">Forwarded</option>
          <option value="rejected">Rejected</option>
          <option value="in-review">In Review</option>
        </select>
      </div>

      <div class="archive-bar-bottom">
        <div class="filter-pills" id="wgPills">
          <button class="pill-btn active" data-wg="all" type="button">All WGs</button>
          <button class="pill-btn" data-wg="EWG" type="button">EWG</button>
          <button class="pill-btn" data-wg="LEWG" type="button">LEWG</button>
          <button class="pill-btn" data-wg="CWG" type="button">CWG</button>
          <button class="pill-btn" data-wg="LWG" type="button">LWG</button>
          <button class="pill-btn" data-wg="SG" type="button">SG</button>
          <button class="pill-btn" data-wg="WG21" type="button">Plenary</button>
        </div>
        <div style="display: flex; align-items: center; gap: 12px;">
          <span class="archive-count" id="resultCount"></span>
          <button class="pill-btn" id="resetFilters" type="button">Reset</button>
        </div>
      </div>
    </section>

    <section class="archive-list" id="archiveList" aria-live="polite"></section>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
  <script src="../editorials-data.js"></script>
  <script>
    const CATEGORY_LABELS = {{
      'core-language': 'Core Language', 'standard-library': 'Standard Library',
      'concurrency-and-async': 'Concurrency & Async', 'contracts-and-safety': 'Contracts & Safety',
      'reflection-and-compile-time': 'Reflection & Compile-Time', 'unicode-and-text': 'Unicode & Text',
      'numerics-and-performance': 'Numerics & Performance', 'tooling-modules-and-abi': 'Tooling, Modules & ABI',
      'committee-and-iso-process': 'Committee & ISO Process', 'c-compatibility': 'C Compatibility'
    }};
    const DISP_LABELS = {{
      'adopted': {{ text: 'Adopted', cls: 'pill-green' }},
      'forwarded': {{ text: 'Forwarded', cls: 'pill-blue' }},
      'rejected': {{ text: 'Rejected', cls: 'pill-red' }},
      'in-review': {{ text: 'In Review', cls: 'pill-blue' }}
    }};
    const KNOWN_PAPER_URLS = {paper_urls_json};
    const EDITORIALS = window.WG21_EDITORIALS || [];

    function slugify(name) {{
      return String(name || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/['\\u2019]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    }}
    function escapeHtml(s) {{
      return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
    }}
    function formatInlineMd(s) {{
      const codes = [];
      let out = escapeHtml(s).replace(/`([^`]+)`/g, (_, c) => {{
        codes.push(`<code>${{c}}</code>`);
        return `\\x00C${{codes.length - 1}}\\x00`;
      }});
      out = out.replace(/\\*\\*([^*]+)\\*\\*/g, '<strong>$1</strong>').replace(/\\*([^*]+)\\*/g, '<em>$1</em>');
      out = out.replace(/\\b([PN]\\d{{4}}(?:R\\d+)?)\\b/g, (_, pid) => {{
        const href = KNOWN_PAPER_URLS[pid] || `https://wg21.link/${{pid.toLowerCase()}}`;
        return `<a class="paper-id-link" href="${{href}}" target="_blank" rel="noopener">${{pid}}</a>`;
      }});
      return out.replace(/\\x00C(\\d+)\\x00/g, (_, i) => codes[Number(i)]);
    }}
    function getWgPill(wg) {{
      if (wg === 'EWG') return {{ cls: 'pill-ewg', label: 'EWG' }};
      if (wg === 'LEWG') return {{ cls: 'pill-lewg', label: 'LEWG' }};
      if (wg === 'CWG') return {{ cls: 'pill-cwg', label: 'CWG' }};
      if (wg === 'LWG') return {{ cls: 'pill-lwg', label: 'LWG' }};
      if (wg && wg.startsWith('SG')) return {{ cls: 'pill-sg', label: wg }};
      return {{ cls: 'pill-wg21', label: 'Plenary' }};
    }}
    function renderWgPills(groups) {{
      const seen = new Set();
      return (groups && groups.length ? groups : ['WG21']).map(g => {{
        const p = getWgPill(g);
        if (seen.has(p.label)) return '';
        seen.add(p.label);
        return `<span class="pill ${{p.cls}}">${{p.label}}</span>`;
      }}).join('');
    }}
    function formatAuthorLinks(authors, slugs) {{
      return (authors || []).map((a, idx) => {{
        const sl = (slugs && slugs[idx]) ? slugs[idx] : slugify(a);
        return `<a class="person-link" href="../people/${{sl}}/">${{escapeHtml(a)}}</a>`;
      }}).join(', ');
    }}

    const state = {{ q: '', mailing: 'all', wg: 'all', category: 'all', disposition: 'all' }};
    const searchInput = document.getElementById('searchInput');
    const mailingSelect = document.getElementById('mailingSelect');
    const categorySelect = document.getElementById('categorySelect');
    const dispSelect = document.getElementById('dispSelect');
    const wgBtns = document.querySelectorAll('#wgPills .pill-btn');
    const listEl = document.getElementById('archiveList');
    const countEl = document.getElementById('resultCount');

    const params = new URLSearchParams(window.location.search);
    if (params.get('category') && CATEGORY_LABELS[params.get('category')]) {{
      state.category = params.get('category');
      categorySelect.value = state.category;
    }}
    if (params.get('mailing')) {{ state.mailing = params.get('mailing'); mailingSelect.value = state.mailing; }}
    if (params.get('disposition')) {{ state.disposition = params.get('disposition'); dispSelect.value = state.disposition; }}
    if (params.get('q')) {{ state.q = params.get('q'); searchInput.value = state.q; }}
    if (params.get('wg')) {{
      state.wg = params.get('wg');
      wgBtns.forEach(b => b.classList.toggle('active', b.dataset.wg === state.wg));
    }}

    function renderArchive() {{
      const q = state.q.trim().toLowerCase();
      const filtered = EDITORIALS.filter(item => {{
        const groups = item.groups || [];
        if (state.mailing !== 'all' && item.mailing !== state.mailing) return false;
        if (state.wg !== 'all') {{
          if (state.wg === 'SG') {{ if (!groups.some(g => g.startsWith('SG'))) return false; }}
          else if (!groups.includes(state.wg)) return false;
        }}
        if (state.category !== 'all' && item.category !== state.category) return false;
        if (state.disposition !== 'all' && item.disposition !== state.disposition) return false;
        if (q) {{
          const hay = `${{item.paperId}} ${{item.paperTitle||''}} ${{item.headline}} ${{item.summary}} ${{(item.authors||[]).join(' ')}} ${{CATEGORY_LABELS[item.category]||''}}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      countEl.textContent = `Showing ${{filtered.length}} of ${{EDITORIALS.length}} editorials`;
      if (!filtered.length) {{
        listEl.innerHTML = '<div class="archive-empty">Zero editorials match the current filter selection. Click Reset to view all coverage.</div>';
        return;
      }}
      listEl.innerHTML = filtered.map(item => {{
        const disp = DISP_LABELS[item.disposition] || DISP_LABELS['in-review'];
        const dispText = item.dispositionLabel || disp.text;
        const catLabel = item.categoryLabel || CATEGORY_LABELS[item.category] || item.category;
        const paperUrl = item.wg21Url || `https://wg21.org/mailing/${{item.mailing}}/${{item.paperId}}/`;
        return `
          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-wg21">${{item.mailing}}</span>
                ${{renderWgPills(item.groups)}}
                <span class="pill ${{disp.cls}}">${{dispText}}</span>
                <a class="paper-id-link" href="${{paperUrl}}" target="_blank" rel="noopener">${{item.paperId}}</a>
              </div>
              <span class="card-category">
                <a class="cat-link" href="?category=${{item.category}}">${{catLabel}}</a>
              </span>
            </div>
            <h3><a href="${{item.mailing}}/${{item.paperId}}/">${{escapeHtml(item.headline)}}</a></h3>
            <p>${{formatInlineMd(item.summary)}}</p>
            <div class="archive-row-foot">
              <span>Paper authors: ${{formatAuthorLinks(item.authors, item.authorSlugs)}}</span>
              <span>Published: ${{item.publishedAt}}</span>
            </div>
          </article>`;
      }}).join('');
    }}

    searchInput.addEventListener('input', () => {{ state.q = searchInput.value; renderArchive(); }});
    mailingSelect.addEventListener('change', () => {{ state.mailing = mailingSelect.value; renderArchive(); }});
    categorySelect.addEventListener('change', () => {{ state.category = categorySelect.value; renderArchive(); }});
    dispSelect.addEventListener('change', () => {{ state.disposition = dispSelect.value; renderArchive(); }});
    wgBtns.forEach(btn => btn.addEventListener('click', () => {{
      wgBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      state.wg = btn.dataset.wg;
      renderArchive();
    }}));
    document.getElementById('resetFilters').addEventListener('click', () => {{
      state.q = ''; state.mailing = 'all'; state.wg = 'all'; state.category = 'all'; state.disposition = 'all';
      searchInput.value = ''; mailingSelect.value = 'all'; categorySelect.value = 'all'; dispSelect.value = 'all';
      wgBtns.forEach(b => b.classList.toggle('active', b.dataset.wg === 'all'));
      renderArchive();
    }});
    renderArchive();
  </script>
</body>
</html>
"""
    dest = site_root / "monitor" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page_html, encoding="utf-8", newline="\n")


def write_people_pages(
    people_by_slug: dict[str, dict[str, Any]],
    editorials: list[dict[str, Any]],
    feed_items: list[dict[str, Any]],
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> int:
    rel_prefix = "../../"
    shell = render_shell_header(
        rel_prefix=rel_prefix,
        active_nav="",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    illustrated_slugs = [
        sl
        for sl, rec in sorted(
            people_by_slug.items(),
            key=lambda kv: (0 if kv[0] == "synthetic-nb-desk" else 1, kv[1]["name"].lower()),
        )
        if rec.get("kind") in ("person", "synthetic-desk") and (site_root / "assets" / "portraits" / f"{sl}-graphite-portrait.jpg").is_file()
    ]

    count = 0
    for sl, rec in sorted(people_by_slug.items()):
        dest_dir = site_root / "people" / sl
        dest_dir.mkdir(parents=True, exist_ok=True)

        name = str(rec["name"])
        kind = str(rec.get("kind") or "person")
        role = str(rec.get("role") or "Paper Author")
        pill_cls = str(rec.get("pill_class") or "pill-wg21")
        origin = str(rec.get("origin") or "WG21 Standards Contributor")
        bio = str(rec.get("bio") or "")

        if sl == "synthetic-nb-desk":
            person_eds = list(editorials)
        else:
            person_eds = [e for e in editorials if sl in e["authorSlugs"]]

        person_feeds = [f for f in feed_items if f.get("author_slug") == sl]

        portrait_file = site_root / "assets" / "portraits" / f"{sl}-graphite-portrait.jpg"
        portrait_html = ""
        if kind in ("person", "synthetic-desk") and portrait_file.is_file():
            portrait_html = (
                f'<div class="portrait-frame"><div class="portrait-inset">'
                f'<img src="{rel_prefix}assets/portraits/{esc(sl)}-graphite-portrait.jpg" alt="{esc(name)}">'
                f"</div></div>"
            )

        stat_pills = [
            f'<span class="pill {esc(pill_cls)}">{esc(role)}</span>',
            f'<span class="pill pill-wg21">{esc(origin)}</span>',
        ]
        if person_eds:
            lbl_p = "Editorial" if len(person_eds) == 1 and sl == "synthetic-nb-desk" else (
                "Editorials" if sl == "synthetic-nb-desk" else ("Paper / Editorial" if len(person_eds) == 1 else "Papers / Editorials")
            )
            stat_pills.append(f'<span class="pill pill-wg21">{len(person_eds)} {lbl_p}</span>')
        if person_feeds:
            lbl_w = "Wire Item" if len(person_feeds) == 1 else "Wire Items"
            stat_pills.append(f'<span class="pill pill-wg21">{len(person_feeds)} {lbl_w}</span>')
        for lk in rec.get("links") or []:
            if isinstance(lk, dict) and str(lk.get("url") or "").startswith("https://"):
                stat_pills.append(
                    f'<a class="pill pill-wg21" href="{esc(lk["url"])}" target="_blank" rel="noopener">{esc(lk.get("label") or "Profile")} &nearr;</a>'
                )
        stats_html = "\n              ".join(stat_pills)

        papers_section_html = ""
        if person_eds:
            sec_title = (
                f"Published Mailing Editorials ({len(person_eds)})"
                if sl == "synthetic-nb-desk"
                else "Standards Papers &amp; Editorial Coverage"
            )
            ed_rows: list[str] = []
            for ed in person_eds:
                wg_html = render_wg_pills_html(ed["groups"])
                sum_html = fmt.format_inline(ed["summary"], rel_prefix=rel_prefix, link_people=True)
                auth_html = format_author_links_html(ed["authors"], ed["authorSlugs"], rel_prefix)
                ed_rows.append(
                    f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-wg21">{esc(ed["mailing"])}</span>
                {wg_html}
                <span class="pill {esc(ed["dispositionClass"])}">{esc(ed["dispositionLabel"])}</span>
                <a class="paper-id-link" href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">{esc(ed["paperId"])}</a>
              </div>
              <span class="card-category">
                <a class="cat-link" href="{rel_prefix}monitor/?category={esc(ed["category"])}">{esc(ed["categoryLabel"])}</a>
              </span>
            </div>
            <h3><a href="{rel_prefix}monitor/{esc(ed["mailing"])}/{esc(ed["paperId"])}/">{esc(ed["headline"])}</a></h3>
            <p>{sum_html}</p>
            <div class="archive-row-foot">
              <span>Paper authors: {auth_html}</span>
              <span>Published: {esc(ed["publishedAt"])}</span>
            </div>
          </article>"""
                )
            papers_section_html = f"""    <div class="person-section">
      <h3 class="person-section-head">{sec_title}</h3>
      <div class="archive-list" style="margin-top: 0;">
{chr(10).join(ed_rows)}
      </div>
    </div>"""

        feeds_section_html = ""
        if person_feeds:
            f_rows: list[str] = []
            for fi in person_feeds:
                f_rows.append(
                    f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-wg21">{esc(fi.get("kicker_badge") or "Wire")}</span>
                <span>{esc(fi.get("source") or "isocpp.org")}</span>
              </div>
              <span class="card-category">{esc(format_long_date(fi.get("published_at") or ""))}</span>
            </div>
            <h3><a href="{esc(fi["url"])}" target="_blank" rel="noopener">{esc(fi["title"])} &nearr;</a></h3>
          </article>"""
                )
            feeds_section_html = f"""    <div class="person-section">
      <h3 class="person-section-head">External Community Wire Appearances</h3>
      <div class="archive-list" style="margin-top: 0;">
{chr(10).join(f_rows)}
      </div>
    </div>"""

        directory_pills = "".join(
            f'<a class="pill {"pill-ai" if p_sl == sl else "pill-wg21"}" href="{rel_prefix}people/{esc(p_sl)}/">{esc(people_by_slug[p_sl]["name"])}</a>'
            for p_sl in illustrated_slugs
        )

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(name)} - The WG21 Monitor</title>
  <link rel="stylesheet" href="{rel_prefix}styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div class="person-hero-layout">
          {portrait_html}
          <div>
            <div class="panel-title">Contributor Profile</div>
            <h2 class="archive-title">{esc(name)}</h2>
            <p class="archive-sub">{fmt.format_inline(bio, rel_prefix=rel_prefix)}</p>
            <div class="person-stats">
              {stats_html}
            </div>
          </div>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="{rel_prefix}" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-nav" href="{rel_prefix}monitor/" style="color: var(--text); border-color: var(--border);">Editorials</a>
        </div>
      </div>
    </section>

{papers_section_html}
{feeds_section_html}

    <div class="person-section">
      <h3 class="person-section-head">Illustrated Contributor Profiles ({len(illustrated_slugs)})</h3>
      <div class="panel" style="display: flex; gap: 8px; flex-wrap: wrap;">{directory_pills}</div>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
        (dest_dir / "index.html").write_text(page_html, encoding="utf-8", newline="\n")
        count += 1
    return count


def write_front_page(
    *,
    active_mailing: str,
    manifest: dict[str, Any],
    editorials: list[dict[str, Any]],
    feed_items: list[dict[str, Any]],
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> None:
    ed_by_id = {e["paperId"]: e for e in editorials if e["mailing"] == active_mailing}
    month_eds = [e for e in editorials if e["mailing"] == active_mailing]

    lead = ed_by_id[str(manifest["lead_paper"]).upper()]
    subleads = [ed_by_id[str(pid).upper()] for pid in (manifest.get("sublead_papers") or []) if str(pid).upper() in ed_by_id]
    most_debated = [ed_by_id[str(pid).upper()] for pid in (manifest.get("most_debated_papers") or []) if str(pid).upper() in ed_by_id]
    wire_eds = [ed_by_id[str(pid).upper()] for pid in (manifest.get("wire_papers") or []) if str(pid).upper() in ed_by_id]

    # Build desk preview cards covering EWG, LEWG, CWG/LWG, and Adopted cleanly
    desk_ids: list[str] = []
    for pid in manifest.get("desk_papers") or []:
        u = str(pid).upper()
        if u in ed_by_id and u not in desk_ids:
            desk_ids.append(u)
    # Ensure each filter tab has representative papers when available in the mailing
    pinned_top = {lead["paperId"], *(s["paperId"] for s in subleads)}
    for tab_check in (
        lambda e: "EWG" in e["groups"],
        lambda e: "LEWG" in e["groups"],
        lambda e: ("CWG" in e["groups"] or "LWG" in e["groups"]),
        lambda e: e["disposition"] == "adopted",
    ):
        tab_matches = [e["paperId"] for e in month_eds if tab_check(e) and e["paperId"] not in pinned_top]
        have = [pid for pid in desk_ids if tab_check(ed_by_id[pid])]
        for cand_id in tab_matches:
            if len(have) >= 3:
                break
            if cand_id not in desk_ids:
                desk_ids.append(cand_id)
                have.append(cand_id)

    desk_cards = [ed_by_id[pid] for pid in desk_ids[:12]]

    # Build Left Column: The Wire (mix internal mailing wire dispatches + newest RSS items)
    wire_combined: list[tuple[str, str]] = []
    for ed in wire_eds:
        is_adopted = ed["disposition"] == "adopted"
        k_cls = "k-green" if is_adopted else "k-red"
        wg_lbl = wg_pill_info(ed["groups"][0])[1] if ed["groups"] else "Plenary"
        k_lbl = "Adopted" if is_adopted else f"{ed['mailing']} &middot; {esc(wg_lbl)}"
        entry_html = f"""          <div class="wire-entry">
            <div class="wire-kicker"><span class="{k_cls}">{k_lbl}</span><a class="paper-id-link" href="{esc(ed["wg21Url"])}" target="_blank" rel="noopener">{esc(ed["paperId"])}</a></div>
            <a class="wire-headline" href="monitor/{esc(ed["mailing"])}/{esc(ed["paperId"])}/">{esc(ed["wireHeadline"])}</a>
            <div class="wire-sub"><a class="person-link" href="people/synthetic-nb-desk/">Synthetic NB Desk</a> &middot; {esc(format_short_date(ed["publishedAt"]))}</div>
          </div>"""
        wire_combined.append((ed["publishedAt"] + "T12:00:00Z", entry_html))

    for fi in feed_items[:6]:
        entry_html = f"""          <div class="wire-entry">
            <div class="wire-kicker"><span class="{esc(fi.get("kicker_class") or "k-blue")}">{esc(fi.get("kicker_badge") or "Blog")}</span><span>{esc(fi.get("kicker_detail") or "isocpp.org")}</span></div>
            <a class="wire-headline" href="{esc(fi["url"])}" target="_blank" rel="noopener">{esc(fi["title"])} &nearr;</a>
            <div class="wire-sub"><a class="person-link" href="people/{esc(fi["author_slug"])}/">{esc(fi["author"])}</a> &middot; {esc(format_short_date(fi["published_at"]))}</div>
          </div>"""
        wire_combined.append((str(fi.get("published_ts") or fi["published_at"]), entry_html))

    wire_combined.sort(key=lambda pair: pair[0], reverse=True)
    wire_list_html = "\n".join(html_frag for _, html_frag in wire_combined[:9])

    # Lead Story
    lead_wg_html = render_wg_pills_html(lead["groups"])
    lead_cap_html = fmt.format_inline(lead["artworkCaption"], rel_prefix="", link_people=True)
    lead_sum_html = fmt.format_inline(lead["summary"], rel_prefix="", link_people=True)
    lead_bullets_html = "\n            ".join(
        f"<li>{fmt.format_inline(t, rel_prefix='')}</li>" for t in lead["takeaways"]
    )
    lead_media_html = (
        f"""          <div class="hero-media">
            <img src="{esc(lead["artwork"])}" alt="{esc(lead["artworkAlt"])}">
            <div class="hero-caption">
              {lead_cap_html}
            </div>
          </div>"""
        if lead["artwork"]
        else ""
    )

    # Sub-leads
    sublead_cards_html: list[str] = []
    for sl_ed in subleads:
        sl_wg_html = render_wg_pills_html(sl_ed["groups"])
        sl_sum_html = fmt.format_inline(sl_ed["summary"], rel_prefix="", link_people=True)
        sublead_cards_html.append(
            f"""          <article class="sublead-card">
            <div>
              <div class="card-meta-row">
                <div class="card-meta-left">
                  {sl_wg_html}
                  <span class="pill {esc(sl_ed["dispositionClass"])}">{esc(sl_ed["dispositionLabel"])}</span>
                  <a class="paper-id-link" href="{esc(sl_ed["wg21Url"])}" target="_blank" rel="noopener">{esc(sl_ed["paperId"])}</a>
                </div>
                <span class="card-category"><a class="cat-link" href="monitor/?category={esc(sl_ed["category"])}">{esc(sl_ed["categoryLabel"])}</a></span>
              </div>
              <h3><a href="monitor/{esc(sl_ed["mailing"])}/{esc(sl_ed["paperId"])}/">{esc(sl_ed["headline"])}</a></h3>
              <p>{sl_sum_html}</p>
            </div>
          </article>"""
        )

    # Most Debated Ranked 1-5
    ranked_items_html: list[str] = []
    for rank_idx, md_ed in enumerate(most_debated[:5], 1):
        first_author_link = (
            f'<a class="person-link" href="people/{esc(md_ed["authorSlugs"][0])}/">{esc(md_ed["authors"][0])}</a>'
            if md_ed["authors"]
            else esc(wg_pill_info(md_ed["groups"][0])[1])
        )
        ranked_items_html.append(
            f"""            <li class="ranked-item">
              <span class="rank-num">{rank_idx}</span>
              <div>
                <a href="monitor/{esc(md_ed["mailing"])}/{esc(md_ed["paperId"])}/">{esc(md_ed["wireHeadline"])}</a>
                <div class="ranked-meta"><a class="paper-id-link" href="{esc(md_ed["wg21Url"])}" target="_blank" rel="noopener">{esc(md_ed["paperId"])}</a> &middot; {first_author_link}</div>
              </div>
            </li>"""
        )

    # Mailing Desk Cards
    desk_cards_html: list[str] = []
    for d_ed in desk_cards:
        if d_ed["disposition"] == "adopted":
            filter_tag = "Adopted"
        elif "CWG" in d_ed["groups"] or "LWG" in d_ed["groups"]:
            filter_tag = "CWG"
        elif "LEWG" in d_ed["groups"]:
            filter_tag = "LEWG"
        else:
            filter_tag = "EWG"
        d_wg_html = render_wg_pills_html(d_ed["groups"])
        disp_badge = (
            f'<span class="pill pill-green">Adopted C++29</span>'
            if d_ed["disposition"] == "adopted"
            else ""
        )
        d_sum_html = fmt.format_inline(d_ed["summary"], rel_prefix="", link_people=True)
        desk_cards_html.append(
            f"""        <article class="sublead-card" data-wg="{filter_tag}">
          <div>
            <div class="card-meta-row">
              <div class="card-meta-left">
                {d_wg_html}
                {disp_badge}
                <a class="paper-id-link" href="{esc(d_ed["wg21Url"])}" target="_blank" rel="noopener">{esc(d_ed["paperId"])}</a>
              </div>
              <span class="card-category"><a class="cat-link" href="monitor/?category={esc(d_ed["category"])}">{esc(d_ed["categoryLabel"])}</a></span>
            </div>
            <h3><a href="monitor/{esc(d_ed["mailing"])}/{esc(d_ed["paperId"])}/">{esc(d_ed["headline"])}</a></h3>
            <p>{d_sum_html}</p>
          </div>
        </article>"""
        )

    # Shelf 2: 4 Community Wire columns from live RSS feeds
    bucket_defs = (
        ("blogs", "Blogs &amp; Articles"),
        ("podcasts_video", "Podcasts &amp; Video"),
        ("compilers_products", "Compilers &amp; Products"),
        ("standardization_events", "Standardization &amp; Events"),
    )
    wire_cols_html: list[str] = []
    for b_key, b_heading in bucket_defs:
        b_rows = [f for f in feed_items if f.get("bucket") == b_key][:4]
        rows_html = "\n".join(
            f"""          <div class="wire-link-row">
            <a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["title"])} &nearr;</a>
            <div class="wire-link-meta"><a class="person-link" href="people/{esc(r["author_slug"])}/">{esc(r["author"])}</a> &middot; {esc(format_long_date(r["published_at"]))}</div>
          </div>"""
            for r in b_rows
        )
        wire_cols_html.append(
            f"""        <div class="panel wire-col">
          <h4>{b_heading}</h4>
{rows_html}
        </div>"""
        )

    shell = render_shell_header(
        rel_prefix="",
        active_nav="home",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The WG21 Monitor: machine-assisted analysis of C++ standardization</title>
  <link rel="stylesheet" href="styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <section class="front-grid" aria-label="Front page news">
      <aside class="panel col-wire">
        <div class="panel-head red-rule">
          <h2 class="panel-title">The Wire</h2>
          <a class="panel-link" href="#community-wire">All Feeds &rarr;</a>
        </div>
        <div class="wire-list">
{wire_list_html}
        </div>
      </aside>

      <section>
        <article class="hero-box">
          <div class="hero-kicker">
            <span class="pill pill-red">Lead Story</span>
            <span class="pill pill-ai">Synthetic Editorial</span>
            {lead_wg_html}
            <span class="pill pill-wg21">C++29</span>
            <a class="paper-id-link" href="{esc(lead["wg21Url"])}" target="_blank" rel="noopener">{esc(lead["paperId"])}</a>
          </div>
          <h2 class="hero-headline">
            <a href="monitor/{esc(lead["mailing"])}/{esc(lead["paperId"])}/">{esc(lead["headline"])}</a>
          </h2>
{lead_media_html}
          <p class="hero-deck">
            {lead_sum_html}
          </p>
          <ul class="hero-bullets">
            {lead_bullets_html}
          </ul>
          <div class="hero-footer">
            <span><a class="person-link" href="people/synthetic-nb-desk/">Synthetic NB Desk</a> &middot; {esc(format_long_date(lead["publishedAt"]))}</span>
            <div>
              <a href="monitor/{esc(lead["mailing"])}/{esc(lead["paperId"])}/"><strong>Read Full Editorial &rarr;</strong></a>
              &nbsp;&middot;&nbsp;
              <a href="{esc(lead["wg21Url"])}" target="_blank" rel="noopener">Primary Paper {esc(lead["paperId"])} &nearr;</a>
            </div>
          </div>
        </article>

        <div class="sublead-grid">
{chr(10).join(sublead_cards_html)}
        </div>
      </section>

      <aside class="col-right">
        <div class="panel" id="calendar">
          <div class="panel-head red-rule">
            <h2 class="panel-title">Next 2 Meetings &amp; Cons</h2>
            <a class="panel-link" href="https://wg21.org/community/events/" target="_blank" rel="noopener">Full Schedule &rarr;</a>
          </div>

          <div class="event-card">
            <div class="event-banner">
              <div class="event-banner-overlay" style="background: linear-gradient(120deg, #16294a, #24457a);">
                <div class="event-top-row">
                  <span class="pill pill-blue">C++ Conference</span>
                  <span style="font-family: var(--mono); font-size: 10.5px;">ONLINE</span>
                </div>
                <div class="event-name">C++Online 2027</div>
              </div>
            </div>
            <div class="event-body">
              <span><strong>Mar 10-12, 2027</strong><br><small style="color: var(--text-dim);">Virtual Conference</small></span>
              <span class="event-countdown">IN 81 DAYS</span>
            </div>
          </div>

          <div class="event-card">
            <div class="event-banner">
              <img src="assets/meeting-3.jpg" alt="Istanbul Galata Tower">
              <div class="event-banner-overlay">
                <div class="event-top-row">
                  <span class="pill pill-red">Next Plenary</span>
                  <span class="pill pill-green">Confirmed</span>
                </div>
                <div class="event-name">Istanbul Plenary</div>
              </div>
            </div>
            <div class="event-body">
              <span><strong>Mar 15-20, 2027</strong><br><small style="color: var(--text-dim);">Istanbul, Turkey &middot; Venue TBD</small></span>
              <span class="event-countdown">IN 86 DAYS</span>
            </div>
          </div>

          <div class="deadline-strip">
            <span><strong>Paper Cutoff:</strong> Jan 14, 14:00 UTC</span>
            <span style="color: var(--rust); font-weight: 600;">25d 19h</span>
          </div>
          <div style="margin-top: 8px; font-size: 11.5px; color: var(--text-dim); font-family: var(--mono);">
            Tentative 2027-28: Sofia (Summer) &middot; Budapest (Autumn) &middot; Kona (Winter)
          </div>
        </div>

        <div class="panel" id="donors">
          <div class="panel-head gold-rule">
            <h2 class="panel-title">Top Meeting Donors</h2>
            <a class="panel-link" href="https://wg21.org/meeting-fund/" target="_blank" rel="noopener">Meeting Fund &rarr;</a>
          </div>

          <div class="donor-hero">
            <div class="donor-hero-left">
              <img src="assets/cpp-alliance-logo.svg" alt="The C++ Alliance">
              <div>
                <div style="font-size: 10.5px; font-family: var(--mono); text-transform: uppercase; color: var(--text-muted);">2026 Meeting Fund</div>
                <strong style="font-size: 14px;">The C++ Alliance</strong>
              </div>
            </div>
            <div class="donor-amt">$10,000</div>
          </div>

          <div class="donor-row">
            <span><span class="donor-label">Brno 2026</span><br><strong>Mendel University</strong></span>
            <span class="pill pill-green">Host</span>
          </div>
          <div class="donor-row">
            <span><span class="donor-label">London 2026</span><br><strong><a class="person-link" href="people/phil-nash/">Phil Nash</a> &middot; <a class="person-link" href="people/standard-c-foundation/">Std C++ Foundation</a></strong></span>
            <span class="pill pill-blue">Sponsor</span>
          </div>
          <div class="donor-row">
            <span><span class="donor-label">Sofia 2025</span><br><strong>Chaos &middot; C++ Alliance</strong></span>
            <span class="pill pill-blue">Sponsor</span>
          </div>
          <div class="donor-row">
            <span><span class="donor-label">2023-24 Hosts</span><br><strong>Woven by Toyota &middot; Nokia &middot; WorldQuant &middot; EDG</strong></span>
            <span class="pill pill-ai">Alumni</span>
          </div>

          <div class="cp-callout">
            <div style="font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; color: var(--text-dim); margin-bottom: 4px;">Corporate Participation Tracker</div>
            <div style="display: flex; justify-content: space-between; gap: 8px; margin-bottom: 3px;">
              <span>Top Fund Donor</span><strong>The C++ Alliance ($10k)</strong>
            </div>
            <div style="display: flex; justify-content: space-between; gap: 8px;">
              <span>Papers vs. Funding</span><a href="https://wg21.org/corporate-participation" target="_blank" rel="noopener">View Dashboard &rarr;</a>
            </div>
          </div>
        </div>

        <div class="panel">
          <div class="panel-head">
            <h2 class="panel-title">Most Debated in {esc(active_mailing)}</h2>
            <span class="panel-link" style="color: var(--text-dim);">Mailing Pulse</span>
          </div>
          <ol class="ranked-list">
{chr(10).join(ranked_items_html)}
          </ol>
        </div>
      </aside>
    </section>

    <section class="shelf" id="mailing-desk">
      <div class="shelf-header">
        <h2 class="shelf-title">{esc(active_mailing)} Mailing Desk &middot; Paper Coverage</h2>
        <div class="filter-pills" id="deskFilters">
          <button class="pill-btn active" data-wg="all" type="button">All ({len(month_eds)})</button>
          <button class="pill-btn" data-wg="EWG" type="button">EWG</button>
          <button class="pill-btn" data-wg="LEWG" type="button">LEWG</button>
          <button class="pill-btn" data-wg="CWG" type="button">CWG / LWG</button>
          <button class="pill-btn" data-wg="Adopted" type="button">Adopted</button>
        </div>
      </div>
      <div class="disclosure-bar">
        <span><strong>Editorial Disclosure:</strong> Editorials below are generated from primary mailing papers by a synthetic National Body journalist pipeline and fact-checked against source text.</span>
        <div>
          <a href="monitor/"><strong>Browse All {len(editorials)} Editorials &rarr;</strong></a>
          &nbsp;&middot;&nbsp;
          <a href="https://wg21.org/mailing/{esc(active_mailing)}/" target="_blank" rel="noopener">Raw Mailing {esc(active_mailing)} &nearr;</a>
        </div>
      </div>

      <div class="desk-grid" id="deskGrid">
{chr(10).join(desk_cards_html)}
      </div>
    </section>

    <section class="shelf" id="community-wire">
      <div class="shelf-header">
        <h2 class="shelf-title">Community Wire &middot; Blogs, Podcasts &amp; Tooling</h2>
        <a class="panel-link" href="https://isocpp.org" target="_blank" rel="noopener">Via isocpp.org &amp; Ecosystem Feeds &nearr;</a>
      </div>

      <div class="wire-shelf">
{chr(10).join(wire_cols_html)}
      </div>
    </section>

    <section class="shelf">
      <div class="track-strip">
        <div>
          <strong style="font-family: var(--mono); font-size: 12px; text-transform: uppercase;">// Standards Track</strong>
          <div style="font-size: 12.5px; color: var(--text-dim);">Triennial cadence &middot; C++29 working draft in progress &middot; ISO/IEC 14882</div>
        </div>
        <div class="track-pills">
          <span class="std-pill">C++98</span>
          <span class="std-pill">C++03</span>
          <span class="std-pill">C++11</span>
          <span class="std-pill">C++14</span>
          <span class="std-pill">C++17</span>
          <span class="std-pill">C++20</span>
          <span class="std-pill">C++23</span>
          <span class="std-pill">C++26</span>
          <span class="std-pill current">C++29</span>
        </div>
      </div>
    </section>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
  <script>
    const deskBtns = document.querySelectorAll('#deskFilters .pill-btn');
    const deskCards = document.querySelectorAll('#deskGrid .sublead-card');
    deskBtns.forEach(btn => {{
      btn.addEventListener('click', () => {{
        deskBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const wg = btn.dataset.wg;
        deskCards.forEach(card => {{
          card.style.display = (wg === 'all' || card.dataset.wg === wg) ? '' : 'none';
        }});
      }});
    }});
  </script>
</body>
</html>
"""
    (site_root / "index.html").write_text(index_html, encoding="utf-8", newline="\n")


def update_person_spec_table(people_by_slug: dict[str, dict[str, Any]], site_root: Path) -> None:
    spec_path = site_root / "design" / "person.md"
    if not spec_path.is_file():
        return
    txt = spec_path.read_text(encoding="utf-8")
    start_marker = "| Contributor / Desk | Slug | Portrait Filename |"
    idx = txt.find(start_marker)
    if idx == -1:
        return
    after_table = txt.find("\n- Store portraits as square JPEGs", idx)
    if after_table == -1:
        return

    rows = [
        "| Contributor / Desk | Slug | Portrait Filename |",
        "| --- | --- | --- |",
    ]
    ordered = sorted(
        people_by_slug.items(),
        key=lambda kv: (0 if kv[0] == "synthetic-nb-desk" else 1, kv[1]["name"].lower()),
    )
    for sl, rec in ordered:
        if rec.get("kind") in ("person", "synthetic-desk") and rec.get("portrait"):
            rows.append(f"| {rec['name']} | `{sl}` | `{sl}-graphite-portrait.jpg` |")

    updated = txt[:idx] + "\n".join(rows) + "\n" + txt[after_table:]
    spec_path.write_text(updated, encoding="utf-8", newline="\n")


def build_site(news_root: Path = DEFAULT_NEWS_ROOT, site_root: Path = SITE_ROOT) -> None:
    editorials, people_by_slug, mailing_manifests, feed_items = load_news_corpus(news_root)
    if not editorials:
        raise RuntimeError(f"Zero editorials loaded from {news_root / 'output'}")

    active_mailing = sorted(mailing_manifests.keys(), reverse=True)[0]
    active_manifest = mailing_manifests[active_mailing]
    masthead_date = format_masthead_date(str(active_manifest.get("published_at") or editorials[0]["publishedAt"]))

    ed_by_id = {e["paperId"]: e for e in editorials if e["mailing"] == active_mailing}
    breaking_items = [
        ed_by_id[str(pid).upper()]
        for pid in (active_manifest.get("breaking_papers") or [])
        if str(pid).upper() in ed_by_id
    ]
    if not breaking_items:
        breaking_items = editorials[:3]

    art_count, port_count = sync_binary_assets(editorials, people_by_slug, news_root, site_root)
    fmt = RichTextFormatter(editorials, people_by_slug)

    write_editorials_data_js(editorials, site_root)
    write_monitor_archive_page(
        mailing_manifests=mailing_manifests,
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        editorials=editorials,
        site_root=site_root,
    )
    ed_pages = write_editorial_detail_pages(
        editorials,
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        fmt=fmt,
        site_root=site_root,
    )
    people_pages = write_people_pages(
        people_by_slug,
        editorials,
        feed_items,
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        fmt=fmt,
        site_root=site_root,
    )
    write_front_page(
        active_mailing=active_mailing,
        manifest=active_manifest,
        editorials=editorials,
        feed_items=feed_items,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        fmt=fmt,
        site_root=site_root,
    )
    update_person_spec_table(people_by_slug, site_root)

    print(
        f"Site built cleanly: {ed_pages} editorial pages, {people_pages} contributor pages, "
        f"{art_count} artworks synced, {port_count} portraits synced, {len(feed_items)} RSS wire items.",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build wg21-website-mockup static site from wg21-news.")
    parser.add_argument("--news-root", default=str(DEFAULT_NEWS_ROOT), help="Path to wg21-news repository")
    parser.add_argument("--site-root", default=str(SITE_ROOT), help="Path to wg21-website-mockup repository")
    args = parser.parse_args()
    build_site(Path(args.news_root), Path(args.site_root))


if __name__ == "__main__":
    main()
