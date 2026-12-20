# Site Principles and Master Architecture

This document sets the overarching design rules for The WG21 Monitor (`wg21.org`). Every sibling file in `design/` builds on these rules and states only what is specific to its own page or pipeline. When adding a new section or domain to the site, start here so routing, front-page placement, review, and scheduling work the same way everywhere.

## 1. Mission and Editorial Identity

The WG21 Monitor is an independent journalism and institutional-analysis publication covering C++ standardization and the wider C++ ecosystem. It is published by The C++ Alliance and operates independently of ISO and the committee.

To keep branding restrained, the string WG21 appears only once in visible site chrome, inside the masthead title The WG21 Monitor. Navigation, calendar cards, donor panels, disclosures, and footers refer instead to ISO, the C++ Standards Committee, or Plenary, and full-committee papers wear a Plenary badge rather than repeating WG21.

## 2. Memorable, Hand-Typable URLs

Every page, filtered archive view, contributor profile, company dossier, conference page, talk review, lens variant, and report lives at a standalone, trailing-slash URL that loads directly in the browser.

**Minimal identifying key (never force a reader to memorize extra qualifiers).** A URL path carries only the smallest identifier needed to locate the subject. Never embed a date, mailing month, employer, conference edition, or other mutable/forgettable parent container in an item's path when the item already has its own unique handle:

- `/monitor/P2688R7/` for a paper editorial (not `/monitor/2026-12/P2688R7/` - nobody remembers which month a paper shipped, and `P2688R7` is globally unique)
- `/monitor/P2688/` redirects (`302`) to the latest published editorial revision (`/monitor/P2688R7/`) when a reader remembers only the base paper number
- `/monitor/P2688R7/<lens-slug>/` if a landmark paper later gains multiple reader lenses
- `/monitor/2026-12/` for a monthly mailing archive (the calendar month itself is the subject, and `YYYY-MM` never collides with paper IDs)
- `/people/mateusz-pusz/` for a contributor or synthetic desk (flat under `/people/`, never nested under an employer that can change)
- `/companies/bloomberg-lp/` and `/companies/bloomberg-lp/staker/` for a company dossier and its sub-reports (flat under `/companies/`, never nested under a sector)
- `/conferences/meeting-cpp-2026/` for a specific annual conference edition, with bare series shortcuts like `/conferences/meeting-cpp/` or `/conferences/cppcon/` redirecting (`302`) to the latest or upcoming edition so readers never have to guess the year
- `/talks/pusz-why-great-cpp-libraries-fail/` and `/talks/pusz-why-great-cpp-libraries-fail/student/` for a talk and its lens variants (flat under `/talks/`, never nested under a conference edition or year; the bare talk route opens the default/latest published lens)

Slugs use short lowercase ASCII words joined by hyphens, with accents folded and apostrophes removed. Paper paths accept lowercase input and normalize to uppercase. Known aliases on people (`/people/josh-berne/` -> `/people/joshua-berne/`) and companies (`/companies/bloomberg/` -> `/companies/bloomberg-lp/`) redirect (`301`) to their canonical slug rather than returning 404.

Every mention of a tracked entity links to its canonical page: every person or editorial desk byline links to `/people/<slug>/`, every verified employer badge links to `/companies/<slug>/`, every conference name links to `/conferences/<slug>/`, and every C++ paper number links to its official mailing record.

## 3. Tracks

Site coverage runs along parallel tracks, each following one beat of the C++ world at its natural pace:

- Papers (`monitor.md`, `editorial.md`) - monthly mailing editorials across ten technical and governance categories.
- Community RSS (`index.md`) - external blogs, podcasts, videos, and toolchain releases polled from public feeds.
- Companies (`company.md`) - employer and sponsor dossiers, logos, Briefer assessments, and Staker power maps.
- Conferences (`conference.md`) - conference announcements, event expositions, and multi-lens presentation reviews.

Every editorial track plugs into the same five places on the site:

1. Its own URL namespace and directory page (`/monitor/`, `/companies/`, `/conferences/`), with permanent detail pages for each item and sub-report beneath it.
2. A front-page box. The Papers track anchors the center Lead Story and Mailing Desk; every other editorial track owns a Spotlight box in the right rail that features any item published that morning first and rotates across least-recently-shown items and sub-modes on quiet days, paired with an All link to its directory.
3. The Wire ticker (plus top Bulletin Strip eligibility between mailings). Every newly published track item drops a reverse-chronological entry into the left-rail Wire with a clear track label and internal link, turning directory additions and deep reports into news.
4. Shared People and Company profiles. Whenever a track item involves a contributor or organization, `/people/<slug>/` and `/companies/<slug>/` list it automatically so all tracks form one connected graph.
5. Dedicated synthetic robot persona. Every AI-generated editorial track owns its own synthetic desk profile (`/people/<desk-slug>/`) for bylines, disclosure, and track aggregation:
   - Papers track: `Synthetic NB Desk` (`/people/synthetic-nb-desk/`)
   - Companies track (Briefer & Staker): `Synthetic Analyst Desk` (`/people/synthetic-analyst-desk/`)
   - Conferences & Talks track: `Synthetic Conf Desk` (`/people/synthetic-conf-desk/`)
6. The shared review console, morning release clock, feedback loop, and inference ledger (`admin.md`, `backend.md`).

### Adding a Future Track Without Guesswork

