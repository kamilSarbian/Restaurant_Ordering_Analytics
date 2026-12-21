# Implementation Status

## Stage B2 — Close Transactional Outbox (2026-12-21)

- **Status:** implemented on branch `feat/close-outbox`; pull request open, not
  merged and not deployed.
- **Scope:** migration `0010_create_close_outbox_events`; event recording in the
  demo checkout and Stripe webhook success transactions; lifespan dispatcher
  with signed delivery, bounded retries and SKIP LOCKED claims; strict
  `CLOSE_*` settings; administrator summary
  `GET /api/v1/admin/close-outbox/summary`. No frontend change (Stage B3).
- **Pins:** repository, CI, migration workflow, Compose, Blueprint, seed and
  runtime-reset schema pins move to revision 0010.
- **Verification:** backend checks and isolated PostgreSQL tests cover the
  contract body, same-transaction recording and rollback, conflict-safe repeat,
  disabled and non-NOK skips, both routers, every Close response class with
  real HMAC verification, identical retry bytes, parallel dispatchers,
  timeout and seven-day expiry, runtime-reset preservation, startup rejection
  and the manual `roa_runtime` grant.
- **Open deployment gates:** Neon migration, manual runtime grant,
  `CLOSE_WEBHOOK_SECRET` in Render, and an operator-approved deploy.

## Current Reconciliation — 2026-11-19

- **Accepted public administrator baseline:** Stage 22-D public report
  `stage22d-public-20261110t002125z` completed 14/14 checks with SHA-256
  `5c02f7d5806cc39f9f85cb3e49d011dc86b3efb66473dbf0bf409f4975e79214`.
  The accepted application is <https://nordic.kamilsarbian.dev>; the published
  case study is <https://www.kamilsarbian.dev/projects/nordic-hearth>. The
  report covers the existing administrator flow, desktop and mobile-width
  presentation, keyboard/focus, console/network checks, and logout. Reflow was
  exercised at 640 CSS pixels, not literal 200% browser zoom. This acceptance
  is evidence for the deployed administrator baseline only.
- **Existing persistent-data controls:** the committed runtime boundary allows
  at most 100 `portfolio_runtime` Orders globally and at most three demo
  Payments per runtime Order, while preserving exact idempotency-key replay.
  The committed guarded operator reset shares the Order-capacity advisory lock,
  verifies the exact target, schema, plan, and seed, and deletes only validated
  runtime aggregates child-first. It is manual, not a cron or automatic prune,
  and production execution always requires separate authorization.
- **Committed customer-demo foundation:** commit
  `5842268a4bdb991c3289e85565403c89d203db9e` adds a separate reserved shared
  customer demo session with exact `customer` role, never `admin` or
  `super_admin`; owned `portfolio_runtime` Account history; capability-only
  Checkout; independent default-false backend and frontend customer-session
  flags; and guarded customer provision/deactivate operator actions. The
  reserved customer account is not provisioned and the flags remain `false`.
- **Historical-data and presentation scope:** that committed foundation adds persisted
  sample-period metadata, a Europe/Oslo historical preset with inclusive UI end
  dates translated to the existing half-open API interval, currency-separated
  results, and no timestamp shifting or reseeding. It also adds truthful demo
  payment and guest/customer/admin labels, official logo/carousel presentation,
  SEO metadata, and cold-start guidance.
- **Committed presentation follow-up and operator deployment evidence:** the
  baseline at `852163b77d7e5caca8cc7053d5369c1a20d23973` is extended by commit
  `9be447fc1612d65e5b69f763403c6dee32257382`. It provides six responsive
  carousel scenes with five-second automatic progression, clickable
  keyboard/touch dot controls with active-state semantics, and background/
  off-viewport visibility gating. A selected scene receives a fresh interval
  after its image is displayed. Reduced motion retains manual selection without
  automatic progression or animation, and no Pause/Resume control remains.
  Requested images load and decode above the current scene before an
  approximately 300 ms crossfade; failed or superseded requests preserve the
  displayed image. The administrator menu sandbox adds memory-only per-category
  sample dishes and bounded local JPEG/PNG/WebP `data:` URL previews while
  remaining GET-only and non-persistent. Portfolio
  Analytics and Exports default to NOK with an explicit all-currencies option;
  normal runtime stays unchanged. A separate approximate calculator reads dated
  ECB reference rates for NOK-to-EUR/PLN display without modifying filters, CSV
  output, persisted amounts, Orders, or Payments. Public portfolio-demo payments
  are simulated; normal `stripe_test` remains a separate provider path. An
  earlier final-review pass on the pre-refinement candidate found P2 findings in
  carousel pause behavior and concurrent ECB outage handling, together with P3
  feed-structure and status-wording findings. The corrected candidate passed
  renewed independent review without P0-P3 findings.
  One earlier no-retry canonical Browser E2E invocation stopped in its
  normal-runtime phase after 9 passes when a stale first-slide alt selector
  failed; 22 tests did not run, and the later demo phases plus final database/log
  audits were not reached. That remains the historical result of the earlier
  invocation. Canonical run `f3aea9fbe12e6ac3` later completed on the
  pre-documentation-correction manifest SHA-256
  `36a20c57321451fdc8c1c762ea6bc08e386ce7b23804b58a892c1686c1726d07`
  with native exit code 0, one worker, zero retries, and 38/38 tests passed.
  After the carousel and ECB corrections, canonical run `6f1719445d8d58e8`
  validated worktree manifest SHA-256
  `c9a3ccc2ff9f83380f9ba8c5ad50912ff1031c7714128c1b6f635a4186539a76`
  with native exit code 0, one worker, zero retries, and 38/38 tests passed:
  34/34 normal runtime, 3/3
  administrator-demo/customer-disabled/anonymous-guest, and 1/1 isolated
  customer-enabled. `setup-portfolio`, the exact final database audit, and every
  phase-specific secret-safe log audit passed. These local results remain bound
  to their exact earlier manifests.
  The candidate was committed and pushed at
  `08c817e588dc471b30f46b9324abbce11da1c799`, but GitHub Actions run
  `44089230455` exposed a Browser E2E failure in the menu sandbox image preview:
  the containerized Nginx runtime CSP permits `data:` but not the sandbox's
  former `blob:` URL. The bounded `data:` preview hotfix, with pending-read
  cancellation and identity checks, was committed at
  `b9e3fb4eca1290a369097f8cb2b1459e31b18636`; push run `44113190217` passed
  `Backend`, `Migrations`, `Frontend`, and `Browser E2E`. The final carousel
  refinement was committed at `9be447fc1612d65e5b69f763403c6dee32257382`;
  GitHub Actions run `44132315284`, attempt 1, passed `Backend` with 3,302 tests
  and 9 skipped, `Migrations`, `Frontend` with 1,311 tests across 46 files, and
  `Browser E2E` with 39 tests: 35 normal-runtime, 3
  administrator-demo/customer-disabled/anonymous-guest, and 1 isolated
  customer-enabled. Database and secret-safe log audits passed, as did the
  delayed-image scenario that keeps the current scene visible until the next
  image decodes. Separately, the operator confirmed both Render services Live
  on short SHA `9be447f` and manually accepted the deployed application on a
  laptop and phone. The short-SHA observation does not independently establish
  the full deployed SHA. This is operator-observed public evidence, not automated
  public Browser E2E or a WCAG 2.2.2 conformance claim.
- **Evidence and release boundary:** the customer-demo code is deployed, but
  both customer-demo flags remain `false` and the reserved account is not
  provisioned. Targeted current-byte
  isolated PostgreSQL evidence was followed by one clean current-byte invocation
  of all 10 relevant integration files: 308 passed with no filter or retry. The
  local canonical browser harness then passed three isolated phases with one
  worker and zero retries: 32/32 in normal `false + stripe_test`, 3/3 in exact
  portfolio demo with customer issuance disabled while administrator demo and
  anonymous guest checkout remained available, and 1/1 with customer demo
  enabled. The last phase verified the exact customer `/auth/me` identity,
  owned runtime Order/history/detail, capability checkout and status, foreign
  Order isolation, administrator-route denial without an administrator API
  read, and logout; the final database and secret-safe log audits also passed.
  This is local Compose evidence, not public customer-demo acceptance. The
  foundation's independent review, commit, push, CI, and disabled-code
  deployment are complete. Customer provisioning, session activation, and
  public customer-demo acceptance remain open. Do not attribute the existing
  public administrator report or the separate 22-F operator acceptance to that
  customer boundary.
- **Stage status:** Stage 22 remains **in progress** only for those customer
  activation gates. Stage 23 is **in progress**: the public case study exists, while final
  screenshots, architecture-presentation material, and any remaining
  CV-facing closeout remain open.

- **Repository documentation baseline:** AF1+B1-4, B2-1 through B2-3, B3-1
  through B3-2B, and B4-1 are complete and committed. B4-2 provides an
  offline-only demo-administrator provision/verify boundary. The B4-3A1 guard
  is committed and pushed at `78dfc4bcc8180a1f0620e138b96cb01f1ab854df`;
  its import-safety follow-up is committed and pushed at
  `7453f1a4bebfdfe1ea0790d4511f5c4f339058ff`, and replacement GitHub Actions
  run `36787120143`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` for that follow-up SHA. B4-3A2 is committed and pushed on `main` at
  `0360c2a99fe74cd8b919d80b8228736013b5e0b2`; GitHub Actions run `37763051792`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA. B4-3A3 implementation is committed and
  pushed at `2a38670ee3a08890f9c06d918f5a80de7c32e56f`; its GitHub Actions run
  `37777272806`, attempt 1, passed `Backend`, `Migrations`, and `Frontend`, while
  `Browser E2E` failed with 30 passed, 1 failed, and 1 did not run. The test-only
  synchronization follow-up is committed and pushed at
  `d87e56a26119c8145280c38837a29eba2e2a94ba`, changing only
  `frontend/e2e/guest-order-admin.e2e.ts`. Exactly one local full canonical
  Browser E2E run for that follow-up completed with 32 passed, 0 failed, 0 did
  not run, and no retry. Replacement GitHub Actions run `37785288724`, attempt 1,
  completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E` with
  `success` for the follow-up SHA. A later documentation commit at
  `30e3025793bc7d04678010566bee43dc695fe0af` retained a historically failed
  Browser E2E job in run `38052535486`, while `Backend`, `Migrations`, and
  `Frontend` passed. The test-only Exports synchronization fix is committed at
  `27c43bd0429a434e7e63add4528f1ee141bf8040`; replacement run `38057820650`,
  attempt 1, passed all four required jobs. B4-3B1 is committed and pushed on
  `main` at `cee29b0fa1f14043bf7a661f045e20aa0772fac6`; GitHub Actions run
  `38402519676`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA. Stage 22 remains in progress;
  B4-3B2 is committed and pushed on `main` at
  `a7bcd5ec7fd104961d69a6df4c3972275a3dbbfc`; GitHub Actions run `38440913993`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA. Its earlier local isolated PostgreSQL
  acceptance remains separately recorded: one authorized full four-file run
  completed with 302 passed, and the read-only precheck, postcheck, and fixture
  cleanup were confirmed. Independent post-database review completed, and one
  later full local canonical Browser E2E completed with 32 passed, 0 failed, 0
  did not run, and no retry. These local gates remain distinct from the
  automatic GitHub Actions run. B4-3B3 adds the bounded administrative Menu
  read guard. Its local isolated PostgreSQL acceptance is complete, and repeat
  independent read-only review closed both P2-DOC findings. One later full local
  canonical Browser E2E completed with native exit 0, 32 passed, 0 failed, 0 did
  not run, and no retry. This local E2E remains distinct from CI. Final
  independent review completed without blockers. B4-3B3 was committed and
  pushed on `main` at `364bee0dbf5df38ba46c7bfc6ce71f7b59be830e`;
  automatic GitHub Actions push run `38562956173`, attempt 1, completed
  `Backend`, `Migrations`, `Frontend`, and `Browser E2E` with `success` for that
  exact SHA. B4-3B4 adds the bounded `GET /api/v1/admin/users` read guard. Its
  isolated PostgreSQL acceptance is
  complete: one full `test_admin_users_api.py` run completed with 58 passed and
  no retry, and the read-only precheck, postcheck, and fixture cleanup were
  confirmed. The remaining historical-test P3 is also closed by an explicit
  `false + stripe_test` `Settings` baseline, with fresh no-database User-policy
  tests passing on the current bytes. Independent post-database review completed
  without blockers. One later full local canonical Browser E2E ran exactly once
  with native exit code 0, 32 passed, 0 failed, 0 did not run, one worker, and
  zero retries. It confirms normal `false + stripe_test` regression safety;
  demo-403 evidence remains the separate PostgreSQL 58/58 run. The local E2E is
  not CI. Final independent review completed without blockers. B4-3B4 was
  committed and pushed on `main` at
  `62a92eb619cae2642758c5b123bc2ae28bc2327d`; automatic GitHub Actions push run
  `38596011794`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA.
  B4-3B5 customer-order isolation is committed and pushed on `main` at
  `dcbbe0c3b8b69ac0759c56ed9b48340c55993e0b`: exact demo Account reads are
  denied, demo creation is unowned, and public status plus demo Checkout are
  capability-only and `portfolio_runtime`-scoped. Automatic GitHub Actions push
  run `39032664802`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
  and `Browser E2E` with `success` for that exact SHA. An
  earlier six-file isolated PostgreSQL run completed with `256 passed` in 24.11
  seconds on bytes that predated stricter anonymous demo-Checkout SQL-shape
  assertions. One later repeat of the same six complete files on the current
  bytes completed with `256 passed`, 0 failed, 0 skipped, 0 deselected, native
  exit code 0, in 25.31 seconds, without filters, xdist, or retry. Current-byte
  isolated PostgreSQL acceptance and independent post-database review are
  complete. One later local canonical Browser E2E ran exactly once with native
  exit code 0, 32 passed, 0 failed, 0 did not run, one worker, and zero retries
  in normal `false + stripe_test`. That normal-runtime evidence is separate from
  the PostgreSQL demo capability-only evidence and from the automatic GitHub
  Actions run; it is not CI. Final independent review is complete, closing only
  B4-3B5. At that closeout, the B4-2 CLI-on-DB, safe final Menu UX, public
  demo-administrator provisioning and public activation of demo-session
  issuance, remaining B4 work, B5, B6, production provisioning, and deployment
  also remained open. The
  backend-only B4 demo-session boundary is committed and pushed on `main` at
  `aeea2ae39eec17c17eb4a5b59ce6537e4fa1b071`; automatic GitHub Actions push
  run `41894173298`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
  and `Browser E2E` with `success` for that exact SHA. The successful
  `Browser E2E` job is the general CI regression suite, not a dedicated browser
  scenario for the demo-session path. The frontend bodyless transport and
  canonical `AuthContext` action are committed and pushed on `main` at
  `ba3b965f1d31088d2b7545627b088f332b7b113b`; automatic GitHub Actions push
  run `41909577872`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
  and `Browser E2E` with `success` for that exact SHA. They reuse the existing
  token parser, timeout, abort and stale-response protection, current-tab
  session storage, and authoritative `/auth/me` validation without rendering a
  button or changing a route. Local evidence is 82 passing targeted tests and
  one full frontend run with 37 files and 1176 tests passing, plus ESLint,
  Prettier, and production build success. The provider-unmount cleanup
  follow-up is committed and pushed on `main` at
  `af308e6d501591fc7d18b7e5a46452dc643026f4`; automatic GitHub Actions push
  run `41918068453`, attempt 1, completed the same four required jobs with
  `success` for that exact SHA. Its local targeted run completed with 39 tests
  passing. Unmount now aborts the active request and invalidates its generation
  even without an initial session. A token already saved while `/auth/me` is
  pending remains available for the existing revalidation behavior, while a
  late response cannot rewrite it or restore the unmounted session. Both later
  successful `Browser E2E` jobs are general CI regression evidence, not a
  dedicated demo-session browser flow. The later visible-UX implementation is
  gated by exact `VITE_ENABLE_DEMO_SESSION=true`; absent that exact opt-in, the
  demo entry is disabled. The then-local frontend candidate, later committed at
  `90a6c937604fe109fb49b0f451a5e3125410221b`, added an
  independent exact `VITE_PORTFOLIO_MODE=true` presentation boundary. Portfolio
  mode hides password-login and registration links and forms while preserving
  the existing credential-free `Try admin demo` action when its separate flag
  is enabled. Normal non-portfolio builds retain the existing login and
  registration behavior. The client still waits for canonical
  `/api/v1/auth/me` before entering the administrator area. A visible
  `Portfolio demo · shared synthetic data` badge uses a presentation-only
  current-tab `sessionStorage` marker that grants no authorization; the backend
  remains authoritative.
  That portfolio-mode candidate passed 253/253 targeted frontend tests,
  1237/1237 full frontend tests, typecheck, ESLint with zero errors, Prettier,
  production build, and 104/104 Free Tier contract tests. Earlier visible-UX
  local evidence is 143/143 final targeted frontend tests across three files,
  1202/1202 full frontend tests, plus 71/71 backend harness tests and passing
  quality checks. The earlier combined 215/215 targeted result predates two
  later tests; the final targeted current-byte check passed 1/1. A first full
  harness on prior bytes
  ended the normal phase at 31 passed and 1 failed on the focus contract changed
  by the new demo button, did not start its demo phase, and cleaned up to zero
  project containers and networks. After the
  test-contract correction, a fresh full harness on current bytes passed the
  normal phase 32/32 in 5.1 minutes and the dedicated real-backend demo-session
  phase 1/1 in 2.4 seconds, both with one worker and zero retries. Database and
  log audits passed, cleanup again left zero project containers and networks,
  and the protected volume retained its identity, metadata, and mounts without
  a bitwise-content claim. The dedicated local E2E gate and final independent
  review are complete. The implementation was committed and pushed at
  `d3521d710b3818d41ff9c3e241a169d53adc2642`; push run `41932477563`, attempt
  1, passed `Backend`, `Migrations`, and `Frontend`, while `Browser E2E` failed
  on public-navigation overflow at `/` in the 320-pixel viewport. The wrapping
  fix was committed and pushed at `91c276449b116240e9799328ac207801f6953e36`;
  push run `41934933203`, attempt 1, completed all four required jobs with
  `success` for that exact SHA. The documentation closeout is committed at
  `b6224845d4007111d63a6485bd786265907f7151`; automatic push run `41936981074`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA. The bounded backend canary used source
  commit `0cb135d9157d3d6fdccbff3e11b605f6bb452933`; automatic push run
  `42376544571`, attempt 1, completed all four required jobs with `success`.
  Operator evidence recorded `CANARY_PASS`: one JWT and canonical
  `/api/v1/auth/me` for the exact active ordinary admin. The first disabled-state
  observation was `ROLLBACK_FAIL`; its cause was not established. A later
  `ROLLBACK_PASS` restored the exact 404. Rollback commit
  `dadc63198295cf3a1f89c44b8a161e8330306bb9` passed the same four jobs in
  automatic push run `42494896475`, attempt 1, and the operator confirmed manual
  deployment to both Render services. A later Blueprint Manual Sync displayed
  `Resources already up to date`; it does not independently prove which exact
  SHA the sync evaluated. Fresh public checks on 2026-11-08 returned 200 for
  health and readiness and exact 404 without token or cookie for the bodyless
  demo-session request. At that rollback boundary, backend issuance and
  frontend visibility were false: no new JWT was issued and the public button
  was hidden. The canary token could
  remain usable until the configured 30-minute TTL expired. This HTTP canary is
  not public full-flow Browser E2E.
  The then-local frontend candidate later committed at
  `90a6c937604fe109fb49b0f451a5e3125410221b` added an independent exact
  `VITE_PORTFOLIO_MODE=true` Blueprint setting while retaining
  `VITE_ENABLE_DEMO_SESSION=false`. The portfolio presentation hides public
  password-login and registration links, replaces direct `/login` and
  `/register` forms with a short explanation and Menu return, and would expose
  only the existing credential-free `Try admin demo` action on `/login` if the
  separate demo-entry flag were later enabled. Normal non-portfolio builds
  retain the existing login and registration behavior. This presentation
  boundary does not alter backend authorization or enable public demo-session
  issuance.
  The guarded
  deployment dataset seed implementation is committed at
  `70df05f36bf4075bdb6ad212306bb0bdcb113dc4`; its repository acceptance used the
  isolated local integration database, while its exact live target and
  execution state require independent verification. The committed
  staged-activation safety boundary adds a strict default-false backend issuance
  gate, default-false Blueprint flags, and a hidden-input portfolio
  state/account operator with read-only verification, no-op exact provisioning,
  drift refusal, and account-specific deactivation. The confirmed staged release
  uses this boundary; it does not authorize public activation. This
  file records durable implementation scope and acceptance evidence;
  repository history, independent-review records, and CI are authoritative for
  transient commit and run status.
  Stage 23 portfolio work is in progress: the public case study is published,
  while remaining presentation and CV-facing closeout is open.
