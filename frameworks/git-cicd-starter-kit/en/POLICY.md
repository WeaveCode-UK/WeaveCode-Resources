# Collaboration policy

[Overview](README.md) · [Português (Brasil)](../pt-BR/POLICY.md)

Copy and adapt this template. Keep the agreed version in the project.

- Integration branch ___ (for example `main`). People authorised to merge ___.
- Short branches by task such as `fix/booking-deadline`, `feat/reschedule`, `docs/booking-rule`. Each worktree has an owner ___ and allowed paths ___.
- Each commit covers one coherent change. Review staged differences and keep regression tests. Record the SHA.
- A PR includes observable behaviour, evidence, limitations and recovery plan. Authors cannot independently approve their own work. On a solo project, record the review gap.
- Merge method ___ · reviewers ___ · required checks ___ · response target ___ · exceptions authorised by ___ and logged in ___.

## Branch protection checklist

- [ ] Check permissions and features available on the current plan and repository.
- [ ] Require a PR and, where a team exists, independent approval. Revisit approvals after new commits.
- [ ] Select unique check names with verified sources after an actual run. Check GitHub’s merge queue if the project uses it.
- [ ] Restrict direct pushes, history rewrites, deletion and administrative exemptions.
- [ ] Protect workflow changes. Use a disposable PR to confirm that failure blocks integration and the fix unblocks it.
- [ ] Review access and exceptions on ___.

Prefer minimal permissions and disposable runners. Isolate self-hosted runners, avoid persistent credentials and discard the environment between runs. Keep untrusted code off internal machines. Run external PR checks without secrets or write privileges.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
