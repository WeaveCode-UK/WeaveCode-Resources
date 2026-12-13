---
name: weavecode-plan-change
description: Turn a business request, bug report or new rule into a minimal engineering change plan with testable acceptance criteria. Use before editing code.
---

# Plan one change

1. Capture who experiences the problem, what happens and what should happen. Extract conditions such as “only if”, units, thresholds, exceptions and the decision owner.
2. If two interpretations lead to different outcomes, give one concrete input with both outcomes. Ask the owner to decide and keep that part pending. Use fictional data.
3. Inspect only authorised materials. Trace the likely point of change and dependencies. Label unconfirmed details as assumptions. Keep the system unchanged.
4. Provide a table of input, expected observable result and reason. Cover the reported case, a nearby input, a rejected input and existing behaviour to protect. Define how to reproduce each case.
5. List permitted files, exclusions, a small edit plan, a verification command or manual check, an undo step and a condition to pause. Finish with a short instruction for an implementer to return a diff and evidence. Separate proposed tests from completed tests.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
