# Companies, Logos, Spotlight & Intelligence Reports (`/companies/`)

Engineering specification for organization dossiers (`/companies/`, `/companies/<company-slug>/`), dedicated **The Briefer** (`.../briefer/`) and **The Staker** (`.../staker/`) report pages, company logo verification, front-page **Company Spotlight** rotation, and news-feed integration.

---

## 1. Routes & Purpose

- **`/companies/`** - Directory of verified WG21 employer and sponsor organizations, showing sector, mapped contributor count, committee seats/sponsorship, **Briefer** prognosis pill, and **Staker** dominant-dynamic pill.
- **`/companies/<company-slug>/`** - Permanent company dossier mirroring `/people/<slug>/`: verified company logo (or monogram fallback inside the gold wainscot frame), overview, 2-up links to its dedicated **Briefer** and **Staker** pages, affiliated `/people/<person-slug>/` contributors, and auto-aggregated WG21 papers/editorials.
- **`/companies/<company-slug>/briefer/`** - Dedicated permanent page for **The Briefer** structural assessment (GFT + industrial organization economics, 45-test battery, compound dynamics, conditional predictions, audit telemetry, references).
- **`/companies/<company-slug>/staker/`** - Dedicated permanent page for **The Staker** stakeholder power-map assessment (Blau-Scott prime-beneficiary test, Key Judgments, numbered dossiers, stakeholder register, references).

---

## 2. Making Companies, Briefers, and Stakers News

Whenever a new `Company` dossier, `Briefer` report, or `Staker` report clears its 24-hour human review window and goes live at **08:00 AM `America/Los_Angeles`**, it publishes as news rather than silently appearing in a directory:

1. **The Wire (front page left column):** Every newly published `Company`, `Briefer`, or `Staker` emits a reverse-chronological Wire entry alongside mailing editorials and Community Wire items, using distinct monospace kickers:
   - `NEW COMPANY` -> links to `/companies/<company-slug>/`
   - `BRIEFER` -> links to `/companies/<company-slug>/briefer/`
   - `STAKER` -> links to `/companies/<company-slug>/staker/`
2. **Front-page Company Spotlight priority:** Any newly published `Company`, `Briefer`, or `Staker` automatically takes the front-page **Company Spotlight** slot for that morning's 08:00 AM PT cycle before rotation resumes across the rest of the catalog.
3. **Bulletin Strip eligibility:** On non-mailing days, a newly released flagship `Briefer` or `Staker` report may occupy one of the three `.breaking-bar` headline slots.

---

## 3. Front-Page Rotating Company Spotlight (`#company-spotlight`)

A dedicated panel in the right column (`.col-right`) of `/` keeps company intelligence visible every day and serves as a natural springboard to `/companies/`:

- **Daily 08:00 AM PT rotation:** Advances once per day at 08:00 AM PT:
  1. If a new `Company`, `Briefer`, or `Staker` launched today, feature it first (`New Today` pill).
  2. Otherwise, pick the least-recently-featured enriched company (`last_spotlighted_at ASC NULLS FIRST`) and cycle through its available showcase modes (`Company Dossier` -> `Briefer` -> `Staker`) so readers see fresh angles without repeating the same card.
- **Card anatomy:**
  - Panel header: `Company Spotlight` + **`All Companies ->`** link (`/companies/`).
  - Compact logo/monogram tile + company name + mode pill (`Company Dossier`, `Briefer`, or `Staker`) + verdict/prognosis badge (`Functional`, `Owner / Business`, etc.).
  - One-sentence thesis or characterization + key telemetry (mapped contributors, findings/judgments).
  - Footer CTA: direct link to the featured page (`Open Dossier ->` / `Read Briefer ->` / `Read Staker ->`) plus an **`All Companies ->`** button.
  - Micro-feedback button (`.feedback-trigger`) for signed-in users (`admin.md`).

---

## 4. Company Logos & Independent Verification

- **Asset path:** `/assets/logos/<company-slug>.svg` (preferred crisp vector) or `/assets/logos/<company-slug>.png`.
- **Pure transparent graphic (no added text or baked-in background):** Every logo asset must be ONLY the company's graphic mark on a transparent canvas - never bake a background box, border, subtitle, or duplicate company name into the logo file, because the template renders the organization name alongside it.
- **Template-provided contrast fill box (`--logo-plate`):** The page template always supplies a theme-aware contrast fill behind transparent logos inside every Golden Rectangle container so any mark remains legible:
  - Default `--logo-plate`: `#f7f4ed` in Archival Light and `#dce2ec` (soft cool alabaster) in Sovereign Dark, guaranteeing strong contrast for dark ink and saturated brand colors without glaring pure white in dark mode.
  - Optional `plate = dark` flag (`--logo-plate-dark`: `#141d2e` / `#162135`) selectable during `/admin/review/` Logo verification for white-only or fine gold-filigree marks (such as `wg21.svg`).
- **Golden Rectangle aspect ratio (`1.618:1`):** Because company logos are frequently horizontal marks, every logo container uses the Golden Rectangle ratio (`aspect-ratio: 1618 / 1000`) with `object-fit: contain` and inner padding:
  - Company dossier hero frame (`.logo-frame` / `.logo-inset`): `220px x 136px` (scales down fluidly on narrow viewports with `max-width: 100%`) inside the stepped gold wainscot border.
  - Front-page Company Spotlight tile (`.spotlight-logo-box`): `78px x 48px` (`1.625:1`).
  - Front-page Top Meeting Donors hero badge (`.donor-hero-logo`): `62px x 38px` (`1.63:1`), linking to `/companies/cpp-alliance/`.
  - Admin review contrast mats: `220px x 136px` golden-rectangle frames on both Archival Light and Sovereign Dark surfaces.
- **Fallback:** While a logo is unacquired or held in review, render a clean 2-3 letter serif monogram + founding line (`BLP · EST. 1981`) inside the same golden-rectangle wainscot frame so company pages are never blocked on logo acquisition.
- **Independent review queue (`admin.md`):** Every newly discovered or updated logo enters `/admin/review/` as a `Logo` item showing:
  - Light-mode and dark-mode rendered previews side by side (verifying legibility and contrast on both `--surface` themes).
  - Source URL and attribution.
  - Standard 24-hour approval countdown (`approved_countdown` -> `queued` -> live at 08:00 AM PT).
- **Missing logo todo:** If company research finishes without a usable logo, the pipeline opens a `missing_logo` entry in the **Missing Info / Todos** queue (`admin.md`) so staff can supply one later.
