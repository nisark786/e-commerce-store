# Test and release gates

Canonical local scripts established in P03: bootstrap, start, seed, lint, build, unit, integration, e2e, load and teardown (non-destructive by default). Rust: cargo fmt --check, cargo clippy --workspace --all-targets with warnings denied and compatible features, cargo test --workspace, real isolated PostgreSQL integration and property tests. Web: frozen pnpm install, Astro check, strict TS, lint, component tests, production build, Playwright browser tests. CI uses least privilege, pinned actions, dependency and secret scanning, empty and representative upgrade migrations, contract drift checks.

Acceptance scenarios (map IDs to actual test files and evidence):
A01 buyer register/login/logout/reset, session expiry, CSRF and cross-role/resource denial.
A02 seller onboarding, approval, listing publication, invalid media and cross-seller mutation.
A03 search, facets, variant and deterministic paging, hidden listing exclusion, wishlist.
A04 cart guest merge, server price tampering, last-unit concurrent reservation, promotion limit, expiry/replay.
A05 checkout success/decline/timeout/duplicate/out-of-order/late signed event, one financial effect, balanced totals, no raw card data.
A06 multi-seller split shipments, order history, cancellation, invalid transitions, return/restock once and refund caps.
A07 seller statements and payouts reconcile, immutable journal, duplicate payout rejection, support privilege boundaries and admin audit.
A08 verified-purchase review eligibility, moderation, abuse appeal, PII-free event and metric fixtures.
A09 responsive desktop/mobile, keyboard/focus/labels/contrast and screen-reader checks; accessible error states.
A10 dependency/security audit, secret scan, authorization matrix, injection/upload/rate limit cases, migration and restore.
A11 load, failure recovery, job idempotency, data consistency under contention.
A12 fresh-clone bootstrap and demo with synthetic accounts; production config fails closed; runbook and rollback exercise.

Initial performance targets (not claims): on documented reference machine, seeded 10k products/30k offers; warm read API p95 <= 300 ms and checkout server processing p95 <= 800 ms excluding external network under 50 concurrent users, error rate < 1% excluding expected business rejections, no lost/duplicate financial effects or oversell. Browser target LCP <= 2.5s, CLS <= 0.1, INP <= 200ms when measurable; record lab vs field and unavailable measurements. Report workload, hardware, tools, duration, percentiles and limitations. Change budgets only through justified ADR, not to hide regressions.

Release gate: all mandatory tests with actual evidence; zero open high/critical correctness or security defects; explicit skipped checks and independence gaps; no fake coverage or certifications. Owner-only production authorization and provider/legal verification remain pending even if local release candidate passes.
