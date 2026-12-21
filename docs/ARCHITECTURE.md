# Nordic Hearth System Architecture

## 1. Architectural Goals

The architecture must ensure financial data correctness, secure Stripe
integration, clear separation of responsibilities, and ease of demonstration.
The system remains simple enough for one person to develop and explain during a
job interview.

### 1.1. Public Baseline and Evidence Boundary

The deployed administrator demo passed the Stage 22-D public runner with 14 of
14 checks in report `stage22d-public-20261110t002125z` (SHA-256
`5c02f7d5806cc39f9f85cb3e49d011dc86b3efb66473dbf0bf409f4975e79214`).
Its public frontend is <https://nordic.kamilsarbian.dev>; the external case
study is <https://www.kamilsarbian.dev/projects/nordic-hearth>. This accepted
baseline already includes the database-authoritative ceiling of 100
`portfolio_runtime` Orders, three demo Payments per runtime Order, and an
explicit operator-only reset guarded by the same advisory lock. Public reflow
evidence used 640 CSS pixels rather than literal 200% browser zoom.

The reserved-customer architecture is committed at
`5842268a4bdb991c3289e85565403c89d203db9e`. Its exact `customer` principal,
owned runtime history, capability-only Checkout, default-false session gates,
and persisted historical period remain outside the accepted public administrator
evidence. The reserved customer is not provisioned and its public gate has not
run.

The presentation architecture is committed at
`9be447fc1612d65e5b69f763403c6dee32257382`. The landing carousel uses
responsive `srcset` assets, five-second automatic
progression, clickable keyboard/touch dot controls with active-state semantics,
and page/intersection visibility gating. A manual selection starts a fresh
interval after the selected image is displayed. Reduced motion keeps manual dot
selection without automatic progression or animation, and no Pause/Resume
control remains. A requested image loads and decodes in a layer above the current
scene before an approximately 300 ms crossfade; failed or superseded requests
retain the current scene. The administrator menu sandbox layers memory-only
per-category samples and bounded local JPEG/PNG/WebP `data:` URL previews over
the public menu GET; it has no mutation transport or persistence. In exact
portfolio runtime, Analytics and Exports use NOK as their default query currency
and expose an explicit all-currencies selection. Normal runtime retains the
existing free-form optional currency contract.

An independent read-only exchange-rate adapter fetches the ECB daily XML
reference-rate document through a bounded backend request, validates its dated
EUR-base NOK and PLN rates, and returns only a small authenticated response to
the exact demo administrator. The frontend calculator is approximate display
only: it cannot change analytics/export filters, persisted integer amounts,
CSV content, Orders, Payments, or normal-runtime behavior. Timeout, stale data,
invalid XML, redirect, and upstream failure produce a safe unavailable state.
Public portfolio-demo payments are simulated; normal `stripe_test` remains a
separate provider path.
Canonical Browser E2E run `f3aea9fbe12e6ac3` validated the
pre-documentation-correction manifest SHA-256
`36a20c57321451fdc8c1c762ea6bc08e386ce7b23804b58a892c1686c1726d07`
with native exit code 0, one worker, zero retries, and 38/38 tests passed. The
isolated customer-enabled phase, final database audit, and all phase-specific
secret-safe log audits passed. That result remains evidence for those earlier
tested bytes. After the carousel and ECB corrections, canonical run
`6f1719445d8d58e8` validated the later worktree manifest SHA-256
`c9a3ccc2ff9f83380f9ba8c5ad50912ff1031c7714128c1b6f635a4186539a76`
with native exit code 0, one worker, zero retries, and 38/38 tests passed: 34/34
normal-runtime checks, 3/3 administrator-demo/customer-disabled/anonymous-guest
checks, and 1/1 isolated customer-enabled lifecycle. `setup-portfolio`, the
final database audit, and all phase-specific secret-safe log audits passed.
Renewed independent review closed without P0-P3 findings. The CSP-compatible
menu-preview hotfix is committed at
`b9e3fb4eca1290a369097f8cb2b1459e31b18636`, and the final carousel refinement
is committed at `9be447fc1612d65e5b69f763403c6dee32257382`. Push run `44113190217`
passed all four required jobs. GitHub Actions run `44132315284`, attempt 1,
passed `Backend` with 3,302 tests and 9 skipped, `Migrations`, `Frontend` with
1,311 tests across 46 files, and `Browser E2E` with 39 tests: 35 normal-runtime,
3 administrator-demo/customer-disabled/anonymous-guest, and 1 isolated
customer-enabled. Database and secret-safe log audits passed, as did the
delayed-image scenario that keeps the current scene visible until the next image
decodes. Separately, both Render services are operator-confirmed Live on short
SHA `9be447f`, and the deployed application passed manual laptop/phone
acceptance. The short-SHA observation does not independently establish the full
deployed SHA. That manual evidence is separate from automated public Browser E2E
and is not a WCAG 2.2.2 conformance claim.

## 2. Selected Stack

### Backend

- Python 3.12 as the target version;
- FastAPI;
- Pydantic 2;
- SQLAlchemy 2;
- Alembic;
- PostgreSQL 17;
- pytest;
- Ruff, Black, and isort in accordance with repository rules.

### Frontend

- React 19;
- TypeScript 6;
- Vite 8;
- React Router 7;
- React Context for the cart and canonical application authentication session;
- CSS Modules and shared CSS design tokens;
- native `fetch`, `sessionStorage`, Vitest, and React Testing Library.

The customer, account, and administrator route trees share one canonical
authentication Context. Feature-local rendering and native HTML/CSS remain
sufficient; Zustand and Recharts were not required.

### Integrations and Infrastructure

- provider-selected Stripe Checkout/webhooks in test mode and synchronous
  deterministic portfolio-demo Checkout;
- Docker and Docker Compose for local development and isolated acceptance;
- GitHub Actions CI and a manual, separately gated Neon migration workflow;
- the current portfolio-demo target: Render Static Site Free frontend, Render
  Docker Web Service Free backend, and Neon PostgreSQL Free.

The Stage 20 private-service/GHCR/managed-Render-database/cron target is
historical and superseded by AF1+B1-3 for the portfolio demo. The current
deployment uses the free-tier Render frontend/backend and Neon topology
described above. The false/false rollback was a historical safety boundary; the
later administrator activation passed the public Stage 22-D report recorded in
Section 1.1. Repository configuration alone does not prove later provider
state; exact operational evidence is recorded in the Stage 22 closeout.

## 3. Architecture Style: Modular Monolith

The backend is one application deployed as a single process, but the code is
divided by business capability. Modules communicate within the process and use
a shared PostgreSQL database. Module boundaries prevent accidental mixing of
responsibilities but do not create network boundaries between microservices.

Each module may contain only the elements it needs:

- SQLAlchemy models;
- Pydantic schemas;
- FastAPI routers;
- business logic;
- queries or data-access operations;
- tests.

A separate layer will not be created merely to pass through a single call.
Domain logic remains independent of FastAPI, Stripe, and interface-rendering
details where doing so improves testability.

## 4. Main Backend Modules

| Module              | Responsibility                                                                                |
| ------------------- | --------------------------------------------------------------------------------------------- |
| `core`              | configuration, security, shared errors, and cross-cutting concerns                            |
| `database`          | engine, sessions, model base, and migration integration                                       |
| `auth`              | unified User persistence, bootstrap, registration, sign-in, JWT, and role authorization       |
| `categories`        | categories and their order in the menu                                                        |
| `menu`              | menu items, prices, allergens, activity, and availability                                     |
| `restaurant_tables` | tables and dine-in order validation                                                           |
| `orders`            | quoting, orders, snapshots, public access, `order_status`, and its history                    |
| `payments`          | provider-neutral `Payment` attempts, demo outcomes, Stripe sessions/webhooks, and idempotency |
| `analytics`         | KPI definitions and dashboard aggregations                                                    |
| `reports`           | filtered CSV exports                                                                          |

## 5. Flow Between Components

### 5.1. Menu Retrieval

React calls public FastAPI endpoints. The categories and menu modules read
active records from PostgreSQL. Active but unavailable items remain visible by
default, while an optional availability filter hides them. FastAPI returns
explicit public response schemas without administrative data.

### 5.2. Order and Payment

React submits only product identifiers, quantities, and order-type data.
FastAPI validates the data in PostgreSQL, calculates amounts, and stores the
order and snapshots without creating a `Payment` and without communicating with
Stripe. The response contains the `public_order_number` and, once, the raw
`order_access_token`.

A separate bodyless Checkout endpoint requires the `public_order_number` and
`Idempotency-Key`. Exact `false + stripe_test` authorizes either the matching
canonical owner or the independent `X-Order-Access-Token` capability. Exact
`true + demo` treats the shared demo identity as no owner and requires that
capability. The trusted application provider selects one of two paths; no
request body, header, query value, or browser route can select a provider or
outcome. `stripe_test` accepts only server-owned `live` Orders. The demo first
locking Order SELECT accepts only `portfolio_runtime`; `portfolio_seed` and
`live` Orders cannot enter interactive demo Checkout, and every mismatch fails
closed.

Both paths use the amount and currency persisted on Order and follow the
`Order -> Payment` lock order. The Stripe path surrounds its external call with
short transactions and holds no lock during network I/O. The demo path has no
external I/O: one transaction locks Order and ordered Payments, creates the
logical pending attempt, resolves it terminally, and commits. The same Order
and key pair cannot create another attempt. Stage 9 and Stage 10 remain the
Stripe Checkout/webhook boundaries, Stage 16E provides normal
owner-or-capability access, B3-1 through B3-2B add provenance isolation and
atomic demo Checkout, and B4-3B5 makes demo customer access capability-only
without changing the financial lock order.

### 5.3. Authentication, Administration, and Analytics

The first-super-admin bootstrap flow is `CLI -> email normalization -> password
confirmation and policy validation -> Argon2id hashing -> short database
transaction -> transaction advisory lock -> existing-super-admin check -> User
insert -> commit`. Password and confirmation are read through `getpass`; no
password CLI argument, automatic account, or token is created. Normalization,
password validation, and hashing are application work performed before the
database critical section. The short transaction-level advisory lock serializes
only the race-sensitive check and insert. Customer and admin rows do not block
the first super-admin, while any active or inactive super-admin does. Concurrent
attempts therefore insert exactly one first super-admin.

Canonical registration creates only a customer. Canonical login uses exact User
lookup plus real or dummy Argon2 verification and issues only `user_access`.

The protected-request flow is `strict JWT validation -> current active User
SELECT -> database role check -> endpoint`. `get_current_user` accepts canonical
tokens, `require_admin` permits current `admin` or `super_admin`, and
`require_super_admin` permits only `super_admin`. Every request checks current
database state, so deactivation or a role change takes effect immediately.
Public routes are not globally protected. Operational orders, menu, analytics,
and reports use `require_admin`; role management uses `require_super_admin`.
React presents results but does not define permissions or KPI rules.

### 5.4. Independent Status Lifecycles

Each payment attempt has its own `payment_status`: `pending`, `succeeded`,
`failed`, or `expired`. Transitions are one-way and lead only from `pending` to
one of the terminal states. Retrying payment creates a new attempt record; it
does not change a completed record to `pending`.

The relationship is `Order 1:N Payment`. At most one `pending` attempt and at
most one `succeeded` attempt may exist for an order. A new attempt is allowed
only when neither status exists. PostgreSQL protects the constraints with two
partial unique indexes, while application logic handles conflicts between
concurrent requests. The source of payment confirmation is a related
`Payment(status=succeeded)` record, not an auxiliary value on `Order`.

Order fulfilment uses a separate `order_status`: `created`, `accepted`,
`preparing`, `ready`, `completed`, or `cancelled`. The allowed transition graph
is:

```mermaid
stateDiagram-v2
    [*] --> created
    created --> accepted: Payment(status=succeeded) exists
    created --> cancelled: no Payment(status in [pending, succeeded])
    accepted --> preparing
    preparing --> ready
    ready --> completed
```

There are no backward transitions. `paid` and `pending_payment` are not part of
`order_status`. An `Order` may transition to `cancelled` only when no `Payment`
has status `pending` or `succeeded`. `failed`, `expired`, and the absence of
attempts do not block cancellation. An active `pending` attempt produces a
domain conflict with the provisional name `active_payment_attempt`; the
customer or administrator waits for the attempt to finish.

Checking `Payment` attempts and writing `order_status = cancelled` must be part
of one transactional operation. The logic reads state from the database and
does not trust status values submitted by the frontend. This prevents a race in
which an active Checkout Session ends with a later success webhook.

After successful payment, the order cannot be cancelled in the MVP; the
`accepted -> cancelled` transition does not exist. `order_status = cancelled`
does not change `payment_status`. The MVP does not automatically expire Stripe
sessions during cancellation and does not cancel an order with an active
session. Every `order_status` change is audited in the history. A future
`refund_status` will be a third, independent lifecycle and will allow later
design of paid-order cancellation.

### 5.5. Concurrency Control for Financial Operations

Order cancellation, creation of a new `Payment`, and Stripe webhook handling
serialize critical changes by locking the relevant `Order` record. Each flow:

1. starts a short transaction;
2. locks `Order`, for example with `SELECT ... FOR UPDATE`;
3. reads or locks related `Payment` records in a stable order;
4. checks invariants and idempotency;
5. stores the change;
6. commits the transaction.