Suppose we add a Government track covering software legislation, procurement rules, and memory-safety mandates. The five track rules settle the design immediately:

- Give it `/government/` for the directory and hand-typable item routes like `/government/eu-cyber-resilience-act/` (with optional sub-reports such as `/government/eu-cyber-resilience-act/impact/`).
- Place a Government Spotlight box in the front-page rail that highlights newly released analyses on launch morning and rotates across active bills and impact briefs on quiet days.
- Emit Government items into The Wire as new analyses clear review.
- Link sponsors, agencies, and affected C++ organizations so relevant `/companies/<slug>/` and `/people/<slug>/` profiles list those policy briefs automatically.
- Register the new entity and report records in the review queue and inference ledger so they ship on the standard morning schedule.

## 4. Multi-Lens Coverage and Lazy Generation

High-interest subjects - starting with conference talks and extensible to landmark papers or legislation - can be reviewed through multiple reader lenses over time, such as a National Body delegate, a working C++ engineer, a student, or a Reddit reader.

Source material is captured once up front when an item enters the system: metadata, a legible thumbnail, a clean transcript or source text, and verified external facts. Individual lens reviews are generated lazily over time rather than all in one upfront batch. Waiting two or three months before generating a second lens lets later reviews inherit sharper prompts, stronger models, and fresh ecosystem developments while focusing inference spend on items worth revisiting.

Once a subject has more than one published lens review, its page shows a lens switcher near the top so readers can flip between viewpoints and compare how different cohorts see the same material.

## 5. Human Review, Graceful Fallbacks, and Reader Feedback

Every machine-generated item - prose, graphite illustration, contributor portrait, company logo, employer link, conference article, or talk review - clears human review in `/admin/review/` before going public. External RSS items publish directly from background cache refresh with third-party attribution.

Review runs on two 24-hour clocks: the first reviewer approval starts a 24-hour countdown into the publication queue, while any rejection opens a 24-hour comment window so reviewer notes bundle into one targeted regeneration. Drafts sit in immutable revisions so a rejected regeneration leaves any live version untouched until a replacement passes review.

Secondary facts verify independently so primary pages publish early with clean fallbacks:

- A contributor profile goes live as soon as its bio and portrait pass review, while employer affiliation clears its own review item and attaches once confirmed.
- A company dossier and its reports go live immediately with a serif monogram frame while its transparent logo clears light-and-dark contrast review.
- If a portrait likeness fails verification, reviewers swap in a backlit shadowed silhouette rather than holding up the contributor's page.

Every public surface showing generated content includes a small feedback button for signed-in readers. Submitted notes land in `/admin/review/`, where a reviewer edits the note before queueing a fresh inference run; raw reader text stays out of model prompts. When re-evaluation shows an old fact is outdated (such as an employer change) while the new value remains unconfirmed, the stale link comes down immediately and an open todo records the gap for staff follow-up.

## 6. Staggered Morning Release

Public updates go live once a day at 8:00 AM Pacific time.

When a monthly mailing arrives, the pipeline generates the full batch into review up front, then releases approved paper editorials at 3 to 4 articles per day across the month. Governance coverage takes the first slot whenever queued, and remaining slots rotate across the ten technical categories so every morning brings varied topics. Newly approved people, companies, Briefers, Stakers, conference articles, and staggered talk-review lenses go live on the same 8:00 AM tick alongside the daily paper slate and claim their track's Spotlight box for that day.

## 7. Deduplication and the Inference Ledger

To prevent duplicate generation across tracks and staggered lenses, the database records both canonical slots and every inference attempt (`backend.md`):

- Canonical entities and variant records (paper editorials by mailing and paper ID, company reports by organization and report kind, and talk reviews by talk and lens) hold unique keys alongside their active review state. Schedulers inspect all states before queueing work so items in review, queued, or on manual hold are skipped cleanly, and lens schedulers can enforce spacing windows between lenses on the same talk.
- Every generation, fact-check, or re-evaluation run writes an immutable job and revision log recording timestamps, model identifier, prompt hash, evidence hash, and outcome. Recording the prompt hash preserves full provenance and lets staff query which older items were built before a major prompt upgrade.

## 8. Visual Discipline

Both themes - Archival Light (parchment default) and Sovereign Dark (midnight slate) - share three colors: midnight navy, antiqued gold, and muted rust (reserved for the Lead Story accent, urgent ballot or cutoff badges, and 1-5 rank numerals). Headlines use Georgia serif, body text uses system sans, and identifiers, dates, working-group pills, and vote tallies use monospace.

Paper illustrations and contributor portraits share one monochrome graphite-on-paper style (`make-artwork.md`, `make-portrait.md`). Synthetic track personas are always rendered as humanoid robots - segmented matte-plastic and porcelain shells with exposed dark metal joints, never organic hair or real facial hair (any hair or mustache silhouette is rendered as a sculpted shaded metal plate), dressed in formal attire tailored to their beat (tailored suit for `Synthetic NB Desk`, Bismarck-inspired Prussian peaked officer cap and double-breasted frock coat for `Synthetic Analyst Desk`, and trench coat with press fedora for `Synthetic Conf Desk`). Talk reviews use clean 16:9 thumbnails chosen for legibility when shrunk to card size (`conference.md`), and company logos use pure transparent marks over theme-aware contrast plates (`company.md`).
