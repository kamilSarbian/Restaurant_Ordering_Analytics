# Nordic Hearth — Restaurant Ordering & Analytics System

## Current status

### Public baseline and presentation follow-up (2026-11-19)

The existing administrator demo completed Stage 22-D public acceptance in
report `stage22d-public-20261110t002125z`: all 14 checks passed and the report
SHA-256 is
`5c02f7d5806cc39f9f85cb3e49d011dc86b3efb66473dbf0bf409f4975e79214`.
That evidence covers the public administrator journey, keyboard/focus checks,
console and request checks, desktop and mobile-width views, and logout. Its
reflow check used a 640 CSS-pixel viewport rather than literal 200% browser
zoom. The public application is available at
<https://nordic.kamilsarbian.dev>, and the published case study is
<https://www.kamilsarbian.dev/projects/nordic-hearth>. The existing persistent
growth boundary caps the shared demo at 100 `portfolio_runtime` Orders and
three demo Payments per Order; the separately guarded operator action can reset
only validated `portfolio_runtime` aggregates while preserving canonical seed
and live data.

Stage 22 remains **in progress**. The separate customer-demo foundation is
committed at
`5842268a4bdb991c3289e85565403c89d203db9e`. It adds a reserved shared
`customer` session (never `admin` or `super_admin`), owned `portfolio_runtime`
Account history, capability-only demo Checkout, independent default-false
backend and frontend customer-demo flags, guarded operator
provision/deactivate actions, and persisted historical sample-period metadata.
The reserved customer account has not been provisioned, both customer-demo
flags remain `false`, and public customer-demo acceptance has not run. Its
isolated evidence remains separate from the accepted public administrator
demo: 308 PostgreSQL integration tests passed without filter or retry, followed
by one canonical browser invocation covering 32/32 normal-runtime checks, 1/1
administrator-demo check, 2/2 customer-disabled/anonymous-guest checks, and 1/1
enabled customer-demo lifecycle, with one worker, zero retries, and passing
database and secret-safe log audits.

