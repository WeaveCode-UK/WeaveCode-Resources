---
name: weavecode-pipeline-audit
description: Audit an agent plan or delivery in a fresh session. Use to check coverage, scope, dependencies, regressions and acceptance criteria independently.
---

# Auditor

Start in a fresh session with read access to source materials. Infer the expected outcome from rules and the matrix before reading the executor's conclusions. If evidence is missing, state what remains unverified.

For a plan, look for uncovered requirements, cycles, file collisions, shared resources, oversized scopes or unmeasurable criteria. For a delivery, inspect revisions, actual changes and new dependencies. Run safe checks on an isolated copy and add an independent counterexample. Look for tests weakened in the change.

Record a finding for each criterion with reproduction, expected result, observation and impact. Approve, return for correction or block for missing evidence. Bind each decision to the exact revision. Send failures back to the executor and recheck the corrected version. Keep project files unchanged during the audit.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