- **Stage 1:** completed
- **Stage 2:** completed
- **Stage 3:** completed
- **Stage 4:** completed
- **Stage 5:** completed
- **Stage 6:** completed
- **Stage 7:** completed
- **Stage 8:** completed
- **Stage 9:** completed
- **Stage 10:** completed
- **Stage 11:** completed
- **Stage 12:** completed
- **Stage 13:** completed
- **Stage 14:** completed
- **Stage 15:** completed
- **Current stage:** Stage 20 Production Deployment Readiness and Stage 21 UI/UX
  Redesign & Product Polish are complete. Stage 22 Production Deployment &
  Public Acceptance is **in progress**: AF1+B1-1 through AF1+B1-4, B2-1 through
  B2-3, B3-1 through B3-2B, and B4-1 are complete and committed. B4-2 provides
  explicit offline-only demo-administrator provision/verify logic. The B4-3A1
  guard and import-safety follow-up are committed and pushed, and replacement
  GitHub Actions run `36787120143`, attempt 1, passed all four required jobs for
  `7453f1a4bebfdfe1ea0790d4511f5c4f339058ff`, closing B4-3A1 CI acceptance.
  B4-3A2 is committed and pushed on `main` at
  `0360c2a99fe74cd8b919d80b8228736013b5e0b2`; GitHub Actions run `37763051792`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA, closing B4-3A2 CI acceptance. B4-3A3
  implementation is committed and pushed at
  `2a38670ee3a08890f9c06d918f5a80de7c32e56f`. Its run `37777272806`, attempt 1,
  passed `Backend`, `Migrations`, and `Frontend`, but `Browser E2E` failed with
  30 passed, 1 failed, and 1 did not run. The test-only synchronization follow-up
  is committed and pushed at `d87e56a26119c8145280c38837a29eba2e2a94ba`,
  changing only `frontend/e2e/guest-order-admin.e2e.ts`. Exactly one local full
  canonical Browser E2E run for that follow-up completed with 32 passed, 0
  failed, 0 did not run, and no retry. Replacement run `37785288724`, attempt 1,
  passed all four required jobs for the follow-up SHA, closing B4-3A3 CI
  acceptance. The later historical run `38052535486` failed only `Browser E2E`;
  the test-only fix at `27c43bd0429a434e7e63add4528f1ee141bf8040` has four
  successful required jobs in replacement run `38057820650`, attempt 1. B4-3B1
  is committed and pushed on `main` at
  `cee29b0fa1f14043bf7a661f045e20aa0772fac6`; GitHub Actions run `38402519676`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA, closing only the B4-3B1 CI gate. The
  B4-3B2 production policy and seven read paths are committed and pushed on
  `main` at `a7bcd5ec7fd104961d69a6df4c3972275a3dbbfc`; automatic GitHub Actions
  push run `38440913993`, attempt 1, completed `Backend`, `Migrations`,
  `Frontend`, and `Browser E2E` with `success` for that exact SHA, closing only
  the B4-3B2 CI gate. One earlier isolated PostgreSQL acceptance of the complete
  four-file scope completed with 302 passed, 0 failed, 0 skipped, 0 deselected,
  and no retry. Independent post-database review completed. One later full
  local canonical Browser E2E completed with 32 passed, 0 failed, 0 did not
  run, and no retry; these local gates remain separate from CI. B4-3B3 guards
  the two administrative Menu GET routes. Its local isolated PostgreSQL
  acceptance is complete, repeat independent read-only review closed both
  P2-DOC findings, and one later full local canonical Browser E2E completed with
  native exit 0, 32 passed, 0 failed, 0 did not run, and no retry. These are
  local gates, not CI. Final independent review completed without blockers.
  B4-3B3 was committed and pushed on `main` at
  `364bee0dbf5df38ba46c7bfc6ce71f7b59be830e`; automatic GitHub Actions push run
  `38562956173`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA, closing only the B4-3B3 CI
  gate. B4-3B4 provides the bounded administrative User-list read guard. Its
  local isolated PostgreSQL acceptance is complete
  with one full 58-test integration run, read-only pre/postchecks, and fixture
  cleanup. The remaining historical-test P3 is closed by an explicit
  `false + stripe_test` `Settings` baseline, and fresh no-database User-policy
  tests pass on the current bytes. Independent post-database review completed
  without blockers. One later full local canonical Browser E2E ran exactly once
  with native exit code 0, 32 passed, 0 failed, 0 did not run, one worker, and
  zero retries. It confirms normal `false + stripe_test` regression safety;
  demo-403 evidence remains the separate PostgreSQL 58/58 run. The local E2E is
  not CI. Final independent review completed without blockers. B4-3B4 was
  committed and pushed on `main` at
  `62a92eb619cae2642758c5b123bc2ae28bc2327d`; automatic GitHub Actions push run
  `38596011794`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA, closing only the B4-3B4 CI
  gate.
  The original
  Stage 20 paid Render/GHCR topology is historical and superseded for the
  free-tier portfolio demo. The
  B4-3B5 customer-order isolation is committed and pushed on `main` at
  `dcbbe0c3b8b69ac0759c56ed9b48340c55993e0b`. Automatic GitHub Actions push run
  `39032664802`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA. Its earlier six-file isolated
  PostgreSQL run completed with `256 passed` in 24.11 seconds
  on bytes that predated stricter anonymous demo-Checkout SQL-shape assertions.
  One later repeat of the same six complete files on the current bytes completed
  with `256 passed`, 0 failed, 0 skipped, 0 deselected, native exit code 0, in
  25.31 seconds, without filters, xdist, or retry. Current-byte isolated
  PostgreSQL acceptance and independent post-database review are complete. One
  later local canonical Browser E2E ran exactly once with native exit code 0, 32
  passed, 0 failed, 0 did not run, one worker, and zero retries in normal
  `false + stripe_test`. This normal-runtime evidence is separate from the
  PostgreSQL demo capability-only evidence and from the automatic GitHub Actions
  run; it is not CI. Final independent review is complete, closing only B4-3B5.
  At that closeout, B4-2 CLI-on-DB, safe final Menu UX, public
  demo-administrator provisioning and public activation of B4 demo-session
  issuance, remaining B4 work, B5, B6, and any further B3 scope remained future
  work. The backend-only demo-session
  endpoint is committed and pushed at
  `aeea2ae39eec17c17eb4a5b59ce6537e4fa1b071`; automatic push run
  `41894173298`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and the
  general `Browser E2E` CI regression job. Its bounded backend test evidence and
  independent review are complete. The later frontend-only bodyless transport
  and canonical `AuthContext` action with `/auth/me` confirmation are committed
  and pushed at `ba3b965f1d31088d2b7545627b088f332b7b113b`; automatic push run
  `41909577872`, attempt 1, passed all four required jobs for that exact SHA.
  Local evidence is 82 targeted and 1176 full-suite frontend tests passing,
  with ESLint, Prettier, and production build also passing. The unmount-cleanup
  follow-up is committed and pushed at
  `af308e6d501591fc7d18b7e5a46452dc643026f4`; automatic push run
  `41918068453`, attempt 1, passed all four required jobs for that exact SHA,
  after a local targeted run with 39 tests passing. Neither commit adds a
  visible entry point or route change. Both successful general CI browser jobs
  remain distinct from a dedicated demo-session browser flow. The later
  visible-UX implementation is available only with exact
  `VITE_ENABLE_DEMO_SESSION=true`, which defaults to disabled in the public
  build. It adds the public `Try admin demo` link and LoginPage action, waits
  for authoritative `/api/v1/auth/me` confirmation before administrator
  navigation, and presents a `Portfolio demo · shared synthetic data` badge
  from a presentation-only current-tab `sessionStorage` marker. The marker is
  not authorization, and the backend remains the authority. Its dedicated
  isolated real-backend Browser E2E is complete locally: after one prior-byte
  harness exposed a focus-contract mismatch at 31 passed and 1 failed before
  the demo phase, a fresh current-byte harness passed the normal phase 32/32
  and the demo-session phase 1/1 with one worker, zero retries, passing database
  and log audits, and zero remaining project containers or networks. The
  protected volume retained its identity, metadata, and mounts without a
  bitwise-content claim. The final independent review is complete. The
  implementation commit `d3521d710b3818d41ff9c3e241a169d53adc2642` had three
  successful jobs in push run `41932477563`, attempt 1, while `Browser E2E`
  failed on `/` overflow at 320 pixels. The wrapping fix commit
  `91c276449b116240e9799328ac207801f6953e36` then passed `Backend`,
  `Migrations`, `Frontend`, and `Browser E2E` in push run `41934933203`, attempt
  1, for that exact SHA. The documentation closeout commit
  `b6224845d4007111d63a6485bd786265907f7151` then passed all four required jobs
  in automatic run `41936981074`, attempt 1. The operator-confirmed online
  release completed a bounded backend canary at
  `0cb135d9157d3d6fdccbff3e11b605f6bb452933` and rollback at
  `dadc63198295cf3a1f89c44b8a161e8330306bb9`. Both commits passed all four
  required CI jobs. The rollback release's false/false configuration, health,
  readiness, and exact 404 are historical post-canary evidence. The first
  `ROLLBACK_FAIL` remains unexplained; later `ROLLBACK_PASS` is the closing
  rollback evidence. The canary was not public full-flow Browser E2E. A later
  public activation completed Stage 22-D with the 14/14 report and public URLs
  recorded in the current reconciliation above. The presentation follow-up is
  committed, deployed, and separately operator-accepted on laptop and phone.
  Stage 22 remains in progress for reserved customer provisioning, activation,
  and public customer-demo acceptance; Stage 23 is in progress.
  Repository history alone does not prove later Render/Neon state.
  The guarded deployment seed path is committed at
  `70df05f36bf4075bdb6ad212306bb0bdcb113dc4`, but its reference end, target,
  `roa_runtime` privileges, migration, and exact invocation state must be
  independently verified before another write.
- **Backend:** FastAPI, database foundation, menu models, local seed data,
  public menu, transient quoting, persistent order creation, and secure public
  order status, provider-selected Stripe-test or atomic demo Checkout, verified
  Stripe webhook processing, unified User authentication and role authorization,
  nullable Order ownership, mixed guest/authenticated Order access, strict
  personal account Order reads,
  administrator order and menu operational APIs, administrator analytics,
  administrator CSV reports, and super-admin User governance completed
- **Frontend:** landing and public menu routes, unified authentication and
  registration, mixed guest/authenticated ordering, pending-only Checkout
  redirect and terminal-payment feedback/retry, personal account Order history
  and detail, super-admin User governance, and the existing
  administrator operational interface are implemented and acceptance-verified
- **Container runtime:** the production-only backend image, static Nginx
  frontend image and same-origin proxy, four-service Compose stack, readiness
  and migration startup gates, isolated full-stack acceptance, and isolated
  browser-E2E Compose overlay are complete
- **Database:** PostgreSQL, Alembic, menu, order, Payment, StripeEvent, and User
  models and deterministic local menu seed completed. Repository/Alembic head
  is `0010_create_close_outbox_events`. The latest recorded
  development-database evidence is the historical 0008 state; B2-3 did not
  connect to or mutate that database and does not claim its current revision.
  The controlled Stage 16F ENV1 upgrade preserved the historical administrator
  as an active `super_admin`
- **Local seed data:** deterministic menu seed completed and verified. B2-1
  pure portfolio generation, B2-2 atomic local persistence, and B2-3 isolated
  analytics/CSV acceptance are complete and committed
- **Public menu API:** list, availability filter, item details, and 404 contract
  completed and verified
- **Menu write API:** administrator category and item list, create, partial
  update, activity, availability, and reassignment completed and verified
- **Order quoting:** completed and verified
- **Order creation:** guest or optional canonical User ownership completed and
  verified; every Order retains an independent guest capability
- **Public order status:** owner-or-capability access completed and verified
- **RestaurantTable foundation:** completed; provisioning and administration
  workflow not started
- **Payment persistence:** completed and verified
- **Stripe Checkout:** owner-or-capability access completed and verified using
  the official SDK boundary and fake-provider automated tests
- **Demo Checkout:** server-owned `portfolio_runtime` origin, Stripe isolation,
  deterministic atomic terminal outcome, and persisted same-key replay are
  implemented without Stripe traffic or `StripeEvent`
- **Checkout response/UI:** pending has a validated URL and aware expiry;
  terminal states have null/null, redirect never occurs for terminal results,
  and failed/expired exposes explicit same-Order retry with a new UUID
- **Checkout idempotency:** completed and verified
- **D-016 Payment-aware cancellation verification:** completed at the domain
  and integration level
- **D-017 Order -> Payment locking and provider transaction boundary:**
  completed and verified
- **StripeEvent persistence:** completed and verified
- **Stripe webhook signature verification and idempotency:** completed and
  verified
- **Provider-authoritative Payment transitions:** completed and verified
- **Webhook/Checkout Phase 3 race:** completed and verified
- **Unified User persistence and constrained roles:** completed and verified;
  the temporary `AdminUser` runtime alias has been removed
- **Argon2id password hashing:** completed and verified through pwdlib
- **Unified authentication:** canonical `/api/v1/auth/register`,
  `/api/v1/auth/login`, and `/api/v1/auth/me`; the single `user_access` HS256
  token family; the single `UserBearer` OpenAPI scheme; canonical
  `AUTH_JWT_SECRET` and `AUTH_ACCESS_TOKEN_EXPIRE_MINUTES` runtime
  configuration; and database-authoritative role and active-state checks
  completed and verified. The legacy backend administrator auth routes and
  runtime aliases are intentionally absent
- **Role authorization:** reusable current-user, admin, and super-admin
  dependencies plus super-admin-only User list and ordinary role transition API
  completed and verified
- **Authentication limiters:** canonical login limiter and separate
  registration limiter completed and verified
- **Super-admin bootstrap CLI:** explicit interactive Argon2id bootstrap with a
  PostgreSQL advisory lock completed and verified; no development identity was
  created by migration or automated tests
- **Administrator order API:** list, filters, pagination, detail, safe Payment
  summaries, and immutable snapshots completed and verified
- **Administrator order transitions:** exact fulfilment graph, payment-aware
  acceptance and cancellation, atomic history, and concurrency completed
- **Administrator menu API:** six protected list/create/PATCH operations, soft
  deactivation, normalized uniqueness, and row-lock concurrency completed
- **Administrator analytics:** four protected routes implementing the six
  roadmap KPIs from qualified succeeded payments, historical product/category
  snapshots, and order-type breakdowns, with currency separation, half-open
  UTC queries, Europe/Oslo range metadata, and one SELECT per endpoint; no
  migration required
- **Administrator CSV export:** exactly three protected buffered routes for
  operational orders, full historical product sales, and qualified succeeded
  payments; deterministic UTF-8-SIG, BOM, CSV dialect, filename, query,
  time-source, formula-safety, and exposure contracts completed and verified;
  one report SELECT per route and no migration required
- **Application tests:** Stage 21-I final acceptance passed 1,073 frontend
  tests, 631 customer-targeted tests, 330 administrator-targeted tests, 28
  shared primitive tests, 90 route tests, 270 H2B/H3 regression tests, and
  23/23 synthetic production-preview Playwright scenarios. ESLint reported
  zero errors with two unchanged Fast Refresh warnings; Prettier, frontend and
  E2E TypeScript, production build, both zero-vulnerability npm audits, and
  `git diff --check` passed. The backend, API, database, Alembic head, and
  Stage 20 release contracts were unchanged.
- **Stage 16 frontend:** the committed B1 through B6 operational administrator
  interface remains complete. Stage 16F F1 through F6 plus FIX1 and FIX2 add
  the landing route, shared auth, registration, authenticated ordering,
  personal account, and super-admin User-management UI; automated acceptance
  and developer/user manual responsive QA are complete
- **Stage 16D:** committed on 2026-08-12
- **Stage 16E:** committed on 2026-08-13
- **Stage 16F:** committed on 2026-08-14
- **Stage 16D backend:** committed. At the historical Stage 16D commit boundary,
  D1 through D5 implemented unified User persistence, migration 0007, public
  registration/login/me, compatibility auth aliases, database-backed RBAC,
  secure super-admin bootstrap, role management, and canonical AUTH
  configuration. Stage 16G later removed the backend compatibility aliases
- **Stage 16D-1:** complete
- **Stage 16D-2:** complete
- **Stage 16D-3:** complete
- **Stage 16D-4:** complete
- **Stage 16D-5:** complete
- **Stage 16E-1:** complete — nullable Order ownership and migration 0008
- **Stage 16E-2:** complete — optional canonical authentication on creation
- **Stage 16E-3:** complete — owner-or-capability status and Checkout
- **Stage 16E-4:** complete — strict read-only personal account Order API
- **Stage 16E-5:** complete — security and concurrency hardening
- **Stage 16E-5-FIX1:** complete — deterministic Date-only frontend tests;
  production frontend source unchanged
- **Stage 16E-C1:** complete; documentation and pre-commit validation passed
- **Stage 16E-C2:** complete; Stage 16E was independently reviewed and committed
  on 2026-08-13
- **Stage 16F-1:** complete — shared canonical AuthContext, session transition,
  and administrator frontend auth migration
- **Stage 16F-2:** complete — landing page, `/menu`, unified login/register
  routes, and deterministic navigation
- **Stage 16F-3:** complete — authenticated Order creation, status, and Checkout
  without silent guest downgrade
- **Stage 16F-4:** complete — personal account list/detail and shared safe Order
  status presentation
- **Stage 16F-5:** complete — super-admin-only User list and ordinary role
  governance UI with authoritative reconciliation
- **Stage 16F-6:** complete — cumulative security, accessibility, responsive,
  and acceptance hardening
- **Stage 16F-6-FIX1:** complete — long authenticated Landing and Admin Users
  confirmation emails wrap safely
- **Stage 16F-6-FIX2:** complete — Login and Register provide a deterministic
  secondary `← Back to home` link
- **Stage 16F-6-ENV1:** complete — the development database was backed up
  outside the repository and upgraded through 0007 to 0008 while preserving the
  historical active `super_admin`
- **Stage 16F manual QA:** complete — the automated browser environment was
  unavailable, and the developer/user completed the required local-browser QA,
  including the final FIX2 recheck
- **Stage 16F-C1:** complete — documentation and cumulative pre-commit
  validation passed
- **Stage 16F-C2:** complete — Stage 16F was independently reviewed and
  committed on 2026-08-14
- **Stage 16G-1:** complete — canonical authentication compatibility cleanup
- **Stage 16G-2:** complete — isolated integrated acceptance;
  security-remediated
- **Stage 16G-3:** not required
- **Stage 16G-4:** FINAL ACCEPTANCE COMPLETE
- **Stage 16G-C1:** complete — documentation and pre-commit validation passed
- **Stage 16G-C2:** complete — independent review, security sign-off, and final
  commit completed on 2026-08-20
- **Overall Stage 16G:** complete and committed; security sign-off is complete
- **Stage 17-1:** complete — reproducible production-only backend image and
  hash-locked runtime dependencies
- **Stage 17-2:** complete — static non-root Nginx frontend image and
  same-origin backend proxy
- **Stage 17-3:** complete — four-service Compose topology with isolated app
  and data networks
- **Stage 17-4:** complete — database readiness and deterministic migration,
  head-check, backend-health, and frontend-health startup gating
- **Stage 17-5:** complete — isolated full-stack Docker acceptance
- **Stage 17-C1:** complete — documentation and cumulative pre-commit
  validation passed
- **Stage 17-C2:** complete — independent review and final commit completed on
  2026-08-22
- **Overall Stage 17:** complete and committed
- **Stage 18-1:** complete — Playwright Test 1.62.1, Chromium, deterministic
  single-worker configuration, and isolated E2E Compose tooling
- **Stage 18-2:** complete — authentication, account ownership, privacy, and
  protected-route browser E2E
- **Stage 18-3:** complete — guest order, fake Checkout, signed webhook,
  administrator lifecycle, and RBAC browser E2E
- **Stage 18-4:** complete — responsive, keyboard, focus, and runtime-failure
  browser E2E
- **Stage 18-5:** FINAL ACCEPTANCE COMPLETE — two fresh isolated runs passed
  the complete Playwright suite, 8/8 in each run
- **Stage 18-C1:** complete — documentation and cumulative pre-commit
  validation passed
- **Stage 18-C2:** complete — independent review and final commit completed at
  `a1999f9ce22d92876c38a71e24ad9ff8c43075d2`
- **Overall Stage 18:** complete and committed
- **Stage 19-1:** complete — CI foundation and independent Backend job
- **Stage 19-2:** complete — independent Migrations and Frontend jobs
- **Stage 19-3:** complete — dependency-gated, isolated Docker Browser E2E job
- **Stage 19-4:** complete — live `GREEN -> RED -> GREEN` GitHub Actions
  acceptance, responsive production fixes, and `main` branch protection
- **Stage 19-C1:** complete — authoritative documentation and cumulative
  pre-commit validation passed
- **Stage 19-C2:** complete — independent review and final commit completed at
  `ad637053e2fb4979cf1bf5f5cc8c3a7f95317079`
- **Overall Stage 19:** complete and committed
- **Stage 20 — Production Deployment Readiness:** complete and preserved.
  Production configuration and security contracts, portable containers and Nginx
  templating, isolated migration execution, and the original immutable
  Render/GHCR release blueprint were accepted as repository readiness. That
  paid deployment topology and workflow were removed/superseded for the
  portfolio demo by AF1+B1-3, while the historical decision and security
  principles remain. No production infrastructure or public deployment is
  claimed.
- **Stage 21-D3A:** complete on 2026-08-26 — the customer cart now has a
  compact Nordic hierarchy, safe responsive thumbnails with a stable fallback,
  server-authoritative quote continuity, accessible quantity and removal
  controls, inline clear confirmation, a polished empty state, and restrained
  reduced-motion-aware transitions. Local acceptance passed 948 frontend
  tests, the isolated four-viewport Chromium cart story, ESLint, Prettier,
  frontend and E2E TypeScript checks, the production build, and both npm audits
  with zero vulnerabilities.
