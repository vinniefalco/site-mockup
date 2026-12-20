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
  - Stat pills: Role badge (`Synthetic Editorial Desk`, `Paper Author`, `Community Blogger`, `Podcast & Video Host`, etc.), clickable verified Employer badge (linking to `/companies/<company-slug>/` once the `PersonAffiliation` clears its own review independently of the person profile; see `admin.md` and `links.md`), Paper/Editorial count, and Wire item count.
  - Micro-feedback button (`.feedback-trigger`) on inference-derived bio/affiliation fields for signed-in users (`admin.md`).
- **Navigation buttons:** `<- Home` (`/`) and `Editorials` (`/monitor/`).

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
| Synthetic NB Desk | `synthetic-nb-desk` | `synthetic-nb-desk-graphite-portrait.jpg` |
| Abdul Muneem | `abdul-muneem` | `abdul-muneem-graphite-portrait.jpg` |
| Alex Waffl3x | `alex-waffl3x` | `alex-waffl3x-graphite-portrait.jpg` |
| Andre Kostur | `andre-kostur` | `andre-kostur-graphite-portrait.jpg` |
| Andreas Weis | `andreas-weis` | `andreas-weis-graphite-portrait.jpg` |
| Andrey Karpov | `andrey-karpov` | `andrey-karpov-graphite-portrait.jpg` |
| Anish Aggarwal | `anish-aggarwal` | `anish-aggarwal-graphite-portrait.jpg` |
| Anthony Williams | `anthony-williams` | `anthony-williams-graphite-portrait.jpg` |
| Arthur O'Dwyer | `arthur-odwyer` | `arthur-odwyer-graphite-portrait.jpg` |
| Aurélien Cassagnes | `aurelien-cassagnes` | `aurelien-cassagnes-graphite-portrait.jpg` |
| Axel Naumann | `axel-naumann` | `axel-naumann-graphite-portrait.jpg` |
| Balog Pál | `balog-pal` | `balog-pal-graphite-portrait.jpg` |
| Barry Revzin | `barry-revzin` | `barry-revzin-graphite-portrait.jpg` |
| Bjarne Stroustrup | `bjarne-stroustrup` | `bjarne-stroustrup-graphite-portrait.jpg` |
| Bruno Cardoso Lopes | `bruno-cardoso-lopes` | `bruno-cardoso-lopes-graphite-portrait.jpg` |
| Bryan Chen | `bryan-chen` | `bryan-chen-graphite-portrait.jpg` |
| Chris Mysen | `chris-mysen` | `chris-mysen-graphite-portrait.jpg` |
| Chuanqi Xu | `chuanqi-xu` | `chuanqi-xu-graphite-portrait.jpg` |
| Corentin Jabot | `corentin-jabot` | `corentin-jabot-graphite-portrait.jpg` |
| Damien Lebrun-Grandie | `damien-lebrun-grandie` | `damien-lebrun-grandie-graphite-portrait.jpg` |
| Daniel Gómez Vergel | `daniel-gomez-vergel` | `daniel-gomez-vergel-graphite-portrait.jpg` |
| Daniel Katz | `daniel-katz` | `daniel-katz-graphite-portrait.jpg` |
| Darius Neațu | `darius-neatu` | `darius-neatu-graphite-portrait.jpg` |
| Daveed Vandevoorde | `daveed-vandevoorde` | `daveed-vandevoorde-graphite-portrait.jpg` |
| David Sankel | `david-sankel` | `david-sankel-graphite-portrait.jpg` |
| Detlef Vollmann | `detlef-vollmann` | `detlef-vollmann-graphite-portrait.jpg` |
| Dietmar Kühl | `dietmar-kuhl` | `dietmar-kuhl-graphite-portrait.jpg` |
| Eddie Nolan | `eddie-nolan` | `eddie-nolan-graphite-portrait.jpg` |
| Eric Fiselier | `eric-fiselier` | `eric-fiselier-graphite-portrait.jpg` |
| Eric Niebler | `eric-niebler` | `eric-niebler-graphite-portrait.jpg` |
| Fabio Fracassi | `fabio-fracassi` | `fabio-fracassi-graphite-portrait.jpg` |
| Gabriel Dos Reis | `gabriel-dos-reis` | `gabriel-dos-reis-graphite-portrait.jpg` |
| Gašper Ažman | `gasper-azman` | `gasper-azman-graphite-portrait.jpg` |
| Giovanni Dicanio | `giovanni-dicanio` | `giovanni-dicanio-graphite-portrait.jpg` |
| Giuseppe D'Angelo | `giuseppe-dangelo` | `giuseppe-dangelo-graphite-portrait.jpg` |
| Gor Nishanov | `gor-nishanov` | `gor-nishanov-graphite-portrait.jpg` |
| Guy Davidson | `guy-davidson` | `guy-davidson-graphite-portrait.jpg` |
| Harald Achitz | `harald-achitz` | `harald-achitz-graphite-portrait.jpg` |
| Harry Bott | `harry-bott` | `harry-bott-graphite-portrait.jpg` |
| Hartmut Kaiser | `hartmut-kaiser` | `hartmut-kaiser-graphite-portrait.jpg` |
| Herb Sutter | `herb-sutter` | `herb-sutter-graphite-portrait.jpg` |
| Hewill Kang | `hewill-kang` | `hewill-kang-graphite-portrait.jpg` |
| Hubert Tong | `hubert-tong` | `hubert-tong-graphite-portrait.jpg` |
| Hui Xie | `hui-xie` | `hui-xie-graphite-portrait.jpg` |
| Ian Petersen | `ian-petersen` | `ian-petersen-graphite-portrait.jpg` |
| Iliya Guterman | `iliya-guterman` | `iliya-guterman-graphite-portrait.jpg` |
| Inbal Levi | `inbal-levi` | `inbal-levi-graphite-portrait.jpg` |
| J. Daniel Garcia | `j-daniel-garcia` | `j-daniel-garcia-graphite-portrait.jpg` |
| Jan Schultke | `jan-schultke` | `jan-schultke-graphite-portrait.jpg` |
| Jason Merrill | `jason-merrill` | `jason-merrill-graphite-portrait.jpg` |
| Jason Turner | `jason-turner` | `jason-turner-graphite-portrait.jpg` |
| JeanHeyd Meneide | `jeanheyd-meneide` | `jeanheyd-meneide-graphite-portrait.jpg` |
| Jeff Garland | `jeff-garland` | `jeff-garland-graphite-portrait.jpg` |
| Jens Maurer | `jens-maurer` | `jens-maurer-graphite-portrait.jpg` |
| Jessica Wong | `jessica-wong` | `jessica-wong-graphite-portrait.jpg` |
| John Lakos | `john-lakos` | `john-lakos-graphite-portrait.jpg` |
| John Spicer | `john-spicer` | `john-spicer-graphite-portrait.jpg` |
| Jolly Chen | `jolly-chen` | `jolly-chen-graphite-portrait.jpg` |
| Jonas Persson | `jonas-persson` | `jonas-persson-graphite-portrait.jpg` |
| Jonathan Grant | `jonathan-grant` | `jonathan-grant-graphite-portrait.jpg` |
| Jonathan Müller | `jonathan-muller` | `jonathan-muller-graphite-portrait.jpg` |
| Jonathan Wakely | `jonathan-wakely` | `jonathan-wakely-graphite-portrait.jpg` |
| Joshua Berne | `joshua-berne` | `joshua-berne-graphite-portrait.jpg` |
| Klemens Morgenstern | `klemens-morgenstern` | `klemens-morgenstern-graphite-portrait.jpg` |
| Krystian Stasiowski | `krystian-stasiowski` | `krystian-stasiowski-graphite-portrait.jpg` |
| Lauri Ojell-Vasama | `lauri-ojell-vasama` | `lauri-ojell-vasama-graphite-portrait.jpg` |
| Laurie Kirk | `laurie-kirk` | `laurie-kirk-graphite-portrait.jpg` |
| Lawrence Crowl | `lawrence-crowl` | `lawrence-crowl-graphite-portrait.jpg` |
| Lisa Lippincott | `lisa-lippincott` | `lisa-lippincott-graphite-portrait.jpg` |
| Louis Dionne | `louis-dionne` | `louis-dionne-graphite-portrait.jpg` |
| Lucian Radu Teodorescu | `lucian-radu-teodorescu` | `lucian-radu-teodorescu-graphite-portrait.jpg` |
| Maged Michael | `maged-michael` | `maged-michael-graphite-portrait.jpg` |
| Mark Hoemmen | `mark-hoemmen` | `mark-hoemmen-graphite-portrait.jpg` |
| Mateusz Pusz | `mateusz-pusz` | `mateusz-pusz-graphite-portrait.jpg` |
| Matt Borland | `matt-borland` | `matt-borland-graphite-portrait.jpg` |
| Matthew Taylor | `matthew-taylor` | `matthew-taylor-graphite-portrait.jpg` |
| Matthias Kretz | `matthias-kretz` | `matthias-kretz-graphite-portrait.jpg` |
| Michael Florian Hava | `michael-florian-hava` | `michael-florian-hava-graphite-portrait.jpg` |
| Michael Jonker | `michael-jonker` | `michael-jonker-graphite-portrait.jpg` |
| Michael Park | `michael-park` | `michael-park-graphite-portrait.jpg` |
| Michael Wong | `michael-wong` | `michael-wong-graphite-portrait.jpg` |
| Mike Shah | `mike-shah` | `mike-shah-graphite-portrait.jpg` |
| Mungo Gill | `mungo-gill` | `mungo-gill-graphite-portrait.jpg` |
| Nathan Baggs | `nathan-baggs` | `nathan-baggs-graphite-portrait.jpg` |
| Nevin Liber | `nevin-liber` | `nevin-liber-graphite-portrait.jpg` |
| Nicolas Morales | `nicolas-morales` | `nicolas-morales-graphite-portrait.jpg` |
| Nicole Mazzuca | `nicole-mazzuca` | `nicole-mazzuca-graphite-portrait.jpg` |
| Nina Dinka Ranns | `nina-dinka-ranns` | `nina-dinka-ranns-graphite-portrait.jpg` |
| Oliver Hunt | `oliver-hunt` | `oliver-hunt-graphite-portrait.jpg` |
| Oliver Rosten | `oliver-rosten` | `oliver-rosten-graphite-portrait.jpg` |
| Pablo Halpern | `pablo-halpern` | `pablo-halpern-graphite-portrait.jpg` |
| Patrick Roberts | `patrick-roberts` | `patrick-roberts-graphite-portrait.jpg` |
| Patrizia Kaye | `patrizia-kaye` | `patrizia-kaye-graphite-portrait.jpg` |
| Paul McKenney | `paul-mckenney` | `paul-mckenney-graphite-portrait.jpg` |
| Peter Bindels | `peter-bindels` | `peter-bindels-graphite-portrait.jpg` |
| Peter Dimov | `peter-dimov` | `peter-dimov-graphite-portrait.jpg` |
| Phil Nash | `phil-nash` | `phil-nash-graphite-portrait.jpg` |
| Phil Ratzloff | `phil-ratzloff` | `phil-ratzloff-graphite-portrait.jpg` |
| René Ferdinand Rivera Morell | `rene-ferdinand-rivera-morell` | `rene-ferdinand-rivera-morell-graphite-portrait.jpg` |
| Robert Leahy | `robert-leahy` | `robert-leahy-graphite-portrait.jpg` |
| Roger Orr | `roger-orr` | `roger-orr-graphite-portrait.jpg` |
| Ruslan Arutyunyan | `ruslan-arutyunyan` | `ruslan-arutyunyan-graphite-portrait.jpg` |
| Ryan McDougall | `ryan-mcdougall` | `ryan-mcdougall-graphite-portrait.jpg` |
| S. Levent Yilmaz | `s-levent-yilmaz` | `s-levent-yilmaz-graphite-portrait.jpg` |
| Sandor Dargo | `sandor-dargo` | `sandor-dargo-graphite-portrait.jpg` |
| Shubham Avasthi | `shubham-avasthi` | `shubham-avasthi-graphite-portrait.jpg` |
| Steve Downey | `steve-downey` | `steve-downey-graphite-portrait.jpg` |
| Steve Gerbino | `steve-gerbino` | `steve-gerbino-graphite-portrait.jpg` |
| Timur Doumler | `timur-doumler` | `timur-doumler-graphite-portrait.jpg` |
| Tom Honermann | `tom-honermann` | `tom-honermann-graphite-portrait.jpg` |
| Tomasz Kamiński | `tomasz-kaminski` | `tomasz-kaminski-graphite-portrait.jpg` |
| Viacheslav Luchkin | `viacheslav-luchkin` | `viacheslav-luchkin-graphite-portrait.jpg` |
| Ville Voutilainen | `ville-voutilainen` | `ville-voutilainen-graphite-portrait.jpg` |
| Vinnie Falco | `vinnie-falco` | `vinnie-falco-graphite-portrait.jpg` |
| Vlad Serebrennikov | `vlad-serebrennikov` | `vlad-serebrennikov-graphite-portrait.jpg` |
| Xavier Bonaventura | `xavier-bonaventura` | `xavier-bonaventura-graphite-portrait.jpg` |
| Yihan Wang | `yihan-wang` | `yihan-wang-graphite-portrait.jpg` |
| Zach Laine | `zach-laine` | `zach-laine-graphite-portrait.jpg` |

