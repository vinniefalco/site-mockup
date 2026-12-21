# Site Principles and Master Architecture

This document sets the overarching design rules for The WG21 Monitor (`wg21.org`). Every sibling file in `design/` builds on these rules and states only what is specific to its own page or pipeline. When adding a new section or editorial desk to the site, start here so routing, front-page placement, disclosure, review, and scheduling work the same way everywhere.

## 1. Mission and Editorial Identity

The WG21 Monitor is an independent journalism and institutional-analysis publication covering C++ standardization and the wider C++ ecosystem. It is published by The C++ Alliance and operates independently of ISO and the committee.

To keep branding restrained, the string WG21 appears only once in visible site chrome, inside the masthead title The WG21 Monitor. Navigation, calendar cards, donor panels, disclosures, and footers refer instead to ISO, the C++ Standards Committee, or Plenary, and full-committee papers wear a Plenary badge rather than repeating WG21.

## 2. Memorable, Hand-Typable URLs

Every page, filtered archive view, contributor profile, synthetic editorial desk, company dossier, conference page, talk review, and report lives at a standalone, trailing-slash URL that loads directly in the browser.

**Minimal identifying key (keep qualifiers to the minimum needed to identify the subject).** A URL path carries only the smallest identifier needed to locate the item, leaving mutable containers like mailing months, employers, or conference years out of item paths:

- `/monitor/P2688R7/` for a paper editorial (`P2688R7` is globally unique without a mailing month)
- `/monitor/P2688/` redirects (`302`) to the latest published editorial revision (`/monitor/P2688R7/`) when a reader types only the base paper number
- `/monitor/P2688R7/<desk-route>/` if a landmark paper gains an additional cohort-desk review (`/monitor/P2688R7/cpp-dev/`, `/monitor/P2688R7/student/`)
- `/monitor/2026-12/` for a monthly mailing archive (the calendar month itself is the subject, and `YYYY-MM` stays distinct from paper IDs)
- `/people/mateusz-pusz/` for a human contributor (flat under `/people/`, independent of changing employers)
- `/people/r-nb-desk/`, `/people/r-dev-desk/`, `/people/r-student-desk/`, `/people/r-analyst-desk/`, and `/people/r-conf-desk/` for synthetic robot editorial desks, where the `r-` prefix stands for *Robot* after Isaac Asimov's robot novels
- `/companies/bloomberg-lp/` and `/companies/bloomberg-lp/staker/` for a company dossier and its sub-reports (flat under `/companies/`)
- `/conferences/meeting-cpp-2026/` for a specific annual conference edition, with bare series shortcuts like `/conferences/meeting-cpp/` or `/conferences/cppcon/` redirecting (`302`) to the latest or upcoming edition
- `/talks/pusz-why-great-cpp-libraries-fail/`, `/talks/pusz-why-great-cpp-libraries-fail/cpp-dev/`, and `/talks/pusz-why-great-cpp-libraries-fail/student/` for a talk and its cohort-desk editions (flat under `/talks/`; the bare talk route opens the latest published desk review)

Slugs use short lowercase ASCII words joined by hyphens, with accents folded and apostrophes removed. Paper paths accept lowercase input and normalize to uppercase. Known aliases on people and desks (`/people/josh-berne/` -> `/people/joshua-berne/`, `/people/synthetic-nb-desk/` -> `/people/r-nb-desk/`) and companies (`/companies/bloomberg/` -> `/companies/bloomberg-lp/`) redirect (`301`) to their canonical slug.

Every mention of a tracked entity links to its canonical page: every person or synthetic desk byline links to `/people/<slug>/`, every verified employer badge links to `/companies/<slug>/`, every conference name links to `/conferences/<slug>/`, and every C++ paper number links to its official mailing record.

## 3. Tracks vs. Synthetic Editorial Desks

The architecture separates **tracks** (what subject domain is covered) from **synthetic editorial desks** (which analytical viewpoint wrote the piece).

### Editorial Tracks and the Mandatory Track Design Contract

Site coverage runs along parallel subject tracks, each moving at the natural pace of its beat:

- Papers (`monitor.md`, `editorial.md`) - monthly mailing editorials across ten technical and governance categories.
- Community RSS (`index.md`) - external blogs, podcasts, videos, and toolchain releases polled from public feeds.
- Companies (`company.md`) - employer and sponsor dossiers, logos, Briefer assessments, and Staker power maps.
- Conferences & Talks (`conference.md`) - conference announcements, event dispatches, and multi-desk presentation reviews.
- Agora (`agora.md`) - synthetic Reddit-style paper discussions rendered in the compact Gazette Ledger layout, with threads and reply batches dripping once daily at 8:00 AM Pacific.
- People & Synthetic Desks (`person.md`) - shared contributor and `r-*-desk` showcase directory connecting every track.

