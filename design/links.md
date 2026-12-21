# Link Inventory and Router Map

Canonical route and asset map for The WG21 Monitor (`wg21.org`), following the hand-typable URL, `r-*-desk` Asimov robot prefix, and universal cross-linking rules in `principles.md`. Update this file whenever a route, slug rule, or query parameter changes.

## 1. Router Map

```mermaid
flowchart LR
    Home["Home /"] --> Monitor["Monitor"]
    Monitor --> Editorial["Editorial"]
    Home --> People["People"]
    People --> Person["Person & Desk"]
    Home --> Companies["Companies"]
    Companies --> Company["Company"]
    Company --> Briefer["Briefer"]
    Company --> Staker["Staker"]
    Home --> Confs["Conferences"]
    Confs --> Talk["Talk & Desks"]
    Home --> Mailing["Mailing"]
    Mailing --> Paper["Paper"]
```

## 2. Canonical Routes

### Front Page and Papers Track

| Route Pattern | Example URL | Surface | Static Mockup Path |
| --- | --- | --- | --- |
| `/` | `/` | Front page | `index.html` |
| `/monitor/` | `/monitor/?category=core-language&wg=EWG` | Paper editorials archive (`q`, `mailing`, `category`, `disposition`, `wg`) | `monitor/index.html` |
| `/monitor/<YYYY-MM>/` | `/monitor/2026-12/` | Mailing-scoped editorial archive (`^\d{4}-\d{2}$`) | `monitor/<YYYY-MM>/index.html` |
| `/monitor/<PAPER_ID>/` | `/monitor/P2688R7/` | Paper editorial detail page (lowercase redirects/normalizes; `/monitor/<YYYY-MM>/<PAPER_ID>/` `301`s here) | `monitor/<PAPER_ID>/index.html` |
| `/monitor/<BASE_ID>/` | `/monitor/P2688/` | Shortcut `302` redirecting to the latest published editorial revision (`/monitor/P2688R7/`) | Server redirect |
| `/monitor/<PAPER_ID>/<desk-route>/` | `/monitor/P2688R7/cpp-dev/`, `/monitor/P2688R7/student/` | Optional additional cohort-desk editorial for landmark papers | `monitor/<PAPER_ID>/<desk-route>/index.html` |

### People, Synthetic Desks, Companies, and Conferences Tracks

| Route Pattern | Example URL | Surface | Static Mockup Path |
| --- | --- | --- | --- |
| `/people/` | `/people/` | Synthetic editorial desks showcase and contributor directory | `people/index.html` |
| `/people/<person-slug>/` | `/people/michael-park/`, `/people/r-nb-desk/`, `/people/r-dev-desk/`, `/people/r-student-desk/`, `/people/r-analyst-desk/`, `/people/r-conf-desk/` | Contributor or `r-*-desk` synthetic robot desk profile with `#how-this-desk-thinks` disclosure (known aliases such as `synthetic-nb-desk` `301` to canonical slug) | `people/<person-slug>/index.html` |
| `/companies/` | `/companies/` | Tracked companies directory | `companies/index.html` |
| `/companies/<company-slug>/` | `/companies/bloomberg-lp/` | Company dossier and committee footprint (known aliases `301` to canonical slug) | `companies/<company-slug>/index.html` |
| `/companies/<company-slug>/briefer/` | `/companies/bloomberg-lp/briefer/` | Dedicated Briefer structural assessment | `companies/<company-slug>/briefer/index.html` |
| `/companies/<company-slug>/staker/` | `/companies/bloomberg-lp/staker/` | Dedicated Staker stakeholder assessment | `companies/<company-slug>/staker/index.html` |
| `/conferences/` | `/conferences/` | Conferences and multi-desk reviewed talks directory | `conferences/index.html` |
| `/conferences/<series-slug>/` | `/conferences/cppcon/` | Series shortcut `302` redirecting to the latest or upcoming edition (`/conferences/cppcon-2026/`) | Server redirect |
| `/conferences/<conference-slug>/` | `/conferences/meeting-cpp-2026/` | Annual conference edition overview, dispatch, and talks | `conferences/<conference-slug>/index.html` |
| `/talks/<talk-slug>/` | `/talks/pusz-why-great-cpp-libraries-fail/` | Talk page (latest published desk review + `Editorial Desk` switcher) | `talks/<talk-slug>/index.html` |
| `/talks/<talk-slug>/<desk-route>/` | `/talks/pusz-why-great-cpp-libraries-fail/national-body/`, `/talks/pusz-why-great-cpp-libraries-fail/cpp-dev/`, `/talks/pusz-why-great-cpp-libraries-fail/student/` | Talk review authored by a specific synthetic cohort desk (`r-nb-desk`, `r-dev-desk`, `r-student-desk`) | `talks/<talk-slug>/<desk-route>/index.html` |
| `/agora/` | `/agora/` | Agora synthetic paper discussions index (Gazette Ledger layout) | `agora/index.html` |
| `/agora/<PAPER_ID>/` | `/agora/P4451R2/`, `/agora/P4451R2/#post`, `/agora/P4451R2/#c3` | Individual synthetic paper discussion thread with legible `#post` and `#c<N>` anchors and one-click `Copy link` buttons (lowercase normalizes to uppercase) | `agora/<PAPER_ID>/index.html` |
| `/agora/<BASE_ID>/` | `/agora/P4451/` | Shortcut `302` redirecting to the highest published revision thread (`/agora/P4451R2/`) | Server redirect |

