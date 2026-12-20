# Link Inventory & Router Map

Canonical URL map for every artifact on **The WG21 Monitor** (`wg21.org`), including slug rules, static build paths, upstream `wg21-news` data sources, and planned company intelligence routes. Keep this file updated whenever a route, slug convention, or query parameter changes.

---

## 1. Router Map

Every artifact lives at a short, predictable, trailing-slash URL. No content hides behind modal-only or single-page-app state.

```mermaid
flowchart LR
    Home["Home /"] --> Monitor["Monitor"]
    Monitor --> Editorial["Editorial"]
    Home --> People["People"]
    People --> Person["Person"]
    Home --> Companies["Companies"]
    Companies --> Company["Company"]
    Company --> Briefer["Briefer"]
    Company --> Staker["Staker"]
    Home --> Mailing["Mailing"]
    Mailing --> Paper["Paper"]
```

- **Papers (primary standard):** `/mailing/<YYYY-MM>/<PAPER_ID>/` (plus short alias `https://wg21.link/<paper-id-lower>`).
- **Editorials (journalism):** `/monitor/` for the archive and `/monitor/<YYYY-MM>/<PAPER_ID>/` for each full article.
- **People (authors & desks):** `/people/<person-slug>/` for every committee author, community contributor, and `synthetic-nb-desk`.
- **Companies & Reports:** `/companies/` for the organization directory, `/companies/<company-slug>/` for the company dossier, `/companies/<company-slug>/briefer/` for **The Briefer**, and `/companies/<company-slug>/staker/` for **The Staker**.

---

## 2. Canonical Route Inventory

### Core & Editorial Routes

| Route Pattern | Example URL | Artifact | Slug / Param Source | Static Output Path | Status |
| --- | --- | --- | --- | --- | --- |
| `/` | `/` | Front page | - | `index.html` | Live |
| `/monitor/` | `/monitor/` | All Editorials archive | - | `monitor/index.html` | Live |
| `/monitor/?<filters>` | `/monitor/?category=core-language&wg=EWG` | Filtered archive view | `q`, `mailing`, `category`, `disposition`, `wg` | `monitor/index.html` | Live |
| `/monitor/<YYYY-MM>/` | `/monitor/2026-12/` | Mailing-scoped archive | Mailing month (`YYYY-MM`) | `monitor/<YYYY-MM>/index.html` | Spec |
| `/monitor/<YYYY-MM>/<PAPER_ID>/` | `/monitor/2026-12/P2688R7/` | Permanent Editorial Detail | `mailing` + uppercase `paper_id` | `monitor/<YYYY-MM>/<PAPER_ID>/index.html` | Live |

### People & Company Routes

| Route Pattern | Example URL | Artifact | Slug / Param Source | Static Output Path | Status |
| --- | --- | --- | --- | --- | --- |
| `/people/` | `/people/` | Contributor & desk directory | - | `people/index.html` | Planned |
| `/people/<person-slug>/` | `/people/michael-park/` | Contributor or desk profile | `people/<slug>.md` (`slug`) | `people/<person-slug>/index.html` | Live |
| `/companies/` | `/companies/` | Tracked companies directory | - | `companies/index.html` | Live (Prototype) |
| `/companies/<company-slug>/` | `/companies/bloomberg-lp/` | Company dossier & footprint | `companies/<slug>.md` (`slug`) | `companies/<company-slug>/index.html` | Live (Prototype) |
| `/companies/<company-slug>/briefer/` | `/companies/bloomberg-lp/briefer/` | Dedicated Briefer report | `company-slug` + `briefer` | `companies/<company-slug>/briefer/index.html` | Live (Prototype) |
| `/companies/<company-slug>/staker/` | `/companies/bloomberg-lp/staker/` | Dedicated Staker report | `company-slug` + `staker` | `companies/<company-slug>/staker/index.html` | Live (Prototype) |

### Mailing, Governance & Site Routes (`wg21.org`)

| Route Pattern | Example URL | Artifact | Notes | Status |
| --- | --- | --- | --- | --- |
| `/mailing/` | `/mailing/` | Enhanced Mailings index | Upstream `wg21.org` papers portal | External |
| `/mailing/<YYYY-MM>/` | `/mailing/2026-12/` | Raw mailing index | Linked from `/monitor/` topbar | External |
| `/mailing/<YYYY-MM>/<PAPER_ID>/` | `/mailing/2026-12/P2688R7/` | Paper landing page | Linked from every paper pill | External |
| `https://wg21.link/<paper-id>` | `https://wg21.link/p2688r5` | Short paper redirect | Used when paper ID is outside active mailings | External |
| `/a/` | `/a/` | Agora discussion forum | Top navigation tab | External |
| `/books/` | `/books/` | C++ books catalog | Top navigation tab | External |
| `/community/` | `/community/` | Community hub | Top navigation tab | External |
| `/community/events/` | `/community/events/` | Meetings & conferences calendar | Linked from `#calendar` panel | External |
| `/meeting-fund/` | `/meeting-fund/` | ISO C++ Meeting Fund | Linked from `#donors` panel | External |
| `/corporate-participation/` | `/corporate-participation/` | Papers vs. Funding dashboard | Linked from `#donors` panel | External |
| `/about/` | `/about/` | About page | Top navigation tab | External |
| `/privacy-policy/` | `/privacy-policy/` | Privacy policy | Footer link | External |
| `/terms-of-service/` | `/terms-of-service/` | Terms & `#attributions` | Footer links | External |

