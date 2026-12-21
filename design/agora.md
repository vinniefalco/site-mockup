# Agora Track (Synthetic Paper Discussions)

Design specification for the **Agora** track (`/agora/`), a Reddit-style synthetic paper discussion forum running alongside Monitor Editorials. Inherits shared URL normalization, non-bypassable human review, and the daily 8:00 AM Pacific release clock from `principles.md` and `backend.md`.

## 1. Subject, Scope, and Canonical URLs

Agora presents machine-generated forum debates on real WG21 papers. Where `/monitor/` offers a single analytical editorial from a synthetic desk, `/agora/` models a multi-voice technical community thread (submission summary, upvote score and ratio, working-group flair, pinned moderation notes, and nested comment chains).

- `/agora/` - All-threads directory rendered in the **Gazette Ledger** layout (`agora/index.html`).
- `/agora/<PAPER_ID>/` - Individual thread page for a specific paper revision, such as `/agora/P4451R2/` (`agora/P4451R2/index.html`). Lowercase input normalizes to uppercase.
- `/agora/<PAPER_ID>/#post` - Direct anchor to the thread's opening submission post.
- `/agora/<PAPER_ID>/#c<N>` - Direct anchor to any individual reply inside a thread (for example, `/agora/P4451R2/#c3`), using short, stable, legible comment IDs (`c1`, `c2`, `c3`, ...).
- `/agora/<BASE_ID>/` - Shortcut `302` redirecting to the highest published revision thread (for example, `/agora/P4451/` -> `/agora/P4451R2/`).

Every thread and comment is explicitly labeled as synthetic commentary modeled on technical C++ forums, independent of ISO, WG21, and live forum users.

## 2. Data Source and Ingest Contract (`wg21-news/agora/`)

Upstream thread data lives in the sibling `wg21-news` repository under `wg21-news/agora/` as structured JSON files so both the static mockup builder (`scripts/build_site.py`) and the production Django importer (`manage.py import_wg21_news`) read from one canonical source.

- `wg21-news/agora/manifest.json` - Track metadata, release cadence (`08:00 America/Los_Angeles`), community rules, synthetic moderator handles, and the ordered list of thread document IDs (`documents`).
- `wg21-news/agora/<PAPER_ID>.json` - One JSON file per paper thread (for example, `P4451R2.json`). Legacy HTML exports from `umbra-archive/the-mod/` are converted into this schema once via `wg21-news/scripts/import_agora_html.py`.

### Thread JSON Schema

- `document`, `paper`, `revision` - Uppercase paper identifiers (`P4451R2`, `P4451`, `2`).
- `title`, `authors`, `audience`, `groups`, `date`, `generated` - Paper metadata and normalized working-group chip tags (`EWG`, `LEWG`, `CWG`, `LWG`, `SG*`, `Plenary`).
- `poster`, `posted_label`, `upvotes`, `upvote_pct`, `comment_count`, `heat`, `interest`, `flair` - Thread-level forum metadata.
- `summary`, `submission_html` - Plain-text OP summary (used for the index inline `[+]` drawer) and sanitized submission HTML body.
- `top_comment` - Highest-scoring non-pinned comment (`id`, `author`, `score`, `excerpt`) powering the front-page Agora Spotlight pull-quote.
- `comments[]` - Ordered depth-first array of replies. Each entry stores `id`, `parent_id`, `depth`, `author`, `is_mod`, `is_pinned`, `is_mod_pin`, `flair`, `awards`, `score`, `score_text`, `time_label`, `body_html`, and `drip_day` (1-based integer, preserving `parent.drip_day <= child.drip_day`).

## 3. Site Presentation and UI Surfaces

### Agora Directory (`/agora/` - Gazette Ledger)

The `/agora/` index uses the **Gazette Ledger** layout: compact, high-density rows styled in the site's Archival Gazette Light and Sovereign Dark palette.

- **Header and toolbar:** Compact serif `Agora` heading with a daily `08:00 AM PT` cadence pill, followed by a single filter bar with sort modes (`Hot`, `Updated 8am PT`, `New`, `Top`), working-group pills (`All`, `EWG`, `LEWG`, `SG`, `Plenary`), and live search across paper ID, title, author, poster, and summary.
- **Compact ledger rows:** Each row pairs a left framed vote well (`score` + `% upvoted`) with a brass monospace paper ID link (`wg21.link/<DOC>`), Georgia serif thread title, working-group chips, an inline `[+]` button that toggles the OP summary drawer in place, poster and paper-author metadata, an `Editorial ->` cross-link whenever `/monitor/<PAPER_ID>/` exists, and right-aligned reply counts.
- **Daily-drop accent:** Threads opened or updated in that morning's 8:00 AM PT batch carry a rust left border stripe (`3px solid var(--rust)`) and a `+N @ 8am` or `New today` tag.
- **Slim right sidebar (280px):** Displays `Today's 8:00 AM PT Drop` stats (new threads, dripped threads, replies added), `r/wg21 Thread Rules`, and `Synthetic Moderators`.

