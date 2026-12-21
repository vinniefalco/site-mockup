# Prompt Migration and Live Inference Integration (`monitor/inference/`)

Engineering implementation guide for migrating the prompt specifications, cohort dossiers, and `cursor-sdk` generation workflows from `wg21-news` into `wg21-website` as the single source of truth for **The WG21 Monitor**. Builds directly on the database schema and three-phase worker rules in `backend.md`, the review console in `admin.md`, the non-bypassable human approval gate in `principles.md` Section 5, and the Phase 2 launch milestone in `rollout.md`.

## 1. Goal and Architectural Principles

`wg21-website` is a permanently private repository (`cppalliance/wg21-website`). Moving the prompt assets and inference runners into `monitor/` eliminates cross-repo prompt drift, removes the offline `wg21-news` git round-trip, and enables two production workflows on the same engine:

1. **Scheduled monthly generation (Phase 2 of `rollout.md`):** Generating paper editorials, fact-checks, XML supplements, 16:9 graphite artwork, contributor bios/portraits, and front-page `curation_rank` directly from `paperstore` and `EvalDocument` into `ArtifactRevision` + `ReviewItem(state="pending_review")`.
2. **Pooled reader feedback and ground-truth regeneration:** Appending signed-in reader feedback into per-item pools, synthesizing notes into a reviewer-editable brief, optionally running a web-research verification pass or accepting reviewer ground truth, and deterministically regenerating all affected artifacts.

Four invariants bind every change in this guide:

- **Single source of truth:** Never keep duplicate copies of prompts in both `wg21-news` and `wg21-website`. Once moved into `monitor/prompts/`, `wg21-website` owns them.
- **No public static exposure:** Prompts, cohort dossiers, and ISO references live strictly server-side inside `monitor/prompts/` (never under `static/` or `templates/`). When the team later chooses to publish selected prompts on the site, a dedicated Django view renders only the chosen files.
- **Prompt-injection isolation:** Raw reader feedback enters only a locked-down, tool-free synthesis step whose draft lands in `/admin/review/`. Only human-approved `curated_context` or `VerifiedFact` records ever enter web research or artifact generation prompts.
- **Non-bypassable human approval gate:** Every inference run writes candidate drafts into `pending_review` and candidate images into `MONITOR_PRIVATE_MEDIA_ROOT`. Live public pages read strictly through `PublicationSlot` backed by a human `ReviewSignOff(decision="approve")`.

---

## 2. File Migration Map (`wg21-news` -> `wg21-website`)

### 2.1 Prompt Assets, Cohort Dossiers, and References (591 KB total)

Move all 12 files from `wg21-news/data/` into `monitor/prompts/` using the layout below. Naming cohort files after `Person.desk_route` lets the loader resolve any desk dossier directly from `desk.desk_route`, and `Dockerfile` already ships the directory via `COPY monitor ./monitor`.

```text
monitor/prompts/
  art-style.md
  curation.md
  fact-check.md
  make-artwork.md
  make-portrait.md
  write-article.md
  write-supplement.md
  write-talk-review.md
  cohorts/
    national-body.md           # moved from wg21-news/data/cohort-national-body.md (r-nb-desk)
    cpp-dev.md                 # moved from wg21-news/data/cohort-cpp-worker.md (r-dev-desk)
    student.md                 # moved from wg21-news/data/cohort-cpp-student.md (r-student-desk)
  references/
    ISODirectives2026-part1.md # moved from wg21-news/data/ISODirectives2026-part1.md
```

Keep `wg21-news/output/`, `wg21-news/people/`, `wg21-news/talks/`, and `wg21-news/reports/` (over 127 MB of historical generated Markdown and JPGs) out of `wg21-website`. Do not add `wg21-news` as a git submodule (high confidence - avoids dragging 127 MB of generated images into CI and Docker builds). During any transition window where `wg21-news/scripts/` still runs offline, point it at `wg21-website/monitor/prompts/` via an environment variable or `--prompts-dir` flag.

