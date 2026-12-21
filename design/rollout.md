# Deployment, Launch, and Historical Backfill Plan

Operational rollout plan for launching The WG21 Monitor on `staging.wg21.org` and `wg21.org` without risking unreviewed AI output, broken existing routes, or premature live inference runs. Inherits the non-bypassable human approval gate from `principles.md` Section 5 and the database/worker architecture from `backend.md`.

## Phase 1: Pre-January Mailing Staging & Site Checkpoint (Offline December Corpus Only)

**Goal:** Prove the full website, layered CSS cutover, caching, human review workflow, and morning release clock end-to-end before turning on live inference workers.

- **Zero live inference on the server:** Leave all automated LLM and image-generation workers disabled during Phase 1. Populate staging (and then production) solely through `manage.py import_wg21_news` from the vetted offline `wg21-news` bundle.
- **Target initial content slate:**
  - **2026-12 (December post-Buzios) mailing:** All 134 paper editorials, 16:9 graphite artworks, and all 126 contributor and `r-*-desk` synthetic desk profiles + portraits (including ISO/WG21 institutional coverage).
  - **Initial companies & reports (optional subset):** A small starter set of organizations (such as `wg21`, `standard-cpp-foundation`, `bloomberg-lp`, `nvidia`) with transparent logos and Briefer/Staker assessments to exercise the Companies track, Spotlight rotation, and employer badges.
- **Review-gate verification:** Every imported record lands in `pending_review` with candidate images isolated in private storage (`MONITOR_PRIVATE_MEDIA_ROOT`). Reviewers sign off in `/admin/review/`; on staging only (`MONITOR_ALLOW_COOLDOWN_BYPASS=1`), staff use **Expire Cooldowns & Publish Approved** to verify public media promotion, `/monitor/`, `/people/`, `/companies/`, `/conferences/`, and `/` cutover.
- **Zero-empty-boxes production rule:** Until at least one `Editorial` holds a live `PublicationSlot`, `/` keeps rendering the populated legacy `About + Meetings + Donors + Standards Track` layout rather than empty newspaper boxes. Unpopulated Spotlight shelves omit themselves cleanly until their track has approved live items.

## Phase 2: Post-January Mailing Live Pipeline Activation

**Goal:** Turn on the full live inference and publishing loop for the first fresh mailing cycle once Phase 1 is verified stable.

- **Trigger:** Immediately after the **January 2027** WG21 mailing lands (`mailing_detect_tick` + `paperflow` source/Markdown conversion).
- **Pipeline execution:** Run live inference for the January mailing batch (paper editorials, 16:9 graphite artwork, new contributor profiles/portraits, and any queued talk or company runs).
- **Review & morning drip:** Every newly generated artifact enters `/admin/review/` in `pending_review` (identical SQL `PublicationSlot` + `ReviewSignOff` gate; staging cooldown bypass remains disabled on production `wg21.org`). Once approved and past its 24-hour review window, the 08:00 AM `America/Los_Angeles` tick drips approved January editorials at 3 to 4 articles per morning (Governance Slot 1 + rotating categories).

## Phase 3: Reverse-Chronological Monthly Backfill

**Goal:** Fill in historical WG21 mailings gradually after the live January pipeline is running smoothly, moving backward one month at a time without disrupting active coverage.

```mermaid
flowchart LR
  Jan27[2027-01 Live] --> Dec26[2026-12 Seeded]
  Dec26 --> SkipNov[Skip 2026-11]
  SkipNov --> Oct26[2026-10 Backfill]
  Oct26 --> Sep26[2026-09 Backfill]
  Sep26 --> Horizon[Back to C++26]
```

- **Month-by-month backward order (skipping plenary months without a mailing):**
  1. **Skip `2026-11` (November 2026):** Buzios plenary meeting month - no monthly mailing was issued.
  2. **Start backfill at `2026-10` (October 2026)**, then **`2026-09` (September 2026)**, stepping backward one published mailing at a time.
  3. **Stopping horizon (decided iteratively):** Evaluate cost, reviewer throughput, and reader utility after each completed month; target candidate horizon is the start of the **C++26 cycle** (`2023-03` / post-Issaquah), stopping earlier or extending further as warranted.
- **Backfill operational guardrails:**
  - **Same non-bypassable human approval gate:** Every backfilled paper editorial, artwork, and newly discovered contributor profile enters `pending_review` in `/admin/review/` and requires human `ReviewSignOff` before publication.
  - **Front-page isolation:** Active-mailing surfaces (`/` Lead Story, Sub-Leads, Bulletin Strip, Mailing Desk, and Most Debated) stay anchored to the **latest published mailing (`max(mailing_code)`)** so approving older `2026-10` or `2026-09` editorials populates `/monitor/`, `/monitor/<YYYY-MM>/`, `/monitor/<PAPER_ID>/`, and `/people/<slug>/` cleanly without displacing current-cycle front-page coverage.
  - **Base-paper redirect discipline:** `/monitor/<BASE_ID>/` (`302`) always resolves to the highest published revision number (`max(revision_num)`), so backfilling an older `R3` never overrides an already-published `R7`.
  - **Separate backfill budget:** Run historical backfill batches only when the current mailing's review queue is clear, keeping reviewer workload and inference spend bounded to one month at a time.
