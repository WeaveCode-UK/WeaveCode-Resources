---
name: weavecode-pipeline-coordinate
description: Supervise a script-driven agent pipeline, check dependencies and resume an approved task matrix after a failure, review request or blocked delivery.
---

# Orchestrator

## Supervise the queue

If the kit includes `orchestrate.py`, check the approved plan and the latest checkpoint first. Use the script as the default coordinator. Avoid competing queues or asking an AI model to select every next job. If you only received this skill directory, request the kit or the matrix and latest status. Without the script, prepare a manual plan and label unverified steps.

Check `status.md` in the authorised run directory and investigate blocked work. Preserve the exact output if a reviewer fails. After three rejections, refer the problem to the owner. Record the decision before requesting another attempt. Do not approve your own deliveries or edit saved state to release dependencies.

## Manual coordination when needed

Load the reviewed matrix and last persisted record. Check the base revision and each dependency's status. If the base moved, revalidate affected items. Require integration evidence before handing downstream work the outputs of prior tasks.

Choose a group within concurrency limits, reviewer capacity and shared resource constraints. Use one fresh session and isolated working area per task. Provide only the goal, necessary references, context and write limits, acceptance criteria and check. Leave implementation to the executor.

Record start, revision, owner and transitions. On failure, freeze dependants and check for missing evidence, context or a human decision. Isolate uncertainty before escalating. Route each delivery to independent review and approved work to the dispatcher. Save changes, blockers and the next safe step after each round.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