- **Stage 21-D3B1:** complete on 2026-08-26 — Checkout now presents the
  Nordic Hearth brand, a server-authoritative saved-order summary, a truthful
  payment-required hierarchy, a shared busy payment action, focused recoverable
  notices, and restrained reduced-motion-aware transitions without changing
  Checkout idempotency or redirect semantics. Local acceptance passed 952
  frontend tests, 47 targeted Checkout tests, the isolated four-viewport
  Chromium payment-initiation story, ESLint, Prettier, frontend and E2E
  TypeScript checks, the production build, and both npm audits with zero
  vulnerabilities. No backend, database, real Stripe, dependency, asset, or
  Git-history mutation was required.
- **Stage 21-D3B2A:** complete on 2026-08-26 — the R1 scope preserves D-060
  while giving payment return and Checkout cancellation a compact Nordic Hearth
  identity, truthful neutral hierarchy, one clear primary action, accessible
  shared Notices, and restrained reduced-motion-aware interactions. Local
  acceptance passed 957 frontend tests, 15 targeted return/cancel tests, the
  isolated return-and-cancel Chromium story across four viewports, ESLint,
  Prettier, frontend and E2E TypeScript checks, the production build, and both
  npm audits with zero vulnerabilities. No backend, API, database, real Stripe,
  dependency, asset, or Git-history mutation was required.
- **Stage 21-D3B2B:** complete on 2026-08-26 - the public order-status page now
  presents a compact Nordic Hearth hierarchy, the exact authoritative current
  fulfilment status without synthetic history, truthful freshness and paused
  states, recoverable retry, one primary menu action, and restrained
  reduced-motion-aware interactions. D-060 polling behavior remains unchanged,
  including automatic terminal-state stop. Local acceptance passed 960 frontend
  tests, 24 targeted order-status tests, the isolated four-viewport Chromium
  story, ESLint, Prettier, frontend and E2E TypeScript checks, the production
  build, and both npm audits with zero vulnerabilities. No backend, API, database,
  dependency, asset, infrastructure, or Git-history mutation was required.
- **Stage 21-E1:** complete on 2026-08-26 - Login and registration now share a
  compact Nordic Hearth identity, clear customer guidance, accessible local
  password visibility controls, stable shared loading actions, and generic
  recoverable Notices with restrained reduced-motion-aware interactions. The
  existing validation order, duplicate-submit guards, retry timing, session
  verification, storage, and safe `next` redirect resolution remain unchanged.
  Local acceptance passed 967 frontend tests, 73 targeted authentication tests,
  the isolated four-viewport Chromium authentication story, ESLint, Prettier,
  frontend and E2E TypeScript checks, the production build, and both npm audits
  with zero vulnerabilities. No backend, API, database, router, dependency,
  asset, infrastructure, or Git-history mutation was required.
- **Stage 21-E2A:** complete on 2026-08-27 - The authenticated account orders
  overview now has a compact Nordic Hearth identity, one semantic responsive
  order list, server-authoritative status/date/total presentation, exact API
  ordering and pagination, retained valid results during requests, focused
  recovery, and polished loading, empty, and error states with restrained
  reduced-motion-aware transitions. Local acceptance passed 968 frontend
  tests, 12 targeted account-order tests, the isolated four-viewport Chromium
  account story, ESLint, Prettier, frontend and E2E TypeScript checks, the
  production build, and both npm audits with zero vulnerabilities. No backend,
  API, database, router, dependency, asset, infrastructure, or Git-history
  mutation was required.
- **Stage 21-E2B:** complete on 2026-08-27 - The authenticated account
  order-detail experience now presents a compact Nordic Hearth identity, exact
  server-authoritative current status semantics, ordered line items with unit
  and line prices, explicit authoritative totals, generic private access
  failures, safe retry with predictable focus, and restrained
  reduced-motion-aware interactions. Because the account API exposes no status
  history, this presentation intentionally renders no projected timeline.
  Local acceptance passed 975 frontend tests, 16 targeted account-order-detail
  tests, the isolated four-viewport Chromium detail story, the four-viewport
  E2A overview regression, ESLint, Prettier, frontend and E2E TypeScript checks,
  the production build, and npm audit with zero vulnerabilities. No backend,
  API, database, router, dependency, asset, infrastructure, or Git-history
  mutation was required.
- **Stage 21-F1:** complete on 2026-08-27 - The administrator home now presents
  a compact, Nordic Hearth operational hierarchy with four authoritative summary
  cards, a truthfully bounded needs-attention view, the six newest mixed-status
  orders, exact-or-explicitly-bounded menu availability, and role-aware links to
  existing administrator tools. It uses exactly three parallel bounded GET
  sources already exposed to the frontend: Orders, Menu, and the seven-day
  Analytics overview. Per-currency revenue and average order value remain
  separate, section failures retain successful data, and retry targets only the
  failed section with actual-request loading and deterministic focus recovery.
  Local acceptance passed 981 frontend tests, 6 targeted administrator-home
  tests, the isolated four-viewport Chromium dashboard story, ESLint, Prettier,
  frontend and E2E TypeScript checks, the production build, and npm audit with
  zero vulnerabilities. No backend, API, database, AdminShell, dependency,
  asset, infrastructure, or Git-history mutation was required.
- **Stage 21-F2A:** complete on 2026-08-27 - The administrator orders overview
  now presents a compact Nordic Hearth operational hierarchy with URL-persistent
  status and order-type filters, server-authoritative ordering, explicit applied
  filter context, responsive cards through tablet widths, and a semantic desktop
  table. All six order statuses use redundant text, marker, and semantic color
  treatment; bounded previous and next navigation preserves filters without
  inventing page totals. Loading, refresh, retry, empty, filtered-empty, and
  later-page states preserve authoritative query boundaries with deterministic
  focus recovery and reduced-motion or forced-colors support. Local acceptance
  passed 988 frontend tests, 24 targeted administrator-orders tests, the isolated
  four-viewport Chromium orders story, ESLint, Prettier, frontend and E2E
  TypeScript checks, the production build, and npm audits with zero
  vulnerabilities. No backend, API, database, AdminShell, router, dependency,
  asset, infrastructure, or Git-history mutation was required.
- **Stage 21-F2B:** complete on 2026-08-27 - The administrator order detail now
  presents a compact operational hierarchy with authoritative order status,
  immutable item snapshots, totals, payment attempts, and recorded status
  history. Payment state remains separate from fulfilment state, provider
  reconciliation is explicitly reported as unavailable in this frontend
  contract, and created-order actions are safely pre-gated from persisted
  payment-attempt statuses without weakening backend authority. Exact state
  transitions retain explicit confirmation, duplicate-mutation protection,
  authoritative post-mutation refresh, conflict reconciliation, deterministic
  focus recovery, responsive long-value handling, reduced-motion support, and
  forced-colors semantics. Local acceptance passed 1002 frontend tests, 55
  targeted administrator order-detail tests, the isolated four-viewport
  Chromium detail story, full ESLint, Prettier, frontend and E2E TypeScript
  checks, the production build, and both npm audits with zero vulnerabilities.
  No backend, API, type, database, AdminShell, router, dependency, asset,
  infrastructure, or Git-history mutation was required.
- **Stage 21-F3A-R1:** complete on 2026-08-27 - A read-only development-database
  audit confirmed that all 15 menu items use `NOK`, with no non-NOK or null
  currency rows. Administrator Menu create and update requests now accept only
  exact `NOK`, while response compatibility, integer minor-unit transport, the
  existing database model, and Alembic head remain unchanged. The redesigned
  compact Nordic Hearth workspace keeps categories and items in backend order,
  presents truthful active and available states independently, retains
  no-hard-delete behavior, adds complete-data-only category filtering, and
  provides safe image previews without changing image resolution or persistence.
  Price and cost fields use exact major-unit decimal strings with a fixed
  two-digit NOK scale, bounded string and `BigInt` conversion, no floating-point
  multiplication, no silent rounding, and authoritative post-mutation refresh.
  Local acceptance passed 1,941 backend tests with 8 isolated migration-runner
  proofs skipped by their explicit opt-in contract, 1,037 frontend tests, 77
  targeted backend tests, 63 targeted Admin Menu tests, and the isolated
  four-viewport Chromium Admin Menu story covering populated, create/edit,
  loading, success, conflict, empty, load-error, and retry states. Ruff, Black,
  isort, pip check, ESLint, Prettier, frontend and E2E TypeScript checks, the
  production build, and both npm audits also passed; the audits reported zero
  vulnerabilities. Development data, migration and Stage 20 release contracts,
  infrastructure, dependencies, AdminShell, router, assets, Git history, and
  the staged index were preserved.
- **Stage 21-F3B:** complete on 2026-09-02 - The super-administrator Users
  workspace now presents a compact Nordic Hearth operational hierarchy with
  backend-ordered responsive cards and a semantic desktop table, explicit
  customer, administrator, and super-administrator role semantics, long-email
  wrapping, and deterministic current-user and protected-role treatment. Role
  changes retain exact backend payloads, explicit target/current/requested-role
  confirmation, duplicate-submit protection, no optimistic mutation,
  authoritative post-mutation reconciliation, and predictable focus for
  cancel, success, forbidden, conflict, validation, and ambiguous-network
  outcomes. Restrained CSS-first motion, reduced-motion removal, forced-colors
  support, visible focus, live feedback, and practical 44-pixel controls remain
  usable across phone, tablet, laptop, and desktop layouts. Local acceptance
  passed 1,039 frontend tests, 78 targeted Admin Users tests, the isolated
  four-viewport Chromium Admin Users story, ESLint with zero errors, Prettier,
  frontend and E2E TypeScript checks, the production build, both npm audits
  with zero vulnerabilities, and `git diff --check`. The exact read-only
  development-database fingerprint, `.env`, D-077, backend and API security
  contracts, AdminShell, router, dependencies, assets, infrastructure, Git
  history, and staged index were preserved.
- **Stage 21-F4A:** complete on 2026-09-02 - Administrator Analytics now uses a
  compact, information-first Nordic Hearth hierarchy with an explicit applied
  context, separate editable draft filters, and deterministic 7-, 30-, and
  90-day draft presets. Changed filters are committed only after all four
  existing protected analytics requests succeed; failure preserves the prior
  authoritative context and data, while same-context initial and refresh loads
  retain independent section failures. Three restrained KPI cards and the
  product, category, and order-type sections keep currencies separate, expose
  adjacent textual values, wrap long labels, distinguish zero data from errors,
  and add no metric, trend, payment inference, FX conversion, endpoint, or
  dependency. Restrained CSS-first transitions, reduced-motion and
  forced-colors handling, visible focus, and practical touch targets remain
  usable across phone, tablet, laptop, and desktop layouts. Local acceptance
  passed 1,042 frontend tests, 15 targeted Admin Analytics tests, the isolated
  four-viewport Chromium Analytics story, ESLint with zero errors, Prettier,
  frontend and E2E TypeScript checks, the production build, both npm audits
  with zero vulnerabilities, and `git diff --check`. The exact read-only
  development-database fingerprint, `.env`, D-077, backend and analytics API
  contracts, security guards, AdminShell, router, dependencies, assets,
  infrastructure, Git history, and staged index were preserved.
- **Stage 21-F4B:** complete on 2026-09-03 - Administrator Exports now presents
  the exact three existing protected CSV downloads in a compact Nordic Hearth
  operational layout. Orders exposes only period, optional currency, status,
  and order-type parameters; Product sales and Payments expose only period and
  optional currency. These feature-local values are explicitly independent of
  Analytics, and each request retains an immutable display context. Per-export
  request, success, and error state remains independent, duplicate requests are
  blocked, recoverable failures restore focus without stealing a later focus
  intent, and no silent retry or synthetic progress was added. Existing Bearer
  authentication, successful-status and `text/csv` validation, safe quoted
  filename parsing and fallback, Blob opacity, temporary-link removal, and
  object-URL revocation remain unchanged. Restrained CSS-first motion,
  reduced-motion removal, forced-colors support, practical 44-pixel targets,
  long-filename wrapping, and responsive phone, tablet, laptop, and desktop
  layouts were acceptance-verified with synthetic admin data and downloads.
  Local acceptance passed 1,048 frontend tests, 39 targeted Admin Exports and
  download-helper tests, the isolated four-viewport Chromium Exports story,
  ESLint with zero errors, Prettier, frontend and E2E TypeScript checks, the
  production build, both npm audits with zero vulnerabilities, and
  `git diff --check`. The development database, `.env`, D-077, backend, API and
  type contracts, security guards, Analytics, AdminShell, router, dependencies,
  assets, infrastructure, Git history, and staged index were preserved.
- **Stage 21-G1:** complete on 2026-09-03 - Customer responsive and
  accessibility hardening now provides predictable focus recovery for repeated
  authentication, menu, order-status, cart-quote, and account-route failures,
  semantic and unclipped quantity controls, and practical 44-pixel customer
  action targets without changing existing data, session, routing, payment, or
  security contracts. Local acceptance passed 1,050 frontend tests, 662
  customer-targeted tests, and 10/10 synthetic Chromium customer scenarios. The
  browser proof included 84 route/viewport combinations across 320x568,
  375x812, 430x932, 768x1024, 1024x768, 1280x800, and 1440x900, together with
  deterministic reflow, forced-colors, reduced-motion, keyboard/focus,
  touch-target, long-content/error/empty-state, and responsive-image checks.
  ESLint reported zero errors; Prettier, frontend and E2E TypeScript checks, the
  production build, both npm audits with zero vulnerabilities, and
  `git diff --check` passed. D-060, D-077, the development database, `.env`,
  backend/API/type/security contracts, administrator features, Stage 20 files,
  infrastructure, Git history, and the staged index were preserved. All assets
  remained unchanged: 15 menu PNG and 45 menu WebP. `USER BRAND ASSETS
PRESERVED: 16 PNG`. The known large JavaScript chunk warning remains deferred
  to Stage 21-H.
- **Stage 21-G2:** complete on 2026-09-04 - Administrator responsive and
  accessibility hardening now provides guarded focus recovery across repeated
  route validation, dashboard reads, orders, order detail, menu, users, and
  analytics operations without stealing a later navigation intent. Admin Menu
  cancellation and discard return focus to their exact launch controls, its
  pagination tracks the initiating control, and its confirmation actions retain
  practical 44-pixel targets. Existing semantic headings, landmarks, live
  regions, form validation, status/security meaning, role authority, D-060, and
  D-077 remain unchanged. Synthetic local Chromium acceptance covered AdminShell,
  Home, Orders overview and detail, Menu, Users, Analytics, Exports, loading,
  repeated-error, recovery, empty, confirmation, and protected not-found states
  across 320x568, 375x812, 430x932, 768x1024, 1024x768, 1280x800, and 1440x900.
  It also verified deterministic reflow, forced-colors, reduced-motion,
  keyboard-only focus, practical touch targets, safe long-content wrapping, and
  absence of page-level overflow. Local acceptance passed 1,055 frontend tests,
  359 admin-targeted tests, and 8/8 synthetic Chromium administrator scenarios.
  ESLint reported zero errors; Prettier, frontend and E2E TypeScript checks, the
  production build, both npm audits with zero vulnerabilities, and
  `git diff --check` passed. The development database, `.env`, backend,
  API/type/security contracts, customer features, AdminShell implementation,
  router, dependencies, Stage 20 files, infrastructure, Git history, and staged
  index were preserved. All assets remained byte-identical: 15 menu PNG and 45
  menu WebP. `USER BRAND ASSETS PRESERVED: 16 PNG`. The known large JavaScript
  chunk warning remains deferred to Stage 21-H.
- **Stage 21-G3:** complete on 2026-09-04 - Shared and cross-application
  accessibility acceptance now presents the official Nordic Hearth brand in
  both application shells, moves focus to the main landmark after pathname
  navigation without stealing it on query-only updates, exposes one current
  administrator destination, and avoids duplicate session live regions when a
  routed customer page owns its feedback. Trailing-slash routes retain the same
  live-region ownership. Button, Notice, AsyncNotice, StatusBadge, BrandMark,
  global token, contrast, forced-colors, reduced-motion, and touch-target
  contracts were accepted without changes to shared primitives or global CSS.
  Synthetic local Chromium acceptance against the production build passed
  22/22 cross-application scenarios across 320x568, 375x812, 430x932, 768x1024,
  1024x768, 1280x800, and 1440x900. It covered deterministic 200-percent
  reflow, keyboard-only navigation, long content, customer and administrator
  async/focus recovery, authoritative order polling and conflict recovery,
  status/security semantics, and responsive-image delivery without external
  traffic or development-database mutation. Local acceptance passed 1,060
  frontend tests, 527 customer-targeted tests, 359 administrator-targeted
  tests, and 28 shared primitive tests. ESLint reported zero errors; Prettier,
  frontend and E2E TypeScript checks, the production build, both npm audits
  with zero vulnerabilities, and `git diff --check` passed. D-060, D-077,
  backend/API/type/security contracts, the development database, `.env`,
  dependencies, Stage 20 files, infrastructure, Git history, and the staged
  index were preserved. All assets remained byte-identical: 15 menu PNG and 45
  menu WebP. `USER BRAND ASSETS PRESERVED: 16 PNG`. The known large JavaScript
  chunk warning remains deferred to Stage 21-H.
- **Stage 21-H1:** complete on 2026-09-04 - Route-level code splitting now
  keeps the landing page, application shells, providers, route guards, and
  shared primitives eager while loading 10 customer/auth/account/checkout
  pages and 7 administrator pages only when their routes render. Every lazy
  page has a stable textual `aria-busy` fallback inside the persistent route
  boundary, and the root router has a focused, non-technical error page without
  automatic retry. Route paths, navigation, authorization, role checks, cart
  and session providers, D-060, and D-077 remain unchanged. The production
  build moved from one 597,103-byte raw / 162,266-byte gzip JavaScript chunk to
  31 content-hashed chunks totaling 605,531 bytes raw / 184,518 bytes aggregate
  gzip. The largest and initial landing chunk is now 327,594 bytes raw /
  101,472 bytes gzip, reducing initial JavaScript by 45.14 percent raw and
  37.47 percent gzip and eliminating the Vite warning above 500 kB without
  changing the warning limit or adding `manualChunks`. A cold local Chromium
  landing loaded exactly that one entry script; route chunks were fetched only
  on navigation, returned 200 without duplicate requests, and retained
  keyboard focus, browser history, forced-colors, and reduced-motion behavior.
  Local acceptance passed 1,061 frontend tests, 85 route tests, 528
  customer-targeted tests, 359 administrator-targeted tests, 28 shared
  primitive tests, and 23/23 synthetic production-preview Chromium scenarios.
  ESLint reported zero errors; Prettier, frontend and E2E TypeScript checks,
  the production build, and `git diff --check` passed. The full npm audit
  returned zero vulnerabilities; the production-only registry request timed
  out without a vulnerability result and remained availability-conditional.
  Stage 20 and completed Stage 21 behavior, the development database, `.env`,
  backend/API/type/security contracts, assets, infrastructure, Git history,
  and the staged index were preserved. All assets remained byte-identical: 15
  menu PNG and 45 menu WebP. `USER BRAND ASSETS PRESERVED: 16 PNG`.
- **Stage 21-H2A:** complete on 2026-09-04 - The customer landing surface now
  uses the approved full Nordic Hearth raster logo once, an editorial
  restaurant hero as its sole high-priority image, and one lazy kitchen-to-table
  story image. AppShell, AdminShell, and authentication retain the compact SVG
  BrandMark treatment. Seven deterministic responsive WebP derivatives total
  235,402 bytes; the immutable PNG masters remain their fallbacks. The landing
  selects 320w for the logo, 640w or 1024w for the hero according to its actual
  slot, and 640w for the story at the accepted DPR-1 viewports. Critical eager
  encoded image bytes decreased from 31,326 on mobile and 59,208 on desktop to
  30,628 on both; Chromium also proximity-prefetched the 25,566-byte native-lazy
  story image, for 57,094 transferred image bytes in total. Restrained 220 ms
  opacity/settle motion is CSS-only and is explicitly removed under reduced
  motion; forced-colors, focus, intrinsic sizing, alt text, and non-duplicated
  brand naming were accepted. Production Chromium passed the five-view landing
  matrix at 320x568, 375x812, 768x1024, 1280x800, and 1440x900, the full G1
  customer matrix, and the H1 lazy-route regression without external traffic or
  development-database mutation. Local acceptance passed 1,061 frontend tests,
  10 landing tests, 626 customer-targeted tests, and 28 shared primitive tests.
  ESLint reported zero errors; Prettier, frontend and E2E TypeScript checks, the
  production build, and `git diff --check` passed. The full npm audit returned
  zero vulnerabilities; the production-only registry request did not return
  within two minutes and remained availability-conditional. H1 remains intact
  at 32 chunks totaling 607,000 bytes raw / 185,048 bytes aggregate gzip; the
  largest and initial chunk is 326,449 bytes raw / 100,609 bytes gzip, with no
  warning above 500 kB and no warning-limit workaround. Stage 20, D-060, D-077,
  backend/API/type/security contracts, routing, the development database,
  `.env`, infrastructure, Git history, and the staged index were preserved.
  All menu assets remain byte-identical: 15 PNG and 45 WebP. All 16 original
  brand PNG files retain their paths, sizes, SHA-256 digests, and mtimes.
  `USER BRAND ASSETS PRESERVED: 16 PNG`.
