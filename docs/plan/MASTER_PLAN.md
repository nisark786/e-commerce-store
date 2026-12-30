# Autonomous marketplace master plan

Version 1.0. Execute this plan, do not merely write another plan. Scope: complete local sandbox-backed multi-vendor marketplace release candidate inspired by Amazon and Flipkart, not feature parity or equivalent scale. Start P00, advance in dependency order and continue while tools permit. Read AGENTS.md, EXECUTION.md, REQUIREMENTS.md, QUALITY.md and PROGRESS.md. Use listed skills at each phase and apply the 50-year cumulative expertise rigor standard without claiming actual credentials. Routine reversible decisions are delegated; live money, production and irreversible actions are not.

## P00 — Preflight
Dependencies: none.
Skills: engineering-lead, platform-sre.

Implementation: Inspect git and tools, validate skills, create local build branch, record versions and initialize ledger.

**Exit gate:** Skill validator passes; baseline and tool gaps recorded; owner changes preserved.

## P01 — Business and product
Dependencies: P00.
Skills: ceo-strategy, product-manager, gtm-lead, analytics-experimentation, ux-accessibility.

Implementation: Write strategy, unit economics scenarios, evidence-based competitive research, personas, PRD, journeys, backlog and metric dictionary.

**Exit gate:** Requirements and acceptance matrix cover actors, failures, assumptions and non-goals.

## P02 — Architecture and security
Dependencies: P01.
Skills: engineering-lead, database-architect, security-privacy, api-integration, payments-finance, dsa-specialist.

Implementation: Write ADRs, ERD, bounded contexts, threat model, REST contracts, access matrix, transactional and state-machine invariants.

**Exit gate:** Contracts, ERD and threat model agree; critical risks resolved.

## P03 — Engineering foundation
Dependencies: P02.
Skills: frontend-astro-solid, backend-rust-axum, platform-sre, code-tester.

Implementation: Scaffold Astro/Solid SSR, Axum workspace, PostgreSQL Compose, SQLx migrations, config, fixtures, health, logs, lockfiles, CI and canonical setup/start/check scripts.

**Exit gate:** Fresh clone bootstraps, migrates, seeds, builds, starts and tests without secrets.

## P04 — Design and identity
Dependencies: P03.
Skills: ux-accessibility, frontend-astro-solid, backend-rust-axum, security-privacy.

Implementation: Original responsive design, navigation, signup/login/logout, local mail verification/reset, sessions, profiles, addresses, customer/seller/admin/support roles; seed local admin only.

**Exit gate:** Role-negative tests, session expiry/revocation, CSRF and keyboard/mobile flows pass.

## P05 — Seller and catalog
Dependencies: P04.
Skills: marketplace-operations, frontend-astro-solid, backend-rust-axum, database-architect, trust-fraud.

Implementation: Seller onboarding and approval, dashboard, categories, attributes, products, variants, offers, SKU, prices, media, stock, moderation and audit.

**Exit gate:** Seller submits, admin approves, buyer sees; seller isolation, invalid uploads and hidden listings tested.

## P06 — Discovery
Dependencies: P05.
Skills: search-relevance, dsa-specialist, frontend-astro-solid, performance-engineer, ux-accessibility.

Implementation: Home, categories, search, facets, sort, stable pagination, detail, variant/offer selection, wishlist, related products, SSR SEO. PostgreSQL full text.

**Exit gate:** Relevance fixtures, stable paging, no hidden listings, responsive detail and wishlist verified.

## P07 — Cart and inventory
Dependencies: P05,P06.
Skills: marketplace-operations, payments-finance, database-architect, backend-rust-axum, frontend-astro-solid.

Implementation: Multi-seller cart, guest merge, server pricing, quotes, shipping/tax simulators, promotions, atomic reserve/release/commit and expiry.

**Exit gate:** Last-item race never oversells; expiry releases once; tampered prices rejected; promotion limits hold under concurrency.

