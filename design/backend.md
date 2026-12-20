# Backend and Pipeline Blueprint (`wg21-website` Integration)

Implementation blueprint for adding The WG21 Monitor to the production `wg21-website` Django 5, PostgreSQL, Celery, and Jinja2 codebase on `upstream/develop`. Product and visual rules live in `principles.md` and the sibling page specs (`index.md`, `monitor.md`, `editorial.md`, `person.md`, `company.md`, `conference.md`, `admin.md`, `links.md`). This file covers database tables, state transitions, background workers, caching, storage, and security boundaries.

## 1. App Boundary and Reuse of Existing Tables

Create one self-contained Django app under `monitor/` alongside the existing site apps, reusing shared organization and mailing tables rather than duplicating them:

- Extend the existing Organization model additively with a unique slug, sector, headquarters, committee footprint, summary, transparent logo file, logo plate mode (light or dark), publication flags, and last-spotlighted timestamp so existing corporate participation and donation views keep working unchanged.
- Read Mailing, MailingImport, MailingDeadline, Meeting, Donation, and EvalDocument directly. Match the rest of `wg21-website` by storing paper IDs in lowercase in the database (`p2688r7`) and formatting uppercase (`P2688R7`) for display and canonical URLs.
- Create a dedicated review group named `wg21_monitor_review` (preserved across committee membership syncs and cleared on account anonymization), paired with a view decorator that returns HTTP 404 to unauthorized visitors.

## 2. Data Model and Inference Ledger (`monitor/models.py`)

All tables use explicit foreign keys for PostgreSQL referential integrity, share one 24-hour review queue, and store drafts as immutable revisions so public readers always see the approved live revision while regenerations run.

### Canonical Entities and Unique Variant Slots

1. Editorial: unique on lowercase `paper_id` (`p2688r7`, with indexed `base_paper_id` such as `p2688` powering `/monitor/<BASE_ID>/` latest-revision redirects and `mailing` FK powering `/monitor/<YYYY-MM>/` archives and monthly drip pacing), storing category (ten-value choices), disposition, target groups, paper URLs, curation rank, live revision pointer, monotonic revision counter, and publication timestamp. Legacy `/monitor/<YYYY-MM>/<PAPER_ID>/` requests `301` redirect to `/monitor/<PAPER_ID>/`.
2. Person: unique slug (`r-nb-desk`, `r-dev-desk`, `r-student-desk`, `r-analyst-desk`, `r-conf-desk` for synthetic robot desks), display name, kind (person, synthetic desk, or organization), alias list (powering `301` alias redirects under `/people/`), role, badge style, bio origin, optional `desk_route` key (`national-body`, `cpp-dev`, `student`), unbounded bio and mandatory `<perspective>` disclosure on synthetic desks, external links, live revision pointer, revision counter, and publication timestamp. A child PortraitReference table holds up to two private Pillow-re-encoded source photos outside public media storage for human contributors.
3. PersonAffiliation: links a Person to an Organization with role title, evidence URL and hash, lifecycle state (pending, active, superseded, tombstoned inconclusive, or human verified), live flag, and publication timestamp, enforcing one live link per person-organization pair. Tombstoning invalidated links keeps future runs from re-attaching a former employer.
4. CompanyLogo: links to an Organization with a pure transparent graphic file, contrast plate mode (light or dark), source URL, live flag, and publication timestamp.
5. CompanyReport: unique on organization and report kind (Briefer or Staker), storing headline, verdict label and style, live revision pointer, revision counter, and publication timestamp.
6. Conference: unique edition slug (`meeting-cpp-2026`), indexed `series_slug` (`meeting-cpp`, powering `/conferences/<series-slug>/` `302` redirects to the latest or upcoming edition), event name, venue or online format, start and end dates, call-for-papers and website URLs, live revision pointer (for announcements or wrap-up articles), revision counter, publication timestamp, and last-spotlighted timestamp.
7. Talk and TalkReview: Talk stores the ingest-once bundle (slug, optional Conference link, title, speaker links to Person, presentation date, duration, video URL, normalized 16:9 thumbnail, timestamped transcript, verified facts, related paper IDs, groups, and category). TalkReview is unique on talk and authoring `desk` FK to Person (`r-nb-desk`, `r-student-desk`, `r-dev-desk`, routed via short `desk_route` slugs `national-body`, `student`, `cpp-dev`) with its own live revision pointer, revision counter, publication timestamp, and last-spotlighted timestamp, letting schedulers find ungenerated desk assignments and enforce spacing windows across all states.
8. ExternalFeedItem: background RSS cache keyed by feed GUID with title, URL, author name, optional Person link, column bucket, and timestamps.

### Immutable Revisions, Review Queue, and Audit Ledger

