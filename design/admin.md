# Administrative Review and Publication Console (`/admin/review/`)

Operational specification for the human review console, 24-hour sign-off and comment windows, portrait and logo verification, reader feedback triage, missing-info todos, and the `/admin/queue/` release preview. Inherits overarching review and 8:00 AM Pacific publication rules from `principles.md`; database tables and Celery workers live in `backend.md`.

## 1. Access and Two-Clock State Machine

The Admin header link, `/admin/review/`, and `/admin/queue/` are accessible only to authenticated members of the review group (`wg21_monitor_review`). Pending rows appear in a randomized order per reviewer session (with a manual Shuffle button) so multiple reviewers naturally spread across the backlog. Every approval, rejection, and note records the reviewer and timestamp.

```mermaid
stateDiagram-v2
    [*] --> PendingReview: New draft
    PendingReview --> Approval24h: First approve
    Approval24h --> Queued: 24h elapsed
    PendingReview --> Reject24h: Any reject
    Approval24h --> Reject24h: Any reject
    Reject24h --> Regenerating: 24h notes
    Reject24h --> Approval24h: Shadowed img
    Regenerating --> PendingReview: Next draft
    Queued --> Published: 8am PT tick
```

- First approval moves an item from pending review into a 24-hour approval countdown; additional sign-offs join without resetting the clock, and once 24 hours pass without objection the item enters the publication queue.
- Any rejection (even during countdown or while queued) moves the item into a 24-hour comment-collection window. When that window closes, all reviewer notes bundle into one targeted regeneration run that produces a new draft revision for fresh review.
- Manual hold pauses an item outside active rotation until a reviewer restores or supersedes it.

## 2. Review Queue Console (`/admin/review/`)

Filter tabs slice the queue by state (All, Pending Review, 24h Approval, 24h Rejection, Queued, Withheld) and by artifact type (Editorial, Artwork, Person, Affiliation, Company, Logo, Briefer, Staker, Conference, Talk Review).

Approval and rejection buttons use unmistakable high-contrast colors distinct from the muted editorial palette: a bright green checkmark approves, a bright red X rejects, and a bright orange comment action opens the feedback box for items collecting regeneration notes.

Clicking any row opens its full rendered preview:

- Paper editorials, conference dispatches, and talk reviews render in their full broadsheet reader layout with thumbnail or graphite artwork, takeaways, linked `r-*-desk` byline, and colophon.
- Contributor and synthetic desk profiles show the generated 1:1 graphite portrait, bio, and (for `r-*-desk` personas) the mandatory `How This Desk Thinks` disclosure beside the 1 to 2 private reference photos (`/admin/review/portrait-ref/<uuid>/`) on human contributors, with a one-click Use Shadowed Fallback action when human likeness is uncertain.
- Employer affiliations preview independently of the contributor profile so holding an unconfirmed employer leaves the contributor page free to publish.
- Company logos preview inside Golden Rectangle (1.618:1) mats across both Archival Light and Sovereign Dark surfaces, with a toggle between light and dark contrast plates before sign-off.

## 3. Publication Queue Preview (`/admin/queue/`) and Staging Cooldown Controls

Displays the upcoming 8:00 AM Pacific daily release slates chosen by the deterministic scheduler (`backend.md`): 3 to 4 mailing editorials per day (governance first, then rotating categories), alongside queued entity, report, conference, and talk-desk releases and that morning's Company and Conference Spotlight selections. Note: whether queued non-paper tracks (Conferences, Talk Reviews, Companies, Briefers, Stakers) drip at 1 per day per track, flush together at 8:00 AM PT, or wait for a manual release button in `/admin/queue/` is tracked as an open design decision in `principles.md` Section 6.

**Staging-only cooldown fast-forward (`MONITOR_ALLOW_COOLDOWN_BYPASS=1`, disabled on `wg21.org`).** Because every environment enforces the non-bypassable human approval gate (`principles.md` Section 5), staging and local checkouts expose a dedicated staging action bar in `/admin/review/` and `/admin/queue/` for `wg21_monitor_review` members. Pressing **Expire Cooldowns & Publish Approved** advances only items that already hold a human `ReviewSignOff` approval (`approved_countdown` -> `queued`) and runs the publication step on `queued` items so QA can verify live pages immediately after approving them in `/admin/review/`. Items in `pending_review`, `rejected_collecting`, or `withheld` stay untouched until a human reviewer approves them.

## 4. Reader Feedback Triage and Missing-Info Todos

Signed-in readers can click the small feedback button on any generated section to submit a note tied to that page and element. Submissions arrive in `/admin/review/` for human triage:

1. A reviewer edits the note into clean, concise context before queueing a fresh inference run, keeping raw reader text out of model prompts.
2. On employer-change reports, an async lookup re-checks the contributor's current affiliation. If a new employer is confirmed, a fresh affiliation item enters pending review (and queues company, logo, Briefer, and Staker generation when the organization is new).
3. If the check confirms the contributor left the old employer while the new employer remains unconfirmed, the stale link is tombstoned immediately and an open todo appears in the Missing Info tab (missing employer, ambiguous identity, missing logo, missing company report), where reviewers can attach a verified URL to re-run inference or mark the item intentionally unlinked.
