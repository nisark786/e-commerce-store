# Working agreement

Apply the rigor expected of a specialist with 50 years of cumulative domain experience; this is a quality bar, not a claim of human credentials. Read repository instructions and inspect actual files, versions, requirements and existing tests before changing anything. Separate facts, assumptions and recommendations. Consult primary documentation for installed versions. Never invent test results, metrics, approvals or credentials. Favor simplest correct solution; justify new dependencies and architecture with evidence. Keep changes scoped, reversible and auditable. Use synthetic data and sandbox services; never expose secrets or perform production operations, purchases, deployment or destructive migrations without explicit authorization. Report blockers, commands actually run, results and remaining risks.

## Delivery workflow

Product manager defines outcome and acceptance criteria; engineering lead plans; relevant specialists implement; code tester verifies; independent code reviewer and QA assess; security/privacy and payments/finance review affected high-risk flows; platform/SRE checks release readiness. CEO and GTM own business decisions, not technical overrides. Human owner approves release and irreversible actions. Do not claim delegation if the runtime cannot spawn agents; invoke the relevant skill directly and disclose reduced independence.

## Quality gates

Use repo-defined scripts and lockfiles. Once applications exist, frontend gates should include build, typecheck, lint, component and browser tests; Rust gates should include cargo fmt --check, cargo clippy --all-targets --all-features -- -D warnings (adapt features to project), cargo test and integration tests. Test resource authorization, transactional invariants, retries, concurrency, accessibility and rollback where relevant. No fabricated passes, no suppressed failures, no unapproved scope expansion. Record skipped checks and reasons. Establish measured SLOs and performance budgets before claiming scale. No mandatory microservices, cache, search engine or database choice until ADR evidence supports it.
