# Front Page Specification (`/`)

Layout and component specification for the `wg21.org` front page. Palette, URL design, track rules, human review, and morning scheduling inherit from `principles.md`. Companion specs live alongside this file:

- `principles.md` - master architecture, URL rules, tracks vs. synthetic desks, mandatory desk disclosures, and review model
- `links.md` - canonical route inventory and slug normalization rules
- `monitor.md` and `editorial.md` - Papers track archive (`/monitor/`) and editorial detail page
- `company.md` - Companies track (`/companies/`), logos, Company Spotlight, Briefers, and Stakers
- `conference.md` - Conferences track (`/conferences/`, `/talks/`), Conference Spotlight, and multi-desk talk switcher
- `person.md` - Contributor and `r-*-desk` synthetic desk profiles (`/people/`, `/people/<slug>/`)
- `admin.md` and `backend.md` - human review console, publication queue, and Django implementation blueprint
- `rollout.md` - phased staging checkpoint (December offline seed), post-January live inference activation, and reverse-chronological monthly backfill plan

## 1. Visual Restraint on the Front Page

To keep 130-plus paper mailings scannable without visual clutter, imagery on `/` stays focused on four high-value places:

- The Lead Story's 16:9 monochrome graphite illustration with a caption bar underneath.
- Two narrow city or event banners inside the upcoming meetings calendar card.
- The Company Spotlight logo tile (pure transparent graphic over a theme-aware contrast plate, or a serif monogram fallback).
- The Conference Spotlight 16:9 talk or event thumbnail.

Sub-lead cards, Mailing Desk cards, Most Debated rows, The Wire, and Community Wire stay text-only.

## 2. Top Chrome

### Bulletin Strip

Slim top bar displaying the active mailing badge alongside three urgent headline links. Defaults to the current mailing's top curated dispatches, with flagship Company or Conference releases eligible between mailings.

### Masthead and Navigation

Sticky header presenting the gold wreath emblem, The WG21 Monitor: followed by italic *machine-assisted analysis of C++ standardization*, and the quiet disclosure line beneath (Independent of ISO & the Committee · Published by The C++ Alliance · No Endorsement, No Control). Right-hand telemetry shows today's date, the active C++29 draft target, the next paper submission cutoff countdown, a light/dark theme toggle, the Admin link (`/admin/review/`, shown to reviewers), and Sign In.

The navigation bar pairs core Monitor tracks (`Home`, `Editorials`, `Companies`, `Conferences`, `People`) with shared `wg21.org` tabs (`Papers`, `Discussion`, `Agora`, `Books`, `Community`, `About`) and a gold `Enhanced Mailings` button on the right. On narrow screens the header scrolls cleanly without trapping viewport height, and secondary status labels collapse progressively.

## 3. Three-Column Main Grid

### Left Column: The Wire

Reverse-chronological news ticker merging newly published items across all four tracks - mailing editorials (`<wire-headline>`), Company track launches (New Company, Briefer, Staker), Conference track launches (Conference, Talk Review), and cached external Community Wire posts. Each entry shows a two-part monospace label, a serif headline, and a linked author, desk, or organization byline with date.

### Center Column: Lead Story and Two Sub-Leads

- Lead Story: anchors the active mailing with working-group and draft pills, linked paper ID, serif headline, uncropped 16:9 graphite illustration and `<artwork-caption>`, summary deck (`<summary>`), three-bullet takeaways box (`<takeaways>`), linked Synthetic NB Desk (`/people/r-nb-desk/`) byline, full-article link, and primary paper link.
- Sub-Leads (two across): text-only companion cards showing working-group and status pills, linked paper ID, clickable category link, serif headline, and inline-formatted `<summary>`.

### Right Column: Calendar, Stewardship, and Debate Rank

1. Next 2 Meetings & Cons: upcoming event panel combining confirmed ISO plenaries and major C++ conferences with venue banners, day countdowns, next paper cutoff timestamp, `/community/events/` link, and tentative future plenary cities.
2. Top Meeting Donors: stewardship panel highlighting ISO C++ Meeting Fund leads, recent plenary hosts and sponsors, and the Corporate Participation dashboard (`/corporate-participation/`).
3. Most Debated in Active Mailing: ranked 1-to-5 list of the cycle's most contested or consequential proposals with linked paper IDs and linked authors.

## 4. Lower Shelves and Footer

### Shelf 1: Track Spotlights (`#spotlights`)

Full-width two-column shelf immediately below the three-column main grid so the top columns end on an aligned baseline:

- **Company Spotlight (`#company-spotlight`):** daily-rotating card featuring newly published or least-recently-shown company dossiers, Briefers, and Stakers, paired with an `All Companies ->` link to `/companies/` (`company.md`).
- **Conference Spotlight (`#conference-spotlight`):** daily-rotating card featuring newly published or least-recently-shown talk reviews (with a clickable gold desk badge linking to `/people/r-<name>-desk/` and `16:9` thumbnail) and conference dispatches, paired with an `All Conferences ->` link to `/conferences/` (`conference.md`).

### Shelf 2: Mailing Desk (`#mailing-desk`)

Three-column preview of 6 to 9 curated editorials from the active mailing, filterable in place by working-group pills (All, EWG, LEWG, CWG / LWG, Adopted) and headed by a synthetic-persona transparency bar linking to `/monitor/`, `/people/` (`Editorial Desks & People ->`), and the raw mailing index.

### Shelf 3: Community Wire (`#community-wire`)

Four-column directory of external C++ ecosystem links (Blogs & Articles, Podcasts & Video, Compilers & Products, Standardization & Events) polled in the background every 15 to 20 minutes from `isocpp.org`, CppWeekly, and CppCast feeds. When an `isocpp.org` item lists generic staff authorship, split the feed title on its author separator to credit and link the real contributor on `/people/<slug>/`.

### Standards Track Strip and Footer

Chronological strip from C++98 through C++29 highlighting the active working draft, above a quiet footer with the non-affiliation notice, copyright, `/terms-of-service/`, `/privacy-policy/`, and `#attributions`.
