# From a failing test to an independent review

**[Download English ZIP](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/07-git-cicd-starter-kit-en-1.1.0.zip)** · [Overview](README.md) · [Português (Brasil)](../pt-BR/GUIDE.md)

A visit starts at 10 am and takes two hours. The customer can stay home until noon, inclusive. The fictional calendar rejects it. Fix the rule, keep the regression test and prepare a review.

Git tracks versions locally. GitHub hosts repositories, reviews and checks. You can complete the first three steps without an account or any uploads.

## 1. Reproduce in a disposable copy

Install [Git](https://git-scm.com/downloads/) 2.28 or later and [Python](https://www.python.org/downloads/) 3.9 or later. On Windows, use Git Bash and replace `python3` with `py -3` if needed. Copy the [demo](../demo/) directory into an empty folder outside any repository. Open a terminal in the folder containing `demo/`. If you have no commit identity, set one after `git init` with `git config --local user.name "Your name"` and `git config --local user.email "you@example.com"`. Use an identity suitable for the project's visibility.

Run one line at a time. Before each commit, inspect the staged changes with `git diff --staged`. The first commit is a local baseline with a deliberate defect.

```sh
git --version
python3 --version
git init -b main
git status --short
git add demo/booking.py demo/test_booking.py demo/fix.patch
git diff --staged --check
git diff --staged
git commit -m "test: reproduce the booking boundary regression"
git switch -c fix/booking-deadline
python3 -B -m unittest discover -s demo -v
```

Expect four tests and exactly one failure, `test_finishes_at_deadline`. Read the [test](../demo/test_booking.py) and [rule](../demo/booking.py). The arguments represent minutes. Starting at 600 and working for 120 minutes meets the deadline of 720. If anything else fails, use the [triage checklist](OPERATIONS.md) first.

## 2. Fix and capture evidence

Read [fix.patch](../demo/fix.patch). The change allows equality at the deadline. Run the next steps from the same directory. Continue to the commit only if all four tests pass. Apply the patch once to a fresh copy.

```sh
git apply --check demo/fix.patch
git apply demo/fix.patch
python3 -B -m unittest discover -s demo -v
git diff --check
git diff -- demo/booking.py
git add demo/booking.py
git diff --staged
git commit -m "fix: accept a booking that ends exactly on time"
git rev-parse HEAD
```

Record the full commit identifier and four test results. These checks establish the time rule for the cases covered. Two people competing for the last slot would need a different test.

## 3. Get an independent review

Choose an unused sibling directory. A separate worktree lets a reviewer inspect the same commit in a clean workspace. The two worktrees share Git history and references.

```sh
git worktree add --detach ../booking-review HEAD
git worktree list
git -C ../booking-review rev-parse HEAD
```

The reviewer opens a terminal in `../booking-review`, compares identifiers and runs `python3 -B -m unittest discover -s demo -v`. Ask them to review `git diff main...HEAD` and propose another case such as finishing one minute late. For parallel edits, assign separate scopes and one branch per task with `git worktree add -b docs/booking-rule ../booking-docs HEAD`. Remove the review tree with `git worktree remove ../booking-review` only after the reviewer confirms they have finished and the tree is clean.

## 4. Optional GitHub collaboration exercise

1. Use an empty training repository, preferably private, with no initial README. Install the [GitHub CLI](https://cli.github.com/). Use `gh auth login --web` and `gh auth status` on your own device. For Git over HTTPS, configure the helper with `gh auth setup-git`. SSH is another option if supported by your team. Keep passwords and tokens out of URLs and conversations.
2. Inspect history and tracked files. Keep credentials, personal data and machine settings out of Git. If a credential reached history, pause the push, notify the owner and revoke or rotate it. Adding an ignore rule alone would leave the previous version in history.
3. Set the correct address with `git remote add origin REPOSITORY_URL` and inspect `git remote -v`. The lab baseline includes the deliberate defect. With authorisation, publish it with `git push -u origin main` and the fix with `git push -u origin fix/booking-deadline`. Keep the lab separate from production branches.
4. Open a pull request from `fix/booking-deadline` into `main` using the [PR template](PULL_REQUEST.md). This exercise uses `main` and a temporary branch. The article’s walkthrough uses `develop` as the integration branch. In that layout, target `develop` instead. After review, merge under the [policy](POLICY.md). Use a separate PR to configure checks in the next step. The first commit preserves the failing test.

## 5. Activate checks only in the authorised lab

The examples remain inactive in the kit. Copy [checks.yml.example](../workflows/checks.yml.example) and [rehearse.yml.example](../workflows/rehearse.yml.example) into the lab's `.github/workflows/` folder, dropping only the `.example` suffix. Review permissions, the `demo/` path, runner costs and the official checkout action version. Keep the full commit pin and check for updates before adoption.

- The first workflow runs tests for pull requests targeting `main`, pushes to `main` and GitHub’s merge queue. Observe the actual remote check name and revision before making it required. Record both the proposed SHA and simulated merge SHA when they differ.
- The second is a manual rehearsal. Once the workflow exists on the default branch, select `main` in Actions, enter the full SHA of that revision and check the summary. An incorrect SHA should fail. The workflow ends after the tests without deploying.

Continuous integration checks changes frequently. Continuous delivery keeps a candidate ready for release. Continuous deployment automatically ships eligible changes to production. This lab covers CI and a candidate check. For real delivery, use the [release and recovery checklist](OPERATIONS.md).

To delegate a review, supply the [review skill](skills/git-delivery-review/SKILL.md) together with a redacted diff and results.

## Documentation

[Git](https://git-scm.com/downloads/) · [Worktrees](https://git-scm.com/docs/git-worktree) · [GitHub CLI](https://cli.github.com/manual/gh_auth_login) · [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) · [Actions security](https://docs.github.com/en/actions/reference/security/secure-use) · [Branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [actions/checkout v6.0.2](https://github.com/actions/checkout/releases/tag/v6.0.2)

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