### 2.2 Disposition of `wg21-news/scripts/`

| Source file in `wg21-news/scripts/` | Action | Target in `wg21-website` | Engineering notes |
|---|---|---|---|
| `feeds.py` | Leave behind | Already in `monitor/feeds.py` | Django version already includes SSRF IP checks, 2 MB streaming cap, ETag/Last-Modified, DB storage, and 20-minute Celery polling. |
| `frontmatter.py` | Leave behind | Already in `monitor/markup.py` & `monitor/constants.py` | Live workers write structured JSON directly to `ArtifactRevision.payload`; only carry over the 10-category first-pass classifier helper if needed by `curation.py`. |
| `backfill_frontmatter.py`, `import_agora_html.py`, `seed_from_mockup.py` | Leave behind | Retire in `wg21-news` | One-time offline migration helpers for static files. |
| `curation.py` | Port directly | `monitor/curation.py` | Pure deterministic scoring (`score_editorial_for_front_page`, ~200 lines); populates `Editorial.curation_rank` in Django with zero LLM cost. |
| `image_utils.py` | Port helpers | `monitor/inference/media.py` | Keep `make_media_tool_approval_handler` and output-image discovery/normalization; drop Windows `winreg` key lookup and reuse `monitor/services.py` for Pillow EXIF stripping and private staging. |
| `generate_mailing.py` | Adapt | `monitor/inference/editorial.py` & `client.py` | Drop `Wg21McpClient` HTTP fetch of our own site and drop `git_commit_and_push`; read source papers from local `paperstore` / `EvalDocument` and commit via `submit_candidate_revision`. |
| `people.py` | Adapt | `monitor/inference/people.py` | Keep author-name normalization, `FALLBACK_ALIAS_OVERRIDES`, `<person-result>` parser, and bio/portrait prompt builder; write results through `submit_candidate_revision` + `stage_portrait_reference`. |
| `artwork.py` | Adapt | `monitor/inference/artwork.py` | Keep KV-prefix-cached `build_artwork_prompt` (`art-style.md` + `make-artwork.md` first) and `<artwork-result>` YAML parser; stage winning 16:9 JPG into private media storage. |

---

## 3. Target Django Package Layout (`monitor/inference/`)

Create one cohesive package under `monitor/inference/` keeping prompt loading, SDK transport, output validation, and Django ORM persistence cleanly separated:

```text
monitor/
  curation.py             # ported deterministic front-page salience scorer
  cascade.py              # deterministic dependency map for affected-artifact fan-out
  prompts/                # migrated markdown prompts, cohorts/, and references/
  inference/
    __init__.py
    prompts.py            # file loader, VerifiedFact injection, prompt_sha256 hasher
    client.py             # cursor-sdk AsyncClient wrapper, retries, temp-dir sandbox
    media.py              # tool-approval handler + generated image extraction/staging
    editorial.py          # draft -> adversarial fact-check -> 4-tag XML supplement runner
    people.py             # contributor bio, affiliation check, and 1:1 portrait runner
    artwork.py            # 16:9 graphite artwork runner (1-image or 10-image tournament)
    feedback.py           # synthesize_feedback (tool-free) and verify_claim (web-search)
    handlers.py           # job_type dispatcher invoked by Celery run_inference_job
```

### Key Preservation Rules While Adapting the Runners

1. **Preserve KV prefix caching order:** In `artwork.py` and `people.py`, always assemble static `art-style.md` + task specification (`make-artwork.md` / `make-portrait.md`) + fixed execution rules **first**, placing the dynamic target entity and editorial text at the tail so repeated jobs in a batch hit the model's KV prefix cache.
2. **Preserve the three-step editorial quality gate:** Keep `generate_mailing.py`'s exact sequence in `monitor/inference/editorial.py`:
   - Step 1: Draft article with `cohorts/<desk_route>.md` + `write-article.md` (with `references/ISODirectives2026-part1.md` available for targeted `Grep` when ISO procedure is discussed).
   - Step 2: Run adversarial `fact-check.md` against the draft and source paper markdown; parse `VERDICT: PASS` / `VERDICT: FAIL` and loop minimal corrections up to 2 retries on `FAIL`.
   - Step 3: Run `write-supplement.md` strictly against the finalized prose to produce `<wire-headline>`, `<summary>`, `<takeaways>`, and `<artwork-caption>`.