- Store portraits as square JPEGs (1024px or resized `~300px` web rendition with `srcset` for retina displays).
- Keep portraits strictly to the cohesive monochrome graphite architectural-sketch style so they harmonize with both Dark Mode and Archival Light Mode.
- **Human likeness verification (`admin.md`):** Retain up to 2 verified source reference photos in private admin storage (`PortraitReference`, never published publicly) so a reviewer can verify each generated portrait before release. If rejected for likeness mismatch, substitute the shadowed generic fallback portrait (`make-portrait.md` Section 4).

---

## 4. Backend Resolution & Normalization Notes

- **Canonical `Person` / `Contributor` table (or slug resolver):**
  - Normalize accents and name variants via an alias table (e.g. `Gašper Ažman` / `Gasper Azman`, `René Ferdinand Rivera Morell` / `Rene Rivera`, `Daniel Gómez Vergel` / `Daniel G Vergel`) so `PaperAuthorship` rows and `isocpp.org` RSS `<title>` ` -- Author` strings collapse cleanly onto one `/people/<slug>/` page.
- **Query sources:**
  - `MonitorEditorial` / `PaperAuthorship` for standards papers and synthetic desk dispatches.
  - `ExternalFeedItem` for aggregated blogs, podcasts, talks, and trip reports.
  - Optional future enrichment: `Organization` affiliation from `PaperAuthorship` (`wg21_site.models.Organization`).
