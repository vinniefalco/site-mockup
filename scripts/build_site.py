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
    "Written by Synthetic NB Desk via an automated, machine-assisted pipeline and "
    "fact-checked against primary mailing papers, ISO Directives, and open repositories. "
    "Opinions expressed belong to the synthetic desk persona rather than any real person "
    "or organization, and machine-assisted analysis may contain errors."
)

ANALYST_DISCLAIMER_TEXT = (
    "Written by Synthetic Analyst Desk via an automated, machine-assisted institutional-analysis "
    "pipeline and fact-checked against public filings, charters, and primary records. "
    "Opinions expressed belong to the synthetic desk persona rather than any real person "
    "or organization, and machine-assisted analysis may contain errors."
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
        body_raw = raw[end_idx + 5 :].replace("\r\n", "\n").strip()
        perspective = ""
        m_persp = re.search(
            r"^<perspective>[ \t]*\n(.*?)\n</perspective>[ \t]*$",
            body_raw,
            re.MULTILINE | re.DOTALL,
        )
        if m_persp:
            perspective = m_persp.group(1).strip()
            bio = (body_raw[: m_persp.start()] + body_raw[m_persp.end() :]).strip()
        else:
            bio = body_raw
        sl = str(meta.get("slug") or md_path.stem).strip()
        meta["slug"] = sl
        meta["bio"] = bio
        meta["perspective"] = perspective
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

        route_to_default_desk = {rk: (d_sl, d_nm) for rk, d_sl, d_nm in EDITORIAL_TALK_DESKS}
        month_items: list[dict[str, Any]] = []
        alt_by_paper: dict[str, list[dict[str, Any]]] = {}
        for md_path in sorted(m_dir.glob("*.md")):
            raw_doc = md_path.read_text(encoding="utf-8")
            meta, body, supp = split_document(raw_doc)
            stem_parts = md_path.stem.split(".", 1)
            pid = str(meta["paper_id"]).strip().upper()
            inferred_route = stem_parts[1].strip().lower() if len(stem_parts) > 1 else "national-body"
            desk_route = str(meta.get("desk_route") or inferred_route).strip().lower()
            default_d_sl, default_d_nm = route_to_default_desk.get(desk_route, ("r-nb-desk", "Synthetic NB Desk"))
            raw_desk_slug = str(meta.get("desk_slug") or default_d_sl).strip()
            desk_slug = alias_to_slug.get(raw_desk_slug, raw_desk_slug)
            desk_name = people_by_slug[desk_slug]["name"] if desk_slug in people_by_slug else default_d_nm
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
            if not art_rel and (m_dir / "images" / f"{pid}.jpg").is_file():
                art_rel = f"images/{pid}.jpg"
            has_art = bool(art_rel and (m_dir / art_rel).is_file())
            site_art_rel = f"assets/artwork/{pid.lower()}-artwork.jpg" if has_art else ""
            is_primary = len(stem_parts) == 1 and desk_route == "national-body"
            ed_href = f"monitor/{pid}/" if is_primary else f"monitor/{pid}/{desk_route}/"

            item_rec = {
                "paperId": pid,
                "mailing": m_id,
                "deskSlug": desk_slug,
                "deskRoute": desk_route,
                "deskName": desk_name,
                "isPrimaryDesk": is_primary,
                "editorialHref": ed_href,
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
                "deskEditions": [],
            }
            if is_primary:
                month_items.append(item_rec)
            else:
                alt_by_paper.setdefault(pid, []).append(item_rec)

        for item_rec in month_items:
            editions = [item_rec] + sorted(
                alt_by_paper.get(item_rec["paperId"], []),
                key=lambda r: SYNTHETIC_DESK_ORDER.get(r["deskSlug"], 9),
            )
            for ed_var in editions:
                ed_var["deskEditions"] = editions

        rank_lookup = {pid: idx for idx, pid in enumerate(priority_order)}
        month_items.sort(key=lambda item: (rank_lookup.get(item["paperId"], 9999), item["paperId"]))
        all_editorials.extend(month_items)

    return all_editorials, people_by_slug, mailing_manifests, feed_items


EDITORIAL_TALK_DESKS: tuple[tuple[str, str, str], ...] = (
    ("national-body", "r-nb-desk", "Synthetic NB Desk"),
    ("cpp-dev", "r-dev-desk", "Synthetic Dev Desk"),
    ("student", "r-student-desk", "Synthetic Student Desk"),
)

SYNTHETIC_DESK_ORDER: dict[str, int] = {
    "r-nb-desk": 0,
    "r-dev-desk": 1,
    "r-student-desk": 2,
    "r-analyst-desk": 3,
    "r-conf-desk": 4,
}


def _parse_transcript_lines(tx_path: Path) -> list[tuple[str, int, str]]:
    """Parse `_M:SS_ text` paragraphs from a talk transcript into (display_ts, seconds, text)."""
    if not tx_path.is_file():
        return []
    raw = tx_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if raw.startswith("---\n"):
        end_fm = raw.find("\n---\n", 4)
        if end_fm != -1:
            raw = raw[end_fm + 5 :]
    entries: list[tuple[str, int, str]] = []
    ts_re = re.compile(r"^_(\d+):(\d{2})_\s+(.+)$")
    for line in raw.splitlines():
        m = ts_re.match(line.strip())
        if not m:
            continue
        mins, secs, body_txt = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        total_sec = mins * 60 + secs
        h_num, rem_m = divmod(mins, 60)
        disp = f"{h_num}:{rem_m:02d}:{secs:02d}" if h_num else f"{mins}:{secs:02d}"
        entries.append((disp, total_sec, body_txt))
    return entries


def load_talks_corpus(
    news_root: Path,
    people_by_slug: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    """Load multi-desk talk reviews from wg21-news/talks/*.md grouped by talk_slug."""
    scripts_dir = news_root / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from frontmatter import extract_headline, split_document  # type: ignore

    alias_to_slug: dict[str, str] = {}
    for sl, meta in people_by_slug.items():
        alias_to_slug[sl] = sl
        alias_to_slug[slugify(meta.get("name", ""))] = sl
        for al in meta.get("aliases") or []:
            alias_to_slug[slugify(str(al))] = sl

    talks_dir = news_root / "talks"
    if not talks_dir.is_dir():
        return []

    route_to_default_desk = {rk: (d_sl, d_nm) for rk, d_sl, d_nm in EDITORIAL_TALK_DESKS}

    by_talk: dict[str, list[dict[str, Any]]] = {}
    for md_path in sorted(talks_dir.glob("*.md")):
        raw_doc = md_path.read_text(encoding="utf-8")
        meta, body, supp = split_document(raw_doc)
        stem_parts = md_path.stem.split(".", 1)
        talk_slug = str(meta.get("talk_slug") or stem_parts[0]).strip()
        desk_route = str(
            meta.get("desk_route")
            or meta.get("lens")
            or (stem_parts[1] if len(stem_parts) > 1 else "national-body")
        ).strip()
        default_d_sl, default_d_nm = route_to_default_desk.get(desk_route, ("r-nb-desk", "Synthetic NB Desk"))
        raw_desk_slug = str(meta.get("desk_slug") or default_d_sl).strip()
        desk_slug = alias_to_slug.get(raw_desk_slug, raw_desk_slug)
        desk_name = people_by_slug[desk_slug]["name"] if desk_slug in people_by_slug else default_d_nm

        cat_label = str(meta.get("category") or "Tooling, Modules & ABI").strip()
        cat_slug = CATEGORY_SLUGS.get(cat_label, slugify(cat_label))

        speaker_names: list[str] = []
        speaker_slugs: list[str] = []
        for sp in meta.get("speakers") or []:
            s_sl = alias_to_slug.get(slugify(str(sp)), slugify(str(sp)))
            s_nm = people_by_slug[s_sl]["name"] if s_sl in people_by_slug else str(sp).strip()
            if s_sl not in speaker_slugs:
                speaker_slugs.append(s_sl)
                speaker_names.append(s_nm)

        raw_takeaways = [ln.strip() for ln in (supp.get("takeaways") or "").splitlines() if ln.strip()]
        clean_takeaways = [re.sub(r"^-\s+", "", ln) for ln in raw_takeaways]

        art_rel = str(meta.get("artwork") or "").strip()
        src_art = (talks_dir / art_rel).resolve() if art_rel else None
        has_art = bool(src_art and src_art.is_file())
        site_art_rel = f"assets/talks/{talk_slug}.jpg" if has_art else ""

        tx_rel = str(meta.get("transcript") or "").strip()
        tx_lines = _parse_transcript_lines(talks_dir / tx_rel) if tx_rel else []

        rev = {
            "talkSlug": talk_slug,
            "deskRoute": desk_route,
            "deskSlug": desk_slug,
            "deskName": desk_name,
            "talkTitle": str(meta.get("talk_title") or talk_slug).strip(),
            "speakers": speaker_names,
            "speakerSlugs": speaker_slugs,
            "conference": str(meta.get("conference") or meta.get("event") or "").strip(),
            "conferenceSlug": str(meta.get("conference_slug") or slugify(str(meta.get("conference") or ""))).strip(),
            "eventPersonSlug": str(meta.get("event_person_slug") or meta.get("event_slug") or "").strip(),
            "presentedAt": str(meta.get("presented_at") or "").strip(),
            "duration": str(meta.get("duration") or "").strip(),
            "relatedPapers": [str(p).strip().upper() for p in (meta.get("related_papers") or []) if str(p).strip()],
            "groups": [str(g) for g in (meta.get("groups") or ["WG21"])],
            "category": cat_slug,
            "categoryLabel": cat_label,
            "videoId": str(meta.get("video_id") or "").strip(),
            "canonicalUrl": str(meta.get("canonical_url") or "").strip(),
            "publishedAt": str(meta.get("published_at") or "").strip(),
            "model": str(meta.get("model") or "").strip(),
            "headline": extract_headline(body),
            "wireHeadline": supp.get("wire-headline") or extract_headline(body),
            "summary": supp.get("summary") or "",
            "takeaways": clean_takeaways,
            "artworkCaption": supp.get("artwork-caption") or "",
            "artwork": site_art_rel,
            "artworkAlt": str(meta.get("artwork_alt") or f"Thumbnail for {talk_slug}").strip(),
            "srcArtworkPath": str(src_art) if has_art else "",
            "transcriptLines": tx_lines,
            "bodyMarkdown": body,
        }
        by_talk.setdefault(talk_slug, []).append(rev)

    talks_list: list[dict[str, Any]] = []
    for t_slug, revs in by_talk.items():
        revs.sort(key=lambda r: (r["publishedAt"], -SYNTHETIC_DESK_ORDER.get(r["deskSlug"], 9)), reverse=True)
        latest = revs[0]
        talks_list.append(
            {
                "talkSlug": t_slug,
                "latest": latest,
                "reviews": revs,
                "reviewsByRoute": {r["deskRoute"]: r for r in revs},
            }
        )
    talks_list.sort(key=lambda t: t["latest"]["publishedAt"], reverse=True)
    return talks_list


def sync_binary_assets(
    editorials: list[dict[str, Any]],
    people_by_slug: dict[str, dict[str, Any]],
    talks: list[dict[str, Any]],
    news_root: Path,
    site_root: Path,
) -> tuple[int, int, int]:
    art_dest_dir = site_root / "assets" / "artwork"
    port_dest_dir = site_root / "assets" / "portraits"
    talk_dest_dir = site_root / "assets" / "talks"
    art_dest_dir.mkdir(parents=True, exist_ok=True)
    port_dest_dir.mkdir(parents=True, exist_ok=True)
    talk_dest_dir.mkdir(parents=True, exist_ok=True)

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

    talk_count = 0
    for tk in talks:
        src_t = tk["latest"].get("srcArtworkPath")
        if src_t and Path(src_t).is_file():
            dest_t = talk_dest_dir / f"{tk['talkSlug']}.jpg"
            shutil.copy2(src_t, dest_t)
            talk_count += 1

    return art_count, port_count, talk_count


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
    co_cls = ' class="active"' if active_nav == "companies" else ""
    cf_cls = ' class="active"' if active_nav == "conferences" else ""
    pe_cls = ' class="active"' if active_nav == "people" else ""
    ag_cls = ' class="active"' if active_nav == "agora" else ""
    admin_cls = "btn-nav btn-admin active" if active_nav == "admin" else "btn-nav btn-admin"
    home_href = "./" if rel_prefix == "" else rel_prefix
    ed_href = f"{rel_prefix}monitor/"
    co_href = f"{rel_prefix}companies/"
    cf_href = f"{rel_prefix}conferences/"
    pe_href = f"{rel_prefix}people/"
    ag_href = f"{rel_prefix}agora/"
    admin_href = f"{rel_prefix}admin/review/"

    b_links = "\n        &nbsp;&bull;&nbsp;\n        ".join(
        f'<a href="{rel_prefix}monitor/{esc(it["paperId"])}/">{esc(it["wireHeadline"])}</a>'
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
            <a class="{admin_cls}" href="{admin_href}" title="Human Review Console (requires review permission)">Admin</a>
            <button class="btn-nav btn-signin" type="button">Sign In</button>
          </div>
        </div>
      </div>
    </div>

    <div class="container">
      <nav class="nav-row" aria-label="Main navigation">
        <div class="nav-links">
          <a href="{home_href}"{home_cls}>Home</a>
          <a href="{ed_href}"{ed_cls}>Editorials</a>
          <a href="{co_href}"{co_cls}>Companies</a>
          <a href="{cf_href}"{cf_cls}>Conferences</a>
          <a href="{pe_href}"{pe_cls}>People</a>
          <a href="{ag_href}"{ag_cls}>Agora</a>
          <a href="https://wg21.org/mailing/" target="_blank" rel="noopener">Papers</a>
          <a href="https://lists.wg21.org" target="_blank" rel="noopener">Discussion</a>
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
  </footer>

  <div class="feedback-modal-backdrop" id="feedbackModal" aria-hidden="true">
    <div class="feedback-modal" role="dialog" aria-modal="true" aria-labelledby="fbModalTitle">
      <div class="feedback-modal-head">
        <h3 id="fbModalTitle">Report Inference Issue</h3>
        <button class="btn-nav" id="fbCloseBtn" type="button" style="color: var(--text); border-color: var(--border);">Close</button>
      </div>
      <div class="feedback-meta-box">
        <div><strong>Signed in as:</strong> <span id="fbUserDisplay">@vinnie</span></div>
        <div><strong>Page:</strong> <span id="fbPageDisplay"></span></div>
        <div><strong>Element:</strong> <span id="fbTargetDisplay"></span></div>
      </div>
      <label for="fbTextInput" style="display: block; font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-dim); margin-bottom: 6px;">Feedback for Review Queue</label>
      <textarea id="fbTextInput" placeholder="Describe what looks inaccurate, missing, or misattributed in this inference-generated item..."></textarea>
      <div class="feedback-modal-foot">
        <span id="fbStatusMsg" style="font-family: var(--mono); font-size: 11px; color: var(--gold);"></span>
        <button class="rv-btn-orange" id="fbSubmitBtn" type="button" style="height: 36px; font-size: 11px;">Submit to Review Queue</button>
      </div>
    </div>
  </div>"""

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

    (function() {
      const signBtn = document.querySelector('.btn-signin');
      let currentUser = '@vinnie';
      try {
        const saved = localStorage.getItem('wg21-demo-user');
        if (saved === '') currentUser = '';
        else if (saved) currentUser = saved;
      } catch(e) {}

      function syncAuthUi() {
        if (signBtn) signBtn.textContent = currentUser ? currentUser : 'Sign In';
        document.querySelectorAll('.feedback-trigger').forEach(el => {
          el.style.display = currentUser ? 'inline-flex' : 'none';
        });
      }
      if (signBtn) {
        signBtn.addEventListener('click', () => {
          currentUser = currentUser ? '' : '@vinnie';
          try { localStorage.setItem('wg21-demo-user', currentUser); } catch(e) {}
          syncAuthUi();
        });
      }
      syncAuthUi();

      const modal = document.getElementById('feedbackModal');
      const closeBtn = document.getElementById('fbCloseBtn');
      const submitBtn = document.getElementById('fbSubmitBtn');
      const fbText = document.getElementById('fbTextInput');
      const fbStatus = document.getElementById('fbStatusMsg');
      let activeTarget = '';

      document.addEventListener('click', e => {
        const btn = e.target.closest('.feedback-trigger');
        if (!btn || !modal) return;
        if (!currentUser) return;
        activeTarget = btn.dataset.feedbackTarget || 'Inference Block';
        document.getElementById('fbUserDisplay').textContent = currentUser;
        document.getElementById('fbPageDisplay').textContent = window.location.pathname;
        document.getElementById('fbTargetDisplay').textContent = activeTarget;
        fbText.value = '';
        fbStatus.textContent = '';
        modal.classList.add('open');
        modal.setAttribute('aria-hidden', 'false');
        fbText.focus();
      });

      if (closeBtn && modal) {
        closeBtn.addEventListener('click', () => {
          modal.classList.remove('open');
          modal.setAttribute('aria-hidden', 'true');
        });
        modal.addEventListener('click', e => {
          if (e.target === modal) {
            modal.classList.remove('open');
            modal.setAttribute('aria-hidden', 'true');
          }
        });
      }

      if (submitBtn) {
        submitBtn.addEventListener('click', () => {
          const raw = (fbText.value || '').trim();
          if (!raw) {
            fbStatus.textContent = 'Enter feedback text first.';
            return;
          }
          const entry = {
            id: 'feedback-' + Date.now(),
            user: currentUser,
            pageUrl: window.location.href,
            pagePath: window.location.pathname,
            element: activeTarget,
            rawText: raw,
            editedText: raw,
            createdAt: new Date().toISOString().slice(0, 16).replace('T', ' ') + ' UTC'
          };
          try {
            const list = JSON.parse(localStorage.getItem('wg21-user-feedback') || '[]');
            list.unshift(entry);
            localStorage.setItem('wg21-user-feedback', JSON.stringify(list));
          } catch(e) {}
          fbStatus.textContent = 'Queued for review (/admin/review/).';
          setTimeout(() => {
            modal.classList.remove('open');
            modal.setAttribute('aria-hidden', 'true');
          }, 700);
        });
      }
    })();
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


def _render_editorial_detail_html(
    ed: dict[str, Any],
    *,
    rel_prefix: str,
    shell: str,
    fmt: RichTextFormatter,
) -> str:
    m_id = ed["mailing"]
    pid = ed["paperId"]
    d_slug = ed.get("deskSlug") or "r-nb-desk"
    d_name = ed.get("deskName") or "Synthetic NB Desk"
    d_route = ed.get("deskRoute") or "national-body"
    editions = ed.get("deskEditions") or [ed]

    desk_bar_html = ""
    desk_docket_row_html = ""
    if len(editions) > 1:
        ed_tabs: list[str] = []
        ed_links: list[str] = []
        for var in editions:
            v_href = f"{rel_prefix}{var['editorialHref']}"
            is_act = var["deskRoute"] == d_route
            tab_cls = "desk-tab active" if is_act else "desk-tab"
            pill_cls = "pill pill-gold" if is_act else "pill pill-wg21"
            ed_tabs.append(f'<a class="{tab_cls}" href="{v_href}">{esc(var["deskName"])}</a>')
            ed_links.append(f'<a class="{pill_cls}" href="{v_href}">{esc(var["deskName"])}</a>')
        desk_bar_html = (
            '<div class="desk-bar" aria-label="Editorial desk switcher">'
            '<span class="desk-bar-label">Editorial Desk:</span>'
            f'{"".join(ed_tabs)}'
            "</div>"
        )
        desk_docket_row_html = f"""        <div class="docket-row">
          <div class="docket-label">Desk Editions ({len(editions)})</div>
          <div class="docket-val" style="display: flex; gap: 6px; flex-wrap: wrap;">{"".join(ed_links)}</div>
        </div>
"""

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
            f'<div class="hero-caption">{cap_html} <button class="feedback-trigger" type="button" data-feedback-target="{esc(pid)} - Artwork &amp; Caption" title="Report issue on this inference-derived item">Feedback</button></div>'
            f"</div>"
        )

    takeaways_html = ""
    if ed["takeaways"]:
        lis = "".join(f"<li>{fmt.format_inline(t, rel_prefix=rel_prefix)}</li>" for t in ed["takeaways"])
        takeaways_html = f'<ul class="hero-bullets" style="margin-bottom: 20px;">{lis}</ul>'

    prose_html = fmt.render_prose(ed["bodyMarkdown"], rel_prefix=rel_prefix)
    ed_disclaimer = (
        EDITORIAL_DISCLAIMER_TEXT
        if d_slug == "r-nb-desk"
        else (
            f"Written by {d_name} via an automated, machine-assisted pipeline and "
            "fact-checked against primary mailing papers, ISO Directives, and open repositories. "
            "Opinions expressed belong to the synthetic desk persona rather than any real person "
            "or organization, and machine-assisted analysis may contain errors."
        )
    )
    colophon_parts = [
        '<hr class="editorial-hr">',
        f'<p class="editorial-colophon"><em>{esc(ed_disclaimer)}</em></p>',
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

    return f"""<!DOCTYPE html>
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
        {desk_bar_html}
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
          <span>By <a class="person-link" href="{rel_prefix}people/{esc(d_slug)}/">{esc(d_name)}</a></span>
          <span>&middot;</span>
          <span>Published {esc(ed["publishedAt"])}</span>
          <span>&middot;</span>
          <span>Paper authors: {authors_html}</span>
          <button class="feedback-trigger" type="button" data-feedback-target="{esc(pid)} ({esc(d_name)}) - Editorial Analysis &amp; Takeaways" title="Report issue on this inference-derived editorial">Feedback</button>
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
            <a class="person-link" href="{rel_prefix}people/{esc(d_slug)}/">{esc(d_name)}</a>
            <br><small style="color: var(--text-dim); font-family: var(--mono);">{esc(ed["model"])} &middot; <a href="{rel_prefix}people/{esc(d_slug)}/#how-this-desk-thinks">How this desk thinks &rarr;</a></small>
          </div>
        </div>
{desk_docket_row_html}        <div class="docket-row">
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


def write_editorial_detail_pages(
    editorials: list[dict[str, Any]],
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> int:
    shell_lvl2 = render_shell_header(
        rel_prefix="../../",
        active_nav="editorials",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    shell_lvl3 = render_shell_header(
        rel_prefix="../../../",
        active_nav="editorials",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    count = 0
    for ed in editorials:
        pid = ed["paperId"]
        dest_dir = site_root / "monitor" / pid
        dest_dir.mkdir(parents=True, exist_ok=True)
        (dest_dir / "index.html").write_text(
            _render_editorial_detail_html(ed, rel_prefix="../../", shell=shell_lvl2, fmt=fmt),
            encoding="utf-8",
            newline="\n",
        )
        count += 1
        for alt in ed.get("deskEditions") or []:
            if alt is ed or alt.get("isPrimaryDesk"):
                continue
            alt_dir = dest_dir / alt["deskRoute"]
            alt_dir.mkdir(parents=True, exist_ok=True)
            (alt_dir / "index.html").write_text(
                _render_editorial_detail_html(alt, rel_prefix="../../../", shell=shell_lvl3, fmt=fmt),
                encoding="utf-8",
                newline="\n",
            )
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
            <h3><a href="${{item.paperId}}/">${{escapeHtml(item.headline)}}</a></h3>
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


COMPANIES_CATALOG: tuple[dict[str, Any], ...] = (
    {
        "slug": "cpp-alliance",
        "name": "The C++ Alliance",
        "sector": "501(c)(3) Public Charity",
        "hq": "California, USA",
        "logo": "assets/logos/cpp-alliance.svg",
        "footprint": "2026 Meeting Fund ($10k) · Boost & wg21.org",
        "summary": "California 501(c)(3) public charity founded in 2017 employing staff engineers who maintain Boost libraries, open-source C++ tooling, and the wg21.org mailing mirror, and supporting ISO C++ standardization.",
        "contributors": (
            "harry-bott",
            "krystian-stasiowski",
            "matt-borland",
            "mungo-gill",
            "rene-ferdinand-rivera-morell",
            "steve-gerbino",
            "vinnie-falco",
            "vlad-serebrennikov",
        ),
        "briefer_file": "",
        "briefer_badge": ("Queued", "pill-wg21"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "bloomberg-lp",
        "name": "Bloomberg L.P.",
        "sector": "Financial Infrastructure",
        "hq": "New York, NY",
        "logo": "assets/logos/bloomberg-lp.svg",
        "footprint": "LWG Vice-Chair · Platinum Sponsor",
        "summary": "Private financial data, analytics, and trading terminal provider (~20,000 employees, ~325,000 Terminal seats). Major sponsor of ISO C++ standardization and multi-year driver of the C++26 Contracts facility and polymorphic allocator work.",
        "contributors": ("aurelien-cassagnes", "dietmar-kuhl", "eric-fiselier", "joshua-berne", "phil-nash", "steve-downey"),
        "briefer_file": "briefer-bloomberg-lp.md",
        "briefer_badge": ("Functional", "pill-green"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "nvidia",
        "name": "NVIDIA",
        "sector": "Accelerators & Systems",
        "hq": "Santa Clara, CA",
        "logo": "assets/logos/nvidia.svg",
        "footprint": "EWG + Direction Chairs · std::execution",
        "summary": "Accelerated computing and GPU systems company (NASDAQ: NVDA) behind the CUDA software platform and the bundled stdexec reference implementation for C++26 std::execution.",
        "contributors": ("mark-hoemmen", "yihan-wang"),
        "briefer_file": "briefer-nvidia.md",
        "briefer_badge": ("Functional", "pill-green"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "wg21",
        "name": "WG21 (ISO/IEC JTC1/SC22/WG21)",
        "sector": "International Standards Body",
        "hq": "ISO / SC22 · Global",
        "logo": "assets/logos/wg21.svg",
        "plate": "dark",
        "footprint": "ISO/IEC 14882 · ~25 National Bodies",
        "summary": "The ISO/IEC working group that authors and maintains ISO/IEC 14882, the International Standard for C++, across ~30 subgroups and three plenaries per year.",
        "contributors": (),
        "briefer_file": "briefer-wg21.md",
        "briefer_badge": ("Cargo Cult", "pill-red"),
        "staker_file": "staker-wg21.md",
        "staker_badge": ("Capture Spine", "pill-red"),
    },
    {
        "slug": "standard-cpp-foundation",
        "name": "Standard C++ Foundation",
        "sector": "501(c)(6) Trade Association",
        "hq": "Washington, USA",
        "logo": "assets/logos/standard-cpp-foundation.svg",
        "footprint": "isocpp.org · CppCon · WG21 Grants",
        "summary": "501(c)(6) trade association incorporated in 2012 operating isocpp.org, CppCon, and voluntary WG21 meeting hosting and travel assistance.",
        "contributors": (),
        "briefer_file": "briefer-standard-cpp-foundation.md",
        "briefer_badge": ("Cargo Cult", "pill-red"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "microsoft",
        "name": "Microsoft",
        "sector": "Platform & Toolchains",
        "hq": "Redmond, WA",
        "logo": "assets/logos/microsoft.svg",
        "footprint": "LEWG Chair · MSVC & STL",
        "summary": "Platform and compiler vendor shipping MSVC and the Microsoft STL, founding sponsor of the Standard C++ Foundation, and home to WG21's LEWG chair.",
        "contributors": ("inbal-levi",),
        "briefer_file": "",
        "briefer_badge": ("Queued", "pill-wg21"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "citadel-securities",
        "name": "Citadel Securities",
        "sector": "Market Making & Finance",
        "hq": "Miami / New York",
        "logo": "assets/logos/citadel-securities.svg",
        "footprint": "Low-Latency C++ · Technical Fellow",
        "summary": "Electronic market maker and major low-latency C++ adopter active across performance-adjacent standardization and early C++26 deployment.",
        "contributors": ("herb-sutter",),
        "briefer_file": "",
        "briefer_badge": ("Queued", "pill-wg21"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
    {
        "slug": "think-cell",
        "name": "think-cell",
        "sector": "Presentation Software",
        "hq": "Berlin, Germany",
        "logo": "assets/logos/think-cell.svg",
        "footprint": "SG9 Ranges Chair · DIN Funder",
        "summary": "Berlin C++ software firm underwriting the German DIN national-body delegation since 2013 and active in SG9 Ranges standardization.",
        "contributors": (),
        "briefer_file": "",
        "briefer_badge": ("Queued", "pill-wg21"),
        "staker_file": "",
        "staker_badge": ("Queued", "pill-wg21"),
    },
)

VERIFIED_COMPANY_AFFILIATIONS: dict[str, tuple[str, str]] = {
    sl: (co["slug"], co["name"])
    for co in COMPANIES_CATALOG
    for sl in co["contributors"]
}


CONFERENCES_CATALOG: tuple[dict[str, Any], ...] = (
    {
        "slug": "meeting-cpp-2026",
        "name": "Meeting C++ 2026",
        "dates": "Nov 26-28, 2026",
        "location": "Berlin, Germany & Online",
        "status_badge": ("Completed · Recap Live", "pill-green"),
        "website": "https://meetingcpp.com/2026/",
        "organizer_person": "meeting-c",
        "sponsor_companies": ("bloomberg-lp",),
        "headline": "Meeting C++ 2026 Gathers Post-Buzios Ecosystem in Berlin Around Library Craft and C++26 Fallout",
        "summary": "Hybrid three-day Berlin conference organized by Jens Weller five days after the autumn Buzios plenary, headlined by Mateusz Pusz on open-source C++ library adoption and Kate Gregory's closing keynote.",
        "exposition": (
            "Held November 26-28, 2026 in Berlin with simultaneous online tracks, Meeting C++ 2026 served as the European C++ community's first major gathering after WG21's autumn meeting in Buzios. Several committee regulars flew straight from Brazil to Berlin, turning hallway tracks and sessions - including Convenor Guy Davidson's update on C++26 Contracts and Mateusz Pusz's two-hour opening keynote on third-party library adoption ahead of P3045R10 - into an immediate field check between standards-room optimism and practitioner reality.\n\n"
            "Across three tracks in Berlin's conference center and hybrid streams, the program balanced day-to-day CMake, Conan, `vcpkg`, and documentation engineering with C++20/23/26 migration reports and Kate Gregory's closing keynote. As recordings publish to YouTube, talks from this edition enter The WG21 Monitor's staggered multi-desk review queue."
        ),
    },
    {
        "slug": "cpponline-2027",
        "name": "C++Online 2027",
        "dates": "Mar 10-12, 2027",
        "location": "Virtual Conference",
        "status_badge": ("Upcoming · Mar 2027", "pill-blue"),
        "website": "https://cpponline.uk/",
        "organizer_person": "phil-nash",
        "sponsor_companies": (),
        "headline": "C++Online 2027 Opens Virtual Track Three Days Ahead of WG21's Istanbul Plenary",
        "summary": "Three-day online international C++ conference running March 10-12, 2027 right before the spring Istanbul plenary, offering accessible live sessions, workshops, and hallway tables.",
        "exposition": (
            "Scheduled for March 10-12, 2027 in a fully virtual format, C++Online 2027 lands seventy-two hours before WG21 convenes in Istanbul to advance early C++29 language and library work while tracking C++26 post-ballot progress. That calendar slot makes the conference a timely venue for authors testing C++29 designs and practitioners comparing module, reflection, and build-tooling experience without international travel.\n\n"
            "Organized by Phil Nash and collaborators behind C++ on Sea, the conference pairs full-length technical sessions with interactive virtual hallway tables and pre-conference workshops."
        ),
    },
    {
        "slug": "cppnow-2027",
        "name": "C++Now 2027",
        "dates": "May 2027",
        "location": "Aspen, Colorado",
        "status_badge": ("Spring 2027 · CFP Soon", "pill-gold"),
        "website": "https://cppnow.org/",
        "organizer_person": "",
        "sponsor_companies": ("cpp-alliance",),
        "headline": "C++Now 2027 Prepares Aspen Deep-Dive Program on Library Design, Reflection, and Async",
        "summary": "Intimate ninety-minute workshop-style conference in Aspen originating in the Boost community and serving as an early proving ground for LEWG and SG7 library architectures.",
        "exposition": (
            "Originating as BoostCon in Aspen, Colorado, C++Now runs ninety-minute interactive sessions aimed squarely at C++ library authors, toolchain engineers, and open-source maintainers. Proposals headed toward LEWG, SG1 concurrency, and SG7 compile-time reflection routinely face their toughest audience pushback in Aspen months before formal committee polls.\n\n"
            "Look for call-for-submissions announcements in winter 2027 alongside Student/Volunteer scholarship applications and The C++ Alliance staff engineering talks."
        ),
    },
    {
        "slug": "cpp-on-sea-2027",
        "name": "C++ on Sea 2027",
        "dates": "Jun 2027",
        "location": "Folkestone, UK",
        "status_badge": ("Summer 2027", "pill-blue"),
        "website": "https://cpponsea.uk/",
        "organizer_person": "phil-nash",
        "sponsor_companies": (),
        "headline": "C++ on Sea 2027 Returns to Folkestone Between WG21's Istanbul and Sofia Meetings",
        "summary": "Annual international UK coastal C++ conference bringing together European systems engineers, educators, and BSI mirror-committee contributors each summer.",
        "exposition": (
            "Hosted on the Kent coast in Folkestone with direct high-speed rail links from London and continental Europe, C++ on Sea bridges industrial C++ practitioners, educators, and European National Body delegates midway between the spring Istanbul and summer Sofia plenaries.\n\n"
            "Talks from Folkestone span embedded and safety-critical systems, compile-time programming, testing, and candid retrospectives on deploying modern C++ across multi-compiler estates."
        ),
    },
    {
        "slug": "cppcon-2026",
        "name": "CppCon 2026",
        "dates": "Sep 2026",
        "location": "Aurora, Colorado",
        "status_badge": ("Archive · Talks Ingesting", "pill-wg21"),
        "website": "https://cppcon.org/",
        "organizer_person": "",
        "sponsor_companies": ("standard-cpp-foundation",),
        "headline": "CppCon 2026 Video Archive Feeds Multi-Desk Talk Review Pipeline",
        "summary": "Flagship North American C++ conference operated by the Standard C++ Foundation in Aurora, Colorado, supplying dozens of recorded sessions across Back to Basics, Tooling, and WG21 tracks.",
        "exposition": (
            "Operated by the Standard C++ Foundation in Aurora, Colorado, CppCon 2026 gathered over a thousand attendees and six concurrent tracks in September 2026 just ahead of the October ISO/IEC 14882 enquiry ballot close. Its YouTube archive represents the largest annual release of recorded C++ talks in the ecosystem.\n\n"
            "As individual CppCon 2026 sessions clear source verification, The WG21 Monitor schedules them lazily across the Synthetic NB Desk, Synthetic Dev Desk, and Synthetic Student Desk."
        ),
    },
)


def format_report_inline(text: str) -> str:
    """Safely format inline Markdown (links, bold, italic, code, <sup>N</sup>) for full Briefer/Staker reports."""
    placeholders: list[str] = []

    def _stash(html_str: str) -> str:
        idx = len(placeholders)
        placeholders.append(html_str)
        return f"\x00R{idx}\x00"

    # Preserve <sup>...</sup> tags before escaping
    def _sup_sub(m: re.Match[str]) -> str:
        return _stash(f"<sup>{esc(m.group(1))}</sup>")

    raw = re.sub(r"<sup>([^<]+)</sup>", _sup_sub, text)

    # Preserve inline code spans
    def _code_sub(m: re.Match[str]) -> str:
        return _stash(f"<code>{esc(m.group(1))}</code>")

    raw = re.sub(r"`([^`]+)`", _code_sub, raw)

    # Preserve Markdown links [label](https://...)
    def _link_sub(m: re.Match[str]) -> str:
        lbl = esc(m.group(1))
        url = m.group(2).strip()
        if url.startswith(("http://", "https://")):
            return _stash(f'<a href="{esc(url)}" target="_blank" rel="noopener">{lbl}</a>')
        return lbl

    raw = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link_sub, raw)

    out = esc(raw)
    out = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", out)
    return re.sub(r"\x00R(\d+)\x00", lambda m: placeholders[int(m.group(1))], out)


def parse_and_render_full_report(md_text: str) -> dict[str, Any]:
    """Parse a full Briefer or Staker report from wg21-news/reports/ (YAML frontmatter + Markdown body + XML supplement)."""
    normalized = md_text.replace("\r\n", "\n")
    meta: dict[str, Any] = {}
    rem = normalized
    if normalized.startswith("---\n"):
        end_idx = normalized.find("\n---\n", 4)
        if end_idx != -1:
            meta = yaml.safe_load(normalized[4:end_idx]) or {}
            rem = normalized[end_idx + 5 :].lstrip("\n")

    # Extract line-anchored XML supplement (<wire-headline>, <summary>, <takeaways>)
    supp: dict[str, str] = {}
    supp_start = len(rem)
    for tag in ("wire-headline", "summary", "takeaways"):
        pat = re.compile(
            rf"^<{tag}>[ \t]*\n(.*?)\n</{tag}>[ \t]*$",
            re.MULTILINE | re.DOTALL,
        )
        m_tag = pat.search(rem)
        if m_tag:
            supp_start = min(supp_start, m_tag.start())
            supp[tag] = m_tag.group(1).strip()

    clean_md = rem[:supp_start].strip()
    lines = clean_md.splitlines()
    title = ""
    if lines and lines[0].strip().startswith("# "):
        title = lines[0].strip()[2:].strip()
        body_lines = lines[1:]
    else:
        body_lines = lines

    deck = str(meta.get("deck") or "").strip()
    verdict_line = str(meta.get("verdict_line") or "").strip()
    published_at = str(meta.get("published_at") or "").strip()
    model_slug = str(meta.get("model") or "").strip()
    desk_slug = str(meta.get("desk_slug") or "r-analyst-desk").strip()
    byline = f"Published {published_at}" if published_at else ""
    raw_takeaways = [ln.strip() for ln in (supp.get("takeaways") or "").splitlines() if ln.strip()]
    takeaways = [re.sub(r"^-\s+", "", ln) for ln in raw_takeaways]
    out_blocks: list[str] = []
    toc: list[tuple[str, str]] = []
    i = 0
    m = len(body_lines)
    sec_counter = 0

    while i < m:
        raw_line = body_lines[i]
        line = raw_line.strip()
        if not line:
            i += 1
            continue

        if line == "---":
            out_blocks.append('<hr class="editorial-hr">')
            i += 1
            continue

        if line.startswith("## "):
            sec_counter += 1
            h_txt = line[3:].strip()
            sec_id = f"sec-{sec_counter}"
            toc.append((sec_id, h_txt))
            out_blocks.append(f'<h2 id="{sec_id}">{format_report_inline(h_txt)}</h2>')
            i += 1
            continue

        if line.startswith("### "):
            h_txt = line[4:].strip()
            out_blocks.append(f"<h3>{format_report_inline(h_txt)}</h3>")
            i += 1
            continue

        if line.startswith("#### "):
            h_txt = line[5:].strip()
            out_blocks.append(f"<h4>{format_report_inline(h_txt)}</h4>")
            i += 1
            continue

        # Pipe table block
        if line.startswith("|") and i + 1 < m and TABLE_SEP_RE.match(body_lines[i + 1].strip()):
            header_cells = [c.strip() for c in line.strip("|").split("|")]
            i += 2
            body_rows: list[list[str]] = []
            while i < m and body_lines[i].strip().startswith("|"):
                r_line = body_lines[i].strip()
                if TABLE_SEP_RE.match(r_line):
                    i += 1
                    continue
                body_rows.append([c.strip() for c in r_line.strip("|").split("|")])
                i += 1
            thead = "<thead><tr>" + "".join(f"<th>{format_report_inline(c)}</th>" for c in header_cells) + "</tr></thead>"
            tbody = "<tbody>" + "".join(
                "<tr>" + "".join(f"<td>{format_report_inline(c)}</td>" for c in row) + "</tr>"
                for row in body_rows
            ) + "</tbody>"
            out_blocks.append(f'<div class="editorial-table-wrap"><table>{thead}{tbody}</table></div>')
            continue

        # Unordered list
        if line.startswith("- ") or line.startswith("* "):
            items: list[str] = []
            while i < m and (body_lines[i].strip().startswith("- ") or body_lines[i].strip().startswith("* ")):
                items.append(f"<li>{format_report_inline(body_lines[i].strip()[2:].strip())}</li>")
                i += 1
            out_blocks.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Ordered list (preserve start number and group items separated by single blank lines)
        m_ol = re.match(r"^(\d+)\.\s+", line)
        if m_ol:
            start_num = int(m_ol.group(1))
            items = []
            while i < m:
                cur_ol = body_lines[i].strip()
                if re.match(r"^\d+\.\s+", cur_ol):
                    item_body = re.sub(r"^\d+\.\s+", "", cur_ol)
                    items.append(f"<li>{format_report_inline(item_body)}</li>")
                    i += 1
                    continue
                if not cur_ol:
                    peek = i + 1
                    while peek < m and not body_lines[peek].strip():
                        peek += 1
                    if peek < m and re.match(r"^\d+\.\s+", body_lines[peek].strip()):
                        i = peek
                        continue
                break
            ol_open = f'<ol start="{start_num}">' if start_num != 1 else "<ol>"
            out_blocks.append(ol_open + "".join(items) + "</ol>")
            continue

        # Paragraph (preserve trailing backslash hard line breaks used in References)
        para_parts: list[str] = []
        while i < m:
            cur = body_lines[i].strip()
            if (
                not cur
                or cur == "---"
                or cur.startswith("## ")
                or cur.startswith("### ")
                or cur.startswith("#### ")
                or cur.startswith("- ")
                or cur.startswith("* ")
                or re.match(r"^\d+\.\s+", cur)
                or (cur.startswith("|") and i + 1 < m and TABLE_SEP_RE.match(body_lines[i + 1].strip()))
            ):
                break
            if cur.endswith("\\"):
                para_parts.append(format_report_inline(cur[:-1].rstrip()) + "<br>")
            else:
                para_parts.append(format_report_inline(cur))
            i += 1
        joined = " ".join(para_parts).replace("<br> ", "<br>")
        out_blocks.append(f"<p>{joined}</p>")

    return {
        "title": title,
        "deck": deck,
        "verdictLine": verdict_line,
        "byline": byline,
        "publishedAt": published_at,
        "model": model_slug,
        "deskSlug": desk_slug,
        "wireHeadline": supp.get("wire-headline") or title,
        "summary": supp.get("summary") or deck,
        "takeaways": takeaways,
        "toc": toc,
        "bodyHtml": "\n".join(out_blocks),
    }


def write_people_pages(
    people_by_slug: dict[str, dict[str, Any]],
    editorials: list[dict[str, Any]],
    feed_items: list[dict[str, Any]],
    talks: list[dict[str, Any]],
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
        active_nav="people",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    illustrated_slugs = [
        sl
        for sl, rec in sorted(
            people_by_slug.items(),
            key=lambda kv: (SYNTHETIC_DESK_ORDER.get(kv[0], 9), kv[1]["name"].lower()),
        )
        if rec.get("kind") in ("person", "synthetic-desk") and (site_root / "assets" / "portraits" / f"{sl}-graphite-portrait.jpg").is_file()
    ]
    desk_slugs_ordered = [
        sl for sl in illustrated_slugs if people_by_slug[sl].get("kind") == "synthetic-desk"
    ]

    desk_showcase_cards: list[str] = []
    human_dir_rows: list[str] = []

    count = 0
    for sl, rec in sorted(
        people_by_slug.items(),
        key=lambda kv: (SYNTHETIC_DESK_ORDER.get(kv[0], 9), kv[1]["name"].lower()),
    ):
        dest_dir = site_root / "people" / sl
        dest_dir.mkdir(parents=True, exist_ok=True)

        name = str(rec["name"])
        kind = str(rec.get("kind") or "person")
        role = str(rec.get("role") or "Paper Author")
        pill_cls = str(rec.get("pill_class") or "pill-wg21")
        origin = str(rec.get("origin") or "WG21 Standards Contributor")
        bio = str(rec.get("bio") or "")
        perspective = str(rec.get("perspective") or "")
        is_desk = kind == "synthetic-desk"

        other_desks_bar_html = ""
        if is_desk and len(desk_slugs_ordered) > 1:
            d_tabs = "".join(
                f'<a class="desk-tab{" active" if d_sl == sl else ""}" href="{rel_prefix}people/{esc(d_sl)}/">{esc(people_by_slug[d_sl]["name"])}</a>'
                for d_sl in desk_slugs_ordered
            )
            other_desks_bar_html = (
                '<div class="desk-bar" aria-label="Synthetic editorial desks" style="margin-bottom: 16px;">'
                '<span class="desk-bar-label">Synthetic Desks:</span>'
                f"{d_tabs}"
                "</div>"
            )

        perspective_section_html = ""
        if perspective:
            persp_body_html = fmt.render_prose(perspective, rel_prefix=rel_prefix)
            perspective_section_html = f"""    <div class="person-section" id="how-this-desk-thinks">
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; margin-bottom: 10px;">
        <h3 class="person-section-head" style="margin: 0;">How This Desk Thinks</h3>
        <button class="feedback-trigger" type="button" data-feedback-target="{esc(name)} - How This Desk Thinks" title="Report issue on this desk disclosure">Feedback</button>
      </div>
      <div class="panel editorial-prose" style="padding: 20px 24px;">
{persp_body_html}
      </div>
    </div>
"""

        if is_desk:
            person_eds = [
                ed_var
                for e in editorials
                for ed_var in (e.get("deskEditions") or [e])
                if ed_var.get("deskSlug") == sl
            ]
        else:
            person_eds = [e for e in editorials if sl in e["authorSlugs"]]

        person_feeds = [f for f in feed_items if f.get("author_slug") == sl]
        person_talk_revs: list[dict[str, Any]] = []
        person_company_reports: list[dict[str, str]] = []
        person_conf_dispatches: list[dict[str, Any]] = []
        if sl == "r-analyst-desk":
            for co in COMPANIES_CATALOG:
                if co.get("briefer_file"):
                    lbl, cls = co["briefer_badge"]
                    person_company_reports.append({
                        "org": co["name"],
                        "orgSlug": co["slug"],
                        "kind": "The Briefer",
                        "kindCls": "pill-gold",
                        "verdict": lbl,
                        "verdictCls": cls,
                        "href": f"companies/{co['slug']}/briefer/",
                        "summary": co["summary"],
                    })
                if co.get("staker_file"):
                    lbl, cls = co["staker_badge"]
                    person_company_reports.append({
                        "org": co["name"],
                        "orgSlug": co["slug"],
                        "kind": "The Staker",
                        "kindCls": "pill-red",
                        "verdict": lbl,
                        "verdictCls": cls,
                        "href": f"companies/{co['slug']}/staker/",
                        "summary": co["summary"],
                    })
        if sl == "r-conf-desk":
            person_conf_dispatches = list(CONFERENCES_CATALOG)

        for tk in talks:
            for rv in tk["reviews"]:
                if sl in rv["speakerSlugs"] or sl == rv["deskSlug"] or sl == rv["eventPersonSlug"]:
                    person_talk_revs.append(rv)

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
        if is_desk:
            stat_pills.append(f'<span class="pill pill-wg21">/people/{esc(sl)}/</span>')
        if sl in VERIFIED_COMPANY_AFFILIATIONS:
            co_slug, co_name = VERIFIED_COMPANY_AFFILIATIONS[sl]
            stat_pills.append(
                f'<a class="pill pill-green" href="{rel_prefix}companies/{esc(co_slug)}/" title="Verified employer dossier">Employer: {esc(co_name)} &rarr;</a>'
            )
        if person_eds:
            lbl_p = "Editorial" if len(person_eds) == 1 and is_desk else (
                "Editorials" if is_desk else ("Paper / Editorial" if len(person_eds) == 1 else "Papers / Editorials")
            )
            stat_pills.append(f'<span class="pill pill-wg21">{len(person_eds)} {lbl_p}</span>')
        if person_talk_revs:
            lbl_t = "Talk Review" if len(person_talk_revs) == 1 else "Talk Reviews"
            stat_pills.append(f'<span class="pill pill-gold">{len(person_talk_revs)} {lbl_t}</span>')
        if person_company_reports:
            lbl_c = "Company Report" if len(person_company_reports) == 1 else "Company Reports"
            stat_pills.append(f'<span class="pill pill-gold">{len(person_company_reports)} {lbl_c}</span>')
        if person_conf_dispatches:
            lbl_cd = "Conference Dispatch" if len(person_conf_dispatches) == 1 else "Conference Dispatches"
            stat_pills.append(f'<span class="pill pill-gold">{len(person_conf_dispatches)} {lbl_cd}</span>')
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
                if is_desk
                else "Standards Papers &amp; Editorial Coverage"
            )
            ed_rows: list[str] = []
            for ed in person_eds:
                wg_html = render_wg_pills_html(ed["groups"])
                sum_html = fmt.format_inline(ed["summary"], rel_prefix=rel_prefix, link_people=True)
                auth_html = format_author_links_html(ed["authors"], ed["authorSlugs"], rel_prefix)
                ed_rel = ed.get("editorialHref") or f"monitor/{ed['paperId']}/"
                ed_link_href = f"{rel_prefix}{ed_rel}"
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
            <h3><a href="{esc(ed_link_href)}">{esc(ed["headline"])}</a></h3>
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

        talks_section_html = ""
        if person_talk_revs:
            t_rows: list[str] = []
            for rv in person_talk_revs:
                wg_html = render_wg_pills_html(rv["groups"])
                sum_html = fmt.format_inline(rv["summary"], rel_prefix=rel_prefix, link_people=True)
                sp_html = format_author_links_html(rv["speakers"], rv["speakerSlugs"], rel_prefix)
                thumb_html = (
                    f'<a class="talk-card-thumb" href="{rel_prefix}talks/{esc(rv["talkSlug"])}/{esc(rv["deskRoute"])}/">'
                    f'<img src="{rel_prefix}{esc(rv["artwork"])}" alt="{esc(rv["artworkAlt"])}"></a>'
                    if rv["artwork"]
                    else ""
                )
                rel_p_html = "".join(
                    f'<a class="paper-id-link" href="{esc(fmt.paper_href(pid))}" target="_blank" rel="noopener">{esc(pid)}</a>'
                    for pid in rv["relatedPapers"]
                )
                desk_pill_html = (
                    ""
                    if sl == rv["deskSlug"]
                    else f'<a class="pill pill-gold" href="{rel_prefix}people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a>'
                )
                t_rows.append(
                    f"""          <article class="archive-row">
            <div class="talk-card-row">
              {thumb_html}
              <div>
                <div class="card-meta-row">
                  <div class="card-meta-left">
                    <span class="pill pill-ai">Talk Review</span>
                    {desk_pill_html}
                    {wg_html}
                    {rel_p_html}
                  </div>
                  <span class="card-category">
                    <a class="cat-link" href="{rel_prefix}conferences/{esc(rv["conferenceSlug"])}/">{esc(rv["conference"])}</a>
                  </span>
                </div>
                <h3><a href="{rel_prefix}talks/{esc(rv["talkSlug"])}/{esc(rv["deskRoute"])}/">{esc(rv["headline"])}</a></h3>
                <p>{sum_html}</p>
                <div class="archive-row-foot">
                  <span>Speaker: {sp_html} &middot; Runtime {esc(rv["duration"])}</span>
                  <span>Reviewed: {esc(rv["publishedAt"])}</span>
                </div>
              </div>
            </div>
          </article>"""
                )
            talks_section_html = f"""    <div class="person-section">
      <h3 class="person-section-head">Conference Talks &amp; Editorial Reviews ({len(person_talk_revs)})</h3>
      <div class="archive-list" style="margin-top: 0;">
{chr(10).join(t_rows)}
      </div>
    </div>"""

        conf_dispatches_section_html = ""
        if person_conf_dispatches:
            cd_rows = [
                f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-gold">Conference Dispatch</span>
                <span class="pill {esc(cf['status_badge'][1])}">{esc(cf['status_badge'][0])}</span>
              </div>
              <span class="card-category">{esc(cf['dates'])} &middot; {esc(cf['location'])}</span>
            </div>
            <h3><a href="{rel_prefix}conferences/{esc(cf['slug'])}/">{esc(cf['headline'])}</a></h3>
            <p>{esc(cf['summary'])}</p>
          </article>"""
                for cf in person_conf_dispatches
            ]
            conf_dispatches_section_html = f"""    <div class="person-section">
      <h3 class="person-section-head">Published Conference Dispatches ({len(person_conf_dispatches)})</h3>
      <div class="archive-list" style="margin-top: 0;">
{chr(10).join(cd_rows)}
      </div>
    </div>"""

        company_reports_section_html = ""
        if person_company_reports:
            cr_rows = [
                f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill {esc(cr['kindCls'])}">{esc(cr['kind'])}</span>
                <span class="pill {esc(cr['verdictCls'])}">{esc(cr['verdict'])}</span>
              </div>
              <span class="card-category"><a class="cat-link" href="{rel_prefix}companies/{esc(cr['orgSlug'])}/">{esc(cr['org'])}</a></span>
            </div>
            <h3><a href="{rel_prefix}{esc(cr['href'])}">{esc(cr['kind'])}: {esc(cr['org'])}</a></h3>
            <p>{esc(cr['summary'])}</p>
          </article>"""
                for cr in person_company_reports
            ]
            company_reports_section_html = f"""    <div class="person-section">
      <h3 class="person-section-head">Published Institutional Reports ({len(person_company_reports)})</h3>
      <div class="archive-list" style="margin-top: 0;">
{chr(10).join(cr_rows)}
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

        profile_eyebrow = "Synthetic Editorial Desk" if is_desk else "Contributor Profile"

        if is_desk:
            total_items = len(person_eds) + len(person_talk_revs) + len(person_company_reports) + len(person_conf_dispatches)
            thumb_el = (
                f'<a class="desk-showcase-thumb" href="{esc(sl)}/">'
                f'<img src="../assets/portraits/{esc(sl)}-graphite-portrait.jpg" alt="{esc(name)}">'
                "</a>"
                if portrait_file.is_file()
                else ""
            )
            desk_showcase_cards.append(
                f"""        <article class="desk-showcase-card">
          {thumb_el}
          <div style="min-width: 0; flex: 1;">
            <div style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap; margin-bottom: 4px;">
              <span class="pill pill-ai">{esc(role)}</span>
              <span class="pill pill-wg21">{esc(origin)}</span>
              <span class="pill pill-gold">{total_items} Published</span>
            </div>
            <h3 style="font-family: var(--serif); font-size: 18px; margin: 2px 0 6px;"><a href="{esc(sl)}/" style="color: var(--text);">{esc(name)}</a></h3>
            <p style="font-size: 13.5px; color: var(--text-muted); line-height: 1.5; margin: 0 0 8px;">{fmt.format_inline(bio, rel_prefix="../")}</p>
            <div style="font-family: var(--mono); font-size: 11px; display: flex; gap: 12px; flex-wrap: wrap;">
              <a href="{esc(sl)}/"><strong>Open Desk Profile &rarr;</strong></a>
              <a href="{esc(sl)}/#how-this-desk-thinks">How This Desk Thinks &rarr;</a>
            </div>
          </div>
        </article>"""
            )
        else:
            emp_cell = "Independent / Ecosystem"
            if sl in VERIFIED_COMPANY_AFFILIATIONS:
                co_slug_h, co_name_h = VERIFIED_COMPANY_AFFILIATIONS[sl]
                emp_cell = f'<a class="person-link" href="../companies/{esc(co_slug_h)}/">{esc(co_name_h)}</a>'
            item_bits: list[str] = []
            if person_eds:
                item_bits.append(f"{len(person_eds)} paper{'s' if len(person_eds) != 1 else ''}")
            if person_talk_revs:
                item_bits.append(f"{len(person_talk_revs)} talk{'s' if len(person_talk_revs) != 1 else ''}")
            if person_feeds:
                item_bits.append(f"{len(person_feeds)} wire")
            cnt_cell = " &middot; ".join(item_bits) if item_bits else "Tracked"
            human_dir_rows.append(
                f"""          <tr data-search="{esc((name + ' ' + role + ' ' + origin).lower())}">
            <td><strong><a href="{esc(sl)}/">{esc(name)} &rarr;</a></strong></td>
            <td><span class="pill {esc(pill_cls)}">{esc(role)}</span></td>
            <td>{emp_cell}</td>
            <td style="font-family: var(--mono); font-size: 12px;">{cnt_cell}</td>
          </tr>"""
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
    {other_desks_bar_html}
    <section class="archive-head">
      <div class="archive-head-top">
        <div class="person-hero-layout">
          {portrait_html}
          <div>
            <div class="panel-title">{profile_eyebrow}</div>
            <h2 class="archive-title">{esc(name)}</h2>
            <p class="archive-sub">{fmt.format_inline(bio, rel_prefix=rel_prefix)}</p>
            <div class="person-stats">
              {stats_html}
              <button class="feedback-trigger" type="button" data-feedback-target="{esc(name)} - Bio &amp; Affiliation" title="Report issue on this contributor profile">Feedback</button>
            </div>
          </div>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="{rel_prefix}" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-nav" href="{rel_prefix}people/" style="color: var(--text); border-color: var(--border);">All People &amp; Desks</a>
          <a class="btn-nav" href="{rel_prefix}monitor/" style="color: var(--text); border-color: var(--border);">Editorials</a>
        </div>
      </div>
    </section>

{perspective_section_html}{papers_section_html}
{talks_section_html}
{company_reports_section_html}
{conf_dispatches_section_html}
{feeds_section_html}

    <div class="person-section">
      <h3 class="person-section-head">Illustrated Profiles &amp; Desks ({len(illustrated_slugs)})</h3>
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

    # Also generate /people/index.html directory page
    shell_people_dir = render_shell_header(
        rel_prefix="../",
        active_nav="people",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    people_hub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Editorial Desks &amp; Contributors - The WG21 Monitor</title>
  <link rel="stylesheet" href="../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_people_dir}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="archive-eyebrow">PEOPLE &amp; SYNTHETIC EDITORIAL DESKS</div>
          <h1 class="archive-title">Editorial Desks &amp; Contributors</h1>
          <p class="archive-sub">Every article, institutional report, and talk review on The WG21 Monitor credits a named synthetic robot desk at <code>/people/r-*-desk/</code> (with a full <em>How This Desk Thinks</em> disclosure) alongside individual profiles for standards paper authors, conference speakers, and ecosystem writers.</p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-nav" href="../monitor/" style="color: var(--text); border-color: var(--border);">Paper Editorials</a>
        </div>
      </div>
    </section>

    <section class="person-section">
      <h2 class="person-section-head">Synthetic Editorial Desks ({len(desk_showcase_cards)})</h2>
      <div class="desks-grid">
{chr(10).join(desk_showcase_cards)}
      </div>
    </section>

    <section class="person-section">
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin-bottom: 10px;">
        <h2 class="person-section-head" style="margin: 0;">Contributors, Speakers &amp; Community Sources ({len(human_dir_rows)})</h2>
        <input id="peopleFilterInput" type="search" placeholder="Filter contributors..." aria-label="Filter contributors" style="padding: 6px 11px; border-radius: 4px; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-size: 13px; min-width: 220px;">
      </div>
      <div class="company-dir-wrap">
        <table class="company-dir-table" id="peopleDirTable">
          <thead>
            <tr>
              <th>Contributor / Source</th>
              <th>Role</th>
              <th>Verified Affiliation</th>
              <th>Tracked Activity</th>
            </tr>
          </thead>
          <tbody>
{chr(10).join(human_dir_rows)}
          </tbody>
        </table>
      </div>
    </section>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
  <script>
    (function() {{
      const inp = document.getElementById('peopleFilterInput');
      const tbl = document.getElementById('peopleDirTable');
      if (!inp || !tbl) return;
      const rows = Array.from(tbl.querySelectorAll('tbody tr'));
      inp.addEventListener('input', () => {{
        const q = inp.value.trim().toLowerCase();
        rows.forEach(r => {{
          const hay = r.getAttribute('data-search') || '';
          r.style.display = (!q || hay.includes(q)) ? '' : 'none';
        }});
      }});
    }})();
  </script>
</body>
</html>
"""
    (site_root / "people" / "index.html").write_text(people_hub_html, encoding="utf-8", newline="\n")
    return count


def write_front_page(
    *,
    active_mailing: str,
    manifest: dict[str, Any],
    editorials: list[dict[str, Any]],
    feed_items: list[dict[str, Any]],
    talks: list[dict[str, Any]],
    agora_threads: list[dict[str, Any]],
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
            <a class="wire-headline" href="monitor/{esc(ed["paperId"])}/">{esc(ed["wireHeadline"])}</a>
            <div class="wire-sub"><a class="person-link" href="people/r-nb-desk/">Synthetic NB Desk</a> &middot; {esc(format_short_date(ed["publishedAt"]))}</div>
          </div>"""
        wire_combined.append((ed["publishedAt"] + "T12:00:00Z", entry_html))

    for fi in feed_items[:6]:
        entry_html = f"""          <div class="wire-entry">
            <div class="wire-kicker"><span class="{esc(fi.get("kicker_class") or "k-blue")}">{esc(fi.get("kicker_badge") or "Blog")}</span><span>{esc(fi.get("kicker_detail") or "isocpp.org")}</span></div>
            <a class="wire-headline" href="{esc(fi["url"])}" target="_blank" rel="noopener">{esc(fi["title"])} &nearr;</a>
            <div class="wire-sub"><a class="person-link" href="people/{esc(fi["author_slug"])}/">{esc(fi["author"])}</a> &middot; {esc(format_short_date(fi["published_at"]))}</div>
          </div>"""
        wire_combined.append((str(fi.get("published_ts") or fi["published_at"]), entry_html))

    # Company / Briefer / Staker release dispatches (published at 08:00 AM PT as first-class news)
    company_news = [
        (
            "2026-12-19T16:00:00Z",
            """          <div class="wire-entry">
            <div class="wire-kicker"><span class="k-red">Staker</span><span>Organizations</span></div>
            <a class="wire-headline" href="companies/wg21/staker/">Staker: WG21, the ISO C++ Standardization Committee</a>
            <div class="wire-sub"><a class="person-link" href="companies/wg21/">WG21</a> &middot; Capture Spine &middot; Dec 19</div>
          </div>""",
        ),
        (
            "2026-12-18T16:00:00Z",
            """          <div class="wire-entry">
            <div class="wire-kicker"><span class="k-green">Briefer</span><span>Companies</span></div>
            <a class="wire-headline" href="companies/bloomberg-lp/briefer/">Bloomberg L.P.: A Fortress in Succession</a>
            <div class="wire-sub"><a class="person-link" href="companies/bloomberg-lp/">Bloomberg L.P.</a> &middot; Functional &middot; Dec 18</div>
          </div>""",
        ),
        (
            "2026-12-17T16:00:00Z",
            """          <div class="wire-entry">
            <div class="wire-kicker"><span class="k-green">Briefer</span><span>Companies</span></div>
            <a class="wire-headline" href="companies/nvidia/briefer/">NVIDIA: Functional Dominance on Borrowed Ground</a>
            <div class="wire-sub"><a class="person-link" href="companies/nvidia/">NVIDIA</a> &middot; Functional &middot; Dec 17</div>
          </div>""",
        ),
    ]
    wire_combined.extend(company_news)

    for tk in talks:
        for desk_idx, rv in enumerate(tk["reviews"]):
            sp_first = (
                f'<a class="person-link" href="people/{esc(rv["speakerSlugs"][0])}/">{esc(rv["speakers"][0])}</a> &middot; '
                if rv["speakers"] and rv["speakerSlugs"]
                else ""
            )
            sort_hr = 17 - desk_idx if desk_idx < 5 else 12
            entry_html = f"""          <div class="wire-entry">
            <div class="wire-kicker"><span class="k-gold">Talk Review</span><a class="paper-id-link" href="conferences/{esc(rv["conferenceSlug"])}/">{esc(rv["conference"])}</a></div>
            <a class="wire-headline" href="talks/{esc(rv["talkSlug"])}/{esc(rv["deskRoute"])}/">{esc(rv["wireHeadline"])}</a>
            <div class="wire-sub">{sp_first}<a class="person-link" href="people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a> &middot; {esc(format_short_date(rv["publishedAt"]))}</div>
          </div>"""
            wire_combined.append((f"{rv['publishedAt']}T{sort_hr:02d}:30:00Z", entry_html))

    # Build dynamic Conference Spotlight items (newest talk desk reviews first, then conferences)
    conf_spotlight_items: list[dict[str, str]] = []
    for tk in talks:
        for rv in tk["reviews"]:
            sp_str = ", ".join(rv["speakers"]) if rv["speakers"] else "C++ Speaker"
            conf_spotlight_items.append(
                {
                    "img": rv["artwork"],
                    "alt": rv["artworkAlt"],
                    "bannerText": "",
                    "kind": "Talk Review",
                    "kindCls": "pill pill-ai",
                    "desk": rv["deskName"],
                    "deskHref": f"people/{rv['deskSlug']}/",
                    "deskCls": "pill pill-gold",
                    "meta": f"{rv['conference']} · {sp_str} · {rv['duration']}",
                    "title": rv["headline"],
                    "summary": rv["summary"],
                    "href": f"talks/{rv['talkSlug']}/{rv['deskRoute']}/",
                    "cta": "Read Review →",
                }
            )
    for cf in CONFERENCES_CATALOG[:2]:
        st_lbl, st_cls = cf["status_badge"]
        conf_spotlight_items.append(
            {
                "img": "",
                "alt": cf["name"],
                "bannerText": f"{cf['name']} · {cf['location']}",
                "kind": "Conference Dispatch",
                "kindCls": f"pill {st_cls}",
                "desk": "Synthetic Conf Desk",
                "deskHref": "people/r-conf-desk/",
                "deskCls": "pill pill-wg21",
                "meta": f"{cf['dates']} · {cf['location']} · {st_lbl}",
                "title": cf["headline"],
                "summary": cf["summary"],
                "href": f"conferences/{cf['slug']}/",
                "cta": "Open Conference →",
            }
        )
    cs_first = conf_spotlight_items[0]
    cs_thumb_inner = (
        f'<img id="confSpotlightImg" src="{esc(cs_first["img"])}" alt="{esc(cs_first["alt"])}">'
        if cs_first["img"]
        else f'<div class="conf-spotlight-banner"><span style="font-family: var(--mono); font-size: 10px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--gold);">Conference Track</span><strong style="font-family: var(--serif); font-size: 16px; margin-top: 3px;">{esc(cs_first["bannerText"])}</strong></div>'
    )
    conf_spotlight_json = json.dumps(conf_spotlight_items, ensure_ascii=False).replace("</", "<\\/")

    agora_spotlight_items: list[dict[str, Any]] = []
    for th in agora_threads[:6]:
        tc = th.get("top_comment") or {}
        grp = (th.get("groups") or ["Plenary"])[0]
        agora_spotlight_items.append(
            {
                "doc": th["document"],
                "group": grp,
                "title": th["title"],
                "meta": f"u/{th['poster']} · ▲ {th['upvotes']} ({th['upvote_pct']}%) · {th['comment_count']} replies · Rotates daily at 08:00 AM PT",
                "summary": th.get("summary") or "",
                "quote": tc.get("excerpt") or "",
                "quoteAuthor": f"{tc.get('author', '')} · ▲ {tc.get('score', 0)}" if tc else "",
                "href": f"agora/{th['document']}/",
                "cta": f"Open Thread ({th['comment_count']}) →",
            }
        )
    ag_first = agora_spotlight_items[0] if agora_spotlight_items else None
    agora_spotlight_json = json.dumps(agora_spotlight_items, ensure_ascii=False).replace("</", "<\\/")

    wire_combined.sort(key=lambda pair: pair[0], reverse=True)
    wire_list_html = "\n".join(html_frag for _, html_frag in wire_combined[:13])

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
              <h3><a href="monitor/{esc(sl_ed["paperId"])}/">{esc(sl_ed["headline"])}</a></h3>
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
                <a href="monitor/{esc(md_ed["paperId"])}/">{esc(md_ed["wireHeadline"])}</a>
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
            <h3><a href="monitor/{esc(d_ed["paperId"])}/">{esc(d_ed["headline"])}</a></h3>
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
            <a href="monitor/{esc(lead["paperId"])}/">{esc(lead["headline"])}</a>
          </h2>
{lead_media_html}
          <p class="hero-deck">
            {lead_sum_html}
          </p>
          <ul class="hero-bullets">
            {lead_bullets_html}
          </ul>
          <div class="hero-footer">
            <span><a class="person-link" href="people/r-nb-desk/">Synthetic NB Desk</a> &middot; {esc(format_long_date(lead["publishedAt"]))} <button class="feedback-trigger" type="button" data-feedback-target="{esc(lead['paperId'])} - Lead Story Summary &amp; Takeaways" title="Report issue on this inference-derived summary">Feedback</button></span>
            <div>
              <a href="monitor/{esc(lead["paperId"])}/"><strong>Read Full Editorial &rarr;</strong></a>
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
            <a class="event-banner" href="conferences/cpponline-2027/" style="display: block; text-decoration: none; color: inherit;">
              <div class="event-banner-overlay" style="background: linear-gradient(120deg, #16294a, #24457a);">
                <div class="event-top-row">
                  <span class="pill pill-blue">C++ Conference</span>
                  <span style="font-family: var(--mono); font-size: 10.5px;">ONLINE</span>
                </div>
                <div class="event-name">C++Online 2027</div>
              </div>
            </a>
            <div class="event-body">
              <span><strong>Mar 10-12, 2027</strong><br><small style="color: var(--text-dim);"><a class="person-link" href="conferences/cpponline-2027/">Conference Page &rarr;</a></small></span>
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
              <a class="donor-hero-logo" href="companies/cpp-alliance/"><img src="assets/logos/cpp-alliance.svg" alt="The C++ Alliance"></a>
              <div>
                <div style="font-size: 10.5px; font-family: var(--mono); text-transform: uppercase; color: var(--text-muted);">2026 Meeting Fund</div>
                <strong style="font-size: 14px;"><a class="person-link" href="companies/cpp-alliance/" style="color: var(--text);">The C++ Alliance</a></strong>
              </div>
            </div>
            <div class="donor-amt">$10,000</div>
          </div>

          <div class="donor-row">
            <span><span class="donor-label">Brno 2026</span><br><strong>Mendel University</strong></span>
            <span class="pill pill-green">Host</span>
          </div>
          <div class="donor-row">
            <span><span class="donor-label">London 2026</span><br><strong><a class="person-link" href="people/phil-nash/">Phil Nash</a> &middot; <a class="person-link" href="companies/standard-cpp-foundation/">Std C++ Foundation</a></strong></span>
            <span class="pill pill-blue">Sponsor</span>
          </div>
          <div class="donor-row">
            <span><span class="donor-label">Sofia 2025</span><br><strong>Chaos &middot; <a class="person-link" href="companies/cpp-alliance/">C++ Alliance</a></strong></span>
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

    <section class="shelf" id="spotlights" aria-label="Track spotlights">
      <div class="spotlight-shelf">
        <div class="panel" id="company-spotlight">
          <div>
            <div class="panel-head gold-rule">
              <h2 class="panel-title">Company Spotlight</h2>
              <a class="panel-link" href="companies/">All Companies &rarr;</a>
            </div>
            <div id="spotlightBody">
              <div class="spotlight-top">
                <div class="spotlight-logo-box"><img id="spotlightLogoImg" src="assets/logos/bloomberg-lp.svg" alt="Bloomberg L.P."></div>
                <div style="min-width: 0;">
                  <div style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap;">
                    <span class="pill pill-green" id="spotlightModePill">Briefer</span>
                    <span class="pill pill-wg21" id="spotlightVerdictPill">Functional</span>
                  </div>
                  <div style="font-family: var(--mono); font-size: 10.5px; color: var(--text-dim); margin-top: 3px;" id="spotlightSubMeta">Rotates daily at 08:00 AM PT</div>
                </div>
              </div>
              <h3 class="spotlight-title"><a id="spotlightTitleLink" href="companies/bloomberg-lp/briefer/">Bloomberg L.P.: A Fortress in Succession</a></h3>
              <p class="spotlight-summary" id="spotlightSummary">The most structurally defended company in financial infrastructure is testing whether its defenses substitute for adaptive leadership following its first-ever CEO transition.</p>
            </div>
          </div>
          <div class="spotlight-foot">
            <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
              <a id="spotlightCta" href="companies/bloomberg-lp/briefer/"><strong>Read Briefer &rarr;</strong></a>
              <button class="feedback-trigger" type="button" data-feedback-target="Company Spotlight - Bloomberg L.P." title="Report issue on this company spotlight">Feedback</button>
            </div>
            <button class="pill-btn" id="spotlightCycleBtn" type="button" title="Preview daily rotation modes (Company / Briefer / Staker)">Next View &rarr;</button>
          </div>
        </div>

        <div class="panel" id="conference-spotlight">
          <div>
            <div class="panel-head gold-rule">
              <h2 class="panel-title">Conference Spotlight</h2>
              <a class="panel-link" href="conferences/">All Conferences &rarr;</a>
            </div>
            <div id="confSpotlightBody" class="conf-spotlight-body-grid">
              <a class="conf-spotlight-thumb" id="confSpotlightThumbLink" href="{esc(cs_first["href"])}">
                {cs_thumb_inner}
              </a>
              <div style="min-width: 0;">
                <div style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap; margin-bottom: 4px;">
                  <span class="{esc(cs_first["kindCls"])}" id="confSpotlightKindPill">{esc(cs_first["kind"])}</span>
                  <a class="{esc(cs_first["deskCls"])}" id="confSpotlightDeskPill" href="{esc(cs_first["deskHref"])}">{esc(cs_first["desk"])}</a>
                </div>
                <div style="font-family: var(--mono); font-size: 10.5px; color: var(--text-dim); margin-bottom: 4px;" id="confSpotlightMeta">{esc(cs_first["meta"])}</div>
                <h3 class="spotlight-title"><a id="confSpotlightTitleLink" href="{esc(cs_first["href"])}">{esc(cs_first["title"])}</a></h3>
                <p class="spotlight-summary" id="confSpotlightSummary">{esc(cs_first["summary"])}</p>
              </div>
            </div>
          </div>
          <div class="spotlight-foot">
            <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
              <a id="confSpotlightCta" href="{esc(cs_first["href"])}"><strong>{esc(cs_first["cta"])}</strong></a>
              <button class="feedback-trigger" type="button" data-feedback-target="Conference Spotlight - {esc(cs_first["title"])}" title="Report issue on this conference spotlight">Feedback</button>
            </div>
            <button class="pill-btn" id="confSpotlightCycleBtn" type="button" title="Preview daily rotation (Talk Desk Reviews &amp; Conference Dispatches)">Next View &rarr;</button>
          </div>
        </div>

        <div class="panel" id="agora-spotlight">
          <div>
            <div class="panel-head red-rule">
              <h2 class="panel-title">Agora Spotlight</h2>
              <a class="panel-link" href="agora/">All Agora Threads &rarr;</a>
            </div>
            <div id="agoraSpotlightBody">
              <div style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap; margin-bottom: 6px;">
                <span class="ag-paper-code" id="agoraSpotlightDoc">{esc(ag_first["doc"]) if ag_first else ""}</span>
                <span class="pill pill-wg21" id="agoraSpotlightGroup">{esc(ag_first["group"]) if ag_first else ""}</span>
                <span class="ag-drip-tag"><span class="ag-drip-dot"></span> 08:00 AM PT</span>
              </div>
              <div style="font-family: var(--mono); font-size: 10.5px; color: var(--text-dim); margin-bottom: 6px;" id="agoraSpotlightMeta">{esc(ag_first["meta"]) if ag_first else ""}</div>
              <h3 class="spotlight-title"><a id="agoraSpotlightTitleLink" href="{esc(ag_first["href"]) if ag_first else "agora/"}">{esc(ag_first["title"]) if ag_first else ""}</a></h3>
              <blockquote class="ag-spot-quote">
                <span id="agoraSpotlightQuote">&ldquo;{esc(ag_first["quote"]) if ag_first else ""}&rdquo;</span>
                <cite id="agoraSpotlightCite">{esc(ag_first["quoteAuthor"]) if ag_first else ""}</cite>
              </blockquote>
            </div>
          </div>
          <div class="spotlight-foot">
            <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
              <a id="agoraSpotlightCta" href="{esc(ag_first["href"]) if ag_first else "agora/"}"><strong>{esc(ag_first["cta"]) if ag_first else "Open Agora"}</strong></a>
              <button class="feedback-trigger" type="button" data-feedback-target="Agora Spotlight" title="Report issue on this Agora spotlight">Feedback</button>
            </div>
            <button class="pill-btn" id="agoraSpotlightCycleBtn" type="button" title="Preview daily 08:00 AM PT Agora spotlight rotation">Next View &rarr;</button>
          </div>
        </div>
      </div>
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
        <span><strong>Editorial Disclosure:</strong> Editorials below are generated from primary mailing papers by a synthetic National Body journalist pipeline and fact-checked against source text. <button class="feedback-trigger" type="button" data-feedback-target="Mailing Desk Card Summaries" title="Report issue on Mailing Desk summaries">Feedback</button></span>
        <div>
          <a href="monitor/"><strong>Browse All {len(editorials)} Editorials &rarr;</strong></a>
          &nbsp;&middot;&nbsp;
          <a href="people/"><strong>Editorial Desks &amp; People &rarr;</strong></a>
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

    (function() {{
      const items = [
        {{
          logo: 'assets/logos/bloomberg-lp.svg', alt: 'Bloomberg L.P.', mode: 'Briefer', modeCls: 'pill pill-green', verdict: 'Functional',
          meta: 'Rotates daily at 08:00 AM PT · Full Report',
          title: 'Bloomberg L.P.: A Fortress in Succession',
          summary: 'The most structurally defended company in financial infrastructure is testing whether its defenses substitute for adaptive leadership following its first-ever CEO transition.',
          href: 'companies/bloomberg-lp/briefer/', cta: 'Read Briefer →'
        }},
        {{
          logo: 'assets/logos/wg21.svg', alt: 'WG21', plateDark: true, mode: 'Staker', modeCls: 'pill pill-red', verdict: 'Capture Spine',
          meta: 'Rotates daily at 08:00 AM PT · Full Report',
          title: 'Staker: WG21, the ISO C++ Standardization Committee',
          summary: 'A member-run C++ standards body where corporate funders and a founding cohort hold structural power the ecosystem\\'s millions of users cannot reach.',
          href: 'companies/wg21/staker/', cta: 'Read Staker →'
        }},
        {{
          logo: 'assets/logos/nvidia.svg', alt: 'NVIDIA', mode: 'Briefer', modeCls: 'pill pill-green', verdict: 'Functional',
          meta: 'Rotates daily at 08:00 AM PT · Full Report',
          title: 'NVIDIA: Functional Dominance on Borrowed Ground',
          summary: 'A functional institution whose ecosystem flywheel generates self-reinforcing dominance, while capacity-constrained pricing power finances the displacement programs of its own customers.',
          href: 'companies/nvidia/briefer/', cta: 'Read Briefer →'
        }},
        {{
          logo: 'assets/logos/standard-cpp-foundation.svg', alt: 'Standard C++ Foundation', mode: 'Briefer', modeCls: 'pill pill-red', verdict: 'Cargo Cult',
          meta: 'Rotates daily at 08:00 AM PT · Full Report',
          title: 'A Foundation Built on One Conference',
          summary: 'The Standard C++ Foundation operates as a $2 million conference-organizing entity governed by a five-person self-selecting board without community accountability mechanisms.',
          href: 'companies/standard-cpp-foundation/briefer/', cta: 'Read Briefer →'
        }},
        {{
          logo: 'assets/logos/bloomberg-lp.svg', alt: 'Bloomberg L.P.', mode: 'Company Dossier', modeCls: 'pill pill-gold', verdict: '6 Contributors',
          meta: 'Rotates daily at 08:00 AM PT · Financial Infrastructure',
          title: 'Bloomberg L.P.',
          summary: 'Private financial data and trading terminal provider (~20,000 employees, ~325,000 seats). Major ISO C++ sponsor, LWG Vice-Chair employer, and Contracts driver.',
          href: 'companies/bloomberg-lp/', cta: 'Open Dossier →'
        }}
      ];
      let idx = 0;
      const btn = document.getElementById('spotlightCycleBtn');
      if (!btn) return;
      btn.addEventListener('click', () => {{
        idx = (idx + 1) % items.length;
        const it = items[idx];
        const img = document.getElementById('spotlightLogoImg');
        if (img) {{
          img.src = it.logo; img.alt = it.alt;
          img.parentElement.classList.toggle('plate-dark', Boolean(it.plateDark));
        }}
        const mp = document.getElementById('spotlightModePill');
        mp.textContent = it.mode; mp.className = it.modeCls;
        document.getElementById('spotlightVerdictPill').textContent = it.verdict;
        document.getElementById('spotlightSubMeta').textContent = it.meta;
        const tl = document.getElementById('spotlightTitleLink');
        tl.textContent = it.title; tl.href = it.href;
        document.getElementById('spotlightSummary').textContent = it.summary;
        const cta = document.getElementById('spotlightCta');
        cta.href = it.href;
        cta.innerHTML = '<strong>' + it.cta + '</strong>';
      }});
    }})();

    (function() {{
      const confItems = {conf_spotlight_json};
      let cIdx = 0;
      const cBtn = document.getElementById('confSpotlightCycleBtn');
      if (!cBtn) return;
      cBtn.addEventListener('click', () => {{
        cIdx = (cIdx + 1) % confItems.length;
        const it = confItems[cIdx];
        const thumbLink = document.getElementById('confSpotlightThumbLink');
        if (thumbLink) {{
          thumbLink.href = it.href;
          if (it.img) {{
            thumbLink.innerHTML = '<img id="confSpotlightImg" src="' + it.img + '" alt="' + it.alt + '">';
          }} else {{
            thumbLink.innerHTML = '<div class="conf-spotlight-banner"><span style="font-family: var(--mono); font-size: 10px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--gold);">Conference Track</span><strong style="font-family: var(--serif); font-size: 16px; margin-top: 3px;">' + it.bannerText + '</strong></div>';
          }}
        }}
        const kp = document.getElementById('confSpotlightKindPill');
        kp.textContent = it.kind; kp.className = it.kindCls;
        const dp = document.getElementById('confSpotlightDeskPill');
        if (dp) {{ dp.textContent = it.desk; dp.className = it.deskCls; dp.href = it.deskHref; }}
        document.getElementById('confSpotlightMeta').textContent = it.meta;
        const tl = document.getElementById('confSpotlightTitleLink');
        tl.textContent = it.title; tl.href = it.href;
        document.getElementById('confSpotlightSummary').textContent = it.summary;
        const cta = document.getElementById('confSpotlightCta');
        cta.href = it.href;
        cta.innerHTML = '<strong>' + it.cta + '</strong>';
      }});
    }})();

    (function() {{
      const agItems = {agora_spotlight_json};
      let aIdx = 0;
      const aBtn = document.getElementById('agoraSpotlightCycleBtn');
      if (!aBtn || !agItems.length) return;
      aBtn.addEventListener('click', () => {{
        aIdx = (aIdx + 1) % agItems.length;
        const it = agItems[aIdx];
        document.getElementById('agoraSpotlightDoc').textContent = it.doc;
        document.getElementById('agoraSpotlightGroup').textContent = it.group;
        document.getElementById('agoraSpotlightMeta').textContent = it.meta;
        const tl = document.getElementById('agoraSpotlightTitleLink');
        tl.textContent = it.title; tl.href = it.href;
        document.getElementById('agoraSpotlightQuote').textContent = '\u201C' + it.quote + '\u201D';
        document.getElementById('agoraSpotlightCite').textContent = it.quoteAuthor;
        const cta = document.getElementById('agoraSpotlightCta');
        cta.href = it.href;
        cta.innerHTML = '<strong>' + it.cta + '</strong>';
      }});
    }})();
  </script>
</body>
</html>
"""
    (site_root / "index.html").write_text(index_html, encoding="utf-8", newline="\n")


def write_company_pages(
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    editorials: list[dict[str, Any]],
    talks: list[dict[str, Any]],
    people_by_slug: dict[str, dict[str, Any]],
    fmt: RichTextFormatter,
    news_root: Path,
    site_root: Path,
) -> int:
    """Generate /companies/, all /companies/<slug>/ dossiers, and full Briefer/Staker report pages from wg21-news/reports/."""
    reports_root = news_root / "reports"
    co_root = site_root / "companies"
    if co_root.exists():
        shutil.rmtree(co_root)
    co_root.mkdir(parents=True, exist_ok=True)

    shell_dir = render_shell_header(
        rel_prefix="../",
        active_nav="companies",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    shell_co = render_shell_header(
        rel_prefix="../../",
        active_nav="companies",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    shell_rep = render_shell_header(
        rel_prefix="../../../",
        active_nav="companies",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    page_count = 0
    dir_rows_html: list[str] = []

    for co in COMPANIES_CATALOG:
        slug = co["slug"]
        name = co["name"]
        logo_rel = str(co.get("logo") or "").strip()
        has_logo = bool(logo_rel and (site_root / logo_rel).is_file())
        plate_cls = " plate-dark" if (has_logo and co.get("plate") == "dark") else ""
        dir_logo_inner = f'<img src="../{esc(logo_rel)}" alt="{esc(name)}">' if has_logo else '<div class="logo-placeholder" aria-hidden="true"></div>'
        co_logo_inner = f'<img src="../../{esc(logo_rel)}" alt="{esc(name)}">' if has_logo else '<div class="logo-placeholder" aria-hidden="true"></div>'
        rep_logo_inner = f'<img src="../../../{esc(logo_rel)}" alt="{esc(name)}">' if has_logo else '<div class="logo-placeholder" aria-hidden="true"></div>'
        co_people = [(sl, people_by_slug[sl]["name"]) for sl in co["contributors"] if sl in people_by_slug]
        co_slug_set = {sl for sl, _ in co_people}
        co_editorials = [ed for ed in editorials if any(a in co_slug_set for a in ed["authorSlugs"])]
        co_confs = [cf for cf in CONFERENCES_CATALOG if slug in (cf.get("sponsor_companies") or ())]
        co_conf_slugs = {cf["slug"] for cf in co_confs}
        co_talk_revs = [
            rv
            for tk in talks
            for rv in tk["reviews"]
            if any(sp in co_slug_set for sp in rv["speakerSlugs"]) or rv["conferenceSlug"] in co_conf_slugs
        ]

        brf_path = (reports_root / co["briefer_file"]) if co["briefer_file"] else None
        stk_path = (reports_root / co["staker_file"]) if co["staker_file"] else None
        brf_parsed = parse_and_render_full_report(brf_path.read_text(encoding="utf-8")) if (brf_path and brf_path.is_file()) else None
        stk_parsed = parse_and_render_full_report(stk_path.read_text(encoding="utf-8")) if (stk_path and stk_path.is_file()) else None

        brf_lbl, brf_cls = co["briefer_badge"]
        stk_lbl, stk_cls = co["staker_badge"]
        brf_cell = f'<a href="{esc(slug)}/briefer/"><span class="pill {esc(brf_cls)}">{esc(brf_lbl)}</span></a>' if brf_parsed else f'<span class="pill {esc(brf_cls)}">{esc(brf_lbl)}</span>'
        stk_cell = f'<a href="{esc(slug)}/staker/"><span class="pill {esc(stk_cls)}">{esc(stk_lbl)}</span></a>' if stk_parsed else f'<span class="pill {esc(stk_cls)}">{esc(stk_lbl)}</span>'

        contrib_lbl = f"{len(co_people)} verified" if co_people else "Institutional"
        dir_rows_html.append(
            f"""          <tr>
            <td>
              <div style="display: flex; align-items: center; gap: 12px;">
                <a class="dir-logo-thumb{plate_cls}" href="{esc(slug)}/">{dir_logo_inner}</a>
                <strong><a href="{esc(slug)}/">{esc(name)} &rarr;</a></strong>
              </div>
            </td>
            <td>{esc(co["sector"])}</td>
            <td>{esc(contrib_lbl)}</td>
            <td>{esc(co["footprint"])}</td>
            <td>{brf_cell}</td>
            <td>{stk_cell}</td>
          </tr>"""
        )

        # Build /companies/<slug>/ dossier page
        top_report_btns: list[str] = []
        if brf_parsed:
            top_report_btns.append('<a class="btn-gold" href="briefer/">The Briefer &rarr;</a>')
        if stk_parsed:
            top_report_btns.append('<a class="btn-nav" href="staker/" style="color: var(--rust); border-color: var(--border-rust);">The Staker &rarr;</a>')

        if brf_parsed:
            brf_card = f"""        <article class="company-report-card">
          <div>
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-gold">The Briefer</span>
                <span class="pill {esc(brf_cls)}">{esc(brf_lbl)}</span>
              </div>
              <span style="font-family: var(--mono); font-size: 11px; color: var(--text-dim);">{esc(brf_parsed["byline"])}</span>
            </div>
            <h3><a href="briefer/">{esc(brf_parsed["title"])}</a></h3>
            <p>{esc(brf_parsed["deck"] or co["summary"])}</p>
          </div>
          <div class="company-report-foot">
            <span>Full report ({len(brf_parsed["toc"])} sections)</span>
            <a href="briefer/"><strong>Read Full Briefer &rarr;</strong></a>
          </div>
        </article>"""
        else:
            brf_card = f"""        <article class="company-report-card">
          <div>
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-gold">The Briefer</span>
                <span class="pill pill-wg21">Queued</span>
              </div>
            </div>
            <h3>Structural Assessment Pending</h3>
            <p>The 45-test structural Brief for {esc(name)} is queued for generation and 24-hour human sign-off before releasing at 08:00 AM PT.</p>
          </div>
          <div class="company-report-foot">
            <span>Status: Awaiting pipeline run</span>
            <a href="../../admin/review/">View Review Queue &rarr;</a>
          </div>
        </article>"""

        if stk_parsed:
            stk_card = f"""        <article class="company-report-card staker-card">
          <div>
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-red">The Staker</span>
                <span class="pill {esc(stk_cls)}">{esc(stk_lbl)}</span>
              </div>
              <span style="font-family: var(--mono); font-size: 11px; color: var(--text-dim);">{esc(stk_parsed["byline"])}</span>
            </div>
            <h3><a href="staker/">{esc(stk_parsed["title"])}</a></h3>
            <p>{esc(stk_parsed["deck"] or co["summary"])}</p>
          </div>
          <div class="company-report-foot">
            <span>Full assessment ({len(stk_parsed["toc"])} sections)</span>
            <a href="staker/" style="color: var(--rust);"><strong>Read Full Staker &rarr;</strong></a>
          </div>
        </article>"""
        else:
            stk_card = f"""        <article class="company-report-card staker-card">
          <div>
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-red">The Staker</span>
                <span class="pill pill-wg21">Queued</span>
              </div>
            </div>
            <h3>Stakeholder Power Map Pending</h3>
            <p>The 16-step stakeholder power and incentive assessment for {esc(name)} is queued for generation and human review.</p>
          </div>
          <div class="company-report-foot">
            <span>Status: Awaiting pipeline run</span>
            <a href="../../admin/review/">View Review Queue &rarr;</a>
          </div>
        </article>"""

        people_section_html = ""
        if co_people:
            pills_html = "\n        ".join(
                f'<a class="pill pill-wg21" href="../../people/{esc(sl)}/">{esc(nm)}</a>'
                for sl, nm in co_people
            )
            people_section_html = f"""    <section class="person-section">
      <h2 class="person-section-head">Affiliated WG21 Contributors ({len(co_people)})</h2>
      <div style="display: flex; gap: 8px; flex-wrap: wrap;">
        {pills_html}
      </div>
    </section>"""

        papers_section_html = ""
        if co_editorials:
            ed_rows: list[str] = []
            for ed in co_editorials:
                wg_html = render_wg_pills_html(ed["groups"])
                sum_html = fmt.format_inline(ed["summary"], rel_prefix="../../", link_people=True)
                auth_html = format_author_links_html(ed["authors"], ed["authorSlugs"], "../../")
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
                <a class="cat-link" href="../../monitor/?category={esc(ed["category"])}">{esc(ed["categoryLabel"])}</a>
              </span>
            </div>
            <h3><a href="../../monitor/{esc(ed["paperId"])}/">{esc(ed["headline"])}</a></h3>
            <p>{sum_html}</p>
            <div class="archive-row-foot">
              <span>Paper authors: {auth_html}</span>
              <span>Published: {esc(ed["publishedAt"])}</span>
            </div>
          </article>"""
                )
            papers_section_html = f"""    <section class="person-section">
      <h2 class="person-section-head">Aggregated WG21 Papers &amp; Editorial Coverage ({len(co_editorials)})</h2>
      <div class="archive-list">
{chr(10).join(ed_rows)}
      </div>
    </section>"""

        confs_section_html = ""
        if co_confs or co_talk_revs:
            cf_items: list[str] = []
            for cf in co_confs:
                st_lbl, st_cls = cf["status_badge"]
                cf_items.append(
                    f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-gold">Conference</span>
                <span class="pill {esc(st_cls)}">{esc(st_lbl)}</span>
                <span>{esc(cf["dates"])} &middot; {esc(cf["location"])}</span>
              </div>
            </div>
            <h3><a href="../../conferences/{esc(cf["slug"])}/">{esc(cf["headline"])}</a></h3>
            <p>{esc(cf["summary"])}</p>
          </article>"""
                )
            for rv in co_talk_revs:
                sp_html = format_author_links_html(rv["speakers"], rv["speakerSlugs"], "../../")
                sum_html = fmt.format_inline(rv["summary"], rel_prefix="../../", link_people=True)
                cf_items.append(
                    f"""          <article class="archive-row">
            <div class="card-meta-row">
              <div class="card-meta-left">
                <span class="pill pill-ai">Talk Review</span>
                <a class="pill pill-gold" href="../../people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a>
                <a class="cat-link" href="../../conferences/{esc(rv["conferenceSlug"])}/">{esc(rv["conference"])}</a>
              </div>
              <span class="card-category">{esc(rv["publishedAt"])}</span>
            </div>
            <h3><a href="../../talks/{esc(rv["talkSlug"])}/{esc(rv["deskRoute"])}/">{esc(rv["headline"])}</a></h3>
            <p>{sum_html}</p>
            <div class="archive-row-foot">
              <span>Speaker: {sp_html} &middot; Runtime {esc(rv["duration"])}</span>
              <span>Desk: <a class="person-link" href="../../people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a></span>
            </div>
          </article>"""
                )
            confs_section_html = f"""    <section class="person-section">
      <h2 class="person-section-head">Conferences &amp; Reviewed Presentations ({len(co_confs) + len(co_talk_revs)})</h2>
      <div class="archive-list">
{chr(10).join(cf_items)}
      </div>
    </section>"""

        co_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(name)} - Company Dossier - The WG21 Monitor</title>
  <link rel="stylesheet" href="../../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_co}

  <main class="container">
    <div class="editorial-topbar">
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; All Companies</a>
        <a class="btn-nav" href="../../" style="color: var(--text); border-color: var(--border);">Home</a>
      </div>
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        {' '.join(top_report_btns)}
      </div>
    </div>

    <section class="archive-head" style="margin-top: 16px;">
      <div class="person-hero-layout">
        <div class="logo-frame">
          <div class="logo-inset">
            <div class="logo-box{plate_cls}">
              {co_logo_inner}
            </div>
          </div>
        </div>
        <div style="flex: 1; min-width: 260px;">
          <div class="archive-eyebrow">ORGANIZATION DOSSIER &middot; WG21 STAKEHOLDER</div>
          <h1 class="archive-title">{esc(name)}</h1>
          <p class="archive-sub">{esc(co["summary"])}</p>
          <div class="person-stats">
            <span class="pill pill-gold">{esc(co["sector"])}</span>
            <span class="pill pill-wg21">{esc(co["hq"])}</span>
            <span class="pill pill-wg21">{esc(co["footprint"])}</span>
            {f'<span class="pill pill-wg21">{len(co_people)} Verified Contributors</span>' if co_people else ''}
            {f'<span class="pill pill-wg21">{len(co_editorials)} Papers Tracked</span>' if co_editorials else ''}
            <button class="feedback-trigger" type="button" data-feedback-target="{esc(name)} - Company Dossier &amp; Logo" title="Report issue on this organization dossier">Feedback</button>
          </div>
        </div>
      </div>
    </section>

    <section class="person-section">
      <h2 class="person-section-head">Dedicated Intelligence Reports</h2>
      <div class="company-reports-grid">
{brf_card}
{stk_card}
      </div>
    </section>

{people_section_html}
{confs_section_html}
{papers_section_html}
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
        slug_dir = co_root / slug
        slug_dir.mkdir(parents=True, exist_ok=True)
        (slug_dir / "index.html").write_text(co_html, encoding="utf-8", newline="\n")
        page_count += 1

        # Dedicated full report pages (Briefer and/or Staker)
        for rep_kind, parsed, badge_pair, sibling_exists in (
            ("briefer", brf_parsed, co["briefer_badge"], stk_parsed is not None),
            ("staker", stk_parsed, co["staker_badge"], brf_parsed is not None),
        ):
            if not parsed:
                continue
            is_staker = rep_kind == "staker"
            kind_title = "The Staker" if is_staker else "The Briefer"
            kind_pill = "pill-red" if is_staker else "pill-gold"
            border_style = ' style="border-top-color: var(--border-rust);"' if is_staker else ""
            panel_rule = "red-rule" if is_staker else "gold-rule"
            sib_kind = "briefer" if is_staker else "staker"
            sib_label = "The Briefer" if is_staker else "The Staker"
            sib_btn = (
                f'<a class="btn-gold" href="../{sib_kind}/">Switch to {sib_label} &rarr;</a>'
                if sibling_exists
                else ""
            )
            toc_lis = "\n            ".join(
                f'<li><a href="#{esc(sec_id)}">{esc(sec_title)}</a></li>'
                for sec_id, sec_title in parsed["toc"]
            )
            verdict_html = (
                f'<p style="font-size: 14.5px; color: var(--text-muted); margin-top: 0; margin-bottom: 12px;">{format_report_inline(parsed["verdictLine"])}</p>'
                if parsed["verdictLine"]
                else ""
            )
            rep_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(parsed["title"])} - {kind_title} - The WG21 Monitor</title>
  <link rel="stylesheet" href="../../../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_rep}

  <main class="container">
    <div class="editorial-topbar">
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; {esc(name)}</a>
        <a class="btn-nav" href="../../" style="color: var(--text); border-color: var(--border);">All Companies</a>
      </div>
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        {sib_btn}
      </div>
    </div>

    <div class="editorial-layout">
      <article class="editorial-article"{border_style}>
        <div class="card-meta-row" style="margin-bottom: 6px;">
          <div class="card-meta-left">
            <span class="pill {kind_pill}">{kind_title}</span>
            <span class="pill {esc(badge_pair[1])}">{esc(badge_pair[0])}</span>
            <span class="pill pill-wg21">{len(parsed["toc"])} Sections</span>
          </div>
          <button class="feedback-trigger" type="button" data-feedback-target="{esc(kind_title)}: {esc(name)}" title="Report issue on this full report">Feedback</button>
        </div>

        <h1 class="editorial-title">{esc(parsed["title"])}</h1>
        <p style="font-family: var(--serif); font-size: 17px; font-weight: 600; margin-top: 0; margin-bottom: 10px;">{format_report_inline(parsed["deck"])}</p>
        {verdict_html}
        <div class="editorial-byline">
          <span>By <a class="person-link" href="../../../people/{esc(parsed['deskSlug'])}/">Synthetic Analyst Desk</a></span>
          <span>&middot;</span>
          <span>Subject: <a class="person-link" href="../">{esc(name)}</a></span>
          <span>&middot;</span>
          <span>{esc(parsed["byline"])}</span>
        </div>

        {('<ul class="hero-bullets" style="margin-bottom: 20px;">' + ''.join(f'<li>{format_report_inline(t)}</li>' for t in parsed['takeaways']) + '</ul>') if parsed['takeaways'] else ''}

        <div class="editorial-prose report-prose">
{parsed["bodyHtml"]}
        <hr class="editorial-hr">
        <p class="editorial-colophon"><em>{esc(ANALYST_DISCLAIMER_TEXT)}</em></p>
        <p class="editorial-colophon"><em>{esc(parsed["publishedAt"])} - {esc(parsed["model"])}</em></p>
        </div>
      </article>

      <aside class="editorial-docket" aria-label="{kind_title} docket">
        <div class="panel-head {panel_rule}">
          <h3 class="panel-title">{kind_title} Docket</h3>
          <span class="pill {esc(badge_pair[1])}">{esc(badge_pair[0])}</span>
        </div>
        <div class="docket-row">
          <div class="docket-label">Organization</div>
          <div class="docket-val">
            <a class="docket-logo-box{plate_cls}" href="../">{rep_logo_inner}</a>
            <a class="person-link" href="../"><strong>{esc(name)}</strong></a>
          </div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Analysis Desk</div>
          <div class="docket-val">
            <a class="person-link" href="../../../people/{esc(parsed['deskSlug'])}/">Synthetic Analyst Desk</a>
            <br><small style="color: var(--text-dim); font-family: var(--mono);"><a href="../../../people/{esc(parsed['deskSlug'])}/#how-this-desk-thinks">How this desk thinks &rarr;</a></small>
          </div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Report Sections</div>
          <ul class="report-toc">
            {toc_lis}
          </ul>
        </div>
        {f'<div class="docket-row"><div class="docket-label">Sibling Report</div><div class="docket-val"><a href="../{sib_kind}/">Open {sib_label} &rarr;</a></div></div>' if sibling_exists else ''}
      </aside>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
            rep_dir = slug_dir / rep_kind
            rep_dir.mkdir(parents=True, exist_ok=True)
            (rep_dir / "index.html").write_text(rep_html, encoding="utf-8", newline="\n")
            page_count += 1

    # Write /companies/index.html directory
    dir_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Companies &amp; Committee Stakeholders - The WG21 Monitor</title>
  <link rel="stylesheet" href="../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_dir}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="archive-eyebrow">ECOSYSTEM DIRECTORY &middot; EMPLOYERS &amp; STAKEHOLDERS</div>
          <h1 class="archive-title">Companies &amp; Committee Stakeholders</h1>
          <p class="archive-sub">Verified employers and standards bodies mapped from WG21 contributor profiles. Each organization carries a Golden Rectangle (<code>1.618:1</code>) logo, dedicated dossier, and full <strong>The Briefer</strong> and <strong>The Staker</strong> reports published as news at 08:00 AM PT.</p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-gold" href="wg21/staker/">WG21 Staker &rarr;</a>
        </div>
      </div>
    </section>

    <div class="company-dir-wrap">
      <table class="company-dir-table">
        <thead>
          <tr>
            <th>Organization</th>
            <th>Sector</th>
            <th>Contributors</th>
            <th>Committee Footprint</th>
            <th>Briefer</th>
            <th>Staker</th>
          </tr>
        </thead>
        <tbody>
{chr(10).join(dir_rows_html)}
        </tbody>
      </table>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
    (co_root / "index.html").write_text(dir_html, encoding="utf-8", newline="\n")
    page_count += 1
    return page_count


def _render_talk_review_html(
    tk: dict[str, Any],
    rv: dict[str, Any],
    *,
    rel_prefix: str,
    shell_html: str,
    fmt: RichTextFormatter,
) -> str:
    """Render either /talks/<talk_slug>/index.html or /talks/<talk_slug>/<desk_route>/index.html."""
    t_slug = tk["talkSlug"]
    revs_by_route = tk["reviewsByRoute"]
    ordered_desks: list[tuple[str, str, str]] = list(EDITORIAL_TALK_DESKS)
    for extra_rk, extra_rv in revs_by_route.items():
        if all(extra_rk != rk for rk, _, _ in ordered_desks):
            ordered_desks.append((extra_rk, extra_rv["deskSlug"], extra_rv["deskName"]))

    desk_tabs: list[str] = []
    desk_docket_links: list[str] = []
    for rk, _, d_label in ordered_desks:
        if rk in revs_by_route:
            pub_rv = revs_by_route[rk]
            href = f"{rel_prefix}talks/{esc(t_slug)}/{esc(rk)}/"
            is_active = rk == rv["deskRoute"]
            tab_cls = "desk-tab active" if is_active else "desk-tab"
            desk_tabs.append(f'<a class="{tab_cls}" href="{href}">{esc(pub_rv["deskName"])}</a>')
            pill_cls = "pill pill-gold" if is_active else "pill pill-wg21"
            desk_docket_links.append(f'<a class="{pill_cls}" href="{href}">{esc(pub_rv["deskName"])}</a>')
        else:
            desk_tabs.append(f'<span class="desk-tab scheduled">{esc(d_label)} (Scheduled)</span>')

    live_count = len(revs_by_route)
    desk_bar_html = (
        '<div class="desk-bar" aria-label="Editorial desk switcher">'
        '<span class="desk-bar-label">Editorial Desk:</span>'
        f'{"".join(desk_tabs)}'
        "</div>"
    )

    speakers_html = format_author_links_html(rv["speakers"], rv["speakerSlugs"], rel_prefix)
    wg_pills_html = render_wg_pills_html(rv["groups"])
    rel_paper_links = [
        f'<a class="paper-id-link" href="{esc(fmt.paper_href(pid))}" target="_blank" rel="noopener">{esc(pid)}</a>'
        for pid in rv["relatedPapers"]
    ]
    rel_paper_pills_html = "".join(rel_paper_links)
    top_paper_btns = "".join(
        f'<a class="btn-nav" href="{esc(fmt.paper_href(pid))}" target="_blank" rel="noopener" style="color: var(--text); border-color: var(--border);">Paper {esc(pid)} &nearr;</a>'
        for pid in rv["relatedPapers"][:1]
    )
    watch_btn = (
        f'<a class="btn-gold" href="{esc(rv["canonicalUrl"])}" target="_blank" rel="noopener">Watch on YouTube &nearr;</a>'
        if rv["canonicalUrl"]
        else ""
    )

    hero_media_html = ""
    if rv["artwork"]:
        cap_html = fmt.format_inline(rv["artworkCaption"], rel_prefix=rel_prefix, link_people=True)
        yt_link_cap = (
            f' <a href="{esc(rv["canonicalUrl"])}" target="_blank" rel="noopener">Watch on YouTube &nearr;</a>'
            if rv["canonicalUrl"]
            else ""
        )
        if rv["videoId"]:
            media_inner = (
                f'<div class="video-poster-wrap" id="talkVideoWrap" data-video-id="{esc(rv["videoId"])}">'
                f'<img src="{rel_prefix}{esc(rv["artwork"])}" alt="{esc(rv["artworkAlt"])}">'
                f'<button class="video-play-btn" id="talkPlayBtn" type="button" aria-label="Play YouTube video inline">'
                f'<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
                f'<span>Play Video</span></button></div>'
            )
        else:
            media_inner = f'<img src="{rel_prefix}{esc(rv["artwork"])}" alt="{esc(rv["artworkAlt"])}">'
        hero_media_html = (
            f'<div class="hero-media" style="margin-bottom: 20px;">'
            f'{media_inner}'
            f'<div class="hero-caption">{cap_html}{yt_link_cap} <button class="feedback-trigger" type="button" data-feedback-target="{esc(t_slug)} ({esc(rv["deskName"])}) - Thumbnail &amp; Caption" title="Report issue on this thumbnail or caption">Feedback</button></div>'
            f"</div>"
        )

    takeaways_html = ""
    if rv["takeaways"]:
        lis = "".join(f"<li>{fmt.format_inline(t, rel_prefix=rel_prefix)}</li>" for t in rv["takeaways"])
        takeaways_html = f'<ul class="hero-bullets" style="margin-bottom: 20px;">{lis}</ul>'

    prose_html = fmt.render_prose(rv["bodyMarkdown"], rel_prefix=rel_prefix)
    talk_disclaimer = (
        f"Written by {rv['deskName']} via an automated, machine-assisted editorial pipeline and "
        "fact-checked against primary repositories, surveys, and transcripts. Opinions belong to "
        "the synthetic desk persona rather than any real person or organization, and "
        "machine-assisted analysis may contain errors."
    )
    colophon_parts = [
        '<hr class="editorial-hr">',
        f'<p class="editorial-colophon"><em>{esc(talk_disclaimer)}</em></p>',
    ]
    if rv["publishedAt"] and rv["model"]:
        colophon_parts.append(
            f'<p class="editorial-colophon"><em>{esc(rv["publishedAt"])} - {esc(rv["model"])}</em></p>'
        )
    prose_with_colophon = prose_html + "\n" + "\n".join(colophon_parts)

    tx_panel_html = ""
    if rv["transcriptLines"]:
        vid_id = rv["videoId"]
        tx_paras: list[str] = []
        for disp_ts, sec_val, line_txt in rv["transcriptLines"]:
            if vid_id:
                ts_link = (
                    f'<a class="transcript-ts" href="https://www.youtube.com/watch?v={esc(vid_id)}&amp;t={sec_val}s" '
                    f'target="_blank" rel="noopener">[{esc(disp_ts)}]</a>'
                )
            else:
                ts_link = f'<span class="transcript-ts">[{esc(disp_ts)}]</span>'
            tx_paras.append(f'<p class="transcript-line">{ts_link}{esc(line_txt)}</p>')
        tx_panel_html = f"""        <div class="transcript-panel">
          <div class="transcript-head">
            <div>
              <div style="font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--gold); font-weight: 600;">Timestamped Source Transcript</div>
              <div style="font-size: 12.5px; color: var(--text-muted); margin-top: 2px;">{len(rv["transcriptLines"])} segments &middot; Click any timestamp to jump to that moment on YouTube</div>
            </div>
            <button class="btn-nav" id="txToggleBtn" type="button" style="color: var(--text); border-color: var(--border);">Show Transcript</button>
          </div>
          <div class="transcript-body" id="txBody">
            {chr(10).join(tx_paras)}
          </div>
        </div>"""

    conf_link_html = (
        f'<a class="person-link" href="{rel_prefix}conferences/{esc(rv["conferenceSlug"])}/">{esc(rv["conference"])}</a>'
        if rv["conference"]
        else "C++ Presentation"
    )
    rel_docket_row = ""
    if rel_paper_links:
        rel_docket_row = f"""        <div class="docket-row">
          <div class="docket-label">Related Paper(s)</div>
          <div class="docket-val" style="display: flex; gap: 6px; align-items: center; flex-wrap: wrap;">{rel_paper_pills_html} {wg_pills_html}</div>
        </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(rv["headline"])} ({esc(rv["deskName"])}) - The WG21 Monitor</title>
  <link rel="stylesheet" href="{rel_prefix}styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_html}

  <main class="container">
    <div class="editorial-topbar">
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-nav" href="{rel_prefix}conferences/" style="color: var(--text); border-color: var(--border);">&larr; Conferences &amp; Talks</a>
        <a class="btn-nav" href="{rel_prefix}conferences/{esc(rv["conferenceSlug"])}/" style="color: var(--text); border-color: var(--border);">{esc(rv["conference"])}</a>
      </div>
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        {top_paper_btns}
        {watch_btn}
      </div>
    </div>

    <div class="editorial-layout">
      <article class="editorial-article">
        {desk_bar_html}

        <div class="card-meta-row" style="margin-bottom: 6px;">
          <div class="card-meta-left">
            <span class="pill pill-ai">Talk Review</span>
            {wg_pills_html}
            {rel_paper_pills_html}
          </div>
          <span class="card-category">
            <a class="cat-link" href="{rel_prefix}monitor/?category={esc(rv["category"])}">{esc(rv["categoryLabel"])}</a>
          </span>
        </div>

        <h1 class="editorial-title">{esc(rv["headline"])}</h1>

        <div class="editorial-byline">
          <span>By <a class="person-link" href="{rel_prefix}people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a></span>
          <span>&middot;</span>
          <span>Published {esc(rv["publishedAt"])}</span>
          <span>&middot;</span>
          <span>Speaker: {speakers_html}</span>
          <span>&middot;</span>
          <span>Event: {conf_link_html}</span>
          <button class="feedback-trigger" type="button" data-feedback-target="{esc(t_slug)} ({esc(rv["deskName"])}) - Talk Review" title="Report issue on this talk review">Feedback</button>
        </div>

        {hero_media_html}
        {takeaways_html}

        <div class="editorial-prose">
{prose_with_colophon}
        </div>

{tx_panel_html}
      </article>

      <aside class="editorial-docket" aria-label="Talk docket">
        <div class="panel-head gold-rule">
          <h3 class="panel-title">Talk Docket</h3>
          {f'<a class="paper-id-link" href="{esc(rv["canonicalUrl"])}" target="_blank" rel="noopener">YouTube &nearr;</a>' if rv["canonicalUrl"] else ''}
        </div>
        <div class="docket-row">
          <div class="docket-label">Presentation Title</div>
          <div class="docket-val">{esc(rv["talkTitle"])}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Speaker(s)</div>
          <div class="docket-val">{speakers_html}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Conference &amp; Date</div>
          <div class="docket-val">{conf_link_html}<br><small style="color: var(--text-dim); font-family: var(--mono);">{esc(format_long_date(rv["presentedAt"]))}</small></div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Runtime</div>
          <div class="docket-val" style="font-family: var(--mono);">{esc(rv["duration"])}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Editorial Desk</div>
          <div class="docket-val">
            <a class="person-link" href="{rel_prefix}people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a>
            <br><small style="color: var(--text-dim); font-family: var(--mono);">{esc(rv["model"])} &middot; <a href="{rel_prefix}people/{esc(rv["deskSlug"])}/#how-this-desk-thinks">How this desk thinks &rarr;</a></small>
          </div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Desk Editions ({live_count})</div>
          <div class="docket-val" style="display: flex; gap: 6px; flex-wrap: wrap;">{"".join(desk_docket_links)}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Category</div>
          <div class="docket-val"><a class="cat-link" href="{rel_prefix}monitor/?category={esc(rv["category"])}">{esc(rv["categoryLabel"])}</a></div>
        </div>
{rel_docket_row}
        <div class="docket-row">
          <div class="docket-label">Primary Video</div>
          <div class="docket-val">
            {f'<a href="{esc(rv["canonicalUrl"])}" target="_blank" rel="noopener">Watch on YouTube &nearr;</a>' if rv["canonicalUrl"] else ''}
          </div>
        </div>
      </aside>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
  <script>
    (function() {{
      const btn = document.getElementById('txToggleBtn');
      const body = document.getElementById('txBody');
      if (!btn || !body) return;
      btn.addEventListener('click', () => {{
        const open = body.classList.toggle('open');
        btn.textContent = open ? 'Hide Transcript' : 'Show Transcript';
      }});
    }})();
    (function() {{
      const wrap = document.getElementById('talkVideoWrap');
      const playBtn = document.getElementById('talkPlayBtn');
      if (!wrap || !playBtn) return;
      playBtn.addEventListener('click', () => {{
        const vid = wrap.dataset.videoId;
        if (!vid) return;
        const ifr = document.createElement('iframe');
        ifr.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(vid) + '?autoplay=1';
        ifr.title = 'YouTube video player';
        ifr.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
        ifr.allowFullscreen = true;
        wrap.innerHTML = '';
        wrap.appendChild(ifr);
      }});
    }})();
  </script>
</body>
</html>
"""


def write_conference_and_talk_pages(
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    talks: list[dict[str, Any]],
    people_by_slug: dict[str, dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> tuple[int, int]:
    """Generate /conferences/, /conferences/<slug>/, /talks/<slug>/, and /talks/<slug>/<desk_route>/."""
    conf_root = site_root / "conferences"
    talks_root = site_root / "talks"
    for root_p in (conf_root, talks_root):
        if root_p.exists():
            shutil.rmtree(root_p)
        root_p.mkdir(parents=True, exist_ok=True)

    shell_dir = render_shell_header(
        rel_prefix="../",
        active_nav="conferences",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    shell_lvl2 = render_shell_header(
        rel_prefix="../../",
        active_nav="conferences",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    shell_lvl3 = render_shell_header(
        rel_prefix="../../../",
        active_nav="conferences",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    co_name_by_slug = {c["slug"]: c["name"] for c in COMPANIES_CATALOG}
    conf_page_count = 0
    talk_page_count = 0

    # 1. Generate /talks/<talk_slug>/ and /talks/<talk_slug>/<lens>/
    for tk in talks:
        t_slug = tk["talkSlug"]
        latest_rv = tk["latest"]
        base_dir = talks_root / t_slug
        base_dir.mkdir(parents=True, exist_ok=True)
        (base_dir / "index.html").write_text(
            _render_talk_review_html(tk, latest_rv, rel_prefix="../../", shell_html=shell_lvl2, fmt=fmt),
            encoding="utf-8",
            newline="\n",
        )
        talk_page_count += 1

        for rv in tk["reviews"]:
            desk_dir = base_dir / rv["deskRoute"]
            desk_dir.mkdir(parents=True, exist_ok=True)
            (desk_dir / "index.html").write_text(
                _render_talk_review_html(tk, rv, rel_prefix="../../../", shell_html=shell_lvl3, fmt=fmt),
                encoding="utf-8",
                newline="\n",
            )
            talk_page_count += 1

    def _render_talk_directory_card(tk: dict[str, Any], rel_prefix: str) -> str:
        rv = tk["latest"]
        wg_html = render_wg_pills_html(rv["groups"])
        sum_html = fmt.format_inline(rv["summary"], rel_prefix=rel_prefix, link_people=True)
        sp_html = format_author_links_html(rv["speakers"], rv["speakerSlugs"], rel_prefix)
        rel_p_html = "".join(
            f'<a class="paper-id-link" href="{esc(fmt.paper_href(pid))}" target="_blank" rel="noopener">{esc(pid)}</a>'
            for pid in rv["relatedPapers"]
        )
        thumb_html = (
            f'<a class="talk-card-thumb" href="{rel_prefix}talks/{esc(tk["talkSlug"])}/">'
            f'<img src="{rel_prefix}{esc(rv["artwork"])}" alt="{esc(rv["artworkAlt"])}"></a>'
            if rv["artwork"]
            else ""
        )
        other_revs_html = "".join(
            f'<div class="also-reviewed-strip">'
            f'Also reviewed by <a class="person-link" href="{rel_prefix}people/{esc(other["deskSlug"])}/">{esc(other["deskName"])}</a>: '
            f'<a class="also-headline" href="{rel_prefix}talks/{esc(tk["talkSlug"])}/{esc(other["deskRoute"])}/">{esc(other["headline"])} &rarr;</a>'
            f"</div>"
            for other in tk["reviews"][1:]
        )
        return f"""          <article class="archive-row">
            <div class="talk-card-row">
              {thumb_html}
              <div>
                <div class="card-meta-row">
                  <div class="card-meta-left">
                    <span class="pill pill-ai">Talk Review</span>
                    <a class="pill pill-gold" href="{rel_prefix}people/{esc(rv["deskSlug"])}/">{esc(rv["deskName"])}</a>
                    {wg_html}
                    {rel_p_html}
                  </div>
                  <span class="card-category">
                    <a class="cat-link" href="{rel_prefix}conferences/{esc(rv["conferenceSlug"])}/">{esc(rv["conference"])}</a>
                  </span>
                </div>
                <h3><a href="{rel_prefix}talks/{esc(tk["talkSlug"])}/{esc(rv["deskRoute"])}/">{esc(rv["headline"])}</a></h3>
                <p>{sum_html}</p>
                {other_revs_html}
                <div class="archive-row-foot">
                  <span>Speaker: {sp_html} &middot; Presented {esc(format_long_date(rv["presentedAt"]))} &middot; Runtime {esc(rv["duration"])}</span>
                  <span>Published: {esc(rv["publishedAt"])}</span>
                </div>
              </div>
            </div>
          </article>"""

    # 2. Generate /conferences/<conference_slug>/ pages and directory rows
    conf_dir_rows: list[str] = []
    for cf in CONFERENCES_CATALOG:
        c_slug = cf["slug"]
        c_name = cf["name"]
        st_lbl, st_cls = cf["status_badge"]
        cf_talks = [tk for tk in talks if tk["latest"]["conferenceSlug"] == c_slug]
        talk_cnt_lbl = f"{len(cf_talks)} reviewed" if cf_talks else "Queued"

        conf_dir_rows.append(
            f"""          <tr>
            <td><strong><a href="{esc(c_slug)}/">{esc(c_name)} &rarr;</a></strong></td>
            <td style="font-family: var(--mono); font-size: 12px;">{esc(cf["dates"])}</td>
            <td>{esc(cf["location"])}</td>
            <td>{esc(talk_cnt_lbl)}</td>
            <td><span class="pill {esc(st_cls)}">{esc(st_lbl)}</span></td>
          </tr>"""
        )

        org_links: list[str] = []
        org_p = cf.get("organizer_person") or ""
        if org_p and org_p in people_by_slug:
            org_links.append(
                f'<a class="person-link" href="../../people/{esc(org_p)}/">{esc(people_by_slug[org_p]["name"])}</a>'
            )
        for sp_co in cf.get("sponsor_companies") or ():
            if sp_co in co_name_by_slug:
                org_links.append(
                    f'<a class="person-link" href="../../companies/{esc(sp_co)}/">{esc(co_name_by_slug[sp_co])}</a>'
                )
        org_docket_html = " &middot; ".join(org_links) if org_links else "Community Organizers"

        expo_html = fmt.render_prose(cf["exposition"], rel_prefix="../../")
        cf_talks_html = ""
        if cf_talks:
            cards = "\n".join(_render_talk_directory_card(tk, "../../") for tk in cf_talks)
            cf_talks_html = f"""    <section class="person-section">
      <h2 class="person-section-head">Reviewed Presentations from {esc(c_name)} ({len(cf_talks)})</h2>
      <div class="archive-list">
{cards}
      </div>
    </section>"""

        cf_page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(c_name)} - Conferences Track - The WG21 Monitor</title>
  <link rel="stylesheet" href="../../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_lvl2}

  <main class="container">
    <div class="editorial-topbar">
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; All Conferences</a>
        <a class="btn-nav" href="../../" style="color: var(--text); border-color: var(--border);">Home</a>
      </div>
      <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <a class="btn-gold" href="{esc(cf["website"])}" target="_blank" rel="noopener">Official Event Website &nearr;</a>
      </div>
    </div>

    <div class="editorial-layout">
      <article class="editorial-article">
        <div class="card-meta-row" style="margin-bottom: 6px;">
          <div class="card-meta-left">
            <span class="pill pill-gold">Conference Dispatch</span>
            <span class="pill {esc(st_cls)}">{esc(st_lbl)}</span>
            <span class="pill pill-wg21">{esc(cf["dates"])}</span>
          </div>
          <button class="feedback-trigger" type="button" data-feedback-target="Conference Page - {esc(c_name)}" title="Report issue on this conference page">Feedback</button>
        </div>

        <h1 class="editorial-title">{esc(cf["headline"])}</h1>

        <div class="editorial-byline">
          <span>By <a class="person-link" href="../../people/r-conf-desk/">Synthetic Conf Desk</a></span>
          <span>&middot;</span>
          <span><strong>{esc(c_name)}</strong></span>
          <span>&middot;</span>
          <span>{esc(cf["location"])}</span>
          <span>&middot;</span>
          <span>Connected: {org_docket_html}</span>
        </div>

        <div class="editorial-prose">
{expo_html}
        </div>
      </article>

      <aside class="editorial-docket" aria-label="Conference docket">
        <div class="panel-head gold-rule">
          <h3 class="panel-title">Conference Docket</h3>
          <a class="paper-id-link" href="{esc(cf["website"])}" target="_blank" rel="noopener">Site &nearr;</a>
        </div>
        <div class="docket-row">
          <div class="docket-label">Event</div>
          <div class="docket-val"><strong>{esc(c_name)}</strong></div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Dates</div>
          <div class="docket-val" style="font-family: var(--mono);">{esc(cf["dates"])}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Venue &amp; Format</div>
          <div class="docket-val">{esc(cf["location"])}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Status</div>
          <div class="docket-val"><span class="pill {esc(st_cls)}">{esc(st_lbl)}</span></div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Organizers &amp; Sponsors</div>
          <div class="docket-val">{org_docket_html}</div>
        </div>
        <div class="docket-row">
          <div class="docket-label">Reviewed Talks</div>
          <div class="docket-val">{esc(talk_cnt_lbl)}</div>
        </div>
      </aside>
    </div>

{cf_talks_html}
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
        c_dir = conf_root / c_slug
        c_dir.mkdir(parents=True, exist_ok=True)
        (c_dir / "index.html").write_text(cf_page_html, encoding="utf-8", newline="\n")
        conf_page_count += 1

    # 3. Generate /conferences/index.html directory page
    all_talk_cards = "\n".join(_render_talk_directory_card(tk, "../") for tk in talks)
    talks_hub_html = (
        f"""    <section class="person-section">
      <h2 class="person-section-head">Reviewed Presentations &amp; Multi-Desk Editorials ({len(talks)})</h2>
      <div class="archive-list">
{all_talk_cards}
      </div>
    </section>"""
        if talks
        else ""
    )

    hub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Conferences &amp; Talks - The WG21 Monitor</title>
  <link rel="stylesheet" href="../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell_dir}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="archive-eyebrow">CONFERENCES TRACK &middot; EVENTS &amp; MULTI-DESK PRESENTATION REVIEWS</div>
          <h1 class="archive-title">Conferences &amp; Talks</h1>
          <p class="archive-sub">Coverage of major C++ conferences by the <a class="person-link" href="../people/r-conf-desk/">Synthetic Conf Desk</a> alongside fact-checked presentation reviews. Each talk is ingested once and reviewed lazily over time across cohort desks (<a class="person-link" href="../people/r-nb-desk/">Synthetic NB Desk</a>, <a class="person-link" href="../people/r-dev-desk/">Synthetic Dev Desk</a>, and <a class="person-link" href="../people/r-student-desk/">Synthetic Student Desk</a>).</p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; Home</a>
          <a class="btn-nav" href="../monitor/" style="color: var(--text); border-color: var(--border);">Paper Editorials</a>
        </div>
      </div>
    </section>

{talks_hub_html}

    <section class="person-section">
      <h2 class="person-section-head">Tracked C++ Conferences ({len(CONFERENCES_CATALOG)})</h2>
      <div class="company-dir-wrap">
        <table class="company-dir-table">
          <thead>
            <tr>
              <th>Conference</th>
              <th>Dates</th>
              <th>Venue / Format</th>
              <th>Talk Reviews</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
{chr(10).join(conf_dir_rows)}
          </tbody>
        </table>
      </div>
    </section>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
    (conf_root / "index.html").write_text(hub_html, encoding="utf-8", newline="\n")
    conf_page_count += 1
    return conf_page_count, talk_page_count


def write_admin_review_page(
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    editorials: list[dict[str, Any]],
    talks: list[dict[str, Any]],
    people_by_slug: dict[str, dict[str, Any]],
    fmt: RichTextFormatter,
    site_root: Path,
) -> None:
    rel_prefix = "../../"
    shell = render_shell_header(
        rel_prefix=rel_prefix,
        active_nav="admin",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    sample_ed = editorials[0]
    sample_ed_prose = fmt.render_prose(sample_ed["bodyMarkdown"], rel_prefix=rel_prefix)
    sample_ed_takeaways = "".join(
        f"<li>{fmt.format_inline(t, rel_prefix=rel_prefix)}</li>" for t in sample_ed["takeaways"]
    )
    sample_ed_authors = format_author_links_html(sample_ed["authors"], sample_ed["authorSlugs"], rel_prefix)
    sample_ed_wg = render_wg_pills_html(sample_ed["groups"])
    art_src = f"{rel_prefix}{esc(sample_ed['artwork'])}" if sample_ed.get("artwork") else ""
    art_cap = fmt.format_inline(sample_ed.get("artworkCaption") or "", rel_prefix=rel_prefix, link_people=True)

    sample_person_slug = "michael-park" if "michael-park" in people_by_slug else next(iter(people_by_slug.keys()))
    sample_person = people_by_slug[sample_person_slug]
    person_name = str(sample_person.get("name") or sample_person_slug)
    person_bio = str(sample_person.get("bio") or "")
    person_role = str(sample_person.get("role") or "Paper Author")
    person_origin = str(sample_person.get("origin") or "WG21 Contributor")
    person_portrait = f"{rel_prefix}assets/portraits/{esc(sample_person_slug)}-graphite-portrait.jpg"

    ref_photo_svg_1 = (
        '<svg viewBox="0 0 120 120" aria-hidden="true">'
        '<path d="M0 0h120v120H0z" fill="#233146"/>'
        '<circle cx="60" cy="44" r="21" fill="#d8c3a5"/>'
        '<path d="M22 120c4-28 20-40 38-40s34 12 38 40z" fill="#131c29"/>'
        '<path d="M43 38c3-14 31-14 34 0-5-7-29-7-34 0z" fill="#1b1f27"/>'
        '</svg>'
    )
    ref_photo_svg_2 = (
        '<svg viewBox="0 0 120 120" aria-hidden="true">'
        '<path d="M0 0h120v120H0z" fill="#2e3b4e"/>'
        '<circle cx="60" cy="46" r="20" fill="#dfc8aa"/>'
        '<path d="M24 120c5-26 19-38 36-38s31 12 36 38z" fill="#2a3444"/>'
        '<path d="M45 45h12M63 45h12" stroke="#18202c" stroke-width="2.5"/>'
        '</svg>'
    )
    shadowed_fallback_svg = (
        '<svg viewBox="0 0 138 138" aria-hidden="true">'
        '<path d="M0 0h138v138H0z" fill="#efeae0"/>'
        '<path d="M18 14h42v68H18zM78 14h42v68H78z" fill="#fbf9f4" stroke="#8f6b22" stroke-width="1"/>'
        '<circle cx="69" cy="52" r="23" fill="#1e242e"/>'
        '<path d="M28 138c6-34 22-48 41-48s35 14 41 48z" fill="#171d26"/>'
        '</svg>'
    )

    sample_items = [
        {
            "id": "editorial-p2688r7",
            "type": "Editorial",
            "typeBadgeCls": "pill-gold",
            "title": f"{sample_ed['paperId']}: {sample_ed['headline']}",
            "subtitle": sample_ed["summary"],
            "meta": [f"Mailing {sample_ed['mailing']}", sample_ed["categoryLabel"], f"Model {sample_ed['model']}"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": sample_ed["paperId"],
            "status": "pending",
            "countdown": "Awaiting 1st human sign-off",
            "signoffs": [],
            "comments": [],
            "previewHtml": f"""
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 6px;">
                  <div class="card-meta-left">
                    <span class="pill pill-ai">Synthetic Editorial</span>
                    {sample_ed_wg}
                    <span class="pill {esc(sample_ed['dispositionClass'])}">{esc(sample_ed['dispositionLabel'])}</span>
                    <a class="paper-id-link" href="{esc(sample_ed['wg21Url'])}" target="_blank" rel="noopener">{esc(sample_ed['paperId'])}</a>
                  </div>
                  <span class="card-category">{esc(sample_ed['categoryLabel'])}</span>
                </div>
                <h2 class="editorial-title">{esc(sample_ed['headline'])}</h2>
                <div class="editorial-byline">
                  <span>By <a class="person-link" href="{rel_prefix}people/r-nb-desk/">Synthetic NB Desk</a></span>
                  <span>&middot;</span>
                  <span>Published {esc(sample_ed['publishedAt'])}</span>
                  <span>&middot;</span>
                  <span>Paper authors: {sample_ed_authors}</span>
                </div>
                <ul class="hero-bullets" style="margin-bottom: 20px;">{sample_ed_takeaways}</ul>
                <div class="editorial-prose">
                  {sample_ed_prose}
                  <hr class="editorial-hr">
                  <p class="editorial-colophon"><em>{esc(EDITORIAL_DISCLAIMER_TEXT)}</em></p>
                  <p class="editorial-colophon"><em>{esc(sample_ed['publishedAt'])} - {esc(sample_ed['model'])}</em></p>
                </div>
              </article>""",
        },
        {
            "id": "artwork-p2688r7",
            "type": "Artwork",
            "typeBadgeCls": "pill-blue",
            "title": f"{sample_ed['paperId']} 16:9 Graphite Illustration",
            "subtitle": sample_ed.get("artworkCaption") or "16:9 graphite editorial illustration",
            "meta": ["16:9 Monochrome Graphite", f"Alt: {sample_ed.get('artworkAlt', '')[:64]}..."],
            "thumb": art_src,
            "thumbKind": "wide-img",
            "thumbText": "",
            "status": "pending",
            "countdown": "Awaiting artwork review",
            "signoffs": [],
            "comments": [],
            "previewHtml": f"""
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 12px;">
                  <div class="card-meta-left">
                    <span class="pill pill-blue">Editorial Artwork</span>
                    <span class="pill pill-wg21">{esc(sample_ed['paperId'])}</span>
                    <span class="pill pill-wg21">16:9 JPEG</span>
                  </div>
                </div>
                <div class="hero-media">
                  <img src="{art_src}" alt="{esc(sample_ed['artworkAlt'])}">
                  <div class="hero-caption">{art_cap}</div>
                </div>
                <p style="font-size: 13.5px; color: var(--text-muted); margin-top: 12px;"><strong>Alt text:</strong> {esc(sample_ed['artworkAlt'])}</p>
              </article>""",
        },
        {
            "id": f"person-{sample_person_slug}",
            "type": "Person",
            "typeBadgeCls": "pill-green",
            "title": f"{person_name} - Bio & Graphite Portrait",
            "subtitle": person_bio,
            "meta": [person_role, person_origin, "2 source reference photos retained"],
            "thumb": person_portrait,
            "thumbKind": "img",
            "thumbText": "",
            "status": "pending",
            "countdown": "Verify likeness against 2 source photos",
            "isPortraitItem": True,
            "fallbackApplied": False,
            "fallbackSvg": shadowed_fallback_svg,
            "signoffs": [],
            "comments": [],
            "previewHtml": f"""
              <section class="archive-head" style="margin-top: 0;">
                <div class="person-hero-layout">
                  <div class="portrait-frame">
                    <div class="portrait-inset" id="previewPortraitBox">
                      <img src="{person_portrait}" alt="{esc(person_name)}">
                    </div>
                  </div>
                  <div style="flex: 1; min-width: 240px;">
                    <div class="eyebrow">PUBLIC PROFILE PREVIEW &middot; /people/{esc(sample_person_slug)}/</div>
                    <h2 class="archive-title" style="margin-top: 4px;">{esc(person_name)}</h2>
                    <p class="archive-sub">{esc(person_bio)}</p>
                    <div class="person-stats">
                      <span class="pill pill-wg21">{esc(person_role)}</span>
                      <span class="pill pill-gold">{esc(person_origin)}</span>
                    </div>
                  </div>
                </div>
              </section>
              <section class="panel" style="margin-top: 16px;">
                <div class="panel-head gold-rule">
                  <h3 class="panel-title">Private Likeness Verification (Max 2 Source Photos)</h3>
                  <span style="font-family: var(--mono); font-size: 11px; color: var(--text-dim);">Internal admin only &middot; never published</span>
                </div>
                <div class="source-refs-grid">
                  <div class="source-ref-card">
                    <img src="{person_portrait}" alt="Generated graphite portrait">
                    <div class="source-ref-label">Generated 1:1 Graphite</div>
                  </div>
                  <div class="source-ref-card">
                    {ref_photo_svg_1}
                    <div class="source-ref-label">Source Photo 1 (Speaker Bio)</div>
                  </div>
                  <div class="source-ref-card">
                    {ref_photo_svg_2}
                    <div class="source-ref-label">Source Photo 2 (GitHub Avatar)</div>
                  </div>
                </div>
              </section>""",
        },
        {
            "id": "company-bloomberg-lp",
            "type": "Company",
            "typeBadgeCls": "pill-gold",
            "title": "Bloomberg L.P. - Company Dossier",
            "subtitle": "Private financial infrastructure and Terminal provider (~20,000 employees); 6 mapped WG21 contributors, LWG Vice-Chair, and multi-year Contracts authorship.",
            "meta": ["Route: /companies/bloomberg-lp/", "6 Contributors", "Briefer + Staker linked"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "BLP",
            "status": "approved",
            "countdown": "24h Approval Countdown (19h 14m remaining)",
            "signoffs": ["Alice Chen (approved 01:10 PT)"],
            "comments": [],
            "previewHtml": """
              <section class="archive-head" style="margin-top: 0;">
                <div class="person-hero-layout">
                  <div class="logo-frame">
                    <div class="logo-inset">
                      <div class="logo-box">
                        <img src="../../assets/logos/bloomberg-lp.svg" alt="Bloomberg L.P.">
                      </div>
                    </div>
                  </div>
                  <div style="flex: 1; min-width: 240px;">
                    <div class="eyebrow">COMPANY DOSSIER &middot; /companies/bloomberg-lp/</div>
                    <h2 class="archive-title" style="margin-top: 4px;">Bloomberg L.P.</h2>
                    <p class="archive-sub">Private financial data, analytics, and trading terminal provider (~20,000 employees, ~325,000 Terminal seats). Major sponsor of ISO C++ standardization and multi-year driver of Contracts and polymorphic allocators.</p>
                    <div class="person-stats">
                      <span class="pill pill-gold">Financial Infrastructure</span>
                      <span class="pill pill-wg21">6 Mapped Contributors</span>
                      <span class="pill pill-wg21">LWG Vice-Chair &middot; Platinum Sponsor</span>
                    </div>
                  </div>
                </div>
              </section>""",
        },
        {
            "id": "briefer-bloomberg-lp",
            "type": "Briefer",
            "typeBadgeCls": "pill-green",
            "title": "Briefer: Bloomberg L.P. - A Fortress in Succession",
            "subtitle": "Structural GFT and industrial-organization brief evaluating CEO succession from Michael Bloomberg to Vlad Kliatchko, EU consolidated tape exposure, and BVAL detection gaps.",
            "meta": ["Prognosis: Functional", "16 Findings", "9 Compounds"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "BRF",
            "status": "pending",
            "countdown": "Awaiting 1st human sign-off",
            "signoffs": [],
            "comments": [],
            "previewHtml": """
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 6px;">
                  <div class="card-meta-left">
                    <span class="pill pill-gold">The Briefer</span>
                    <span class="pill pill-green">Prognosis: Functional</span>
                    <span class="pill pill-wg21">/companies/bloomberg-lp/briefer/</span>
                  </div>
                </div>
                <h2 class="editorial-title">Briefer: Bloomberg L.P.</h2>
                <p style="font-family: var(--serif); font-size: 17px; font-weight: 600; margin: 0 0 12px;">The most structurally defended company in financial infrastructure is testing whether its defenses substitute for adaptive leadership.</p>
                <ul class="hero-bullets">
                  <li><strong>Structural Core:</strong> Six-dimensional workflow switching costs and IB messaging network effects across 325,000+ terminals create a generation-zero fortress.</li>
                  <li><strong>Dominant Dynamic (Adaptive Vacuum):</strong> Michael Bloomberg's retirement installs technologist-insider Vlad Kliatchko without transferable founder relationship capital.</li>
                  <li><strong>Trajectory:</strong> Lock-in masks succession outcomes for up to a decade while the EU consolidated tape and Symphony erode the periphery.</li>
                </ul>
                <div class="editorial-prose">
                  <p>Bloomberg L.P. is a functional institution whose structural position constitutes one of the most powerful defensive moats in financial services. The moat is the story, but not the diagnosis. The diagnosis is what the moat hides.</p>
                </div>
              </article>""",
        },
        {
            "id": "staker-bloomberg-lp",
            "type": "Staker",
            "typeBadgeCls": "pill-red",
            "title": "Staker: Bloomberg L.P. - Stakeholder Power & Standards Leverage",
            "subtitle": "16-step stakeholder map covering 88% founder ownership, captive fixed-income counterparties, sovereign issuance criticality, and WG21 feature authorship concentration.",
            "meta": ["Blau-Scott: Owner / Business", "6 Key Judgments", "5 Dossiers"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "STK",
            "status": "rejected",
            "countdown": "24h Rejection Window (15h 40m left for comments)",
            "signoffs": ["Bob Miller (rejected 02:35 PT)"],
            "comments": ["Bob Miller: Double-check the LWG vice-chair timeline in Dossier 4 against the 2026-03 Croydon minutes before regenerating."],
            "previewHtml": """
              <article class="editorial-article" style="border-top-color: var(--border-rust);">
                <div class="card-meta-row" style="margin-bottom: 6px;">
                  <div class="card-meta-left">
                    <span class="pill pill-red">The Staker</span>
                    <span class="pill pill-gold">Blau-Scott: Owner / Business</span>
                    <span class="pill pill-wg21">/companies/bloomberg-lp/staker/</span>
                  </div>
                </div>
                <h2 class="editorial-title">Staker: Bloomberg L.P.</h2>
                <p style="font-family: var(--serif); font-size: 17px; font-weight: 600; margin: 0 0 12px;">An 88% founder-owned financial-infrastructure monopoly whose locked-in counterparties and C++ standards authorship convert dependence into durable control.</p>
                <ul class="hero-bullets">
                  <li><strong>Key Judgment 1 (Ownership Concentration):</strong> Roughly 88% personal founder equity insulates leadership from public shareholder discipline while handing operations to a technologist CEO without founder-level peer leverage (high).</li>
                  <li><strong>Key Judgment 2 (Captive Counterparties):</strong> Fixed-income desks and sovereign debt offices cannot exit IB messaging or auction workflows despite $25,000/seat pricing (medium-high).</li>
                  <li><strong>Key Judgment 3 (Standards Authorship Leverage):</strong> Multi-year resourcing of Contracts, polymorphic allocators, and a Clang reflection fork aligns standard surfaces with internal BDE codebases (medium).</li>
                </ul>
              </article>""",
        },
        {
            "id": "affiliation-joshua-berne-bloomberg",
            "type": "Affiliation",
            "typeBadgeCls": "pill-blue",
            "title": "Person-Company Link: Joshua Berne -> Bloomberg L.P.",
            "subtitle": "Person profile (/people/joshua-berne/) is already approved for independent publication; verify employer link to Bloomberg L.P. separately or hold affiliation without blocking the person page.",
            "meta": ["Person: Approved / Live", "Proposed Company: Bloomberg L.P.", "Source: P2900R14 & Croydon Roster"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "AFF",
            "status": "pending",
            "countdown": "Verify affiliation independently of Person profile",
            "isAffiliationItem": True,
            "signoffs": [],
            "comments": [],
            "previewHtml": f"""
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 10px;">
                  <div class="card-meta-left">
                    <span class="pill pill-blue">Affiliation Verification</span>
                    <span class="pill pill-green">Person Status: Published</span>
                    <span class="pill pill-gold">Proposed Employer: Bloomberg L.P.</span>
                  </div>
                </div>
                <h2 class="editorial-title">Verify Affiliation: Joshua Berne &rarr; Bloomberg L.P.</h2>
                <p style="font-size: 14.5px; color: var(--text-muted);">Contributor profiles publish immediately on approval even before an employer match is confirmed. Approving this item attaches the clickable <strong>Bloomberg L.P.</strong> badge to <a class="person-link" href="{rel_prefix}people/joshua-berne/">Joshua Berne</a>; rejecting or holding keeps the person live without an employer badge.</p>
                <ul class="hero-bullets">
                  <li><strong>Person Profile:</strong> <code>/people/joshua-berne/</code> (bio + portrait already cleared review).</li>
                  <li><strong>Proposed Organization:</strong> <code>/companies/bloomberg-lp/</code> (Bloomberg L.P.).</li>
                  <li><strong>Corroborating Sources:</strong> P2900R14 Contracts author header; Bloomberg engineering CppCon speaker bio.</li>
                </ul>
              </article>""",
        },
        {
            "id": "feedback-sample-p3097r4",
            "type": "Feedback",
            "typeBadgeCls": "pill-red",
            "title": "User Report: P3097R4 - Editorial Analysis & Takeaways",
            "subtitle": "Submitted by @timur_doumler on /monitor/P3097R4/ - edit before queueing for next inference run.",
            "meta": ["From: @timur_doumler (signed-in)", "Page: /monitor/P3097R4/", "Element: Editorial Analysis"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "FBK",
            "status": "pending",
            "countdown": "Awaiting admin triage & edit",
            "isFeedbackItem": True,
            "feedbackUser": "@timur_doumler",
            "feedbackPage": f"{rel_prefix}monitor/P3097R4/",
            "feedbackElement": "P3097R4 - Editorial Analysis & Takeaways",
            "feedbackRaw": "Note that P4493R0 addresses noexcept on virtual overrides specifically in the callee-side model; please clarify that distinction and avoid naming internal draft filenames. Also please ignore my earlier off-topic rant about meeting catering.",
            "feedbackEdited": "Clarify that P4493R0 addresses noexcept on virtual overrides specifically in the callee-side evaluation model.",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
        {
            "id": "logo-bloomberg-lp",
            "type": "Logo",
            "typeBadgeCls": "pill-gold",
            "title": "Company Logo: Bloomberg L.P. (Acquired Post-Dossier)",
            "subtitle": "Verify official company logo legibility on both Light and Dark themes before replacing the BLP monogram fallback at 08:00 AM PT.",
            "meta": ["Company: /companies/bloomberg-lp/", "Format: SVG", "Source: bloomberg.com/company"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "LGO",
            "status": "pending",
            "countdown": "Verify logo independently of Company dossier",
            "signoffs": [],
            "comments": [],
            "previewHtml": """
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 10px;">
                  <div class="card-meta-left">
                    <span class="pill pill-gold">Company Logo Verification</span>
                    <span class="pill pill-wg21">/assets/logos/bloomberg-lp.svg</span>
                  </div>
                </div>
                <h2 class="editorial-title">Verify Logo: Bloomberg L.P. (Golden Rectangle 1.618:1)</h2>
                <p style="font-size: 14px; color: var(--text-muted);">Company logos use a <strong>Golden Rectangle (<code>1.618:1</code>)</strong> container with <code>object-fit: contain</code> so horizontal wordmarks never clip or shrink into square avatars. Approving attaches this logo across <code>/companies/bloomberg-lp/</code> and the front-page Company Spotlight at 08:00 AM PT.</p>
                <div class="logo-verify-grid">
                  <div class="logo-verify-mat mat-light">
                    <div class="logo-verify-box" style="background: #f7f4ed; padding: 16px 22px; border-style: solid;">
                      <img src="../../assets/logos/bloomberg-lp.svg" alt="Bloomberg L.P. logo on light contrast plate" style="width: 100%; height: 100%; object-fit: contain; display: block;">
                    </div>
                    <small style="font-family: var(--mono); font-size: 10px; opacity: 0.7;">Light Contrast Plate (#f7f4ed) &middot; 1.618:1</small>
                  </div>
                  <div class="logo-verify-mat mat-dark">
                    <div class="logo-verify-box" style="background: #dce2ec; padding: 16px 22px; border-style: solid;">
                      <img src="../../assets/logos/bloomberg-lp.svg" alt="Bloomberg L.P. logo on dark-mode alabaster plate" style="width: 100%; height: 100%; object-fit: contain; display: block;">
                    </div>
                    <small style="font-family: var(--mono); font-size: 10px; opacity: 0.7;">Dark-Mode Contrast Plate (#dce2ec) &middot; 1.618:1</small>
                  </div>
                </div>
                <p style="font-family: var(--mono); font-size: 11.5px; color: var(--text-dim);">Source URL: https://www.bloomberg.com/company/ &middot; Fallback if rejected: keep golden-rectangle BLP monogram + open missing_logo Todo.</p>
              </article>""",
        },
        {
            "id": "feedback-employer-change",
            "type": "Feedback",
            "typeBadgeCls": "pill-red",
            "title": "Employer Change Report: Herb Sutter -> Citadel Securities",
            "subtitle": "Submitted by @barry_revzin on /people/herb-sutter/ - approving submits a delayed async inference job to re-evaluate employment.",
            "meta": ["From: @barry_revzin", "Page: /people/herb-sutter/", "Action: Re-eval Employer (or Remove + Todo)"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "EMP",
            "status": "pending",
            "countdown": "Awaiting admin edit -> async inference re-eval",
            "isFeedbackItem": True,
            "feedbackUser": "@barry_revzin",
            "feedbackPage": f"{rel_prefix}people/herb-sutter/",
            "feedbackElement": "Herb Sutter - Bio & Affiliation",
            "feedbackRaw": "Herb left Microsoft in late 2024 and joined Citadel Securities as a Technical Fellow. Please update his employer badge.",
            "feedbackEdited": "Re-evaluate current employer for Herb Sutter: verify departure from Microsoft (late 2024) and confirm current Technical Fellow role at Citadel Securities. If new employer is inconclusive, remove old Microsoft association and open a Missing Employer Todo.",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
        {
            "id": "todo-missing-employer",
            "type": "Todo",
            "typeBadgeCls": "rv-pill-todo",
            "title": "Missing Employer: Contributor Left Prior Company (New Employer Unconfirmed)",
            "subtitle": "Async inference confirmed departure from previous employer and removed the stale badge; new company could not be verified from public records.",
            "meta": ["Todo Type: missing_employer", "Stale Link: Removed", "Subject: /people/jolly-chen/"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "TDO",
            "status": "todo",
            "countdown": "Open Todo - missing employer signal",
            "isTodoItem": True,
            "todoType": "missing_employer",
            "todoSubject": "/people/jolly-chen/",
            "todoReason": "Re-evaluation confirmed contributor no longer lists prior organization, so the stale company link was removed. Two independent public sources could not confirm the new employer.",
            "todoHint": "",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
        {
            "id": "todo-ambiguous-name",
            "type": "Todo",
            "typeBadgeCls": "rv-pill-todo",
            "title": "Ambiguous Identity: Too Many People Share Name for Employer / Portrait Signal",
            "subtitle": "Multiple C++ and non-C++ engineers share this name; inference paused rather than guessing an employer or likeness.",
            "meta": ["Todo Type: ambiguous_identity", "Portrait: Shadowed Fallback", "Employer: Unlinked"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "AMB",
            "status": "todo",
            "countdown": "Open Todo - disambiguation needed",
            "isTodoItem": True,
            "todoType": "ambiguous_identity",
            "todoSubject": "/people/michael-jonker/",
            "todoReason": "Name collision across LinkedIn, GitHub, and academic profiles prevented a high-confidence employer or source-photo match. Supply a verified WG21 paper affiliation URL or personal site to re-run inference.",
            "todoHint": "",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
        {
            "id": "todo-missing-logo",
            "type": "Todo",
            "typeBadgeCls": "rv-pill-todo",
            "title": "Missing Logo: Citadel Securities (Using Golden-Rectangle Monogram Fallback)",
            "subtitle": "Company dossier cleared review without a verified horizontal vector logo; supply an official brand-kit SVG/PNG URL to queue Logo review.",
            "meta": ["Todo Type: missing_logo", "Fallback: 1.618:1 Monogram", "Subject: /companies/citadel-securities/"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "LGO",
            "status": "todo",
            "countdown": "Open Todo - official logo URL needed",
            "isTodoItem": True,
            "todoType": "missing_logo",
            "todoSubject": "/companies/citadel-securities/",
            "todoReason": "Automated logo lookup returned only raster thumbnails below minimum resolution. Paste a verified SVG or high-res transparent PNG brand-kit URL to run Logo verification.",
            "todoHint": "",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
        {
            "id": "todo-missing-report",
            "type": "Todo",
            "typeBadgeCls": "rv-pill-todo",
            "title": "Missing Report: think-cell Staker Assessment (Insufficient Public Governance Filings)",
            "subtitle": "Company dossier and Briefer passed, but Staker flagged thin primary governance records on DIN delegation funding terms.",
            "meta": ["Todo Type: missing_company_report", "Missing: Staker", "Subject: /companies/think-cell/"],
            "thumb": "",
            "thumbKind": "crest",
            "thumbText": "RPT",
            "status": "todo",
            "countdown": "Open Todo - primary source needed for Staker",
            "isTodoItem": True,
            "todoType": "missing_company_report",
            "todoSubject": "/companies/think-cell/",
            "todoReason": "Staker Step 6 halted due to thin secondary sourcing on private ownership and DIN delegation sponsorship terms. Supply primary filings or German Handelsregister links to re-trigger.",
            "todoHint": "",
            "signoffs": [],
            "comments": [],
            "previewHtml": "",
        },
    ]

    if talks:
        sample_tk_rv = talks[0]["latest"]
        tk_thumb_src = f"{rel_prefix}{esc(sample_tk_rv['artwork'])}" if sample_tk_rv.get("artwork") else ""
        tk_takeaways = "".join(
            f"<li>{fmt.format_inline(t, rel_prefix=rel_prefix)}</li>" for t in sample_tk_rv["takeaways"]
        )
        tk_prose = fmt.render_prose(sample_tk_rv["bodyMarkdown"], rel_prefix=rel_prefix)
        sample_items.insert(
            1,
            {
                "id": f"talk-review-{sample_tk_rv['talkSlug']}-{sample_tk_rv['deskRoute']}",
                "type": "Talk Review",
                "typeBadgeCls": "pill-ai",
                "title": f"{sample_tk_rv['conference']}: {sample_tk_rv['headline']}",
                "subtitle": sample_tk_rv["summary"],
                "meta": [
                    f"Desk: {sample_tk_rv['deskName']}",
                    f"Speaker: {', '.join(sample_tk_rv['speakers'])}",
                    f"Runtime {sample_tk_rv['duration']}",
                ],
                "thumb": tk_thumb_src,
                "thumbKind": "wide-img",
                "thumbText": "",
                "status": "approved",
                "countdown": "Approved · 18h 12m remaining in 24h window",
                "signoffs": ["@vinnie (approved 5h 48m ago)"],
                "comments": [],
                "previewHtml": f"""
              <article class="editorial-article">
                <div class="card-meta-row" style="margin-bottom: 8px;">
                  <div class="card-meta-left">
                    <span class="pill pill-ai">Talk Review</span>
                    <a class="pill pill-gold" href="{rel_prefix}people/{esc(sample_tk_rv['deskSlug'])}/">{esc(sample_tk_rv['deskName'])}</a>
                    <a class="cat-link" href="{rel_prefix}conferences/{esc(sample_tk_rv['conferenceSlug'])}/">{esc(sample_tk_rv['conference'])}</a>
                  </div>
                </div>
                <h2 class="editorial-title">{esc(sample_tk_rv['headline'])}</h2>
                <div class="hero-media" style="margin-bottom: 18px;">
                  <img src="{tk_thumb_src}" alt="{esc(sample_tk_rv['artworkAlt'])}">
                  <div class="hero-caption">{fmt.format_inline(sample_tk_rv['artworkCaption'], rel_prefix=rel_prefix, link_people=True)}</div>
                </div>
                <ul class="hero-bullets" style="margin-bottom: 18px;">{tk_takeaways}</ul>
                <div class="editorial-prose">{tk_prose}</div>
              </article>""",
            },
        )

    items_json = json.dumps(sample_items, ensure_ascii=False).replace("</", "<\\/")

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Human Review Queue - Admin - The WG21 Monitor</title>
  <link rel="stylesheet" href="{rel_prefix}styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="archive-eyebrow">STAFF REVIEW CONSOLE &middot; ACCOUNT PROPERTY: review = true</div>
          <h1 class="archive-title">Human Review Queue</h1>
          <p class="archive-sub">Every generated artifact (Editorials, Artwork, People, Companies, Briefer, and Staker) requires human sign-off before entering the 08:00 AM PT publication queue. External RSS items bypass review. Queue order randomizes per reviewer so top-down work spreads coverage.</p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="{rel_prefix}" style="color: var(--text); border-color: var(--border);">&larr; Public Site</a>
          <a class="btn-gold" href="../queue/">08:00 PT Publication Queue &rarr;</a>
          <button class="rv-btn-orange" id="shuffleQueueBtn" type="button">Shuffle Order</button>
        </div>
      </div>
    </section>

    <div id="queueListView">
      <div class="review-toolbar">
        <div class="filter-pills" id="reviewFilterPills">
          <button class="pill-btn active" data-filter="all" type="button">All</button>
          <button class="pill-btn" data-filter="pending" type="button">Pending Review</button>
          <button class="pill-btn" data-filter="approved" type="button">24h Approval Window</button>
          <button class="pill-btn" data-filter="rejected" type="button">24h Rejection Window</button>
          <button class="pill-btn" data-filter="todo" type="button">Missing Info / Todos</button>
        </div>
        <div id="reviewSummary" style="font-family: var(--mono); font-size: 11.5px; color: var(--text-dim);"></div>
      </div>

      <section class="review-list" id="reviewList" aria-live="polite"></section>
    </div>

    <div id="queueDetailView" style="display: none;">
      <div class="editorial-topbar">
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <button class="btn-nav" id="backToQueueBtn" type="button" style="color: var(--text); border-color: var(--border);">&larr; Back to Review Queue</button>
          <button class="btn-nav" id="nextQueueBtn" type="button" style="color: var(--text); border-color: var(--border);">Next Item &rarr;</button>
        </div>
        <span id="detailTypeBadge" class="pill pill-gold"></span>
      </div>

      <div class="review-detail-dock" id="detailDock">
        <div class="review-dock-top">
          <div>
            <div id="detailStatusLine" style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;"></div>
            <div id="detailAuditLine" style="font-family: var(--mono); font-size: 11px; color: var(--text-dim); margin-top: 6px;"></div>
          </div>
          <div class="review-dock-buttons" id="detailActionButtons"></div>
        </div>

        <div class="review-comment-box" id="detailCommentBox">
          <label for="rejectCommentInput" style="font-family: var(--mono); font-size: 11px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-dim);">Reviewer Feedback (Batched during 24h rejection window for regeneration)</label>
          <textarea id="rejectCommentInput" placeholder="Enter factual correction, framing note, or portrait mismatch detail..."></textarea>
          <div style="display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;">
            <div id="detailCommentsList" style="font-size: 12.5px; color: var(--text-muted);"></div>
            <button class="rv-btn-orange" id="saveCommentBtn" type="button">Add Feedback &amp; Reject</button>
          </div>
        </div>
      </div>

      <div class="review-preview-frame" id="detailPreviewFrame"></div>
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
  <script>
    const SAMPLE_ITEMS = {items_json};
    let storedFb = [];
    try {{
      storedFb = JSON.parse(localStorage.getItem('wg21-user-feedback') || '[]');
    }} catch(e) {{}}
    const dynamicFbItems = storedFb.map(fb => ({{
      id: fb.id,
      type: 'Feedback',
      typeBadgeCls: 'pill-red',
      title: 'User Report: ' + (fb.element || 'Inference Block'),
      subtitle: 'Submitted by ' + (fb.user || '@user') + ' on ' + (fb.pagePath || '/') + ' - edit before queueing for inference.',
      meta: ['From: ' + (fb.user || '@user'), 'Page: ' + (fb.pagePath || '/'), 'Submitted: ' + (fb.createdAt || 'just now')],
      thumb: '',
      thumbKind: 'crest',
      thumbText: 'FBK',
      status: 'pending',
      countdown: 'User feedback awaiting admin triage & edit',
      isFeedbackItem: true,
      feedbackUser: fb.user || '@user',
      feedbackPage: fb.pageUrl || fb.pagePath || '/',
      feedbackElement: fb.element || 'Inference Block',
      feedbackRaw: fb.rawText || '',
      feedbackEdited: fb.editedText || fb.rawText || '',
      signoffs: [],
      comments: [],
      previewHtml: ''
    }}));

    let queueItems = [...dynamicFbItems, ...SAMPLE_ITEMS].map(it => Object.assign({{}}, it, {{
      signoffs: [...it.signoffs],
      comments: [...it.comments]
    }}));
    let currentFilter = 'all';
    let activeItemId = null;

    function shuffleItems() {{
      for (let i = queueItems.length - 1; i > 0; i--) {{
        const j = Math.floor(Math.random() * (i + 1));
        [queueItems[i], queueItems[j]] = [queueItems[j], queueItems[i]];
      }}
    }}
    shuffleItems();

    function statusMeta(st) {{
      if (st === 'approved') return {{ cls: 'rv-pill-approved', label: '24h Approval Countdown' }};
      if (st === 'rejected') return {{ cls: 'rv-pill-rejected', label: '24h Rejection Window' }};
      if (st === 'todo') return {{ cls: 'rv-pill-todo', label: 'Missing Info Todo' }};
      return {{ cls: 'rv-pill-pending', label: 'Pending Review' }};
    }}

    function escHtml(s) {{
      return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
    }}

    function setDecision(id, decision, commentText) {{
      const item = queueItems.find(x => x.id === id);
      if (!item) return;
      if (decision === 'approved') {{
        item.status = 'approved';
        item.countdown = '24h Approval Countdown started (23h 59m remaining)';
        item.signoffs.push('You (approved just now)');
      }} else if (decision === 'rejected') {{
        item.status = 'rejected';
        item.countdown = '24h Rejection Window active (collecting comments before regeneration)';
        item.signoffs.push('You (rejected just now)');
        if (commentText && commentText.trim()) {{
          item.comments.push('You: ' + commentText.trim());
        }}
      }} else if (decision === 'fallback') {{
        item.status = 'approved';
        item.fallbackApplied = true;
        item.countdown = 'Substituted shadowed fallback portrait - 24h Approval Countdown';
        item.signoffs.push('You (switched to shadowed fallback & approved)');
      }}
      renderQueue();
      if (activeItemId === id) renderDetail(id);
    }}

    function renderQueue() {{
      const listEl = document.getElementById('reviewList');
      const sumEl = document.getElementById('reviewSummary');
      const counts = {{
        all: queueItems.length,
        pending: queueItems.filter(x => x.status === 'pending').length,
        approved: queueItems.filter(x => x.status === 'approved').length,
        rejected: queueItems.filter(x => x.status === 'rejected').length,
        todo: queueItems.filter(x => x.status === 'todo').length
      }};
      sumEl.textContent = `Pending: ${{counts.pending}} · 24h Approved: ${{counts.approved}} · 24h Rejected: ${{counts.rejected}} · Todos: ${{counts.todo}}`;
      document.querySelectorAll('#reviewFilterPills .pill-btn').forEach(b => {{
        const f = b.dataset.filter;
        b.classList.toggle('active', f === currentFilter);
        if (f === 'all') b.textContent = `All (${{counts.all}})`;
        if (f === 'pending') b.textContent = `Pending (${{counts.pending}})`;
        if (f === 'approved') b.textContent = `24h Approval (${{counts.approved}})`;
        if (f === 'rejected') b.textContent = `24h Rejected (${{counts.rejected}})`;
        if (f === 'todo') b.textContent = `Missing Info / Todos (${{counts.todo}})`;
      }});

      const shown = queueItems.filter(x => currentFilter === 'all' || x.status === currentFilter);
      listEl.innerHTML = shown.map(item => {{
        const st = statusMeta(item.status);
        let thumbHtml = `<div class="review-thumb-crest">${{escHtml(item.thumbText || item.type.slice(0,3).toUpperCase())}}</div>`;
        if (item.thumbKind === 'img') thumbHtml = `<img class="review-thumb" src="${{item.thumb}}" alt="${{escHtml(item.title)}}">`;
        if (item.thumbKind === 'wide-img') thumbHtml = `<img class="review-thumb wide" src="${{item.thumb}}" alt="${{escHtml(item.title)}}">`;
        return `
          <div class="review-row state-${{item.status}}">
            <div class="review-row-main" data-open="${{item.id}}">
              ${{thumbHtml}}
              <div class="review-row-body">
                <div class="card-meta-left">
                  <span class="pill ${{item.typeBadgeCls}}">${{escHtml(item.type)}}</span>
                  <span class="pill ${{st.cls}}">${{st.label}}</span>
                  <span style="font-family: var(--mono); font-size: 11px; color: var(--text-dim);">${{escHtml(item.countdown)}}</span>
                </div>
                <h2 class="review-row-title">${{escHtml(item.title)}}</h2>
                <p class="review-row-sub">${{escHtml(item.subtitle)}}</p>
                <div class="review-row-meta">
                  ${{item.meta.map(m => `<span>${{escHtml(m)}}</span>`).join('<span>&middot;</span>')}}
                </div>
              </div>
            </div>
            <div class="review-row-actions">
              <button class="rv-btn-check ${{item.status === 'approved' ? 'is-active' : ''}}" data-approve="${{item.id}}" type="button" title="Approve (Start 24h Window)" aria-label="Approve ${{escHtml(item.title)}}">&#10003;</button>
              <button class="rv-btn-x ${{item.status === 'rejected' ? 'is-active' : ''}}" data-reject="${{item.id}}" type="button" title="Reject (Open 24h Comment Window)" aria-label="Reject ${{escHtml(item.title)}}">&#10005;</button>
            </div>
          </div>`;
      }}).join('');

      listEl.querySelectorAll('[data-open]').forEach(el => {{
        el.addEventListener('click', () => openDetail(el.dataset.open));
      }});
      listEl.querySelectorAll('[data-approve]').forEach(el => {{
        el.addEventListener('click', e => {{ e.stopPropagation(); setDecision(el.dataset.approve, 'approved'); }});
      }});
      listEl.querySelectorAll('[data-reject]').forEach(el => {{
        el.addEventListener('click', e => {{ e.stopPropagation(); setDecision(el.dataset.reject, 'rejected'); openDetail(el.dataset.reject, true); }});
      }});
    }}

    function openDetail(id, focusComment) {{
      activeItemId = id;
      document.getElementById('queueListView').style.display = 'none';
      document.getElementById('queueDetailView').style.display = 'block';
      renderDetail(id);
      if (focusComment) document.getElementById('rejectCommentInput').focus();
      window.scrollTo(0, 0);
    }}

    function renderDetail(id) {{
      const item = queueItems.find(x => x.id === id);
      if (!item) return;
      const st = statusMeta(item.status);
      const dock = document.getElementById('detailDock');
      dock.className = 'review-detail-dock state-' + item.status;
      document.getElementById('detailTypeBadge').textContent = item.type + ' Review';
      document.getElementById('detailStatusLine').innerHTML = `
        <span class="pill ${{item.typeBadgeCls}}">${{escHtml(item.type)}}</span>
        <span class="pill ${{st.cls}}">${{st.label}}</span>
        <strong style="font-family: var(--mono); font-size: 12px;">${{escHtml(item.countdown)}}</strong>`;
      document.getElementById('detailAuditLine').textContent = item.signoffs.length
        ? 'Audit Log: ' + item.signoffs.join('  |  ')
        : 'Audit Log: Zero human sign-offs recorded yet';

      const btnsEl = document.getElementById('detailActionButtons');
      btnsEl.innerHTML = `
        <button class="rv-btn-check rv-btn-wide ${{item.status === 'approved' ? 'is-active' : ''}}" id="dockApproveBtn" type="button">&#10003; Approve</button>
        <button class="rv-btn-x rv-btn-wide ${{item.status === 'rejected' ? 'is-active' : ''}}" id="dockRejectBtn" type="button">&#10005; Reject</button>
        ${{item.isPortraitItem ? '<button class="rv-btn-orange" id="dockFallbackBtn" type="button">Use Shadowed Fallback</button>' : ''}}
        ${{item.isAffiliationItem ? '<button class="rv-btn-orange" id="dockHoldAffBtn" type="button">Hold Affiliation (Keep Person Live)</button>' : ''}}
        ${{item.isFeedbackItem ? '<button class="rv-btn-orange" id="dockInjectBtn" type="button">Queue Edited Context for Next Inference Run</button>' : ''}}`;

      document.getElementById('dockApproveBtn').onclick = () => setDecision(id, 'approved');
      document.getElementById('dockRejectBtn').onclick = () => {{
        setDecision(id, 'rejected', document.getElementById('rejectCommentInput').value);
        document.getElementById('rejectCommentInput').value = '';
        document.getElementById('rejectCommentInput').focus();
      }};
      if (item.isPortraitItem) {{
        document.getElementById('dockFallbackBtn').onclick = () => setDecision(id, 'fallback');
      }}
      if (item.isAffiliationItem) {{
        document.getElementById('dockHoldAffBtn').onclick = () => {{
          item.status = 'rejected';
          item.countdown = 'Affiliation held - Person profile stays live without company link';
          item.signoffs.push('You (held company link; person remains live)');
          renderQueue();
          renderDetail(id);
        }};
      }}

      document.getElementById('detailCommentsList').innerHTML = item.comments.length
        ? item.comments.map(c => `<div><strong>Feedback:</strong> ${{escHtml(c)}}</div>`).join('')
        : '<em>No rejection feedback notes yet.</em>';

      if (item.isFeedbackItem) {{
        document.getElementById('detailPreviewFrame').innerHTML = `
          <article class="editorial-article">
            <div class="card-meta-row" style="margin-bottom: 10px;">
              <div class="card-meta-left">
                <span class="pill pill-red">User Inference Feedback</span>
                <span class="pill pill-wg21">Source User: ${{escHtml(item.feedbackUser)}}</span>
                <span class="pill pill-gold">Element: ${{escHtml(item.feedbackElement)}}</span>
              </div>
            </div>
            <h2 class="editorial-title">Curate Feedback for Inference Context</h2>
            <p style="font-size: 13.5px; color: var(--text-muted);"><strong>Target Page:</strong> <a href="${{escHtml(item.feedbackPage)}}" target="_blank" rel="noopener">${{escHtml(item.feedbackPage)}} &nearr;</a></p>
            <div style="font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-dim);">Verbatim Submission from ${{escHtml(item.feedbackUser)}}</div>
            <div class="rv-raw-quote">${{escHtml(item.feedbackRaw)}}</div>
            <label for="curatedContextInput" style="display: block; font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-dim); margin-bottom: 6px;">Edited Context to Inject Into Next Inference Run (Admin-Curated)</label>
            <textarea id="curatedContextInput" style="width: 100%; min-height: 92px; padding: 10px 12px; border-radius: 4px; border: 1px solid var(--border-gold); background: var(--surface-alt); color: var(--text); font-family: var(--sans); font-size: 13.5px;">${{escHtml(item.feedbackEdited)}}</textarea>
          </article>`;
        document.getElementById('dockInjectBtn').onclick = () => {{
          const box = document.getElementById('curatedContextInput');
          item.feedbackEdited = box ? box.value : item.feedbackEdited;
          item.status = 'approved';
          item.countdown = 'Curated note queued for next async inference run';
          item.signoffs.push('You (queued curated context for next async inference run)');
          item.comments.push('Queued Context: ' + item.feedbackEdited);
          renderQueue();
          renderDetail(id);
        }};
      }} else if (item.isTodoItem) {{
        document.getElementById('detailPreviewFrame').innerHTML = `
          <article class="editorial-article">
            <div class="card-meta-row" style="margin-bottom: 10px;">
              <div class="card-meta-left">
                <span class="pill rv-pill-todo">Missing Info Todo</span>
                <span class="pill pill-wg21">${{escHtml(item.todoType)}}</span>
              </div>
            </div>
            <h2 class="editorial-title">${{escHtml(item.title)}}</h2>
            <p style="font-size: 14px; color: var(--text-muted);">${{escHtml(item.todoReason)}}</p>
            <p style="font-family: var(--mono); font-size: 11.5px; color: var(--text-dim);">Subject Route: ${{escHtml(item.todoSubject)}}</p>
            <label for="todoHintInput" style="display: block; font-family: var(--mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-dim); margin: 12px 0 6px;">Supply Verified Hint / Source URL for Async Inference</label>
            <textarea id="todoHintInput" placeholder="Paste a verified employer URL, conference bio, or disambiguation note..." style="width: 100%; min-height: 80px; padding: 10px 12px; border-radius: 4px; border: 1px solid var(--border-gold); background: var(--surface-alt); color: var(--text); font-family: var(--sans); font-size: 13.5px;">${{escHtml(item.todoHint || '')}}</textarea>
            <div style="margin-top: 10px; display: flex; gap: 10px; flex-wrap: wrap;">
              <button class="rv-btn-orange" id="todoTriggerBtn" type="button">Resolve &amp; Trigger Async Inference</button>
            </div>
          </article>`;
        document.getElementById('todoTriggerBtn').onclick = () => {{
          const box = document.getElementById('todoHintInput');
          item.todoHint = box ? box.value : '';
          item.status = 'approved';
          item.countdown = 'Hint attached - async inference job queued';
          item.signoffs.push('You (resolved todo & triggered inference)');
          if (item.todoHint.trim()) item.comments.push('Todo Hint: ' + item.todoHint.trim());
          renderQueue();
          renderDetail(id);
        }};
      }} else {{
        document.getElementById('detailPreviewFrame').innerHTML = item.previewHtml;
      }}
      if (item.isPortraitItem && item.fallbackApplied) {{
        const box = document.getElementById('previewPortraitBox');
        if (box) box.innerHTML = item.fallbackSvg;
      }}
    }}

    document.getElementById('shuffleQueueBtn').addEventListener('click', () => {{
      shuffleItems();
      renderQueue();
    }});
    document.querySelectorAll('#reviewFilterPills .pill-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        currentFilter = btn.dataset.filter;
        renderQueue();
      }});
    }});
    document.getElementById('backToQueueBtn').addEventListener('click', () => {{
      activeItemId = null;
      document.getElementById('queueDetailView').style.display = 'none';
      document.getElementById('queueListView').style.display = 'block';
      window.scrollTo(0, 0);
    }});
    document.getElementById('nextQueueBtn').addEventListener('click', () => {{
      const idx = queueItems.findIndex(x => x.id === activeItemId);
      const next = queueItems[(idx + 1) % queueItems.length];
      if (next) openDetail(next.id);
    }});
    document.getElementById('saveCommentBtn').addEventListener('click', () => {{
      if (!activeItemId) return;
      const input = document.getElementById('rejectCommentInput');
      setDecision(activeItemId, 'rejected', input.value);
      input.value = '';
    }});

    renderQueue();
  </script>
</body>
</html>
"""
    dest = site_root / "admin" / "review"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(page_html, encoding="utf-8", newline="\n")


def write_admin_queue_page(
    *,
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    editorials: list[dict[str, Any]],
    site_root: Path,
) -> None:
    """Generate /admin/queue/ previewing upcoming 08:00 AM PT daily release slates."""
    rel_prefix = "../../"
    shell = render_shell_header(
        rel_prefix=rel_prefix,
        active_nav="admin",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )

    # Simulate ordered 08:00 AM PT daily scheduling:
    # Slot 1 = Committee & ISO Process (Governance) when available;
    # Remaining slots = least-recently-published distinct categories (4 editorials/day).
    remaining = list(editorials)
    cat_last_day: dict[str, int] = {}
    base_date = dt.date(2026, 12, 21)
    daily_entity_releases = [
        ("Talk Review: Mateusz Pusz Keynote (Synthetic Dev Desk)", "../../talks/pusz-why-great-cpp-libraries-fail/cpp-dev/", "Conference Spotlight: Mateusz Pusz Keynote (Synthetic Dev Desk)"),
        ("Talk Review: Mateusz Pusz Keynote (Synthetic Student Desk)", "../../talks/pusz-why-great-cpp-libraries-fail/student/", "Conference Spotlight: Mateusz Pusz Keynote (Synthetic Student Desk)"),
        ("Briefer Report: Bloomberg L.P. + Golden-Rectangle Logo", "../../companies/bloomberg-lp/briefer/", "Company Spotlight: Bloomberg L.P. (Briefer)"),
        ("Staker Report: WG21 + 2 Person Affiliations", "../../companies/wg21/staker/", "Company Spotlight: WG21 (Staker)"),
        ("Conference Dispatch: C++Online 2027 Schedule Preview", "../../conferences/cpponline-2027/", "Conference Spotlight: C++Online 2027"),
    ]

    day_cards_html: list[str] = []
    for day_idx in range(5):
        rel_date = base_date + dt.timedelta(days=day_idx)
        day_label = f"{rel_date.strftime('%A, %b')} {rel_date.day}, {rel_date.year} &middot; 08:00 AM PT"
        slots: list[tuple[dict[str, Any], str, bool]] = []
        used_cats: set[str] = set()

        # Slot 1: Governance priority
        gov_match = next((e for e in remaining if e["categoryLabel"] == "Committee & ISO Process"), None)
        if gov_match is not None:
            remaining.remove(gov_match)
            slots.append((gov_match, "Governance Priority (Slot 1)", True))
            used_cats.add(gov_match["categoryLabel"])
            cat_last_day[gov_match["categoryLabel"]] = day_idx

        # Fill up to 4 editorials/day with least-recently-published distinct categories
        while len(slots) < 4 and remaining:
            candidates = [e for e in remaining if e["categoryLabel"] not in used_cats] or remaining
            pick = min(candidates, key=lambda e: (cat_last_day.get(e["categoryLabel"], -1),))
            remaining.remove(pick)
            slots.append((pick, f"Category Mix ({pick['categoryLabel']})", False))
            used_cats.add(pick["categoryLabel"])
            cat_last_day[pick["categoryLabel"]] = day_idx

        slot_rows_html: list[str] = []
        for s_num, (ed, reason, is_gov) in enumerate(slots, 1):
            wg_html = render_wg_pills_html(ed["groups"])
            row_cls = "queue-slot-row slot-gov" if is_gov else "queue-slot-row"
            reason_pill = "pill-red" if is_gov else "pill-gold"
            slot_rows_html.append(
                f"""          <div class="{row_cls}">
            <div class="queue-slot-num">{s_num}</div>
            <div style="flex: 1; min-width: 0;">
              <div class="card-meta-left" style="margin-bottom: 4px;">
                <span class="pill {reason_pill}">{esc(reason)}</span>
                {wg_html}
                <a class="paper-id-link" href="{esc(ed['wg21Url'])}" target="_blank" rel="noopener">{esc(ed['paperId'])}</a>
              </div>
              <div style="font-family: var(--serif); font-size: 16px; font-weight: 600;">
                <a href="../../monitor/{esc(ed['paperId'])}/" style="color: var(--text);">{esc(ed['headline'])}</a>
              </div>
            </div>
          </div>"""
            )

        ent_lbl, ent_href, spot_lbl = daily_entity_releases[day_idx]
        day_cards_html.append(
            f"""      <section class="queue-day-card">
        <div class="queue-day-head">
          <div>
            <div class="archive-eyebrow">PUBLICATION BATCH #{day_idx + 1} &middot; AMERICA/LOS_ANGELES</div>
            <h2 class="queue-day-title">{day_label}</h2>
          </div>
          <div style="display: flex; gap: 6px; flex-wrap: wrap;">
            <span class="pill pill-gold">{len(slots)} Editorials (3-4/day quota)</span>
            <span class="pill pill-green">Entity Releases Ready</span>
          </div>
        </div>
        <div class="queue-slot-list">
{chr(10).join(slot_rows_html)}
        </div>
        <div class="queue-entity-strip">
          <span class="pill pill-blue">Entity &amp; Report Drop</span>
          <a href="{esc(ent_href)}"><strong>{esc(ent_lbl)} &rarr;</strong></a>
          <span>&middot;</span>
          <span>{esc(spot_lbl)}</span>
        </div>
      </section>"""
        )

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Publication Queue (08:00 AM PT) - Admin - The WG21 Monitor</title>
  <link rel="stylesheet" href="{rel_prefix}styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{shell}

  <main class="container">
    <section class="archive-head">
      <div class="archive-head-top">
        <div>
          <div class="archive-eyebrow">SCHEDULED RELEASE RHYTHM &middot; 08:00 AM CALIFORNIA TIME</div>
          <h1 class="archive-title">Publication Queue Preview</h1>
          <p class="archive-sub">Items that clear their 24-hour human approval countdown enter this ordered release slate and publish together at <strong>08:00 AM PT</strong>. Editorials drip at 3-4 per day (Governance in Slot 1 whenever available, followed by least-recently-published category rotation). Approved People, Companies, Logos, Briefers, and Stakers release on the next 08:00 AM PT tick without consuming editorial slots.</p>
        </div>
        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
          <a class="btn-nav" href="../review/" style="color: var(--text); border-color: var(--border);">&larr; Review Queue</a>
          <a class="btn-nav" href="{rel_prefix}" style="color: var(--text); border-color: var(--border);">Public Site</a>
        </div>
      </div>
    </section>

    <div class="queue-days">
{chr(10).join(day_cards_html)}
    </div>
  </main>

{FOOTER_HTML}

{THEME_SCRIPT_HTML}
</body>
</html>
"""
    dest = site_root / "admin" / "queue"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(page_html, encoding="utf-8", newline="\n")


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
        key=lambda kv: (SYNTHETIC_DESK_ORDER.get(kv[0], 9), kv[1]["name"].lower()),
    )
    for sl, rec in ordered:
        if rec.get("kind") in ("person", "synthetic-desk") and rec.get("portrait"):
            rows.append(f"| {rec['name']} | `{sl}` | `{sl}-graphite-portrait.jpg` |")

    updated = txt[:idx] + "\n".join(rows) + "\n" + txt[after_table:]
    spec_path.write_text(updated, encoding="utf-8", newline="\n")


def load_agora_corpus(news_root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    agora_dir = news_root / "agora"
    manifest_path = agora_dir / "manifest.json"
    if not manifest_path.is_file():
        return {}, []
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    threads: list[dict[str, Any]] = []
    for doc_id in manifest.get("documents") or []:
        t_path = agora_dir / f"{str(doc_id).upper()}.json"
        if not t_path.is_file():
            continue
        threads.append(json.loads(t_path.read_text(encoding="utf-8")))
    return manifest, threads


def _agora_chip_class(group: str) -> str:
    g = group.upper()
    if g == "EWG":
        return "ag-chip-ewg"
    if g == "LEWG":
        return "ag-chip-lewg"
    if g == "CWG":
        return "ag-chip-cwg"
    if g == "LWG":
        return "ag-chip-lwg"
    if g.startswith("SG"):
        return "ag-chip-sg"
    return "ag-chip-wg21"


def write_agora_pages(
    *,
    agora_manifest: dict[str, Any],
    agora_threads: list[dict[str, Any]],
    editorials: list[dict[str, Any]],
    active_mailing: str,
    masthead_date: str,
    breaking_items: list[dict[str, Any]],
    site_root: Path,
) -> int:
    if not agora_threads:
        return 0
    ed_ids = {e["paperId"].upper() for e in editorials}
    agora_root = site_root / "agora"
    agora_root.mkdir(parents=True, exist_ok=True)

    # Simulate today's 08:00 AM PT monolithic drop on the top 4 threads for static mockup realism
    index_items: list[dict[str, Any]] = []
    today_new_count = 0
    today_dripped_count = 0
    today_replies_added = 0
    for idx, th in enumerate(agora_threads):
        doc = th["document"]
        is_new_today = idx == 0
        updated_today = idx < 4
        if is_new_today:
            added_today = sum(1 for c in th.get("comments", []) if c.get("drip_day", 1) == 1)
            today_new_count += 1
            today_dripped_count += 1
            today_replies_added += added_today
        elif updated_today:
            added_today = max(4, sum(1 for c in th.get("comments", []) if c.get("drip_day", 1) == 2))
            today_dripped_count += 1
            today_replies_added += added_today
        else:
            added_today = 0

        index_items.append(
            {
                "doc": doc,
                "title": th["title"],
                "authors": th.get("authors") or "",
                "groups": th.get("groups") or ["Plenary"],
                "date": th.get("date") or "",
                "poster": th.get("poster") or "",
                "upvotes": th.get("upvotes") or 0,
                "pct": th.get("upvote_pct") or 80,
                "comments": th.get("comment_count") or len(th.get("comments") or []),
                "heat": th.get("heat") or "warm",
                "summary": th.get("summary") or "",
                "hasEditorial": doc in ed_ids,
                "isNewToday": is_new_today,
                "updatedToday": updated_today,
                "addedToday": added_today,
            }
        )

    rules_li = "\n".join(f"                <li>{esc(r)}</li>" for r in (agora_manifest.get("rules") or []))
    mods_li = "\n".join(f'                <li class="ag-mod-pill">{esc(m)}</li>' for m in (agora_manifest.get("moderators") or []))
    index_data_json = json.dumps(index_items, ensure_ascii=False).replace("</", "<\\/")

    index_header = render_shell_header(
        rel_prefix="../",
        active_nav="agora",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Agora - Synthetic Paper Discussions - The WG21 Monitor</title>
  <link rel="stylesheet" href="../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{index_header}

  <main class="container">
    <section class="ag-head-compact">
      <div>
        <div class="panel-title">Synthetic Discussion Track &middot; r/wg21 Archive</div>
        <h2>Agora</h2>
        <p>Synthetic Reddit-style paper debates running alongside Monitor Editorials. New threads and reply batches publish once daily at 8:00 AM Pacific.</p>
      </div>
      <div class="ag-cadence-pill">
        <span class="ag-drip-dot"></span>
        <span>Updated daily at <strong>08:00 AM PT</strong> &middot; {len(agora_threads)} threads</span>
      </div>
    </section>

    <div class="ag-toolbar">
      <div class="ag-toolbar-group" id="sortBtns">
        <button class="ag-sort-btn active" data-sort="hot" type="button">Hot</button>
        <button class="ag-sort-btn" data-sort="today" type="button">Updated 8am PT</button>
        <button class="ag-sort-btn" data-sort="new" type="button">New</button>
        <button class="ag-sort-btn" data-sort="top" type="button">Top</button>
      </div>
      <div class="ag-toolbar-group" id="wgFilterBtns">
        <button class="pill-btn active" data-wg="all" type="button">All</button>
        <button class="pill-btn" data-wg="EWG" type="button">EWG</button>
        <button class="pill-btn" data-wg="LEWG" type="button">LEWG</button>
        <button class="pill-btn" data-wg="SG" type="button">SG</button>
        <button class="pill-btn" data-wg="Plenary" type="button">Plenary</button>
      </div>
      <input class="ag-search" id="agSearch" type="search" placeholder="Filter paper ID, title, author, u/poster...">
    </div>

    <div class="ag-ledger-grid">
      <div class="ag-ledger-list" id="agoraLedger" aria-live="polite"></div>
      <aside>
        <div class="ag-side-card">
          <div class="ag-side-head">
            <span>Today's 8:00 AM PT Drop</span>
            <span class="ag-drip-tag"><span class="ag-drip-dot"></span> {esc(masthead_date)}</span>
          </div>
          <div class="ag-side-body">
            One monolithic update every morning at 8:00 AM Pacific. New threads open with an initial batch of replies; follow-on replies surface on subsequent 8:00 AM PT ticks.
            <div class="ag-stat-row">
              <div><span class="ag-stat-num">{today_new_count}</span><span class="ag-stat-lbl">New Thread</span></div>
              <div><span class="ag-stat-num">{today_dripped_count}</span><span class="ag-stat-lbl">Dripped</span></div>
              <div><span class="ag-stat-num">+{today_replies_added}</span><span class="ag-stat-lbl">Replies</span></div>
            </div>
            <div style="font-size: 11.5px; color: var(--text-dim);">
              Synthetic commentary modeled on technical C++ forums. Not live users or ISO delegates.
            </div>
          </div>
        </div>

        <div class="ag-side-card">
          <div class="ag-side-head"><span>r/wg21 Thread Rules</span></div>
          <div class="ag-side-body">
            <ol class="ag-rules">
{rules_li}
            </ol>
          </div>
        </div>

        <div class="ag-side-card">
          <div class="ag-side-head"><span>Synthetic Moderators</span></div>
          <div class="ag-side-body">
            <ul class="ag-mod-list">
{mods_li}
            </ul>
          </div>
        </div>
      </aside>
    </div>
  </main>

{FOOTER_HTML}
  <script>
    const AGORA_THREADS = {index_data_json};
    const state = {{ sort: 'hot', wg: 'all', q: '' }};

    function escHtml(s) {{
      return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }}
    function chipClass(g) {{
      const u = String(g || '').toUpperCase();
      if (u === 'EWG') return 'ag-chip-ewg';
      if (u === 'LEWG') return 'ag-chip-lewg';
      if (u === 'CWG') return 'ag-chip-cwg';
      if (u === 'LWG') return 'ag-chip-lwg';
      if (u.startsWith('SG')) return 'ag-chip-sg';
      return 'ag-chip-wg21';
    }}
    function renderChips(groups) {{
      return (groups || []).slice(0, 3).map(g => '<span class="ag-chip ' + chipClass(g) + '">' + escHtml(g) + '</span>').join('');
    }}
    function formatAuthors(authorsStr) {{
      const list = String(authorsStr || '').split(',').map(s => s.trim()).filter(Boolean);
      if (list.length <= 3) return escHtml(list.join(', '));
      const shown = list.slice(0, 3).join(', ');
      const rest = list.length - 3;
      return '<span title="' + escHtml(list.join(', ')) + '">' + escHtml(shown) + ' + ' + rest + ' others</span>';
    }}

    function renderLedger() {{
      const q = state.q.trim().toLowerCase();
      let items = AGORA_THREADS.filter(t => {{
        const gs = t.groups || [];
        if (state.wg !== 'all') {{
          if (state.wg === 'SG') {{ if (!gs.some(g => g.startsWith('SG'))) return false; }}
          else if (!gs.includes(state.wg)) return false;
        }}
        if (state.sort === 'today' && !t.updatedToday) return false;
        if (q) {{
          const hay = (t.doc + ' ' + t.title + ' ' + t.authors + ' ' + t.poster + ' ' + t.summary).toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      if (state.sort === 'top') items = [...items].sort((a, b) => b.upvotes - a.upvotes);
      else if (state.sort === 'new') items = [...items].sort((a, b) => b.date.localeCompare(a.date));
      else if (state.sort === 'today') items = [...items].sort((a, b) => b.addedToday - a.addedToday);

      const el = document.getElementById('agoraLedger');
      if (!items.length) {{
        el.innerHTML = '<div class="archive-empty" style="padding:20px;">No Agora threads match the current filter.</div>';
        return;
      }}
      el.innerHTML = items.map(t => `
        <article class="ag-ledger-row ${{t.updatedToday ? 'is-today' : ''}} ${{t.heat === 'thermonuclear' ? 'is-hot' : ''}}">
          <div class="ag-vote-well" title="${{t.pct}}% upvoted">
            <span class="ag-vote-num"><span>&#9650;</span>${{t.upvotes}}</span>
            <span class="ag-vote-pct">${{t.pct}}%</span>
          </div>
          <div class="ag-row-main">
            <div class="ag-row-line1">
              <a class="ag-paper-code" href="https://wg21.link/${{escHtml(t.doc)}}" target="_blank" rel="noopener">${{escHtml(t.doc)}}</a>
              <a class="ag-row-title" href="${{escHtml(t.doc)}}/">${{escHtml(t.title)}}</a>
              ${{renderChips(t.groups)}}
              ${{t.isNewToday ? '<span class="ag-new-tag">New today</span>' : ''}}
            </div>
            <div class="ag-row-line2">
              <button class="ag-expand-btn" type="button" data-expand="${{escHtml(t.doc)}}" aria-expanded="false">[+]</button>
              <span>by <span class="ag-user">u/${{escHtml(t.poster)}}</span></span>
              <span>&middot;</span>
              <span>${{formatAuthors(t.authors)}}</span>
              ${{t.hasEditorial ? '<span>&middot;</span><a class="ag-ed-link" href="../monitor/' + escHtml(t.doc) + '/">Editorial &rarr;</a>' : ''}}
            </div>
            <div class="ag-drawer" id="ag-drawer-${{escHtml(t.doc)}}">${{escHtml(t.summary)}}</div>
          </div>
          <div class="ag-row-right">
            <a class="ag-comments-link" href="${{escHtml(t.doc)}}/">${{t.comments}} replies</a>
            ${{t.updatedToday
              ? '<span class="ag-drip-tag"><span class="ag-drip-dot"></span> +' + t.addedToday + ' @ 8am</span>'
              : '<span style="font-family:var(--mono);font-size:10.5px;color:var(--text-dim);">' + escHtml(t.date) + '</span>'}}
          </div>
        </article>
      `).join('');
    }}

    document.querySelectorAll('#sortBtns .ag-sort-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        state.sort = btn.dataset.sort;
        document.querySelectorAll('#sortBtns .ag-sort-btn').forEach(b => b.classList.toggle('active', b === btn));
        renderLedger();
      }});
    }});
    document.querySelectorAll('#wgFilterBtns .pill-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        state.wg = btn.dataset.wg;
        document.querySelectorAll('#wgFilterBtns .pill-btn').forEach(b => b.classList.toggle('active', b === btn));
        renderLedger();
      }});
    }});
    document.getElementById('agSearch').addEventListener('input', e => {{
      state.q = e.target.value;
      renderLedger();
    }});
    document.getElementById('agoraLedger').addEventListener('click', e => {{
      const btn = e.target.closest('.ag-expand-btn');
      if (!btn) return;
      const drawer = document.getElementById('ag-drawer-' + btn.dataset.expand);
      if (!drawer) return;
      const open = drawer.classList.toggle('open');
      btn.textContent = open ? '[-]' : '[+]';
      btn.setAttribute('aria-expanded', String(open));
    }});
    renderLedger();
    (function() {{
      const themeBtn = document.getElementById('themeToggle');
      if (!themeBtn) return;
      themeBtn.addEventListener('click', () => {{
        const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
        if (isDark) {{
          document.documentElement.removeAttribute('data-theme');
          try {{ localStorage.setItem('wg21-theme', 'light'); }} catch(e) {{}}
          themeBtn.setAttribute('aria-label', 'Switch to dark theme');
          themeBtn.setAttribute('title', 'Switch to dark theme');
        }} else {{
          document.documentElement.setAttribute('data-theme', 'dark');
          try {{ localStorage.setItem('wg21-theme', 'dark'); }} catch(e) {{}}
          themeBtn.setAttribute('aria-label', 'Switch to light theme');
          themeBtn.setAttribute('title', 'Switch to light theme');
        }}
      }});
    }})();
  </script>
</body>
</html>
"""
    (agora_root / "index.html").write_text(index_html, encoding="utf-8", newline="\n")

    # Individual thread pages: agora/<DOC>/index.html
    thread_header = render_shell_header(
        rel_prefix="../../",
        active_nav="agora",
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
    )
    pages_written = 1
    for th in agora_threads:
        doc = th["document"]
        groups_html = "".join(
            f'<span class="ag-chip {_agora_chip_class(g)}">{esc(g)}</span>'
            for g in (th.get("groups") or ["Plenary"])
        )
        ed_cta = (
            f'<a class="btn-gold" href="../../monitor/{esc(doc)}/">Read Monitor Editorial &rarr;</a>'
            if doc in ed_ids
            else ""
        )

        comments_html_parts: list[str] = []
        for c in th.get("comments") or []:
            depth = min(int(c.get("depth") or 0), 6)
            indent_px = depth * 22
            cls = "ag-comment is-mod-pin" if c.get("is_mod_pin") or c.get("is_pinned") else "ag-comment"
            author_cls = "ag-comment-author is-mod" if c.get("is_mod") else "ag-comment-author"
            flair_html = f'<span class="ag-chip ag-chip-wg21">{esc(c["flair"])}</span>' if c.get("flair") else ""
            pin_html = '<span class="ag-chip ag-chip-ewg">Pinned</span>' if c.get("is_pinned") else ""
            comments_html_parts.append(
                f"""      <article class="{cls}" id="{esc(c["id"])}" style="margin-left: {indent_px}px;">
        <div class="ag-comment-head">
          <span class="{author_cls}">{esc(c["author"])}</span>
          {flair_html}
          {pin_html}
          <span class="ag-comment-score">{esc(c["score_text"])}</span>
          <span class="ag-comment-time">&middot; {esc(c["time_label"])}</span>
          <span class="ag-anchor-actions">
            <a class="ag-anchor-link" href="#{esc(c["id"])}" title="Direct link to reply #{esc(c["id"])}">#{esc(c["id"])}</a>
            <button class="ag-copy-btn" type="button" data-copy-anchor="{esc(c["id"])}" title="Copy link to this reply">Copy link</button>
          </span>
        </div>
        <div class="ag-comment-body">{c["body_html"]}</div>
      </article>"""
            )

        thread_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(doc)} - {esc(th["title"])} - Agora - The WG21 Monitor</title>
  <link rel="stylesheet" href="../../styles.css">
  <script>try{{if(localStorage.getItem('wg21-theme')==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
{thread_header}

  <main class="container">
    <div class="ag-thread-wrap">
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a class="btn-nav" href="../" style="color: var(--text); border-color: var(--border);">&larr; All Agora Threads</a>
        <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
          <a class="btn-nav" href="https://wg21.link/{esc(doc)}" target="_blank" rel="noopener" style="color: var(--text); border-color: var(--border);">Official Paper {esc(doc)} &nearr;</a>
          {ed_cta}
        </div>
      </div>

      <article class="ag-submission" id="post">
        <div style="display: flex; align-items: center; gap: 7px; flex-wrap: wrap;">
          <a class="ag-paper-code" href="https://wg21.link/{esc(doc)}" target="_blank" rel="noopener">{esc(doc)}</a>
          {groups_html}
          <span style="font-size: 12px; color: var(--text-dim);">Posted by <span class="ag-user">u/{esc(th["poster"])}</span> &middot; Paper date {esc(th["date"])}</span>
          <span class="ag-anchor-actions">
            <a class="ag-anchor-link" href="#post" title="Direct link to thread post">#post</a>
            <button class="ag-copy-btn" type="button" data-copy-anchor="post" title="Copy link to this post">Copy link</button>
          </span>
        </div>
        <h1>{esc(doc)} - {esc(th["title"])}</h1>
        <div class="ag-submission-body">{th["submission_html"]}</div>
        <div class="ag-submission-foot">
          <span>&#9650; {th["upvotes"]} points ({th["upvote_pct"]}% upvoted) &middot; {th["comment_count"]} comments</span>
          <span>Synthetic discussion &middot; Updated daily at 08:00 AM PT <button class="feedback-trigger" type="button" data-feedback-target="Agora Thread {esc(doc)}">Feedback</button></span>
        </div>
      </article>

      <section class="ag-comments-list" aria-label="Thread comments">
{chr(10).join(comments_html_parts)}
      </section>
    </div>
  </main>

{FOOTER_HTML}
  <script>
    (function() {{
      function fallbackCopy(text) {{
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try {{ document.execCommand('copy'); }} catch (e) {{}}
        document.body.removeChild(ta);
      }}
      document.addEventListener('click', e => {{
        const btn = e.target.closest('.ag-copy-btn');
        if (!btn) return;
        const anchor = btn.dataset.copyAnchor;
        const base = window.location.origin + window.location.pathname;
        const url = anchor ? base + '#' + anchor : base;
        if (navigator.clipboard && navigator.clipboard.writeText) {{
          navigator.clipboard.writeText(url).catch(() => fallbackCopy(url));
        }} else {{
          fallbackCopy(url);
        }}
        const prev = btn.textContent;
        btn.textContent = 'Copied';
        btn.classList.add('copied');
        setTimeout(() => {{
          btn.textContent = prev;
          btn.classList.remove('copied');
        }}, 1600);
      }});
    }})();
    (function() {{
      const themeBtn = document.getElementById('themeToggle');
      if (!themeBtn) return;
      themeBtn.addEventListener('click', () => {{
        const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
        if (isDark) {{
          document.documentElement.removeAttribute('data-theme');
          try {{ localStorage.setItem('wg21-theme', 'light'); }} catch(e) {{}}
          themeBtn.setAttribute('aria-label', 'Switch to dark theme');
          themeBtn.setAttribute('title', 'Switch to dark theme');
        }} else {{
          document.documentElement.setAttribute('data-theme', 'dark');
          try {{ localStorage.setItem('wg21-theme', 'dark'); }} catch(e) {{}}
          themeBtn.setAttribute('aria-label', 'Switch to light theme');
          themeBtn.setAttribute('title', 'Switch to light theme');
        }}
      }});
    }})();
  </script>
</body>
</html>
"""
        t_dir = agora_root / doc
        t_dir.mkdir(parents=True, exist_ok=True)
        (t_dir / "index.html").write_text(thread_html, encoding="utf-8", newline="\n")
        pages_written += 1

    return pages_written


def build_site(news_root: Path = DEFAULT_NEWS_ROOT, site_root: Path = SITE_ROOT) -> None:
    editorials, people_by_slug, mailing_manifests, feed_items = load_news_corpus(news_root)
    if not editorials:
        raise RuntimeError(f"Zero editorials loaded from {news_root / 'output'}")
    talks = load_talks_corpus(news_root, people_by_slug)
    agora_manifest, agora_threads = load_agora_corpus(news_root)

    active_mailing = sorted(mailing_manifests.keys(), reverse=True)[0]
    active_manifest = mailing_manifests[active_mailing]
    latest_pub_dates = [str(active_manifest.get("published_at") or editorials[0]["publishedAt"])]
    if talks:
        latest_pub_dates.append(talks[0]["latest"]["publishedAt"])
    masthead_date = format_masthead_date(max(latest_pub_dates))

    ed_by_id = {e["paperId"]: e for e in editorials if e["mailing"] == active_mailing}
    breaking_items = [
        ed_by_id[str(pid).upper()]
        for pid in (active_manifest.get("breaking_papers") or [])
        if str(pid).upper() in ed_by_id
    ]
    if not breaking_items:
        breaking_items = editorials[:3]

    art_count, port_count, talk_thumb_count = sync_binary_assets(editorials, people_by_slug, talks, news_root, site_root)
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
        talks,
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
        talks=talks,
        agora_threads=agora_threads,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        fmt=fmt,
        site_root=site_root,
    )
    agora_pages = write_agora_pages(
        agora_manifest=agora_manifest,
        agora_threads=agora_threads,
        editorials=editorials,
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        site_root=site_root,
    )
    company_pages = write_company_pages(
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        editorials=editorials,
        talks=talks,
        people_by_slug=people_by_slug,
        fmt=fmt,
        news_root=news_root,
        site_root=site_root,
    )
    conf_pages, talk_pages = write_conference_and_talk_pages(
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        talks=talks,
        people_by_slug=people_by_slug,
        fmt=fmt,
        site_root=site_root,
    )
    write_admin_review_page(
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        editorials=editorials,
        talks=talks,
        people_by_slug=people_by_slug,
        fmt=fmt,
        site_root=site_root,
    )
    write_admin_queue_page(
        active_mailing=active_mailing,
        masthead_date=masthead_date,
        breaking_items=breaking_items,
        editorials=editorials,
        site_root=site_root,
    )
    update_person_spec_table(people_by_slug, site_root)

    print(
        f"Site built cleanly: {ed_pages} editorial pages, {people_pages} contributor pages, "
        f"{company_pages} company pages, {conf_pages} conference pages, {talk_pages} talk pages, "
        f"{agora_pages} agora pages, {art_count} artworks, {port_count} portraits, "
        f"{talk_thumb_count} talk thumbnails, {len(feed_items)} RSS wire items.",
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
