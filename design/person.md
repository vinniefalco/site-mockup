# Contributor & Desk Profile Engineering Spec (`/people/<slug>/`)

Engineering specification for the interior **Contributor Profile** page (`/people/<slug>/`), linked from every author name and synthetic editorial desk byline across `/` and `/monitor/`.

---

## 1. Purpose & Entry Points

Every byline and author reference across the site resolves to a `/people/<slug>/` profile page:

- **Synthetic editorial desks** (for example `Synthetic NB Desk` -> `/people/synthetic-nb-desk/`).
- **Standards paper authors** (multi-author strings such as `"Timur Doumler, Joshua Berne, Gasper Azman"` split into individual links, one per person).
- **External Community Wire contributors** (bloggers, podcast hosts, conference speakers, compiler releases, and organizations from `isocpp.org` and podcast RSS feeds).

---

## 2. Page Layout & Visual Elements

### Profile Header Card (`.archive-head` + `.person-hero-layout`)

- **Portrait Frame (when portrait asset exists):**
  - Left-aligned `138x138` square graphite portrait set inside a **stately gold wainscot inset border** (`.portrait-frame` + `.portrait-inset`):
    - Outer mat: `padding: 9px`, `background: var(--surface-alt)`, `border: 1px solid var(--border-gold)`.
    - Stepped inset molding via `box-shadow`: `inset 0 0 0 1px rgba(201, 164, 86, 0.22)`, `inset 0 0 0 5px var(--surface)`, `inset 0 0 0 6px var(--border-gold)`.
    - Inner gold bezel (`.portrait-inset`): `padding: 4px`, `border: 1.5px solid var(--gold)`, subtle recessed shadow (`inset 0 1px 4px rgba(0, 0, 0, 0.35)`).
  - When a contributor has no portrait file on disk, omit the portrait frame cleanly so text shifts flush left with no placeholder silhouette.
- **Identity & Metadata:**
  - Eyebrow: `CONTRIBUTOR PROFILE`
  - Title: Contributor or desk name (`28px` Georgia serif)
  - Bio: 1-2 grounded factual sentences describing their committee/ecosystem role (or synthetic cohort methodology for `Synthetic NB Desk`).
  - Stat pills: Role badge (`Synthetic Editorial Desk`, `Paper Author`, `Community Blogger`, `Podcast & Video Host`, etc.), Origin/Affiliation badge, Paper/Editorial count, and Wire item count.
- **Navigation buttons:** `<- Home` (`/`) and `All Editorials` (`/monitor/`).

### Content Sections