### Staff Console and Shared `wg21.org` Routes

| Route Pattern | Example URL | Notes |
| --- | --- | --- |
| `/admin/review/` | `/admin/review/` | Human sign-off, affiliation/logo check, feedback triage, and todos (`wg21_monitor_review` group) |
| `/admin/review/portrait-ref/<uuid>/` | `/admin/review/portrait-ref/<uuid>/` | Private portrait reference photo served via internal redirect (`backend.md`) |
| `/admin/queue/` | `/admin/queue/` | Deterministic upcoming 8:00 AM Pacific publication slate |
| `/mailing/<YYYY-MM>/<PAPER_ID>/` | `/mailing/2026-12/P2688R7/` | Upstream `wg21.org` paper page (with `https://wg21.link/<id>` short redirect) |
| `/a/`, `/books/`, `/community/`, `/about/` | `/community/events/` | Shared `wg21.org` forum, books, events calendar, and site info pages |
| `/meeting-fund/`, `/corporate-participation/` | `/meeting-fund/` | ISO C++ Meeting Fund and Papers-vs-Funding dashboard |
| `/privacy-policy/`, `/terms-of-service/` | `/terms-of-service/#attributions` | Legal and attribution pages |

### Static Media and Data Assets

| Asset Path Pattern | Example Path | Contents |
| --- | --- | --- |
| `/styles.css`, `/editorials-data.js` | `/styles.css` | Shared stylesheet and client archive filter dataset |
| `/assets/artwork/<paper-id-lower>-artwork.jpg` | `/assets/artwork/p2688r7-artwork.jpg` | `16:9` monochrome graphite paper illustration |
| `/assets/portraits/<person-slug>-graphite-portrait.jpg` | `/assets/portraits/r-student-desk-graphite-portrait.jpg` | `1:1` monochrome graphite contributor or robot desk portrait |
| `/assets/logos/<company-slug>.{svg,png}` | `/assets/logos/cpp-alliance.svg` | Transparent company logo mark rendered over theme contrast plates |
| `/assets/talks/<talk-slug>.jpg` | `/assets/talks/pusz-why-great-cpp-libraries-fail.jpg` | `16:9` conference talk thumbnail |
| `wg21-news/reports/{briefer,staker}-<company-slug>.md` | `wg21-news/reports/staker-wg21.md` | Verbatim Briefer and Staker report sources (YAML frontmatter + body + XML supplement) |

## 3. Slug Normalization

