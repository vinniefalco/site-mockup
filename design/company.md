# Companies Track, Logos, and Intelligence Reports (`/companies/`)

Specification for the Companies track, covering employer and sponsor dossiers (`/companies/`, `/companies/<company-slug>/`), dedicated Briefer and Staker report pages, transparent logo verification, and the front-page Company Spotlight box. Inherits URL design, track integration, human review, and morning scheduling from `principles.md`.

## 1. Routes and Pages

- `/companies/` lists verified committee employers and sponsors with sector, mapped contributor count, committee seats or sponsorship role, Briefer prognosis badge, and Staker prime-beneficiary badge.
- `/companies/<company-slug>/` presents the organization dossier: framed company logo (or serif monogram fallback), overview, two summary cards linking to its Briefer and Staker reports, affiliated `/people/<person-slug>/` contributors, and aggregated papers and talk reviews.
- `/companies/<company-slug>/briefer/` hosts The Briefer structural assessment (industrial organization analysis, diagnostic battery, compound dynamics, conditional predictions, and references), credited to **Synthetic Analyst Desk** (`/people/synthetic-analyst-desk/`).
- `/companies/<company-slug>/staker/` hosts The Staker stakeholder power map (prime-beneficiary analysis, key judgments, stakeholder dossiers, register, and references), credited to **Synthetic Analyst Desk** (`/people/synthetic-analyst-desk/`).

## 2. Front-Page Company Spotlight and Wire Modes

Following the track contract in `principles.md`, newly published Company dossiers, Briefers, and Stakers emit New Company, Briefer, or Staker entries into The Wire on release morning and take first priority in the right-rail Company Spotlight box.

On mornings without a fresh company launch, Company Spotlight picks the least-recently-featured enriched company and cycles through its available modes (Company Dossier -> Briefer -> Staker) so returning readers see varied angles. Each Spotlight card shows the compact logo tile, company name, active mode pill, verdict badge, one-sentence thesis, contributor and finding counts, a direct link to the featured page, and an All Companies link to `/companies/`.

## 3. Transparent Logos and Contrast Plates

- Pure transparent mark: logo files at `/assets/logos/<company-slug>.svg` (preferred) or `.png` contain only the organization's graphic mark on a transparent background, leaving the organization name and borders to the page template.
- Golden Rectangle frame (1.618:1): because corporate marks are often horizontal, every logo container - dossier hero frame, Company Spotlight tile, Top Meeting Donors badge, and admin preview - uses a 1.618:1 frame with contained scaling and inner breathing room.
- Theme-aware contrast plate: templates paint a soft light alabaster plate behind logos by default in both light and dark themes so dark ink and brand colors stay crisp, with an optional dark-plate setting selectable during `/admin/review/` sign-off for white or gold-filigree marks.
- Blank placeholder fallback: both company dossiers and Briefer/Staker report dockets render the organization's logo if available; until a logo clears review (or while a missing-logo todo awaits staff input), templates render a clean blank Golden Rectangle (1.618:1) placeholder inside the same framed plate so dossiers and reports publish without waiting on artwork.

The static mockup reads existing public Briefer and Staker reports from `wg21-news/reports/` (normalized with YAML frontmatter, zero author-byline leaks, and trailing XML supplements `<wire-headline>`, `<summary>`, and `<takeaways>`) and shows Queued badges where reports are still pending; production models and enrichment workers live in `backend.md`.