3. **Preserve hard output validation:** Port `clean_and_validate_article` (must start with `# Title`, >= 1,200 characters, zero em dashes, zero double dashes outside URLs/tables/comments, zero `AI`/`LLM` occurrences, zero closing footer) and validate supplements via `monitor/markup.py` before accepting a candidate revision.
4. **Compute deterministic `prompt_sha256`:** In `monitor/inference/prompts.py`, hash the exact ordered tuple of prompt filenames and contents used by a job and store the hex digest on `InferenceJob.prompt_sha256` and `ArtifactRevision.prompt_sha256` so staff can query which live pages predate any prompt upgrade.
5. **Inject active `VerifiedFact` rows into every prompt:** Before dispatching `editorial.py`, `people.py`, or company/conference regenerations, append a `## Verified Ground-Truth Facts (Authoritative)` section listing all active `VerifiedFact` rows for that `target_key` (and linked people/organizations) so future regenerations never revert accepted corrections.

---

## 4. Database Additions (Additive on Top of `backend.md`)

`monitor/models.py` already contains `InferenceFeedback`, `InferenceJob`, `ArtifactRevision`, `ReviewItem`, `ReviewSignOff`, `MissingDataTodo`, and `PersonAffiliation`. Add only two small models and two nullable foreign keys in one additive migration:

1. **`FeedbackPool`** - groups reader notes for one site entity into a single reviewable triage unit:
   - `id` (`UUIDField`, primary key), `target_key` (`CharField(max_length=256, db_index=True)`), `page_path` (`CharField(max_length=512)`).
   - `status` (`TextChoices`: `collecting`, `synthesizing`, `ready_for_review`, `researching`, `queued`, `resolved`, `dismissed`).
   - `synthesized_brief` (`TextField(blank=True)`) - draft combined block produced by the tool-free synthesis job.
   - `curated_context` (`TextField(blank=True)`) - reviewer-edited/approved context text (the only text permitted to leave triage).
   - `is_ground_truth` (`BooleanField(default=False)`) - set when a reviewer accepts the claim directly without web research.
   - `research_verdict` (`CharField(max_length=24, blank=True)`: `confirmed`, `refuted`, `inconclusive`, or empty) and `research_report` (`JSONField(default=dict, blank=True)` holding `{summary, citations: [{url, quote}]}`).
   - `triaged_by` (`ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT)`), `triaged_at`, `created_at`, `updated_at`.
   - Partial `UniqueConstraint(fields=["target_key"], condition=Q(status__in=["collecting", "synthesizing", "ready_for_review", "researching"]), name="uniq_monitor_open_feedback_pool_target")` ensuring one active pool per entity.
2. **`VerifiedFact`** - durable ground-truth overrides that persist across future regenerations:
   - `id` (`UUIDField`, primary key), `target_key` (`CharField(max_length=256, db_index=True)`), `fact_kind` (`TextChoices`: `employer_change`, `identity_alias`, `factual_correction`, `affiliation_removed`, `general`).
   - `statement` (`TextField`), `evidence_url` (`URLField(max_length=1024, blank=True)`), `source_pool` (`ForeignKey(FeedbackPool, null=True, blank=True, on_delete=models.SET_NULL)`), `accepted_by` (`ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)`), `is_active` (`BooleanField(default=True, db_index=True)`), `created_at`.
3. **Nullable links on existing tables:**
   - Add `pool = models.ForeignKey(FeedbackPool, null=True, blank=True, on_delete=models.SET_NULL, related_name="feedback_items")` on `InferenceFeedback`, populated automatically inside `submit_reader_feedback` via `get_or_create` on the open pool for `target_key`.
   - Add `source_pool = models.ForeignKey(FeedbackPool, null=True, blank=True, on_delete=models.SET_NULL, related_name="inference_jobs")` on `InferenceJob` (keeping `source_feedback` for backward compatibility).