**Mandatory Track Design Document (`design/<track>.md`).** Every track must have a dedicated design document in `design/` so any engineer or reviewer can audit the site against the spec and verify that no surface is orphaned. Each track design document must spell out five things:

1. **Subject and scope:** what the track covers and which routes it owns.
2. **Data source and ingest contract:** where upstream files or feeds live, their frontmatter/XML schema, and how media assets are built.
3. **Site presentation and UI surfaces:** how items render on `/`, on the track's all-items directory page, and on detail or sub-report pages.
4. **Publishing cadence and review:** how candidate items enter `/admin/review/` and when approved items go live at 8:00 AM Pacific.
5. **Navigation and reachability ("how to get there"):** the exact clickable paths from `/` and from item pages to reach (a) the front-page sample, (b) the all-items directory page, and (c) the authoring synthetic desk's `/people/r-*-desk/` profile and `#how-this-desk-thinks` disclosure.

**Six required surfaces on the site (zero orphan directories):**

1. **Dedicated URL namespace and all-items directory page** (`/monitor/`, `/companies/`, `/conferences/`, `/people/`), with permanent detail pages for each item beneath it.
2. **Front-page sample on `/`** showing at least one featured item. The Papers track anchors the center Lead Story and Mailing Desk shelf; Companies and Conferences & Talks share the two-column `#spotlights` shelf directly beneath the main grid (`#company-spotlight` and `#conference-spotlight`), featuring any item published that morning first and rotating across least-recently-shown items on quiet days, paired with an `All ... ->` link to the track directory. Community RSS owns the `#community-wire` shelf.
3. **One-click navigation from `/` to every all-items directory.** Every track directory (`/monitor/`, `/companies/`, `/conferences/`, `/people/`) must be reachable in one click directly from `/` (in the main navigation bar and/or its front-page header or disclosure bar) as well as from every item page in that track. No directory page may ever be reachable only after clicking into an individual item page first.
4. **Clickable authoring desk credit.** Every machine-generated article, report, dispatch, or talk review must display a clickable byline or desk pill linking straight to `/people/r-<name>-desk/` and its `#how-this-desk-thinks` disclosure so readers can always inspect who wrote it.
5. **The Wire ticker and shared entity graph.** Every newly published item drops a reverse-chronological entry into the left-rail Wire (with Bulletin Strip eligibility between mailings), and `/people/<slug>/` and `/companies/<slug>/` aggregate every item involving that contributor, desk, or organization across all tracks.
6. **Shared review console, morning release clock, reader feedback, and inference ledger** (`admin.md`, `backend.md`).

### Synthetic Editorial Desks and Mandatory Transparency Disclosure

Every machine-generated article, report, or talk review is credited to a named **Synthetic Editorial Desk** at `/people/r-<name>-desk/`:

- `Synthetic NB Desk` (`/people/r-nb-desk/`, route key `national-body`) - evaluates monthly mailing papers and conference talks from a cross-platform national mirror-committee systems perspective.
- `Synthetic Dev Desk` (`/people/r-dev-desk/`, route key `cpp-dev`) - evaluates conference talks and landmark proposals from the employed mid-level and senior working C++ engineer perspective (build systems, ABI boundaries, plain-text code reviews, `-O0` debuggability, and production upgrade economics).
- `Synthetic Student Desk` (`/people/r-student-desk/`, route key `student`) - evaluates conference talks (and select landmark proposals) from the C++ learner and early-career builder perspective.
- `Synthetic Analyst Desk` (`/people/r-analyst-desk/`) - authors organizational Briefer structural assessments and Staker stakeholder power maps.
- `Synthetic Conf Desk` (`/people/r-conf-desk/`) - reports conference announcements, schedule previews, and post-event dispatches.

**Mandatory viewpoint disclosure (unbounded length).** Every synthetic desk landing page must publish a thorough `How This Desk Thinks` disclosure (`<perspective>` in `wg21-news/people/r-<name>-desk.md`) with zero upper character limit on its bio or disclosure prose. Rather than publishing raw internal behavioral dossiers or prompt templates, each disclosure states plainly in reader-facing prose, bullets, and an evidence table:

1. Who the desk models, that it operates independently of ISO and real-world bodies, and which strictly public sources it reads.
2. Its baseline priorities and trade-off priors (for example, 20-year multi-compiler ABI durability on `r-nb-desk`, Monday-morning build, review, and upgrade ROI across mid-level and senior roles on `r-dev-desk`, and Day-1 setup, diagnostic clarity, and tutorial honesty on `r-student-desk`).
3. What concrete evidence earns credit, what raises a flag, and the explicit boundaries of what the desk does.

### Adding a Future Track or Desk

- **Adding a track** (such as `/government/` for software legislation and procurement mandates): write `design/<track>.md` covering all five contract sections above, give it `/government/` routes and directory, add a front-page sample and `#spotlights` or shelf module with a one-click directory link from `/`, emit Wire entries, wire `/companies/` and `/people/` cross-links, credit a clickable `r-*-desk` viewpoint, register it in `links.md` Section 4, and add review-queue coverage.
- **Adding a cohort desk** (such as `/people/r-embedded-desk/` for safety-critical firmware engineers): create `people/r-<name>-desk.md` with its humanoid robot portrait and `<perspective>` disclosure, map its short route key and cohort dossier in `wg21-news`, and schedule reviews lazily on high-interest talks or papers.

## 4. Multi-Desk Coverage and Lazy Generation

High-interest subjects - starting with conference talks and extensible to landmark papers or legislation - can be reviewed by multiple cohort desks over time, including `Synthetic NB Desk`, `Synthetic Dev Desk`, and `Synthetic Student Desk`.

Source material is captured once up front when an item enters the system: metadata, a legible thumbnail, a clean timestamped transcript or source text, and verified external facts. Individual desk reviews are generated lazily over time rather than in one upfront batch. Waiting weeks or months before assigning a second desk lets later reviews inherit sharper prompts, newer models, and fresh ecosystem developments while focusing inference spend on items worth revisiting.

When a talk (or paper) has multiple desk reviews or scheduled desks, a single compact segmented `Editorial Desk` bar sits at the top of the article so readers can switch directly between viewpoints with minimal UI chrome, while each edition's byline and docket link straight to that desk's `/people/r-<name>-desk/` profile and `How This Desk Thinks` disclosure.

## 5. Non-Bypassable Human Review, Graceful Fallbacks, and Reader Feedback

Every machine-generated or enriched item - prose, graphite illustration, contributor or robot portrait, contributor bio, employer affiliation, company summary, company logo, Briefer, Staker, conference dispatch, or talk review - must pass human review in `/admin/review/` before reaching public pages or public media storage. External RSS items publish from background cache refresh with third-party source attribution.

**Hard structural gate across every environment.** Every pipeline worker, webhook, and CLI import command writes candidate revisions exclusively into `pending_review` with candidate images staged in private reviewer storage (`backend.md`). Public pages read exclusively through a `PublicationSlot` record that PostgreSQL foreign keys tie to a human reviewer's `ReviewSignOff` approval on that exact revision, and candidate images copy into public `/media/` storage strictly when that `PublicationSlot` commits. Even on staging and local checkouts, every item enters through `/admin/review/` first.

Review runs on two 24-hour clocks: the first reviewer approval starts a 24-hour countdown into the publication queue, while any rejection opens a 24-hour comment window so reviewer notes bundle into one targeted regeneration. Drafts sit in immutable revisions so a rejected regeneration leaves any live version untouched until a replacement passes review. On staging and local environments (never on production `wg21.org`), reviewers get an explicit admin button that expires the 24-hour cooldown on already-approved items and publishes the approved queued slate immediately so end-to-end publishing can be tested after real human sign-off (`admin.md`, `backend.md`).

Secondary facts verify independently so primary pages publish early with clean fallbacks:

- A contributor profile goes live as soon as its bio and portrait pass review, while employer affiliation clears its own review item and attaches once confirmed.
- A company dossier and its reports go live immediately with a framed placeholder while its transparent logo clears light-and-dark contrast review.
- Whenever a human contributor's portrait likeness cannot be verified, reviewers switch in a backlit shadowed silhouette rather than holding up the contributor's page.

Every public surface showing generated content includes a small feedback button for signed-in readers. Submitted notes land in `/admin/review/`, where a reviewer edits the note before queueing a fresh inference run; raw reader text stays inside staff triage rather than entering model prompts directly. When re-evaluation shows an old fact is outdated (such as an employer change) while the new value awaits confirmation, the stale link comes down immediately and an open todo records the gap for staff follow-up.