- Mailing month (`<YYYY-MM>`): four-digit year and two-digit month (`2026-12`).
- Paper ID (`<PAPER_ID>` and `<BASE_ID>`): uppercase `P` or `N` identifier (`P2688R7`, `P2688`, `N5069`); routers accept lowercase input and normalize to uppercase, and bare base IDs (`P2688`) `302` redirect to the latest published editorial revision.
- Person or synthetic desk (`<person-slug>`): lowercase ASCII kebab-case with accents folded and apostrophes removed (`gasper-azman`, `rene-ferdinand-rivera-morell`, `arthur-odwyer`); synthetic robot desks use the `r-<name>-desk` prefix (`r-nb-desk`, `r-dev-desk`, `r-student-desk`, `r-analyst-desk`, `r-conf-desk`), backed by alias tables in `people/<slug>.md` whose alternate slugs (`synthetic-nb-desk`, `working-cpp-dev-desk`) `301` redirect to the canonical page.
- Company (`<company-slug>`): short canonical organization name in lowercase kebab-case without punctuation (`bloomberg-lp`, `cpp-alliance`, `standard-cpp-foundation`, `citadel-securities`, `think-cell`), with known aliases (`bloomberg`, `isocpp`) `301` redirecting to the canonical slug.
- Conference (`<conference-slug>` and `<series-slug>`): annual editions append the year (`meeting-cpp-2026`, `cppcon-2026`); bare series slugs (`meeting-cpp`, `cppcon`) `302` redirect to the latest or upcoming edition.
- Talk and desk route (`<talk-slug>`, `<desk-route>`): speaker surname plus concise topic words (`pusz-why-great-cpp-libraries-fail`) paired with short cohort-desk route keys (`national-body`, `student`, `cpp-dev`).
- Category (`<category-slug>`): locked ten-category filter slugs: `core-language`, `standard-library`, `concurrency-and-async`, `contracts-and-safety`, `reflection-and-compile-time`, `unicode-and-text`, `numerics-and-performance`, `tooling-modules-and-abi`, `committee-and-iso-process`, `c-compatibility`.

## 4. Site Navigation and Reachability Audit

Every directory page and core surface must stay reachable directly from `/` without hunting through subpages (`principles.md` Section 3). Use this audit table whenever adding a track or changing header/shelf chrome:

| Surface / Directory | Front-Page Sample on `/` | Direct Clicks From `/` | In-Track Return Navigation | Authoring Desk Link (`r-*-desk`) | Governing Doc |
| --- | --- | --- | --- | --- | --- |
| Papers Archive (`/monitor/`) | Lead Story, 2 Sub-Leads, The Wire, `#mailing-desk` shelf | Top nav `Editorials`; `#mailing-desk` disclosure `Browse All ... Editorials ->` | Top nav `Editorials`; `Editorials` button on paper & person pages | Linked byline on Lead Story, Wire, article header, and docket (`r-nb-desk`, `r-dev-desk`, `r-student-desk`) | `monitor.md`, `editorial.md` |
| Companies Directory (`/companies/`) | `#company-spotlight` in `#spotlights` shelf + Wire items | Top nav `Companies`; `#company-spotlight` header `All Companies ->` | Top nav `Companies`; `<- All Companies` on dossiers & reports; employer badges on `/people/<slug>/` | Linked `Synthetic Analyst Desk` (`/people/r-analyst-desk/`) on Briefer/Staker dockets & Spotlight | `company.md` |
| Conferences & Talks (`/conferences/`, `/talks/`) | `#conference-spotlight` in `#spotlights` shelf + Wire items + `Next 2 Meetings & Cons` | Top nav `Conferences`; `#conference-spotlight` header `All Conferences ->` | Top nav `Conferences`; `<- All Conferences` on conference & talk pages | Gold desk pill on `#conference-spotlight`; `Editorial Desk` bar, byline & docket `How this desk thinks ->` on `/talks/<slug>/` | `conference.md` |
| Agora (`/agora/`) | `#agora-spotlight` in `#spotlights` shelf (1 thread rotated daily at 08:00 AM PT) | Top nav `Agora`; `#agora-spotlight` header `All Agora Threads ->` | Top nav `Agora`; `<- All Agora Threads` on every `/agora/<PAPER_ID>/` page | Synthetic commentary disclosure in sidebar, thread footer, and `Feedback` triggers | `agora.md` |
| People & Desks (`/people/`) | Bylines on Lead Story, Wire, Most Debated, Mailing Desk, Spotlights, Community Wire | Top nav `People`; `#mailing-desk` disclosure `Editorial Desks & People ->` | Top nav `People`; `All People & Desks` button on every `/people/<slug>/` page | Top showcase grid on `/people/` linking all `r-*-desk` profiles and `#how-this-desk-thinks` | `person.md` |
| Community Wire (`/#community-wire`) | `#community-wire` 4-column shelf + Wire items | Top nav `Home` -> `#community-wire` shelf | External source attribution links + linked contributor profiles (`/people/<slug>/`) | External authors & podcasts (third-party RSS attribution) | `index.md` |
| Staff Review & Queue (`/admin/review/`, `/admin/queue/`) | Top bar `Admin` button (and `Feedback` triggers on every generated block) | Top bar `Admin` button | `Review Queue` / `Publication Queue` tabs inside `/admin/` | Displays exact model/prompt/revision provenance per queued item | `admin.md`, `backend.md` |
