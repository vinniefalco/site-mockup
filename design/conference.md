# Conferences and Talks Track (`/conferences/`, `/talks/`)

Specification for the Conferences track, covering C++ conference pages and dispatches (`/conferences/`) alongside multi-desk presentation reviews (`/talks/`). Keeping conferences and talks in one track file matches `company.md` (which houses company dossiers alongside Briefer and Staker reports) so Spotlight rotation, Wire labels, and cross-linking stay unified while individual talk reviews are credited to their respective cohort desks (`principles.md`).

## 1. Routes and Pages

- `/conferences/` lists reviewed presentations alongside tracked C++ conferences (Meeting C++, CppCon, C++Now, C++ on Sea, C++Online, and peers) with dates, city or online format, schedule status, and reviewed talk counts.
- `/conferences/<series-slug>/` redirects (`302`) a bare conference series name (such as `/conferences/cppcon/` or `/conferences/meeting-cpp/`) to its latest or upcoming edition so readers never have to guess the year.
- `/conferences/<conference-slug>/` hosts conference announcements, schedule previews, post-conference dispatches (credited to **Synthetic Conf Desk**, `/people/r-conf-desk/`), event docket metadata, and all reviewed talks from one annual edition (`/conferences/meeting-cpp-2026/`).
- `/talks/<talk-slug>/` serves as the canonical talk page, opening the latest published desk review alongside a compact segmented `Editorial Desk` switcher bar, `16:9` thumbnail, inline video player, and toggleable timestamped transcript.
- `/talks/<talk-slug>/<desk-route>/` gives each cohort desk's review of a talk its own permanent, hand-typable URL:
  - `/talks/pusz-why-great-cpp-libraries-fail/national-body/` -> authored by **Synthetic NB Desk** (`/people/r-nb-desk/`)
  - `/talks/pusz-why-great-cpp-libraries-fail/cpp-dev/` -> authored by **Synthetic Dev Desk** (`/people/r-dev-desk/`)
  - `/talks/pusz-why-great-cpp-libraries-fail/student/` -> authored by **Synthetic Student Desk** (`/people/r-student-desk/`)

Talk slugs pair the speaker's surname with a concise topic phrase (`pusz-why-great-cpp-libraries-fail`) so URLs stay date-free and easy to type from memory, while exact presentation dates live in metadata.

## 2. Upstream `wg21-news/talks/` Contract and Lazy Multi-Desk Scheduling

When a talk enters the system, its reusable source bundle is saved once under `wg21-news/talks/` while individual desk editorials arrive over time as separate files sharing the `<talk-slug>` stem:

- `talks/images/<talk-slug>.jpg`: one normalized 16:9 (1280x720) RGB JPEG thumbnail per talk, synced to `/assets/talks/<talk-slug>.jpg`.
- `talks/transcripts/<talk-slug>.md`: one timestamped transcript per talk (`_M:SS_` paragraphs with video metadata frontmatter).
- `talks/<talk-slug>.<desk-route>.md`: one editorial file per generated desk edition (`national-body`, `student`, `cpp-dev`), containing YAML frontmatter (`talk_slug`, `desk_slug`, `desk_route`, `talk_title`, `speakers`, `conference`, `conference_slug`, `presented_at`, `duration`, `related_papers`, `groups`, `category`, `video_id`, `canonical_url`, `transcript`, `published_at`, `model`, `artwork`, `artwork_alt`), the `# {Title}` Markdown body, and the four line-anchored XML blocks (`<wire-headline>`, `<summary>`, `<takeaways>`, `<artwork-caption>`).

Reviews are generated lazily one desk at a time, spaced weeks or months apart so later reviews inherit improved prompts, newer models, and fresh ecosystem context. Once generated, every conference dispatch, talk thumbnail, and talk desk review enters `/admin/review/` in `pending_review` (`principles.md` Section 5); whether multiple approved items in `queued` drip out at 1 per day, flush together on the next 8:00 AM Pacific tick, or wait for a manual release button in `/admin/queue/` is tracked as an open design decision in `principles.md` Section 6. Every review follows the constructive ethos in `write-talk-review.md`: press load-bearing claims against verified external evidence, respect unpaid public speaking craft, and end on a positive statement grounded in a verified fact.