---

## 5. End-to-End Workflows

### 5.1 Pooled Reader Feedback -> Synthesize -> Research / Ground Truth -> Regenerate

```mermaid
flowchart LR
  note["Reader Note"] --> pool["FeedbackPool"]
  pool --> synth["Synthesize"]
  synth --> triage["Admin Triage"]
  triage -->|verify| research["Research Pass"]
  research --> triage
  triage -->|accept| fact["VerifiedFact"]
  fact --> cascade["Cascade Map"]
  cascade --> regen["Regenerate"]
  regen --> gate["24h Review"]
```

Step-by-step execution:

1. **Append to pool:** A signed-in reader submits feedback via `POST /monitor/feedback/`. `submit_reader_feedback` attaches the `InferenceFeedback` row to the entity's open `FeedbackPool` (creating one if none is open).
2. **Synthesize into one cohesive brief (`job_type="synthesize_feedback"`):** A reviewer clicks **Synthesize Notes** on the pool card in `/admin/review/?state=feedback` (or an optional 15-minute beat tick synthesizes any pool with un-synthesized `NEW` notes). The synthesis agent runs **with all external tools disabled** (no web search, no shell, no file writes, no MCP), compressing the raw notes into a neutral, deduplicated draft saved in `FeedbackPool.synthesized_brief`. The reviewer reads the raw notes beside the draft and edits `curated_context`.
3. **Branch A - Run Research Pass (`job_type="verify_claim"`):** The reviewer clicks **Run Research Pass** on the approved `curated_context`. The worker launches a `cursor-sdk` agent with web search enabled to verify every factual claim against public primary records (WG21 papers, conference programs, official company/org pages, LinkedIn/GitHub profiles). It returns strict JSON (`{verdict, summary, citations: [{url, quote}]}`) saved on `FeedbackPool.research_report`.
   - `confirmed`: citations render on the pool card; the reviewer clicks **Confirm & Regenerate** (storing a `VerifiedFact` and fanning out regeneration jobs).
   - `refuted`: citations render on the pool card; the reviewer clicks **Dismiss Pool**.
   - `inconclusive` (on an employer-change claim): the handler automatically calls `tombstone_person_affiliation(...)`, purges affected edge-cached pages, and opens one `MissingDataTodo(MISSING_EMPLOYER)` per `backend.md` Section 3.
4. **Branch B - Accept as Ground Truth (`is_ground_truth=True`):** When the reviewer already knows a claim is true (for example, a contributor confirmed a job change directly), the reviewer clicks **Accept as Ground Truth & Regenerate**, skipping `verify_claim`. Django saves a `VerifiedFact` row inside `transaction.atomic()` and immediately queues the selected regeneration jobs.
5. **Three-phase fenced execution (`run_inference_job`):**
   - **Phase 1 (short DB tx):** Create `InferenceJob` row(s) with deterministic `idempotency_key` and `base_revision_number`, then enqueue `run_inference_job.delay(str(job.id))` inside `transaction.on_commit(partial(...))`.
   - **Phase 2 (outside any DB tx):** Execute the `cursor-sdk` runner inside a fresh `tempfile.TemporaryDirectory`, parse and validate output (`monitor/markup.py`), and record `model_id`, `input_tokens`, `output_tokens`, `prompt_sha256`, and `outcome_summary`.
   - **Phase 3 (short fenced DB tx):** Re-check `entity.latest_revision_number == job.base_revision_number`; if equal, call `submit_candidate_revision(...)` (and stage candidate images in `MONITOR_PRIVATE_MEDIA_ROOT`) so the new draft opens in `PENDING_REVIEW`; if a newer revision landed meanwhile, mark the job `SUPERSEDED` without overwriting.

### 5.2 Deterministic Cascade Map (`monitor/cascade.py`)

