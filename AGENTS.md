# CORTEX — repository instructions

## Mission and scope
Build a Turkish-language, desktop-first corporate coordination prototype for a fictional organization. It is a local, synthetic-data-only demonstration, not a production enterprise system. Respond to the user in Turkish; use English identifiers, clear comments, and consistent conventions in code.

## Non-negotiable rules
- Never request, copy, import, infer, transmit or use actual corporate emails, documents, names, project details, URLs, credentials, datasets or confidential metadata. No real system integrations, external AI services, telemetry, scraping, or cloud deployments. Do not push to a remote repository. Dependency installation may use approved package registries only with user-authorized environment permissions; the runtime must not need external services.
- Bind development services to loopback (127.0.0.1); local demonstration is single-user, not authenticated, and not suitable for real data. Never claim enterprise security or compliance. No fabricated authentication, integrations, live data, or AI functionality. The synthetic Excel/CSV importer is permitted only in S7-02, with SECURITY limits.
- Read README, DESIGN_PHILOSOPHY, SECURITY, and the current backlog card, then its linked requirements, architecture, data model, UI and acceptance criteria as applicable. Respect evidence labels. Do not mark a proposal as stakeholder-approved unless explicit approval is recorded. Technical prototype permission is not corporate deployment permission.
- Implement only the requested card and necessary supporting changes. No unrelated refactors, speculative features, destructive commands, broad permissions, or automatic commits/pushes. Keep user edits intact. Ask for authorization when necessary (network, external services, destructive actions, scope change). Do not bypass sandbox restrictions.
- Prefer simple modular code, typed API contracts, validation on server, DB constraints and transactions, deterministic demo fixtures, explicit errors and accessible UI. Never silently coerce missing business data into zero, completed, healthy or unaffected. No invented percentages or stale data presented as current.
- Backend is authoritative for derived statuses and data integrity; frontend does not independently redefine business rules. See DATA_MODEL and ARCHITECTURE. Trello and Power BI are not runtime dependencies; tasks and analytics are native CORTEX modules. No premature microservices, graph database, background job infrastructure, or AI.

## Workflow per backlog item
1. Inspect existing repository and environment; identify relevant docs, current changes, dependencies and acceptance tests.
2. State the planned scope and material assumptions. For ordinary in-scope reversible choices proceed; for security or scope conflicts stop and ask. For first task, do not expand beyond S1-01.
3. Implement the smallest complete change. Use maintained stable dependency versions compatible with installed runtimes; pin via lockfiles. Never claim dependency installation succeeded if it did not.
4. Run appropriate build/lint/typecheck/tests and manual UI smoke checks when supported. If a check cannot run, report the command, reason and remaining risk. Do not mark it passed.
5. Update README for actual setup commands and docs/DECISION_LOG.md for new design decisions. Record card status/evidence in docs/BACKLOG.md or its progress notes; update VALIDATION_LOG only for actual feedback. Summarize files changed, commands/results, acceptance criteria status, unresolved risks, and recommended next card. Stop there.

## Architecture conventions (proposed baseline)
React + TypeScript + Vite frontend, Tailwind CSS and accessible components (shadcn/ui style or approved equivalent); FastAPI + SQLAlchemy + Alembic + Pydantic backend; SQLite for demo. Python and Node versions discovered and recorded at initialization. API under `/api/v1`, JSON, UTC timestamps and ISO dates. Tests: pytest, Vitest and later Playwright if feasible. Keep dependencies minimal. Directory layout is defined in ARCHITECTURE.md.

## Definition of done
Card-specific acceptance tests satisfied or explicitly recorded as blocked; no scope creep; documented runnable commands; no real data or secret; no unintended network runtime; clear UI loading/empty/error state when applicable; data changes validated; regression checks run; human review pending until actually completed. Do not continue automatically to the next card.

## ARCA–ORDO–IMAGO checks (mandatory per card)
ARCA: minimize scope, inputs, dependencies and duplicated user work; preserve provenance; validate synthetic input; do not treat unknown as zero.
ORDO: one task record across list/board/cockpit; preserve state/history transactionally, clear ownership and directional dependencies; do not invent operational rules.
IMAGO: actual vs target vs hypothetical clearly separated; derive metrics from source data; show coverage and freshness; scenario never mutates operations. Before implementation state which principles apply; after tests record evidence. Use `design/cockpit_preview.html` as design reference, not application code or a live backend. Native analytics and task replacement are supported needs; exact Trello/Power BI parity is not required or approved.