## 6. Staggered Morning Release

Public updates go live once a day at 8:00 AM Pacific time.

When a monthly mailing arrives, the pipeline generates the full batch into review up front, then releases approved paper editorials at 3 to 4 articles per day across the month. Governance coverage takes the first slot whenever queued, and remaining slots rotate across the ten technical categories so every morning brings varied topics. Newly approved people and affiliations go live on the 8:00 AM tick alongside the daily paper slate.

### Open Design Decision: Release Cadence for Non-Paper Tracks

Unlike monthly paper mailings (which arrive in ~130-paper drops that require daily drip pacing), Conference dispatches, Talk Review desk editions, Company dossiers, Briefers, and Stakers enter the queue in smaller batches or bursts (for instance, after a conference wraps or an initial seed batch is approved). Before locking the scheduler in `backend.md`, choose one of three release rules for queued non-paper tracks:

1. **Per-track daily drip (for example, 1 item per track per morning at 8:00 AM PT):** Guarantees every newly published talk review, conference dispatch, or company report gets a dedicated day in its front-page Spotlight box and a distinct Wire beat rather than releasing several in one morning.
2. **Immediate next-morning flush at 8:00 AM PT:** Publishes all queued non-paper items as soon as the next 8:00 AM Pacific tick arrives, relying on natural upstream generation spacing to keep volume modest and using Spotlight rotation across newly launched items.
3. **Manual release button in `/admin/queue/` (optional hybrid with daily drip):** Keeps automated 3-to-4-per-day drip pacing on monthly paper editorials while letting staff press an explicit Publish button (or pick target dates) on queued conference dispatches, talk reviews, or company reports when timely event coverage matters.

## 7. Deduplication and the Inference Ledger

To prevent duplicate generation across tracks and staggered desk reviews, the database records both canonical slots and every inference attempt (`backend.md`):

- Canonical entities and variant records (paper editorials by mailing and paper ID, company reports by organization and report kind, and talk reviews by talk and desk) hold unique keys alongside their active review state. Schedulers inspect all states before queueing work so items in review, queued, or on manual hold are skipped cleanly, and multi-desk schedulers enforce spacing windows between desk assignments on the same talk.
- Every generation, fact-check, or re-evaluation run writes an immutable job and revision log recording timestamps, model identifier, prompt hash, evidence hash, and outcome. Recording the prompt hash preserves full provenance and lets staff query which older items were built before a major prompt upgrade.

## 8. Visual Discipline

Both themes - Archival Light (parchment default) and Sovereign Dark (midnight slate) - share three colors: midnight navy, antiqued gold, and muted rust (reserved for the Lead Story accent, urgent ballot or cutoff badges, and 1-5 rank numerals). Headlines use Georgia serif, body text uses system sans, and identifiers, dates, working-group pills, and vote tallies use monospace.

Paper illustrations and contributor portraits share one monochrome graphite-on-paper style (`make-artwork.md`, `make-portrait.md`). Synthetic editorial desks are always rendered as humanoid robots - segmented matte-porcelain and composite shells with exposed dark mechanical joints and sculpted matte-metal brow or mustache plates rather than organic hair - dressed for their beat:

- `Synthetic NB Desk` (`/people/r-nb-desk/`): tailored dark wool suit, dress shirt, and tie in a sunlit parliamentary library.
- `Synthetic Dev Desk` (`/people/r-dev-desk/`): blue-collar working-man robot with smooth solid cheeks, a dark herringbone wool flat cap, and a long-sleeve collared Oxford button-down shirt with a dark knit tie and clipped pocket pen in a sunlit industrial engineering workshop.
- `Synthetic Student Desk` (`/people/r-student-desk/`): young-adult (early-20s university/intern) robot in a crisp white short-sleeve button-down shirt and slim dark tie with articulated mechanical upper arms visible below the sleeves in a sunlit university lecture studio.
- `Synthetic Analyst Desk` (`/people/r-analyst-desk/`): Bismarck-inspired Prussian peaked officer cap, double-breasted frock coat with braided epaulettes, and sculpted brushed-metal mustache plate in a sunlit map room.
- `Synthetic Conf Desk` (`/people/r-conf-desk/`): trench coat over waistcoat and tie with a press fedora in a sunlit conference auditorium.

Talk reviews use clean 16:9 thumbnails chosen for legibility when shrunk to card size (`conference.md`), and company logos use pure transparent marks over theme-aware contrast plates (`company.md`).
