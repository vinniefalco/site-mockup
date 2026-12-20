# Paper Editorials Archive and Mailing Contract (`/monitor/`)

Specification for the Papers track archive (`/monitor/`, `/monitor/<YYYY-MM>/`) and the upstream file format produced by `wg21-news`. Inherits URL design, track behavior, human review, and morning drip scheduling from `principles.md`.

## 1. Routes and Filter Controls

- `/monitor/` displays all published paper editorials across ingested mailings in reverse chronological order.
- `/monitor/<YYYY-MM>/` scopes the same archive view to a single mailing month.

The filter bar updates instant results and bookmarkable query parameters (`?q=...&mailing=...&category=...&disposition=...&wg=...`):

- Free-text search matching paper ID, editorial headline, summary, paper authors, and category.
- Mailing selector (All Mailings plus each ingested month) and Disposition selector (All Dispositions, Adopted, Forwarded, Rejected, In Review).
- Working-group pills (All WGs, EWG, LEWG, CWG, LWG, SG, and Plenary).
- Category selector locked to ten values: Core Language, Standard Library, Concurrency & Async, Contracts & Safety, Reflection & Compile-Time, Unicode & Text, Numerics & Performance, Tooling, Modules & ABI, Committee & ISO Process, and C Compatibility.

## 2. Archive Row Anatomy

Archive rows stay text-only so large mailings scan quickly (paginated at 25 to 50 rows on the server):

- Top metadata bar with mailing pill, working-group pill, disposition pill, linked paper ID (`/mailing/<YYYY-MM>/<PAPER_ID>/`) on the left, and clickable category filter link on the right.
- Serif headline opening `/monitor/<PAPER_ID>/` (with `/monitor/<BASE_ID>/` redirecting to the latest published revision).
- One-to-two-sentence `<summary>` rendered with inline code, emphasis, and auto-linked paper numbers.
- Footer listing every paper author linked individually to `/people/<slug>/`, alongside the publication date.

## 3. Upstream `wg21-news` Editorial File Contract

Each source file at `wg21-news/output/<YYYY-MM>/<PAPER_ID>.md` (for default `r-nb-desk` coverage) or `wg21-news/output/<YYYY-MM>/<PAPER_ID>.<desk-route>.md` (for additional cohort-desk coverage via `--desk cpp-dev` or `--desk student`) has three ordered sections:

1. YAML frontmatter above `# {Title}` with paper ID, mailing month, optional `desk_slug` and `desk_route` (defaulting to `r-nb-desk` / `national-body`), paper title, author list, target groups, disposition, category (from the ten values above), `wg21.org` and `open-std.org` URLs, publication date, model identifier, and optional artwork path and alt text (shared across desks on the same paper).
2. Editorial Markdown body opening with `# {Title}` and ending directly on the final prose paragraph. The site attaches the synthetic-persona disclaimer and date-and-model colophon at render time.
3. Four line-anchored XML supplement blocks appended after the prose (`<wire-headline>`, `<summary>`, `<takeaways>`, and `<artwork-caption>`). Because summaries and takeaways contain inline Markdown and C++ angle brackets like `<type_traits>`, parsers extract these blocks with line-anchored regular expressions rather than an XML DOM parser.

Production database tables, lowercase internal paper ID storage, ingestion tasks, and the 3-to-4-per-day morning release algorithm live in `backend.md`.

## 4. Publishing Cadence and Site Reachability

- **Publishing cadence:** When a mailing batch arrives, `wg21-news` generates and fact-checks candidate editorials into `/admin/review/` (`pending_review`). Approved items enter the 24-hour queue and publish at **8:00 AM Pacific** at 3 to 4 articles per day across the month (governance first, then rotating across the ten technical categories).
- **Front-page sample on `/`:** The Lead Story, two Sub-Leads, top Wire ticker entries, and the `#mailing-desk` filterable card shelf (`index.md`).
- **How to reach `/monitor/`:** Click `Editorials` in the top navigation bar on any page, click `Browse All ... Editorials ->` in the `#mailing-desk` disclosure bar on `/`, or click `Editorials` in the header actions of paper and contributor pages.
- **How to reach the authoring desk:** Click the linked desk byline (`Synthetic NB Desk` at `/people/r-nb-desk/`, or `r-dev-desk` / `r-student-desk` on multi-desk landmark papers) on the Lead Story, Wire entries, or article header and docket (`How this desk thinks ->`).
