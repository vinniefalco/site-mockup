# Paper Editorial Detail Page (`/monitor/<PAPER_ID>/`)

Specification for the permanent article page of a single paper editorial. Inherits typography, palette, minimal hand-typable URLs, universal linking, and reader feedback behavior from `principles.md`.

## 1. Purpose and Top Bar

Every editorial headline across the front page, `/monitor/`, `/people/<slug>/`, and `/companies/<slug>/` opens `/monitor/<PAPER_ID>/` (with bare `/monitor/<BASE_ID>/` redirecting to the latest published revision, and legacy `/monitor/<YYYY-MM>/<PAPER_ID>/` redirecting `301` to `/monitor/<PAPER_ID>/`) so 800-to-1,200-word analyses read comfortably at broadsheet measure with direct source links.

Above the article sits a compact action bar with Home (`/`) and Editorials (`/monitor/`) buttons on the left, paired with the `open-std.org` source link and a gold `wg21.org` paper button on the right.

## 2. Two-Column Reader Layout

On desktop the page pairs a wide left reading column with a sticky right docket sidebar, collapsing cleanly to one column on narrow screens:

1. Editorial column (left):
   - Optional compact segmented `Editorial Desk` switcher bar whenever a landmark paper carries multiple published cohort-desk editions (`/monitor/<PAPER_ID>/`, `/monitor/<PAPER_ID>/cpp-dev/`, `/monitor/<PAPER_ID>/student/`).
   - Metadata strip with Synthetic Editorial badge, working-group pills, disposition pill, linked paper ID, and top-right category link.
   - Serif headline (`# {Title}`) and byline strip linking the authoring synthetic desk (`/people/r-nb-desk/`, `/people/r-dev-desk/`, or `/people/r-student-desk/`), publication date, and each paper author (`/people/<slug>/`).
   - Uncropped 16:9 monochrome graphite illustration inside a gold-bordered mat with its `<artwork-caption>` underneath whenever artwork exists for the paper.
   - Recessed three-bullet takeaways box rendered from `<takeaways>`.
   - Body prose set at comfortable reading measure: flowing paragraphs, sparse bold lead-in lines, monospace inline code chips, optional single compact callout list or table, and sanitized C++ angle brackets (`std::optional<T>`, `<type_traits>`) so template syntax always renders as text.
   - Standard synthetic-persona disclaimer and date-and-model colophon rendered at the foot of the article.

2. Paper Docket sidebar (right, sticky):
   - Official paper title, individually linked authors, target subgroups, category link, disposition and mailing month, synthetic desk and model identifier, and external links to `wg21.org` and `open-std.org`.

Signed-in readers see a subtle feedback button on generated sections (`<takeaways>`, `<artwork-caption>`, and prose) opening the in-page feedback modal (`admin.md`).
