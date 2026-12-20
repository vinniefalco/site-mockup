# All Editorials & Editorial Detail Engineering Spec (`/monitor/`)

Engineering specification for the **Paper Editorials** archive (`/monitor/`, `/monitor/<YYYY-MM>/`) and permanent article pages (`/monitor/<YYYY-MM>/<PAPER_ID>/`). Shares the global masthead, navigation, 3-color palette, and `wg21.org` WG pill system defined in `index.md`.

---

## 1. Routes & Purpose

- **`/monitor/`** - Single chronological archive of all synthetic National Body editorials across all ingested mailings (`2026-12`, `2026-11`, ...), newest first.
- **`/monitor/<YYYY-MM>/`** - Optional mailing-scoped alias pre-selecting that mailing month.
- **`/monitor/<YYYY-MM>/<PAPER_ID>/`** - Permanent, crawlable article page for a single editorial (complementing or backing the front-page slide-over reader).

---

## 2. Archive Page Layout (`/monitor/`)

### Header Card (`.archive-head`)

- **Eyebrow:** `EDITORIAL ARCHIVE · ALL MAILINGS`
- **Heading:** `Paper Editorials` (avoids repeating `WG21`)
- **Subtitle:** Explains the chronological index and available filters.
- **Actions:** `<- Home` (`/`) and `Raw Mailing <YYYY-MM>` (`/mailing/<YYYY-MM>/`), vertically aligned inside the `.archive-head-top` flex wrapper.

### Filter Bar (`.archive-controls`)

Supports instant filtering and bookmarkable query parameters (`?q=...&mailing=...&category=...&disposition=...&wg=...`):

- **Text search (`#searchInput`):** Matches paper ID, editorial headline, summary, paper authors, and category label.
- **Mailing select (`#mailingSelect`):** `All Mailings` plus each published `Mailing` with ingested editorials.
- **Category select (`#categorySelect`):** Locked to the **10 predefined categories**:
  1. `Core Language` (`core-language`)
  2. `Standard Library` (`standard-library`)
  3. `Concurrency & Async` (`concurrency-and-async`)
  4. `Contracts & Safety` (`contracts-and-safety`)
  5. `Reflection & Compile-Time` (`reflection-and-compile-time`)
  6. `Unicode & Text` (`unicode-and-text`)
  7. `Numerics & Performance` (`numerics-and-performance`)
  8. `Tooling, Modules & ABI` (`tooling-modules-and-abi`)
  9. `Committee & ISO Process` (`committee-and-iso-process`)
  10. `C Compatibility` (`c-compatibility`)
- **Disposition select (`#dispSelect`):** `All Dispositions`, `Adopted`, `Forwarded`, `Rejected`, `In Review`.
- **Working Group pills (`#wgPills`):** `All WGs`, `EWG`, `LEWG`, `CWG`, `LWG`, `SG` (matches `SG6`, `SG1`, etc.), and `Plenary` (`WG21` in YAML frontmatter).
- **Result counter & Reset:** Live `"Showing X of Y editorials"` count and `Reset` button.

### Archive Rows (`.archive-list` / `.archive-row`)

Clean text-only chronological rows (no card thumbnails) with:

- **Top metadata row:**
  - Left: Mailing pill (`pill-wg21`), Working Group pill (`pill-ewg`, `pill-lewg`, `pill-cwg`, `pill-lwg`, `pill-sg`, or `Plenary` in `pill-wg21`), Disposition pill (`Adopted`, `Forwarded`, `Rejected`, `In Review`), and linked Paper ID (`/mailing/<YYYY-MM>/<PAPER_ID>/`).
  - Right: Clickable Category link (`cat-link`) filtering/navigating to `?category=<slug>`.
- **Headline:** Georgia serif (`19px`, `font-weight: 600`) opening the editorial (`/monitor/<YYYY-MM>/<PAPER_ID>/` or slide-over drawer).
- **Summary:** 1-2 sentence `<summary>` block rendered with inline Markdown (`code`, `strong`, `em`, and auto-linked `P####R#` IDs).
- **Footer line:** `Paper authors:` with **every individual author split and linked** to `/people/<slug>/`, plus `Published: YYYY-MM-DD`.
- **Pagination:** Server-side pagination at 25-50 rows per page once full 130+ paper mailings are loaded.

---

## 3. Permanent Editorial Page (`/monitor/<YYYY-MM>/<PAPER_ID>/`)

Clicking any editorial headline in `/monitor/` opens its permanent two-column article page (`/monitor/<YYYY-MM>/<PAPER_ID>/`, specified in `editorial.md`), featuring the full Markdown body alongside a sticky **Paper Docket** sidebar.