9. ArtifactRevision: append-only snapshot holding artifact kind, revision number, structured JSON payload (prose, headline, wire headline, summary, takeaways, media path, caption, and alt text), model identifier, SHA-256 prompt hash, generation timestamp, and source job link.
10. ReviewItem: single 24-hour review state machine using a PostgreSQL check constraint ensuring exactly one target foreign key is set across editorial, person, affiliation, organization, company logo, company report, conference, or talk review. Tracks candidate revision, state (pending review, approved countdown, rejected collecting, regenerating, queued, published, withheld, or superseded), optimistic version counter, and window timestamps.
11. ReviewSignOff and ReviewComment: append-only reviewer decisions and batched regeneration notes with protected user foreign keys.
12. InferenceFeedback: signed-in reader notes holding submitter, page path, element key, target reference, display-only raw text, reviewer-edited context text, triage status, and triaging reviewer. Only reviewer-edited context text ever enters a model prompt.
13. InferenceJob: append-only, idempotent worker ledger recording job type, unique idempotency key, target and variant identifiers, base revision fencing token, curated context, SHA-256 prompt hash, input evidence hash, status, token usage, outcome summary, attempt count, and run timestamps.
14. MissingDataTodo: open gaps surfaced in `/admin/review/` (missing employer, ambiguous identity, missing logo, missing company report), deduplicated by a partial unique constraint while open.
15. PublicationBatch and PublicationSlot: one batch row per `America/Los_Angeles` calendar date, linking ordered publication slots alongside that morning's Company Spotlight and Conference Spotlight selections.

## 3. Atomic State Transitions and Three-Phase Workers

Every ReviewItem state change executes one conditional SQL update checking primary key, current state, and version while incrementing version so concurrent reviewers and periodic tasks serialize cleanly:

- Pending review moves to approved countdown, rejected collecting, or withheld.
- Approved countdown moves to queued, rejected collecting, or withheld.
- Rejected collecting moves to regenerating, approved countdown, or withheld.
- Regenerating moves to superseded once the replacement draft opens in pending review.
- Queued moves to published, rejected collecting, or withheld.
- Withheld moves back to pending review or to superseded.

Workers on the dedicated inference Celery queue run in three short steps so database transactions stay free of external network calls:

1. Short transaction creating the InferenceJob with its idempotency key and base revision number, dispatching the worker after commit.
2. External inference or research run with bounded timeouts, strict output validation, and curated inputs only.
3. Short fenced transaction committing the new ArtifactRevision and ReviewItem only when the entity's latest revision number still matches the base revision number, marking stale completions superseded.

On employer-change checks, confirmed moves open a pending PersonAffiliation (and trigger company enrichment when the organization is new); inconclusive checks immediately tombstone the stale affiliation, purge affected page caches, and open one MissingDataTodo until new evidence or a reviewer hint arrives.

## 4. UTC Interval Scheduling for 8:00 AM Pacific Releases

Keep Celery in UTC and run three short interval tasks rather than local-timezone cron rules, avoiding daylight-saving misfires and missed ticks during deploys:

- Window advance tick (every 5 minutes): moves expired approval countdowns to queued, bundles reviewer notes on expired rejection windows into one regeneration job, and marks stalled jobs failed.
- Morning publish tick (every 5 minutes): converts current UTC time to `America/Los_Angeles`. Once local time reaches 08:00, atomically claims today's PublicationBatch via unique constraint. Within one transaction, selects 3 to 4 queued mailing editorials (governance first, then least-recently-published distinct categories), publishes all queued people, affiliations, companies, logos, Briefers, Stakers, conference articles, and talk-review desk editions, picks today's Company Spotlight and Conference Spotlight items (new launches first, otherwise oldest spotlight timestamp), and purges the edge cache on commit.
- Feed poll tick (every 20 minutes): refreshes external RSS feeds using ETag and Last-Modified headers into ExternalFeedItem.

## 5. Caching, Private Media, Routing, and Tests

- Edge caching: decorate public routes (`/`, `/monitor/...`, `/people/...`, `/companies/...`, `/conferences/...`, `/talks/...`) with `@public_page`. Render feedback buttons and CSRF forms strictly for authenticated requests so anonymous responses stay cookie-free for Cloudflare caching; mark `/admin/...` and feedback POST endpoints `@never_cache`.
- Private portrait references: store PortraitReference images outside public media roots with EXIF stripped via Pillow, and serve `/admin/review/portrait-ref/<uuid>/` to authorized reviewers via internal nginx `X-Accel-Redirect` headers with private no-store caching.
- URL mounting: mount `/monitor/`, `/people/`, `/companies/`, `/conferences/`, `/talks/`, and `/admin/` above `wg21_links.urls` in `config/urls.py`, and add all six prefixes to the link-collision test suite.
- Templates and tests: render Jinja2 templates under `templates/monitor/` with sanitized Markdown so C++ angle brackets (`<type_traits>`) escape safely as text, covered by unit tests for state transitions, daylight-saving publish boundaries, feedback and todo flows, anonymous cache headers, and private media authorization.