- **Stage 21-H2B:** complete on 2026-09-04 - Shared buttons now provide a
  restrained one-pixel press response and a visible loading spinner while
  respecting reduced motion. Repeated menu additions produce distinct live
  feedback with the authoritative cart quantity; account-order retry removes
  stale errors before showing its truthful pending state; and Cart quote,
  confirmation, and submission progress uses informational rather than success
  treatment. Admin Menu clears superseded collection notices and restores focus
  after an accepted save even when its authoritative refetch fails. Admin Order
  Detail clears stale mutation success before a new manual refresh. Existing
  Notice, AsyncNotice, StatusBadge, shell, route, payment, polling, Analytics,
  and Export contracts remain unchanged. Local acceptance passed 1,063 frontend
  tests, 189 focused regression tests, 626 customer-targeted tests, 330
  administrator-targeted tests, 113 shared/router tests, and 23/23 synthetic
  production-preview Chromium scenarios. The browser proof covered customer and
  administrator flows across the required 320x568, 375x812, 768x1024, 1280x800,
  and 1440x900 viewports plus the established 430x932 and 1024x768 acceptance
  widths, including keyboard focus, live regions, forced colors, reduced motion,
  no duplicate requests, and loopback-only network boundaries. ESLint reported
  zero errors; Prettier, frontend and E2E TypeScript checks, the production
  build, both npm audits with zero vulnerabilities, and `git diff --check`
  passed. JavaScript remains at 32 chunks totaling 607,252 bytes raw / 185,052
  bytes aggregate gzip; the largest and initial chunk is 326,503 bytes raw /
  100,601 bytes gzip, with no warning above 500 kB. Stage 20, D-060, D-077,
  backend/API/type/security contracts, routing, the development database,
  `.env`, dependencies, infrastructure, Git history, and the staged index were
  preserved. All assets remained byte-identical: 15 menu PNG, 45 menu WebP, 16
  original brand PNG, and 7 approved brand WebP derivatives.
  `USER BRAND ASSETS PRESERVED: 16 PNG`.
- **Stage 21-H3:** complete on 2026-09-05 - Final performance and interaction
  acceptance now prevents delayed Checkout, order-summary, and account-order
  responses from taking focus after the user has moved to another connected
  control, while retaining the established recovery focus when the initiating
  control is still active, disabled, or disconnected, including successful
  summary retry and new-payment-attempt transitions. Regression coverage also
  waits for React's asynchronous focus effect instead of racing it. Local
  acceptance passed 1,066 frontend tests, 629 customer-targeted tests, 330
  administrator-targeted tests, 28 shared primitive tests, 85 route tests, 190
  H2B regression tests, 10/10 repetitions of the formerly unstable Checkout
  focus case, and 23/23 synthetic production-preview Chromium scenarios. The
  browser proof covered the required responsive matrix, keyboard and focus,
  forced colors, reduced motion, live regions, responsive images, route-chunk
  history, and loopback-only network boundaries. ESLint reported zero errors
  with two unchanged Fast Refresh warnings; Prettier, frontend and E2E
  TypeScript checks, the production build, both zero-vulnerability npm audits,
  and `git diff --check` passed. The final bundle contains 32 JavaScript chunks
  totaling 608,510 bytes raw / 185,409 bytes aggregate gzip; the largest and
  initial chunk remains 326,503 bytes raw / 100,600 bytes gzip, and no warning
  exceeds 500 kB. The 16 CSS chunks remain 172,437 bytes raw / 35,619 bytes
  gzip. All bundle deltas from H2B are below 0.21 percent; all 17 lazily split
  feature page routes remain lazy while the landing route remains eager, names
  remain content-hashed, the graph has no static cycle, and React remains
  single-copy. Stage 20, H1, H2A, H2B, D-060, D-077,
  backend/API/type/security contracts, the development database, `.env`,
  dependencies, infrastructure, Git history, and the staged index were
  preserved. Assets remain byte-identical with unchanged paths, hashes, and
  mtimes: 15 menu PNG, 45 menu WebP, 16 original brand PNG, and 7 approved brand
  WebP derivatives. `USER BRAND ASSETS PRESERVED: 16 PNG`.
- **Stage 21-I:** complete on 2026-09-05 - Final visual QA and pre-deployment
  frontend acceptance reviewed every current product screen, both shells,
  route loading and root error states, supported asynchronous states, and the
  full seven-viewport matrix with synthetic loopback-only data. Reproduced
  delayed-focus defects were repaired within exactly eight existing
  source/test paths and the existing responsive/accessibility E2E path: route
  loading and session recovery, account order-detail retry, and delayed Cart
  validation now restore focus when appropriate without stealing a later user
  focus intent. Review covered Nordic Hearth hierarchy, responsive menu and
  landing imagery, long content, keyboard-only flows, forced colors,
  deterministic 200-percent reflow, reduced motion, status semantics, and
  customer/administrator interaction consistency. All 315 temporary visual
  review screenshots were inspected and removed. Final acceptance passed 1,073
  frontend tests, 631 customer-targeted tests, 330 administrator-targeted
  tests, 28 shared primitive tests, 90 route tests, 270 H2B/H3 regression
  tests, and 23/23 synthetic production-preview Chromium scenarios. ESLint
  reported zero errors with two unchanged Fast Refresh warnings; Prettier,
  frontend and E2E TypeScript checks, the production build, both npm audits
  with zero vulnerabilities, and `git diff --check` passed. The final bundle
  contains 32 JavaScript chunks totaling 610,725 bytes raw / 185,921 bytes
  aggregate gzip; the largest and initial chunk is 327,965 bytes raw / 100,901
  bytes gzip, with no warning above 500 kB. Sixteen CSS chunks remain 172,437
  bytes raw / 35,619 bytes gzip, and all JavaScript deltas from H3 remain below
  0.5 percent. The independent second review reported P0=0, P1=0, and two
  justified non-blocking P2 observations. D-060, D-077, backend/API/type and
  security contracts, the development database, `.env`, dependencies, Stage
  20 files, infrastructure, HEAD/origin, and the empty staged index were
  preserved. Assets remain byte-identical with unchanged paths, bytes,
  SHA-256 digests, and mtimes: 15 menu PNG, 45 menu WebP, 16 original brand
  PNG, and 7 approved brand WebP derivatives totaling 235,402 bytes.
  `USER BRAND ASSETS PRESERVED: 16 PNG`.
- **Stage 21-H (Motion, Feedback, and Performance Polish):** complete through
  Stage 21-H1, Stage 21-H2A, Stage 21-H2B, and Stage 21-H3.
- **Stage 21-G (Responsive + Accessibility Hardening):** complete through
  Stage 21-G1, Stage 21-G2, and Stage 21-G3.
- **Stage 21 customer UX:** complete through Stage 21-E2B; Stage 21-D3A,
  Stage 21-D3B1, Stage 21-D3B2A, Stage 21-D3B2B, Stage 21-E1, Stage 21-E2A,
  and Stage 21-E2B are complete.
- **Stage 21 administrator UX:** complete through Stage 21-F4B; Stage 21-F1,
  Stage 21-F2A, Stage 21-F2B, Stage 21-F3A-R1, Stage 21-F3B, Stage 21-F4A,
  and Stage 21-F4B are complete.
- **Stage 21 — UI/UX Redesign & Product Polish:** complete through customer and
  administrator UX, responsive and accessibility hardening, Nordic Hearth brand
  integration, route-level code splitting, motion and performance polish, and
  Stage 21-I final visual/pre-deployment acceptance. Current acceptance is
  1,073/1,073 frontend tests and 23/23 synthetic production-preview Playwright
  scenarios, with no JavaScript chunk above 500 kB. This status does not claim a
  production deployment or public URL.
- **Stage 22 — Production Deployment & Public Acceptance:** **IN PROGRESS**.
  The existing administrator deployment completed visible Stage 22-D public
  acceptance with the 14/14 report recorded above. The 22-F presentation
  follow-up is committed, CI-green, deployed, and operator-accepted on laptop
  and phone. The deployed but disabled and unprovisioned customer-demo path keeps
  Stage 22 open. Clean current-byte PostgreSQL evidence and dedicated local
  three-phase customer-demo Browser E2E evidence do not constitute public
  customer-demo acceptance.
- **AF1+B1-1 — runtime/config/security:** complete and committed on
  2026-09-18 at `bbb27b97c23ef4360bd4e00e8b1c86daa5ddd838`.
  Fail-closed portfolio/payment configuration, strict public origins/CORS,
  production docs and security headers, Neon pooled/direct URL validation,
  and frontend API-base/timeout contracts are implemented.
- **AF1+B1-2 — provider-neutral persistence:** complete and committed on
  2026-09-19 at `a9e2ef0450b01acdc41a8b272d6b9a24219a550f`.
  Migration 0009 adds `Order.data_origin`, `Payment.provider`,
  provider-neutral Checkout columns, and `Payment.succeeded_at`; historical
  Stripe Payments backfill with fail-closed success evidence. Stripe Checkout
  and webhook remain, with provider guard and atomic success timestamp.
  Analytics and payment/product-sales exports now use
  `Payment.succeeded_at`, not StripeEvent, for success time.
- **AF1+B1-3 — free-tier repository deployment contract:** complete and
  committed on 2026-09-22 at
  `22df98f778f434e0c046543aa4b40cfdae0fd4af`. The current target is
  Render Static Site Free, Render Docker Web Service Free, and Neon PostgreSQL
  Free; the manual direct-Neon-URL migration workflow is gated on exact
  current-main identity and the four required checks. In GitHub run
  `35732521329`, the original Browser E2E attempt had one scenario fail at the
  transport level with `request-failed:GET:/api/v1/admin/orders`; it did not
  confirm an HTTP 4xx/5xx product failure, and the exact root cause was not
  proven. Read-only diagnosis classified it as
  `LIKELY NONDETERMINISTIC CI TRANSPORT/CANCELLATION FLAKE`, as a likelihood
  rather than a proven causal diagnosis. On the exact committed B1-3 SHA
  `22df98f778f434e0c046543aa4b40cfdae0fd4af`, canonical local RUN #1 and RUN
  #2 each executed `bash .github/scripts/run-browser-e2e.sh` and recorded
  `32/32 PASS` without retries, skip changes, timeout inflation, or source
  changes. One
  separately authorized rerun of only the failed Browser E2E job in the same
  workflow run, attempt 2, then recorded `32/32 PASS`. No source,
  configuration, or test change occurred between the original failure, the
  local diagnostic runs, and the successful GitHub rerun. The final required
  checks were Backend —
  success, Migrations — success, Frontend — success, and Browser E2E — success.
  The workflow's `production-neon` Environment and secret still require real operator
  verification/configuration; the workflow has not been dispatched.
- **AF1+B1-4 — integration acceptance and documentation reconciliation:**
  complete and committed on 2026-09-22 at
  `bdc171db16573cc5fb59e9b404eff3adde7c0bb7`.
- **B2-1 — pure deterministic portfolio dataset:** complete and committed on
  2026-09-23 at `39a6b394bcbacbbb071030894857d0766c3bfa0f`.
  The immutable `portfolio-60d-v1` plan uses RNG seed `220060500`, exactly
  500 Orders over 60 completed Europe/Oslo days, the canonical 5/15 catalog, no
  real PII, deterministic identities, legal histories, demo Payments, and
  canonical SHA-256
  `716200cc31feebe72a1dc237175e5c5780075bffa055a7086430dedb823bb9f3`.
- **B2-2 — atomic persistence and local CLI:** complete and committed on
  2026-09-24 at `ede6e776c72a154ee9a9dbfd535571e4c884aecc`.
  The exact opt-in flag preserves menu-only default behavior; schema-0009,
  local-only persistence uses one transaction, exact reruns issue zero DML, and
  drift/collisions fail closed.
- **B2-3 — persisted analytics/CSV acceptance and documentation:** complete and
  committed on 2026-09-25 at
  `a45b15f9ae51b8a89764e274b0e0fc8e4c24d31d`. The dated
  2026-09-24 local isolated suite passed 38/38 tests. Independent-plan oracles
  prove all four analytics and all three CSV services: 449 succeeded NOK
  Payments, 31,542,500 revenue minor units, 70,251 average-order-value minor
  units, exact 14/5/2 breakdowns, CSV rows 500/14/449, exact
  headers/filenames/order/Oslo timestamps/half-open ranges, and
  `Payment.succeeded_at` qualification. In both the canonical full-window and
  boundary-probe phases, each of the seven service calls has a separate
  SQL-listener capture after connection checkout; every capture must contain
  exactly one SQL statement and no DML, including data-modifying CTEs. The
  canonical B2-1 SHA and size remain unchanged. Repository history,
  independent-review records, and CI are authoritative for commit and run
  status rather than this durable implementation summary.
- **B3-1 — runtime provenance and live-payment isolation:** complete and
  committed on 2026-09-26 at
  `38639550b734112dfeb2782760231b3a8cb3f756`. Public creation assigns `live`
  or `portfolio_runtime` from the exact trusted mode/provider pair and fails
  closed otherwise. Stripe Checkout and stored Stripe URL replay accept only
  `live` Orders.
- **B3-2A — terminal Checkout contract and frontend:** complete and committed
  on 2026-09-28 at `4a150ef5ec5a7944e0f3cfaa17b9ff50167c829f`.
  The shared four-field response permits URL/expiry only for pending. Terminal
  states use null/null; the browser does not redirect and exposes protected
  status or explicit new-key retry as appropriate.
- **B3-2B — atomic deterministic demo Checkout:** complete and committed on
  2026-09-29 at `b7fcd9faa2fade1b042e7f004d60c43afea5a547`. Trusted `demo`
  accepts only `portfolio_runtime`. One `Order -> Payments` transaction resolves
  the logical pending attempt before commit, with no Stripe API, provider
  session/URL/expiry, or `StripeEvent`. D-082 fixes SHA-256 outcome v1 and
  80/10/10 buckets. Same-key replay returns the persisted terminal result with
  HTTP 200 and zero DML; a new key after success returns 409. The final
  dependency-remediation and retained-Exports-diagnostics baseline is committed
  at `97fc166cc6d79c4ee455ad91834eae266f72d757`. GitHub Actions run
  `36629606589`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` for that final SHA. The implementation gate recorded 2,249
  backend and 175 frontend tests on 2026-09-29; the separate formal re-review
  recorded 90 integration tests. These are dated local evidence, not a future
  CI guarantee.
- **Analytics/report effect:** succeeded demo Payments qualify through status
  and `Payment.succeeded_at` without a `StripeEvent`; portfolio-runtime traffic
  can increase aggregates. The canonical B2 500-Order dataset is unchanged.
- **B4-1 — closed portfolio password-auth boundary:** complete and committed on
  2026-09-30 at `162f8f98fdd5d6c5b9079e6321298829bd199b77`. In portfolio
  demo mode, public register/login fail closed before body parsing or protected
  auth access; canonical `/auth/me` remains unchanged. GitHub Actions run
  `36720704191`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` for that SHA.
- **B4-2 — offline demo-administrator identity:** an explicit local-only
  `provision`/`verify` command uses a reserved UUID, exact ordinary `admin`
  state, an unsupported non-password marker, exact development-target safety,
  and a dedicated transaction advisory lock. The first explicit provision
  creates the identity only when both reserved identifiers are free; exact
  provision reruns are no-op. Verify fails closed when the identity is missing,
  and both actions reject conflicting or drifted state without automatic repair.
  This slice has
  non-database unit evidence only: the command has not been run against any
  database, and real PostgreSQL advisory-lock behavior is not claimed. It adds
  no JWT issuance, public demo-session route, migration, or public API change.
- **B4-3A1 — Order status mutation guard:** committed and pushed at
  `78dfc4bcc8180a1f0620e138b96cb01f1ab854df`; its local PostgreSQL acceptance
  is complete. Automatic GitHub Actions run `36782530715`, attempt 1, passed
  `Frontend` and `Migrations`, failed `Backend` with 2,368 passed, 9 skipped,
  and one import-safety failure because importing `app.main` loaded
  `app.seed.runner`, and consequently skipped `Browser E2E`. The minimal
  lazy-import follow-up in `app.auth.demo_admin` is committed and pushed at
  `7453f1a4bebfdfe1ea0790d4511f5c4f339058ff`. Replacement GitHub Actions run
  `36787120143`, attempt 1, for that exact head SHA passed `Backend`,
  `Migrations`, `Frontend`, and `Browser E2E` without a manual rerun or workflow
  dispatch, closing B4-3A1 CI acceptance. The server authorizes PATCH status
  from the freshly loaded database User, trusted application mode/provider, and
  locked Order provenance. Portfolio demo runtime permits only the exact
  reserved active demo admin to make otherwise-legal mutations of
  `portfolio_runtime` Orders;
  normal runtime preserves legal `live` Order mutations for ordinary admin and
  super-admin identities while the reserved demo identity remains barred.
  `portfolio_seed`, unknown or corrupt provenance, missing or mismatched runtime
  state, and reserved-identity collision or drift fail closed before Payment
  locking or Order, history, or Payment DML. The existing transition graph,
  payment guards, and Order -> Payments lock order remain intact. The earlier
  local results remain historical evidence for their own selections: 41 policy
  tests, 145 targeted regression tests, and 1,272 tests from a later run that
  explicitly excluded `tests/integration` passed; Ruff, Black, isort,
  compileall, and diff checks also passed. A separate PostgreSQL collect-only
  invocation collected 82 tests. Those 82 collected tests are not claimed to be
  the same set as the later executed files or to have been executed at that
  point. An earlier, incorrectly scoped `pytest -m "not integration"` invocation
  collected eight unmarked migration tests and ended with eight fixture-setup
  errors. That invocation was not a PASS and does not establish that no database
  connection or mutation was attempted. Because the fixture sanitized the
  underlying error, the exact failure point remains undetermined.

  After separate authorization, one later pytest invocation ran all six complete
  B4-3A1 integration files without filters, deselection, or retry: admin orders
  API, admin order concurrency, checkout concurrency, demo checkout concurrency,
  payment cancellation, and webhook concurrency. It completed with 146 passed,
  0 failed, 0 skipped, exit 0, and one non-blocking Starlette TestClient
  deprecation warning in 11.88 seconds. That result applies only to those six
  files, not the whole repository or all 82 previously collected tests. The run
  provides real PostgreSQL evidence for legal `live`/`stripe_test` and exact
  reserved-demo-admin/`portfolio_runtime` paths; 404 denial for an unauthorized
  actor, mode/provider, provenance, seed, or drift; Order `FOR UPDATE` before
  denial; zero subsequent Payment/history reads and zero DML on denial; complete
  pre/post snapshots; ordered locks on success; rollback; and the existing
  payment guards. The DML detector is scoped instrumentation, not a universal
  SQL parser.

  The fixture used only local `restaurant_ordering_analytics_test` at
  `127.0.0.1:5433`, recreated it, and removed it. The development database OID
  and aggregate fingerprint of ten tables remained unchanged. One `docker start`
  of the existing project PostgreSQL and one graceful `docker stop` returned the
  container to Exited, closed port 5433, and preserved the named volume. This is
  not a claim of bitwise volume immutability or an absence of PostgreSQL
  internal writes. The B4-2 CLI still has not run against a database. B4-3A1
  and its import-safety follow-up are committed, pushed, and CI green; the
  public demo-session, remaining B4 work, production provisioning, and
  deployment remain unperformed. This slice adds no read-isolation, Menu,
  analytics, exports, frontend, model, migration, environment, or public-release
  change.

- **B4-3A2 — Admin Menu mutation guard:** implemented for all four
  administrator category and menu-item POST/PATCH mutations. Each real service
  function applies the fail-closed guard before `session.begin()`, any
  Category/MenuItem lookup or lock, `add`, `flush`, or DML. For a syntactically
  valid request from an authenticated admin or super-admin, exact `true + demo`
  returns one fixed generic 403. Exact `False + stripe_test` preserves existing
  legal mutations for active ordinary admins and super-admins, while either the
  reserved `DEMO_ADMIN_ID` or `DEMO_ADMIN_EMAIL` fails closed; missing or
  mismatched runtime state also fails closed. The canonical authentication User
  read remains allowed and is excluded from the zero-domain-access claim.
  Local no-database evidence is 114 passing policy tests and 46 passing explicit
  app/auth/Order-mutation regressions, with one non-blocking external Starlette
  TestClient deprecation warning in each invocation. A separate earlier
  collect-only invocation collected 28 tests; it did not execute them and was
  not PostgreSQL acceptance. Ruff, Black, isort, compileall, and
  `git diff --check` passed.

  After separate authorization, one later invocation executed exactly the 28
  tests in `backend/tests/integration/test_admin_menu_api.py` once, without a
  retry. It completed with 28 passed, 0 failed, 0 skipped, and native exit code 0. The read-only postcheck confirmed that the test database was absent and
  that the unrelated-client count was 0. The development database remained at
  OID 16384, with its aggregate fingerprint unchanged at
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`
  across ten tables and 28 rows. A subsequent user-executed `docker stop`
  returned exit 0; the project container was Exited, host port 5433 was closed,
  and the protected named volume was preserved. This is not a claim of bitwise
  volume immutability. Local isolated PostgreSQL acceptance is complete. B4-3A2
  is committed and pushed on `main` at
  `0360c2a99fe74cd8b919d80b8228736013b5e0b2`. Automatic GitHub Actions run
  `37763051792`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` for that exact SHA without a manual rerun or workflow dispatch,
  closing B4-3A2 CI acceptance. The push was a single regular non-force push.
  The B4-2 CLI still has not run against a database; public demo-session
  issuance, read isolation, remaining B4 work, B5, B6, production provisioning,
  and deployment remain open.

