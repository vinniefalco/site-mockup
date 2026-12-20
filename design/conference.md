# Conferences and Talks Track (`/conferences/`, `/talks/`)

Specification for the Conferences track, covering C++ conference pages and expositions (`/conferences/`) alongside multi-lens presentation reviews (`/talks/`). Keeping conferences and talks in one track file matches `company.md` (which houses company dossiers alongside Briefer and Staker reports) so Spotlight rotation, Wire labels, and cross-linking stay in one place. Inherits URL design, track integration, human review, 8:00 AM Pacific release scheduling, and ledger tracking from `principles.md`.

## 1. Routes and Pages

- `/conferences/` lists reviewed presentations alongside tracked C++ conferences (Meeting C++, CppCon, C++Now, C++ on Sea, C++Online, and peers) with dates, city or online format, call-for-papers or schedule status, and reviewed talk counts.
- `/conferences/<series-slug>/` redirects (`302`) a bare conference series name (such as `/conferences/cppcon/` or `/conferences/meeting-cpp/`) to its latest or upcoming edition so readers never have to guess the year.
- `/conferences/<conference-slug>/` hosts conference announcements, schedule previews, post-conference expositions, event docket metadata, and all reviewed talks from one annual edition (`/conferences/meeting-cpp-2026/`).
- `/talks/<talk-slug>/` serves as the canonical talk page, showing the latest published lens review alongside a Lens Switcher bar, `16:9` thumbnail, video link, and toggleable timestamped transcript.
- `/talks/<talk-slug>/<lens-slug>/` gives each reader-lens review of a talk its own permanent URL (`/talks/pusz-why-great-cpp-libraries-fail/national-body/`, `/talks/pusz-why-great-cpp-libraries-fail/student/`).

Talk slugs pair the speaker's surname with a concise topic phrase (`pusz-why-great-cpp-libraries-fail`) so URLs stay date-free and easy to type from memory, while exact presentation dates live in metadata.

## 2. Upstream `wg21-news/talks/` Contract and Lazy Lenses

When a talk enters the system, its reusable source bundle is saved once under `wg21-news/talks/` while individual lens editorials arrive over time as separate files sharing the `<talk-slug>` stem:

- `talks/images/<talk-slug>.jpg`: one normalized 16:9 (1280x720) RGB JPEG thumbnail per talk, synced to `/assets/talks/<talk-slug>.jpg`.
- `talks/transcripts/<talk-slug>.md`: one timestamped transcript per talk (`_M:SS_` paragraphs with video metadata frontmatter).
- `talks/<talk-slug>.<lens-slug>.md`: one editorial file per generated reader lens (`national-body`, `cpp-user`, `student`), containing YAML frontmatter (`talk_slug`, `lens`, `lens_label`, `desk_slug`, `talk_title`, `speakers`, `conference`, `conference_slug`, `presented_at`, `duration`, `related_papers`, `groups`, `category`, `video_id`, `canonical_url`, `transcript`, `published_at`, `model`, `artwork`, `artwork_alt`), the `# {Title}` Markdown body, and the four line-anchored XML blocks (`<wire-headline>`, `<summary>`, `<takeaways>`, `<artwork-caption>`).

Reviews are generated lazily one lens at a time, spaced weeks or months apart so later reviews inherit improved prompts, newer models, and fresh ecosystem context. Every review follows the constructive ethos in `write-talk-review.md`: press load-bearing claims against verified external evidence, respect unpaid public speaking craft, and end on a positive statement grounded in a verified fact.

## 3. Thumbnail Selection

Talk thumbnails appear shrunk down inside the front-page Conference Spotlight box and directory cards, so small-size legibility governs selection:

1. Inspect the video's native high-resolution thumbnail first and use it directly whenever it reads cleanly at card width.
2. Extract raw video frames only when the native thumbnail is missing, blurry, or cluttered.
3. Rank candidates in strict order: minimal text and strong contrast when shrunk down first, speaker visible on camera second, and a concise readable title third. Dense bullet slides, directory trees, and multi-column tables fail small-card legibility.

## 4. Reader Layout and Front-Page Box

- Talk review page: shares the two-column article layout in `editorial.md`, credited to **Synthetic Conf Desk** (`/people/synthetic-conf-desk/`) or the matching cohort desk (`/people/synthetic-nb-desk/`). Above the headline sits a Lens Switcher dropdown listing active and published viewpoints alongside scheduled future lenses. Below the byline sit the 16:9 thumbnail with a click-to-play inline YouTube player, direct video link, and `<artwork-caption>`, the three-bullet `<takeaways>` box, the editorial prose (opening with a news hook followed by one neutral viewer-journey paragraph), a toggleable source transcript panel with clickable video timestamps, and the synthetic-persona colophon. The sticky Talk Docket sidebar links directly to the YouTube video, speaker profiles (`/people/<slug>/`), the conference page (`/conferences/<slug>/`), runtime, presentation date, active lens desk, all published lens pages, and related committee papers.
- Conference Spotlight on `/`: right-rail box matching Company Spotlight (`company.md`). Any conference exposition or talk lens published that morning takes the slot first; on quiet days the box rotates across least-recently-featured talk reviews and conference dispatches, displaying the 16:9 thumbnail (or event badge), active lens or event pill, speaker and conference links, one-sentence summary, and an All Conferences link to `/conferences/`.
- Wire and profile links: newly published items add Conference or Talk Review entries to The Wire and appear automatically on the speaker's `/people/<slug>/` page, the synthetic desk's `/people/<desk-slug>/` page, the event's `/conferences/<slug>/` page, and any affiliated `/companies/<slug>/` dossier.