1. **Standards Papers & Editorial Coverage (`.person-section`):**
   - Lists every `MonitorEditorial` (or `PaperAuthorship` record) matching the person (for `Synthetic NB Desk`, shows the desk's published mailing editorials).
   - Uses the standard `.archive-row` format: Mailing pill, WG pill (`pill-ewg`, `pill-lewg`, `pill-cwg`, `pill-lwg`, `pill-sg`, `Plenary`), Disposition pill, linked Paper ID (`/mailing/<YYYY-MM>/<PAPER_ID>/`), clickable Category link (`/monitor/?category=<slug>`), headline opening the editorial, summary, and individually linked co-authors.
2. **External Community Wire Appearances (`.person-section`):**
   - Lists every cached `ExternalFeedItem` authored by or attributed to the contributor (`Blog`, `Podcast / Video`, `Tooling`, `Trip Report`, etc.), with date and direct external link (`target="_blank" rel="noopener"`).

---

## 3. Graphite Portrait Asset Pipeline

Portraits live in `static/img/portraits/` (prototyped in `assets/portraits/`) using a consistent `<slug>-graphite-portrait.jpg` naming convention so templates/models can resolve them by slug automatically:

| Contributor / Desk | Slug | Portrait Filename |
| --- | --- | --- |
| Synthetic NB Desk | `synthetic-nb-desk` | `national-body-cohort-graphite-portrait.jpg` |
| Bjarne Stroustrup | `bjarne-stroustrup` | `bjarne-stroustrup-graphite-portrait.jpg` |
| David Sankel | `david-sankel` | `david-sankel-graphite-portrait.jpg` |
| Eric Niebler | `eric-niebler` | `eric-niebler-graphite-portrait.jpg` |
| Herb Sutter | `herb-sutter` | `herb-sutter-graphite-portrait.jpg` |
| Lisa Lippincott | `lisa-lippincott` | `lisa-lippincott-graphite-portrait.jpg` |
| Mateusz Pusz | `mateusz-pusz` | `mateusz-pusz-graphite-portrait.jpg` |
| Gašper Ažman | `gasper-azman` | `gasper-azman-graphite-portrait.jpg` |
| Joshua Berne | `josh-berne` | `josh-berne-graphite-portrait.jpg` |
| Timur Doumler | `timur-doumler` | `timur-doumler-graphite-portrait.jpg` |
| Corentin Jabot | `corentin-jabot` | `corentin-jabot-graphite-portrait.jpg` |
| Guy Davidson | `guy-davidson` | `guy-davidson-graphite-portrait.jpg` |
| Michael Park | `michael-park` | `michael-park-graphite-portrait.jpg` |
| Giovanni Dicanio | `giovanni-dicanio` | `giovanni-dicanio-graphite-portrait.jpg` |
| Jason Turner | `jason-turner` | `jason-turner-graphite-portrait.jpg` |
| Sandor Dargo | `sandor-dargo` | `sandor-dargo-graphite-portrait.jpg` |
| Andre Kostur | `andre-kostur` | `andre-kostur-graphite-portrait.jpg` |
| Daniel Gómez Vergel | `daniel-gomez-vergel` | `daniel-gomez-vergel-graphite-portrait.jpg` |
| Harry Bott | `harry-bott` | `harry-bott-graphite-portrait.jpg` |
| Hartmut Kaiser | `hartmut-kaiser` | `hartmut-kaiser-graphite-portrait.jpg` |
| Phil Nash | `phil-nash` | `phil-nash-graphite-portrait.jpg` |
| Arthur O'Dwyer | `arthur-odwyer` | `arthur-odwyer-graphite-portrait.jpg` |
| Axel Naumann | `axel-naumann` | `axel-naumann-graphite-portrait.jpg` |
| Barry Revzin | `barry-revzin` | `barry-revzin-graphite-portrait.jpg` |
| Bruno Cardoso Lopes | `bruno-cardoso-lopes` | `bruno-cardoso-lopes-graphite-portrait.jpg` |
| Chris Mysen | `chris-mysen` | `chris-mysen-graphite-portrait.jpg` |
| Daveed Vandevoorde | `daveed-vandevoorde` | `daveed-vandevoorde-graphite-portrait.jpg` |
| Detlef Vollmann | `detlef-vollmann` | `detlef-vollmann-graphite-portrait.jpg` |
| Eddie Nolan | `eddie-nolan` | `eddie-nolan-graphite-portrait.jpg` |
| Gor Nishanov | `gor-nishanov` | `gor-nishanov-graphite-portrait.jpg` |
| JeanHeyd Meneide | `jeanheyd-meneide` | `jeanheyd-meneide-graphite-portrait.jpg` |
| Jolly Chen | `jolly-chen` | `jolly-chen-graphite-portrait.jpg` |
| Lawrence Crowl | `lawrence-crowl` | `lawrence-crowl-graphite-portrait.jpg` |
| Matthew Taylor | `matthew-taylor` | `matthew-taylor-graphite-portrait.jpg` |
| Matthias Kretz | `matthias-kretz` | `matthias-kretz-graphite-portrait.jpg` |
| Michael Jonker | `michael-jonker` | `michael-jonker-graphite-portrait.jpg` |
| René Ferdinand Rivera Morell | `rene-ferdinand-rivera-morell` | `rene-ferdinand-rivera-morell-graphite-portrait.jpg` |
| Zach Laine | `zach-laine` | `zach-laine-graphite-portrait.jpg` |

- Store portraits as square JPEGs (1024px or resized `~300px` web rendition with `srcset` for retina displays).
- Keep portraits strictly to the cohesive monochrome graphite architectural-sketch style so they harmonize with both Dark Mode and Archival Light Mode.

---

## 4. Backend Resolution & Normalization Notes

- **Canonical `Person` / `Contributor` table (or slug resolver):**
  - Normalize accents and name variants via an alias table (e.g. `Gašper Ažman` / `Gasper Azman`, `René Ferdinand Rivera Morell` / `Rene Rivera`, `Daniel Gómez Vergel` / `Daniel G Vergel`) so `PaperAuthorship` rows and `isocpp.org` RSS `<title>` ` -- Author` strings collapse cleanly onto one `/people/<slug>/` page.
- **Query sources:**
  - `MonitorEditorial` / `PaperAuthorship` for standards papers and synthetic desk dispatches.
  - `ExternalFeedItem` for aggregated blogs, podcasts, talks, and trip reports.
  - Optional future enrichment: `Organization` affiliation from `PaperAuthorship` (`wg21_site.models.Organization`).
