# Delivery roles and decisions

[Overview](README.md) · [Português (Brasil)](../pt-BR/OPERATIONS.md)

## Responsibilities

| Role | Instruction | Evidence to leave |
| --- | --- | --- |
| Orchestrator | Assign a single owner, dependencies and write scope to each task. Resolve overlap before parallel work. | Task, dependency and worktree map |
| Executor | Reproduce the problem, make a minimal change and run focused and broader checks. | Diff, SHA and before/after results |
| Auditor | Start an independent session on the same SHA, check the original rule, read the diff and try a missing case. | Verdict, evidence, risk and next test |
| CI/CD dispatcher | Match reviews, branch, checks and authorisations. Pause when the candidate changes. | Integration record and separate release decision |

## When CI fails

- [ ] Capture run, event, branch, tested SHA, first useful error and environment version. Omit secrets.
- [ ] Classify setup, version, permission, business rule, intermittent failure or external outage.
- [ ] Reproduce the same command locally in a clean copy. For CI-only failures compare OS, dependencies and test data.
- [ ] Keep a minimal case. Fix the cause and retain the regression test. Document the reason for any rerun.
- [ ] Request new review and checks for the updated SHA. Record open items and owner.

## Release and recovery record

- [ ] Implementation ___ · SHA ___ · local tests ___.
- [ ] Review ___ · owner ___ · independent evidence ___.
- [ ] Integration ___ · remote checks ___ · merged SHA ___ · verifiable artefact ___.
- [ ] Release ___ · exact candidate ___ · environment ___ · authorisation ___ · window ___ · observer ___.
- [ ] Recovery prepared ___ · stable version ___ · data compatibility ___ · tolerable loss ___.
- [ ] Deployment ___ · time ___ · functional test ___ · errors, latency and observation window ___.

If threshold ___ is exceeded, pause the rollout. Record impact, preserve evidence and notify ___. The owner decides whether to return to a known artefact, open a corrective PR or run an approved data recovery. Reconcile recent transactions before restoring data. Recheck the user journey and record outcome, time and recurrence prevention.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