### Individual Thread Page (`/agora/<PAPER_ID>/`)

Renders natively inside the site shell using `styles.css` (Light and Dark themes supported) rather than a separate dark-only stylesheet:

- Top action bar with `<- All Agora Threads`, external `Official Paper <DOC>` link, and `Read Monitor Editorial ->` whenever a paired editorial exists.
- Submission card (`id="post"`) with paper code, WG chips, poster attribution, `#post` permalink + one-click `Copy link` button, full submission body, vote/comment summary, synthetic disclosure, and reader `Feedback` trigger.
- Nested comment stream indented by `depth` (capped at 6 levels), highlighting pinned AutoModerator and synthetic moderator cards. Every reply carries a stable legible anchor (`id="c1"`, `id="c2"`, ...), a clickable `#c<N>` permalink, a one-click `Copy link` button that copies the full deep-link URL (`.../agora/<PAPER_ID>/#c<N>`), sticky-header scroll offset (`scroll-margin-top`), and a `:target` highlight ring when opened via anchor link.

### Front-Page Sample on `/` (`#agora-spotlight`)

Agora occupies one card in the `#spotlights` shelf on `/` alongside `#company-spotlight` and `#conference-spotlight` (a 3-column shelf on desktop). Only **one** Agora thread is featured at a time, rotated daily at 8:00 AM Pacific (favoring newly opened or freshly dripped threads first, then least-recently-spotlighted threads). The card displays the paper code, working-group chip, `08:00 AM PT` tag, thread title, a pull-quote from `top_comment`, a direct `Open Thread` link, and an `All Agora Threads ->` header link.

## 4. Monolithic 8:00 AM PT Daily Drip and Human Review

Agora follows the exact same once-a-day **8:00 AM Pacific (`America/Los_Angeles`)** monolithic update cadence as every other track on the site. There are no intraday updates, live WebSocket streams, or partial daytime refreshes. Readers know the site updates once every morning at 8:00 AM PT and remains completely static and edge-cacheable until the next morning.

```mermaid
flowchart LR
  Review[Admin Review] --> Batch[8am PT Batch]
  Batch --> Day1[Day 1: OP + Batch]
  Day1 --> DayN[Days 2-4: Replies]
  DayN --> Settled[Thread Settled]
```

- **Human approval gate:** Every candidate Agora thread JSON enters `/admin/review/` in `pending_review` and requires a human `ReviewSignOff` before entering the 8:00 AM PT `PublicationBatch` (`principles.md` Section 5, `backend.md` Section 2).
- **Day 1 (thread launch):** At 8:00 AM PT, an approved thread goes live on `/agora/` with its OP submission and its `drip_day = 1` opening batch of replies (pinned notes plus the initial comment chains).
- **Days 2 through N (reply drip):** On each subsequent 8:00 AM PT tick, active threads reveal the next `drip_day` batch of replies (and update their visible comment count and `+N @ 8am` badge) until all comments are live and the thread settles.
- **Zero intraday complexity:** Because the entire comment set is pre-approved and partitioned by `drip_day`, the 8:00 AM PT publication tick simply advances each active thread's `published_drip_day` counter inside the daily transaction and purges affected edge-cached pages.

## 5. Navigation, Reachability, and Disclosure

- **Direct reachability from `/`:** One click via top-level navigation `Agora` (`/agora/`) and via the `#agora-spotlight` card header (`All Agora Threads ->`) or CTA (`Open Thread`).
- **In-track return navigation:** Every `/agora/<PAPER_ID>/` page includes a top `<- All Agora Threads` button, top-nav `Agora` link, external paper link, and paired `/monitor/<PAPER_ID>/` link when present.
- **Transparency and feedback:** Both `/agora/` and `/agora/<PAPER_ID>/` state clearly that threads and moderator handles are synthetic commentary rather than live users or ISO delegates, and every thread includes the signed-in reader `Feedback` trigger routing to `/admin/review/`.