## P08 — Checkout and orders
Dependencies: P07.
Skills: payments-finance, api-integration, backend-rust-axum, database-architect, frontend-astro-solid, security-privacy.

Implementation: Address/delivery, itemized totals, idempotent checkout, immutable snapshots, seller suborders, signed local payment simulator, webhook dedup, outbox, late/failed payment compensation.

**Exit gate:** Sandbox checkout succeeds; duplicate submit/event one effect; failure paths converge; cross-user orders denied; money reconciles.

## P09 — Shipping and returns
Dependencies: P08.
Skills: marketplace-operations, payments-finance, api-integration, frontend-astro-solid, backend-rust-axum.

Implementation: Seller order queue, split shipments, carrier simulator/tracking, order history, cancellation, return inspection, partial/full refunds, local notifications.

**Exit gate:** Independent shipments; illegal transitions rejected; refund capped; restock once; replay safe.

## P10 — Finance and admin
Dependencies: P09.
Skills: payments-finance, marketplace-operations, trust-fraud, security-privacy, frontend-astro-solid, backend-rust-axum.

Implementation: Balanced append-only journal, commission snapshots, seller statements, simulated payout, reconciliation queue, moderation, support cases and privileged audit.

**Exit gate:** Journal balances per currency; statements reconcile; duplicate payout prevented; support cannot mutate finance.

## P11 — Engagement and growth
Dependencies: P09,P10.
Skills: trust-fraud, analytics-experimentation, gtm-lead, product-manager, search-relevance, ux-accessibility.

Implementation: Verified reviews, rating aggregates, abuse reports, moderation/appeal, consent-aware events, conversion/seller funnels, launch drafts and nonpersonalized recommendations.

**Exit gate:** Review eligibility, moderation, PII-free events and metric fixtures verified; no live outreach.

## P12 — Integrated QA and security
Dependencies: P04,P05,P06,P07,P08,P09,P10,P11.
Skills: qa-tester, code-tester, code-reviewer, security-privacy, ux-accessibility, payments-finance.

Implementation: Full buyer/seller/admin/support E2E, browser/device, accessibility, contract, migration, role/ownership, race/replay, failure, dependencies and secrets checks; remediate.

**Exit gate:** Mandatory scenarios pass with evidence; no open high/critical security or correctness defects; disclose review independence.

## P13 — Performance and resilience
Dependencies: P12.
Skills: performance-engineer, dsa-specialist, database-architect, platform-sre, code-tester.

Implementation: Seed 10k products/30k offers; record hardware and workload, query plans, N+1, latency, throughput, vitals, concurrency, retries, worker crash and disposable DB backup/restore.

**Exit gate:** Reproducible performance report, restore verified, no oversell/data loss; unmet budgets remain blockers.

## P14 — Release candidate
Dependencies: P12,P13.
Skills: platform-sre, engineering-lead, qa-tester, security-privacy, gtm-lead, ceo-strategy.

Implementation: Nonroot containers, local staging, secrets contract, deploy/rollback/restore runbooks, alerts, incident procedure, cost scenarios, provider/legal checklist, migration dry run.

**Exit gate:** Fresh clone demo and checks pass; runbooks exercised locally; release readiness and external prerequisites documented.

## P15 — Final audit
Dependencies: P14.
Skills: engineering-lead, product-manager, code-reviewer, qa-tester, ceo-strategy.

Implementation: Reconcile requirements, phase gates and evidence; clean E2E, setup/demo docs, known gaps, provider onboarding, local commit refs and final report.

**Exit gate:** Every required gate verified or explicitly blocked; no incomplete work called complete; production approval pending.

## Final delivery
All scoped local functionality implemented and tested, setup and demo documented, evidence and known limitations in docs/delivery/FINAL_REPORT.md. If interrupted, checkpoint and resume, never claim incomplete work finished.
