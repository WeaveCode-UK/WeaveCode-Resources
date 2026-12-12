# From a counter promise to an acceptance test

A shop offers free delivery on orders of £500 or more. A customer reaches exactly £500 and sees a £15 fee. The owner asks for a price fix. How can an agent change delivery without touching product prices?

This exercise turns a small request into a reproducible failure and a handover for independent review. Business owners can use the table and [delivery record](RECORD.md) with a developer. The optional local lab needs Python 3.9 or later and no external packages.

## 1. Agree the outcome before editing

Use the [planning skill](skills/weavecode-plan-change/SKILL.md) in a compatible agent or paste its instructions alongside the request. Replace sensitive data with fictional examples for a real task.

> When preparing a quote, charge £15 delivery if the goods subtotal is below £500. At £500 or above, charge zero. Keep the existing input checks. Give me a plan and test cases. Leave the files untouched for now.

| Subtotal | Input in pence | Expected delivery | Reason |
| --- | --- | --- | --- |
| £499.99 | 49999 | £15 | Protect the lower band |
| £500.00 | 50000 | Zero | Reproduce the complaint |
| £500.01 | 50001 | Zero | Protect the upper band |

The example calls minor units `cents`. Treat one unit as one penny in this exercise. The function returns the fee alone. Discounts and payment methods are outside this task. In a real project, clarify when to apply discounts if the answer changes the fee.

## 2. Reproduce the complaint

Open a terminal at the root of this kit, alongside the `lab` folder. Work on a copy. On Windows, substitute `py -3` for `python3` if needed. Read downloaded code before running it.

```sh
python3 -B lab/verify.py baseline
python3 -B lab/verify.py request
```

On the original files, the first run confirms the old behaviour in nine cases. The second checks the new request and fails one case with exit status 1. Find `50000 -> 1500  [expected 0]`. You can now see exactly where the existing behaviour and the new requirement differ.

## 3. Keep the edit small

If you use Git, inspect `git status --short`, record the starting revision with `git rev-parse HEAD` and work on a separate branch. Preserve other people's changes. For a plain folder, keep a separate original copy.

> Change only lab/quote.py to satisfy the three examples. Leave the verifier untouched. Run python3 -B lab/verify.py request. Show the change and actual results, including failures and anything you could not run.

Inspect all changed and new files before committing. In Git, stage just the intended edits, check `git diff --cached` and identify the commit to be reviewed.

## 4. Get a fresh review

In a new session, pass the criteria, starting revision, change and tests to the [review skill](skills/weavecode-review-change/SKILL.md). Ask the reviewer to choose one more input. They should test `request` against the edited file. The old baseline now fails at the boundary for an expected reason.

Run `python3 -B lab/verify.py solution` to check [the reference answer](../lab/solution/quote.py). This runs a separate file. A 9/9 here verifies only the reference.

## 5. Hand over a result the owner can check

Complete the [record](RECORD.md). In a real system, have the owner try the three quotes in a test environment and check the confirmation too. Reopen the case if the displayed price differs. The exercise tests one function. The screen, payment and permission to release each need separate checks.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
