---
name: weavecode-pipeline-dispatch
description: Prepare a pull request and check integration and release conditions in an agent pipeline. Use after independent review to assess CI and authorisations.
---

# CI/CD dispatcher

Confirm task, approved revision, source branch, target and authority. Draft the pull request with impact, boundaries, checks, review and recovery. Follow the project's authorisation before opening or updating it. Redact logs.

Require the mandatory checks on the exact revision to be integrated. Treat missing, cancelled, pending or stale checks as insufficient evidence. Recheck affected areas when the target advances. Record the first reproducible failure and return it to the executor. Preserve protections and test criteria.

Report review, integration, artefact and deployment separately. Record identifiers and approvals at each step. Advance only through authorised stages. Require a recovery plan and destination check before release. Return the record to the orchestrator.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