The only allowed lock order is `Order -> Payment`. No flow may lock `Payment`
first and then wait for `Order`. Locking and state retrieval happen on the
backend; the frontend does not provide authoritative payment or order state.

Partial unique indexes for one `pending` and one `succeeded` payment per
`Order` remain a mandatory second line of protection. An index conflict is
handled explicitly and cannot result in a second attempt.

For `stripe_test`, a transaction does not include waiting for Stripe. That path
uses a stable idempotency key and at least two short database phases: preparing
the attempt before the call and storing the result after the call. Every phase
that changes `Order` or `Payment` again follows `Order -> Payment` and rechecks
the invariants because state may have changed during the external operation.
The synchronous `demo` path instead completes inside the one transaction
defined in Section 5.30.

Stripe-test same-key requests reuse one durable attempt and the stable Stripe key
`checkout-session:{payment_uuid}`. Concurrent requests with a different key
observe the existing pending attempt and fail without creating another one.
An incomplete pending attempt is eligible for provider replay for less than 23
hours. At or after that conservative cutoff, or after conflicting provider
state is observed, it remains pending for reconciliation; local time alone
never changes it to `expired`. Definitive provider rejection may mark the
attempt `failed`, while an ambiguous result stays `pending`.

### 5.6. Public Order Access

`Order` has a presentational `public_order_number` and a separate
`order_access_token` with at least 256 bits of randomness. The raw token is
returned only when the order is created. The database stores only its SHA-256
hash, and verification compares the calculated hash in constant time.

In exact `false + stripe_test`, public status retrieval requires the number and
authorizes either a current canonical User whose ID matches the persisted owner
or a caller presenting the valid `X-Order-Access-Token`. The capability stays
independently valid for an owned Order. In exact `true + demo`, the shared demo
identity is not an owner principal: status requires the capability and the first
Order SELECT is scoped to `portfolio_runtime`. An unknown number or denied
owner/capability check produces the same generic 404, never an
ownership-revealing public 403. A present invalid Bearer returns 401 before
capability fallback. The response contains only the public number,
`status`, order type, optional table-number snapshot, currency, public
historical item lines, totals, and creation and update timestamps. Stage 9 does
not add `payment_summary` even though Payment persistence now exists.

### 5.7. MVP Analytics

The implemented `backend/app/analytics/` package contains `router.py`,
`service.py`, `schemas.py`, and `__init__.py`. The router owns query validation,
canonical `require_admin` authentication, and transfer of the freshly loaded
User plus trusted application mode and provider. Before any Analytics SQL,
each service entry point resolves one server-owned administrative origin scope.
Exact `true + demo` authorizes only the active reserved ordinary demo
administrator and resolves to `portfolio_seed` plus `portfolio_runtime`; exact
`false + stripe_test` authorizes an active non-reserved administrator or
super-administrator and resolves to the existing all-origin scope. Every other
actor/runtime combination fails closed with the same generic 403. Strict
Pydantic schemas require aware timestamps, expose integer minor-unit values,
and keep currencies separate. The service owns the shared qualified-payment
source and set-based PostgreSQL aggregation; it performs no DML, provider call,
or current-catalog join.

The shared qualified-payment source requires the already resolved origin scope.
It selects only `Payment(status=succeeded)` rows with authoritative non-null
`Payment.succeeded_at` and, when the demo scope is active, constrains the joined
Order to `portfolio_seed` or `portfolio_runtime`. The predicate is part of the
same set-based statement; it adds no preliminary domain read. Migration 0009
backfills the timestamp for historical Stripe successes from the earliest
qualifying transitioned success event and fails closed if the evidence is
missing. StripeEvent remains the Stripe webhook audit/deduplication record, not
the current analytics success-time source. There is no fallback to
`Payment.updated_at`.

The six metrics are collected revenue, succeeded paid-order count, average
order value, product sales, category sales, and dine-in versus takeaway.
Revenue sums qualified `Payment.amount`, order count uses distinct
`Payment.order_id`, and average order value is rounded `ROUND_HALF_UP` per
currency in integer minor units. Product and category breakdowns aggregate
historical `OrderItem` snapshots; categories group by the historical name
because no historical Category UUID exists. Catalog mutations cannot rewrite
these results.

All four endpoints require aware `start` and `end`, filter the half-open
`[start, end)` interval as UTC instants, and return range metadata normalized
to `Europe/Oslo`. An optional strict uppercase three-letter currency filter is
supported. Currencies are never combined and no FX conversion is performed.

Overview and order-type endpoints each execute one set-based aggregate SELECT.
Product and category endpoints execute one set-based aggregate SELECT with
per-currency ranking through PostgreSQL window functions. Thus every endpoint
performs one analytics SELECT after authentication, with no N+1 queries,
Python full-table grouping, Pandas, DML, or Stripe network access.
The fail-closed actor/runtime policy runs before that statement. Provenance
scoping therefore preserves the one-SELECT boundary and adds no DML, N+1 query,
or provider call.

The Stage 13 performance audit used EXPLAIN on isolated PostgreSQL and observed
the expected aggregates, joins, and window operations. Sequential scans on the
tiny test relations are not blocking. Existing indexes are sufficient for the
MVP single-restaurant scale, so no analytics persistence, materialized view,
new index, or migration was introduced by Stage 13. Migration 0007 was added
later by Stage 16D for unified identities. Index tuning is deferred until a
measured production-scale need exists.

Refunds are outside the MVP, so collected revenue is not automatically reduced
by refunds. Refund-adjusted revenue and other extended KPIs remain later work.

### 5.8. Implemented CSV Reports

The implemented `backend/app/reports/` package contains `__init__.py`,
`schemas.py`, `csv_utils.py`, `service.py`, and `router.py`. Schemas define
strict aware-range, uppercase-currency, order-status, and order-type query
contracts and reject unknown parameters. CSV utilities own UTF-8-SIG encoding,
the single BOM, comma/minimal-quoting/CRLF dialect, formula safety, NUL removal,
deterministic filenames, and Europe/Oslo datetime formatting. The service owns
set-based data retrieval and CSV row mapping. The router owns the canonical
`UserBearer` boundary and the CSV HTTP response headers.

The reports service reuses the Analytics service's explicitly scoped qualified
succeeded-Payment source. Product aggregation is also shared: Stage 13 JSON
applies a per-currency top-N rank, while product-sales CSV invokes the same
aggregation without a cutoff. The demo origin predicate therefore reaches all
four Analytics statements plus `product-sales.csv` and `payments.csv` through
one production builder rather than copied caller-side policy. Provider-neutral
succeeded-Payment selection is not duplicated, and reports do not call
Analytics endpoints over HTTP.

The query boundary is one report SELECT after administrator authentication for
each dataset:

- `orders.csv` performs one Order SELECT over the half-open
  `Order.created_at` range, applies the resolved origin predicate directly,
  and orders by creation time and internal ID;
- `product-sales.csv` performs one set-based aggregate SELECT over the same
  scoped qualified-Payment source and historical OrderItem snapshots;
- `payments.csv` performs one scoped qualified-Payment SELECT joined to Order
  for both provenance enforcement and the public order number.

All three paths perform zero DML, make no provider call, avoid N+1 queries, and
create no local CSV file. The response is generated completely in memory. This
has no silent truncation and is acceptable for the current single-restaurant
MVP scale; streaming and background exports remain deferred until measured
volume justifies them.

The Stage 14B-3 performance audit ran EXPLAIN for all three statements on
isolated PostgreSQL. The plans had no blocking issue, existing indexes were
sufficient for current scale, and sequential scans on tiny relations were not
a concern. Stage 14 introduced no index or migration; migration 0007 was added
later by Stage 16D. Future indexing, streaming, or background processing remains
measurement-driven rather than an unverified enterprise-scale claim.

### 5.9. Menu, Order, and Administrator Data Model

```mermaid
erDiagram
    CATEGORIES ||--o{ MENU_ITEMS : contains
    RESTAURANT_TABLES o|--o{ ORDERS : serves
    USERS o|--o{ ORDERS : optionally_owns
    ORDERS ||--|{ ORDER_ITEMS : contains
    MENU_ITEMS ||--o{ ORDER_ITEMS : snapshots
    ORDERS ||--|{ ORDER_STATUS_HISTORY : records
    ORDERS ||--o{ PAYMENTS : attempts
    PAYMENTS o|--o{ STRIPE_EVENTS : correlates

    USERS {
        uuid id PK
        varchar email UK
        text password_hash
        varchar role
        boolean is_active
        timestamptz created_at
        timestamptz updated_at
    }

    CATEGORIES {
        uuid id PK
        varchar name
        text description
        int display_order
        boolean is_active
        timestamptz created_at
        timestamptz updated_at
    }

    MENU_ITEMS {
        uuid id PK
        uuid category_id FK
        varchar name
        text description
        varchar image_url
        int price_amount
        int cost_amount
        varchar currency
        text_array allergens
        int display_order
        boolean is_active
        boolean is_available
        timestamptz created_at
        timestamptz updated_at
    }

    RESTAURANT_TABLES {
        uuid id PK
        int number UK
        boolean is_active
        timestamptz created_at
        timestamptz updated_at
    }

    ORDERS {
        uuid id PK
        varchar public_order_number UK
        varchar order_access_token_hash UK
        uuid customer_user_id FK
        varchar data_origin
        varchar order_type
        uuid table_id FK
        int table_number_snapshot
        varchar status
        varchar currency
        bigint subtotal_amount
        bigint total_amount
        timestamptz created_at
        timestamptz updated_at
    }

    ORDER_ITEMS {
        uuid id PK
        uuid order_id FK
        uuid menu_item_id FK
        int position
        varchar category_name_snapshot
        varchar name_snapshot
        int quantity
        int unit_price_amount
        int unit_cost_amount
        int tax_rate_bps_snapshot
        bigint discount_amount_snapshot
        bigint line_total_amount
    }

    ORDER_STATUS_HISTORY {
        uuid id PK
        uuid order_id FK
        int sequence
        varchar previous_status
        varchar new_status
        timestamptz changed_at
    }

    PAYMENTS {
        uuid id PK
        uuid order_id FK
        varchar provider
        varchar status
        bigint amount
        varchar currency
        uuid request_idempotency_key UK
        varchar provider_idempotency_key
        varchar provider_session_id
        text provider_checkout_url
        timestamptz provider_checkout_expires_at
        timestamptz succeeded_at
        timestamptz created_at
        timestamptz updated_at
    }

    STRIPE_EVENTS {
        uuid id PK
        varchar stripe_event_id UK
        varchar event_type
        boolean livemode
        timestamptz stripe_created_at
        varchar stripe_checkout_session_id
        uuid payment_id FK
        varchar processing_result
        timestamptz created_at
    }
```

Category and MenuItem identifiers are UUIDs generated by the application.
`cost_amount` is nullable because an unknown cost differs from a known zero
cost. `text_array` in the diagram represents PostgreSQL `TEXT[]`, tracked by
SQLAlchemy `MutableList`. All monetary values use integer minor units.

The relationship uses `ON DELETE RESTRICT`, `passive_deletes="all"`, and no ORM
delete cascade. Names remain stored as provided, while functional indexes apply
`lower(btrim(name))` to enforce case-insensitive and trim-insensitive
uniqueness. `is_active` controls long-term visibility; MenuItem
`is_available` independently represents temporary sellability, so an active
item may remain visible while unavailable.

Stage 8 adds RestaurantTable, Order, OrderItem, and OrderStatusHistory. A
takeaway order has no table relationship or table snapshot. A dine-in order
references one RestaurantTable and stores its number independently as a
historical snapshot. Table and Order-aggregate foreign keys use
`ON DELETE RESTRICT`, and ORM aggregate relationships use no delete or
delete-orphan cascade. Stage 16E's ownership foreign key is the deliberate
exception: nullable `orders.customer_user_id` references `users.id` with
`ON DELETE SET NULL`, so a future User deletion can preserve the complete Order
history. No User-delete API currently exists, and there is intentionally no
User-to-Order ORM ownership relationship.

Migration `0008_add_order_ownership`, whose parent is
`0007_unify_user_auth_roles`, adds ownership with no default, data rewrite, or
backfill. Historical Orders remain NULL and there is no fake guest User, guest
role, or retroactive claim. The one non-unique
`ix_orders_customer_user_created_at_id` index covers
`(customer_user_id, created_at, id)`. It supports owner filtering and backward
index traversal for deterministic `created_at DESC, id DESC` account history;
there is no redundant `customer_user_id`-only index.

OrderItem deliberately denormalizes category name, item name, quantity, unit
price, nullable unit cost, tax-rate placeholder, discount placeholder, and line
total. The Order stores currency, subtotal, and total. Derived totals use
`BIGINT`; Stage 8 stores no tax calculation and no discount calculation.
Historical snapshots are not changed by later MenuItem, Category, or
RestaurantTable updates.

