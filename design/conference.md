# Conferences and Talks Track (`/conferences/`, `/talks/`)

Specification for the Conferences track, covering C++ conference pages and expositions (`/conferences/`) alongside multi-lens presentation reviews (`/talks/`). Inherits URL design, track integration, human review, 8:00 AM Pacific release scheduling, and ledger tracking from `principles.md`.

## 1. Routes and Pages

- `/conferences/` lists tracked C++ conferences (Meeting C++, CppCon, C++Now, C++ on Sea, Audio Developer Conference, C++Online, and peers) with dates, city or online format, call-for-papers status, and reviewed talk counts.
- `/conferences/<series-slug>/` redirects (`302`) a bare conference series name (such as `/conferences/cppcon/` or `/conferences/meeting-cpp/`) to its latest or upcoming edition so readers never have to guess the year.
- `/conferences/<conference-slug>/` hosts announcements, schedule previews, post-conference wrap-ups, and all reviewed talks from one annual edition (`/conferences/meeting-cpp-2026/`).
- `/talks/<talk-slug>/` serves as the canonical talk page, showing the latest published review alongside a lens switcher, video link, and transcript access.
- `/talks/<talk-slug>/<lens-slug>/` gives each reader-lens review of a talk its own permanent URL (such as `/talks/pusz-why-great-cpp-libraries-fail/national-body/` or `/talks/pusz-why-great-cpp-libraries-fail/student/`).

Talk slugs pair the speaker's surname with a concise topic phrase (`pusz-why-great-cpp-libraries-fail`) so URLs stay date-free and easy to type from memory, while exact presentation dates live in metadata.

## 2. Ingest Once, Review Through Staggered Lenses

When a talk enters the system, its reusable source bundle is saved once under `wg21-news/talks/`:

- Metadata: video URL, speaker names, conference slug, presentation date, runtime, category, and related paper IDs.
- A normalized 16:9 (1280x720) JPEG thumbnail at `talks/images/<slug>.jpg`.
- A timestamped transcript at `talks/transcripts/<slug>.md`.
- Verified external facts checking the talk's foundational claims against public repositories, compiler bug trackers, published surveys, and committee papers (`write-talk-review.md`).

Reviews are generated lazily one lens at a time (National Body, Working C++ Engineer, Student, Reddit), spaced weeks or months apart so later reviews inherit improved prompts, newer models, and fresh ecosystem context. Every review follows the constructive ethos in `write-talk-review.md`: press claims against real evidence, respect unpaid public speaking craft, and end on a positive statement grounded in a verified fact.

## 3. Thumbnail Selection

Talk thumbnails appear shrunk down inside the front-page Conference Spotlight box and directory cards, so small-size legibility governs selection:

1. Inspect the video's native high-resolution thumbnail first and use it directly whenever it reads cleanly at card width.
2. Extract raw video frames only when the native thumbnail is missing, blurry, or cluttered.
3. Rank candidates in strict order: minimal text and strong contrast when shrunk down first, speaker visible on camera second, and a concise readable title third. Dense bullet slides, directory trees, and multi-column tables fail small-card legibility.

## 4. Reader Layout and Front-Page Box

- Talk review page: shares the two-column article layout in `editorial.md`. When multiple lenses are live, a Lens Switcher bar above the headline lets readers toggle across published viewpoints. Below the byline sit the 16:9 thumbnail with `<artwork-caption>`, the three-bullet `<takeaways>` box, the editorial prose (opening with a news hook followed by one neutral viewer-journey paragraph), a collapsible transcript drawer, and the synthetic-persona colophon. The sticky Talk Docket sidebar links to the video, speaker profiles (`/people/<slug>/`), the conference page (`/conferences/<slug>/`), runtime, presentation date, and related committee papers.
- Conference Spotlight on `/`: right-rail box matching Company Spotlight (`company.md`). Any conference article or talk lens published that morning takes the slot first; on quiet days the box rotates across least-recently-featured talks and upcoming conference dispatches, displaying the 16:9 thumbnail, active lens badge, speaker and event links, one-sentence summary, and an All Conferences link to `/conferences/`.
- Wire and profile links: newly published items add Conference or Talk Review entries to The Wire and appear automatically on the speaker's `/people/<slug>/` page, the event's `/conferences/<slug>/` page, and any affiliated `/companies/<slug>/` dossier.
