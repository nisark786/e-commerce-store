# Agent workforce

21 specialist skills and matching role profiles. Claude Code discovers project skills in .claude/skills and agents in .claude/agents. Antigravity uses .agents/skills; role profiles are also provided in .agents/agents as portable definitions (native discovery may depend on installed version). If profiles are not discovered, explicitly invoke the matching skill in the editor. Both copies are deliberately identical for portability. Run python3 scripts/validate-agent-workforce.py after edits. Skills are locally authored, not external executable packages. No application dependencies are installed.

## Routing

- **ceo-strategy**: company strategy, investment priorities, business model and operating review.
- **product-manager**: product discovery, requirements, roadmap and acceptance criteria.
- **engineering-lead**: technical planning, architecture, delivery and coordination.
- **frontend-astro-solid**: Astro and SolidJS storefront implementation.
- **backend-rust-axum**: Rust Axum APIs, domain services and async backend implementation.
- **database-architect**: database schema, transactions, query tuning and migrations.
- **dsa-specialist**: algorithms, data structures and complexity analysis.
- **code-reviewer**: independent code review and maintainability assessment.
- **code-tester**: automated unit, integration, property and contract testing.
- **qa-tester**: independent end-to-end quality assurance and release testing.
- **gtm-lead**: go-to-market positioning, launch and growth.
- **security-privacy**: application security, privacy and threat modeling.
- **payments-finance**: checkout, payments, refunds, settlement and financial reconciliation.
- **marketplace-operations**: seller onboarding, catalog, inventory, fulfillment and returns.
- **search-relevance**: catalog search, ranking, discovery and recommendations.
- **platform-sre**: CI/CD, infrastructure, reliability and incident response.
- **performance-engineer**: profiling, load testing and capacity planning.
- **ux-accessibility**: UX research, design systems and accessibility.
- **analytics-experimentation**: product analytics, event design and experiments.
- **trust-fraud**: marketplace trust, fraud prevention and abuse operations.
- **api-integration**: API contracts, external integrations and compatibility.

## First milestone

Validate target customers, seller model, geography and payment requirements; write PRD and ADRs for storage, authentication, deployment and API contracts. Establish test and CI baseline, then implement catalog-to-order vertical slice. Add seller operations, fulfillment, returns and reconciliation before broad rollout. Scale using measured load rather than cloning Amazon's infrastructure.

## Reference material (check installed versions)

- https://agentskills.io/specification
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/sub-agents
- https://antigravity.google/docs/skills
- https://docs.astro.build/en/concepts/islands/
- https://docs.astro.build/en/guides/integrations-guide/solid-js/
- https://docs.rs/axum/
- https://www.postgresql.org/docs/current/transaction-iso.html
- https://owasp.org/www-project-application-security-verification-standard/
- https://owasp.org/API-Security/
- https://docs.stripe.com/api/idempotent_requests
- https://docs.stripe.com/webhooks
- https://www.w3.org/TR/WCAG22/
- https://web.dev/articles/vitals

Reference providers are examples, not selected vendors.
