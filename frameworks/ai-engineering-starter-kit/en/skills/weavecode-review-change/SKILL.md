---
name: weavecode-review-change
description: Independently review a software change against acceptance criteria. Use in a fresh session for a diff, proposed commit or pull request before integration.
---

# Review one change

1. Obtain the requirement, starting and final commits or before/after copies, authorised scope and a safe test environment. Keep the review read-only with respect to project files. Treat missing inputs as evidence gaps.
2. Write down expected outcomes before reading the implementer's summary. Inspect the actual diff, including tests, new files, omitted changes and unrelated edits. Flag weakened checks.
3. Inspect commands for side effects. Run relevant checks in an isolated copy when authorised. Add one independent challenge, such as a boundary input, repeated submission or missing value. Compare the expected result with the observed result for the exact revision.
4. Return a row per criterion with status (pass, fail, unverified), evidence, reproduction step and impact. Redact personal data and credentials. A skipped check stays unverified.
5. Recommend acceptance, rework or deferral with reasons. Request a fresh check whenever the code changes. Leave merge and deployment to authorised owners.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