Historically, Stage 9 added `Payment` as one persisted Checkout attempt in the
`Order 1:N Payment` relationship. The Order foreign key uses
`ON DELETE RESTRICT`; the ORM has `passive_deletes="all"` and no delete or
delete-orphan cascade. `UNIQUE(order_id, request_idempotency_key)` scopes
request replay to one Order, while Stripe idempotency keys and non-null Checkout
Session IDs are globally unique. Partial unique indexes enforce at most one
`pending` and one `succeeded` attempt per Order. The non-unique
`(order_id, created_at, id)` index gives deterministic payment history access.
Checkout fields are either all null or all populated, amount is positive, and
currency is exactly three uppercase ASCII letters. These Stripe-specific
column names describe the original Stage 9 design, not the current schema.

Migration `0009_add_portfolio_demo_origin_and_payment_provider` extended the
model before the later B3 demo endpoint implementation. Order
`data_origin` is exactly `live`, `portfolio_seed`, or `portfolio_runtime`
and defaults to `live`. It is internal, server-owned provenance metadata:
the public `OrderCreateRequest` excludes it and rejects unknown fields.
Only server-side seed/demo flows may assign the other values; B2's explicit
local seed assigns `portfolio_seed`, while the trusted demo runtime assigns
`portfolio_runtime`. Exact mode/provider pairing is validated fail-closed. An
ordinary caller cannot select its data class.
Payment `provider` is exactly `stripe_test` or `demo`. Former
Stripe-specific Payment idempotency, session, URL, and expiry columns are
renamed to `provider_idempotency_key`,
`provider_session_id`, `provider_checkout_url`, and
`provider_checkout_expires_at`. Provider-aware unique constraints protect
idempotency and non-null session IDs; Checkout fields are pairwise null or
populated. `Payment.succeeded_at` is required for succeeded status and absent
otherwise. Existing Payments backfill as `stripe_test`; historical succeeded
Payments derive their timestamp from the earliest authoritative transitioned
Stripe success event or abort migration. The Stripe webhook cannot transition
a `demo` Payment and writes success status and timestamp atomically.

Stage 10 adds StripeEvent as a durable receipt for one in-scope provider event.
The globally unique `stripe_event_id` makes redelivery idempotent across process
restarts. `payment_id` is nullable so an authentic event with unknown or
malformed correlation can still be retained for reconciliation; when present,
its Payment foreign key uses `ON DELETE RESTRICT`. Check constraints limit event
types and processing results and reject blank event and Checkout Session IDs.
The `(payment_id, stripe_created_at, id)` and
`(stripe_checkout_session_id, stripe_created_at, id)` indexes support ordered
history access.

Stage 11 originally adds `admin_users`; Stage 16D migration 0007 evolves it into
the unified `users` table. A User has an application-generated UUID, unique
normalized lowercase email, nonblank Argon2id hash, active flag, aware
timestamps, and exactly one constrained role: `customer`, `admin`, or
`super_admin`. The role is a `VARCHAR`, is non-null, has a database `CHECK`, and
has no server default. There is no Role table, join table, token version, reset,
MFA, plaintext password, or relationship to guest orders. The temporary
`AdminUser` Python import alias used during the identity migration was removed
by Stage 16G; runtime code uses `User` only.

### 5.10. Local Demonstration Seed

The seed has an immutable, typed data layer containing fixed UUIDs and a
transactional runner that performs normalized-name preflight checks followed by
conditional PostgreSQL primary-key upserts. One transaction contains every
preflight and write. Seed ownership is limited to the approved fixed UUIDs;
unrelated records are never deleted, replaced, or claimed by name.

The explicit `python -m app.seed` CLI is a local-only integration boundary. It
validates the exact development database allowlist before creating an Engine.
Imports have no side effects, and the seed has no application startup,
migration, Docker Compose, CI, deployment, or other automatic hook. Conditional
`IS DISTINCT FROM` updates restore canonical values while preserving
`created_at` and avoiding an `updated_at` change for a no-op rerun.

### 5.11. Implemented Public Menu API

The FastAPI application is created through an injectable app factory. Its
lifespan creates one synchronous SQLAlchemy Engine and session factory for a
normal application run, stores the factory in application state, and disposes
the owned Engine at shutdown. Tests may inject a session factory whose Engine
lifecycle remains owned by the fixtures. Importing the application does not
connect, query, migrate, or seed.

A request dependency creates and closes one synchronous Session without an
automatic commit. The public menu router is mounted at `/api/v1/menu` and uses
five strict Pydantic response schemas. The schemas are populated explicitly;
ORM entities are not serialized, so `cost_amount`, timestamps, internal
activity state, and raw product category identifiers cannot leak into the
contract.

The read-only query layer uses two column-level SELECT statements for a
non-empty menu: one for active categories and one for active items. If no
active category exists, only the category SELECT runs. Item details use one
column-level SELECT with a Category join. This avoids lazy loading and N+1
access while keeping database work independent of FastAPI.

The default list and detail view include active but unavailable items with
`is_available=false`; `available_only=true` removes unavailable items from the
list. Inactive categories, their items, inactive items, and categories without
visible items are omitted. Categories and items are ordered by
`display_order`, then UUID. This read path does not change the Stage 4 ERD.

### 5.12. Implemented Order Quoting

The `orders` package retains a separate public quote use case with request and
response schemas, a FastAPI-independent quoting layer, and the
`/api/v1/orders/quote` route. Quote remains transient even though the package
now also contains persistent Stage 8 order models and creation logic.

The request accepts only unique menu item identifiers and quantities. The
quoting layer executes one explicit column-level SELECT joining `MenuItem` and
`Category`, then validates item activity, category activity, and availability
in request order. Mixed currency is checked only after all item-level
validation succeeds. The response preserves request order.

All price calculations use Python integers and minor units. Names, unit prices,
and currency come from the database. The quote is a transient point-in-time
snapshot with no identifier, timestamp, expiry, persistence, or reservation.
The operation executes zero writes and does not alter the Stage 4 ERD.

The router maps missing and non-public items to 404, unavailable items to 409,
mixed currencies to a distinct 409 detail, and request validation to the
standard 422 response. Order creation ignores previous quote responses,
re-reads all authoritative menu state, and creates durable snapshots only when
an Order is persisted.

### 5.13. Implemented Order Creation and Public Status

`create_order()` owns one short synchronous `Session.begin()` transaction. It
revalidates server-authoritative MenuItem and Category activity, availability,
names, prices, costs, and currency. Requests contain only order type, optional
table number, identifiers, and quantities. The transaction writes one Order,
ordered OrderItem snapshots, and the initial `created` history entry, then
builds the public response after commit. Any validation or persistence failure
rolls back the complete aggregate.

Dine-in creation locks and validates RestaurantTable with `FOR SHARE` before
locking MenuItem and Category rows. Menu rows are locked in deterministic
MenuItem UUID order. Takeaway performs one locked SELECT; dine-in performs the
table SELECT followed by the menu/category SELECT. Shared locks permit
concurrent independent creations while blocking conflicting source updates or
deletes until the creation transaction ends.

Optional canonical authentication is resolved after the creation limiter. An
absent Authorization header enters the guest path without requiring the auth
service or a User query. A valid `user_access` reloads the current active User;
any present malformed, invalid, legacy, inactive, or missing-User credential
returns 401 rather than falling back to guest. Auth configuration or User-query
failure returns a safe 503. A mandatory policy then combines that canonical
User with trusted app-scoped mode and provider. Actor or runtime drift returns
a fixed 403 before Menu, RestaurantTable, or Order SQL.

The trusted `customer_user_id` or NULL is written in the initial Order
constructor inside the same aggregate transaction, not through a follow-up
UPDATE. Exact normal runtime preserves owned creation for every active
non-reserved User and NULL for guests. Exact demo stores NULL for both an
anonymous guest and the exact demo administrator and assigns
`portfolio_runtime`. The public request cannot supply an owner, and current
public/account routes cannot mutate or claim ownership. The creation response
contains the one-time raw guest capability and a presentational public number
for every Order; only the SHA-256 capability hash is persisted. Public status
reads explicit columns, applies normal owner-or-capability or demo
capability-only authorization before reading items, executes no writes, and
exposes no owner, internal Order UUID, OrderItem ID, cost, token hash, Payment,
or Stripe field.

The app-scoped fixed-window limiter allows 10 creation attempts per 60 seconds
for each direct `request.client.host`. It is thread-safe, per process, resets on
restart, has an injectable monotonic clock, and returns a positive
`Retry-After`. Forwarded headers are intentionally ignored until a trusted
proxy configuration exists. Stage 8 has no creation idempotency: each valid
POST creates a distinct Order.

The pure cancellation policy allows only an Order in `created` without a
blocking payment to be cancelled. Stage 9 verifies D-016 against persisted
Payment rows and verifies the D-017 `Order -> Payment` lock protocol through
PostgreSQL integration and concurrency tests. The administrative cancellation
command itself remains part of the later operational API stage.

### 5.14. Implemented Stripe Test Checkout

The `payments` module separates persistence, pure status policy, strict public
schemas, the Stripe adapter, orchestration, and the FastAPI transport. The
official Stripe Python SDK is constrained to `stripe>=15.4.0,<16`. An
app-scoped `StripeClient` holds its own secret instead of mutating a global SDK
key, and automated tests inject a narrow fake client that performs no network
request.

`POST /api/v1/orders/{public_order_number}/checkout-session` has no request
body. In exact normal runtime it requires a canonical lowercase hyphenated
UUIDv4 `Idempotency-Key` and authorizes the matching canonical owner or a valid
independent `X-Order-Access-Token`. The server owns amount and currency and creates one
hosted `mode=payment` line item. Safe metadata contains only internal Order and
Payment identifiers and the public order number; it contains no guest token.
Redirect templates accept an absolute HTTP(S) URL with at most the approved
`{public_order_number}` placeholder.

The exact transport and financial ordering is request/idempotency validation,
rate limiting, optional canonical User resolution, a short transaction,
`Order SELECT ... FOR UPDATE`, owner-or-capability authorization, and only then
the existing Payment query/lock/mutation. User resolution uses a separate short
session and takes no User lock, so it introduces no `User -> Order` lock edge.
Denied access performs no Payment query or mutation, provider call, or persisted
idempotency work. Phase 1 then rejects a non-`created` fulfilment state or
returns, selects, or creates the durable attempt. The Stripe call occurs only
after commit, with no database transaction or row lock. Short post-provider
transactions again lock `Order -> Payment`, recheck invariants, and store or
reconcile the result without overwriting conflicting state.

The endpoint returns 201 for a newly persisted attempt and 200 for an
idempotent replay. Its shared four-field response exposes a validated URL and
aware expiry only while status is `pending`; every terminal response uses null
URL and expiry. Stable errors cover authentication 401, access 404, state 409,
invalid-key 422,
rate-limit 429 with `Retry-After`, definitive-provider 502, and local,
ambiguous, or reconciliation 503 outcomes. The independent app-scoped checkout
limiter permits 10 attempts per 60 seconds per direct peer host before any SQL.
Checkout URLs are sensitive and must not be logged. The public response exposes
no internal IDs, Stripe Session ID, idempotency key, guest credential, or token
hash.

Stage 9 creates `pending` and may persist `failed`. Stage 10 now verifies
webhooks and owns provider-confirmed `succeeded`, `failed`, and `expired`
transitions. If a webhook succeeds after the provider call but before Checkout
Phase 3, Phase 3 may fill the complete all-null provider session tuple for that
exact already-succeeded Payment without regressing its status. The same fill is
forbidden after `failed` or `expired`.

### 5.15. Implemented Stripe Webhook

`POST /api/v1/stripe/webhook` is a provider-facing asynchronous route hidden
from OpenAPI. It reads `request.body()` exactly once and passes the unchanged
bytes and `Stripe-Signature` header to `StripeWebhookVerifier`. The adapter uses
the official Stripe SDK with a 300-second default tolerance and returns either
minimal immutable Checkout facts or an ignored out-of-scope event. It performs
no provider network request.

For an in-scope event, the webhook service parses internal metadata and starts a
short transaction. A known correlation locks Order first, then all related
Payments with `FOR UPDATE` ordered by `created_at, id`. It rechecks event-ID
idempotency, validates Payment ID, Order ID, public number, Checkout Session ID,
mode, amount, and currency, then inserts the StripeEvent receipt atomically with
any Payment transition. Unknown correlation uses a short PostgreSQL
`INSERT ... ON CONFLICT DO NOTHING` transaction and stores a nullable-Payment
reconciliation receipt without inventing a Payment.

Completed paid and asynchronous-success events may transition pending to
`succeeded`; asynchronous failure may transition it to `failed`; an unpaid
expired session may transition it to `expired`. Completed unpaid remains
pending with `awaiting_async_payment`. The first terminal result wins, so later
contradictory events are durably receipted as `reconciliation_required` without
changing Payment. Signed out-of-scope events are acknowledged without a
receipt, while sequential and concurrent duplicates converge on one receipt.

The shared `Order -> Payment` lock order is also used by Checkout and the future
cancellation transaction. PostgreSQL concurrency tests cover duplicate races,
opposing terminal events, webhook-before-Checkout-Phase-3, and webhook versus
future cancellation without deadlocks.

### 5.16. Implemented Unified Authentication and Role Authorization

pwdlib uses Argon2id with memory cost 19456 KiB, time cost 2, parallelism 1,
and a library-generated salt. Bootstrap accepts 15 through 128 Unicode code
points without trimming or composition rules. Login accepts 1 through 128 code
points and performs one process-local, lazily generated dummy verification when
the normalized identity is absent. No static dummy credential or hash exists.