- **B4-3A3 — Admin User role mutation guard (committed, pushed, and CI green):**
  the committed implementation protects only
  `PATCH /api/v1/admin/users/{user_id}/role`. Exact
  `true + demo`, missing or mismatched trusted runtime state, and either
  reserved demo-administrator identifier on the acting User return one fixed
  generic 403 before `session.begin()` and before the target lookup. Exact
  `False + stripe_test` preserves legal `customer <-> admin` transitions for an
  active, non-reserved super-admin. After the existing first target-row lock,
  an existing target with either reserved identifier keeps the generic 409
  contract, while a missing target, including the reserved UUID, still returns 404. At the B4-3A3 mutation slice, `GET /api/v1/admin/users`, authentication
  semantics, and invalid body validation remained unchanged; its later read
  policy is recorded under B4-3B4.

  Local no-database evidence is 235 passing targeted B4 policy/auth regression
  tests with one non-blocking external Starlette TestClient deprecation warning.
  A separate collect-only invocation collected all 51 tests in
  `backend/tests/integration/test_admin_users_api.py`; it did not execute the
  fixture and is not PostgreSQL acceptance. Ruff, Black, isort, and compileall
  passed for the four changed Python paths.

  After separate authorization, one later invocation executed all 51 tests in
  `backend/tests/integration/test_admin_users_api.py` exactly once, without a
  retry. It completed with 51 passed, 0 failed, 0 skipped, and native exit code
  `0`. The read-only postcheck confirmed that the test database had been
  removed and that the unrelated-client count was 0. The development database
  remained at OID 16384, with its aggregate fingerprint unchanged at
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`
  across ten tables and 28 rows. A subsequent `docker stop` returned exit 0;
  the project container was Exited, host port 5433 was closed, and the protected
  named volume was preserved. This is not a claim of bitwise volume
  immutability. Local isolated PostgreSQL acceptance for B4-3A3 is complete.
  The B4-3A3 implementation is committed and pushed at
  `2a38670ee3a08890f9c06d918f5a80de7c32e56f`. Its automatic GitHub Actions run
  `37777272806`, attempt 1, completed `Backend`, `Migrations`, and `Frontend`
  with `success`; `Browser E2E` failed with 30 passed, 1 failed, and 1 did not
  run. The synchronization fix is committed and pushed at
  `d87e56a26119c8145280c38837a29eba2e2a94ba` and changes only
  `frontend/e2e/guest-order-admin.e2e.ts`. Exactly one local full canonical
  Browser E2E run for that fix completed with 32 passed, 0 failed, 0 did not
  run, and no retry. Replacement GitHub Actions run `37785288724`, attempt 1,
  completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E` with
  `success` for the fix SHA. The historical failed run remains failed; B4-3A3
  alone is committed, pushed, and CI green. The B4-2 CLI still has not run
  against a database; public demo-session issuance, remaining read isolation
  and B4 work, B5, B6, production provisioning, and deployment remain open. No
  frontend application behavior, migration, environment, provisioning, or
  deployment change is included.

- **B4-3B1 — Administrative Order-read isolation:** the two administrator GET
  endpoints now require the canonical
  current User plus trusted application mode and provider as mandatory service
  inputs. Exact `true + demo` authorizes only the active reserved demo-admin
  identity and scopes both list count/page queries and the first detail query to
  `portfolio_seed` plus `portfolio_runtime`. A hidden `live` detail and a
  missing Order share the existing generic 404, with no child reads or DML
  after the scoped header lookup. Actor or runtime drift returns one fixed 403
  before an Order-domain session operation; missing or invalid authentication
  retains the existing 401 boundary. Exact `False + stripe_test` preserves
  all-origin reads for active, non-reserved admins and super-admins. Response
  schemas remain unchanged and do not expose `data_origin`.

  Local no-database evidence is 132 passing targeted read-policy, B4-3A1,
  portfolio-auth, and demo-admin regressions. The first full non-integration
  invocation reached 1466 passing tests but had one setup error because the
  sandbox denied pytest access to its system temporary root; it was not a
  product-test failure. The same explicitly non-integration suite then ran
  outside that sandbox restriction and completed with 1467 passed and one
  non-blocking external Starlette TestClient deprecation warning. A separate
  collect-only invocation found 98 tests in
  `backend/tests/integration/test_admin_orders_api.py`; it did not execute the
  PostgreSQL fixture and is not database acceptance. Ruff, Black, isort,
  compileall, Prettier for the three changed documents, and
  `git diff --check` passed.

  One later authorized full-file PostgreSQL acceptance run executed those 98
  tests and completed with 98 passed, 0 failed, 0 skipped, 0 deselected, native
  exit code 0, and no retry. Its single external Starlette TestClient
  deprecation warning was non-blocking. The read-only precheck and postcheck
  both passed with native exit code 0. After fixture cleanup, the test database
  was absent, the unrelated-client count was 0, and the development database
  retained OID 16384 plus the unchanged 10-table, 28-row fingerprint
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`.
  One authorized container start and one authorized graceful stop each returned
  native exit code 0; the final container state was exited, host port 5433 was
  closed, and the named volume was preserved. This evidence does not claim
  bitwise volume immutability or an absence of internal PostgreSQL writes.

  One later authorized full canonical Browser E2E run executed
  `.github/scripts/run-browser-e2e.sh` exactly once through Git Bash. It
  completed with native exit code 0, 32 passed, 0 failed, 0 did not run, an
  8.7-minute duration, one worker, zero retries, and the list reporter. The
  administrator governance/Orders, Order detail, Orders overview, and Exports
  scenarios passed. Isolated project `roa-stage18-e2e-b952af6942038b5e`
  completed its database and secret-safe log audits plus standard cleanup,
  leaving zero containers and zero networks. Its per-run volume and two images
  were retained under the normal harness lifecycle. The protected
  `restaurant_ordering_analytics_postgres_data` named volume retained its
  identity, metadata, and mounts; its contents were not compared bitwise.

  The pre-B4-3B1 repository baseline was
  `27c43bd0429a434e7e63add4528f1ee141bf8040`. Historical run `38052535486`,
  attempt 1, passed `Backend`, `Migrations`, and `Frontend` but failed
  `Browser E2E`; replacement run `38057820650`, attempt 1, passed all four
  required jobs for that baseline after the Exports test-only fix. Both runs
  predate B4-3B1, and the local Browser E2E pass remains separate local
  evidence rather than GitHub CI. Following final independent review, B4-3B1
  was committed and pushed on `main` at
  `cee29b0fa1f14043bf7a661f045e20aa0772fac6`. GitHub Actions run `38402519676`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA. Local isolated PostgreSQL acceptance, one
  full canonical Browser E2E, and the B4-3B1 review, commit, push, and CI gates
  are complete. At the B4-3B1 closeout, the B4-2 CLI had not run against a
  database; public demo-session issuance, Menu/User/account read isolation,
  remaining B4, B5, B6, production provisioning, and deployment were still
  open. The later B4-3B2 through B4-3B4 sections record subsequent
  read-isolation boundaries.

- **B4-3B2 — Administrative Analytics and CSV read isolation (committed,
  pushed, and CI green):** all four administrative Analytics GET routes
  and all three CSV GET routes require the canonical current User plus trusted
  application mode and provider as mandatory service inputs. The exact
  `true + demo` runtime authorizes only the active reserved ordinary demo
  administrator and derives the exact `portfolio_seed` plus
  `portfolio_runtime` scope. Exact `false + stripe_test` preserves all-origin
  reads for active, non-reserved
  admins and super-admins. Missing or inconsistent runtime, actor drift, and
  either reserved identifier outside the demo runtime return one generic 403
  before Analytics or report SQL; missing or invalid authentication retains the
  existing 401 boundary.

  The shared qualified succeeded-Payment source carries the derived provenance
  predicate for overview, products, categories, order types,
  `product-sales.csv`, and `payments.csv`. `orders.csv` applies the same scope
  directly to its Order statement. Existing provider-neutral success
  qualification, time and currency rules, ranking, zero-fill, CSV wire
  contracts, deterministic ordering, and one-SELECT-per-service boundary remain
  unchanged. Neither JSON nor CSV exposes `data_origin`; this slice adds no
  model, migration, frontend, or DML behavior.

  Local no-database evidence includes 219 passing targeted B4-3B1/B4-3B2 policy
  regressions. The first explicitly non-integration backend run completed 1,639
  tests but had one setup error because pytest could not read its default system
  temporary directory; the affected test body did not start. The same suite
  then ran with a new dedicated temporary directory outside the repository and
  completed with 1,640 passed. Both runs reported one external Starlette
  TestClient deprecation warning. Before the later CSV role and SQL-capture
  remediation, a separate safe collect-only invocation found 203 tests across
  the three changed integration files; it did not execute a fixture or connect
  to PostgreSQL. After that remediation, another collect-only invocation found
  110 tests in `backend/tests/integration/test_csv_exports_api.py` alone; it
  likewise did not execute the fixture or connect to PostgreSQL. These
  collection scopes differ; neither result is database acceptance, and the
  counts are not intended to sum to the later four-file execution. Ruff, Black,
  isort, compileall, and the changed-document checks were run without a
  database.

  One later separately authorized isolated PostgreSQL acceptance executed the
  complete four-file scope exactly once:

  ```powershell
  .\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider -q --tb=line --show-capture=no tests/integration/test_analytics_api.py tests/integration/test_csv_exports_api.py tests/integration/test_portfolio_seed_data.py tests/integration/test_admin_orders_api.py
  ```

  It completed with 302 passed, 0 failed, 0 skipped, 0 deselected, native exit
  code 0, and a 69.03-second duration, without retry, test filters, or xdist. One
  external Starlette/httpx deprecation warning was non-blocking. The first
  three files exercise B4-3B2; `test_admin_orders_api.py` provides regression
  coverage for the shared B4-3B1 Orders policy. This is not a whole-backend
  result.

  The same read-only precheck script ran exactly once before and once after the
  test run. Both checks returned `PASS` / `READ_ONLY_PREFLIGHT_OK` with native
  exit code 0. At both boundaries, the test database was absent, the unrelated
  client count was 0, and the development database retained OID 16384 plus the
  same ten-table, 28-row logical fingerprint
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`.
  The fixture completed its test-database cleanup. Exactly one container start
  and one graceful stop each returned native exit code 0; the final container
  state was exited, host port 5433 was closed, and named volume
  `restaurant_ordering_analytics_postgres_data` was preserved. This evidence
  does not claim bitwise volume immutability or an absence of internal
  PostgreSQL writes.

  One later full local canonical Browser E2E ran exactly once through the
  existing `.github/scripts/run-browser-e2e.sh` with Git Bash. It completed with
  native exit code 0, 32 passed, 0 failed, 0 did not run, a 7.7-minute
  Playwright duration, and a 547.90-second full-harness duration, using one
  worker, zero retries, and the `list` reporter. Passing coverage included guest
  payment and administrator governance, Orders overview and detail,
  Analytics/reporting, Exports/CSV, Users/Menu, and the complete seven-viewport
  matrix: 320×568, 375×812, 430×932 at DPR 2, 768×1024, 1024×768, 1280×800, and
  1440×900. The database and secret-safe log audits passed.

  Cleanup for isolated project `roa-stage18-e2e-49113cef4568c299` left zero
  project containers and zero project networks. Its per-run volume and two
  images remained under the harness's standard lifecycle. Protected volume
  `restaurant_ordering_analytics_postgres_data` retained its identity,
  metadata, and mounts, was not attached to the E2E project, and the development
  PostgreSQL container remained exited. This evidence makes no claim that the
  protected volume contents were bitwise unchanged. Two earlier helper checks
  failed because of command quoting before Docker activity; they were neither
  harness attempts nor E2E failures, and the successful harness was not retried.

  Local isolated PostgreSQL acceptance and the local canonical Browser E2E gate
  for B4-3B2 are complete and remain separate evidence from CI. Final
  independent review completed without blockers, and B4-3B2 is committed and
  pushed on `main` at `a7bcd5ec7fd104961d69a6df4c3972275a3dbbfc`. Automatic
  GitHub Actions push run `38440913993`, attempt 1, completed `Backend`,
  `Migrations`, `Frontend`, and `Browser E2E` with `success` for that exact SHA.
  At the B4-3B2 closeout, the B4-2 CLI had not run against a database. Public
  demo-session issuance, safe final Menu UX, User/account read isolation,
  remaining B4, B5, B6, production provisioning, and deployment were still
  open; later sections record subsequent boundaries.

- **B4-3B3 — Administrative Menu read guard (committed, pushed, and CI
  green):** both administrative Menu GET routes retain canonical Bearer
  validation, the current active database User reload, and `require_admin`,
  then pass the current User plus trusted application mode and provider as
  mandatory service inputs. Exact `true + demo` returns one fixed generic 403
  before any Category or MenuItem session operation, including for the exact
  demo administrator. Missing or inconsistent trusted runtime, actor drift,
  and either reserved identifier outside the exact demo runtime fail closed
  with the same response. Exact `false + stripe_test` preserves the global
  count, deterministic page, sorting, pagination, and response schemas for
  active, non-reserved admins and super-admins.

  Category and MenuItem have no durable provenance field. Fixed seed UUIDs are
  not used as an authorization allowlist, and this slice does not return a
  synthetic empty list or redact fields. The public Menu API, all four B4-3A2
  mutations, models, migrations, seed behavior, and the production frontend
  remain unchanged.

  In the unchanged frontend, `/admin` may show the existing partial Menu error
  while retaining successful Orders and Analytics data. `/admin/menu` shows
  the existing generic category and item error/retry states; its navigation and
  ineffective actions are not replaced with a dedicated demo state. This is
  not approved as final public-demo UX. Dedicated safe handling remains
  required before public demo-session issuance.

  Local no-database evidence includes one corrected targeted run with 283
  passed tests and one later complete non-integration backend run with 1687
  passed tests. The first targeted attempt had 282 passed and one test-only
  OpenAPI assertion failure; the assertion was corrected to inspect the
  generated OpenAPI paths. An earlier full non-integration invocation did not
  produce a trustworthy final result after its runner session detached; its
  verified task process group was stopped, four segmented diagnostic runs
  completed with 558, 238, 399, and 232 passed tests, and the later monitored
  complete run passed all 1687 tests. The passing runs reported one
  non-blocking external Starlette TestClient deprecation warning. A separate
  collect-only invocation found 56 tests in
  `backend/tests/integration/test_admin_menu_api.py`; it did not execute the
  fixture or connect to PostgreSQL. Ruff without cache, Black without cache
  and with one worker, isort, compileall, Prettier for the changed documents,
  and `git diff --check` passed.

  One later separately authorized isolated PostgreSQL acceptance executed the
  complete integration file exactly once:

  ```powershell
  .\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider -q --tb=line --show-capture=no tests/integration/test_admin_menu_api.py
  ```

  It completed with 56 passed, 0 failed, 0 skipped, native exit 0, in 8.23
  seconds, without retry. It reported one non-blocking external Starlette/httpx
  deprecation warning. This result covers only that integration file and is not
  a full-backend test result.

  The single read-only precheck and single read-only postcheck both returned
  PASS with native exit 0. After fixture cleanup, the isolated test database was
  absent and the unrelated-client count was zero. Before and after the run, the
  development database retained OID 16384, 10 public tables, 28 public rows,
  and the same logical fingerprint,
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`.
  Exactly one Docker start and one graceful Docker stop returned exit 0. The
  project PostgreSQL container ended exited with `running=false`, host endpoint
  `127.0.0.1:5433` was closed, and the protected named volume was preserved.
  This evidence does not establish bitwise volume-content immutability or the
  absence of PostgreSQL internal writes.

  A repeat independent read-only post-database review closed both P2-DOC
  findings. One later separately authorized full canonical Browser E2E ran the
  existing `.github/scripts/run-browser-e2e.sh` exactly once through Git Bash.
  It completed with native exit code 0, 32 passed, 0 failed, 0 did not run, an
  11.8-minute Playwright duration, one worker, zero retries, and the `list`
  reporter. The normal `false + stripe_test` harness confirmed normal-runtime
  regression safety, including Admin Menu across all seven viewports. It did
  not exercise the demo 403; that denial remains evidenced by the earlier
  isolated PostgreSQL run with 56 passed.

  The E2E database and secret-safe log audits passed. The isolated project
  `roa-stage18-e2e-7c56cfc16c5b5081` left zero containers and zero networks;
  its per-run volume and two images remain according to the standard lifecycle.
  The protected `restaurant_ordering_analytics_postgres_data` volume retained
  its identity, metadata, and mounts. This evidence does not claim bitwise
  immutability of its contents.

  Local isolated PostgreSQL acceptance and the local canonical Browser E2E for
  B4-3B3 are complete. The local E2E remains separate from GitHub CI. Final
  independent review completed without blockers. B4-3B3 was committed and
  pushed on `main` at `364bee0dbf5df38ba46c7bfc6ce71f7b59be830e`;
  automatic GitHub Actions push run `38562956173`, attempt 1, completed
  `Backend`, `Migrations`, `Frontend`, and `Browser E2E` with `success` for that
  exact SHA. Stage 22 remains in progress, and Stage 23 is not started. At the
  B4-3B3 closeout, the B4-2 CLI-on-DB, safe final Menu UX, User and account read
  isolation, public demo-session issuance, B5, B6, production provisioning, and
  deployment remained open. The following B4-3B4 section records the later
  User-list boundary.

- **B4-3B4 — Administrative User-list read guard (committed, pushed, and CI
  green):** canonical Bearer validation, the current active database User
  reload, and `require_super_admin` remain authoritative. The list router passes
  the current User plus trusted application mode and provider as mandatory
  service inputs. Exact `true + demo` returns the fixed
  `403 {"detail":"User list access is not allowed"}` for every
  super-administrator reaching the service before the global User count or page
  SELECT. The authentication User read remains allowed. Missing or inconsistent
  trusted runtime and either reserved identifier outside the exact demo runtime
  fail closed with the same response.

  Exact `false + stripe_test` preserves the global count, deterministic
  `created_at, id` ordering, pagination, safe fields, and response schema for an
  active, non-reserved super-admin. The slice adds no synthetic empty response,
  provenance filtering, DML, model, migration, schema, frontend, role-PATCH,
  `/auth/me`, or account-read change.

  Before the earlier explicit test-`Settings` remediation, one targeted
  no-database invocation completed with 63 passed tests and one non-blocking
  external Starlette TestClient deprecation warning. A separate collect-only
  invocation found 58 tests in
  `backend/tests/integration/test_admin_users_api.py`; it did not execute the
  fixture or establish PostgreSQL acceptance. Those two runs preceded those
  `false + stripe_test` pins and are not evidence for the current file bytes.

  The requested complete backend invocation with explicit
  `-m "not integration"` did not produce a passing gate. It completed 1,718
  tests and deselected 1,186, but ended with nine setup errors and native exit
  code 1. Eight migration tests reached the isolated integration fixture and
  reported that local PostgreSQL was unavailable; one separate free-tier test
  could not access pytest's system temporary directory. No failed stage was
  retried. This result is not PostgreSQL acceptance and is not a full-backend
  PASS.

  On 2026-10-14, after that remediation and before the later historical-test P3
  correction, fresh sequential no-database gates ran on the earlier candidate
  bytes. The targeted B4-3B4 and B4-3A3 regression
  invocation completed with 63 passed tests, native exit code 0, and one
  non-blocking external Starlette TestClient deprecation warning. The full
  backend invocation explicitly excluded `tests/integration` before collection
  and completed with 1,715 passed tests, native exit code 0, and the same
  non-blocking warning. A later collect-only invocation of the complete
  `backend/tests/integration/test_admin_users_api.py` collected 58 tests with
  native exit code 0. That collection did not resolve the fixture, connect to
  PostgreSQL, or establish PostgreSQL acceptance. Ruff without cache, Black
  check without cache and with one worker, isort, compileall with its bytecode
  cache outside the repository, Prettier check for the changed documents, and
  `git diff --check` all passed on that remediated candidate.

  One later authorized isolated PostgreSQL acceptance ran the complete
  `backend/tests/integration/test_admin_users_api.py` exactly once, without a
  filter, retry, deselection, or parallel execution. It completed with 58
  passed, 0 failed, 0 skipped, 0 deselected, native exit code 0, and one
  non-blocking external Starlette/httpx deprecation warning. The read-only
  precheck and postcheck each
  returned `READ_ONLY_PREFLIGHT_OK` with native exit code 0, the test database
  absent, no unrelated clients, development database OID 16384, 10 public
  tables, 28 rows, and the unchanged logical fingerprint
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`.
  The fixture cleanup removed the isolated test database. Exactly one Docker
  start and one graceful stop completed with native exit code 0; the container
  ended exited, host port 5433 was closed, and the named volume was preserved.
  This does not claim bitwise immutability of the volume or absence of internal
  PostgreSQL writes.

  The remaining P3 in the historical mutation-policy User-list regression was
  then closed by constructing `Settings` with explicit
  `portfolio_demo_mode=False` and `payment_provider=stripe_test` before the
  test deliberately switches trusted application state to `true + demo`. This
  prevents application construction from inheriting host runtime configuration
  without changing the assertion or production behavior. On the resulting
  current bytes, the modified mutation-policy file completed with 35 passed,
  and a following combined mutation/read-policy run completed with 63 passed;
  both had native exit code 0 and the same non-blocking external deprecation
  warning.

  One later full local canonical Browser E2E ran the existing
  `.github/scripts/run-browser-e2e.sh` exactly once through Git Bash. It
  completed with native exit code 0, 32 passed, 0 failed, 0 did not run, one
  worker, and zero retries. The normal `false + stripe_test` harness confirms
  normal-runtime regression safety, including Admin Users across all seven
  viewports. It did not exercise the demo 403; that denial remains evidenced by
  the earlier isolated PostgreSQL run with 58 passed.

  The E2E database and secret-safe log audits passed. Cleanup left zero
  containers and zero networks for the isolated project. The protected
  `restaurant_ordering_analytics_postgres_data` volume was not an E2E target;
  this evidence does not claim a bitwise comparison of its contents.

  Local isolated PostgreSQL acceptance, the historical test-only P3 remediation,
  independent post-database review, the local canonical Browser E2E, and final
  independent review are complete. The local E2E is not CI. B4-3B4 was
  committed and pushed on `main` at
  `62a92eb619cae2642758c5b123bc2ae28bc2327d`; automatic GitHub Actions push run
  `38596011794`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA. Stage 22 remains in progress,
  and Stage 23 is not started.
  At the B4-3B4 closeout, B4-2 CLI-on-DB, final Menu UX, account-read isolation,
  public demo-session issuance, B5, B6, provisioning, and deployment remained
  open. The following B4-3B5 section records the later customer-order isolation
  boundary.

