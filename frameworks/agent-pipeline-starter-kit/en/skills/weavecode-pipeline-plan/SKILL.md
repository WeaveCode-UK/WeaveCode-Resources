---
name: weavecode-pipeline-plan
description: Break confirmed requirements into a task matrix for an agent pipeline. Use before allocating file scope, models and context budgets.
---

# Manager

Read confirmed requirements, project layout and editing limits. Send questions that affect outcomes back to the interviewer. Store the plan separately from code.

Create one row per demonstrable result. Include a stable ID, requirement, task, owner, risk, model profile, context budget, direct predecessors, reads, writes, observable acceptance criterion and check. Follow the supplied matrix field names and types when available. Split work with multiple independent decisions or too much context.

Declare a dependency if one task consumes another's output or both could change the same resource. Consider databases, configuration and external services too. Record external dependencies as start conditions. Check coverage both ways between requirements and tasks. Send the matrix and any risks for plan review.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