The token service uses only HS256 and requires at least 32 UTF-8 bytes of key
material. Tokens contain exactly `sub`, `type`, `iat`, `exp`, `iss`, and `aud`;
the subject is a canonical User UUID. `user_access` is the only runtime token
family, and `UserBearer` is the only OpenAPI bearer security scheme. No token
contains role authority. The default lifetime is 30 minutes and configuration
permits 1 through 60 minutes. There is no refresh, revocation, backend logout,
password reset/change, or MFA.

`POST /api/v1/auth/register`, `POST /api/v1/auth/login`, and
`GET /api/v1/auth/me` are the canonical contracts. Registration always creates
an active customer and rejects privilege fields. The former
`POST /api/v1/admin/auth/login` and `GET /api/v1/admin/auth/me` compatibility
routes are intentionally not mounted and return 404. Canonical login uses an
app-scoped fixed-window limiter allowing five attempts per 60 seconds for each
direct peer. Registration has a separate limiter. Both ignore
`X-Forwarded-For`.

Every protected auth request reloads the current User, role, and active state
from PostgreSQL. Missing, malformed, expired, or otherwise invalid tokens and
missing or inactive identities share a Bearer-challenged 401; an authenticated
identity with an insufficient role returns 403. The auth service is optional at
general startup when no JWT secret is configured, but protected auth operations
then return 503. The Stripe webhook remains hidden.

Runtime authentication configuration uses only `AUTH_JWT_SECRET` and
`AUTH_ACCESS_TOKEN_EXPIRE_MINUTES`; no legacy authentication configuration alias
is read.

### 5.17. Implemented Administrator Operational API

Stage 12 keeps HTTP, validation, and database responsibilities separated. The
orders module uses `admin_router.py`, `admin_schemas.py`, and
`admin_service.py`; the menu module uses the corresponding `admin_*` files.
Routers apply `require_admin` and map stable HTTP errors. Services contain no
FastAPI or JWT logic and return strict detached response schemas.

Administrator order reads use one count and one deterministic page query for
the list, while detail reads the Order, immutable OrderItem snapshots, ordered
history, and ordered Payment summaries without N+1 loading. The summary omits
StripeEvent data, Checkout URLs, Session IDs, idempotency keys, and guest access
material.

Status mutation starts a short transaction and locks the Order with
`FOR UPDATE`. The transition graph is checked before payment reads.
Payment-sensitive acceptance and cancellation then lock related Payments in
`created_at, id` order, preserving the shared `Order -> Payment` protocol.
Acceptance requires a succeeded attempt. Cancellation preserves D-016: pending
and succeeded attempts block it, while failed, expired, or absent attempts do
not. The Order status update and exactly one history insert commit atomically;
the Order lock serializes the next history sequence. No Stripe provider call is
made while these locks are held, and Stage 12 adds no actor field.

In exact `false + stripe_test`, administrator Menu lists use one count and one
deterministic page query and include inactive resources. The committed B4-3B3
slice places a fail-closed read boundary before those queries. Both
administrative Menu GET routes receive the canonical current User and trusted
application mode and provider as mandatory service inputs. Category and
MenuItem have no durable provenance field, and fixed seed UUIDs are not an
authorization boundary. Exact `true + demo` therefore returns the same generic
403 before any Category or MenuItem session operation, including for the exact
demo administrator. Missing or inconsistent runtime, actor drift, and either
reserved identifier outside the exact demo runtime also fail closed. This adds
no model, migration, seed, response-schema, public Menu, or mutation change.

Create and PATCH operations use short transactions; PATCH locks its target row
with `FOR UPDATE`. PostgreSQL normalized unique indexes remain the final arbiter
for global category names and category-scoped menu-item names. Known uniqueness
violations alone become 409 conflicts. Category and item changes are soft:
there is no DELETE, item activity and availability remain independent, category
deactivation does not rewrite child flags, and historical OrderItem snapshots
remain unchanged. The separate public menu router stays unauthenticated and
retains its existing visibility rules.

The frontend deliberately has no B4-3B3 capability branch. The administrator
home keeps independent Orders and Analytics results while Menu uses its
existing partial-error state; `/admin/menu` renders generic category and item
failure/retry states and does not hide every ineffective action. This is not
the final public-demo experience. Dedicated safe handling remains required
before public demo-session issuance. One later full run of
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

Stage 12 changes no SQLAlchemy model and requires no migration after
`0006_create_admin_user_model`. RestaurantTable administration, refunds,
StripeEvent diagnostics, a generic audit log, and analytics remain outside this
operational API.

### 5.18. Implemented Administrator Frontend Runtime

The administrator frontend is grouped around explicit trust and feature
boundaries:

```text
frontend/src/
|-- api/adminApi.ts
|-- components/admin/
|-- features/auth/
|-- features/admin-orders/
|-- features/admin-menu/
|-- features/admin-analytics/
|-- features/admin-exports/
|-- features/admin-users/
`-- routes/adminRoutes.tsx
```

`adminApi.ts` owns one canonical `/api/v1/admin/...` validator, Bearer-header
creation, timeout/abort classification, and shared execution for JSON and Blob
responses. Feature modules use native `fetch` only through this transport and
strict feature-local parsers or request builders. There is no global Bearer
interceptor. `adminApi` cannot attach Bearer outside its administrator
allowlist; account and mixed-Order transports use separate explicit allowlists
and may receive the same canonical session for any authenticated role.

The application-wide `AuthContext` keeps the current opaque canonical token in
memory and uses the exact versioned `restaurant-ordering:auth:v1`
`sessionStorage` record containing only `version` and `accessToken`. A storage
failure leaves a newly authenticated current-tab session usable in memory. The
legacy `restaurant-ordering:admin-auth:v1` record is a one-time migration or
cleanup input, not a second live session. Canonical `/api/v1/auth/me` validation
must succeed before `AdminShell` renders; a current-session 401 clears that
session, while network or 503 validation failure preserves it behind explicit
retry. The app never uses `localStorage`, and no token enters a URL, Router
state, DOM node, or log. Frontend logout clears this state because the backend
has no logout endpoint.

Order list/detail views remain read-only except for explicit detail actions
derived from the current status. Mutation requires inline confirmation and
allows one PATCH in flight. The client performs no optimistic update and creates
no history or Payment representation. Success is followed by authoritative GET
refetch. PATCH success followed by GET failure is distinguished from a failed
PATCH; network, timeout, uncertain server failure, and unresolved 409 outcomes
activate a refresh gate before another action.

Menu administration uses GET/POST/PATCH only. PATCH bodies contain changed
fields only, and no optimistic mutation is applied. An ambiguous result requires
Refresh before resubmission. Administrator forms are NOK-only at fixed scale
two and accept exact major-unit decimal strings; string/BigInt conversion
preserves the API's integer minor-unit contract without floating-point parsing
or silent rounding. Inactive categories returned by the backend remain
operationally selectable for item reassignment, and catalog changes never
rewrite historical OrderItem snapshots.

The shared reporting date helper accepts only date values, computes
Europe/Oslo local midnight with an explicit offset, and converts the selected
inclusive end date to the next local midnight for an aware half-open
`[start, end)` query. It is DST-tested and independent of the host local time
zone; `datetime-local` is not used. Analytics starts four requests in parallel
under one generation AbortController, ignores stale generations, preserves
section-level partial results, and performs no polling or automatic retry.
Draft filters remain distinct from the last successfully applied filters. A
failed Apply preserves both the previous valid data and its applied context.
Currency groups remain isolated and are never combined or converted.

CSV exports use GET-only `adminRequestBlob`, sharing the JSON transport's path
and Bearer boundary with a 30-second timeout. The export layer validates a
case-insensitive `text/csv` media type but leaves Blob bytes unparsed. The
download helper accepts only a short quoted ASCII `.csv` filename or uses a
fixed report fallback, clicks one temporary link, and always removes the link
and revokes the object URL. No Blob or object URL is persisted.

`/admin/users` is a separately guarded `super_admin` route over safe paginated
GET and ordinary-role PATCH contracts. Customer rows expose Promote to admin;
admin rows expose Demote to customer; super-admin rows are read-only. Every
action requires confirmation, allows one PATCH in flight, performs no optimistic
update, and is followed by an authoritative list GET. An ambiguous mutation
outcome establishes a generation barrier, aborts or ignores any older list
request, and locks mutation and pagination until an explicit reconciliation GET
succeeds. A captured-session 401 is generation-safe; 403 refreshes canonical
`/auth/me` state before role guards choose `/account`, `/admin`, or continued
super-administrator access.

### 5.19. Implemented Customer Frontend Runtime

Stage 15 established the guest Order flow. Stage 16F preserves it while adding
`landing`, canonical `auth`, and personal `account` features to the same React
and TypeScript application. The customer feature directories are `landing`,
`auth`, `menu`, `cart`, `checkout`, `order-status`, and `account`; administrator
features share the same authentication provider. `src/api` owns transport and
strict runtime response validation, `src/components` owns genuinely shared
shell and notice components, `src/routes` owns the unified route table, and
`src/styles` owns global tokens and base rules.

The browser is not a pricing or lifecycle authority. It sends item identifiers,
quantities, order type, and an optional dine-in table number; FastAPI supplies
menu facts, validates the current quote and order, owns all money, and owns
Order and Payment state. The public guest credential is returned once by order
creation and sent only in `X-Order-Access-Token`. It is never part of a URL,
rendered DOM, or log.

Browser persistence is limited to `sessionStorage` with these exact versioned
keys:

- `restaurant-ordering:auth:v1`;
- `restaurant-ordering:cart:v1`;
- `restaurant-ordering:order-access:v1:<PUBLIC_ORDER_NUMBER>`;
- `restaurant-ordering:checkout-attempt:v1:<PUBLIC_ORDER_NUMBER>`.

The auth record contains only version and the opaque `user_access`; the legacy
administrator-auth key is accepted only as a one-time migration candidate. The
cart record contains only menu-item identifiers and quantities. The Order
access record contains the independent capability for the current session. The
Checkout record contains the public order number and canonical UUIDv4
idempotency key, but no capability, Checkout URL, Stripe identifier, or Payment
identifier. The app never uses `localStorage`. Malformed persisted records are
discarded; storage failures such as `SecurityError` leave the current in-memory
flow usable where an in-memory value already exists.

The API layer accepts only paths below `/api/` and classifies failures as
`http`, `network`, `timeout`, `aborted`, or `invalid-response`. Feature layers
map those transport facts to safe customer messages; raw backend details are
not rendered. Quote changes use a 400 ms debounce plus AbortController cleanup.
Order creation is never automatically retried after an ambiguous outcome.
Checkout preserves its idempotency key for network, timeout, 429, 503, and
redirect failures. It replaces the key only through explicit customer action
after a definitive Stripe HTTP 502 or a terminal demo `failed` or `expired`
response.

Menu and quote requests remain anonymous. In exact `false + stripe_test`, Order
creation captures the current authentication generation: an unauthenticated
request sends no Bearer and remains unowned, while an authenticated request
sends canonical Bearer and becomes owned in the backend transaction. In exact
`true + demo`, both the anonymous guest and exact demo administrator create
unowned `portfolio_runtime` Orders. Every successful creation keeps the
independently returned capability. Checkout and status send Bearer for an
authenticated session plus the capability when it is available; normal
ownership works without capability, while exact demo always requires the
capability. Checking or temporarily unavailable authentication blocks these
actions rather than silently selecting guest mode. An
authenticated 401 invalidates only the captured session and is never retried
anonymously. Stripe redirect navigation carries no application auth header.

Owner-or-capability fulfilment polling performs one request at a time. It requests immediately,
schedules the next normal request 8 seconds after settlement, and uses bounded
8, 16, and 30 second delays after transient failures. It pauses when the page
is hidden or offline, resumes immediately only when visible and online, and
stops for `completed`, `cancelled`, privacy-preserving 404, or an invalid
response contract. AbortController cleanup and the active effect generation
prevent stale updates. Stage 15 uses no WebSocket or server-sent event channel.

During local development the network path is `Browser -> Vite :5173 -> /api
proxy -> FastAPI 127.0.0.1:8000`. The default `VITE_API_BASE_URL` is empty, so
requests remain same-origin through the Vite proxy and no local CORS middleware
is required. The production runtime contract already enforces credential-free
CORS for one configured exact HTTPS application origin. The concrete live-origin
value, HTTPS ingress, and deployed-behavior verification remain deferred to a
later deployment stage.

### 5.20. Unified Identity, Order Ownership, and Account Privacy Boundary

Stage 16D implements one minimal registered identity:

```text
User
- id: UUID
- email: normalized unique email
- password_hash: Argon2id hash
- role: customer | admin | super_admin
- is_active: boolean
- created_at: aware UTC timestamp
- updated_at: aware UTC timestamp
```

`role` is a Python `StrEnum` represented by a non-null `VARCHAR` column, with no
server default and with a database `CHECK` constraint. It is one mutually
exclusive role, so there is no Role table, role join table, or multi-role RBAC
layer. An anonymous `guest` is neither a User nor a role. Public registration
creates only `customer`; no request field can select `admin` or `super_admin`.

JWT access tokens identify a User. PostgreSQL is authoritative for current role
and `is_active` on every protected request. Implemented dependencies are:

- `get_current_user` accepts canonical `user_access` only for any active User;
- `require_admin` accepts canonical `user_access`, reloads the User, and permits
  `admin` or `super_admin`;
- `require_super_admin` uses the same current-User authority and permits only
  `super_admin` for role management;
- no Bearer requirement for anonymous guest ordering.

An invalid, missing, inactive, or deleted identity returns 401; a valid identity
with insufficient role returns 403 on role-protected administrator routes.
Stage 16E public Order routes instead use optional canonical authentication:

- a completely absent Authorization header selects the guest path before auth
  service or User database lookup;
- a present valid canonical `user_access` resolves the current active User;
- a present malformed, invalid, noncanonical, inactive, or missing-User
  credential returns 401 with no silent guest fallback;
- auth configuration or User lookup failure returns a safe 503;
- creation and Checkout run their existing rate limiters before optional User
  resolution.

The implemented browser transports preserve explicit trust boundaries:

- `publicApi` sends no Bearer token;
- `authenticatedApi` sends Bearer only to an explicit account-route allowlist;
- `customerApi` sends optional Bearer only for mixed-auth Order creation,
  status, and Checkout contracts;
- `adminApi` may send Bearer only to `/api/v1/admin/...`;
- no global interceptor may attach the account token to arbitrary requests.

Guest Checkout and public status continue to use `X-Order-Access-Token`.
Ownership and capability are independent in exact normal runtime: public status
and Stripe Checkout permit access when `current_user_id` matches the non-NULL
persisted `customer_user_id` or the capability verifies in constant time. In
exact demo the policy supplies no effective owner, and status and demo Checkout
require the capability even with the shared demo JWT. Their first Order SELECT
includes `portfolio_runtime`; live, seed, missing, and missing-or-wrong-token
cases return the same 404 before child or Payment reads. There is no role-based
public bypass.

The ownership extension is nullable
`Order.customer_user_id -> User.id` with `ON DELETE SET NULL`, no default,
backfill, or ORM relationship. Anonymous Orders store NULL; creation writes a
trusted current User ID, when any, in the initial aggregate transaction. Every
Order still gets an independent raw-once capability whose hash is persisted.
No client field, public response, or current route can set, mutate, or
retroactively claim ownership. A future User deletion may null ownership while
preserving the Order; no User-delete API currently exists.

Migration `0007_unify_user_auth_roles` renames and evolves `admin_users` into
`users`, preserving UUID, normalized email, password hash, active state, and
timestamps. It adds the constrained role column and maps exactly one historical
administrator to `super_admin`. Zero rows are valid for later bootstrap; more
than one makes the migration fail atomically. Downgrade is guarded against
discarding customer data. Migration validation uses only the disposable exact
test database on the project PostgreSQL listener at 5433; it does not mutate the
development database or host PostgreSQL at 5432.
Migration `0008_add_order_ownership` is the schema-only child of 0007 and adds
the nullable foreign key plus the composite owner-history index. At Stage 16F
acceptance, repository, Alembic, and development database were at 0008. The
current repository/Alembic head is 0010. The latest development-database
evidence remains that historical 0008 acceptance state; B2-3 did not connect to
that database or reverify its current revision. The historical development
upgrade ran additively through `0006 -> 0007 -> 0008` after an external backup; it
preserved the historical administrator as an active `super_admin`, replaced
`admin_users` with `users`, and verified the ownership foreign key and index.
The project PostgreSQL remains exposed on host port 5433 to container port 5432;
the separate host PostgreSQL service on port 5432 was untouched.

Public registration always creates `customer`. The committed B4-3B4 boundary
places a fail-closed boundary around only the super-admin User list. Canonical
Bearer validation, the active database User reload, and `require_super_admin`
remain authoritative, and the router supplies the current User plus trusted
application mode and provider as mandatory service inputs. Exact `true + demo`
returns `403 {"detail":"User list access is not allowed"}` for every
super-administrator reaching the service before the User-domain count or page
SELECT. The authentication User read remains allowed. Missing or inconsistent
runtime and either reserved identifier outside the exact demo runtime fail
closed with the same response.

User has no durable provenance field, so the boundary neither filters by a
reserved identifier nor returns a synthetic empty page. Exact
`false + stripe_test` preserves the global safe-field count, deterministic
`created_at, id` page order, pagination, and response schema for an active,
non-reserved `super_admin`. The separate role PATCH still locks the target row
and allows only `customer <-> admin`; it cannot assign or modify a
`super_admin`, mutate active state, or delete a User. B4-3B4 changes no model,
migration, frontend, PATCH, `/auth/me`, or account-read contract. Stage 16F
implements the shared authentication, personal account, and `/admin/users`
frontend without expanding those backend permissions.

Local evidence remains separated by purpose: one isolated PostgreSQL run with
58 passed tests verifies the demo 403, while one full local canonical Browser
E2E run with 32 passed tests verifies normal `false + stripe_test` regression
safety. Final independent review completed without blockers. B4-3B4 was
committed and pushed on `main` at
`62a92eb619cae2642758c5b123bc2ae28bc2327d`; automatic GitHub Actions push run
`38596011794`, attempt 1, completed `Backend`, `Migrations`, `Frontend`, and
`Browser E2E` with `success` for that exact SHA. Neither local run is presented
as the automatic CI result.

Because every protected request reloads the User, a successful role change
affects authorization immediately even when the client reuses the same token.

The account boundary exposes exactly two strict canonical read-only routes:
`GET /api/v1/account/orders` and
`GET /api/v1/account/orders/{public_order_number}`. In exact normal runtime,
every active non-reserved role has personal scope only. Both the count and page
SELECT apply the current User owner predicate; the page orders by
`created_at DESC, id DESC` with default
`limit=50`, maximum 100, and default `offset=0`. Detail combines
`public_order_number` and `customer_user_id` in the same SQL predicate rather
than fetching broadly and filtering in Python. Cross-user, unowned, and unknown
details share one 404, and a guest capability is irrelevant to account
authorization. In exact demo, the reserved demo administrator receives a fixed
403 before any Order-domain query; only the canonical authentication User read
may precede it.

The account list uses a dedicated seven-field safe DTO. Account detail reuses
the same query-free `OrderStatusResponse` builder as public status after the
caller has already authorized and projected the row. The builder serializes
only approved snapshots; it performs no authentication, authorization, or
database work and exposes no owner, PII, capability, Payment, or Stripe data.
Existing administrator Order DTOs remain unchanged and likewise do not expose
ownership.

### 5.21. Implemented Stage 16F Authentication and Route Architecture

One application-wide `AuthContext` represents exactly four phases:
`checking-session`, `authenticated`, `unauthenticated`, and
`temporarily-unavailable`. It stores opaque canonical `user_access` in
`restaurant-ordering:auth:v1` `sessionStorage` with a memory fallback, never in
`localStorage`. A legacy `restaurant-ordering:admin-auth:v1` record is read only
as a one-time migration candidate and is removed after validation or rejection.
`GET /api/v1/auth/me` is the authority for the current role and `is_active`; the
frontend never parses JWT claims for authorization.

Validation, login, registration, refresh, and logout use request generations
and AbortController cancellation so an older result cannot replace a newer
session. Each protected operation captures both token and session generation.
A 401 clears credentials only when that captured session is still current. An
administrator 403 refreshes `/api/v1/auth/me` without first discarding the
session, allowing current database role state to drive the route guard.

The route and guard matrix is:

| Boundary          | Routes                                                                                        | Allowed identity                                                    |
| ----------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| public            | `/`, `/menu`, `/cart`, `/login`, `/register`, `/orders/:publicOrderNumber/...`, `*`           | anonymous or authenticated as the feature permits                   |
| account           | `/account`, `/account/orders/:publicOrderNumber`                                              | active non-reserved User in exact normal runtime; exact demo denied |
| operational admin | `/admin`, `/admin/orders...`, `/admin/menu`, `/admin/analytics`, `/admin/exports`, `/admin/*` | `admin` or `super_admin`                                            |
| User governance   | `/admin/users`                                                                                | `super_admin` only                                                  |
| compatibility     | `/admin/login`                                                                                | redirect to `/login?next=%2Fadmin`                                  |

An unauthenticated protected-route visit goes to unified `/login` with a safe
continuation. Customers rejected from administrator routes go to `/account`; an
administrator rejected from `/admin/users` goes to `/admin`. The default after
login or registration is `/account`. The `next` parser accepts only explicitly
known same-origin routes and valid public Order numbers. It rejects external or
protocol-relative URLs, backslashes, traversal, control characters, query or
fragment injection, unsupported destinations, and auth loops. Credentials and
capabilities never enter a URL or Router state.

The customer credential matrix is:

| Operation       | Guest                           | Authenticated User                                  |
| --------------- | ------------------------------- | --------------------------------------------------- |
| menu and quote  | no credential                   | no credential                                       |
| Order creation  | no credential                   | Bearer                                              |
| public status   | capability                      | Bearer plus optional capability                     |
| Checkout        | capability plus idempotency key | Bearer plus optional capability and idempotency key |
| Stripe redirect | no application header           | no application header                               |

The table describes transport. In exact demo, Bearer identifies the shared
demo administrator but grants no customer ownership: creation remains unowned,
and status plus Checkout still require the per-Order capability. A malformed
present Bearer remains 401 without anonymous fallback.

The account list and detail use strict canonical Bearer and never accept the
guest capability. Exact normal list pagination and detail authorization are
owner-scoped in SQL. Exact demo rejects the reserved shared identity with a
fixed 403 before those queries. Both customer screens use safe DTOs; detail
shares the query-free `OrderStatusSummary` renderer with public status and
performs no polling. Generic normal-runtime 404 protects unknown, unowned, and
cross-user Orders, while 503 keeps the canonical session available for retry.

Stage 16F automated acceptance passed. The automated browser environment was
unavailable, so the developer/user performed the required local-browser QA and
confirmed the final build after FIX2 at 375x812, 768x1024, and 1280x800. The
responsive fixes include long-email wrapping on the authenticated landing and
User-role confirmation surfaces and direct Back to home navigation from login
and registration. No manual QA blocker remains.

### 5.22. Integrated Acceptance Isolation

Destructive role, Order, account, and authorization acceptance runs only against
the temporary `restaurant_ordering_analytics_stage16g` database on the project
PostgreSQL listener at host port 5433. An exact local-host, port, and
database-name allowlist is checked before creation. The database OID captured
after creation must match immediately before cleanup; a mismatch aborts cleanup.

Acceptance identities are synthetic and disposable, and payment acceptance uses
an injected fake provider rather than a real Stripe charge. The harness is
ephemeral and untracked. The development database is limited to read-only
before-and-after fingerprint checks and receives no disposable acceptance data.
After successful acceptance the isolated database is removed. Host PostgreSQL
on port 5432 and the project named volume remain untouched.

### 5.23. Implemented Stage 17 Container Runtime and Readiness Boundary

The Stage 17 local Compose application has exactly four services: `postgres`,
the one-shot `migrate` job, `backend`, and `frontend`. Its request path is:

```text
Browser -> frontend Nginx :8080 -> backend :8000 -> PostgreSQL :5432
```

The `app` network contains only frontend and backend traffic. The `data`
network connects PostgreSQL, migrate, and backend. Frontend is the sole
application ingress and publishes container port 8080 on
`127.0.0.1:5173`; backend and migrate publish no host port. PostgreSQL is
available to local tools only through the loopback binding
`127.0.0.1:${POSTGRES_HOST_PORT:-5433}` to container port 5432. The persistent
`postgres_data` volume is preserved across ordinary Compose restarts and
shutdowns.

Nginx serves the static React application and forwards same-origin `/api`
requests to the private backend without changing the request URI. `/health`
and `/ready` are also routed to the backend, while frontend owns the distinct
`/healthz` endpoint; none of these operational paths can fall through to the
SPA. Incoming forwarded-header chains are overwritten at Nginx, Uvicorn does
not trust proxy headers, and the application has no wildcard CORS policy. A
future public proxy trust policy remains a deployment concern.

Startup is explicit and ordered. PostgreSQL must first become healthy. The
non-restarting migrate service then runs only `alembic upgrade head` and must
complete successfully. Backend independently performs the read-only
`alembic current --check-heads` guard before it replaces the shell with one
Uvicorn worker. Its health check calls `/ready`; only a healthy backend permits
frontend startup. `/health` remains process liveness and performs no database
operation, whereas `/ready` executes `SELECT 1` and returns a safe 503 when the
database session or probe is unavailable. Frontend health is the Nginx-owned
`/healthz` response.

The backend and migration image runs as fixed user and group `10001:10001`, and
the frontend runtime runs as `101:101`. Migrate, backend, and frontend use a
read-only root filesystem, a size-limited `/tmp` tmpfs with
`nosuid,nodev,noexec`, all Linux capabilities dropped, and
`no-new-privileges`. Runtime secrets are supplied through the environment and
are not embedded in either image. Compose startup performs no seed, account
bootstrap, reset, downgrade, or implicit schema mutation outside the explicit
migration job.

The current database role and loopback bindings are accepted only for the local
Stage 17 environment. This architecture is not a claim of public deployment.
HTTPS, externally managed secrets, a least-privilege production database role,
and an explicit trusted-proxy boundary remain required work for a later public
deployment stage.

#### Stage 17 Isolated Docker Acceptance

Final acceptance used the unique Compose project
`roa-stage17-accept-7975ee`, a separate synthetic environment, alternate
loopback ports `127.0.0.1:15173` for frontend and `127.0.0.1:15433` for
PostgreSQL, and its own PostgreSQL volume. The real `.env` was untouched, and
the development database was not used for disposable acceptance data; its
fingerprint was unchanged after the run.

Two explicit migration executions and the dependency-managed startup migration
all ended at Alembic head `0008_add_order_ownership`. Canonical registration,
login, and `/auth/me` passed; removed legacy administrator-auth routes returned
404; the forwarded-header spoof check passed; and persisted data survived an
application restart. Image, runtime-hardening, secret, and log audits also
passed without recording synthetic credentials, tokens, or database URLs.

Browser automation was unavailable, so no browser E2E result is claimed.
Programmatic SPA deep-link and API smoke checks passed through the frontend
ingress. Acceptance containers and networks were removed with Compose `down`
without `-v`; the intentionally retained volume is
`roa-stage17-accept-7975ee-postgres-data`.

### 5.24. Implemented Stage 18 Isolated Browser E2E

Stage 18 uses Playwright Test 1.62.1 with Chromium as the sole browser-E2E
framework. The complete suite runs with one worker and zero retries. Trace,
video, HAR, and `storageState` capture are disabled, while screenshots are
created only on failure. No Axe, Cypress, second browser-E2E framework, or real
Stripe integration is part of this acceptance boundary. The required proof is
the real Playwright-controlled Chromium run; the in-app browser was unavailable
and no result from it is claimed.

Every browser-E2E run creates a unique Compose project with its own PostgreSQL
database and named volume. All identities and credentials are synthetic. The
real `.env`, the development database, and its persistent volume are outside
the disposable test-data boundary and remain untouched. Acceptance cleanup
removes the run's containers and networks but does not delete retained volumes
without separate explicit approval. The current environment therefore retains
seven detached Stage 17/18 acceptance volumes intentionally, with no acceptance
containers or networks still running.

The isolated backend process enables the test-only `backend/e2e_harness.py`.
Its fake payment provider gives the browser only an opaque Checkout handle. A
process-local server registry keeps the authoritative payment and internal-ID
facts. Fake completion derives the status and webhook payload server-side and
accepts no amount, status, internal identifier, Order capability, or webhook
secret from the browser. The synthetic secret also remains server-side. Fake
completion creates a signed synthetic event and sends it through the real Stripe
webhook endpoint, so the real endpoint plus the normal correlation,
idempotency, and Payment transition path remain under test without any real
Stripe traffic. The harness is not mounted in the production application and
creates no production E2E backdoor.

Final Stage 18 acceptance used two fresh isolated runs, and both complete suites
passed 8/8. Together they cover landing, authentication, account ownership and
privacy, guest ordering, fake Checkout and the signed webhook, payment and
administrator lifecycle/RBAC, responsive layouts, keyboard navigation, and
focus behavior. Both runs had zero unexpected console, page, or network
failures. Successful cleanup left no Playwright browser artifacts.

The accompanying acceptance evidence records 1654/1654 backend tests,
890/890 frontend tests, zero vulnerabilities in both production-only and full
npm audits, Alembic head `0008_add_order_ownership`, and 8/8 migration
round-trip/no-drift checks. Before-and-after checks also confirmed an unchanged
development-database fingerprint, unchanged host and development Docker state,
and a byte-identical real `.env`.

### 5.25. Implemented Stage 19 Deterministic Continuous Integration

Stage 19 adds one GitHub Actions workflow on `ubuntu-24.04`. It runs for every
`pull_request`, every push to `main`, and explicit `workflow_dispatch`. The
workflow has top-level `permissions: contents: read` and concurrency grouped by
workflow plus pull request or ref, with `cancel-in-progress: true`. Every
third-party action reference is pinned to a full immutable commit SHA, and
checkout does not persist credentials.

The workflow exposes this fixed job graph:

```text
Backend ----\
Migrations ---+--> Browser E2E
Frontend ----/
```

`Backend`, `Migrations`, and `Frontend` are independent jobs. Backend installs
the full Python CI environment from the hash-locked
`backend/requirements-ci.lock` file and runs Ruff, Black, isort, and pytest
against a synthetic PostgreSQL service. Migrations installs the hash-locked
runtime set, validates the exact database target and single Alembic graph,
upgrades to head, verifies the current head, and checks drift against a separate
synthetic PostgreSQL service. Frontend uses `npm ci`, type-checks the browser
E2E sources, and runs ESLint, Prettier, Vitest, the production build, and both
dependency audits.

`Browser E2E` has explicit `needs` edges to all three independent jobs and can
start only after all succeed. Its runner installs Chromium and invokes the
tracked fail-closed shell orchestrator. The orchestrator creates a unique
Compose project, loopback frontend port, PostgreSQL volume, and runner-temporary
configuration from run-scoped synthetic PostgreSQL, authentication, webhook,
and identity values. It disables implicit Compose environment files, requires
the real `.env` files to be absent, keeps the Stripe API key empty, uses the
test-only fake payment boundary, and makes no real Stripe request. Runtime logs
are audited before cleanup, Playwright output is removed, and no CI artifact is
uploaded.

The workflow requires no GitHub Secrets. It deliberately uses `pull_request`,
not `pull_request_target`, and no workflow step references repository or
environment secrets; fork pull requests therefore execute only with the
read-only token boundary and synthetic CI values. The real `.env`, development
database, host PostgreSQL, and retained development volumes are not CI inputs
or acceptance targets.

Live GitHub acceptance proved the dependency graph with a complete
GREEN -> RED -> GREEN sequence. GREEN #1 and GREEN #2 each completed all four
jobs and passed Playwright 8/8. In the controlled RED run, the intentional
Frontend test failure left Backend and Migrations successful and caused Browser
E2E to be skipped without executing a step. Count-only log and artifact audits
found no real secret, credentialed DSN, JWT, Order capability, webhook secret,
real Stripe endpoint, private key, or uploaded artifact. The temporary pull
request, branch, and worktree were removed without merge, and `main` remained
at its pre-acceptance commit.

Hosted Chromium also detected two real responsive product defects. The `/menu`
card grid is now constrained with `grid-template-columns: minmax(0, 1fr)`, and
the `/admin/users` card definition list resets the user-agent offset with
`.cardDetails dd { margin: 0; }`. The Playwright material-overflow assertion
remains strict; production CSS was corrected instead of exempting either
failure.

After acceptance, classic branch protection was configured on `main` with the
exact required checks `Backend`, `Migrations`, `Frontend`, and `Browser E2E`,
and with strict status checks enabled. Force pushes and deletion are disabled.
Administrator enforcement is intentionally disabled at this stage, and no
repository ruleset adds another policy. This CI and branch-protection boundary
did not constitute public deployment. Stage 20 has since completed the
repository-side production readiness contracts; Stage 22 still must provision
HTTPS ingress, managed secrets, and least-privilege application and migration
roles before any public release.

### 5.26. Historical Stage 20 Production Deployment Readiness

At Stage 20 acceptance, production settings failed closed around the explicit
production environment, debug mode, trusted hosts and proxy mode, same-origin
HTTPS URLs, Stripe test mode, release identity, and expected Alembic head. The
backend and Nginx images used portable entry points and runtime environment
templating rather than provider-specific build-time values.

That historical topology gave production schema change and application startup
separate authority. The backend consumed only `DATABASE_URL` and performed a
read-only head check. The isolated runner consumed only
`MIGRATION_DATABASE_URL`, required the `roa_migrator` login and `roa_owner`
owner roles, applied `SET LOCAL ROLE` inside the caller-owned transaction,
used a PostgreSQL advisory lock, and verified the expected head before commit.

The original manual release contract bound an exact current-`main` SHA to
required checks and an immutable GHCR digest. Its Blueprint described a
target Nginx frontend, private image-backed backend, isolated no-op migrator
resource, and managed PostgreSQL 17 database. AF1+B1-3 removed that workflow
and paid Blueprint. D-078 preserves their historical rationale, not an active
release instruction. That historical work itself did not establish a cloud
resource, deployment, or public URL.

### 5.27. Implemented Stage 21 Frontend Architecture

The unified React application now presents the Nordic Hearth identity through
shared branding, design tokens, Button, Notice, StatusBadge, AppShell, and
AdminShell primitives. Customer, account, and administrator feature modules
retain their existing API, authorization, ownership, and state-machine
boundaries.

Seventeen non-landing feature page routes use React `lazy` and `Suspense` at
the route boundary. The landing route, authentication and role guards remain
eager, one application-wide provider state remains mounted, and navigation
retains focus management. Landing and
menu imagery use local responsive WebP source sets with explicit `sizes` and
original-image fallbacks; no external image delivery service is required.

Payment return and cancellation routes remain neutral and cannot infer a
Payment outcome. Administrator menu forms use the NOK-only, fixed-scale-two
major-unit contract while APIs retain exact integer minor units. No-hard-delete,
separate active and available states, separated analytics currencies, and
distinct draft and applied filter contexts remain unchanged.

Final Stage 21 acceptance passed 1,073 frontend tests and 23/23 synthetic
production-preview Chromium scenarios across responsive, keyboard, focus,
forced-colors, reduced-motion, network, and route-loading behavior. No
JavaScript chunk exceeds 500 kB. This is local pre-deployment evidence, not a
claim of a live service.

### 5.28. Stage 22 Free-Tier Repository Contract

AF1+B1-1 through AF1+B1-4 are complete and committed. The present repository
target is:

```text
Browser -> Render Static Site Free -> direct HTTPS/CORS -> Render Docker Web Service Free -> Neon pooled runtime URL
Manual GitHub workflow_dispatch -> Neon direct migration URL
```

The Blueprint contains exactly two free Render services and no Render
database, private service, cron, persistent disk, or GHCR image. Automatic
deployment is disabled. The static site uses the backend's Render-provided
external URL as its API base; the backend derives a trusted host only from
Render-provided hostname metadata, not request headers. Production API origins
are exact HTTPS origins with credential-free CORS. The backend has DB-independent
`/health` and DB-aware `/ready`. Static assets have immutable caching, the
HTML entry point is no-store, and no broad overlapping Cache-Control rule is
present. The deployed Static Site uses a strict live-origin Content Security
Policy whose `connect-src` names only the exact backend service; the public
disabled-state check confirmed that policy before the bounded canary. No
wildcard policy is authorized.

The staged demo Render configuration specifies
`PORTFOLIO_DEMO_MODE=true` and `PAYMENT_PROVIDER=demo`, without a Stripe
secret in that environment. The staged-activation boundary additionally pins
backend `DEMO_SESSION_ISSUANCE_ENABLED=false` and frontend
`VITE_ENABLE_DEMO_SESSION=false`; enabling either later requires a separate,
deliberate provider change after its prerequisites pass. The demo flow is
implemented in the repository, but configuration text is not evidence of a
deployed runtime. The Static Site sets
`VITE_API_TIMEOUT_MS=90000` as a bounded 90-second Free-tier cold-start
allowance; the ordinary API client default remains 10 seconds.

Runtime `DATABASE_URL` must be the Neon pooled TLS URL; manual
`NEON_MIGRATION_DATABASE_URL` must be the direct migration URL. The
`migrate-neon.yml` workflow is `workflow_dispatch` only, gates on the four
required checks (Backend, Migrations, Frontend, Browser E2E), requires an
exact full current-`main` SHA and `MIGRATE_NEON_PRODUCTION` confirmation,
uses pinned actions and minimal read permissions, and repeats the
remote-main comparison inside the migration step immediately before the
runner. Only that step receives the migration secret. The runner validates
the `roa_migrator` login and `roa_owner` owner roles and verifies exact
Alembic head 0010. The named `production-neon` Environment is a repository
reference, not proof that live GitHub protection rules or the secret have been
configured. Repository state alone does not establish the current provider
resources, migration, seed, or deployment state; those facts require
independent provider and database verification before another write or public
claim.

The deployment dataset seed is a third, separately authorized boundary rather
than part of runtime startup or migration:

```text
Explicit operator seed command -> dedicated Neon pooled runtime-role URL -> exact migrated schema 0010
```

`python -m app.seed.deployment` requires an exact confirmation phrase, aware
reference end, independently approved canonical plan SHA-256, and exact release
SHA. It loads only process-scoped seed settings, requires exact
`production + true + demo`, rejects target-changing libpq environment controls,
and validates the dedicated pooled Neon URL for `roa_runtime`. Before domain
access, the connected session must prove the expected login and database,
read-write transaction state, and an effective search path containing only
`public`. One transaction-scoped advisory lock serializes the complete target
check and atomic portfolio persistence.

The existing portfolio persistence core remains the only writer. It verifies
exact revision 0010 before DML, inserts the canonical menu and portfolio rows in
one transaction, treats an exact rerun as zero-DML, and rejects partial, drifted,
or colliding state without repair. The command emits only stable messages and
aggregate counts. It does not migrate, reset, prune, or run automatically.
The deployment seed implementation is committed at
`70df05f36bf4075bdb6ad212306bb0bdcb113dc4`. Repository configuration still does
not prove the current least-privilege DML grants for `roa_runtime`, reference
end, credentials, live resources, migration, or exact Neon seed state. These
remain independent read-only verification inputs before any invocation or
rerun.

The schema represents demo provenance and provider-neutral payment state. The
one public Checkout route dispatches from trusted application state:
`stripe_test` for `live` Orders or `demo` for `portfolio_runtime` Orders, and
fails closed otherwise. B2-1 through B2-3 implement the deterministic portfolio
plan, local persistence, and isolated analytics/CSV acceptance. B3-1 and B3-2A
are committed. B3-2B is complete and committed at
`b7fcd9faa2fade1b042e7f004d60c43afea5a547`; the final dependency fix and
retained Exports E2E diagnostics are committed at
`97fc166cc6d79c4ee455ad91834eae266f72d757`. GitHub Actions run `36629606589`,
attempt 1, passed `Backend`, `Migrations`, `Frontend`, and `Browser E2E` for
the final SHA. B4 constrained demo administration, B5 recruiter experience, B6
integrated acceptance, and any further B3 work remain future slices. None of
this is evidence of live cloud resources or a public release.

### 5.29. Deterministic Portfolio Dataset and Local Persistence

The B2 pipeline has one explicit flow:

```text
operator-supplied aware Europe/Oslo midnight
    -> pure deterministic generator
    -> validated immutable PortfolioSeedPlan
    -> exact Alembic revision 0010
    -> one atomic local transaction
    -> persisted analytics and CSV acceptance
```

The pure plan is version `portfolio-60d-v1`, uses RNG seed `220060500`, and
contains exactly 500 Orders across 60 completed local days. Stable IDs, public
order numbers, non-recoverable capability hashes, timestamps, menu snapshots,
legal status histories, and provider-neutral demo Payments are derived without
ambient time, RNG, environment, ORM, or database access. Canonical serialization
has SHA-256
`716200cc31feebe72a1dc237175e5c5780075bffa055a7086430dedb823bb9f3` and size
1,456,799 bytes.

The default `python -m app.seed` path remains the existing menu-only upsert.
The portfolio path requires the exact `--portfolio-reference-end` flag, the
exact local development database allowlist, and schema revision 0010. On an
empty portfolio state it writes the menu and complete plan in one transaction.
On an exact state it performs no DML. Partial or drifted state and cross-dataset
identity collisions fail closed; no reset, repair, prune, runtime cap, or cloud
seed behavior is implied.

B2-3 persists the plan only in the isolated test database and validates all
four analytics services plus all three CSV services against an independent
plan-derived oracle. The full range is half-open and uses Europe/Oslo metadata;
legal boundary sentinels also prove inclusive-start/exclusive-end behavior and
`Payment.succeeded_at` as the financial time source. Acceptance proves 449
succeeded Payments in NOK, revenue 31,542,500 minor units, average order value
70,251 minor units, exact 14-product/5-category/2-order-type groups, and CSV row
counts 500/14/449 with exact headers, filenames, ordering, and formatted
timestamps. In both the canonical full-window and boundary-probe phases, the
integration test opens a separate SQL-listener capture after connection checkout
for each of the four analytics and three CSV service calls. Every per-call
capture must contain exactly one SQL statement and no DML, including
data-modifying CTEs. The development database and cloud are not acceptance
targets; production reference-end selection and any Neon seed remain separate
operator decisions.

### 5.30. Portfolio-Runtime Demo Checkout

Order creation owns runtime provenance. The validated
`false + stripe_test -> live` and `true + demo -> portfolio_runtime` pairs are
the only interactive configurations; a mismatch fails before persistence.
`portfolio_seed` remains exclusive to B2. B3-1 also prevents Stripe test
Checkout and replay of a stored Stripe URL for every non-live Order. The route
reads the current provider from trusted application state and passes it to the
selected service; clients cannot send a provider or outcome selector.

The shared Checkout DTO is a strict four-field union. `pending` requires a safe
Checkout URL and aware expiry. `succeeded`, `failed`, and `expired` require both
values to be null, including a Stripe webhook/Checkout race. The frontend
redirects only pending, routes success to protected Order status, and exposes
an explicit new-key retry for failed or expired. Ambiguous transport retains the
same key. Return/cancel navigation remains neutral under D-060.

Demo Checkout is synchronous and contains no provider network boundary. One
transaction locks an Order selected by public number plus
`portfolio_runtime`, authorizes only its capability, locks Payments by
`created_at, id`, validates all persisted attempts, and either returns an exact
same-key terminal replay or creates one logical pending Payment and changes it
to terminal before commit. The shared demo identity is never an owner proof.
Only success receives an aware `succeeded_at`.
Provider session ID, URL, expiry, and all `StripeEvent` rows remain absent. The
Order and `OrderStatusHistory` are not mutated. Any persistence failure rolls
back the transaction; unsafe pending, provider, amount/currency, provider-key,
session-field, status, or success-time state becomes a sanitized reconciliation
503 without exposing the raw exception chain.

D-082 fixes outcome v1 as SHA-256 of the exact versioned domain followed by
backend-generated `Payment.id.bytes`. The unsigned digest modulo 100 maps 0–79
to succeeded, 80–89 to failed, and 90–99 to expired; the stored provider key is
`demo-runtime:v1:{payment_id_hex}`. Same-key replay reads persisted status,
never rehashes, returns HTTP 200, and performs zero DML, even after later Order
acceptance. A new key after failed or expired may serialize into another
attempt; a new key after success returns 409. The 80/10/10 mapping is a bucket
distribution rather than an exact small-sample promise, and the backend UUID is
not a public control input or secret-based security boundary.

Succeeded demo Payments can enter the shared administrative synthetic
analytics and reports through
provider-neutral `Payment.status` and `Payment.succeeded_at` qualification,
without `StripeEvent`. Portfolio-runtime traffic may therefore increase shared
aggregates, while the immutable B2 500-Order dataset remains unchanged. The
bounded public canary proved only JWT issuance and canonical `/auth/me`; it did
not establish Order or Payment behavior. At the historical
operator-confirmed rollback boundary, both public flags were false, no new demo
JWT was issued, and the visible entry was hidden. The later public activation
and acceptance are recorded in Section 1.1.

The later committed Stage 22 capacity boundary serializes the global
`portfolio_runtime` Order count and insertion with the same PostgreSQL
transaction advisory lock. At 100 existing runtime Orders, another creation
returns the stable capacity 503 and commits no Order, item, or history DML.
Each runtime Order also permits at most three demo Payment records. Existing
idempotency-key replay is resolved before the new-attempt limit and remains
available at capacity; a fourth new key returns the stable capacity 409 with no
committed Payment DML. These limits do not apply to `portfolio_seed`, `live`,
or normal `false + stripe_test`, and they do not alter the shared
administrative Analytics or CSV origin scope. No automatic prune is
implemented. Local static gates and one complete nine-file isolated PostgreSQL
invocation passed, with 579 tests and no retry; the frontend passed 220 targeted
tests and 1,211 tests in its full suite. Independent review, CI, and deployment
are recorded separately from public acceptance.

The later committed manual reset is an operator-only extension of this
capacity boundary, not an automatic lifecycle. The existing hidden-input
portfolio operator verifies the exact clean release, pooled `roa_runtime`
target, `roa_portfolio`, role contract, public-only search path, revision 0010,
canonical plan, and immutable seed. Inside the same outer transaction, reset
acquires `PORTFOLIO_RUNTIME_ORDER_CAPACITY_LOCK_KEY`, locks runtime Orders before
their Payments, and validates ownerless aggregates, contiguous item/history
state, at most three terminal canonical demo Payments, no related StripeEvent,
and the exact known reset-relevant incoming foreign-key graph for revision 0010, which is unchanged from 0009 because the Close outbox has no foreign keys. Only then may it delete Payments, status history, items, and Orders
child-first. Exact row counts, zero
remaining runtime rows, and a second canonical-seed verification are required
before commit. A no-op rerun emits no DELETE. Seed and live rows are never reset,
and no endpoint, startup hook, scheduler, repair, or automatic prune invokes
this path.

The committed customer-demo foundation changes only the accepted runtime owner
inventory: a runtime Order may be unowned or owned by the exact reserved demo
customer; any other owner remains a fail-closed STOP. It has targeted isolated
PostgreSQL coverage, including the clean 308-test invocation. Its code is
deployed with the customer-demo flags disabled; the reserved customer remains
unprovisioned and has no public acceptance.

### 5.31. Shared Demo Identity Customer-Order Isolation

B4-3B5 centralizes the customer actor/runtime decision in a mandatory policy.
Exact `true + demo` accepts only an absent User or the exact active reserved
demo administrator. Both create unowned `portfolio_runtime` Orders and receive
the existing raw-once capability. The reserved demo administrator is not a
customer owner principal and receives a fixed Account list/detail 403 before
Order-domain SQL. Exact `false + stripe_test` keeps active non-reserved User
ownership and anonymous NULL ownership unchanged. Every missing or inconsistent
runtime, non-exact demo actor, or reserved identifier outside exact demo fails
closed before customer Order-domain work.

Demo public status and Checkout are capability-only. Their first Order SELECT
combines the public number with `portfolio_runtime`. Live, seed, missing,
missing-capability, and wrong-capability cases therefore share one 404 without
OrderItem reads, Payment reads or writes, or provider work. A malformed present
Bearer remains a 401 before the policy and cannot fall back to capability. The
normal status path intentionally retains its earlier all-origin behavior, and
normal Stripe Checkout and the `Order -> Payment` protocol are unchanged.

This is customer-surface isolation, not whole-application session isolation.
D-083 and D-084 retain one administrative synthetic workspace containing
`portfolio_seed` and `portfolio_runtime` for Admin Orders, Analytics, and CSV.
The browser keeps each capability in current-tab `sessionStorage`, but it is a
transferable bearer secret rather than proof of a person or tab. No public demo
session is issued while the activation gate is false. The pre-activation
frontend guard hides `My account` and administrator Menu navigation for a
confirmed demo session; direct routes render static explanatory states without
calling their restricted APIs. Backend denials remain the authority.

### 5.32. Reserved Demo Administrator Session Issuance

The committed B4 boundary adds bodyless `POST /api/v1/auth/demo-session`
without adding a password flow or a second token family. A route boundary reads
only trusted application state. Exact `PORTFOLIO_DEMO_MODE=true` with
`PAYMENT_PROVIDER=demo` is necessary, and the staged-activation boundary adds
the independent exact `DEMO_SESSION_ISSUANCE_ENABLED=true` requirement. The
issuance gate defaults to false. Every disabled, other, or missing combination
returns the same 404 before limiter, database, or token-service access. The
route remains registered and appears in generated OpenAPI wherever OpenAPI is
enabled. The permitted path first resolves its dedicated app-scoped
fixed-window bucket and only then accesses the canonical `UserTokenService` or
database.

Local and test runtimes use the direct connection peer. Production uses
`CF-Connecting-IP` only when trusted settings contain Render's exact built-ins
`RENDER=true` and `RENDER_SERVICE_TYPE=web`, identify exact portfolio-demo
production on a matching public Render `*.onrender.com` web-service hostname
and origin, and retain direct proxy mode. That mode requires exactly one
syntactically valid IPv4 or IPv6; missing, repeated, chained, scoped, or invalid
values fail with the generic 503 before JWT or database access and never fall
back to the shared Render proxy peer. This narrow resolver follows Render's
documented public-web-service contract that Cloudflare overwrites
`CF-Connecting-IP`. It does not trust `X-Forwarded-For` and does not enable
Uvicorn's global proxy-header handling.

After those checks, the existing read-only demo-administrator verifier performs
one candidate lookup by reserved UUID or email. Exactly one row must match the
reserved UUID, email, disabled-password marker, active state, and ordinary
`admin` role. Missing, colliding, inactive, changed, or `super_admin` state
produces no token. The route never provisions or mutates a User. Successful
verification passes only the reserved UUID to the existing canonical
`user_access` issuer, retaining its configured short lifetime and six-claim
shape; protected routes continue to reload the current User and role from the
database.

Outside-runtime denial is a constant 404. Identity drift, missing identity,
database failure, absent token configuration, and token issuance failure share
the existing secret-free 503; missing or invalid trusted Render identity uses
that same response, and limiter denial remains 429 with `Retry-After`. The
limiter is process-local and resets on restart, so it is a bounded abuse
control rather than a distributed quota. The endpoint, visible flag-gated UI,
dedicated local real-backend E2E, review, commit, push, and CI are complete.
Their documentation closeout is
`b6224845d4007111d63a6485bd786265907f7151`; automatic push run
`41936981074`, attempt 1, passed all four required jobs for that SHA. This does
not authorize public issuance. The later bounded public API canary used source
commit `0cb135d9157d3d6fdccbff3e11b605f6bb452933`; automatic push run
`42376544571`, attempt 1, passed all four required jobs. `CANARY_PASS` confirmed
one JWT and canonical `/api/v1/auth/me` for the exact active reserved ordinary
`admin`, never `super_admin`. It was not a public Browser E2E of the complete
visible flow. The earlier bounded evidence comprised 37 passing targeted
no-database tests and one 62-test isolated PostgreSQL run of the complete
demo-session and canonical User-auth integration files; those runs predate the
proxy-bucket remediation. Fresh current-byte evidence is recorded in the
implementation status. The first two broader non-integration attempts each
reached 1757 passed but one unrelated test fixture could not create its pytest
temporary directory. One later run with an accessible explicit basetemp
completed with 1758 passed and native exit 0.

### 5.33. Staged Demo-Session Activation and Reserved Account Lifecycle

The committed rollout-safety boundary separates the payment/runtime mode
from public JWT issuance. `DEMO_SESSION_ISSUANCE_ENABLED` is a strict boolean,
defaults to false, and must be true in addition to the existing exact demo pair.
The Blueprint pins that backend gate and frontend
`VITE_ENABLE_DEMO_SESSION` to false. This permits an exact release to be checked
before either the endpoint can issue a token or the static build can advertise
the action.

A separate operator boundary accepts the pooled database URL only through a
hidden prompt. Every action binds the exact local release SHA, independently
copied Neon pooler hostname, `roa_portfolio` database, `roa_runtime` login,
`roa_migrator`/`roa_owner` role contract, `public` search path, revision 0010,
and reserved demo-administrator identity. Verification and provisioning also
bind the canonical portfolio-plan hash and counts; deactivation intentionally
does not depend on dataset consistency so that the account-scoped rollback
remains available. Stable output exposes neither URL, credentials, raw SQL
parameters, nor raw exceptions.

Neon's managed `cloud_admin` role is an exact provider-specific exception in
the effective `SET ROLE roa_owner` inventory. The only accepted effective set
is `{cloud_admin, roa_migrator}`; direct owner membership with `SET OPTION`
remains exactly `roa_migrator`, `roa_runtime` must not gain the capability,
and any additional application role remains a target-contract failure.

`verify-state` opens a read-only transaction and performs no provisioning.
`provision` requires an explicit confirmation, inserts only the exact reserved
ordinary active `admin` with the disabled-password marker when it is absent,
treats an exact rerun as a no-op, and rejects collisions or drift without
repair. `deactivate` has its own confirmation and is the account-specific
rollback: protected requests reload the active User, so deactivation denies
already-issued demo JWTs without rotating the shared JWT secret. Disabling the
issuance flag alone stops new tokens but does not revoke existing ones; rotating
the JWT secret is broader emergency containment that invalidates unrelated
sessions too. None of these local contracts proves the present provider or
database state.

Rollback source commit `dadc63198295cf3a1f89c44b8a161e8330306bb9` passed
automatic push run `42494896475`, attempt 1, across all four required jobs and
was manually deployed by the operator. The first disabled-state observation
was `ROLLBACK_FAIL`; its cause was not established. A later `ROLLBACK_PASS`
restored the exact demo-session 404. A subsequent Blueprint Manual Sync
displayed `Resources already up to date`, which does not independently prove
which exact SHA the sync evaluated. A public check on 2026-11-08 confirmed
health and readiness 200 and the bodyless demo-session POST returning exact 404
without a token or cookie. That false/false state is historical rollback
evidence. The later administrator activation and 14/14 Stage 22-D acceptance
supersede it for the public baseline, without changing the 30-minute validity
boundary of a token already issued before any later deactivation.

### 5.34. Nordic Hearth Close Transactional Outbox

Stage B2 sends every newly succeeded NOK payment to Nordic Hearth Close, a
separate .NET service, through a transactional outbox. Close owns its contract:
`POST /webhooks/registers/NH-WEB-1/payments` with `X-NH-Timestamp` and
`X-NH-Signature: sha256=<hex HMAC-SHA256(secret, timestamp + "." + raw body)>`.

```text
Payment becomes SUCCEEDED (demo checkout or Stripe webhook transaction)
    -> record_payment_succeeded() in the same transaction, inside a savepoint
       INSERT ... ON CONFLICT (payment_id) DO NOTHING
    -> commit -> router wakes the dispatcher
Dispatcher thread (FastAPI lifespan, only when CLOSE_INTEGRATION_ENABLED=true)
    -> short transaction: claim one due pending row FOR UPDATE SKIP LOCKED,
       attempts + 1, lease next_attempt_at = now + 130 s, commit
    -> outside any DB lock: sign a new timestamp, POST the stored body bytes
    -> short transaction: record delivered / retry / failed for that claim only
```

- **Table:** `close_outbox_events` (revision 0010) stores `id` = `event_id`,
  unique `payment_id`, `event_type`, the exact JSON `body` written once,
  `status` (`pending`, `delivered`, `failed`), `attempts`, `next_attempt_at`,
  `last_attempt_at`, `last_http_status`, a short `last_error_code`, `created_at`
  and `delivered_at`. It has no foreign keys: the body is a full copy of the
  order and payment facts, and the runtime reset keeps its exact foreign-key
  graph. The reset never touches outbox rows.
- **Recording:** the body maps `category_name_snapshot`, `name_snapshot`, the
  OrderItem `position`, integer øre amounts, and `occurred_at` =
  `succeeded_at`. An outbox failure is contained in its savepoint and never
  rolls back the payment. A disabled integration or a non-NOK payment records
  nothing and emits one informational log line with a reason code. Existing
  payments are never backfilled.
- **Delivery:** 201, 200 `duplicate_ignored` and 409
  `payment_already_recorded` mark the event delivered. 409
  `register_capacity_reached`, 429, 5xx, timeout and network errors retry after
  30 s, doubling to at most one hour, for at most seven days from `created_at`.
  401, 404, 422, 400, other 4xx, redirects and 409 `event_payload_mismatch` fail
  without retry. The request timeout is 70 s because Close sleeps on its free
  plan. Every attempt is freshly signed and sends identical body bytes. The
  standard library `urllib` client is used without new dependencies.
- **Shutdown:** the lifespan sets the stop event and joins the thread with a
  five-second timeout. An in-flight request is not interrupted; its lease
  expires and Close deduplicates the identical retry.
- **Configuration:** `CLOSE_INTEGRATION_ENABLED` (strict boolean, default
  false), `CLOSE_WEBHOOK_URL` (HTTPS in production) and `CLOSE_WEBHOOK_SECRET`
  (`SecretStr`, at least 32 characters, never logged or rendered). Invalid
  enabled configuration stops application startup.
- **Administrator read:** `GET /api/v1/admin/close-outbox/summary` returns
  pending, delivered and failed counts, the last delivery time and up to ten
  recent error codes with attempts and time. It never returns bodies or order
  identifiers and uses the existing administrator read boundary.
- **Runtime privileges:** the repository does not grant database privileges.
  `roa_runtime` needs `SELECT, INSERT, UPDATE` on `close_outbox_events`
  and no `DELETE`. The opt-in migration-runner suite proves that this
  manual owner grant works and denies `DELETE` and `TRUNCATE`.

## 6. Architecture Diagram

```mermaid
flowchart LR
    Guest[Guest] --> UI[Unified React application]
    User[Registered User] --> UI
    Admin[Administrator] --> UI
    SuperAdmin[Super Administrator] --> UI

    UI -->|HTTPS / JSON; optional capability or Bearer| API[FastAPI modular monolith]

    subgraph Backend[FastAPI]
        API --> Auth[auth]
        API --> Catalog[categories + menu]
        API --> Tables[restaurant_tables]
        API --> Orders[orders]
        API --> Payments[payments]
        API --> Analytics[analytics + reports]
        Core[core + database] --- Auth
        Core --- Catalog
        Core --- Tables
        Core --- Orders
        Core --- Payments
        Core --- Analytics
    end

    Catalog --> DB[(PostgreSQL)]
    Tables --> DB
    Orders --> DB
    Auth --> DB
    Analytics --> DB
    Payments --> DB

    Payments -->|stripe_test: create Checkout Session| Stripe[Stripe Checkout]
    UI -->|pending URL only; header-free redirect| Stripe
    Stripe -->|signed webhook| Payments
    Payments -->|demo: SHA-256 v1| DemoOutcome[In-process terminal outcome]
    DemoOutcome -->|persisted before commit| Payments
```

## 7. Planned Backend Structure

The structure is a direction, not an instruction to create every file at once.
Each stage adds only the elements it needs.

```text
backend/
├── alembic/
│   └── versions/
├── app/
│   ├── auth/
│   ├── categories/
│   ├── menu/
│   ├── restaurant_tables/
│   ├── orders/
│   ├── payments/
│   ├── analytics/
│   ├── reports/
│   ├── core/
│   ├── database/
│   └── main.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── api/
├── alembic.ini
└── pyproject.toml
```

Files such as `models.py`, `schemas.py`, `router.py`, and `service.py` are
allowed within a module, but they are created only when the module actually
needs the relevant responsibility.

## 8. Implemented Stage 16F Unified Frontend Structure

```text
frontend/
├── src/
│   ├── api/
│   ├── components/
│   ├── features/
│   │   ├── landing/
│   │   ├── auth/
│   │   ├── menu/
│   │   ├── cart/
│   │   ├── checkout/
│   │   ├── order-status/
│   │   ├── account/
│   │   ├── admin-orders/
│   │   ├── admin-menu/
│   │   ├── admin-analytics/
│   │   ├── admin-exports/
│   │   └── admin-users/
│   ├── routes/
│   ├── styles/
│   ├── test/
│   └── main.tsx
├── index.html
├── package.json
├── tsconfig.json
└── vite.config.ts
```

Code is grouped primarily by feature. Shared components are placed in
`components` only when they are genuinely shared. One `AuthProvider` wraps the
public, account, and administrator route trees. The historical Stage 15 guest
features remain in place, while Stage 16F adds landing, shared authentication,
personal account, and super-administrator governance without a second app root
or auth silo. User-performed manual responsive acceptance passed at the required
mobile, tablet, and desktop viewports.

## 9. Trust Boundaries and Data Integrity

- The browser is untrusted: prices, roles, and status transitions are verified
  by the backend.
- Stripe is an external integration: every webhook requires signature
  verification, and the event identifier has a unique constraint.
- Critical order, payment, and history writes are transactional.
- Cancellation, `Payment` creation, and the webhook lock `Order` first and then
  `Payment`; no lock is held during a Stripe call.
- Administrator menu PATCH operations lock the target Category or MenuItem row;
  database uniqueness remains authoritative for concurrent writes.
- The database enforces foreign keys, uniqueness, and valid constraints
  independently of Pydantic validation.
- Partial unique indexes limit `Payment` attempts with status `pending` and
  `succeeded` to one each per `Order`.
- UUIDs are internal primary keys; normal public access to order status requires
  the `public_order_number` and either matching canonical ownership or a
  capability whose raw value is not stored. Exact demo additionally requires
  `portfolio_runtime` and the capability; the shared JWT is not owner proof.
- Canonical role and activation authority comes from PostgreSQL through
  `/api/v1/auth/me`, never from frontend JWT decoding.
- Account reads require strict canonical Bearer and a normal-runtime owner
  predicate; exact demo rejects the shared identity before Order SQL. An Order
  capability provides no account authority or administrator bypass.
- Customer and auth state use current-session storage only. No Bearer token,
  Order capability, or Checkout URL is placed in a URL, Router state,
  `localStorage`, rendered DOM, or application log.
- Secrets do not enter the repository, the frontend image, or logs.

## 10. API Scope

The public scope includes a health check, categories, menu, quoting, order
creation, provider-selected Checkout initiation, restricted status retrieval, and the
implemented provider-facing Stripe webhook. `POST /api/v1/orders` does not
create a payment. Order creation, public status, and Checkout advertise
`UserBearer OR anonymous`; an absent Bearer uses the guest path, while a valid
canonical User may own or access its Order in normal runtime. Exact demo
creation is unowned, and status plus Checkout require the independent
`X-Order-Access-Token` despite the shared JWT. Checkout still requires
`Idempotency-Key`;
the path parameter is the returned public number, not an internal UUID.
`POST /api/v1/orders/quote` has no security requirement.
`POST /api/v1/stripe/webhook` requires a valid Stripe signature and is
intentionally absent from OpenAPI.

The implemented unified identity scope includes `POST /api/v1/auth/register`,
`POST /api/v1/auth/login`, and `GET /api/v1/auth/me`. The former backend
administrator login and me aliases are not mounted and intentionally return 404.
The administrator scope includes order list and detail, fulfilment status
changes, category and menu-item management, four protected analytics endpoints
for the six basic KPIs, exactly three protected CSV exports, and super-admin-only
`GET /api/v1/admin/users` and `PATCH /api/v1/admin/users/{user_id}/role`. All
operational contracts use database-backed unified User role checks and canonical
`UserBearer`.

The account scope contains exactly strict-`UserBearer`
`GET /api/v1/account/orders` and
`GET /api/v1/account/orders/{public_order_number}`. It has no anonymous or
alternate bearer scheme, ownership claim, mutation, or guest-capability bypass.
No other Stage 16E route is introduced.

Exact contracts, response codes, and the access policy will be defined in the
stages that implement the relevant features. The context document is not yet a
frozen OpenAPI specification.

## 11. Matters Resolved Before the Data Model

- O-002 separates storing `Order` from creating `Payment` and a Stripe Checkout
  Session and defines retry idempotency.
- O-003 defines a separate access token, storage of only its hash, and a minimal
  public status contract.
- O-001 together with D-012, D-013, and D-016 defines independent status
  lifecycles, cancellation rules, and `Order 1:N Payment` invariants.
- D-017 defines the shared serialization point, the `Order -> Payment` lock
  order, and the transaction boundary relative to Stripe.