- **B4-3B5 — Shared demo identity customer-order isolation (committed, pushed,
  and CI green):** D-087 preserves the intentionally shared
  administrative synthetic workspace from D-083/D-084: Admin Orders,
  Analytics, and CSV still expose the combined `portfolio_seed` and
  `portfolio_runtime` scope to the authorized demo administrator. This slice
  does not claim administrative or application-wide isolation between people
  who may later share one demo JWT.

  One mandatory customer access policy combines the canonical current User
  with trusted application mode and provider. Exact `true + demo` accepts only
  an absent User or the exact active reserved demo administrator. Both create
  `portfolio_runtime` Orders with `customer_user_id=NULL` and receive the
  existing raw-once capability. The shared identity has no customer ownership:
  both Account reads return the fixed general 403 before Order-domain SQL.
  Exact `false + stripe_test` preserves active non-reserved User ownership,
  anonymous NULL ownership, normal Account reads, all-origin public status, and
  Stripe Checkout. Missing or inconsistent runtime, a non-exact demo actor,
  and either reserved identifier outside exact demo fail closed before customer
  Order-domain work. A malformed present Bearer remains 401 without capability
  fallback.

  Demo public status and Checkout require the capability even when the shared
  demo JWT is present. Their first Order SELECT includes
  `portfolio_runtime`. Live, seed, missing, missing-capability, and
  wrong-capability cases share one 404 before OrderItem reads, Payment reads or
  writes, or provider work. The normal Stripe service, schemas, models,
  migrations, frontend, and financial lock protocol are unchanged.

  Local no-database verification on the current implementation completed the
  targeted customer-access and demo-checkout tests with `49 passed`, then the
  full backend suite with the explicit `--ignore=tests/integration` boundary
  with `1735 passed` and one non-blocking Starlette/httpx deprecation warning.
  An earlier full-suite attempt reached `1734 passed` but ended with one setup
  error because pytest could not access its shared system temporary directory;
  the clean full result used a new dedicated external `--basetemp`. A
  collect-only run of the five changed integration files found `158 tests`
  without executing their fixtures. Ruff, Black check-only, isort check-only,
  compileall, document Prettier check, and `git diff --check` passed. At that
  initial no-database verification point, PostgreSQL acceptance, Docker, Browser
  E2E, B4-2 CLI, and CI had not run.

  After the integration-test remediations, a separate collect-only invocation
  found `45 tests` across `test_order_status_api.py` and
  `test_demo_checkout_api.py`; a later final-file collect-only invocation found
  `22 tests` in `test_demo_checkout_api.py`. These were collection results for
  their respective file versions and scopes, did not execute the fixtures, and
  were not PostgreSQL acceptance.

  One later separately authorized isolated PostgreSQL acceptance executed the
  complete `test_account_orders_api.py`, `test_order_creation_api.py`,
  `test_order_status_api.py`, `test_checkout_api.py`,
  `test_demo_checkout_api.py`, and `test_admin_orders_api.py` files exactly
  once. It completed with 256 passed, 0 failed, 0 skipped, 0 deselected, native
  exit code 0, and a duration of 24.11 seconds, without filters, xdist, or
  retry. Its one external Starlette/httpx deprecation warning was non-blocking;
  this six-file result is not a claim about the complete backend suite.

  That 24.11-second run predates the stricter anonymous demo-Checkout SQL-shape
  assertions added after post-database review, so it remains historical evidence
  for the earlier bytes. One later separately authorized repeat executed the same
  six complete files exactly once on the current bytes. It completed with 256
  passed, 0 failed, 0 skipped, 0 deselected, native exit code 0, and a duration
  of 25.31 seconds, without filters, xdist, or retry. Current-byte isolated
  PostgreSQL acceptance is complete.

  The repeat run's read-only precheck and postcheck each ran once and returned
  `PASS / READ_ONLY_PREFLIGHT_OK` with native exit code 0. Both confirmed that
  the test database was absent, unrelated client count was zero, the
  development database OID was 16384, and the logical fingerprint across ten
  tables and 28 rows remained
  `7e0b9931f1dc0f56d69673cc45c8a0a1102f1272ae333fd461cede50cc2f4353`.
  Fixture cleanup was complete. The verified existing PostgreSQL container was
  started once and gently stopped once, each with native exit code 0; it ended
  Exited with host port 5433 closed, and the protected named volume was
  preserved. This is not a claim that the volume contents were compared
  bit-for-bit or that PostgreSQL made no internal writes.

  Independent post-database review completed without blockers. One later
  separately authorized full local canonical Browser E2E ran the existing
  `.github/scripts/run-browser-e2e.sh` exactly once through Git Bash with
  process-only `RUNNER_TEMP=/tmp/roa-browser-e2e`, using
  `& 'C:\Program Files\Git\bin\bash.exe' '.github/scripts/run-browser-e2e.sh'`.
  It completed with native exit code 0, 32 passed, 0 failed, 0 did not run, a
  7.1-minute Playwright duration, and an approximately 8.3-minute full-harness
  duration, using one worker, zero retries, the `list` reporter, and no filter.
  Run ID `1f47abcacdfeb303` used isolated project
  `roa-stage18-e2e-1f47abcacdfeb303`. The database and secret-safe log audits
  passed. Cleanup left zero project containers and zero project networks; one
  isolated per-run volume and two run-tagged images remain according to the
  standard lifecycle. The development PostgreSQL container remained Exited and
  host port 5433 remained closed. Protected volume
  `restaurant_ordering_analytics_postgres_data` retained its identity,
  metadata, and mounts; this is not a claim that its contents were compared
  bit-for-bit.

  The PostgreSQL 256/256 result evidences the demo capability-only boundary.
  The local Browser E2E ran in normal `false + stripe_test` and evidences
  normal-runtime regression safety; it is not GitHub CI.

  The frontend already keeps the raw capability in current-tab
  `sessionStorage` and forwards it with Bearer where present. The capability is
  a transferable bearer secret, not proof of a person or tab. At this B4-3B5
  closeout, the visible `My account` link and generic denied state were
  temporarily accepted; no public demo-administrator provisioning or public
  demo-session issuance had occurred.
  The earlier 24.11-second isolated PostgreSQL run remains historical evidence
  for the pre-assertion bytes; the later 25.31-second repeat acceptance of the
  current test bytes is complete. Independent post-database review, the local
  canonical Browser E2E, and final independent review are complete. B4-3B5 was
  committed and pushed on `main` at
  `dcbbe0c3b8b69ac0759c56ed9b48340c55993e0b`; automatic GitHub Actions push run
  `39032664802`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
  `Browser E2E` with `success` for that exact SHA. The automatic Browser E2E is a
  CI job and remains distinct from the local Browser E2E evidence. This closes
  only B4-3B5; Stage 22 remains in progress, and Stage 23 is not started. The
  B4-2 CLI-on-DB, final Menu UX, public demo-administrator provisioning and
  public demo-session issuance, remaining B4, B5/B6, Render/Neon, production
  seed, deployment, and public acceptance remain open.