---

## 4. `wg21-news` YAML Frontmatter, Appended XML Supplement & Ingestion Spec

`wg21-news/scripts/generate_mailing.py` (backed by `scripts/frontmatter.py`, `scripts/backfill_frontmatter.py`, and `data/write-supplement.md`) writes each `output/<YYYY-MM>/<P####R#>.md` file with three deterministic regions:

1. **Leading YAML Frontmatter** above `# {Title}`:

```yaml
---
paper_id: P2688R7
mailing: 2026-12
paper_title: Pattern Matching with `match` and `case`
paper_authors:
- Michael Park
groups:
- EWG
disposition: in-review
category: Core Language
wg21_url: https://wg21.org/mailing/2026-12/P2688R7/
canonical_url: https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2688r7.html
published_at: '2026-12-19'
model: gemini-4-neon-1m-high
---
```

2. **Unwrapped Editorial Markdown Body** starting at `# {Title}` and ending cleanly on the final prose paragraph (with `published_at` and `model` stored in YAML frontmatter, and the website attaching the standardized disclaimer and `{published_at} - {model}` colophon at render time).

3. **Trailing 4-Tag XML Supplement** appended below the editorial prose by a fresh post-editorial subagent (`data/write-supplement.md`):

```xml
<wire-headline>
P2688R7 Pattern Matching Reset Wins EWG Consensus but Faces Library and Wording Hurdles
</wire-headline>

<summary>
Michael Park's P2688R7 tightens the prefix `match` redesign that won 33-11-2-0-0 EWG consensus in Búzios and begins C++29 core wording around ordinary C++ declarations. Shipping the feature now depends on keeping `<meta>` out of `<type_traits>`, aligning customization traits with library companion P4688R0, and finishing module serialization and normative wording.
</summary>

<takeaways>
- **Prefix Syntax Payoff:** Placing contextual `match` up front and reusing ordinary C++ declarations with restricted initialization rules prevents silent `std::variant` conversion hijacking while passing Chromium and LLVM collision audits.
- **Header and Protocol Drift:** Housing reflection-backed customization traits inside `<type_traits>` risks pulling `<meta>` into freestanding builds, while P2688R7 and library companion P4688R0 already specify incompatible trait hooks and `std::variant` projections.
- **Runtime and Toolchain Hurdles:** Template-dependent `dynamic_cast` dispatch, residual states that fall through in void matches yet terminate in expressions, in-memory Clang tables that block C++20 module serialization, and unfinished core wording all require resolution before C++29.
</takeaways>

<artwork-caption>
Replacing postfix syntax with prefix `match` and ordinary declarations turned Hagenberg's C++26 stall into a 33-11-2-0-0 Búzios consensus, shifting P2688R7's C++29 test to headers, modules, and core wording.
</artwork-caption>
```

- **Line-anchored parsing (never XML DOM):** Because `<summary>`, `<takeaways>`, and `<artwork-caption>` carry inline Markdown and raw C++ angle brackets (`<type_traits>`, `<meta>`), extract them with line-anchored regexes (`^<(wire-headline|summary|takeaways|artwork-caption)>[ \t]*\n(.*?)\n</\1>[ \t]*$`, implemented in `wg21-news/scripts/frontmatter.py:split_document`).
- **Two-stage category assignment:** `scripts/frontmatter.py` computes a deterministic first-pass `category` from target `groups` and `paper_title`; on live runs, the writer agent verifies the suggestion after reading the paper and can override via `<!-- category: <Allowed Category> -->` before `generate_mailing.py` validates against the 10-value taxonomy.
- **Backfilled corpus:** All 134 files in `wg21-news/output/2026-12/` carry both validated YAML frontmatter and all four trailing XML supplement blocks (`python scripts/backfill_frontmatter.py --mailing 2026-12 --check --require-supplement`).
- **Django model (`MonitorEditorial`):** Store `(mailing, paper_id)` unique key, `paper_title`, `paper_authors` (JSON/M2M), `groups` (JSON list), `disposition`, `category`, `wg21_url`, `canonical_url`, `headline`, `wire_headline`, `summary`, `takeaways` (JSON list of 3 strings), `artwork_caption`, `body_markdown`, `published_at`, `model`, `is_featured_lead`, `is_featured_sublead`, and `debate_rank`.
- **Review & release gating (`admin.md`):** Generated mailing editorials enter human review first (`pending_review` -> 24h approval countdown -> `queued`) and drip into the public archive at 3 to 4 articles per day at **08:00 AM `America/Los_Angeles`**, prioritizing `Committee & ISO Process` first and rotating categories across the remaining daily slots.
