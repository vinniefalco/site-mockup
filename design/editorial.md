# Editorial Detail Page Engineering Spec (`/monitor/<YYYY-MM>/<PAPER_ID>/`)

Engineering specification for the permanent **Editorial Detail** interior page (`/monitor/<YYYY-MM>/<PAPER_ID>/`), reached by clicking any editorial headline across `/` (Bulletin Strip, The Wire, Lead Story, Sub-leads, Most Debated, Mailing Desk), `/monitor/`, or `/people/<slug>/`. Shares the global masthead, navigation, 3-color palette, and `wg21.org` WG pill system defined in `index.md`.

---

## 1. Route & Purpose

- **`/monitor/<YYYY-MM>/<PAPER_ID>/`** - Permanent, independent, shareable, crawlable URL for each editorial, rendering the full synthetic National Body editorial from `wg21-news/output/<YYYY-MM>/<PAPER_ID>.md` alongside structured committee metadata from the YAML frontmatter. (Deep-linking requirement: never hide editorials behind single-page-app `display: none` state or modals.)
- Replaces a cramped modal/drawer for full 800-1,200-word editorials so readers get broadsheet line lengths (`72ch`), clear attribution, and direct links to both `wg21.org` and `open-std.org`.

---

## 2. Page Layout

### Top Action Bar (`.editorial-topbar`)

- **Left navigation buttons (`.btn-nav`):** `<- Home` (`/`) and `Editorials` (`/monitor/`).
- **Right source links:** `open-std.org Source ↗` (`canonical_url` from frontmatter, when present) and gold `Paper <ID> on wg21.org ↗` CTA (`wg21_url`, `.btn-gold`).

### Two-Column Grid (`.editorial-layout`)

Desktop grid is `minmax(0, 1fr) 315px` (`24px` gap), collapsing to 1 column at `<=960px`:

1. **Left Column - Editorial Article (`.editorial-article`):**
   - **Metadata row:** `Synthetic Editorial` pill (`pill-ai`), all target WG pills from `groups` (`pill-ewg`, `pill-lewg`, `pill-cwg`, `pill-lwg`, `pill-sg` for `SG*`, `Plenary` in `pill-wg21`), Disposition pill (`Adopted YYYY-MM` or `In Review`), linked Paper ID (`/mailing/<YYYY-MM>/<PAPER_ID>/`), and top-right clickable Category link (`/monitor/?category=<slug>`).
   - **Headline (`.editorial-title`):** `25-33px` Georgia serif (`font-weight: 600`, `line-height: 1.22`), sourced from line 1 `# {Title}` of the Markdown body.
   - **Byline strip (`.editorial-byline`):** `By Synthetic NB Desk` (clickable to `/people/synthetic-nb-desk/`), `Published <published_at>`, and `Paper authors:` with every individual author from `paper_authors` linked to `/people/<slug>/`.
   - **Lead Artwork (optional `.hero-media`):** When a featured mailing artwork asset exists for the paper (such as `assets/artwork/p2688r7-artwork.jpg`), display the uncropped 16:9 graphite illustration in its recessed gold-bordered frame with its caption bar populated from `<artwork-caption>` (rendered as inline Markdown with linked authors and paper IDs).
   - **Key Takeaways Box (`.hero-bullets`):** Recessed 3-bullet docket summary rendered from the paper's `<takeaways>` XML block (`- **Label:** Sentence.`), placed directly above `.editorial-prose`.
   - **Rendered Markdown prose (`.editorial-prose`, proportional 2:3 measure `min(100%, calc(66.6667% + 12.5rem))` centered symmetrically inside `.editorial-article` alongside title, byline, artwork, and takeaways - filling 100% up to `37.5rem`/`600px`, then granting 2px of prose width for every 3px of extra card width):**
     - Body paragraphs at `16px`, `line-height: 1.72`.
     - Standalone bold lead-in paragraphs (`**...**`) styled as `.lead-in` (`color: var(--text); font-weight: 600; margin-top: 22px;`).
     - Inline code chips (`` `...` ``) styled in monospace with recessed `--surface-alt` background and hairline border.
     - Bullet lists (`- `) rendered in a recessed callout box (`background: var(--surface-alt); border: 1px solid var(--border);`).
     - Closing `<hr class="editorial-hr">` attached at render time by the site builder, followed by the standardized italic synthetic-persona disclaimer and `<published_at> - <model>` colophon sourced from YAML frontmatter (`.editorial-colophon`).

2. **Right Column - Paper Docket Sidebar (`.editorial-docket`, sticky `top: 96px`):**
   - **Panel head:** `Paper Docket` + linked `<PAPER_ID> ↗`.
   - **Official Title:** `paper_title` from YAML frontmatter.
   - **Authors:** Individually linked `paper_authors` (`/people/<slug>/`).
   - **Subgroup(s):** `groups` rendered as `wg21.org` pills.
   - **Category:** Clickable category link (`/monitor/?category=<slug>`).
   - **Disposition & Mailing:** Disposition pill + mailing month pill.
   - **Editorial Desk:** Clickable `Synthetic NB Desk` link + monospace `model` slug.
   - **Primary Record:** Direct external links to `wg21_url` (`wg21.org Paper Page ↗`) and `canonical_url` (`open-std.org Source ↗`).

---

## 3. Data & Security Notes

- **Source data:** Directly reads `MonitorEditorial` rows parsed from `wg21-news/output/<YYYY-MM>/<P####R#>.md` (schema in `monitor.md`).
- **Safe HTML rendering:** Render Markdown server-side (using an allowlisted Markdown renderer + HTML sanitizer, or escaped inline formatting) so raw angle brackets in C++ template examples (`std::optional<T>`, `<type_traits>`) render safely as text rather than DOM tags.
- **Inference feedback triggers:** Inference-derived sections (editorial prose, `<takeaways>`, `<artwork-caption>`) carry a small `.feedback-trigger` button for signed-in users opening the in-page `InferenceFeedback` modal (`admin.md`).