- **Stage 22 B4 reserved demo session — committed, pushed, and CI green:**
  D-089 adds bodyless `POST /api/v1/auth/demo-session`. The route
  is registered and appears in generated OpenAPI wherever OpenAPI is enabled,
  but it can issue a token only in exact trusted `true + demo`; any other or
  missing runtime pair returns a constant 404 before limiter, database, or
  token access. The permitted path first resolves an independent app-scoped
  limiter bucket of five requests per 60 seconds. Local and test runtimes use
  the direct connection peer. Only production with Render's exact built-ins
  `RENDER=true` and `RENDER_SERVICE_TYPE=web`, a matching public
  `*.onrender.com` hostname/origin, and the portfolio demo runtime accepts one
  valid IPv4 or IPv6 from the edge-overwritten `CF-Connecting-IP`; missing,
  repeated, chained, scoped, or invalid values produce the generic 503 before
  database or JWT access without falling back to the shared proxy peer.
  `X-Forwarded-For` remains untrusted and global proxy-header trust remains
  disabled. Only after this boundary does the route access the canonical token
  service and existing read-only reserved demo-administrator verifier.

  Verification must find exactly one row matching the reserved UUID, email,
  disabled-password marker, active state, and ordinary `admin` role. The route
  cannot provision a User, accepts no password schema, performs no DML, and
  cannot issue `super_admin`. Success uses the existing canonical `user_access`
  issuer and configured short lifetime. Missing, conflicting, inactive, or
  drifted identity, database failure, unavailable token configuration, and
  token failure all produce the same secret-free 503; rate-limit denial is 429
  with `Retry-After`.

  Earlier local evidence includes 37 passing targeted no-database tests and
  one isolated PostgreSQL run of the complete
  `test_demo_session_api.py` and `test_user_auth_api.py` files: 62 passed,
  native exit 0, with the guarded fixture creating, migrating, and removing
  only `restaurant_ordering_analytics_test`. The existing PostgreSQL container
  was started once and stopped once; it ended `exited` with exit code 0 and its
  named volume remained mounted to the same container definition. This is not
  a bitwise volume-content comparison. Those results predate the proxy-bucket
  remediation. Fresh current-byte evidence now includes 244 passing targeted
  no-database tests and one complete repeat of both integration files: 69
  passed, native exit 0, without selection filters or retries. The guarded
  fixture completed. During remediation verification the same identified local
  PostgreSQL container was started twice and stopped twice after the relevant
  complete-file runs; it ended `exited` with exit code 0 and its named volume
  remained mounted to the same container definition, again without a bitwise
  content claim. The earlier Ruff, Black, isort, documentation Prettier, and
  `git diff --check` results must not be treated as rerun on remediated bytes;
  fresh static-gate results are reported separately for the final diff. One
  fresh full backend run with `tests/integration` explicitly excluded completed
  with 1781 passed, native exit 0, on the remediated bytes.

  Two broader backend runs with `tests/integration` excluded each reached 1757
  passed before the same unrelated setup error in
  `test_helper_failure_output_never_echoes_secret_like_values`: pytest lacked
  permission to create its temporary directory, including the explicitly
  requested workspace basetemp. A later run outside that filesystem restriction
  used an explicit basetemp and completed with 1758 passed, native exit 0; its
  temporary directory was then removed. Independent review is complete. The
  15-path implementation was committed and pushed on `main` at
  `aeea2ae39eec17c17eb4a5b59ce6537e4fa1b071`; automatic GitHub Actions push
  run `41894173298`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
  and `Browser E2E` with `success` for that exact SHA. The successful CI
  `Browser E2E` job is the general regression suite and does not constitute a
  dedicated browser test that starts the demo-session path. Later slices added
  the visible button and dedicated browser proof, and the staged false/false
  deployment plus reserved Neon account were separately verified. At that
  slice's closeout, the then-current local pre-activation remediation replaced
  demo Menu/account error paths with static safe states and added exact CSP
  enforcement; its deployment, public activation, and Stage 22-D Render
  acceptance were still open. Later slices closed those administrator-demo
  gates. The later presentation follow-up is committed, CI-green, deployed, and
  separately operator-accepted on laptop and phone. Stage 22 now remains in
  progress for reserved customer provisioning, activation, and public
  customer-demo acceptance; Stage 23 is in progress.

  A later frontend-only plumbing slice adds one bodyless
  `POST /api/v1/auth/demo-session` transport and exposes `startDemoSession()`
  through the existing application-wide `AuthContext`. The transport sends no
  credentials or body, performs no automatic retry, preserves safe 404, 429
  with `Retry-After`, 503, network, timeout, abort, and invalid-response
  outcomes, and uses the existing canonical token parser. The Context action
  reuses request generations, cancellation, current-tab `sessionStorage`, and
  `/api/v1/auth/me`; its phase remains `checking-session`, with no authenticated
  session or User exposed, until that authoritative validation succeeds. No
  visible button, navigation, route, or other UI behavior is added. Current
  local evidence is 82 passing tests across the two targeted auth files and one
  full frontend run with 37 files and 1176 tests passing, all without retry.
  ESLint completed with only the two pre-existing MenuItemForm fast-refresh
  warnings; targeted Prettier and the production build passed. This slice was
  committed and pushed on `main` at
  `ba3b965f1d31088d2b7545627b088f332b7b113b`; automatic GitHub Actions push
  run `41909577872`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
  and `Browser E2E` with `success` for that exact SHA.

  The subsequent provider-unmount cleanup closes the no-initial-session gap:
  unmount always invalidates the active request generation, aborts its
  controller, and prevents a late response from writing a new token or restoring
  the unmounted session even when a transport ignores `AbortSignal`. A token
  already saved before unmount while `/auth/me` is pending remains in current-tab
  storage under the existing revalidation behavior; ordinary unmount of a
  confirmed session also preserves its token. The local targeted AuthContext run
  completed with 39 tests passing. This follow-up was committed and pushed on
  `main` at `af308e6d501591fc7d18b7e5a46452dc643026f4`; automatic GitHub Actions
  push run `41918068453`, attempt 1, completed the same four required jobs with
  `success` for that exact SHA. The successful `Browser E2E` jobs for both
  frontend commits are general CI regression evidence, not a dedicated
  demo-session browser flow.

  The later visible-UX implementation adds a public `Try admin demo` link and
  the matching LoginPage action, gated by the exact frontend build value
  `VITE_ENABLE_DEMO_SESSION=true`. The then-local candidate later committed at
  `90a6c937604fe109fb49b0f451a5e3125410221b` added a separate exact
  `VITE_PORTFOLIO_MODE=true` presentation boundary that hides
  password-login and registration links and forms without enabling that demo
  action. In portfolio mode with the demo-entry flag enabled, `/login` exposes
  only the credential-free demo action; normal non-portfolio builds retain
  their existing login and registration behavior. Both flags control
  presentation rather than authorization. The existing backend remains
  authoritative, while the client waits for canonical `/api/v1/auth/me`
  confirmation before administrator navigation. A visible
  `Portfolio demo · shared synthetic data` badge is driven by a
  presentation-only current-tab `sessionStorage` marker; this marker cannot
  grant access.

  That portfolio-mode candidate passed 253 targeted frontend tests and
  one full frontend run with 1237 passing tests, together with passing
  typecheck, ESLint with zero errors, Prettier, production build, and 104 Free
  Tier contract tests. Earlier visible-UX local evidence comprises 143 passing
  targeted tests across the final three targeted files and one full frontend
  run with 1202 passing tests. The earlier combined targeted run completed with
  215 passing tests before two later tests were added and remains separate
  evidence. One final targeted current-byte check passed 1 of 1. Backend harness
  evidence comprises 71 passing tests and passing quality checks.

  Browser evidence preserves two distinct runs. The first full harness used
  prior bytes: its normal phase completed with 31 passed and 1 failed at the
  focus contract changed by the new demo button, so the dedicated demo phase
  did not run. Its safe cleanup left zero project containers and zero project
  networks. After correcting that test contract, a fresh full harness on the
  current bytes completed the normal phase with 32 of 32 passing in 5.1 minutes
  and the dedicated real-backend demo-session phase with 1 of 1 passing in 2.4
  seconds. Both phases used one worker and zero retries. Database and log audits
  passed, and cleanup again left zero project containers and zero project
  networks. The protected `restaurant_ordering_analytics_postgres_data` volume
  retained its identity, metadata, and mounts; its contents were not compared
  bitwise. The dedicated local real-backend E2E and final independent review
  are complete. The implementation was committed and pushed at
  `d3521d710b3818d41ff9c3e241a169d53adc2642` with title
  `feat: add flag-gated admin demo flow`. Automatic push run `41932477563`,
  attempt 1, completed `Backend`, `Migrations`, and `Frontend` with `success`,
  while `Browser E2E` failed on public-navigation overflow at `/` in its
  320-pixel viewport. The focused wrapping correction was committed and pushed
  at `91c276449b116240e9799328ac207801f6953e36` with title
  `fix: allow public navigation to wrap`. Automatic push run `41934933203`,
  attempt 1, completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E`
  with `success` for that exact SHA. The documentation closeout is committed at
  `b6224845d4007111d63a6485bd786265907f7151`; automatic push run `41936981074`,
  attempt 1, completed the same four jobs with `success` for that exact SHA. The
  later operator-controlled public canary used source commit
  `0cb135d9157d3d6fdccbff3e11b605f6bb452933`; automatic push run `42376544571`,
  attempt 1, passed all four required jobs. `CANARY_PASS` issued one JWT, and
  canonical `/api/v1/auth/me` resolved the exact active ordinary `admin`, never
  `super_admin`. The first disabled-state observation was `ROLLBACK_FAIL`; its
  cause was not established. A later `ROLLBACK_PASS` restored exact 404.
  Rollback source commit `dadc63198295cf3a1f89c44b8a161e8330306bb9` passed all
  four jobs in automatic run `42494896475`, attempt 1, and the operator confirmed
  manual deployment of that SHA to both services. A later Blueprint Manual Sync
  displayed `Resources already up to date`; that observation does not
  independently prove which exact SHA the sync evaluated. Fresh 2026-11-08
  checks returned health and readiness 200 and bodyless demo-session 404 without
  token or cookie. Both flags are false; no new demo JWT is issued, and the
  button is hidden. The canary JWT could remain usable for the remainder of its
  configured 30-minute TTL. This API-level canary is not public Browser E2E of
  the complete visible journey. Stage 22 remains in progress, and Stage 23 is
  not started.

- **Stage 22 deployment demo dataset seed — committed repository boundary; live
  execution unverified:**
  D-088 adds a separate `python -m app.seed.deployment` command without changing
  the local-only `app.seed`. The command requires the exact operator
  confirmation, aware reference end, canonical plan SHA-256, full release SHA,
  exact `production + true + demo`, a dedicated pooled Neon URL for
  `roa_runtime`, the matching expected database, and exact schema head 0009. It
  reads no `.env`, rejects target-changing `PG*`, verifies actual database and
  role identity plus read-write and `public`-only session state, and holds one
  transaction-scoped advisory lock around the unchanged atomic writer.
  Migration remains a separate prerequisite and is never run by this command.
  The existing exact no-op and partial/drift/collision STOP semantics remain
  authoritative, and CLI failures use stable secret-free messages.

  Fresh no-database acceptance completed with 21 passed. One isolated
  PostgreSQL run of the new deployment wrapper plus the complete existing
  portfolio-persistence regression initially recorded 15 passed and one failed
  test-only Analytics assertion because the test constructed the reserved demo
  administrator with a non-canonical disabled password hash. After correcting
  only that test fixture to the existing canonical constant, one complete
  repeat of the same two files recorded 16 passed in 25.48 seconds. The green
  run proves 500 Orders, 484 Payments, 449 succeeded Payments, NOK 31,542,500
  revenue, NOK 70,251 average order value, the existing product/category/order
  type and CSV expectations, exact zero-DML rerun, partial-state refusal, and
  wrong-target refusal on the isolated database. The fixture removed the test
  database; the development database OID remained 16384, unrelated clients were
  zero, the existing container was returned to `exited`, and the named volume
  was preserved. This is not evidence that volume contents were compared
  bit-for-bit.

  The implementation is committed at
  `70df05f36bf4075bdb6ad212306bb0bdcb113dc4`. Repository history does not
  independently establish the current production reference end, Neon/Render
  resource, credential, migration, exact seed execution, or public URL state.
  It also does not prove current least-privilege DML grants for `roa_runtime`.
  Read-only target verification is required before any invocation or rerun.

- **Stage 22 staged activation and reserved-account lifecycle — historical
  false/false boundary:** at that staged-release boundary, D-090 added strict
  `DEMO_SESSION_ISSUANCE_ENABLED`, defaulting to false and required in addition
  to exact `true + demo`. `render.yaml` pins this backend gate and frontend
  `VITE_ENABLE_DEMO_SESSION` to false. A hidden-input operator command binds the
  exact local release, independently copied pooler host, `roa_portfolio`,
  `roa_runtime`, the `roa_migrator`/`roa_owner` role contract, `public` search
  path, schema 0009, and reserved account. `verify-state` is read-only and,
  together with provisioning, also binds the canonical plan hash and counts.
  Confirmed provision creates only the exact ordinary active reserved admin
  when absent, an exact rerun is a no-op, and drift is a STOP. Confirmed
  deactivation intentionally remains independent of dataset drift and is the
  scoped rollback for existing demo JWTs because protected requests reload
  current User state. Disabling
  issuance alone stops new tokens and does not revoke existing ones; shared JWT
  key rotation would invalidate unrelated sessions too. The operator-confirmed
  staged release uses this boundary with both public flags false.
  A subsequent one-shot read-only target diagnostic passed the exact session
  identity, database, transaction-read-only, and public-search-path gates. It
  isolated the remaining target rejection to Neon's provider-managed
  `cloud_admin` appearing beside `roa_migrator` in the effective
  `SET ROLE roa_owner` inventory. The narrow follow-up accepts exactly that
  managed pair while retaining direct membership with `SET OPTION`
  exclusively for `roa_migrator`, rejecting `roa_runtime` and every additional
  application role. Later state verification passed, exact provisioning created
  the reserved account once, and the subsequent read-only verification retained
  the canonical counts with status `active`. The subsequent bounded canary and
  rollback preserved the lifecycle boundary: issuance and visibility are again
  false. Disabling issuance stops new tokens but does not revoke the token
  already issued during canary; it could remain valid until the 30-minute TTL
  expired.

- **Stage 22-B0 demo design:** its B3 payment design is implemented through
  B3-2B, and bounded public demo-session issuance plus canonical identity were
  verified and rolled back. The canary did not exercise Order or Payment
  creation. D-091 defines the committed capacity boundary: one
  PostgreSQL transaction advisory lock serializes the global
  `portfolio_runtime` Order count and insert at a maximum of 100, while each
  runtime Order permits at most three demo Payments. Exact existing-key replay
  remains available at the Payment limit. New capacity denials use stable 503
  for Orders and stable 409 for a fourth new Payment key, with no committed
  denial-path DML. `portfolio_seed`, `live`, and normal
  `false + stripe_test` remain unaffected; Admin Orders, Analytics, and CSV
  retain their intentionally shared portfolio scope. Local static gates passed.
  One complete nine-file isolated PostgreSQL invocation passed 579 tests
  without retry, including the 99/100/101 boundary, concurrent creation at 99,
  existing-key Payment replay at capacity, a fourth new-key denial, and
  Orders/Analytics/CSV regressions. The frontend passed 220 targeted tests and
  1,211 tests in its full suite. Independent review, commit, CI, and later
  public evidence are recorded separately. No automatic prune is implemented.
  D-092 adds the committed manual reset
  boundary through the existing hidden-input deployment operator. It requires
  a separate exact confirmation, target/role/search-path/revision/plan/seed
  checks, the same transaction advisory lock as runtime Order creation, a
  complete safe runtime inventory, child-first deletion, exact rowcount and
  final empty-scope checks, and a second canonical-seed verification before
  commit. Owner drift, unsafe Payments, related StripeEvent rows, inconsistent
  aggregates, or an unexpected Order/Payment foreign key are atomic STOPs. An
  empty rerun emits no DELETE. This path is not an endpoint, scheduler, startup
  hook, repair, or automatic prune. At that reset-implementation boundary it had
  not been run against Neon and both public demo flags were false. The current
  bytes passed 38 operator tests,
  17 focused reset integration tests, and one 461-test isolated PostgreSQL
  regression covering reset, Orders, demo Checkout, Admin Orders, the canonical
  seed, Analytics, and CSV. Any production reset still requires separate
  authorization.
- **Stage 22-A/C/D:** the false/false rollback at
  `dadc63198295cf3a1f89c44b8a161e8330306bb9` remains historical evidence. The
  later administrator-demo activation passed the 14/14 public Stage 22-D report
  recorded in the current reconciliation above, and the public custom domain is
  live. The 22-F presentation follow-up is committed, CI-green, deployed, and
  operator-accepted on laptop and phone. Stage 22 remains in progress for the
  disabled and unprovisioned customer-demo path. The customer flags remain
  false, and clean current-byte PostgreSQL evidence plus dedicated local
  three-phase customer-demo Browser E2E evidence do not replace public
  customer-demo acceptance.
- **Stage 23 — Portfolio Documentation & Case Study:** in progress. The public
  case study is published; final screenshots, architecture presentation, and
  remaining CV-facing material remain open.

## Known limitations

- The backend exposes health, public menu and quote endpoints, mixed guest or
  authenticated ordering and payment flows, secure public status and personal
  account reads, authenticated administrator operations and reports, and
  super-admin User governance. The unified customer and administrator frontend
  is completed and acceptance-verified.
- Unified authentication has no refresh, logout, revocation, password
  reset/change, or MFA. Its limiter is per process and resets on restart.
- Repository migration 0009 is implemented and verified. The latest recorded
  development-database evidence is the historical 0008 state from Stage 16F
  ENV1; its current revision is unverified because B2-3 did not connect to or
  mutate it. During Stage 16F ENV1, the development database was backed up
  outside the repository and upgraded
  through the approved `0006 -> 0007 -> 0008` path. The historical
  administrator remains an active `super_admin`; current Compose binds project
  PostgreSQL at `127.0.0.1:5433` to container port 5432, and the separate host
  PostgreSQL service on port 5432 was not modified.
- RestaurantTable provisioning and administration have not started, so Stage 8
  only provides the persistence and validation foundation.
- Order creation has no idempotency key; a network retry can create a duplicate
  Order. Its fixed-window limiter is per process and resets on restart.
- D-016 is enforced by the implemented administrator cancellation transition,
  and D-017 is verified with PostgreSQL concurrency tests across cancellation,
  Checkout, and webhook flows.
- Stage 10 verifies and durably deduplicates Stripe webhook events and applies
  Stripe-test terminal Payment outcomes. D-082's in-process selector is the
  separate terminal authority for demo Payments. Public Order status still
  exposes no `payment_summary`, and Stage 12 exposes no StripeEvent diagnostic
  API.
- B3-2B retains documented non-blocking limits: focused endpoint evidence does
  not add a direct case for every tampered provider-key/stored-state/
  re-authorization combination; an inherited older denial assertion has a CTE
  blind spot; the bounded SQL tokenizer intentionally does not recognize every
  mutating function, `CALL`, `DO`, `COPY`, or DDL form; cleanup cannot be
  guaranteed for indefinitely hung DBAPI I/O; and frontend aware-datetime
  validation ultimately relies on `Date.parse`. Earlier B2 and B3-1 limitations
  remain open unless separately closed.
- Stage 13 provides no RestaurantTable administration, menu DELETE, refund,
  actor attribution, generic audit log, cost or margin analytics, or time
  series. Stage 21-F4A presents only the existing authoritative aggregate
  Analytics contract and adds no trend, FX, payment-reconciliation, or margin
  inference. Stage 14 CSV exports are synchronous and buffered in memory;
  Stage 21-F4B presents only those existing downloads and adds no scheduling,
  history, formats, or shared Analytics state. D-064 keeps downloaded Blob bytes
  opaque, so validation remains bounded to a successful response, `text/csv`
  MIME metadata, and the safe filename contract rather than content sniffing.
  Streaming and background exports are deferred until measured scale justifies
  them.
- A real Stripe CLI smoke remains optional and manual. Stripe tests use injected
  adapters or test fakes and synthetic signed webhooks; runtime demo Checkout is
  a distinct persisted provider path and performs no Stripe traffic. Stage 18
  performs no real Stripe traffic.
- The existing `python -m app.seed` remains restricted to the exact local
  development database and is not a production bootstrap process. The separate
  operator-gated deployment dataset command is not automatic and has not been
  run against Neon; target provisioning, runtime-role grants, migration, and an
  exact approved invocation remain required.
- Stage 17 provides a repeatable loopback-only local container stack. Stage 20
  adds deployment-ready configuration, security contracts, portable images,
  migration isolation, and an immutable release blueprint, but does not itself
  provision a public deployment. Stage 22 later provisioned and accepted the
  public administrator baseline. The presentation follow-up is deployed and has
  separate operator laptop/phone acceptance; the disabled, unprovisioned
  customer-demo path remains Stage 22 work.
- Stage 17 acceptance used programmatic SPA and API HTTP smoke, not browser E2E.
  Stage 18 now supplies the required browser proof through Playwright Test
  1.62.1 and real Chromium only. The in-app browser was unavailable and is not
  claimed; Axe, Cypress, cross-browser coverage, and any second E2E framework
  are outside the implemented scope.
- Unified User persistence, customer registration/authentication, role
  management, Order ownership, read-only own-order API and frontend, and
  `/admin/users` UI are implemented. Refresh tokens, password recovery, MFA,
  and refunds have not started. Continuous integration is implemented and live
  acceptance-verified, and Stage 20 deployment readiness is complete. The
  public administrator release and presentation follow-up are deployed and
  accepted within their recorded evidence boundaries. Stage 22 remains open for
  reserved customer provisioning, activation, and public customer-demo
  acceptance, while Stage 23 remains in progress for its remaining portfolio
  material.

## Historical Stage 19 verification

Stage 19-1 through Stage 19-4 completed by 2026-08-24. During the historical C1
boundary, Stage 19 was complete but uncommitted and Stage 19-C2 had not started.
C2 subsequently completed independent review and the final commit at
`ad637053e2fb4979cf1bf5f5cc8c3a7f95317079`:

- The GitHub Actions workflow runs on `ubuntu-24.04` for pull requests, pushes
  to `main`, and manual dispatch. Concurrency cancels superseded runs, and
  workflow permissions are limited to `contents: read`
- The exact job and required-check names are `Backend`, `Migrations`,
  `Frontend`, and `Browser E2E`. The first three jobs are independent;
  `Browser E2E` declares all three in `needs` and runs only after their success
- Third-party actions use immutable full-commit SHA pins. Python CI dependencies
  are hash-locked, and the workflow uses only synthetic CI-specific PostgreSQL,
  authentication, and webhook values. It requires no GitHub Secrets, real
  Stripe traffic, or real `.env` file; it uses `pull_request`, never
  `pull_request_target`
- Live GREEN #1 passed all four jobs, including Playwright 8/8. The controlled
  RED made `Frontend` fail exactly as intended, `Browser E2E` was skipped by its
  dependency gate, and `Backend` and `Migrations` remained independent. After
  the one-assertion regression was reverted, live GREEN #2 passed all four jobs,
  including Playwright 8/8
- The temporary acceptance pull request, branch, and worktree were cleaned
  without merge. Count-only log and artifact audits found no real secret or
  credentialed DSN exposure and no uploaded artifact, and `main` remained at
  the committed Stage 18 hash
  `a1999f9ce22d92876c38a71e24ad9ff8c43075d2` throughout acceptance
- Hosted Chromium exposed intrinsic grid overflow in `/menu` cards and the user
  agent `<dd>` margin overflowing `/admin/users` at the mobile viewport.
  `MenuPage.module.css` now constrains the card grid with
  `grid-template-columns: minmax(0, 1fr)`, and `AdminUsersPage.module.css`
  applies `.cardDetails dd { margin: 0; }`. The strict Playwright overflow
  assertion remains strict; production CSS was fixed instead of weakening the
  test
- After live acceptance, `main` branch protection was configured to require
  exactly `Backend`, `Migrations`, `Frontend`, and `Browser E2E`, with strict
  status checks enabled. Administrator enforcement is intentionally disabled at
  this stage; force pushes and branch deletion are disabled
- The backend baseline remains 1654/1654 tests plus Ruff, Black, and isort. The
  frontend baseline remains 890/890 tests plus browser E2E type checking,
  ESLint, Prettier, the production build, and zero vulnerabilities in both npm
  audits. Alembic has the single `0008_add_order_ownership` head, and migration
  round-trip/no-drift passed 8/8
- At the historical C1 boundary, C1 touched exactly six authoritative documents.
  The cumulative Stage 19 union was exactly 12 physical paths, `A3 / M9 / D0`,
  with an empty index. C2 subsequently passed and Stage 19 was committed at
  `ad637053e2fb4979cf1bf5f5cc8c3a7f95317079`
- The real `.env`, host and development PostgreSQL instances, development
  database fingerprint, and retained acceptance volumes remain unchanged. No
  acceptance container or network is running. At that historical boundary,
  Stage 20 readiness and Stage 21 UI/UX work had not started. Both subsequently
  completed locally. Their closeouts did not claim a public deployment; the
  later Stage 22 provider state is recorded in the current sections above

Historical Stage 18 verification completed by 2026-08-23. Stage 18-C2 then
completed independent review and the final commit at
`a1999f9ce22d92876c38a71e24ad9ff8c43075d2`:

- Stage 18 uses Playwright Test 1.62.1 with real Chromium as its sole browser
  E2E framework. The deterministic configuration uses `workers=1`,
  `retries=0`, no trace, video, HAR, or `storageState`, and screenshots only on
  failure
- Every run uses a unique isolated Compose project, PostgreSQL database, and
  named volume with synthetic credentials. Disposable browser-E2E data never
  targets the development database, and the real `.env` is not loaded or
  modified
- The test-only `backend/e2e_harness.py` supplies an opaque fake Checkout
  handle to the browser. A process-local registry retains the trusted Checkout
  and payment facts, including amount, status, and internal identifiers. The
  normal application contract keeps the Order capability in the browser, but
  fake completion accepts only the opaque handle and neither accepts nor uses
  that capability. The synthetic webhook secret is separate server
  configuration and is never browser-supplied or exposed. The harness signs a
  synthetic webhook, sends it through the real webhook endpoint, makes no real
  Stripe request, and adds no production E2E backdoor
- Stage 18-2 verified landing, navigation and deep links, unified
  authentication and logout, protected routes, account ownership, and
  cross-user privacy. Stage 18-3 verified guest ordering, fake Checkout, signed
  webhook payment success, unpaid-order denial, the administrator lifecycle to
  completion, `customer -> admin` User role promotion, and super-admin RBAC.
  Stage 18-4 verified the required responsive viewports plus keyboard and focus
  behavior
- Stage 18-5 ran the complete suite twice on two fresh isolated stacks. Run A
  passed 8/8 and Run B passed 8/8, with zero unexpected console errors, page
  errors, or failed network responses. The required proof is Playwright-driven
  Chromium; the unavailable in-app browser is not claimed, and no Axe, Cypress,
  second E2E framework, or real Stripe was used
- Trace, video, HAR, and `storageState` capture remained disabled, screenshots
  remained failure-only, and both successful runs left no browser artifact or
  temporary environment file. Synthetic secrets, credentials, JWTs,
  capabilities, DSNs, and webhook secrets were neither logged nor persisted
- The backend passed 1654/1654 tests plus Ruff, Black, and isort. The frontend
  passed 890/890 tests plus ESLint, Prettier, and the production build. Both
  `npm audit --omit=dev` and the full `npm audit` reported zero
  vulnerabilities. Alembic exposed the single `0008_add_order_ownership` head,
  and the migration round-trip/no-drift suite passed 8/8
- Read-only before/after checks preserved the real `.env` byte-for-byte, host
  PostgreSQL on port 5432 and PID 6120, healthy development PostgreSQL on port
  5433, the development named volume, and the exact development fingerprint:
  revision 0008, one User with roles `0/0/1`, five categories, 15 menu items,
  two orders, two order items, and zero Payment or StripeEvent rows
- No acceptance container or network remains running. Seven detached Stage
  17/18 acceptance volumes are retained intentionally because their deletion
  requires separate explicit approval; C1 does not delete them
- Stage 18-C1 changed exactly six authoritative documents. After those updates
  and the one-file C2-FIX1 stabilization, the cumulative Stage 18 union is
  exactly 22 physical paths, `A10 / M12 / D0`, with an empty index. Stage 18-C2
  subsequently completed independent review and the final commit

Historical Stage 17 verification completed on 2026-08-22; Stage 17-C2 then
completed independent review and the final commit:

- Stage 17-1 created the non-root Python 3.12 backend image with a
  production-only, hash-locked dependency set and one Uvicorn worker. Stage
  17-2 created the non-root static Nginx image, same-origin `/api` proxy, SPA
  deep-link fallback, and `/healthz`; no dev server or wildcard CORS is present
- Stage 17-3 created exactly four services: `postgres`, one-shot `migrate`,
  private `backend`, and sole-ingress `frontend`. The frontend binds only
  `127.0.0.1:5173 -> 8080`, PostgreSQL binds only
  `127.0.0.1:5433 -> 5432`, and backend and migrate publish no host ports. App
  and data networks are separated, and the persistent PostgreSQL volume remains
  explicit
- Backend, migrate, and frontend use non-root runtimes with read-only root
  filesystems, writable tmpfs mounts, `cap_drop: ALL`, and
  `no-new-privileges`. Startup performs no seed, bootstrap, reset, downgrade, or
  implicit application-lifespan migration
- Stage 17-4 preserved `/health` as process liveness, added `/ready` as a safe
  `SELECT 1` database readiness boundary, retained the explicit one-shot
  `alembic upgrade head`, and added a read-only
  `alembic current --check-heads` before Uvicorn. The startup chain is
  PostgreSQL healthy -> migration success -> backend head check and readiness
  -> frontend startup and `/healthz`
- The current regression baseline is 1590/1590 backend tests and 890/890
  frontend tests. Backend and frontend quality gates and dependency audits
  passed. Alembic has one `0008_add_order_ownership` head, and all eight
  migration round-trip/no-drift tests passed
- Stage 17-5 used a unique isolated Compose project with separate synthetic
  environment values, loopback ports, networks, and volume. The real `.env`,
  development project, and development database were not acceptance targets
- Two explicit isolated migration runs and the managed startup migration all
  completed at revision 0008. Canonical register, login, and `/me`, legacy-auth
  404s, the X-Forwarded-For spoof negative test, restart persistence, container
  hardening, and secret, image, history, environment, and log audits passed
- Programmatic HTTP acceptance through the frontend verified `/`, `/menu`, and
  `/login` SPA/deep-link behavior, `/healthz`, API JSON routing, and non-SPA
  unknown API responses. Browser automation was unavailable, so this evidence
  is not a browser E2E claim; at that Stage 17 boundary, Stage 18 had not
  started
- Shutdown used `docker compose down` without `-v`. Acceptance containers and
  networks were removed, while the detached Stage 17 acceptance volume was
  retained intentionally
- Read-only before/after checks preserved host PostgreSQL on port 5432 and PID
  6120, healthy development PostgreSQL on port 5433, the development named
  volume, the real `.env`, and the exact development fingerprint: revision
  0008, one User with roles `0/0/1`, five categories, 15 menu items, two orders,
  two order items, and zero payments
- At the historical C1 boundary, Stage 17 changed exactly six authoritative
  documents and the cumulative union was exactly 17 physical paths,
  `A6 / M11 / D0`, with an empty index. All C1 gates subsequently passed, and
  Stage 17-C2 completed independent review and the final commit on 2026-08-22

Stage 16G final security sign-off and commit completed on 2026-08-20:

- Stage 16G-1 removed the legacy backend administrator-auth compatibility.
  Runtime authentication is canonical-only: `User`, `user_access`,
  `UserBearer`, `AUTH_JWT_SECRET`, and
  `AUTH_ACCESS_TOKEN_EXPIRE_MINUTES`
- The high-risk backend suite passed 686 tests in 19 files, the full backend
  suite passed 1587 tests, and the frontend suite passed 890 tests in 31 files.
  Backend and frontend quality gates, dependency audits, the single 0008 head,
  and eight migration round-trip/no-drift tests passed
- Security-remediated isolated acceptance verified the unified identity and role
  boundaries. The development database fingerprint and local PostgreSQL
  environments remained unchanged, and the local credential hygiene issue was
  remediated without recording a credential or DSN
- Stage 16G-C2 completed independent review, security sign-off, and the final
  commit. Stage 17 work followed that committed boundary

Historical Stage 16F-C1 documentation and cumulative pre-commit validation
completed on 2026-08-14:

- Stage 16F slices F1 through F6 plus FIX1, FIX2, and ENV1: complete in exactly
  74 physical paths and 119 cumulative slice-counted paths before C1
- C1 documentation scope: exactly six source-of-truth files; final Stage 16F
  scope is exactly 80 physical paths and 125 cumulative slice-counted paths
- Landing and `/menu`, unified authentication and registration, shared session
  handling, mixed guest/authenticated ordering, personal account Order reads,
  and super-admin User governance: implemented
- Frontend C1 targeted suite: 780 passed in 25 files. Full suite: 890 passed in
  31 files. ESLint, Prettier check, TypeScript/Vite build, and both npm audits
  passed; the accepted approximately 502 kB chunk warning remains
- Backend C1 targeted suite: 273 passed. Full suite: 1584 passed with the single
  accepted Starlette TestClient/httpx deprecation warning. Ruff, Black check,
  and isort check passed; no backend source changed
- Alembic exposes the single `0008_add_order_ownership` head. The isolated
  round-trip and no-drift suite passed 8 tests
- Repository, Alembic, and development database head:
  `0008_add_order_ownership`. ENV1 backed up the development database outside
  the repository, upgraded it through 0007 to 0008, preserved the historical
  administrator as an active `super_admin`, and did not modify host PostgreSQL
  on port 5432
- The automated browser environment was unavailable. Developer/user manual
  local-browser QA, including the final FIX2 recheck, passed and is the accepted
  manual evidence; no manual QA blocker remains
- Git whitespace validation passed. Stage 16F-C2 has not started; Stage 16G and
  Stage 17 have not started

Historical Stage 16E-C1 documentation and pre-commit validation on 2026-08-13:

- Stage 16E slices E1 through E5 plus FIX1: implemented in exactly 30 physical
  paths and 34 cumulative slice-counted paths before C1
- C1 documentation scope: exactly six source-of-truth files; Stage 16E physical
  scope becomes 36 paths and cumulative slice count becomes 40
- Nullable Order ownership, mixed guest/canonical creation, owner-or-capability
  status and Checkout, strict personal account reads, privacy boundaries, and
  security/concurrency hardening: implemented
- Backend full suite: 1584 passed with one accepted Starlette deprecation
  warning; Ruff, Black, isort, Alembic single head, migration round-trip,
  no-drift, OpenAPI, scope, and security checks: PASS
- Frontend full suite: 485 passed; ESLint, Prettier check, TypeScript/Vite build,
  production audit, and full audit: PASS. Stage 16E changed only two test files
  to freeze Date deterministically; production frontend source is unchanged
- Repository and Alembic head: `0008_add_order_ownership`; development DB:
  deliberately remains at `0006_create_admin_user_model` pending a separately
  approved `0006 -> 0007 -> 0008` operation
- Stage 16E-C2 has not started; Stages 16F, 16G, and 17 have not started

Historical Stage 16D-C1 documentation and pre-commit validation on 2026-08-12:

- Stage 16D slices D1 through D5: implemented in 38 physical paths and 55
  cumulative slice-counted paths before C1
- C1 documentation scope: exactly six source-of-truth files; Stage 16D physical
  scope becomes 44 paths and cumulative slice count becomes 61
- Unified User migration, public register/login/me, administrator compatibility,
  database-authoritative admin/super-admin RBAC, secure bootstrap, User list and
  role mutation, and AUTH configuration transition: implemented
- Backend full suite: 1522 passed; Ruff, Black, isort, Alembic head, migration
  round-trip, database safety, repository scope, and security checks: PASS
- Repository and Alembic head: `0007_unify_user_auth_roles`; development DB:
  deliberately remains at `0006_create_admin_user_model`
- Stage 16E, 16F, and 16G have not started; Stage 17 has not started

Historical Stage 16C-1 documentation and automated acceptance audit on
2026-08-12:

- Stage 16B-1 through B6 administrator frontend implementation: complete
- Dedicated admin auth/session, order reads and explicit mutations, menu
  management, analytics, and three secure CSV downloads: implemented
- Frontend full suite: 485 passed; ESLint, Prettier check, TypeScript/Vite build,
  and both npm audits: PASS before documentation-only C1 updates
- User-performed manual administrator responsive QA at 375x812, 768x1024, and
  1280x800, covering login, AdminShell/navigation, orders, order detail/actions,
  menu, analytics, exports, and keyboard/focus behavior: PASS
- At the Stage 16C boundary, the accepted target recorded anonymous guest ordering, unified User roles
  `customer`/`admin`/`super_admin`, database-authoritative role checks, secure
  super-admin bootstrap, nullable Order ownership, own-order history, landing
  and unified-auth routes, and isolated frontend transports: documented only
- At that historical boundary, runtime remained the separate AdminUser backend
  plus anonymous guest ordering; Stage 16D had not started
- Stage 16C cumulative scope was exactly 50 unique paths, including six
  documentation paths

Stage 15 completed and verified on 2026-08-12:

- Exactly seven route entries, including the not-found wildcard, with no
  administrator, account, or dead placeholder route: PASS
- Public menu retrieval without `available_only`, local category and
  availability filters, backend ordering, unavailable-item visibility, safe
  image handling, and cautious allergen wording: PASS
- Identifier-and-quantity cart, 1–99 quantity range, 50 unique-item limit,
  duplicate merge, versioned `sessionStorage`, corrupted-data discard, no
  `localStorage`, 400 ms quote debounce, stale cancellation, and server totals:
  PASS
- Fresh quote before non-idempotent order creation, duplicate submit guard, no
  ambiguous automatic retry, explicit duplicate warning, and one-time guest
  token confinement: PASS
- Canonical UUIDv4 Checkout idempotency, same-key ambiguous retry, new key only
  after explicit post-502 action, same-tab hosted redirect, and neutral return
  semantics: PASS
- Protected fulfilment polling with six statuses, immediate request, one request
  in flight, 8-second cadence, 8/16/30-second backoff, hidden/offline pause,
  resume, terminal stop, privacy-preserving 404, and no Payment status: PASS
- Frontend full suite: 263 passed; ESLint, Prettier check, TypeScript/Vite build,
  npm production audit, and npm full audit: PASS
- Source and repository scans found no real secret, credential, guest-token
  value, persisted Checkout URL, real Stripe identifier, runtime
  `localStorage` use, generated report, or forbidden frontend artifact: PASS
- User-performed manual responsive acceptance at 375x812, 768x1024, and
  1280x800, covering the customer flow from public menu through secure order
  status: PASS
- Responsive product cards, cart and quantity controls, server quote states and
  totals, order-type/table validation, order and Checkout CTA states, neutral
  return screens, status timeline, long-text wrapping, and absence of material
  horizontal overflow: PASS
- Keyboard navigation, visible focus, usable controls and touch targets, no
  payment-success claim on return pages, and no color-only status semantics:
  PASS
- Stage 16 Administrator Frontend was not started at the Stage 15 verification
  boundary; the current Stage 16 progress is recorded above

Stage 14 verified on 2026-08-11:

- Exactly three AdminBearer CSV routes for orders, full product sales, and
  qualified succeeded payments, with no public or fourth export route: PASS
- Strict aware ranges, half-open UTC filtering, source-specific order creation
  or Payment success time, uppercase currency, exact filters, and unknown-query
  rejection: PASS
- Exact headers, deterministic ordering and filenames, integer minor-unit
  amounts, Europe/Oslo ISO 8601 offsets, and empty header-only responses: PASS
- UTF-8-SIG, one BOM, comma delimiter, minimal double-quote quoting, CRLF,
  Unicode, formula neutralization, apostrophe preservation, and NUL removal:
  PASS
- Historical product grouping, full CSV without JSON top-N, immutable
  snapshots, qualified-Payment deduplication, and mixed-currency protection:
  PASS
- One set-based report SELECT per route, zero DML, no provider calls, no N+1,
  no generated file, and non-blocking EXPLAIN plans: PASS
- CSV utility 29, CSV integration 92, and administrator auth/OpenAPI 16 tests
  passed
- Stage 13 regression: analytics schemas 59 and analytics API 78 tests passed
- Stage 12 regression: admin orders 63, admin menu 18, and admin order
  concurrency 5 tests passed
- Full pytest suite: 1379 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Alembic remains at `0006_create_admin_user_model`; Stage 14 requires no model,
  index, migration, or persistence change: PASS
- Development menu remains 5/15; RestaurantTable, Order, OrderItem,
  OrderStatusHistory, Payment, and StripeEvent counts remain zero; the one
  existing development administrator remains unchanged: PASS
- Isolated test database removal, named-volume preservation, local PostgreSQL
  18 preservation, and port cleanup: PASS

Stage 13 verified on 2026-08-11:

- Four AdminBearer analytics routes and exactly six roadmap KPIs: PASS
- Qualified succeeded-Payment source, earliest transitioned successful
  StripeEvent time, distinct paid orders, and per-currency `ROUND_HALF_UP` AOV:
  PASS
- Historical product/category snapshots, order-type breakdown, per-currency
  top-N, deterministic ordering, mixed-currency protection, and empty-result
  contracts: PASS
- Half-open UTC filtering, equivalent instants, Europe/Oslo response metadata,
  spring and autumn DST boundaries, and naive-datetime rejection: PASS
- One set-based SELECT per endpoint, zero DML, no provider calls, no N+1, SQL
  window ranking, and no current catalog joins: PASS
- Full pytest suite: 1258 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Alembic remains at `0006_create_admin_user_model`; Stage 13 requires no model,
  index, or migration change: PASS
- Development menu remains 5/15; RestaurantTable, Order, OrderItem,
  OrderStatusHistory, Payment, and StripeEvent counts remain zero; the one
  existing development administrator remains unchanged: PASS
- Isolated test database removal, named-volume preservation, local PostgreSQL
  18 preservation, and port cleanup: PASS

Stage 12 verified on 2026-08-11:

- Administrator order list, filters, deterministic pagination, detail,
  immutable snapshots, safe Payment summaries, and bounded SQL: PASS
- Exact fulfilment graph, succeeded-payment acceptance, D-016 cancellation,
  D-017 lock order, atomic history, and concurrent transitions: PASS
- Six administrator menu routes, strict schemas, normalized uniqueness,
  row-locked PATCH operations, soft deactivation, independent activity and
  availability, public-menu and quote regression, and snapshot immutability:
  PASS
- Admin order schemas 10, order statuses 48, admin menu schemas 56, admin order
  API 63, admin order concurrency 5, payment cancellation 11, Checkout
  concurrency 11, webhook concurrency 13, admin menu API 18, and admin auth API
  16 tests passed
- Full pytest suite: 1121 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Alembic remains at `0006_create_admin_user_model`; Stage 12 requires no model
  or migration change: PASS
- Development menu remains 5/15; RestaurantTable, Order, OrderItem,
  OrderStatusHistory, Payment, and StripeEvent counts remain zero; the one
  existing development administrator remains unchanged: PASS
- Isolated test database removal, named-volume preservation, local PostgreSQL
  18 preservation, and port cleanup: PASS
- No table administration, DELETE menu route, refund, StripeEvent API, generic
  audit log, Stage 13 implementation, secret, or Git history operation: PASS

Stage 11 verified on 2026-08-09:

- Independent AdminUser, Argon2id, JWT, login, Bearer, limiter, bootstrap,
  OpenAPI, exposure, and concurrency audit: PASS
- Administrator passwords 20, schemas 19, tokens 55, models 14, migration 3,
  auth API 16, bootstrap 23, and rate-limit 22 tests passed
- Full pytest suite: 925 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Isolated `0005_create_stripe_event_model` to
  `0006_create_admin_user_model` upgrade, downgrade, second upgrade, model
  parity, and no-drift lifecycle: PASS
- Development database migrated additively from `0005` to `0006` without
  changing OID 16384 or any seed UUID, business value, or timestamp: PASS
- Development menu remains 5/15; RestaurantTable, Order, OrderItem,
  OrderStatusHistory, Payment, StripeEvent, and AdminUser counts remain zero:
  PASS
- Read-only health, menu, availability, approved quote 53700, docs, OpenAPI,
  and bootstrap-help smoke: PASS
- No public registration, automatic administrator, real JWT secret, bootstrap
  execution, development seed, Stage 12 endpoint, or Git history operation:
  PASS

Stage 10 verified on 2026-08-08:

- Independent StripeEvent, signature, service, HTTP, state-machine, exposure,
  idempotency, and concurrency audit: PASS
- StripeEvent models 37, migration 3, webhook adapter 32, webhook API 44, and
  webhook concurrency 12 tests passed
- Full pytest suite: 757 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Isolated `0004_create_payment_model` to `0005_create_stripe_event_model`
  upgrade, downgrade, second upgrade, model parity, and no-drift lifecycle: PASS
- Development database migrated additively from `0004` to `0005` without
  changing OID 16384 or any seed UUID, business value, or timestamp: PASS
- Development menu remains 5/15; RestaurantTable, Order, OrderItem,
  OrderStatusHistory, Payment, and StripeEvent counts remain zero: PASS
- Read-only health, menu, availability, approved quote 53700, docs, and OpenAPI
  smoke: PASS
- D-016 and D-017 remain verified; webhook/Checkout and webhook/cancellation
  races complete without deadlocks: PASS
- No public payment summary, cancellation endpoint, real Stripe request, seed,
  or demonstration financial data: PASS

Stage 9 verified on 2026-08-07:

- Independent Payment model, migration, Stripe adapter, checkout protocol,
  exposure, and concurrency audit: PASS
- PostgreSQL 17 health and host-to-container mapping `5433:5432`: PASS
- `0003_create_order_models` to `0004_create_payment_model` upgrade, downgrade,
  second-upgrade lifecycle on the isolated test database: PASS
- Payment statuses/policy 9, Checkout schemas 28, Stripe adapter 33, rate
  limiter 16, Payment models 33, Payment migration 3, Payment cancellation 10,
  Checkout API 31, and Checkout concurrency 10 tests passed
- Public Menu 33, Order Quote 45, Order Creation 26, Order Status 14, Seed 25,
  Order Models 81, and Order Migration 3 regression tests passed
- Full pytest suite: 628 passed with one accepted Starlette warning
- Ruff, Black, isort, OpenAPI, and Alembic drift checks: PASS
- Development database migrated additively from `0003_create_order_models` to
  `0004_create_payment_model` without changing its OID: PASS
- All 20 seed UUIDs, business values, `created_at`, `updated_at`, unrelated-data
  digest, and menu counts 5/15 remained unchanged: PASS
- RestaurantTable, Order, OrderItem, OrderStatusHistory, and Payment development
  tables remain empty: PASS
- Payment constraints, unique constraints, partial pending/succeeded indexes,
  and deterministic history index in development: PASS
- Read-only development smoke for health, menu 5/15, availability 14, approved
  quote 53700, docs, and OpenAPI Checkout route: PASS
- No webhook route, no real Stripe request, no seed, and no demonstration Order
  or Payment: PASS
- Isolated test database removal, named-volume preservation, local PostgreSQL 18
  preservation, and port cleanup: PASS

Stage 8 verified on 2026-08-07:

- Independent model, migration, transaction, access, locking, rate-limit, and
  public-contract audit: PASS
- PostgreSQL 17 health and host-to-container mapping `5433:5432`: PASS
- `0003_create_order_models` upgrade/downgrade/second-upgrade lifecycle on the
  isolated test database: PASS
- Status/cancellation 8, creation schemas 61, access security 7, rate limiter
  14, order models 81, migration 3, status API 14, creation API 26, and
  concurrency 4 tests passed
- Public Menu 33, Order Quote 45, Seed 25, and Menu Models 66 regression tests
  passed
- Full pytest suite: 469 passed with one accepted Starlette warning
- Ruff, Black, isort, FastAPI import, router prefix, and metadata: PASS
- Alembic check reported no new upgrade operations: PASS
- Development database migrated additively from `0002_create_menu_models` to
  `0003_create_order_models` without changing its OID: PASS
- All 20 seed UUIDs, business values, `created_at`, `updated_at`, unrelated-data
  digest, and menu counts 5/15 remained unchanged: PASS
- Read-only development smoke for health, menu 5/15, availability 14, approved
  quote 53700, docs, and OpenAPI: PASS
- RestaurantTable, Order, OrderItem, and OrderStatusHistory development tables
  exist and remain empty: PASS
- Isolated test database removal, named-volume preservation, and local
  PostgreSQL 18 preservation: PASS

Stage 7 verified on 2026-08-06:

- Docker CLI 29.6.2, Docker Compose 5.3.1, and Docker Engine 29.6.2: PASS
- PostgreSQL 17 health and host-to-container mapping `5433:5432`: PASS
- Selective strict request validation and strict response schemas: 32 tests
  passed
- Order quote PostgreSQL integration suite: 45 tests passed
- One SELECT, zero DML, request-order preservation, and no partial quote: PASS
- Active item, active category, availability, missing, mixed-currency, and
  error-precedence contracts: PASS
- Server-authoritative names and prices, integer totals, price snapshot A/B,
  availability change, and non-seed item support: PASS
- HTTP 200, 404, both 409 variants, 422, 405, OpenAPI, and `/docs`: PASS
- Full pytest suite: 251 passed with one accepted Starlette warning
- Ruff, Black, and isort: PASS
- Alembic check reported no new upgrade operations: PASS
- FastAPI application, quote router, and seed imports: PASS
- Read-only development smoke: health, approved quote, unavailable, missing,
  validation, method rejection, docs, and OpenAPI: PASS
- Development counts, all seed UUIDs, business fields, `created_at`,
  `updated_at`, revision, and unrelated-data digest remained unchanged: PASS
- Isolated test database removal and development database preservation: PASS

Stage 6 verified on 2026-08-06:

- Docker CLI 29.6.2, Docker Compose 5.3.1, and Docker Engine 29.6.2: PASS
- PostgreSQL 17 health and host-to-container mapping `5433:5432`: PASS
- Five strict public schemas and internal-field protection: 26 tests passed
- Public menu integration suite: 31 tests passed
- Visibility, `available_only`, empty results, UUID tie-breaking, and query
  count contracts 2/1/1: PASS
- List, item detail, exact 404, UUID and boolean 422, and method 405 contracts:
  PASS
- OpenAPI, `/docs`, application import, router prefix, and seed import: PASS
- Full pytest suite: 172 passed with one accepted Starlette warning
- Ruff, Black, and isort: PASS
- Alembic check reported no new upgrade operations: PASS
- Read-only development smoke: health, menu 5/15, availability filter 14,
  unavailable item detail, 404, docs, and OpenAPI: PASS
- Development counts, all seed UUIDs, business fields, `created_at`,
  `updated_at`, and unrelated-data digest remained unchanged: PASS
- Isolated test database removal and development database preservation: PASS

Stage 5 verified on 2026-08-06:

- Development database migrated additively from `0001_database_baseline` to
  `0002_create_menu_models` without changing its OID: PASS
- Exact local Psycopg driver, host, port 5433, database, and credential
  allowlist: PASS
- Empty menu tables before the first explicit seed: PASS
- Immutable dataset with 5 categories, 15 menu items, and 20 fixed UUIDs: PASS
- Local-only CLI help before Settings, Engine, connection, or runner work: PASS
- First explicit development seed: 5 categories and 15 menu items processed
- Second explicit development seed: 5 categories and 15 menu items processed
- Stable UUIDs, canonical values, `created_at`, and no-op `updated_at`: PASS
- Unrelated-record counts and deterministic digest remained unchanged: PASS
- One transaction for preflight and upsert, normalized conflict rollback,
  canonical restore, and recreation tests: PASS
- Import, FastAPI startup, health, Alembic, and Compose automatic-seed guards:
  PASS
- Full pytest suite: 115 passed with one accepted Starlette warning
- Ruff, Black, and isort: PASS
- Alembic check reported no new upgrade operations: PASS
- Seed module and FastAPI imports: PASS
- Controlled `GET /health`: HTTP 200 with exactly `{"status":"ok"}`
- Isolated test database removal and development seed preservation: PASS
- Compose shutdown without `-v`, named volume preservation, and host port 5433
  release: PASS
- Local PostgreSQL 18 listener on host port 5432 remained unchanged: PASS

Stage 4 verified on 2026-08-05:

- Docker CLI 29.6.2, Docker Compose 5.3.1, and Docker Engine 29.6.2: PASS
- Docker context `desktop-linux`, Linux engine, and Compose configuration: PASS
- PostgreSQL 17 container health, `pg_isready`, and `5433:5432` mapping: PASS
- Exact-name, local-host, Psycopg, and port guards for the test database: PASS
- Empty isolated test database creation without resetting development data: PASS
- First upgrade to `0002_create_menu_models`: PASS
- Downgrade to `0001_database_baseline` and removal of Stage 4 tables: PASS
- Second upgrade to `0002_create_menu_models`: PASS
- Exact public tables, constraints, foreign key, defaults, and four indexes: PASS
- Functional `lower(btrim(name))` and partial `is_active IS TRUE` indexes: PASS
- Alembic check reported no new upgrade operations: PASS
- Menu model integration suite: 43 passed
- MutableList append/remove persistence and `ON DELETE RESTRICT`: PASS
- Positive, negative, boundary, and normalized-uniqueness tests: PASS
- The then-current full-suite result is superseded by the Stage 5 regression
  result recorded above.
- Ruff, Black, and isort: PASS
- Model registry and FastAPI imports: PASS
- Controlled `GET /health`: HTTP 200 with exactly `{"status":"ok"}`
- Uvicorn shutdown: PASS
- Isolated test database removal and development database preservation: PASS
- Compose shutdown without `-v`, named volume preservation, and port 5433
  release: PASS
- Local PostgreSQL 18 listener on host port 5432 remained unchanged: PASS

Stage 3 foundation verification on 2026-08-05:

- Docker CLI 29.6.2, Docker Compose 5.3.1, and Docker Engine 29.6.2: PASS
- Docker context `desktop-linux` and Linux engine: PASS
- Compose configuration with the ignored local `.env`: PASS
- `postgres:17-alpine` image pull and PostgreSQL 17.10 startup: PASS
- Container health check and `pg_isready`: PASS
- Host-to-container port mapping `5433:5432`: PASS
- SQLAlchemy 2.0.51, Alembic 1.19.0, and Psycopg 3.3.4: PASS
- Real SQLAlchemy `SELECT 1` integration test: PASS
- Baseline upgrade, current, downgrade to base, and second upgrade: PASS
- Final Alembic revision `0001_database_baseline`: PASS
- Only the Alembic version table was created; no business tables: PASS
- Full pytest suite: 2 passed with one accepted Starlette warning
- Ruff checks: PASS
- Black formatting check: PASS
- isort import order check: PASS
- FastAPI application import: PASS
- Controlled Uvicorn startup and shutdown: PASS
- `GET /health` returned HTTP 200 and exactly `{"status":"ok"}`: PASS
- Compose shutdown removed the project container and network: PASS
- Named PostgreSQL volume preserved after shutdown: PASS
- Host port 5433 released after shutdown: PASS
- Existing local PostgreSQL listener on host port 5432 remained unchanged: PASS
- `git diff --check` and untracked-file whitespace checks: PASS
- Secret scan excluding the ignored local `.env`: PASS
- Canonical repository language scan: PASS
- `.env` and `backend/.venv` ignore rules: PASS
- Approved Stage 3 file scope and absence of Stage 4 files: PASS
- Git index empty, HEAD unchanged, and no remote configured: PASS