Do not ask a model to decide which downstream artifacts to regenerate (high confidence - deterministic rules prevent runaway token spend and guarantee consistent cross-track updates). Implement `resolve_cascade_targets(target_key, change_kind, *, metadata=None)` in `monitor/cascade.py` and render its output as checkboxes on the reviewer's **Confirm & Regenerate** form:

| Change kind | Automatic DB actions (atomic) | Pre-checked regeneration jobs | Optional unchecked-by-default jobs |
|---|---|---|---|
| **Employer change** (`Person` moves from Org A to Org B) | Supersede/tombstone `PersonAffiliation(person, A)`; create `PersonAffiliation(person, B)` (in `pending_review`, or human-verified if ground truth). | `regenerate_person` (bio references current employer). If Org B is new: `generate_company_dossier`, `generate_company_report` (Briefer + Staker), plus `MissingDataTodo(MISSING_LOGO)`. | Refresh `CompanyDossier` / `CompanyReport` for Org A and Org B. Note: `/people/<slug>/` and `/companies/<slug>/` already aggregate authored papers and talks via SQL, so paper editorials and talk reviews only need regeneration if their prose explicitly named Org A. |
| **Affiliation removed / inconclusive** | Call `tombstone_person_affiliation(...)`, open `MissingDataTodo(MISSING_EMPLOYER)`, trigger `edge_cache.request_purge`. | `regenerate_person` (remove stale employer mention from bio). | Org A `CompanyDossier` refresh. |
| **Person name / alias fix** | Append previous slug to `Person.alias_slugs` (for `301` redirect) and update `aliases`. | `regenerate_person` (bio/header). | None (author links resolve dynamically from `Person`). |
| **Editorial / TalkReview / Conference / CompanyReport factual fix** | Record `VerifiedFact` on that `target_key`. | Regenerate that single target (`regenerate_editorial`, `regenerate_talk_review`, `regenerate_conference`, or `regenerate_company_report`). | `regenerate_artwork` (only if the factual error affected the illustration or `<artwork-caption>`). |
| **Artwork / portrait likeness rejection** | Existing 24-hour `REJECTED_COLLECTING` comment window bundles `ReviewComment` notes. | `regenerate_artwork` or `regenerate_portrait` (or one-click **Use Shadowed Fallback** on portraits). | None. |

### 5.3 Monthly Mailing and Multi-Desk Generation (Phase 2 of `rollout.md`)

Replace the offline `wg21-news/scripts/generate_mailing.py` batch loop with a Django management command (`manage.py monitor_generate_mailing <YYYY-MM> [--desk national-body|cpp-dev|student] [--papers P1,P2] [--artwork] [--people] [--curate]`) and an optional Celery trigger hooked after `paperlint_convert_step`:

1. Read qualifying P-papers and converted `paper.md` directly from local `paperstore` (`wg21_site.vendor_pipelines.get_paperflow_backend()`) and `EvalDocument` instead of calling `https://wg21.org/mailing/mcp` over the public internet.
2. For cross-referenced older papers mentioned inside a proposal, attach the internal Docker `paper-mcp` service (`http://paper-mcp:8002/mailing/mcp` via `HttpMcpServerConfig`) using an internal bearer token from `secrets/paper-mcp-keys`.
3. Fan out one `InferenceJob` per paper/person/artwork onto `{QUEUE_PREFIX}_inference` so retries, progress tracking, and token accounting live in Postgres rather than an interactive terminal session.
4. Run `monitor/curation.py` deterministically once a mailing's candidate editorials are staged to populate `Editorial.curation_rank` automatically.

---

## 6. Worker, Docker, and `cursor-sdk` Runtime Architecture

### 6.1 Dedicated Celery Queue and Compose Service

Add a dedicated queue and worker service in `config/settings.py` and `docker-compose.yml` so multi-minute inference jobs never block `purge_edge_cache`, RSS polling, or morning publication ticks:

