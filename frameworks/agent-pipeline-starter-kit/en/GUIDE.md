# Plan an agent pipeline

**[Download English ZIP](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-en-1.2.0.zip)** · [Overview](README.md) · [Português (Brasil)](../pt-BR/GUIDE.md)

A shop wants free delivery on orders of $500 or more. Can the developer calculating the fee and the person writing the basket message work in parallel? Yes, once both know what happens at exactly $500. This exercise shows where to split the work and where to bring the changes together.

## Run the pipeline without an AI coordinator

The scheduling rules determine what to start, review or retry. The script stores progress. This example also uses two local programs for the worker and reviewer roles. You can replace those two programs with agents and keep the same coordinator.

From the kit directory, use Python 3.9 or later. On Windows, substitute `py -3` for `python3` if needed.

```sh
python3 -B orchestrate.py en/matrix.json --run demo-en
```

Open `demo-en/status.md`. The worker gets the fee wrong on its first attempt. See [how the script recovers B without repeating C](ORCHESTRATOR.md). Use a separate run directory for each matrix and language.

## Check the planned order

Open a terminal at the root of this kit, alongside `check_matrix.py`. Use Python 3.9 or later. No extra packages are needed. On Windows, substitute `py -3` for `python3` if necessary.

```sh
python3 -B check_matrix.py en/matrix.json
python3 -B test_matrix.py
```

The [worked matrix](matrix.json) describes a fictional shop. Its paths refer to files in an imaginary project. The checker `check_matrix.py` only reads the JSON and computes a possible order. It never opens the paths listed, calls models, runs project commands or creates branches.

The plan takes three rounds if each task passes first time. The live example takes four because B deliberately fails its first review.

| Expected round | Decision |
| --- | --- |
| 01 · A | Specify a fee of 1,500 cents below 50,000 and zero from that point onwards. |
| 02 · B + C | After A is accepted and integrated, B changes the calculation and C writes the notice. Their shared file is read-only. |
| 03 · D | After B and C are integrated, check the basket totals and the notice together. |

To try a failure, copy the matrix to `my-matrix.json` at the root. Add `"src/fee.py"` to C's reads. Run `python3 -B check_matrix.py my-matrix.json`. The program exits with status 1 and reports a conflict between B and C. If C needs B's code, set `"after": ["B"]` for C and check the new sequence. If C needs only the specification, remove the extra read. Even with parallelism set to one, declare the actual dependencies.

## Create your matrix

Replace the rows in your copy. Use JSON without comments. Each task, or *chunk*, should have an outcome someone else can test.

The auditor’s verdict here corresponds to the audit report in the article. A blocked task is an *impasse*. In a Git project, the isolated workspace is a *worktree*.

| Field | How to fill it in |
| --- | --- |
| `parallelism` | A positive top-level integer limiting tasks per proposed round. Start with two if review capacity allows. |
| `chunks` | A list of 1 to 100 tasks. Follow the example for required fields. |
| `id`, `source`, `task` | A unique ID of up to 32 characters, starting with an uppercase letter followed by uppercase letters, digits, hyphens or underscores. Include the originating requirement and a concrete task. |
| `owner`, `risk`, `model` | Responsible person, risk and model profile. These are descriptive text fields. |
| `limit` | A positive integer estimating this task's context budget in tokens. The team tracks usage. |
| `after` | Direct predecessor IDs. Use `[]` if there are none. |
| `reads`, `writes` | Lists of literal project-relative paths with forward slashes. Declare at least one path. A directory covers its descendants. |
| `accept`, `check` | Observable outcome and the procedure for verifying it. |

The checker detects invalid IDs, missing dependencies, cycles and declared write/read or write/write conflicts, including directory overlap and case differences. It cannot detect omitted dependencies, symbolic links, contract changes or contention for services, environments and databases. A responsible person must verify the plan and actual access.

## Assign work

Six roles do not require six AI sessions. The coordinator skill helps a person or an agent set up and oversee the script. The queue runs by itself. Choose one language. Open each instruction in a compatible agent or paste its body into a dedicated session. One person can cover several roles. Assign independent review to someone other than the author.

1. [Interviewer](skills/weavecode-pipeline-interview/SKILL.md) records decisions and examples.
2. [Manager](skills/weavecode-pipeline-plan/SKILL.md) breaks the work into tasks and requests an audit of the matrix. In the article, the orchestrator coordinates the creation of the matrix and the manager resolves impasses. In a small pipeline, one person can do both.
3. [Orchestrator](skills/weavecode-pipeline-coordinate/SKILL.md) checks the scheduling rules and handles exceptions flagged by the script.
4. [Executor](skills/weavecode-pipeline-execute/SKILL.md) makes each change in a separate branch and worktree.
5. [Auditor](skills/weavecode-pipeline-audit/SKILL.md) verifies the exact revision in a fresh session.
6. [Dispatcher](skills/weavecode-pipeline-dispatch/SKILL.md) tracks the pull request, checks and decisions on integration and release.

For a small edit with a stable rule, try a lower-cost model already evaluated on that work. For concurrency, hard-to-reverse changes or ambiguous rules, choose an experienced reviewer and a model with demonstrated ability on similar reasoning. When the budget cannot fit the files, split the task. Reconsider the plan or model if a failure persists. The script blocks the task after three rejections. A pending business decision needs its owner.

## Resume without relying on chat history

The script saves progress automatically. To track outside decisions, copy the [execution and audit record](RECORD.md) per task. Only the orchestrator updates the overall state. Store evidence in an authorised location. When resuming, confirm the base, current revision, latest review and dependency status before starting another group.

Suppose B charges $15 delivery at exactly $500. The auditor sends B back with the input and observed result. C can progress if it remains independent. D waits for B to be corrected, reviewed again and integrated alongside C. On resumption, check for totals of $514.99, $500.00 and $500.01 across the three subtotals in the matrix. The drop at the threshold is a useful reason to check the whole basket.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
