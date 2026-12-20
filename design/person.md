# Contributor and Synthetic Desk Profiles (`/people/`, `/people/<slug>/`)

Specification for `/people/` and `/people/<slug>/`, the shared contributor and synthetic editorial desk layer connected to every track on the site (`principles.md`).

## 1. Who Gets a Profile

Every byline, paper author, and speaker across the site resolves to a `/people/<slug>/` page:

- **Synthetic editorial desks** (`kind: synthetic-desk`), using Isaac Asimov's `r-` (*Robot*) route prefix (`principles.md`):
  - `Synthetic NB Desk` (`/people/r-nb-desk/`) - monthly mailing paper editorials and National Body cohort talk reviews.
  - `Synthetic Dev Desk` (`/people/r-dev-desk/`) - Working C++ Engineer cohort talk reviews and landmark paper analyses distinguishing mid-level and senior production realities.
  - `Synthetic Student Desk` (`/people/r-student-desk/`) - C++ Student cohort talk reviews and learner-facing explainers.
  - `Synthetic Analyst Desk` (`/people/r-analyst-desk/`) - organizational Briefer assessments and Staker power maps.
  - `Synthetic Conf Desk` (`/people/r-conf-desk/`) - conference announcements, previews, and event dispatches.
- **Standards paper authors**, with multi-author headers split so each person links individually.
- **Conference speakers and external Community Wire writers, podcasters, and organizations.**

## 2. Directory and Profile Layout

### Directory Page (`/people/`)

`/people/` opens with a dedicated **Synthetic Editorial Desks** showcase grid presenting all active `r-*-desk` robot personas side by side (1:1 robot portrait, desk title, viewpoint badge, overview summary, item counts, and a direct `How this desk thinks ->` link), followed by the searchable/alphabetical directory of human contributors and community sources.

### Profile Header Card (`/people/<slug>/`)

- **Square graphite portrait:** when a verified 1:1 portrait exists at `/assets/portraits/<slug>-graphite-portrait.jpg` (`make-portrait.md`), it sits on the left inside a stepped gold wainscot frame. Contributors awaiting a portrait display their text header flush left.
- **Identity and badges:** eyebrow (`Synthetic Editorial Desk` for `r-*-desk` personas, `Contributor Profile` for human contributors), name in Georgia serif, overview bio (concise 1-2 sentences on human profiles; unbounded length allowed on synthetic desks), role pill, viewpoint or origin pill, clickable employer badge linking to `/companies/<company-slug>/` once affiliation clears its independent review (`admin.md`), and cross-track item counts.
- **Controls:** Home (`/`), All People & Desks (`/people/`), and Editorials (`/monitor/`) navigation buttons, plus a compact feedback button on bio and affiliation fields for signed-in readers.

### Mandatory Synthetic Desk Disclosure (`#how-this-desk-thinks`)

Every `r-*-desk` profile renders a prominent **How This Desk Thinks** section (`id="how-this-desk-thinks"`) directly below the header card from the `<perspective>` block in `wg21-news/people/r-<name>-desk.md`. This section has no length cap and presents:

1. Two or more plain-English paragraphs stating what analytical viewpoint the desk models, its independence from ISO and real-world organizations, and the public primary records it relies on.
2. A bulleted checklist of what the desk inspects on every paper, talk, or organization.
3. A structured table showing what earns credit, what raises a flag, and the explicit boundaries of the desk's scope (giving readers full transparency into its priorities while keeping internal behavioral dossiers and raw prompts private).

### Cross-Track Activity Sections

Each profile automatically aggregates every published item tied to that contributor or desk across tracks:

1. **Standards Papers and Editorial Coverage:** archive-style rows for authored papers (or `r-nb-desk`, `r-dev-desk`, and `r-student-desk` mailing editorials), linking the paper, category, editorial, and co-authors.
2. **Conference Talks and Editorial Reviews:** reviewed presentations delivered by the speaker or authored by that cohort desk (`r-nb-desk`, `r-dev-desk`, `r-student-desk`), linking directly to `/talks/<talk-slug>/<desk-route>/` and `/conferences/<slug>/`.
3. **Institutional Intelligence Reports:** Briefer and Staker reports authored by `r-analyst-desk`.
4. **Community Wire Appearances:** external blog posts, podcast episodes, videos, and trip reports credited to the contributor.

## 3. Name Normalization, Aliases, and Portrait Safety

Accents, punctuation, name spellings, and legacy desk slugs resolve through an alias list on each record (folding Gašper Ažman and Gasper Azman onto `gasper-azman`, and `synthetic-nb-desk` or `R. NB Desk` onto `r-nb-desk`) so committee headers, talk metadata, RSS titles, and `301` redirects merge cleanly onto one canonical profile.

During human contributor portrait generation, up to two verified reference photos are stored in private admin storage (`backend.md`) for side-by-side human likeness check in `/admin/review/`, switching to the backlit shadowed silhouette in `make-portrait.md` whenever likeness or identity is uncertain.

## 4. Publishing Cadence and Site Reachability

- **Publishing cadence:** Contributor bios, portraits, robot desk art, and employer affiliations clear `/admin/review/` independently (`pending_review` -> 24-hour queue -> **8:00 AM Pacific** release) so profiles go live promptly while employer links attach once verified.
- **Front-page sample on `/`:** Every track on `/` credits linked `/people/<slug>/` profiles - the Lead Story byline, Wire item credits, Most Debated author lists, Mailing Desk cards, `#conference-spotlight` desk pill, and Community Wire author links.
- **How to reach `/people/`:** Click `People` in the top navigation bar on any page, click `Editorial Desks & People ->` in the `#mailing-desk` disclosure bar on `/`, or click `All People & Desks` in the header actions of any `/people/<slug>/` profile.
- **How to reach `#how-this-desk-thinks`:** Open `/people/` and click any card in the **Synthetic Editorial Desks** showcase grid, or click any `r-*-desk` byline, Wire credit, or `How this desk thinks ->` docket link on an article, Briefer/Staker report, conference dispatch, or talk review.