- **Queue setting:** `CELERY_INFERENCE_QUEUE = f"{QUEUE_PREFIX}_inference"` routed exclusively for `"monitor.tasks.run_inference_job"` and `"monitor.tasks.monitor_feedback_synthesize_tick"`.
- **Worker service (`worker-inference`):**
  - Command: `celery -A config worker -Q ${CELERY_QUEUE_PREFIX:-wg21_dev}_inference -l info --concurrency=${MONITOR_INFERENCE_CONCURRENCY:-2} --prefetch-multiplier=1`
  - Timeouts: `soft_time_limit=600`, `time_limit=720`, `stop_grace_period: 15m`, `acks_late=True`.
  - Secret isolation: pass `CURSOR_API_KEY` (and `PAPER_MCP_INTERNAL_TOKEN` if used) **only** to `worker-inference`, explicitly blanking `CURSOR_API_KEY: ""` on `web`, `worker`, `worker-export`, `worker-convert`, and `beat` (matching the existing pattern for `TALKTRON_GATEWAY_API_KEY` and `CLOUDFLARE_API_TOKEN` in `docker-compose.yml`).

### 6.2 `cursor-sdk` Runtime Choice (Required Decision Before Dockerfile Edit)

The existing `wg21-news/scripts/` runners use `cursor-sdk` (`cursor-sdk>=1.6.1,<2`) with `LocalAgentOptions`, which spawns the local Cursor agent CLI binary. Before adding `worker-inference` to `Dockerfile`, choose one of two deployment options:

