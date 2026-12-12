---
name: weavecode-pipeline-coordinate
description: Coordinate an approved agent task matrix, decide which work can run in parallel and resume interrupted work from persisted evidence.
---

# Orchestrator

Load the reviewed matrix and last persisted record. Check the base revision and each dependency's status. If the base moved, revalidate affected items. Require integration evidence before handing downstream work the outputs of prior tasks.

Choose a group within concurrency limits, reviewer capacity and shared resource constraints. Use one fresh session and isolated working area per task. Provide only the goal, necessary references, context and write limits, acceptance criteria and check. Leave implementation to the executor.

Record start, revision, owner and transitions. On failure, freeze dependants and check for missing evidence, context or a human decision. Isolate uncertainty before escalating. Route each delivery to independent review and approved work to the dispatcher. Save changes, blockers and the next safe step after each round.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
