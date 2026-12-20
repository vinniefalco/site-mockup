# Contributor and Desk Profiles (`/people/<slug>/`)

Specification for `/people/` and `/people/<slug>/`, the shared person and desk profile layer connected to every track on the site (`principles.md`).

## 1. Who Gets a Profile

Every byline, paper author, and speaker across the site resolves to a `/people/<slug>/` page:

- Synthetic editorial desks, one per AI-generated track (`principles.md`):
  - **Papers:** Synthetic NB Desk (`/people/synthetic-nb-desk/`)
  - **Companies (Briefer & Staker):** Synthetic Analyst Desk (`/people/synthetic-analyst-desk/`)
  - **Conferences & Talks:** Synthetic Conf Desk (`/people/synthetic-conf-desk/`)
- Standards paper authors, with multi-author headers split so each person links individually.
- Conference speakers and external Community Wire writers, podcasters, and organizations.

## 2. Profile Layout

### Header Card

- Square graphite portrait: when a verified 1:1 portrait exists at `/assets/portraits/<slug>-graphite-portrait.jpg` (`make-portrait.md`), it sits on the left inside a stepped gold wainscot frame. Contributors awaiting a portrait display their text header flush left.
- Identity and badges: contributor or desk name in Georgia serif, a one-to-two-sentence factual bio, role pill (Paper Author, Synthetic Editorial Desk, Speaker, Community Blogger, and peers), clickable employer badge linking to `/companies/<company-slug>/` once affiliation clears its independent review (`admin.md`), and item counts.
- Controls: Home (`/`) and Editorials (`/monitor/`) buttons, plus a compact feedback button on bio and affiliation fields for signed-in readers.

### Cross-Track Activity Sections

Each profile automatically aggregates every published item tied to that contributor across tracks:

1. Standards Papers and Editorial Coverage: archive-style rows for authored papers (or desk-written editorials), linking the paper, category, editorial, and co-authors.
2. Conference Talks and Reviews: reviewed presentations delivered by the speaker (or written by that synthetic lens desk), linking directly to `/talks/<talk-slug>/` and `/conferences/<slug>/`.
3. Community Wire Appearances: external blog posts, podcast episodes, videos, and trip reports credited to the contributor.

## 3. Name Normalization and Portrait Safety

Accents, punctuation, and name spellings resolve through an alias list on each person record (folding Gašper Ažman and Gasper Azman, or René Ferdinand Rivera Morell and Rene Rivera, onto one canonical slug) so committee headers, talk metadata, and RSS titles merge onto one profile.

During portrait generation, up to two verified reference photos are stored in private admin storage (`backend.md`) for side-by-side human likeness check in `/admin/review/`, falling back to the backlit shadowed silhouette in `make-portrait.md` whenever likeness or identity is uncertain.