1. **Dedicated `worker-inference` image stage with Cursor CLI installed (Local runtime):** Keeps exact parity with `wg21-news/scripts/` (local file reads of `monitor/prompts/`, `Grep` over `ISODirectives2026-part1.md`, local `GenerateImage` writing into the job's `TemporaryDirectory`, and zero public repo exposure). Build it as a small extension target or separate `Dockerfile.inference` so the base `web` image stays lean (high confidence - matches proven `wg21-news` execution behavior verbatim).
2. **`cursor-sdk` Cloud runtime:** Avoids installing the CLI binary in Docker, but requires packaging/uploading workspace context and image artifacts per job rather than reading local `paperstore` and `monitor/prompts/` directly from disk. Prefer Option 1 unless host security policy prohibits the CLI binary in the worker container (medium confidence - Option 1 has lower integration friction with local `paperstore` and image generation).

### 6.3 Tool-Approval Sandbox and Operational Guardrails

- **Tool approvals (`monitor/inference/client.py`):**
  - `synthesize_feedback`: run with zero filesystem/shell/web/MCP tools enabled (pure text compression).
  - `editorial`, `verify_claim`, `people`, `artwork`: reject every `DeleteToolApprovalRequest`; allow `WriteToolApprovalRequest` strictly inside the job's ephemeral `TemporaryDirectory` (`resolved.is_relative_to(job_scratch)`); block writes anywhere in `/app` or `MEDIA_ROOT`.
- **Master switch and spend caps (`config/settings.py`):**
  - `MONITOR_INFERENCE_ENABLED = env.bool("MONITOR_INFERENCE_ENABLED", default=False)` - stays `False` during Phase 1 of `rollout.md`; when `False`, `run_inference_job` exits cleanly without calling `cursor-sdk`, while `/admin/review/` still records queued `InferenceJob` intents.
  - `MONITOR_INFERENCE_DAILY_CAP = env.int("MONITOR_INFERENCE_DAILY_CAP", default=200)` - circuit breaker checked before dispatching jobs so a bug or feedback burst cannot burn unbounded API spend.
  - `MONITOR_INFERENCE_MODEL = env.str("MONITOR_INFERENCE_MODEL", default="gemini-4-neon")` with configurable `context` (`"1m"`) and `reasoning_effort` (`"medium"`), logged verbatim on `InferenceJob.model_id` and `ArtifactRevision.model_id`.
- **Stuck-job watchdog:** Extend `monitor_morning_publish_tick` (or a small 5-minute watchdog on the default queue) to mark `InferenceJob(status="running")` rows older than 20 minutes as `FAILED` via atomic `QuerySet.update(...)` so dead workers never strand pools in `synthesizing` or `researching`.

---

## 7. Phased Implementation Plan for the Engineering Team

Ship the integration as five small, independently testable PRs on `develop` (keeping `MONITOR_INFERENCE_ENABLED=False` until Phase 2 of `rollout.md`):

| PR | Deliverable | Key files | Effort |
|---:|---|---|---:|
| **PR 1** | Move all 12 files from `wg21-news/data/` into `monitor/prompts/`, port `monitor/curation.py`, and build `monitor/inference/prompts.py` (loader, `VerifiedFact` injection, `prompt_sha256` hashing) with unit tests. | `monitor/prompts/**`, `monitor/curation.py`, `monitor/inference/prompts.py` | 1 day |
| **PR 2** | Add `FeedbackPool` and `VerifiedFact` models + additive migration, update `submit_reader_feedback` to append into open pools, and update `/admin/review/?state=feedback` to group notes per `target_key` with **Synthesize**, **Research**, and **Accept as Ground Truth** controls + cascade checkboxes. | `monitor/models.py`, `monitor/migrations/0010_*`, `monitor/services.py`, `monitor/views/admin.py`, `templates/monitor/admin_review.html.j2` | 1 to 2 days |
| **PR 3** | Build `monitor/inference/client.py`, `media.py`, `feedback.py` (`synthesize_feedback`), `editorial.py`, `people.py`, `artwork.py`, `handlers.py`, Celery task `run_inference_job`, `worker-inference` Compose service, and stuck-job reaper. | `monitor/inference/**`, `monitor/tasks.py`, `config/settings.py`, `docker-compose.yml`, `Dockerfile` | 2 to 3 days |
| **PR 4** | Add `verify_claim` web-research pass (citations + inconclusive employer auto-tombstone + `MissingDataTodo`) and `monitor/cascade.py` deterministic fan-out from reviewer-selected checkboxes. | `monitor/inference/feedback.py`, `monitor/cascade.py`, `monitor/views/admin.py` | 1 to 2 days |
| **PR 5** | Add `manage.py monitor_generate_mailing` reading local `paperstore`/`EvalDocument`, wire `curation.py` rank scoring, run end-to-end staging QA on one test mailing with `MONITOR_INFERENCE_ENABLED=1`, and retire `wg21-news/scripts/`. | `monitor/management/commands/monitor_generate_mailing.py`, `docs/deployment.md` | 1 day |

### Required Verification Checklist Before Enabling in Production

- **Prompt & hash stability:** Unit test asserting every expected file under `monitor/prompts/` exists, loads cleanly, and produces a deterministic `prompt_sha256` that changes when any prompt or cohort file edits.
- **Prompt-injection isolation:** Unit test verifying raw `InferenceFeedback.raw_text` never appears in `verify_claim` or `regenerate_*` prompts and that `synthesize_feedback` executes with zero external tools approved.
- **Three-phase fencing:** Unit test verifying that when `entity.latest_revision_number` advances while an `InferenceJob` is running, Phase 3 marks the stale job `SUPERSEDED` and creates zero `ArtifactRevision` or `ReviewItem` rows.
- **Non-bypassable human gate:** Verify every inference handler writes exclusively to `PENDING_REVIEW` and `MONITOR_PRIVATE_MEDIA_ROOT`, never creating a `PublicationSlot` or copying to `MEDIA_ROOT`.
- **Cascade & ground truth:** Unit test verifying an accepted `employer_change` ground truth creates a `VerifiedFact`, tombstones the old `PersonAffiliation`, opens the new `PersonAffiliation`, fans out only the checked downstream targets, and injects the `VerifiedFact` into subsequent regenerations.
- **CI gates:** `ruff check`, `ruff format --check`, `manage.py makemigrations --check --dry-run`, `manage.py check --deploy --fail-level WARNING`, full `pytest`, and `compose-smoke` with `MONITOR_INFERENCE_ENABLED=0`.