### Staff Administrative Routes

| Route Pattern | Example URL | Artifact | Notes | Status |
| --- | --- | --- | --- | --- |
| `/admin/review/` | `/admin/review/` | Human sign-off, affiliation, logo & todo console | `review` account property required (`admin.md`); interactive prototype live in mockup | Live (Prototype) |
| `/admin/queue/` | `/admin/queue/` | Ordered 08:00 AM PT release slate | Staff-only (`admin.md`); previews governance-first + category-mixed daily drops | Live (Prototype) |

### Static Data & Media Assets

| Asset Path Pattern | Example Path | Artifact | Resolution Key | Status |
| --- | --- | --- | --- | --- |
| `/styles.css` | `/styles.css` | Shared site stylesheet | - | Live |
| `/editorials-data.js` | `/editorials-data.js` | Client archive filter dataset | - | Live |
| `/assets/artwork/<paper-id-lower>-artwork.jpg` | `/assets/artwork/p2688r7-artwork.jpg` | 16:9 editorial graphite art | `paper_id.lower()` | Live |
| `/assets/portraits/<person-slug>-graphite-portrait.jpg` | `/assets/portraits/michael-park-graphite-portrait.jpg` | 1:1 contributor portrait | `person-slug` | Live |
| `/assets/logos/<company-slug>.{svg,png}` | `/assets/logos/cpp-alliance.svg` | Pure transparent logo graphic rendered on template Golden Rectangle (`1.618:1`) contrast plate (`--logo-plate` / `--logo-plate-dark`) | `company-slug` | Live (Prototype) |
| `/data/reports/{briefer,staker}-<company-slug>.md` | `/data/reports/staker-wg21.md` | Full verbatim Briefer / Staker Markdown report source rendered into `.../briefer/` and `.../staker/` | `company-slug` | Live (Prototype) |

---

## 3. Slug & Normalization Rules

- **`<YYYY-MM>` (Mailing month):** Four-digit year and two-digit month (`2026-12`), matching `wg21-news/output/<YYYY-MM>/`.
- **`<PAPER_ID>` (Paper revision):** Uppercase `P` or `N` document ID with revision (`P2688R7`, `P0085R5`, `N5040`). Routers should accept lowercase input (`/monitor/2026-12/p2688r7/` or `/mailing/2026-12/p2688r7/`) and normalize or redirect to uppercase.
- **`<person-slug>` (Contributor or desk):** Lowercase ASCII kebab-case derived via NFD accent folding (`Gašper Ažman` -> `gasper-azman`, `René Ferdinand Rivera Morell` -> `rene-ferdinand-rivera-morell`, apostrophes stripped so `Arthur O'Dwyer` -> `arthur-odwyer`), with alias resolution in `people/<slug>.md`.
- **`<company-slug>` (Organization):** Short, memorable lowercase ASCII kebab-case canonical name without punctuation (`Bloomberg L.P.` -> `bloomberg-lp`, `The C++ Alliance` -> `cpp-alliance`, `Standard C++ Foundation` -> `standard-cpp-foundation`, `Citadel Securities` -> `citadel-securities`, `think-cell` -> `think-cell`).
- **`<category-slug>` (Locked 10-category filter):** `core-language`, `standard-library`, `concurrency-and-async`, `contracts-and-safety`, `reflection-and-compile-time`, `unicode-and-text`, `numerics-and-performance`, `tooling-modules-and-abi`, `committee-and-iso-process`, `c-compatibility`.

---

## 4. Cross-Link Map

- **Front page (`/`)** links to `/monitor/`, `/monitor/<YYYY-MM>/<PAPER_ID>/`, `/people/<person-slug>/`, `/mailing/<YYYY-MM>/<PAPER_ID>/`, `/companies/`, `/companies/<company-slug>/` (from `#company-spotlight`, `#donors`, and The Wire), `/companies/<company-slug>/{briefer,staker}/`, and `/admin/review/` (when `user.can_review`).
- **Editorial page (`/monitor/<YYYY-MM>/<PAPER_ID>/`)** links to `/`, `/monitor/`, `/monitor/?category=<category-slug>`, `/people/<person-slug>/`, `/mailing/<YYYY-MM>/<PAPER_ID>/`, and `canonical_url` (`open-std.org`).
- **Person page (`/people/<person-slug>/`)** links to `/`, `/monitor/`, `/monitor/<YYYY-MM>/<PAPER_ID>/`, `/people/<coauthor-slug>/`, external author links, and `/companies/<company-slug>/` via the clickable verified employer badge.
- **Company page (`/companies/<company-slug>/`)** links to `/companies/`, `/companies/<company-slug>/briefer/`, `/companies/<company-slug>/staker/`, affiliated `/people/<person-slug>/` profiles, and aggregated `/monitor/<YYYY-MM>/<PAPER_ID>/` editorials.
- **Report pages (`.../briefer/` and `.../staker/`)** link back to `/companies/<company-slug>/`, `/companies/`, and straight across to each other (`briefer` <-> `staker`).
- **Staff console (`/admin/review/` and `/admin/queue/`)** cross-links between the randomized review queue (including Logo verification, User Feedback curation, and Missing Info / Todos) and the ordered 08:00 AM PT daily publication slate.