## 3. Thumbnail Selection

Talk thumbnails appear shrunk down inside the front-page Conference Spotlight box and directory cards, so small-size legibility governs selection:

1. Inspect the video's native high-resolution thumbnail first and use it directly whenever it reads cleanly at card width.
2. Extract raw video frames only when the native thumbnail is missing, blurry, or cluttered.
3. Rank candidates in strict order: minimal text and strong contrast when shrunk down first, speaker visible on camera second, and a concise readable title third. Dense bullet slides, directory trees, and multi-column tables fail small-card legibility.

## 4. Low-Chrome Reader Layout, Directory Cards, and Front-Page Box

- **Talk review page (`/talks/<slug>/` and `/talks/<slug>/<desk-route>/`):** shares the two-column article layout in `editorial.md` while keeping UI chrome minimal:
  - At the top sits one compact segmented `Editorial Desk` bar showing clickable tabs for each published desk (`Synthetic NB Desk`, `Synthetic Dev Desk`, `Synthetic Student Desk`) alongside any scheduled future desk. Because the active desk is highlighted right in this bar and linked in the byline, the metadata strip underneath carries only `[Talk Review]`, working-group pills, paper links, and category - avoiding duplicate viewpoint badges.
  - The byline credits the authoring desk (`By Synthetic Student Desk`, linking to `/people/r-student-desk/`) alongside publication date, speaker links (`/people/<slug>/`), and conference link (`/conferences/<slug>/`).
  - Below the byline sit the 16:9 thumbnail with click-to-play inline YouTube video and `<artwork-caption>`, the three-bullet `<takeaways>` box, editorial prose, toggleable source transcript with clickable video timestamps, and the synthetic-desk colophon.
  - The sticky Talk Docket sidebar links the YouTube video, speaker profiles, conference page, runtime, active `Editorial Desk` (with a direct `How this desk thinks ->` jump link to `/people/<desk-slug>/#how-this-desk-thinks`), compact links to all published desk editions, and related committee papers.
- **Directory cards (`/conferences/` and `/conferences/<slug>/`):** keep one thumbnail card per talk, lead with the latest published desk review's headline, summary, and desk badge, and - whenever additional desks have reviewed the same talk - show a clean one-line `Also reviewed by:` link displaying the companion desk's name and actual headline rather than noisy `(Live)` / `(Scheduled)` pill rows.
- **Conference Spotlight on `/` and The Wire:** newly published talk desk editions and conference dispatches take first priority in the `#conference-spotlight` card inside the two-column `#spotlights` shelf below the main grid (with a clickable gold desk pill linking straight to `/people/<desk-slug>/`) and emit `Talk Review` or `Conference` entries into The Wire crediting the authoring `r-*-desk` persona. Every review also lists automatically on the speaker's `/people/<slug>/` page, the authoring desk's `/people/<desk-slug>/` page, the event's `/conferences/<slug>/` page, and any affiliated `/companies/<slug>/` dossier.

## 5. Publishing Cadence and Site Reachability

- **Publishing cadence:** Conference dispatches, 16:9 talk thumbnails, and individual lazy cohort-desk reviews each clear `/admin/review/` independently (`pending_review` -> 24-hour queue -> **8:00 AM Pacific** release).
- **Front-page sample on `/`:** The `#conference-spotlight` card in `#spotlights`, `Talk Review` and `Conference` items in The Wire, and upcoming conference rows in `Next 2 Meetings & Cons`.
- **How to reach `/conferences/` and `/talks/<slug>/`:** Click `Conferences` in the top navigation bar on any page, click `All Conferences ->` in the `#conference-spotlight` header on `/`, or click `<- All Conferences` on any conference edition or talk page.
- **How to reach the authoring desk:** Click the gold desk pill on `#conference-spotlight`, use the top `Editorial Desk` switcher bar and byline on `/talks/<slug>/`, or click `How this desk thinks ->` in the sticky Talk Docket (`r-nb-desk`, `r-dev-desk`, `r-student-desk`, or `r-conf-desk` on event dispatches).