The presentation baseline was committed at
`852163b77d7e5caca8cc7053d5369c1a20d23973`, and the follow-up is committed at
`9be447fc1612d65e5b69f763403c6dee32257382`. It uses six
responsive carousel scenes with five-second automatic
progression and clickable dot controls with keyboard, touch, and active-state
semantics. Selecting a scene starts a fresh five-second interval once its image
is displayed; background tabs and off-viewport carousels remain paused. Reduced
motion keeps manual dot selection while disabling automatic progression and
animation, and the current version has no Pause/Resume control. Each requested
image loads and decodes above the current image before an approximately 300 ms
crossfade; failed or superseded requests leave the last displayed image intact.
The administrator menu
sandbox adds memory-only sample dishes within their selected categories and
optional bounded JPEG/PNG/WebP previews as browser-memory `data:` URLs; it still
calls only the public menu GET and never sends a menu mutation. Portfolio
Analytics and Exports default to `NOK` while keeping an explicit
`All currencies` option. A separate approximate calculator can load dated ECB
EUR reference rates for NOK-to-EUR/PLN display; it cannot change filters,
persisted amounts, reports, CSV files, Orders, or Payments. Public portfolio-demo
payments remain simulated, while normal `stripe_test` is a separate provider
path. Normal runtime keeps its existing currency controls. An earlier
independent review of the pre-refinement candidate found P2 findings in carousel
pause behavior and concurrent ECB outage handling, together with P3
feed-structure and status-wording findings. The corrected candidate passed
renewed independent review without P0-P3 findings. One earlier no-retry
canonical Browser E2E invocation
stopped in its normal-runtime phase after 9 passes when a stale first-slide alt
selector failed; 22 tests did not run, and the later demo phases and final
database/log audits were not reached. That result remains the historical record
of the earlier invocation.
After the selector and follow-up diagnostics were corrected, canonical run
`f3aea9fbe12e6ac3` completed on the pre-documentation-correction candidate
manifest SHA-256
`36a20c57321451fdc8c1c762ea6bc08e386ce7b23804b58a892c1686c1726d07`
with native exit code 0, one worker, zero retries, and 38/38 tests passed: 34/34
in normal runtime, 3/3 across administrator demo plus customer-disabled and
anonymous-guest flows, and 1/1 in the isolated customer-enabled flow.
`setup-portfolio`, the final database audit, and every phase-specific
secret-safe log audit passed. That result remains evidence for those earlier
tested bytes. After the carousel and ECB corrections, canonical run
`6f1719445d8d58e8` validated the later worktree manifest SHA-256
`c9a3ccc2ff9f83380f9ba8c5ad50912ff1031c7714128c1b6f635a4186539a76`
with native exit code 0, one worker, zero retries, and 38/38 tests passed: 34/34
in normal runtime, 3/3 across administrator demo plus customer-disabled and
anonymous-guest flows, and 1/1 in the isolated customer-enabled flow.
`setup-portfolio`, the final database audit, and every phase-specific
secret-safe log audit passed. The candidate was committed at
`08c817e588dc471b30f46b9324abbce11da1c799`. GitHub Actions run `44089230455`
then exposed the sandbox preview's CSP-incompatible `blob:` URL; the bounded
`data:` preview fix was committed at
`b9e3fb4eca1290a369097f8cb2b1459e31b18636`, and push run `44113190217`
completed `Backend`, `Migrations`, `Frontend`, and `Browser E2E` successfully.
The carousel refinement was committed at
`9be447fc1612d65e5b69f763403c6dee32257382`; GitHub Actions
[run `44132315284`, attempt 1](https://github.com/kamilSarbian/Restaurant_Ordering_Analytics/actions/runs/44132315284)
completed `Backend` with 3,302 passed and 9 skipped, `Migrations` successfully,
`Frontend` with 1,311 passed across 46 files, and `Browser E2E` with 39 passed:
35 normal-runtime, 3 administrator-demo/customer-disabled/anonymous-guest, and
1 isolated customer-enabled check. Database and secret-safe log audits passed,
as did the delayed-image scenario that retains the current scene until the next
image decodes. Separately, the operator confirmed both Render services Live on
short SHA `9be447f` and manually verified the deployed application on a laptop
and phone. The Render observation does not independently establish the full
deployed SHA. This is operator-observed public acceptance, not an automated
public Browser E2E run or a WCAG 2.2.2 conformance claim. The reserved customer
remains unprovisioned, both customer-demo flags remain `false`, and public
customer-demo activation and acceptance remain open.

Stage 23 is **in progress**: the public case study exists, while final
screenshots, architecture-presentation material, and any remaining CV-facing
closeout still require their own review.

Stages 1 through 16G are complete, verified, and committed. Stage 16 provides
one integrated React application for guests, registered customers,
administrators, and super-administrators. Its public landing, menu, cart,
unified login and registration, mixed-auth ordering, personal account,
operational administrator, analytics, CSV export, and super-administrator
User-governance screens are implemented. The developer/user completed the
required Stage 16F local-browser responsive and keyboard QA after its final
fixes. Stage 16G canonical-auth cleanup, integrated acceptance, independent
review, final commit, and post-commit security sign-off are complete. The
runtime has one canonical User authentication contract, one `user_access`
token family, and one OpenAPI bearer scheme, `UserBearer`; the legacy backend
administrator-auth routes and runtime compatibility are removed.

Stage 17-1 through Stage 17-5 are complete, verified, and committed. The
backend image, static frontend image, four-service Compose topology,
readiness/startup gating, and isolated Docker acceptance all passed. Stage 18,
including Playwright tooling, isolated authentication/account and
guest/payment/administrator E2E, responsive/accessibility/runtime coverage,
final acceptance, independent review, and final commit, is complete and
committed at `a1999f9ce22d92876c38a71e24ad9ff8c43075d2`.

Stage 19 is complete, verified, and committed at
`ad637053e2fb4979cf1bf5f5cc8c3a7f95317079`, the repository baseline immediately
before Stage 20. Its deterministic GitHub Actions
pipeline, independent backend, migration, and frontend gates, dependent
isolated Browser E2E gate, GREEN -> RED -> GREEN acceptance, and protected
`main` branch checks are the committed CI baseline.

Stage 20 — Production Deployment Readiness is complete in the repository. Its
original Render/GHCR private-service, managed-PostgreSQL, and cron/migrator
target is preserved as historical readiness work, but superseded for the
zero-base-cost portfolio demo by the Stage 22 free-tier contract. Stage 20
itself did not create a public deployment or URL; the later Stage 22 provider
state is recorded below.

Stage 21 — UI/UX Redesign & Product Polish is complete under the official
Nordic Hearth identity. Customer, account, and administrator experiences,
shared primitives, responsive images, accessibility, motion and feedback, and
route-level code splitting passed final visual and pre-deployment acceptance.
The accepted frontend baseline is 1,073/1,073 tests and 23/23 synthetic
production-preview Chromium scenarios; no JavaScript chunk exceeds 500 kB.

Stage 22 — Production Deployment & Public Acceptance is **in progress**.
AF1+B1-1 through AF1+B1-4, B2-1 through B2-3, B3-1, B3-2A, and B3-2B are
complete and committed. The bounded B3-2B demo Checkout implementation is
committed at `b7fcd9faa2fade1b042e7f004d60c43afea5a547`; the final dependency
remediation and retained Exports E2E diagnostics are committed at
`97fc166cc6d79c4ee455ad91834eae266f72d757`. GitHub Actions run `36629606589`,
attempt 1, passed `Backend`, `Migrations`, `Frontend`, and `Browser E2E` for
that final SHA. That historical closeout did not establish any Render or Neon
resource, production migration or seed, public demo-administrator provisioning,
public demo-session issuance, online release, or public acceptance. The current
provider and database state must be independently reverified before any further
cloud write. The later Stage 22-D acceptance and public URL are recorded in the
current reconciliation above.
The bounded B4-3B5 customer-order isolation change was committed and pushed on
`main` at `dcbbe0c3b8b69ac0759c56ed9b48340c55993e0b`. Automatic GitHub Actions
push run `39032664802`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
and `Browser E2E` with `success` for that exact SHA. An earlier six-file isolated
PostgreSQL run completed with `256 passed` in 24.11 seconds on bytes that
predated the latest SQL assertions. One later repeat of the same six complete
files on the current bytes completed with `256 passed`, 0 failed, 0 skipped, 0
deselected, native exit code 0, in 25.31 seconds, without filters, xdist, or
retry. Current-byte isolated PostgreSQL acceptance and independent
post-database review are complete. One later full local canonical Browser E2E
ran exactly once in `false + stripe_test` with native exit code 0, 32 passed, 0
failed, 0 did not run, a 7.1-minute Playwright duration, one worker, zero
retries, and the `list` reporter. This normal-runtime regression evidence is
separate from the PostgreSQL demo capability-only evidence and from the
automatic GitHub Actions run; it is not CI. Final independent review is
complete, closing only B4-3B5. At that closeout, the B4-2 CLI-on-DB, final Menu
UX, public demo-administrator provisioning, public activation of demo-session
issuance, remaining B4, B5/B6, Render/Neon, production seed, deployment, and
public acceptance remained open.
The backend-only B4 demo-session boundary is committed and pushed on `main` at
`aeea2ae39eec17c17eb4a5b59ce6537e4fa1b071`. Automatic GitHub Actions push
run `41894173298`, attempt 1, completed `Backend`, `Migrations`, `Frontend`,
and `Browser E2E` with `success` for that exact SHA. Bodyless
`POST /api/v1/auth/demo-session` is registered in the API and appears in
generated OpenAPI wherever OpenAPI is enabled, but it can issue a token only in
exact `PORTFOLIO_DEMO_MODE=true + PAYMENT_PROVIDER=demo`.
Only production with Render's exact built-ins `RENDER=true` and
`RENDER_SERVICE_TYPE=web`, its matching `*.onrender.com` hostname/origin, and
the portfolio demo runtime uses one validated IPv4 or IPv6 from Render's
overwritten `CF-Connecting-IP` header for its dedicated five-per-minute
process-local limiter. Missing, repeated, or invalid edge identity fails with
the same secret-free 503 before database or JWT access, without falling back
to the shared proxy peer. Local and test runtimes retain the direct connection
peer; `X-Forwarded-For` remains untrusted everywhere and global proxy-header
trust remains disabled. The route verifies the exact active
reserved `admin` without provisioning or DML and issues the existing
short-lived canonical `user_access` JWT. Other runtime pairs return a constant
404 before limiter, database, or token work. The successful CI `Browser E2E`
job is the general regression suite, not a dedicated browser scenario that
starts this demo-session flow. The frontend now separates its exact
`VITE_PORTFOLIO_MODE=true` presentation boundary from the exact
`VITE_ENABLE_DEMO_SESSION=true` demo-entry flag. Normal non-portfolio builds
preserve password login and customer registration. The portfolio build hides
those public links and replaces direct `/login` and `/register` forms with a
short explanation plus a Menu return. When the independent demo-entry flag is
explicitly enabled, portfolio `/login` exposes only `Try admin demo`, without a
password form. Both flags control presentation only: the backend remains the
authority, and the client waits for canonical `/api/v1/auth/me` validation
before navigating to the administrator area. A visible `Portfolio demo · shared synthetic data`
badge is backed by a presentation-only current-tab `sessionStorage` marker;
the marker grants no authorization. That portfolio-mode implementation was
later committed at `90a6c937604fe109fb49b0f451a5e3125410221b`; its local
candidate passed 253 targeted frontend tests, one full frontend run with 1237
tests, typecheck, ESLint with zero errors, Prettier, production build, and 104
Free Tier contract tests. Earlier visible-UX local evidence comprises 143
passing targeted tests across the final three targeted files and one full run
with 1202 passing tests. The earlier combined targeted result of 215 passing
tests predates two later tests and remains separate; the final targeted
current-byte check passed 1 of 1. Backend harness evidence is 71 passing tests
with its quality checks passing.

The dedicated isolated real-backend Browser E2E is now complete. A first full
harness run on prior bytes completed the normal phase with 31 passed and 1
failed at the focus contract changed by the new demo button; its demo phase did
not run. Cleanup safely left zero project containers and zero project networks.
After the test-contract correction, a fresh full harness on the current bytes
completed the normal phase with 32 of 32 passing in 5.1 minutes and the
dedicated real-backend demo-session phase with 1 of 1 passing in 2.4 seconds.
Both phases used one worker and zero retries; database and log audits passed,
and cleanup again left zero project containers and zero project networks. The
protected development volume retained the same identity, metadata, and mounts;
its contents were not compared bitwise. The final independent review is
complete. The implementation was committed and pushed at
`d3521d710b3818d41ff9c3e241a169d53adc2642` as
`feat: add flag-gated admin demo flow`. Automatic push run `41932477563`,
attempt 1, passed `Backend`, `Migrations`, and `Frontend`, while `Browser E2E`
failed on public-navigation overflow at `/` in the 320-pixel viewport. The
focused wrapping correction was committed and pushed at
`91c276449b116240e9799328ac207801f6953e36` as
`fix: allow public navigation to wrap`; automatic push run `41934933203`,
attempt 1, completed all four required jobs with `success` for that exact SHA.
The documentation closeout is committed at
`b6224845d4007111d63a6485bd786265907f7151`; automatic push run
`41936981074`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
`Browser E2E` with `success` for that exact SHA. The later backend canary source
commit is `0cb135d9157d3d6fdccbff3e11b605f6bb452933`; automatic push run
`42376544571`, attempt 1, completed all four required jobs with `success` for
that exact SHA. The bounded public API canary reached `CANARY_PASS`: one JWT was
issued, and canonical `/api/v1/auth/me` confirmed the exact active reserved
ordinary `admin`, never `super_admin`. This HTTP canary was not a public Browser
E2E of the complete visible flow and did not establish Order or Payment
behavior.

The rollback source commit is
`dadc63198295cf3a1f89c44b8a161e8330306bb9`; automatic push run
`42494896475`, attempt 1, completed all four required jobs with `success` for
that exact SHA. The operator confirmed manual deployment of that commit. The
first disabled-state observation was `ROLLBACK_FAIL`; its cause was not
established. A later `ROLLBACK_PASS` restored the exact demo-session 404. After
the manual deployment, a Blueprint Manual Sync displayed
`Resources already up to date`; that observation does not independently prove
which exact SHA the sync evaluated. A fresh public check on 2026-11-08 confirmed
HTTP 200 for health and readiness and exact 404, without a token or cookie, for
the bodyless demo-session POST.

That false/false state was the historical post-canary rollback boundary. The
later administrator-demo activation was publicly accepted by the 14/14 Stage
22-D run recorded at the top of this section. The Blueprint identifies the
frontend as portfolio presentation with `VITE_PORTFOLIO_MODE=true`; backend
authorization, rather than the visible entry flag, remains authoritative. The
separate customer-demo flags introduced by the committed customer-demo
foundation remain default-false and are not part of the deployed administrator
demo.
The earlier 37-test no-database and 62-test isolated PostgreSQL results predate
the proxy-bucket remediation; fresh current-byte evidence is recorded in the
implementation status. Two initial broader non-integration attempts each
reached 1757 passed before one unrelated temporary-directory setup error; one
later run with an accessible explicit basetemp completed with 1758 passed and
native exit 0.
The separate operator-gated deployment demo dataset command is committed at
`70df05f36bf4075bdb6ad212306bb0bdcb113dc4`. Its repository acceptance was
performed against the isolated local integration database. Repository history
alone does not prove the current Neon target, runtime-role grants, migration,
reference end, or whether an exact live seed invocation occurred; those facts
must be independently reverified before another write.

The committed staged-activation boundary adds a second backend gate,
`DEMO_SESSION_ISSUANCE_ENABLED`, parsed as an exact boolean and defaulting to
`false`. The Blueprint pins both that backend gate and the frontend
`VITE_ENABLE_DEMO_SESSION` build flag to `false`, while independently pinning
`VITE_PORTFOLIO_MODE=true`; an initial release therefore cannot publish either
issuance or its visible entry point implicitly. A separate
hidden-input operator command verifies the exact release, pooled `roa_runtime`
target, database and role contract, schema 0010, canonical portfolio plan, and
reserved account before provisioning. Its `verify-state` action is read-only;
an exact provision rerun is a no-op, and plan, dataset, or identity drift is a
hard stop for provisioning. Separately confirmed deactivation is the
account-specific rollback for already-issued demo tokens after exact target,
release, role, schema, and reserved-identity checks. The operator-confirmed
rollback deployment uses this boundary with both flags false; the later Manual
Sync message does not independently prove the exact SHA it evaluated, and
source text alone does not prove any later provider state.
The role contract permits the exact Neon-managed `cloud_admin` effective
`SET ROLE roa_owner` capability alongside `roa_migrator`, while direct owner
membership with `SET OPTION` remains exclusive to `roa_migrator`; any
additional application role with that capability is a hard stop, and
`roa_runtime` must not have it.
Stage 23 — Portfolio Documentation & Case Study is **in progress**; the case
study is published, while the remaining presentation and CV-facing closeout is
open.

The FastAPI backend provides public menu and quote APIs, runtime-scoped
anonymous or owned Order creation, policy-scoped status and provider-selected
idempotent Checkout, signature-verified Stripe webhook processing, unified
registered identities,
database-authoritative role checks, read-only personal Order history, and
administrator operations. Historical acceptance counts remain documented in
their stage-specific sections below.

Local development uses PostgreSQL 17, synchronous SQLAlchemy 2, Psycopg 3,
Alembic, and explicit demonstration menu and portfolio seed commands. The
repository's single Alembic head is
`0010_create_close_outbox_events`. The most recent
historical development-database evidence recorded revision 0008; B2-3 neither
connected to that database nor reverified its current revision. A local
credential-hygiene issue was remediated by rotation without documenting or
tracking any credential value. Stage 17 provides repeatable local full-system
containers, Stage 18 provides isolated browser E2E, Stage 19 provides the
committed deterministic CI baseline, and Stages 20 and 21 add the readiness and
product-polish work described above. The presentation follow-up is committed at
`9be447fc1612d65e5b69f763403c6dee32257382`; operator evidence shows the accepted
administrator baseline and presentation follow-up public on short SHA
`9be447f`. The customer-demo code present in that release remains disabled; its
reserved account is unprovisioned and its public activation and acceptance
remain open.

## Unified identity, Order ownership, and account backend

Stage 16D implements one `User` backend for all registered identities with the
mutually exclusive roles `customer`, `admin`, and `super_admin`. An anonymous
`guest` remains outside the User model and role enum and can still browse,
order, pay, and check one order without an account. Public registration always
creates `customer` and rejects role, activation, and unknown privilege fields.
An `admin` retains operational restaurant permissions, while a securely
bootstrapped `super_admin` can promote `customer` to `admin` or demote `admin`
to `customer`. The ordinary role API cannot create or modify a `super_admin`.

The implemented canonical backend routes are:

- `POST /api/v1/auth/register`;
- `POST /api/v1/auth/login`;
- `GET /api/v1/auth/me`;
- `GET /api/v1/admin/users` for `super_admin` only;
- `PATCH /api/v1/admin/users/{user_id}/role` for `super_admin` only.

Canonical tokens use the strict `user_access` type and user audience through
the sole OpenAPI bearer scheme, `UserBearer`. They do not contain a role
authority claim: every protected request reloads the current User role and
`is_active` from PostgreSQL. The frontend uses the canonical
`/api/v1/auth/login` and `/api/v1/auth/me` contracts for every role. The retired
backend `/api/v1/admin/auth/login` and `/api/v1/admin/auth/me` routes are
intentionally absent and return 404. Operational administrator routes allow a
current `admin` or `super_admin`; a customer receives 403.

Stage 16E extends this identity backend with nullable Order ownership while
preserving the anonymous capability flow. `Order.customer_user_id` is a
nullable UUID foreign key to `users.id`, uses `ON DELETE SET NULL`, and has no
Python or server default. Migration `0008_add_order_ownership`, whose parent is
`0007_unify_user_auth_roles`, adds the column and the non-unique
`ix_orders_customer_user_created_at_id` index on
`(customer_user_id, created_at, id)`. Historical Orders remain unowned; there
is no fake guest User, guest role, ownership backfill, or retroactive claim.

The implemented account routes are read-only and accept strict canonical
`user_access` only:

- `GET /api/v1/account/orders`;
- `GET /api/v1/account/orders/{public_order_number}`.

In exact `false + stripe_test`, every active non-reserved role uses personal
scope only. In exact `true + demo`, the reserved demo administrator receives a
fixed 403 before Order-domain SQL. The normal-runtime list filters its page and
total by owner in SQL, defaults to `limit=50` and `offset=0`, accepts limits
from 1 through 100, and orders by `created_at DESC, id DESC`. Its exact item fields are
`public_order_number`, `status`, `order_type`, `total_amount`, `currency`,
`created_at`, and `updated_at`. Detail also applies the owner predicate in SQL
and returns the existing safe `OrderStatusResponse`. Another User's Order, an
unowned Order, and an unknown number all return the same 404. A guest capability
cannot bypass account ownership, administrator roles receive no global account
bypass, and account responses expose no ownership identity, PII, Payment, or
Stripe data. No account mutation endpoint exists.

The implemented browser routes are:

- `/` for the restaurant landing page;
- `/menu` for the public menu used by guests and registered users;
- `/cart` for the existing cart and order flow;
- `/login` and `/register` for unified authentication;
- `/account` and `/account/orders/:publicOrderNumber` for the authenticated
  personal Order list and detail;
- `/orders/:publicOrderNumber/checkout`, `payment-return`,
  `checkout-cancelled`, and `status` for the customer Order flow;
- `/admin`, `/admin/orders`, `/admin/orders/:publicOrderNumber`, `/admin/menu`,
  `/admin/analytics`, and `/admin/exports` for operational administration;
- `/admin/users` for super-administrator User governance;
- `/admin/login` as a compatibility redirect to unified `/login` with a safe
  administrator continuation.

Every Order already keeps an independent guest capability, including an Order
linked to a registered User. Registration is not required for guest ordering.

## Business problem

A small restaurant needs one coherent system for digital menu presentation,
guest ordering, payment processing, order fulfilment, and basic sales analysis.
The planned application will keep operational and analytical data consistent
without introducing infrastructure that is unnecessary for a single venue.

## Implemented foundation

- FastAPI application factory configured through `pydantic-settings`.
- `GET /health` process health endpoint with a stable JSON contract.
- Automated endpoint test using `pytest` and `TestClient`.
- Minimal Docker Compose service using PostgreSQL 17.
- Synchronous SQLAlchemy engine and session factories using Psycopg 3.
- Alembic environment with a non-destructive baseline migration.
- Live local PostgreSQL connection test using `SELECT 1`.
- Category and MenuItem models with a reversible menu schema migration.
- Explicit local-only demonstration seed with fixed UUIDs and idempotent
  PostgreSQL upserts.
- Versioned, read-only public menu list, availability filter, and item detail
  endpoints with explicit response schemas.
- Public order quote endpoint with strict quantities, server-owned menu data,
  integer minor-unit totals, availability revalidation, and zero persistence.
- Persistent RestaurantTable, Order, OrderItem, and OrderStatusHistory models
  with migration `0003_create_order_models`.
- Transactional `POST /api/v1/orders` creation with durable snapshots,
  server-authoritative menu revalidation, shared row locks, and rollback.
- Nullable registered-User Order ownership through migration 0008, with
  anonymous guest Orders preserved and deterministic personal-history queries.
- Owner-or-capability public Order status and Checkout access without exposing
  ownership, internal IDs, or token hashes.
- Strict canonical read-only personal Order list and detail endpoints with
  owner predicates enforced in SQL.
- Durable `Order 1:N Payment` attempts with database-enforced integrity,
  idempotent hosted Stripe-test Checkout, atomic deterministic demo Checkout,
  and provider-isolated tests.
- Durable StripeEvent receipts, raw-body signature verification, transactional
  webhook idempotency, and provider-authoritative Payment transitions.
- Unified User identities with constrained customer, admin, and super-admin
  roles; canonical registration/login/me; Argon2id password hashing; canonical
  JWT bearer authentication; database-authoritative authorization; explicit
  first-super-admin bootstrap; role management; and shared sign-in rate
  limiting.
- Authenticated administrator order list, detail, and transactional fulfilment
  status mutation endpoints with payment-aware acceptance and cancellation.
- Authenticated administrator category and menu-item list, create, and partial
  update endpoints with soft deactivation and serialized concurrent updates.
- Four protected administrator analytics routes covering the six MVP KPIs with
  UTC filtering, Europe/Oslo presentation, and historical sales snapshots.
- Three protected administrator CSV exports for orders, full product sales,
  and qualified succeeded payments with deterministic wire contracts.
- One React application with a landing page, unified authentication, guest and
  authenticated ordering, personal Order history, administrator operations,
  analytics and exports, and super-administrator User governance.
- A locked, multi-stage backend image and a static Nginx frontend image with no
  development server in either runtime.
- A four-service local Compose topology in which PostgreSQL health gates the
  one-shot migration, the backend waits for both healthy PostgreSQL and a
  successful migration and then exposes `/ready`, and the frontend waits for a
  healthy backend. It also provides same-origin API proxying, persistent
  PostgreSQL data, and hardened non-root application containers.
- Playwright Test browser E2E using Chromium, a per-run isolated Compose
  database and volume, and a test-only fake Checkout/webhook harness.
- GitHub Actions CI with independent backend, migration, and frontend gates and
  a dependent isolated Browser E2E gate.
- Fail-closed production configuration, portable container entry points,
  migration-only database execution, and a historical immutable GHCR/Render
  release architecture that was superseded for the portfolio demo without a
  public deployment.
- Provider-neutral Order and Payment persistence at migration 0009, with
  `Order.data_origin`, `Payment.provider`, provider-neutral Checkout fields,
  and authoritative `Payment.succeeded_at` for analytics and reports.
- A repository-ready and operator-confirmed free-tier target: Render
  Static Site Free, Render Docker Web Service Free, Neon PostgreSQL Free, and a
  manual direct-URL migration workflow. The administrator demo passed the
  recorded Stage 22-D public acceptance. The presentation follow-up is committed
  at `9be447fc1612d65e5b69f763403c6dee32257382`; separate operator evidence shows
  both Render services Live on short SHA `9be447f` and records laptop/phone
  acceptance. The deployed customer-demo code remains disabled and
  unprovisioned.
- A Nordic Hearth design system and polished customer, account, and
  administrator experiences with responsive WebP delivery, accessibility
  hardening, and route-level lazy loading.
- Isolated PostgreSQL integration tests for models, constraints, and migration
  upgrades, downgrades, seed idempotency, and data protection.
- Ruff, Black, and isort quality configuration.

## Technology status

- Implemented: Python 3.12, FastAPI, Pydantic 2, PostgreSQL 17, SQLAlchemy 2,
  Alembic, Psycopg 3, Stripe Python SDK, pwdlib with Argon2, PyJWT,
  email-validator, Docker Compose, pytest, Ruff, Black, isort, React 19,
  TypeScript 6, Vite 8, React Router 7, CSS Modules, native `fetch`,
  `sessionStorage`, Vitest, React Testing Library, multi-stage container builds,
  an unprivileged static Nginx runtime, Playwright Test 1.62.1, Chromium browser
  E2E, and GitHub Actions CI.
- Live and public: the Stage 22 free-tier Render Static Site, Render Docker Web
  Service, and Neon PostgreSQL target, with the accepted administrator demo at
  <https://nordic.kamilsarbian.dev>. The manual GitHub migration contract
  remains a separate operator boundary.
- Historical and superseded for the portfolio demo: the Stage 20 paid
  Render/GHCR private-service, cron/migrator, and managed-database target.
- In progress: Stage 22 Production Deployment & Public Acceptance for the
  disabled, unprovisioned customer-demo path and its future public acceptance.
  The presentation-polish follow-up is deployed. Stage 23 Portfolio
  Documentation & Case Study is also in progress; its public case study is
  published.

## Repository structure

```text
.
├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── reports/
│   │   ├── seed/
│   │   └── main.py
│   ├── tests/
│   ├── alembic.ini
│   └── pyproject.toml
├── docs/
├── frontend/      # Unified customer, account, and administrator React application
├── compose.yaml
├── AGENTS.md
└── README.md
```

## Local full-system Docker Compose

Stage 17 implements the accepted local runtime as four Compose services:
`postgres`, one-shot `migrate`, `backend`, and `frontend`. The request path and
container ports are:

```text
Browser -> frontend Nginx:8080 -> backend Uvicorn:8000 -> PostgreSQL:5432
```

The frontend is the sole application ingress and publishes
`127.0.0.1:5173 -> frontend:8080`. PostgreSQL publishes
`127.0.0.1:${POSTGRES_HOST_PORT:-5433} -> postgres:5432` for local developer
tools. `backend` and `migrate` publish no host ports. The frontend joins only
the `app` network, PostgreSQL and the migration job join only `data`, and the
backend bridges those two networks. Nginx serves the compiled SPA, applies the
deep-link fallback, and proxies `/api`, `/health`, and `/ready` to the private
backend. Browser API calls therefore remain same-origin, and FastAPI has no
wildcard CORS policy.

Startup is deliberately gated:

```text
postgres healthy
-> migrate completes `alembic upgrade head`
-> backend passes `alembic current --check-heads` and `/ready`
-> frontend starts and serves `/healthz`
```

`/health` remains process liveness and does not query PostgreSQL. `/ready`
performs `SELECT 1` and returns 503 when the database boundary is unavailable.
The backend runs one Uvicorn worker. The backend/migration runtime uses UID/GID
10001, and the frontend Nginx runtime uses UID/GID 101. The application
services use a read-only root filesystem, a bounded `/tmp` tmpfs, dropped Linux
capabilities, and `no-new-privileges`. The PostgreSQL named volume persists
across ordinary shutdowns. Startup never runs the menu seed, privileged-user
bootstrap, reset, downgrade, or destructive database operation.

After creating the ignored `.env` as described below, build and start the full
local stack from the repository root:

```powershell
docker compose --env-file .env up --build
```

Open <http://127.0.0.1:5173>, and use
<http://127.0.0.1:5173/healthz> for the frontend health endpoint. Stop the
stack without deleting PostgreSQL data:

```powershell
docker compose --env-file .env down
```

Do not add `-v` unless deletion of the local named volume and its data is
intentional. The current Compose contract remains loopback-only and uses the
local development database role. Stage 20 separately defines the production
host, secret, trusted-proxy, and migration-role boundaries in repository
configuration. Stage 22 must provision and validate those boundaries before
any public release.

### Stage 17 isolated acceptance evidence

Stage 17-5 built and exercised the current images under the unique isolated
Compose project `roa-stage17-accept-7975ee`, using a synthetic environment,
separate loopback ports, and a volume distinct from development. The real
`.env`, host PostgreSQL on port 5432, development container, development
database, and development volume were unchanged. Two explicit migration runs
and the migration used by managed startup all finished at
`0008_add_order_ownership`.

Programmatic HTTP smoke through the frontend-only ingress verified the SPA
shell and deep links, API JSON/non-SPA separation, canonical
register/login/me, legacy administrator-auth 404 responses, rate-limit
resistance to attacker-supplied `X-Forwarded-For`, and persistence after a
PostgreSQL/backend restart. Runtime hardening and sanitized secret, image, and
log audits passed, and the development database fingerprint remained
unchanged. Browser automation was unavailable, so this evidence is
programmatic SPA/API smoke, not browser E2E or a rendered-DOM claim.

Shutdown used `docker compose down` without `-v`; acceptance containers and
networks were removed. The isolated data volume is intentionally retained as
`roa-stage17-accept-7975ee-postgres-data` and requires separate explicit
approval before deletion.

## Stage 18 isolated browser E2E

Stage 18 uses Playwright Test 1.62.1 with real Chromium as the sole browser-E2E
framework. The suite runs serially with one worker and zero retries. Trace,
video, HAR, and `storageState` capture are disabled; screenshots are created
only on failure, and successful runs leave no Playwright runtime artifacts.
There is no Axe, Cypress, or second E2E framework. The required proof is the
Chromium Playwright run: the in-app browser was unavailable during final
acceptance and is not claimed as additional evidence.

Every browser run uses a unique Compose project with its own PostgreSQL
database and named volume. Configuration and credentials are synthetic and
run-scoped. The real `.env`, development database, development container and
volume, and the independent host PostgreSQL service are outside this disposable
boundary and remain untouched.

`backend/e2e_harness.py` is a test-only application factory mounted only by the
E2E Compose overlay; production startup does not import or register its routes.
Its fake Checkout provider keeps trusted payment-state and internal-identifier
facts in a process-local server registry. The normal Order capability remains
browser-held under the established authorization contract, but the fake
Checkout completion request accepts only a random opaque handle and neither
accepts nor uses that capability. The webhook secret is separate server
configuration and is never browser-supplied or exposed. Completion creates a
signed synthetic webhook and sends it through the real webhook endpoint, so
the production payment transition path is exercised without real Stripe
traffic. Synthetic credentials and secrets must not be logged or persisted,
and the harness creates no production E2E backdoor.

Stage 18-5 ran the complete eight-test suite twice on fresh isolated stacks;
both runs passed 8/8. Together they cover landing/menu navigation and deep
links, canonical authentication and logout, protected routes, personal account
ownership and cross-user privacy, guest ordering, fake Checkout, the signed
webhook and succeeded-payment gate, unpaid denial, the administrator lifecycle
through `completed`, `customer -> admin` User role promotion and super-admin
RBAC, responsive layouts, keyboard navigation, and visible focus. Both runs
reported zero unexpected console, page, or network failures.

The accompanying acceptance baseline is 1654/1654 backend tests and 890/890
frontend tests, both npm audits at zero vulnerabilities, one Alembic head at
`0008_add_order_ownership`, and 8/8 migration round-trip/no-drift tests. The
development database fingerprint, host and development Docker state, and real
`.env` remained unchanged, and successful browser runs left no artifacts.

Seven detached Stage 17/18 acceptance volumes are intentionally retained
because deleting them requires separate explicit approval. No acceptance
containers or networks remain running.

## Stage 19 GitHub Actions CI

The CI workflow runs on GitHub-hosted `ubuntu-24.04` for pull requests, pushes
to `main`, and manual `workflow_dispatch` runs. Workflow-scoped concurrency
cancels an older in-progress run for the same pull request or ref. It exposes
four stable job names: `Backend`, `Migrations`, `Frontend`, and `Browser E2E`.
The first three jobs are independent; `Browser E2E` has explicit `needs` on all
three and runs only after they succeed.

The workflow is least-privilege and deterministic. It declares only
`permissions: contents: read`, pins third-party actions to immutable full commit
SHAs, disables persisted checkout credentials, and installs hash-locked Python
dependencies. PostgreSQL credentials, authentication values, and the webhook
value are synthetic and CI-only. Current CI requires no GitHub Secrets, never
reads a real `.env`, and makes no real Stripe request. It does not use
`pull_request_target` or expose workflow secrets to fork pull requests.

Live GitHub acceptance completed the required GREEN -> RED -> GREEN sequence.
GREEN #1 passed all four jobs and Playwright 8/8. The controlled RED made
`Frontend` fail exactly as intended, kept `Backend` and `Migrations`
independent, and skipped `Browser E2E` through its dependency gate. GREEN #2
again passed all four jobs and Playwright 8/8. Count-only log and artifact
audits found no real secret or credentialed DSN exposure and no uploaded
artifact. The temporary pull request, branch, and worktree were cleaned without
merge while the `main` HEAD remained unchanged.

Hosted Chromium exposed two genuine responsive product defects. The `/menu` card
grid is now constrained in `MenuPage.module.css` with `minmax(0, 1fr)`, and the
mobile `/admin/users` definition value resets the user-agent margin with
`.cardDetails dd { margin: 0; }` in `AdminUsersPage.module.css`. The production
CSS was fixed; the Playwright horizontal-overflow assertion remains strict.

After acceptance, classic branch protection on `main` was configured to require
the exact `Backend`, `Migrations`, `Frontend`, and `Browser E2E` checks with
strict status checks enabled. Admin enforcement is intentionally disabled at
this stage, and force pushes and deletions are disabled. Stage 19 is complete
and committed at `ad637053e2fb4979cf1bf5f5cc8c3a7f95317079`, the repository
baseline immediately before Stage 20.

## Stage 20 production deployment readiness

Stage 20 added a fail-closed production configuration contract, portable
backend and Nginx runtimes, and explicit application-versus-migration database
boundaries. Its original isolated migrator required `MIGRATION_DATABASE_URL`
and separate login/owner roles. That paid Render/GHCR topology is historical,
not the current portfolio-demo deployment target.

The historical manual GHCR release workflow and paid Blueprint were removed
by AF1+B1-3; D-078 records the original decision. No public resource or URL
was created by Stage 20 or the subsequent repository adaptation. Provisioning
and the first controlled online release still require separate Stage 22
authorization.

## Stage 22 free-tier repository and portfolio demo contract

AF1+B1-1 through AF1+B1-4 are complete and committed. The current
repository target is a Render Static Site Free frontend calling a Render Docker
Web Service Free backend directly over HTTPS with exact-origin CORS. The
deployment contract preserves the native Render frontend origin and permits
one separately validated custom frontend origin; wildcard CORS remains
forbidden. Backend runtime uses a Neon PostgreSQL Free pooled URL. The manual
`migrate-neon.yml` workflow uses a separate direct Neon migration URL, exact
required CI checks, and a final current-`main` SHA recheck before running the
migrator. The named `production-neon` GitHub Environment and its migration
secret require current operator verification; a workflow reference does not
establish live protection rules or current provider state. Repository
documentation does not independently prove which Render/Neon resources,
migration, seed, or deployment actions may already have occurred. They must be
reverified against the exact provider target before any further write or public
claim.

Migration `0009_add_portfolio_demo_origin_and_payment_provider` adds
`Order.data_origin` (`live`, `portfolio_seed`, or `portfolio_runtime`),
`Payment.provider` (`stripe_test` or `demo`), provider-neutral
`provider_idempotency_key`, `provider_session_id`,
`provider_checkout_url`, and `provider_checkout_expires_at`, plus
`Payment.succeeded_at`. Existing payments are backfilled as `stripe_test`;
successful historical payments require authoritative Stripe transition
evidence. `Order.data_origin` is internal, server-owned provenance: the
public Order creation request does not accept it and rejects unknown fields.
Runtime assignment is fail-closed: `PORTFOLIO_DEMO_MODE=false` with
`PAYMENT_PROVIDER=stripe_test` creates `live` Orders, while
`PORTFOLIO_DEMO_MODE=true` with `PAYMENT_PROVIDER=demo` creates
`portfolio_runtime` Orders. Mismatched settings do not create an Order. B2's
explicit local seed alone assigns `portfolio_seed`, and those seed Orders
cannot enter interactive Checkout. The Stripe Checkout/webhook path remains
implemented for `live` Orders. B3-1 and B3-2A are committed at
`38639550b734112dfeb2782760231b3a8cb3f756` and
`4a150ef5ec5a7944e0f3cfaa17b9ff50167c829f`; together they establish
server-owned runtime provenance, Stripe isolation, and the shared terminal
Checkout response/UI contract. B3-2B adds synchronous deterministic demo
Checkout for `portfolio_runtime` Orders without Stripe traffic or
`StripeEvent` rows. Its functional implementation is committed at
`b7fcd9faa2fade1b042e7f004d60c43afea5a547`. The final closeout baseline is
`97fc166cc6d79c4ee455ad91834eae266f72d757`; that follow-up patches the
`undici` advisory and retains sanitized Exports E2E diagnostics. GitHub Actions
run `36629606589`, attempt 1, passed `Backend`, `Migrations`, `Frontend`, and
`Browser E2E` for the final SHA.

B2-1 and B2-2 implement a pure deterministic
500-Order/60-completed-day portfolio plan and its atomic, local-only, explicit
persistence path. B2-3 proves the persisted plan against all four analytics
services and all three CSV services in an isolated test database. B3-2B does
not modify that canonical B2 dataset. The later committed Stage 22 boundary
caps shared demo growth at 100 `portfolio_runtime` Orders globally and three demo
Payments per runtime Order. Order capacity is serialized by a PostgreSQL
transaction advisory lock around the count and insert; an existing Payment
idempotency key remains replayable after the per-Order limit. New Orders over
capacity receive a stable 503 and a fourth new Payment key receives a stable
409, without committed denial-path DML. The boundary does not apply to
`portfolio_seed`, `live`, or normal `false + stripe_test`. Its local tests,
static gates, isolated PostgreSQL acceptance, review, commit, and CI are
complete. One full nine-file database invocation passed 579 tests without
retry, while the
frontend passed 220 targeted tests and 1,211 tests in its full suite. Review,
CI, and deployment evidence remain separately recorded. The committed,
manual-only runtime reset uses the same capacity lock and exact deployment
target/seed checks; automatic reset and
prune behavior remain out of scope alongside later B4, B5, and B6 gates. Its
local gates include 38 operator tests, 17 focused reset integration tests, and
one 461-test isolated PostgreSQL regression across Orders, demo Checkout, Admin
Orders, the seed, Analytics, and CSV. Independent review and any production
authorization remain separate.

## Stage 21 Nordic Hearth UI/UX redesign and product polish

Stage 21 applies the Nordic Hearth design language across customer, account,
and administrator routes. Shared branding and UI primitives, responsive local
menu and brand images, mobile-through-desktop layouts, keyboard and focus
behavior, forced-colors and reduced-motion handling, truthful asynchronous
feedback, and accessible state presentation are accepted.

Seventeen non-landing feature page routes use route-level lazy loading without
changing route URLs, guards, or provider state. Final acceptance passed 1,073
frontend tests and
23/23 synthetic production-preview Chromium scenarios. The production bundle
has no JavaScript chunk above 500 kB. This is pre-deployment browser evidence,
not a claim that the application is publicly available.

## Local backend setup

Python 3.12 is required. From the repository root in PowerShell, create the
virtual environment and install the backend with development dependencies:

```powershell
$python312 = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
& $python312 -m venv backend\.venv
$venvPython = (Resolve-Path "backend\.venv\Scripts\python.exe").Path
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -e "backend[dev]"
```

The commands use the virtual environment interpreter directly and do not require
environment activation.

## Local PostgreSQL and migrations

Docker Desktop, or another Docker Engine compatible with Linux containers and
Docker Compose, is required. Local development uses the official
`postgres:17-alpine` image. PostgreSQL listens on port 5432 inside the
container and is published on Windows host port 5433. Host port 5433 was chosen
because a local PostgreSQL 18 installation already uses host port 5432.

From the repository root, copy the environment template:

```powershell
Copy-Item .env.example .env
```

Set a strong local `POSTGRES_PASSWORD` in `.env`, then set `DATABASE_URL` to a
matching Psycopg 3 URL. Keep the database name, user, password, and host port
consistent. The `.env` file is ignored by Git and must never be committed.

Start PostgreSQL and inspect its health status from the repository root:

```powershell
docker compose --env-file .env up -d postgres
docker compose --env-file .env ps postgres
```

After the service reports `healthy`, run the live connection test from the
`backend` directory:

```powershell
& .\.venv\Scripts\python.exe -m pytest `
    tests\integration\test_database_connection.py `
    -m integration
```

Run Alembic from the `backend` directory:

```powershell
& .\.venv\Scripts\python.exe -m alembic upgrade head
& .\.venv\Scripts\python.exe -m alembic current
```

Never run a downgrade against the development database. Migration lifecycle
tests create, downgrade, upgrade, and remove only the isolated test database.

Return to the repository root and stop the local database without removing its
named volume:

```powershell
docker compose --env-file .env down
```

Warning: `docker compose down -v` also deletes the named PostgreSQL volume and
its local data. Do not use `-v` unless data deletion is intentional.

Stage 4 adds migration `0002_create_menu_models`. Stage 8 adds the schema-only
`0003_create_order_models` migration for restaurant tables and persistent order
aggregates. Stage 9 adds the schema-only `0004_create_payment_model` migration
for durable payment attempts. Stage 10 adds the schema-only
`0005_create_stripe_event_model` migration for durable webhook receipts. Stage
11 adds schema-only migration `0006_create_admin_user_model`. Stage 16D adds
tested migration `0007_unify_user_auth_roles`, which renames `admin_users` to
`users`, adds the constrained non-null role without a server default, and
preserves zero or one historical administrator. One historical row becomes
`super_admin` while preserving its identity, email, password hash, active state,
and timestamps; more than one makes the migration fail atomically. Its
downgrade is guarded so registered customer rows cannot be deleted. None of these
migrations runs the seed or administrator bootstrap.

Stage 16E adds `0008_add_order_ownership`, a schema-only child of 0007. It adds
nullable `orders.customer_user_id`, its `users.id` foreign key with
`ON DELETE SET NULL`, and the composite personal-history index without changing
historical rows.

The repository and Alembic head are now at
`0010_create_close_outbox_events`. The most recent recorded
development-database evidence is the historical 0008 state below; its current
revision was not read during B2-3, and no development migration or seed was
run. During Stage 16F manual-QA
environment preparation,
the development database was backed up outside the repository and upgraded
additively through `0006_create_admin_user_model` ->
`0007_unify_user_auth_roles` -> `0008_add_order_ownership`. The historical
administrator was preserved as an
active `super_admin`; `users` exists, `admin_users` no longer exists, and the
Order ownership foreign key and index were verified. The Docker project
database remains published on host port 5433, while the host PostgreSQL service
on port 5432 was left untouched. Never run a downgrade against the development
database or expose backup contents, credentials, or database URLs in project
documentation.

## Canonical unified authentication

Stage 16D evolves the Stage 11 identity into one `User` with an
application-generated UUID, normalized lowercase email, Argon2id password hash,
exact role, activation flag, and timestamps. Stage 16G removed the temporary
historical `AdminUser` import alias, so `User` is the only current runtime model.
Public registration creates only a customer; there is no public administrator
registration.

Bootstrap passwords contain 15 through 128 Unicode code points and are
preserved exactly, including whitespace. pwdlib applies Argon2id with memory
cost 19456 KiB, time cost 2, parallelism 1, and a library-generated salt. Login
accepts password input from 1 through 128 code points because existing valid
credentials must remain usable. Passwords and hashes must never be logged.

The only first-super-admin creation boundary is the explicit interactive
command, run from `backend` after the required migrations have been explicitly
applied:

```powershell
& .\.venv\Scripts\python.exe -m app.auth.bootstrap --email <email>
```

The CLI prompts with `getpass` for the password and confirmation, so the value
is not echoed. It has no `--password` option and does not read an administrator
password from configuration. Imports, application startup, Alembic, Docker
Compose, and the menu seed never create a privileged identity automatically.
The bootstrap takes a deterministic PostgreSQL transaction advisory lock,
checks for any active or inactive `super_admin`, and creates the first one only.
Existing customer or admin rows do not block it. Concurrent attempts therefore
create exactly one `super_admin`.

Canonical register and login accept exact validated email/password bodies.
Registration passwords contain 15 through 128 code points; login input permits
1 through 128. Duplicate registration returns 409. Canonical login has one
five-attempt-per-60-second direct-peer limiter, while registration has a
separate limiter. Unknown identities perform process-local dummy verification,
and credential failures do not reveal identity state.

The sole `UserBearer` scheme accepts canonical `user_access` for any active
User. `get_current_user` reloads that User from PostgreSQL, `require_admin`
permits a current `admin` or `super_admin`, and `require_super_admin` permits
only `super_admin`. Missing, invalid, inactive, or missing identities return
401; an authenticated insufficient role returns 403. Role changes affect an
existing token immediately because PostgreSQL state is authoritative.

Tokens use only HS256 and contain `sub`, `type`, `iat`, `exp`, `iss`, and `aud`.
Production login issues only the strict `user_access` family. No token carries
email, active state, or role authority. There are no refresh tokens, logout,
revocation list, password reset/change, or MFA.

Authentication configuration uses:

- `AUTH_JWT_SECRET`: canonical, no default, at least 32 UTF-8 bytes;
- `AUTH_ACCESS_TOKEN_EXPIRE_MINUTES`: canonical integer from 1 through 60,
  default 30.

These are the only current runtime authentication environment names; retired
administrator-specific configuration aliases are not accepted.

Keep configuration in an ignored local environment file and use HTTPS in any
deployment because Bearer tokens must not cross an unencrypted connection.
An operator must configure an ignored local authentication secret and run the
interactive bootstrap when migration 0007 produces no initial super-admin.
These are manual operational setup steps, not automated test requirements.

### Canonical frontend session and navigation

One application-wide `AuthContext` owns the browser session for customers,
administrators, and super-administrators. Its explicit phases are
`checking-session`, `authenticated`, `unauthenticated`, and
`temporarily-unavailable`. The opaque canonical `user_access` token is stored in
the versioned `restaurant-ordering:auth:v1` `sessionStorage` record, with a
current-tab memory fallback when storage is unavailable. The app never uses
`localStorage`. The old `restaurant-ordering:admin-auth:v1` record is read only
as a one-time migration candidate and is cleared after validation or rejection.

Every restored, logged-in, registered, or role-refreshed session calls
`GET /api/v1/auth/me`. That database-authoritative response supplies `role` and
`is_active`; the frontend treats the JWT as opaque and never decodes it for
authorization. Request generations and AbortController cleanup prevent stale
validation from replacing a newer session. Protected requests capture the
current token and session generation, so a 401 invalidates only that exact
session. Administrator 403 handling refreshes `/api/v1/auth/me` and lets the
role guards apply current database state.

`/login` and `/register` are the unified entry points. The default successful
destination is `/account`. A strict role-aware `next` allowlist accepts only
known local public, Order, account, and permitted administrator paths; it
rejects external or protocol-relative destinations, backslashes, traversal,
query/hash injection, unsupported paths, and authentication loops. No token or
Order capability is placed in a URL or React Router state. `/admin/login` is a
compatibility redirect only.

## Administrator operational API

Stage 12 exposes authenticated order and menu operations under
`/api/v1/admin`. The current frontend signs in through canonical
`POST /api/v1/auth/login` and validates through `GET /api/v1/auth/me`. Every
operational route below requires the OpenAPI `UserBearer` security scheme:

- `GET /api/v1/admin/orders`
- `GET /api/v1/admin/orders/{public_order_number}`
- `PATCH /api/v1/admin/orders/{public_order_number}/status`
- `GET /api/v1/admin/menu/categories`
- `POST /api/v1/admin/menu/categories`
- `PATCH /api/v1/admin/menu/categories/{category_id}`
- `GET /api/v1/admin/menu/items`
- `POST /api/v1/admin/menu/items`
- `PATCH /api/v1/admin/menu/items/{item_id}`

Current `admin` and `super_admin` roles may use these operational routes; a
customer receives 403. User governance is separately restricted to
`super_admin`:

- `GET /api/v1/admin/users` returns deterministic `limit`/`offset` pages with
  safe identity fields only for an active, non-reserved `super_admin` in exact
  `false + stripe_test`; the bounded B4-3B4 policy described below denies the
  portfolio and fail-closed cases before User-domain SQL;
- `PATCH /api/v1/admin/users/{user_id}/role` permits only
  `customer -> admin` and `admin -> customer`.

Role PATCH locks the target User row with `FOR UPDATE`. A missing target returns
404, a same-role transition or any `super_admin` target returns 409, and a
`super_admin` payload fails schema validation with 422. There is no active-state
mutation, deletion, or ordinary super-admin assignment endpoint.

The fulfilment state machine permits exactly:

```text
created -> accepted
created -> cancelled
accepted -> preparing
preparing -> ready
ready -> completed
```

`completed` and `cancelled` are terminal. Acceptance requires at least one
related `Payment(status=succeeded)`. Cancellation is available only from
`created`: a succeeded payment forbids it, a pending attempt blocks it while
the attempt is active, and failed, expired, or absent payments allow it. If
both succeeded and pending historical attempts exist, the paid-order conflict
takes precedence. Cancellation does not issue a refund or call Stripe. Every
successful status change and its history row are committed atomically.

Categories and menu items use soft lifecycle changes rather than physical
deletion. Setting `Category.is_active=false` hides the category publicly but
does not rewrite child item flags. `MenuItem.is_active` controls lifecycle
visibility, while `MenuItem.is_available` independently controls temporary
availability and orderability. Prices and optional costs remain integer minor
units, and currency is an uppercase three-character code. Menu changes never
rewrite historical `OrderItem` name, category, price, or cost snapshots.

Stage 12 provides no menu DELETE route, RestaurantTable administration,
refund endpoint, StripeEvent diagnostic API, actor attribution, or generic
audit-log endpoint.

## Administrator analytics API

Stage 13 exposes exactly four routes protected by the existing `require_admin`
dependency and the OpenAPI `UserBearer` scheme:

- `GET /api/v1/admin/analytics/overview`
- `GET /api/v1/admin/analytics/products`
- `GET /api/v1/admin/analytics/categories`
- `GET /api/v1/admin/analytics/order-types`

All require timezone-aware `start` and `end` values and use the half-open
interval `[start, end)`. Filtering compares UTC instants, while response range
metadata is normalized to `Europe/Oslo`. Optional `currency` is exactly three
uppercase ASCII letters. Product and category routes additionally accept a
per-currency `limit` from 1 through 100, defaulting to 50. There are no public
analytics routes.

Administrative Analytics reads use the server-owned portfolio read policy.
After canonical Bearer authentication and a reload of the current active User,
exact `PORTFOLIO_DEMO_MODE=true` with `PAYMENT_PROVIDER=demo` permits only the
exact reserved ordinary demo administrator and includes only Orders with
`data_origin=portfolio_seed` or `portfolio_runtime`. Exact `false +
stripe_test` preserves all-origin results for active, non-reserved
administrators and super-administrators. Actor or runtime drift, and either
reserved identifier outside the demo runtime, return the same generic 403
before Analytics SQL.

The six KPIs are collected revenue, succeeded paid-order count, average order
value, product quantity and value, category quantity and value, and dine-in
versus takeaway paid-order count and collected revenue. Financial KPIs use
`Payment.amount` only for `Payment(status=succeeded)` records with non-null
`Payment.succeeded_at`. This persisted timestamp is the current authoritative
success-time source; StripeEvent receipts remain Stripe audit and deduplication
evidence, not the analytics time source. Paid-order count uses distinct
`Payment.order_id`; AOV is calculated per currency in
integer minor units with `ROUND_HALF_UP`. Qualification is provider-neutral:
a terminal demo Payment with `status=succeeded` and non-null `succeeded_at`
may contribute without any `StripeEvent`, so portfolio-runtime traffic can
increase the aggregates. This does not change the canonical B2 dataset or its
500 Orders. `Order.total_amount` is not collected
revenue.

Currencies are never combined and no FX conversion occurs. An empty unfiltered
overview returns `currencies=[]`; an explicit empty currency returns one zero
overview row. Empty breakdowns return `items=[]`.

Product analytics groups historical `OrderItem.menu_item_id`, `name_snapshot`,
quantity, `line_total_amount`, and `Order.currency`. Categories use
`category_name_snapshot` because no historical Category UUID is stored.
Current MenuItem or Category rows are not joined. Catalog edits therefore do
not rewrite history, renamed product snapshots may form separate groups for one
menu item UUID, and renamed historical categories remain separate groups.
Stage 13 includes no margin, cost, time-series, status, cancellation,
fulfilment-duration, CSV, or frontend analytics functionality.

## Administrator CSV export API

Stage 14 exposes exactly three synchronous, buffered CSV routes protected by
the existing `require_admin` dependency and OpenAPI `UserBearer` scheme:

- `GET /api/v1/admin/exports/orders.csv`
- `GET /api/v1/admin/exports/product-sales.csv`
- `GET /api/v1/admin/exports/payments.csv`

The same portfolio read policy protects all three exports. In the authorized
demo runtime, `orders.csv` applies the permitted-origin predicate directly to
Orders, while `product-sales.csv` and `payments.csv` receive it through the
shared qualified succeeded-Payment source. A `live` Order therefore contributes
to neither Analytics nor CSV output in that runtime. Normal `false +
stripe_test` behavior remains all-origin for an authorized non-reserved
administrator. Existing JSON schemas, CSV headers, filenames, filters, and
ordering remain unchanged; `data_origin` is not exposed.

There is no public or fourth export route, streaming or background export,
XLSX/PDF output, or generated file on disk. The customer frontend is the
separate Stage 15 application and does not alter these export contracts.
Each request returns one complete in-memory response. This is appropriate for
the current single-restaurant MVP scale and never silently truncates results;
streaming or background processing is deferred until measured scale justifies
it.

Every successful response uses `Content-Type: text/csv; charset=utf-8` and an
attachment `Content-Disposition` with a deterministic ASCII filename. Content
is UTF-8-SIG with exactly one UTF-8 BOM, a comma delimiter, double-quote
quotechar, minimal quoting, and CRLF line terminators. An empty result is HTTP
200 with only the BOM and header row ending in CRLF; it contains no synthetic
data row. UTF-8-SIG supports Windows and Excel interoperability while
preserving international text, including Norwegian and Polish characters.
Filename forms are
`orders_<startUTC>_<endUTC>_<currency/all>_<status/all>_<order-type/all>.csv`,
`product-sales_<startUTC>_<endUTC>_<currency/all>.csv`, and
`payments_<startUTC>_<endUTC>_<currency/all>.csv`, where each UTC token uses
`YYYYMMDDTHHMMSSZ`. Equivalent instants therefore produce identical filename
tokens, regardless of the input offset.

All exports require timezone-aware `start` and `end`, enforce `start < end`,
and use the half-open interval `[start, end)`. Optional `currency` is exactly
three uppercase ASCII letters. Unknown parameters are rejected, and there are
no `limit`, `offset`, `filename`, or `format` parameters. Orders additionally
accept optional `status` and `order_type`; product-sales and payments do not.
Filtering compares actual UTC instants. Range and datetime cells are ISO 8601
values carrying the applicable `Europe/Oslo` offset.

The three datasets intentionally use different time sources. `orders.csv`
selects by `Order.created_at`. `product-sales.csv` and `payments.csv` select by
`Payment.succeeded_at` for a succeeded Payment; StripeEvent is not their
current success-time source.

`orders.csv` contains these columns in order:

```text
range_start,range_end,timezone,public_order_number,created_at,updated_at,order_status,order_type,table_number,currency,subtotal_amount,total_amount
```

Rows are ordered by `Order.created_at ASC` and then internal Order ID as a
stable tie-breaker. The internal ID is not exported, and no Payment or Stripe
field is present. Subtotal and total are integer minor-unit amounts.

`product-sales.csv` contains these columns in order:

```text
range_start,range_end,timezone,menu_item_id,item_name,currency,quantity_sold,sales_amount
```

It is the full historical export with no top-N cutoff, unlike the Stage 13 JSON
product endpoint. It groups by `OrderItem.menu_item_id`, historical
`name_snapshot`, and `Order.currency`, and sums quantity and
`OrderItem.line_total_amount`. It does not join current MenuItem or Category
rows, so current catalog edits cannot rewrite history. Per-row currency comes
from Order; an explicit currency filter requires both the qualified Payment
and Order currency to match.

`payments.csv` contains these columns in order:

```text
range_start,range_end,timezone,public_order_number,payment_status,success_at,currency,amount
```

It returns one row per qualified succeeded Payment. Currency and integer
minor-unit amount come from Payment, while `success_at` comes directly from
persisted `Payment.succeeded_at`. Qualification requires
`Payment.status=succeeded` and `Payment.succeeded_at` within the requested
half-open range. Current reporting does not query StripeEvent for success time;
provider audit receipts do not create report rows. Non-success attempts are
excluded. The export contains no Payment ID, Stripe ID, Checkout URL, event
data, idempotency key, guest credential, administrator identity, cost, or
personal data.

During CSV serialization, text that could be interpreted as a spreadsheet
formula is prefixed with an apostrophe. This covers `=`, `+`, `-`, and `@`,
including dangerous leading whitespace and control forms. Existing safe
apostrophes are not doubled, and NUL characters are removed from exported text.
This focused formula-injection safeguard is not a complete spreadsheet security
model. It runs only after database aggregation and changes neither persisted
values nor grouping identities.

## Administrator frontend

Stage 16 implements the current administrator interface under the dedicated
`/admin` route tree:

- `/admin/login`, which redirects to unified `/login?next=%2Fadmin`;
- `/admin`;
- `/admin/orders`;
- `/admin/orders/:publicOrderNumber`;
- `/admin/menu`;
- `/admin/analytics`;
- `/admin/exports`;
- `/admin/users`, restricted to `super_admin`;
- `/admin/*` for the protected administrator-local not-found screen.

The operational route guard permits `admin` and `super_admin`; a customer is
sent to `/account`. The User-governance guard permits only `super_admin`; an
`admin` is sent to `/admin` and a customer to `/account`. Backend authorization
remains authoritative for every request.

### Administrator session

Administrators use the shared canonical `AuthContext`, `/login`,
`restaurant-ordering:auth:v1` session record, and `/api/v1/auth/me` validation
described above. There is no active administrator-auth silo. A network or HTTP
503 validation failure preserves the current session behind an explicit retry
state; frontend Logout clears it because the backend has no logout endpoint.
`adminApi` attaches the captured canonical Bearer only to allowlisted
`/api/v1/admin/...` requests. Personal-account and mixed-Order transports use
their own explicit allowlists and may use the same canonical session for any
authenticated role. An operational 401 invalidates only the captured current
session, while a 403 refreshes the database-authoritative User before the role
guard chooses a safe destination.

### Administrator orders

The orders list supports `status` and `order_type` filters, offset pagination,
and manual Refresh. Detail renders immutable item snapshots, ordered status
history, and bounded Payment summaries without provider event data, Checkout
URLs, Session IDs, idempotency keys, or guest credentials.

Administrative Order reads are provenance-scoped in the portfolio runtime. An
active reserved demo administrator in exact `PORTFOLIO_DEMO_MODE=true` and
`PAYMENT_PROVIDER=demo` sees only `portfolio_seed` and `portfolio_runtime`
Orders in both the list and detail endpoints. A `live` Order detail is
indistinguishable from a missing Order and returns the same generic 404 without
reading child records. Actor or runtime drift fails closed with a generic 403
before an Order-domain read. Exact `false + stripe_test` preserves the existing
all-origin scope for active, non-reserved administrators and super-admins. The
public response schemas remain unchanged and do not expose `data_origin`.

The UI offers only the backend transition graph:

```text
created -> accepted | cancelled
accepted -> preparing
preparing -> ready
ready -> completed
```

`completed` and `cancelled` are terminal. Each action requires inline
confirmation. The client sends one PATCH, never applies an optimistic status or
fabricated history entry, and refetches authoritative detail after success. A
successful PATCH followed by a failed GET is reported separately. Network,
timeout, uncertain 5xx, and unresolved conflict outcomes require a successful
manual Refresh before another mutation attempt.

### Administrator menu

Categories and items use only the existing authenticated GET, POST, and PATCH
routes; there is no DELETE. List views use offset pagination and manual Refresh.
Forms preserve independent active and available item flags and allow category
reassignment to inactive categories returned by the backend. Administrator
money is NOK-only at fixed scale two: the UI accepts exact major-unit decimal
strings and uses string/BigInt conversion to the API's integer minor units
without floating-point parsing, silent rounding, or a currency selector. Forms
also accept one allergen per line and can clear optional description, image, or
cost fields.

PATCH sends changed fields only. The UI does not update optimistically, and an
ambiguous mutation result must be resolved by Refresh before resubmission.
Changes affect future orders only. Historical order snapshots and analytics do
not change.

The committed B4-3B3 slice changes only the two administrative
Menu GET routes. Canonical Bearer authentication, the current active database
User, and `require_admin` remain authoritative. Exact `true + demo` returns
`403 {"detail":"Administrator menu access is not allowed"}` before any
Category or MenuItem session operation, including for the exact demo
administrator. Missing or inconsistent trusted runtime, actor drift, and
either reserved identifier outside the exact demo runtime fail closed with the
same response. Exact `false + stripe_test` preserves the existing global count,
deterministic page, pagination, and response schemas for active, non-reserved
administrators and super-administrators. The public Menu API and the four
B4-3A2 mutations remain unchanged.

The production frontend is intentionally unchanged in this slice. In the
portfolio runtime, `/admin` retains independent Orders and Analytics results
while the Menu snapshot uses its existing partial-error and retry state.
`/admin/menu` uses its existing generic category and menu-item error and retry
states; navigation and ineffective mutation affordances are not replaced with
a dedicated demo state. This is an accepted bounded implementation condition,
not final public-demo UX. Dedicated safe handling and action visibility must be
resolved before public demo-session issuance. One later full run of
`test_admin_menu_api.py` completed with 56 passed, 0 failed, 0 skipped, native
exit 0, and no retry; its read-only precheck, postcheck, and cleanup passed.
A repeat independent read-only review closed both P2-DOC findings. One later
full canonical Browser E2E ran exactly once with native exit 0, 32 passed, 0
failed, 0 did not run, an 11.8-minute Playwright duration, one worker, zero
retries, and the `list` reporter. The normal `false + stripe_test` harness
confirmed normal-runtime regression safety, including Admin Menu across all
seven viewports; it did not exercise the demo 403, which remains evidenced by
the earlier isolated PostgreSQL 56/56 acceptance. Final independent review
completed without blockers. B4-3B3 was committed and pushed on `main` at
`364bee0dbf5df38ba46c7bfc6ce71f7b59be830e`; automatic GitHub Actions push run
`38562956173`, attempt 1, completed Backend, Migrations, Frontend, and Browser
E2E with `success` for that exact SHA.

### Administrator analytics

The dashboard calls the protected overview, products, categories, and
order-types endpoints. Date-only inputs use `Europe/Oslo`; the client converts
the inclusive selected end date to the next local midnight and sends explicit
aware ISO values for the half-open `[start, end)` backend range. The default is
the last seven Oslo calendar days including today. Currency is optional and a
shared breakdown limit is sent only to products and categories.

The UI presents collected revenue, distinct succeeded paid orders, AOV,
historical product and category quantity/value, and dine-in versus takeaway
count/revenue. Currencies remain separate and no FX conversion occurs. It makes
no cost, margin, profit, or time-series claim. Four requests run in parallel;
each section retains an independent loading, result, and partial-failure state,
with explicit Apply and Refresh actions and no polling or automatic retry.

### Administrator CSV downloads

The exports screen deliberately requests exactly `orders.csv`,
`product-sales.csv`, or `payments.csv` through the authenticated administrator
Blob transport. It never navigates directly to a protected URL. Orders accept
the common Oslo date/currency filters plus status and order type; the other two
accept only the common filters. Orders use the `Order.created_at` range, while
product-sales and payments use the earliest qualified successful-Payment time.

The shared JSON/Blob transport keeps Bearer credentials inside the administrator
namespace and gives Blob downloads a 30-second timeout. Successful responses
must have a compatible `text/csv` media type. CSV bytes remain backend-owned:
the browser does not parse, decode, inspect, or reserialize them, and a valid
header-only CSV still downloads. A conservative ASCII `.csv` allowlist handles
the quoted `Content-Disposition` filename with fixed report-specific fallbacks.
Each temporary object URL and link is removed after one click, including failure
cleanup; no Blob or object URL is persisted.

### Super-administrator User governance

`/admin/users` lists deterministic pages of safe User fields and offers only
the explicit inverse transitions `customer -> admin` and `admin -> customer`.
Rows whose role is `super_admin` are read-only. The UI cannot assign or demote a
`super_admin`, delete a User, reset a password, or change active state.

The committed B4-3B4 boundary changes only authenticated
`GET /api/v1/admin/users`. Canonical Bearer validation, the current active
database User reload, and `require_super_admin` remain authoritative. The
router passes the current User plus trusted application mode and provider as
mandatory service inputs. Exact `true + demo` returns
`403 {"detail":"User list access is not allowed"}` for every super-administrator
that reaches the service, before the global User count or page query. The
canonical authentication User read remains allowed. Missing or inconsistent
trusted runtime and either reserved identifier outside the exact demo runtime
fail closed with the same response.

Exact `false + stripe_test` preserves the existing global count, deterministic
page order, pagination, safe fields, and response schema for an active,
non-reserved `super_admin`. The slice adds no synthetic empty response,
provenance heuristic, field redaction, model, migration, frontend, role-PATCH,
`/auth/me`, or account-read change. Local isolated PostgreSQL acceptance is
complete: one full `test_admin_users_api.py` run completed with 58 passed,
native exit code 0, and no retry; that run evidences the demo 403. Independent
post-database review completed without blockers. One later full local canonical
Browser E2E ran exactly once with native exit code 0, 32 passed, 0 failed, 0 did
not run, one worker, and zero retries. It confirms normal
`false + stripe_test` regression safety and is local evidence, not CI. E2E
cleanup left zero project containers and zero project networks; the protected
named volume was not an E2E target, and no bitwise-content comparison is
claimed. Final independent review completed without blockers. B4-3B4 was
committed and pushed on `main` at
`62a92eb619cae2642758c5b123bc2ae28bc2327d`; automatic GitHub Actions push run
`38596011794`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
`Browser E2E` with `success` for that exact SHA. The local PostgreSQL and
Browser E2E runs remain separate from that automatic CI evidence.

The role PATCH also enforces the portfolio boundary on the server. Exact
`true + demo`, missing or mismatched runtime state, and either reserved demo
administrator identifier on the acting User return one generic 403 before the
domain transaction or target lookup. Exact `False + stripe_test` preserves
legal ordinary User transitions for an active, non-reserved super-admin. An
existing target with either reserved identifier returns the existing generic
409 only after the locked existence lookup, while a missing target still
returns 404. The authenticated GET was unchanged by the earlier B4-3A3
mutation guard; its separate portfolio read boundary is the B4-3B4 boundary
described above.

Every role action requires confirmation and is serialized to one PATCH. The UI
does not update optimistically: after success it reloads the authoritative
current page. A network, timeout, 503, or invalid-response outcome may have
changed server state, so the page locks role actions and pagination until an
explicit reconciliation GET succeeds. A mutation 401 uses generation-safe
current-session invalidation; a 403 refreshes `/api/v1/auth/me` before the role
guard applies the customer, administrator, or super-administrator fallback.

The administrator UI has automated responsive and accessibility coverage and
mobile-first CSS for navigation, orders, detail actions, menu, analytics,
exports, and User governance. User-performed manual acceptance passed at
375x812, 768x1024, and 1280x800, covering every administrator screen plus
keyboard and focus behavior.

## Menu data foundation

Category and MenuItem use application-generated UUID primary keys. Prices and
optional costs are integer minor units: `price_amount` must be positive, while
`cost_amount` may be unknown or a non-negative value. Currency is an explicit
three-letter uppercase code with `NOK` as the default.

MenuItem allergens use PostgreSQL `TEXT[]` and SQLAlchemy `MutableList`, so
in-place list changes are tracked. `is_active` controls long-term visibility,
while `is_available` independently controls temporary sellability. Category
deletion is restricted while related items exist. Functional indexes enforce
case-insensitive and trim-insensitive names using `lower(btrim(name))`.

Data-changing integration tests use only the isolated local database
`restaurant_ordering_analytics_test` on host port 5433. `TEST_DATABASE_URL` may
be set explicitly, or the tests derive it in memory from the validated
development URL by changing only the database name. The test lifecycle rejects
remote hosts, port 5432, and the development database before any destructive
operation. It upgrades an empty database, downgrades to the baseline, upgrades
again, and removes only the test database afterward.

From the `backend` directory, run the model tests with:

```powershell
& .\.venv\Scripts\python.exe -m pytest tests\integration\test_menu_models.py
```

The PostgreSQL container must be running and healthy on host port 5433. Stop it
with `docker compose --env-file .env down` after testing. Never use
`docker compose down -v` unless deleting the named database volume is
intentional.

## Local demonstration seed

The default command provides the five canonical categories and fifteen menu
items with fixed UUIDs for local development. Its behavior remains menu-only;
the portfolio dataset is available only through the explicit B2 opt-in flag.
The portfolio plan has version `portfolio-60d-v1`, RNG seed `220060500`,
exactly 500 synthetic Orders over 60 completed Europe/Oslo calendar days, and
no real PII. Its canonical SHA-256 is
`716200cc31feebe72a1dc237175e5c5780075bffa055a7086430dedb823bb9f3` and its
canonical serialized size is 1,456,799 bytes.

Start the PostgreSQL service through Docker Compose and apply migrations before
running the seed. From the `backend` directory, with the project virtual
environment active, execute:

```powershell
python -m app.seed
```

On Windows, the command can also use the virtual environment interpreter
directly without activation:

```powershell
& .\.venv\Scripts\python.exe -m app.seed
```

To persist the portfolio plan as well, pass the exact, unabbreviated flag and an
explicit timezone-aware ISO-8601 value that resolves to midnight in
Europe/Oslo:

```powershell
python -m app.seed --portfolio-reference-end "<aware ISO-8601 Europe/Oslo midnight>"
```

The reference end is an operator input. This documentation does not select a
production reference end and does not authorize a Neon or production seed.

The command is local-only. It accepts only the exact
`restaurant_ordering_analytics_dev` database through the PostgreSQL Psycopg
driver on `localhost` or `127.0.0.1` and host port 5433. It rejects remote,
administrative, test, and alternative database targets before creating a
database engine. It is not a production bootstrap mechanism.

Without the portfolio flag, menu records use deterministic primary-key upserts.
Rerunning that menu-only command restores every canonical field owned by the
fixed seed UUIDs, preserves `created_at`, and leaves `updated_at` unchanged
when no value differs. A rerun therefore overwrites manual changes to seed-owned
menu records and recreates a seed-owned menu record that was deleted.

With the portfolio flag, persistence requires exact schema revision 0010 and
uses one transaction for the canonical menu plus 12 RestaurantTables, 500
Orders, 1,211 OrderItems, 2,326 status-history rows, and 484 provider-neutral
demo Payments. An empty portfolio state is inserted atomically; an exact
identical state is a true zero-DML no-op. Partial or drifted seed-owned data and
identity collisions fail closed without repair or overwrite, while unrelated
live/runtime/User and Stripe rows remain untouched.

The seed does not use `DELETE` or `TRUNCATE`, does not claim records by name,
and does not modify unrelated categories or menu items. A normalized-name
conflict with another UUID aborts the complete transaction. Imports,
application startup, `/health`, migrations, Docker Compose startup, CI, and
deployment never run the seed automatically.

B2-3 isolated-database acceptance compares persisted output with an independent
in-memory oracle. It verifies 449 succeeded NOK Payments, revenue 31,542,500
minor units, average order value 70,251 minor units, exact 14-product,
5-category, and 2-order-type analytics breakdowns, and exact CSV row counts of
500 Orders, 14 product-sales rows, and 449 Payments. Headers, filenames,
ordering, Europe/Oslo timestamps, and half-open range semantics are checked in
full. In both the canonical full-window and boundary-probe phases, the
integration test opens a separate SQL-listener capture after connection
checkout for each of the four analytics and three CSV service calls. Every
per-call capture must contain exactly one SQL statement and no DML, including
data-modifying CTEs.

Run all seed and regression tests from the `backend` directory:

```powershell
& .\.venv\Scripts\python.exe -m pytest
```

The PostgreSQL container must be available on host port 5433 for integration
tests. Stop it afterward with `docker compose --env-file .env down`. Never use
`docker compose down -v` unless permanent removal of the local PostgreSQL
volume and its data is intentional.

## Deployment demo dataset seed

`python -m app.seed.deployment` is a separate manual boundary for persisting
the existing canonical 500-Order portfolio dataset in an already migrated demo
deployment database. It does not change, wrap, or redirect the local-only
`python -m app.seed` command. Application startup, migrations, Docker Compose,
CI, and deployment do not invoke either seed automatically.

The deployment command accepts only an explicit operator invocation with all
four command-line pins:

```powershell
python -m app.seed.deployment `
  --confirmation SEED_NORDIC_HEARTH_DEMO `
  --portfolio-reference-end "<approved aware Europe/Oslo midnight>" `
  --expected-plan-sha256 "<independently approved canonical plan SHA-256>" `
  --expected-release-sha "<exact 40-character deployed Git SHA>"
```

It reads no `.env` file. Its process environment must independently provide
exact `APP_ENVIRONMENT=production`, `PORTFOLIO_DEMO_MODE=true`,
`PAYMENT_PROVIDER=demo`, `EXPECTED_ALEMBIC_HEAD`, `RELEASE_SHA`, one dedicated
`DEPLOYMENT_SEED_DATABASE_URL`, and the matching
`DEPLOYMENT_SEED_EXPECTED_DATABASE_NAME`. The dedicated URL must be the Neon
pooled TLS URL for the exact `roa_runtime` login and include the existing
`sslmode=require` plus `channel_binding=require` contract. The ordinary runtime
`DATABASE_URL` and the direct migration URL are not accepted as seed inputs.
Target-changing `PG*` settings are rejected.

Before DML, the command independently generates the canonical plan and checks
its SHA-256, binds the CLI release pin to `RELEASE_SHA`, validates the actual
database and login identities, requires a read-write transaction, pins the
effective search path to only `public`, obtains one transaction-scoped advisory
lock, and relies on the existing exact schema-0010 check. Migration remains a
separate, earlier operator action. The command never upgrades or repairs the
schema.

The existing atomic portfolio persistence core remains authoritative: an empty
portfolio state is inserted once, an exact rerun is a zero-DML no-op, and any
partial, changed, or colliding canonical state aborts without repair. Output is
limited to stable status text and aggregate counts; it does not render database
URLs, credentials, SQL parameters, or raw exceptions.

This repository does not provision or prove the required least-privilege DML
grants for `roa_runtime`. Those grants, the final reference end, live resources,
credentials, migrated schema, exact deployed SHA, and an independently reviewed
operator invocation must all be verified before this command may target Neon.
Repository history does not independently prove whether this command has been
run against the exact Neon target. Before any invocation or rerun, the operator
must first verify the existing database state, release, plan, roles, and prior
execution evidence without mutating the target.

## Portfolio deployment state and reserved demo-administrator operator

The committed staged-activation boundary and the local runtime-reset candidate
provide four explicit actions
from the `backend` directory. Every value shown below is a nonsecret pin that
must come from separately verified evidence:

```powershell
& '.\.venv\Scripts\python.exe' -B -m app.portfolio_deployment verify-state `
  --expected-endpoint-host '<exact-neon-pooler-host>' `
  --portfolio-reference-end '<approved-aware-ISO-8601-midnight>' `
  --expected-plan-sha256 '<approved-64-hex-plan-sha256>' `
  --expected-release-sha '<exact-clean-40-hex-git-sha>'

& '.\.venv\Scripts\python.exe' -B -m app.portfolio_deployment provision `
  --expected-endpoint-host '<exact-neon-pooler-host>' `
  --portfolio-reference-end '<approved-aware-ISO-8601-midnight>' `
  --expected-plan-sha256 '<approved-64-hex-plan-sha256>' `
  --expected-release-sha '<exact-clean-40-hex-git-sha>' `
  --confirmation PROVISION_NORDIC_HEARTH_DEMO_ADMIN

& '.\.venv\Scripts\python.exe' -B -m app.portfolio_deployment deactivate `
  --expected-endpoint-host '<exact-neon-pooler-host>' `
  --expected-release-sha '<exact-clean-40-hex-git-sha>' `
  --confirmation DEACTIVATE_NORDIC_HEARTH_DEMO_ADMIN

& '.\.venv\Scripts\python.exe' -B -m app.portfolio_deployment reset-runtime `
  --expected-endpoint-host '<exact-neon-pooler-host>' `
  --portfolio-reference-end '<approved-aware-ISO-8601-midnight>' `
  --expected-plan-sha256 '<approved-64-hex-plan-sha256>' `
  --expected-release-sha '<exact-clean-40-hex-git-sha>' `
  --confirmation RESET_NORDIC_HEARTH_PORTFOLIO_RUNTIME
```

The pooled `roa_runtime` URL for `roa_portfolio` is entered only at the hidden
interactive prompt. It must not be put in an environment variable, command-line
argument, file, shell history, or captured output. Run `verify-state` first,
and do not provision after any plan, dataset, or identity mismatch.
`deactivate` is not a repair path: use it only as the separately confirmed,
account-scoped rollback after its exact target, release, role, schema, and
reserved-identity checks pass. `reset-runtime` is a separately confirmed,
manual-only data operation. It verifies the exact canonical seed, obtains the
same transaction advisory lock as runtime Order creation, rejects owned or
inconsistent runtime aggregates, non-demo or nonterminal Payments, related
Stripe events, and unknown Order/Payment foreign keys, then deletes only
validated `portfolio_runtime` Payments, history, items, and Orders child-first
in one transaction. It verifies both the empty runtime scope and canonical seed
before commit. An empty rerun issues no DELETE. It never runs during startup,
from an endpoint, or on a schedule, and these instructions do not authorize a
production invocation. The database URL can bind the exact host,
database, and login, but it cannot prove the provider display names for the
Neon project and branch. The expected project
`nordic-hearth-portfolio` and branch `production` therefore still require
independent manual evidence from the provider panel before any write. These
documentation does not authorize another write. Operator-confirmed evidence
records one exact provision followed by read-only verification with the reserved
account active; every future invocation must still repeat its own target checks.

## Public menu API

Stage 6 exposes two unauthenticated, read-only endpoints:

- `GET /api/v1/menu` returns active categories containing active menu items.
- `GET /api/v1/menu/items/{item_id}` returns one active item in an active
  category, or `{"detail":"Menu item not found"}` with HTTP 404.

The list uses a stable `{"categories": [...]}` envelope. By default, active
but temporarily unavailable items remain visible with `is_available=false`.
Add `available_only=true` to hide them; categories that become empty are also
omitted. Categories and their items are ordered by `display_order`, then UUID.
The detail endpoint also keeps active unavailable items visible.

An item detail response contains the public item fields and a nested `category`
object with only its `id` and `name`. For example:

```json
{
  "id": "95abd9ff-dea5-48fa-aa81-0632fb5caef7",
  "name": "Warm Apple Cake",
  "description": "Spiced apple cake with vanilla cream.",
  "image_url": null,
  "price_amount": 11900,
  "currency": "NOK",
  "allergens": ["gluten", "milk", "egg"],
  "display_order": 0,
  "is_available": false,
  "category": {
    "id": "c6396579-544d-48fc-8fdc-9d9d1383f695",
    "name": "Desserts"
  }
}
```

An active item may return HTTP 200 with `is_available=false`, which indicates
temporary unavailability. The response does not contain `cost_amount`,
timestamps, `is_active`, or a raw `category_id`. A missing item, an inactive
item, or an item in an inactive category returns HTTP 404 with
`{"detail":"Menu item not found"}`.

Prices use integer minor units, such as `12900` for `129.00 NOK`. Allergens are
JSON arrays in database order. A missing image is returned as
`"image_url": null`. Public responses never expose costs, timestamps, internal
activity fields, or raw product category identifiers. The API has no
authentication requirement and provides no menu write operations.

With Uvicorn running, example requests are:

```bash
curl http://127.0.0.1:8000/api/v1/menu
curl "http://127.0.0.1:8000/api/v1/menu?available_only=true"
curl http://127.0.0.1:8000/api/v1/menu/items/95abd9ff-dea5-48fa-aa81-0632fb5caef7
```

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/menu
Invoke-RestMethod "http://127.0.0.1:8000/api/v1/menu?available_only=true"
Invoke-RestMethod http://127.0.0.1:8000/api/v1/menu/items/95abd9ff-dea5-48fa-aa81-0632fb5caef7
```

Interactive documentation is available at `/docs`, and the OpenAPI document is
available at `/openapi.json`. From `backend`, run the Stage 6 tests with:

```powershell
& .\.venv\Scripts\python.exe -m pytest tests\test_public_menu_schemas.py
& .\.venv\Scripts\python.exe -m pytest tests\integration\test_public_menu_api.py
```

## Order quoting API

Stage 7 exposes the unauthenticated
`POST /api/v1/orders/quote` endpoint. A request contains only one to fifty
unique menu item identifiers and quantities from 1 to 99:

```json
{
  "items": [
    {
      "menu_item_id": "9933957b-7f5d-47d8-84c3-ba8ad21b2d8c",
      "quantity": 2
    },
    {
      "menu_item_id": "c496b9cc-268c-4549-9e36-e8225e57561f",
      "quantity": 1
    }
  ]
}
```

Names, prices, currency, activity, and availability are read from PostgreSQL.
Client-supplied prices or currencies and duplicate identifiers are rejected
with HTTP 422. The response preserves request order and uses integer minor
units:

```json
{
  "currency": "NOK",
  "items": [
    {
      "menu_item_id": "9933957b-7f5d-47d8-84c3-ba8ad21b2d8c",
      "name": "Classic Beef Burger",
      "quantity": 2,
      "unit_price_amount": 22900,
      "line_total_amount": 45800
    },
    {
      "menu_item_id": "c496b9cc-268c-4549-9e36-e8225e57561f",
      "name": "Cloudberry Spritz",
      "quantity": 1,
      "unit_price_amount": 7900,
      "line_total_amount": 7900
    }
  ],
  "subtotal_amount": 53700,
  "total_amount": 53700
}
```

A missing, inactive, or otherwise non-public item returns HTTP 404. An active
but unavailable item and a mixed-currency request return HTTP 409 with distinct
error details. Unsupported methods return HTTP 405.

The quote is a point-in-time calculation with no identifier, timestamp,
expiry, persistence, price reservation, or availability reservation. It does
not create an Order or Payment. Order creation re-reads and revalidates all
server-owned menu data instead of trusting a previous quote.

With Uvicorn running, the approved example can be requested with:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/orders/quote \
  -H "Content-Type: application/json" \
  -d '{"items":[{"menu_item_id":"9933957b-7f5d-47d8-84c3-ba8ad21b2d8c","quantity":2},{"menu_item_id":"c496b9cc-268c-4549-9e36-e8225e57561f","quantity":1}]}'
```

```powershell
$body = @{
    items = @(
        @{
            menu_item_id = "9933957b-7f5d-47d8-84c3-ba8ad21b2d8c"
            quantity = 2
        },
        @{
            menu_item_id = "c496b9cc-268c-4549-9e36-e8225e57561f"
            quantity = 1
        }
    )
} | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/orders/quote -ContentType "application/json" -Body $body
```

Interactive documentation is available at `/docs`, and the OpenAPI document is
available at `/openapi.json`. From `backend`, run the Stage 7 tests with:

```powershell
& .\.venv\Scripts\python.exe -m pytest tests\test_order_quote_schemas.py
& .\.venv\Scripts\python.exe -m pytest tests\integration\test_order_quote_api.py
```

## Stage 8 order creation

`POST /api/v1/orders` creates either a `takeaway` or `dine_in` Order and returns
HTTP 201 with a `Location` header. Requests contain 1–50 unique menu
item identifiers, quantities from 1–99, the order type, and a table number only
for dine-in orders. Clients never submit prices. Creation revalidates current
menu activity, availability, names, prices, costs, category names, and currency
inside one transaction before storing the server-authoritative snapshot.

Dine-in creation requires an existing active RestaurantTable. The
RestaurantTable provisioning and administration workflow has not been
implemented, so tables currently require a future administrative feature. The
initial fulfilment status is `created`. Order and item totals use integer minor
units, with derived totals stored as `BIGINT`.

The transaction locks a dine-in RestaurantTable first and then MenuItem and
Category rows using `FOR SHARE` in deterministic order. A validation or insert
failure rolls back the complete aggregate. Concurrent read-locking creations
may proceed, while conflicting source updates wait until creation finishes.

In exact `false + stripe_test`, creation without `Authorization` follows the
guest path and stores NULL ownership. A valid canonical `user_access` assigns
the current active non-reserved User in the initial aggregate transaction;
`customer`, `admin`, and `super_admin` can all create personally owned Orders.
In exact `true + demo`, both an anonymous guest and the exact reserved demo
administrator instead create `portfolio_runtime` Orders with NULL ownership;
the shared demo identity is not a customer owner principal. Missing or
inconsistent trusted runtime, a non-exact demo actor, or either reserved
identifier outside exact demo fails closed before Order-domain persistence.
The request schema has no client-supplied owner field and the response does not
expose ownership. A present invalid, malformed, inactive, or missing-User
Bearer, including a synthetic token using the retired historical
`admin_access` type, is rejected with HTTP 401 and is never downgraded to guest
creation.

Every successful response still contains a presentational
`public_order_number` and one-time `order_access_token`, whether the Order is
owned or anonymous. The raw capability is returned only by creation; the
database stores only its SHA-256 hash. Public status through
`GET /api/v1/orders/{public_order_number}` preserves owner-or-capability access
in exact `false + stripe_test`. In exact `true + demo`, the first Order SELECT
is restricted to `portfolio_runtime` and only the valid
`X-Order-Access-Token` grants access; the shared demo JWT is not ownership
evidence. A `live` or `portfolio_seed` Order, an unknown number, or a missing or
wrong capability returns the same HTTP 404 before item reads. A present invalid
Bearer returns 401 before capability fallback, and a synthetic token using the
retired historical `admin_access` type is rejected by this canonical flow.

Order creation is limited to 10 attempts per 60 seconds for each direct
`request.client.host`. A rejected request returns HTTP 429 with `Retry-After`
and performs no SQL. The limiter is in-memory, per process, and intentionally
does not trust `X-Forwarded-For` without a future trusted-proxy configuration.

Stage 8 does not implement order-creation idempotency. Every valid POST creates
a distinct Order, so a network retry can create a duplicate order. It also
creates no Payment and does not call Stripe. The separate Stage 9 Checkout
endpoint owns Payment and Checkout idempotency.

Example takeaway creation:

```bash
curl -i -X POST http://127.0.0.1:8000/api/v1/orders \
  -H "Content-Type: application/json" \
  -d '{"order_type":"takeaway","items":[{"menu_item_id":"9933957b-7f5d-47d8-84c3-ba8ad21b2d8c","quantity":1}]}'
```

```powershell
$createBody = @{
    order_type = "takeaway"
    items = @(
        @{
            menu_item_id = "9933957b-7f5d-47d8-84c3-ba8ad21b2d8c"
            quantity = 1
        }
    )
} | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/orders `
    -ContentType "application/json" -Body $createBody
```

Use placeholders rather than a real guest credential when documenting status
access:

```bash
curl http://127.0.0.1:8000/api/v1/orders/ROA-ORDERNUMBER \
  -H "X-Order-Access-Token: ORDER_ACCESS_TOKEN"
```

```powershell
$headers = @{ "X-Order-Access-Token" = "ORDER_ACCESS_TOKEN" }
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/v1/orders/ROA-ORDERNUMBER `
    -Headers $headers
```

## Payment Checkout: Stripe test and portfolio demo

The backend chooses the payment path from validated application configuration;
request bodies, query parameters, headers, and browser navigation cannot choose
the provider or an outcome. `PORTFOLIO_DEMO_MODE=false` with
`PAYMENT_PROVIDER=stripe_test` creates `live` Orders and uses hosted Stripe
Checkout in test mode. `PORTFOLIO_DEMO_MODE=true` with
`PAYMENT_PROVIDER=demo` creates unowned `portfolio_runtime` Orders and returns a
deterministic, backend-authoritative terminal result without Stripe credentials,
network calls, Checkout URLs, or `StripeEvent` rows. Any mismatched pair fails
closed. `portfolio_seed` Orders are dataset evidence and cannot enter
interactive Checkout.

Both providers use one bodyless public endpoint:

```text
POST /api/v1/orders/{public_order_number}/checkout-session
X-Order-Access-Token: ORDER_ACCESS_TOKEN
Idempotency-Key: 00000000-0000-4000-8000-000000000000
```

In exact `false + stripe_test`, it permits the matching canonical owner or a
caller with the independent guest capability. In exact `true + demo`, Checkout
is capability-only even when the shared demo JWT is present, and the locking
first Order SELECT includes the `portfolio_runtime` predicate. `live`, seed,
missing, and missing-or-wrong-capability cases share one 404 before Payment or
provider work. Both paths use only the durable `Order.total_amount` and
`Order.currency`. A present invalid Bearer never falls back to a valid
capability. When the endpoint
returns a Checkout response for a newly created attempt, it uses HTTP 201;
provider errors retain their documented error codes. Provider-specific replay
rules determine later response codes. The exact four-field response contains
`public_order_number`, `payment_status`,
`checkout_url`, and `expires_at`. A `pending` response has a validated Checkout
URL and aware expiry. Terminal `succeeded`, `failed`, and `expired` responses
have `null` for both URL and expiry. Internal IDs, Stripe Session IDs,
idempotency keys, guest credentials, and Payment details remain private.

`Idempotency-Key` is required and must be a canonical lowercase, hyphenated
UUIDv4. The pair of Order and request key identifies one `Payment`. A transport
failure is ambiguous, so the client retries only through explicit customer
action with the same key. Provider-specific replay rules are described below.

Checkout preserves the D-016/D-017 state machine and `Order -> Payment` lock
order. After request/idempotency validation and rate limiting, an optional
canonical identity is resolved. The service locks and authorizes the Order
before reading or mutating Payments. Denied access therefore creates no
Payment, provider call, or persisted idempotency effect. A different key
conflicts with an active pending attempt, while concurrent same-key requests
converge on one persisted result.

The app-scoped checkout limiter allows 10 attempts per 60 seconds for each
direct peer host and returns HTTP 429 with `Retry-After` before any SQL when
denied. The endpoint uses these stable error responses:

- HTTP 401: `{"detail":"Invalid authentication credentials"}` for present
  invalid canonical authentication;
- HTTP 404: `{"detail":"Order not found"}` for unknown orders or denied
  owner-or-capability access;
- HTTP 409: `{"detail":"Order is not payable"}`,
  `{"detail":"Active payment attempt exists"}`,
  `{"detail":"Order is already paid"}`, or
  `{"detail":"Payment attempt expired"}`;
- HTTP 422: `{"detail":"Invalid Idempotency-Key"}`;
- HTTP 429: `{"detail":"Too many checkout requests"}`;
- HTTP 502: `{"detail":"Payment provider unavailable"}` for definitive
  provider rejection;
- HTTP 503: `{"detail":"Authentication service unavailable"}`,
  `{"detail":"Payment service unavailable"}`,
  `{"detail":"Payment session outcome is unknown"}`, or
  `{"detail":"Payment session requires reconciliation"}`.

### Stripe test Checkout

For a `live` Order under `stripe_test`, the service creates one hosted
`mode=payment` line item. The Payment's stable provider key is
`checkout-session:{payment_uuid}`, so same-key retry after an ambiguous
provider outcome reuses the same Stripe operation. A pending attempt without a
stored session may be retried for less than 23 hours. At or after the
conservative 23-hour cutoff, or when stored provider data conflicts, the
attempt remains `pending` and requires reconciliation; local time never
auto-expires it. The Stripe call runs without a database transaction or row lock
and is surrounded by short `Order -> Payment` transactions. B3-1 prevents this
path for every non-`live` Order, including replay of a historical stored Stripe
URL after a runtime switch to demo mode.

The Checkout URL is sensitive and must not be logged. Automated tests inject a
fake Stripe client and make no network request, so they require no real Stripe
secret. Real Stripe test-mode use requires these values in the local ignored
`.env` file:

- `STRIPE_SECRET_KEY`
- `STRIPE_SUCCESS_URL`
- `STRIPE_CANCEL_URL`

The redirect URLs may contain the single
`{public_order_number}` placeholder. Use only local test-mode credentials and
approved redirect destinations; no real values belong in repository files.

### Portfolio demo Checkout

For a `portfolio_runtime` Order under the trusted `demo` provider, a valid
per-Order capability is mandatory for both anonymous callers and the shared
demo administrator. The backend creates and terminally resolves one Payment
inside one transaction. It locks the provenance-scoped Order before the
deterministically ordered Payment rows, persists the
logical `pending` attempt, and changes it to `succeeded`, `failed`, or `expired`
before commit. Amount and currency come from the Order; only a succeeded
Payment receives an aware `succeeded_at`. The Order and its fulfilment history
are not changed. No Stripe API, Session, Checkout URL, expiry, or `StripeEvent`
is involved.

The v1 result is deterministic from a backend-generated Payment UUID: SHA-256
is applied to the versioned domain bytes plus `Payment.id.bytes`, the unsigned
digest is reduced modulo 100, and buckets 0–79 succeed, 80–89 fail, and 90–99
expire. These are runtime bucket weights, not guaranteed percentages for a
small sample. The persisted provider key is
`demo-runtime:v1:{payment_id_hex}`. Same-key replay returns the persisted
terminal result with HTTP 200 and zero DML, even if the Order was later
accepted, and never recomputes the hash. A new key after `failed` or `expired`
may create another attempt after serialization; a new key after `succeeded`
returns HTTP 409. Unsafe pending state, a foreign provider, or corrupt/tampered
persisted fields produce a controlled, sanitized HTTP 503.

The client follows a URL only for a `pending` response. `succeeded` links to
the protected Order status screen; `failed` and `expired` require explicit
customer action to create a new UUID for the same Order. Network uncertainty
retains the existing key. D-060 remains strict: return/cancel routes, query
parameters, and browser navigation do not decide Payment state.

## Stripe Webhook

Stage 10 adds the provider-facing `POST /api/v1/stripe/webhook` endpoint. It is
intentionally hidden from OpenAPI, accepts the exact raw request body, requires
the `Stripe-Signature` header, and verifies signatures with the official Stripe
Python SDK. `STRIPE_WEBHOOK_SECRET` is optional for general application startup
but required to serve the webhook. The default signature tolerance is 300
seconds.

The following validly signed Checkout events are processed:

- `checkout.session.completed`;
- `checkout.session.async_payment_succeeded`;
- `checkout.session.async_payment_failed`;
- `checkout.session.expired`.

A validly signed event outside this set is acknowledged with HTTP 200 without a
database receipt. In-scope deliveries use the unique Stripe event ID for
durable idempotency. Known payments are correlated using the Payment ID, Order
ID, public order number, Checkout Session ID, amount, currency, and
`mode=payment`. The service locks Order before deterministically ordered Payment
rows and stores the StripeEvent receipt atomically with any Payment transition.

Provider facts drive the state machine:

- completed and paid transitions a pending Payment to `succeeded`;
- completed and unpaid keeps it `pending` while awaiting asynchronous payment;
- asynchronous success transitions it to `succeeded`;
- asynchronous failure transitions it to `failed`;
- an expired unpaid session transitions it to `expired`.

The first terminal state wins. A contradictory later event cannot regress or
replace it and instead creates a `reconciliation_required` receipt. Missing or
inconsistent business correlation also creates a durable reconciliation receipt
and returns HTTP 200. An invalid signature or payload returns HTTP 400, missing
webhook configuration returns HTTP 503, and a database failure before commit
returns HTTP 500 so Stripe can retry.

Webhook processing performs no Stripe retrieval or other external network
request and stores no raw payload, signature, Checkout URL, or metadata JSON.
It does not add a public `payment_summary` or a cancellation endpoint.
Automated tests are fully offline and use injected verifiers or clearly
synthetic local signatures. A Stripe CLI smoke test remains optional and
manual; it is not required for automated validation or a commit.

## Nordic Hearth Close outbox

Succeeded NOK payments are sent to Nordic Hearth Close
(<https://close.kamilsarbian.dev>) through a transactional outbox. The event is
written in the same transaction that marks the payment succeeded, in both the
portfolio demo checkout and the Stripe webhook. A background dispatcher in the
API process signs each attempt with HMAC-SHA256 and always sends the same body
bytes. It retries transient failures for up to seven days. Details are in
`docs/ARCHITECTURE.md` section 5.34.

| Variable                    | Purpose                                                                   |
| --------------------------- | ------------------------------------------------------------------------- |
| `CLOSE_INTEGRATION_ENABLED` | Strict `true`/`false`; default `false` locally, in Compose and in E2E     |
| `CLOSE_WEBHOOK_URL`         | Close register endpoint; HTTPS required in production                     |
| `CLOSE_WEBHOOK_SECRET`      | Shared register secret, at least 32 characters; never committed or logged |

Administrators can read delivery counts and recent error codes at
`GET /api/v1/admin/close-outbox/summary`. The response never contains event
bodies. The runtime database role needs a manual grant after migration 0010:

```sql
GRANT SELECT, INSERT, UPDATE ON TABLE public.close_outbox_events TO roa_runtime;
```

## Customer frontend

Stage 15 established the guest ordering application in `frontend/`. Stage 16F
evolves that tested flow into one React, TypeScript, Vite, and React Router
application without making registration mandatory. The current public and
account route tree is:

- `/` for the landing page;
- `/menu` for the public menu and client-side filters;
- `/cart` for cart, quote, and guest or authenticated Order creation;
- `/login` and `/register` for canonical authentication;
- `/account` and `/account/orders/:publicOrderNumber` for protected personal
  history and detail;
- `/orders/:publicOrderNumber/checkout` for provider-selected Checkout;
- `/orders/:publicOrderNumber/payment-return` and
  `/orders/:publicOrderNumber/checkout-cancelled` for neutral return navigation;
- `/orders/:publicOrderNumber/status` for normal owner-or-capability or demo
  capability-only fulfilment status;
- `*` for the public not-found screen.

For historical context, the Stage 15 baseline used `/` for the menu and had no
landing, login, registration, or account routes. Stage 16F moves that existing
menu to `/menu` and adds the new routes above; the cart and public Order URLs
remain compatible.

The frontend credential matrix is explicit:

- menu and quote use no credential;
- guest creation uses no Bearer token;
- authenticated creation normally uses canonical Bearer authentication and
  persists backend ownership; the exact demo administrator instead creates an
  unowned `portfolio_runtime` Order;
- guest status uses the independent Order capability;
- authenticated status uses Bearer plus the capability when present; normal
  owners remain authorized without it, while the shared demo identity does not;
- guest Checkout uses the capability plus `Idempotency-Key`;
- authenticated Checkout uses Bearer, the capability when present, and
  `Idempotency-Key`;
- only a validated pending hosted-Checkout navigation carries no application
  authentication header.

The customer journey is:

1. Load `GET /api/v1/menu` without an `available_only` query parameter.
2. Filter the returned categories and availability locally; unavailable items
   remain visible by default and backend category/item ordering is preserved.
3. Add products to the cart. Duplicate additions merge into one line.
4. Change quantities within 1 through 99 and at most 50 unique products.
5. Request a server-authoritative quote after a 400 ms debounce.
6. Choose takeaway or dine-in and provide a positive table number for dine-in.
7. Obtain a fresh quote immediately before the non-idempotent order POST.
8. Create the Order once, anonymously or with the exact captured canonical
   session, and retain its one-time capability only in the current browser
   session or transient memory.
9. Start or replay one idempotent Checkout attempt. Follow a validated hosted
   HTTPS URL only for `pending`; render a terminal demo result without redirect.
10. On `succeeded`, continue to protected Order status. After `failed` or
    `expired`, an explicit new attempt reuses the same Order with a new UUID.
11. Treat both return routes as navigation outcomes only, never as confirmation
    of payment.
12. Read and poll fulfilment status with normal owner-or-capability or demo
    capability-only authorization.

Order creation, Checkout, status, and return screens wait while authentication
is checking or temporarily unavailable; they never silently downgrade that
state to anonymous access. A 401 from an authenticated request invalidates only
the captured current session and is never retried anonymously.

### Browser trust and cart contract

The browser stores only menu-item identifiers and quantities for the cart.
Names, prices, availability, currency, totals, roles, and all Order or Payment
states remain server-authoritative. Current-session persistence uses
`restaurant-ordering:auth:v1`, `restaurant-ordering:cart:v1`, per-Order
capability records, and per-Order Checkout-attempt records. Malformed,
wrong-version, duplicate, or out-of-range data is discarded. The app uses
`sessionStorage`, never `localStorage`, and keeps usable in-memory state when
browser storage is unavailable where the flow supports it. The legacy
administrator session key is accepted only for one-time migration or cleanup.

Menu images are rendered only from validated HTTP(S) URLs and fall back to a
local placeholder when missing, unsafe, or broken. Allergen text repeats the
backend-provided list as advisory information; it is not a medical or
cross-contamination guarantee.

Quote requests send only identifiers and quantities. The app debounces normal
cart changes by 400 ms, aborts stale work, ignores stale responses, and renders
only validated server line totals and totals. A quote is informational: order
creation requests a fresh quote and still relies on the backend to revalidate
current menu data.

Order creation has no idempotency contract. The submit guard prevents an
ordinary duplicate click, and the client never automatically retries a network
failure or timeout because the first request may have created an Order. An
explicit retry remains available with a duplicate-order warning. In exact
`false + stripe_test`, an unauthenticated request creates an unowned Order
and an authenticated request sends the captured canonical Bearer token so the
backend writes ownership in the initial transaction. In exact `true + demo`,
both the anonymous caller and the reserved demo administrator create unowned
`portfolio_runtime` Orders. Every successful response still returns the
independent `order_access_token` once. It is stored under
`restaurant-ordering:order-access:v1:<PUBLIC_ORDER_NUMBER>` for the current
session with an in-memory fallback, and is never placed in a URL, rendered in
the DOM, or logged.

### Checkout and neutral returns

Checkout calls:

```text
POST /api/v1/orders/{public_order_number}/checkout-session
Authorization: Bearer USER_ACCESS              # authenticated session only
X-Order-Access-Token: ORDER_ACCESS_TOKEN        # when available; required for guest
Idempotency-Key: CANONICAL_LOWERCASE_UUID_V4
```

An anonymous request must provide the capability. An authenticated request
provides Bearer and also supplies the capability when this browser has it. In
exact `false + stripe_test`, the matching owner works without the capability;
in exact `true + demo`, the shared demo identity is not an owner principal and
the capability is mandatory. A present invalid Bearer is a 401 and never falls
back to anonymous capability-only retry.

The attempt key is generated with `crypto.randomUUID()` and stored under
`restaurant-ordering:checkout-attempt:v1:<PUBLIC_ORDER_NUMBER>`. Network and
timeout failures, HTTP 429 and 503, invalid-response uncertainty, and redirect
failures preserve the same attempt. A new key is generated only after the
customer explicitly starts a new attempt following a definitive provider
failure: HTTP 502, or terminal `failed` or `expired`. There is no automatic
Checkout retry, Stripe.js integration, card form, Checkout URL persistence, or
guest token in Checkout storage. A validated Checkout URL is opened in the same
tab only for `pending`; terminal responses are rendered locally. `succeeded`
links to the protected status route, while `failed` and `expired` expose the
explicit new-attempt action for the same Order.

The payment-return page says only that the customer returned from the payment
provider and must check order progress. It does not claim that payment
succeeded. The checkout-cancelled page likewise does not infer Payment state or
cancel the Order. Both lead to the protected status screen when the current
normal authenticated owner or this browser's capability can authorize it; exact
demo always requires the capability.

### Fulfilment status polling

Status retrieval calls `GET /api/v1/orders/{public_order_number}`. A guest sends
the `X-Order-Access-Token` capability. An authenticated caller sends canonical
Bearer and also sends the capability when available. A persisted owner works
without it only in normal runtime; exact demo remains capability-only. The UI
presents the six fulfilment states as `Order received`,
`Accepted`, `Preparing`, `Ready`, `Completed`, and `Cancelled`; it does not
display or infer a Payment status.

Polling starts immediately, allows one request in flight, and schedules the
next request only after the current one settles. Normal polling uses 8 seconds.
Transient failures retry after 8, 16, then at most 30 seconds. Polling pauses
while the document is hidden or the browser is offline, resumes immediately
when both visible and online, and stops at `completed`, `cancelled`, a
privacy-preserving HTTP 404, or an invalid response contract. AbortController
cleanup and the current effect generation prevent stale results from replacing
newer state. WebSockets and server-sent events are not used.

### Personal account

`/account` consumes `GET /api/v1/account/orders` with default `limit=50` and
`offset=0`, displays loading, empty, error, responsive table/card, and paginated
states, and links only to `/account/orders/:publicOrderNumber`. Detail consumes
the matching personal endpoint and reuses the same safe
`OrderStatusSummary` presentation as public status without starting polling.
In exact `false + stripe_test`, customer, administrator, and
super-administrator roles all receive only their own Orders; no administrator
bypass exists. In exact `true + demo`, the reserved demo administrator receives
the fixed general 403 before Order-domain SQL for both list and detail. The
pre-activation frontend guard hides `My account` for a confirmed demo session
and renders a static explanatory state for direct account routes without
sending an Account Orders request. This presentation guard does not replace the
backend 403 authorization boundary.

Account transport accepts strict canonical Bearer only. A guest capability has
no account authority. Responses contain no owner ID, customer PII, Payment,
Stripe, cost, or margin data, and unknown, unowned, or cross-user detail shares
one generic 404. A current-session 401 uses generation-safe invalidation; a 503
or network failure keeps the session and offers an explicit retry.

### Shared demo identity customer-order boundary

The committed B4-3B5 boundary implements D-087. It isolates customer Account
Orders, public status, and demo Checkout from the shared demo identity, but does
not promise full isolation across administrative data. Under D-083 and D-084,
Admin Orders, Analytics, and CSV intentionally remain one shared synthetic
workspace over `portfolio_seed` and `portfolio_runtime`, so two people using a
future shared demo JWT may see the same synthetic administrative records. A
capability remains a transferable bearer secret held per current browser tab;
it is not cryptographic proof of a human session.

No public demo JWT or session is issued by this slice. The earlier six-file
isolated PostgreSQL run completed with `256 passed` in 24.11 seconds on bytes
that predated the latest SQL assertions. One later repeat of the same six
complete files on the current bytes completed with `256 passed`, 0 failed, 0
skipped, 0 deselected, native exit code 0, in 25.31 seconds, without filters,
xdist, or retry. Current-byte isolated PostgreSQL acceptance is complete.
Independent post-database review completed without blockers.

One later full local canonical Browser E2E ran the existing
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
standard lifecycle. The development PostgreSQL container remained exited and
host port 5433 remained closed. Protected volume
`restaurant_ordering_analytics_postgres_data` retained its identity, metadata,
and mounts; this is not a claim that its contents were compared bit-for-bit.

The PostgreSQL 256/256 result evidences the demo capability-only boundary. The
local Browser E2E ran in normal `false + stripe_test` and evidences
normal-runtime regression safety; it is not GitHub CI. Final independent review
is complete. B4-3B5 was committed and pushed on `main` at
`dcbbe0c3b8b69ac0759c56ed9b48340c55993e0b`; automatic GitHub Actions push run
`39032664802`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
`Browser E2E` with `success` for that exact SHA. This automatic run remains
distinct from the local PostgreSQL and Browser E2E evidence and closes only
B4-3B5. At that closeout, Stage 22 remained in progress and the B4-2 CLI-on-DB,
final Menu UX, public demo-administrator provisioning and public demo-session
issuance, remaining B4, B5/B6, Render/Neon, production seed, deployment, and
public acceptance remained open.

### Historical Stage 16F visual, responsive, and accessibility direction

The customer UI uses a warm restaurant palette, readable type scale, prominent
server totals, clear availability states, focus-visible controls, semantic
headings and forms, textual status cues, and controls sized for touch. CSS
Modules contain mobile-first responsive rules for menu grids, cart lines,
forms, Checkout, return screens, account pages, and the Order timeline.
Data-driven screens provide applicable loading, empty, error, and success
states. Automated component and build checks pass. The automated browser
environment was unavailable, so the developer/user completed the required
manual local-browser QA. Final verification after Stage 16F FIX2 passed at
375x812, 768x1024, and 1280x800, including keyboard navigation, visible focus,
touch targets, long-email wrapping, home navigation from login/registration,
and protection against color-only status meaning. No manual QA blocker remains.

### Local frontend setup

From the repository root:

```powershell
cd frontend
npm install
npm run dev
```

Vite serves the UI at <http://localhost:5173>. In local development its `/api`
proxy targets `http://127.0.0.1:8000`. `VITE_API_BASE_URL` remains empty for
same-origin paths through that proxy and through the accepted Stage 17 Nginx
runtime. The application does not add or depend on local FastAPI CORS
middleware. Any future cross-origin public API configuration requires a
separately approved deployment and CORS contract.

Frontend verification commands are:

```powershell
npm run test:run
npm run lint
npm run format:check
npm run build
```

`npm run format` writes formatting changes and should be used deliberately.

## Tests and quality checks

Run these commands from the `backend` directory:

```powershell
& .\.venv\Scripts\python.exe -m pytest
& .\.venv\Scripts\python.exe -m ruff check .
& .\.venv\Scripts\python.exe -m black --check .
& .\.venv\Scripts\python.exe -m isort --check-only .
```

## Run the development server

From the `backend` directory, start Uvicorn without auto-reload:

```powershell
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Available endpoints:

- Health: <http://127.0.0.1:8000/health>
- Database readiness: <http://127.0.0.1:8000/ready>
- Public menu: <http://127.0.0.1:8000/api/v1/menu>
- Public menu item: `http://127.0.0.1:8000/api/v1/menu/items/{item_id}`
- Order quote: <http://127.0.0.1:8000/api/v1/orders/quote>
- Order creation: `POST http://127.0.0.1:8000/api/v1/orders`
- User registration: `POST http://127.0.0.1:8000/api/v1/auth/register`
- User login: `POST http://127.0.0.1:8000/api/v1/auth/login`
- Current User: `GET http://127.0.0.1:8000/api/v1/auth/me`
- Personal Order history: `GET http://127.0.0.1:8000/api/v1/account/orders`
- Personal Order detail: `GET http://127.0.0.1:8000/api/v1/account/orders/{public_order_number}`
- Administrator user list: `GET http://127.0.0.1:8000/api/v1/admin/users`
- Administrator role change: `PATCH http://127.0.0.1:8000/api/v1/admin/users/{user_id}/role`
- Public order status: `GET http://127.0.0.1:8000/api/v1/orders/{public_order_number}`
- Provider-selected Checkout: `POST http://127.0.0.1:8000/api/v1/orders/{public_order_number}/checkout-session`
- Stripe webhook: `POST http://127.0.0.1:8000/api/v1/stripe/webhook` (provider-facing and hidden from OpenAPI)
- Swagger UI: <http://127.0.0.1:8000/docs>
- OpenAPI document: <http://127.0.0.1:8000/openapi.json>

## Project documentation

- [Project Context](docs/PROJECT_CONTEXT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Architectural Decisions](docs/DECISIONS.md)
- [Implementation Status](docs/IMPLEMENTATION_STATUS.md)
