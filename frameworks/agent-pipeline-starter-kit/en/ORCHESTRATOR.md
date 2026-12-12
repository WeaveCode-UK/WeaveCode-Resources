# Run a pipeline without an AI coordinator

A shop promises free delivery on orders of $500 or more. The basket message is correct, but the calculation still adds $15 to an order worth exactly $500. **Which task needs another attempt?**

The script reads the dependencies in the [matrix](matrix.json) and the auditor’s verdicts to decide what can run next. Each attempt starts one process to do the work and a separate one to check it. In this exercise, both use local rules. Everything runs offline without an AI model, API key or extra packages.

## Run the example

Extract the ZIP and open a terminal in the folder containing `orchestrate.py`. Use Python 3.9 or later. On Windows, substitute `py -3` for `python3` if necessary.

```sh
python3 -B orchestrate.py en/matrix.json --run demo-en
```

Open `demo-en/status.md` to see the task table, event log and any requests for intervention. Look for these four rounds.

| Round | What happens |
| --- | --- |
| 1 | A sets delivery at $15 below $500 and zero from $500 upwards. The auditor approves the rule. |
| 2 | B calculates the charge while C writes the notice. The auditor approves C and rejects B for a deliberate error at the threshold. |
| 3 | Only B repeats the calculation. The auditor checks the correction. C remains approved. |
| 4 | Once both B and C have passed, D checks the basket totals against the notice. |

The outputs, verdicts and attempt history are in `demo-en/state.json`. Search for `totals` in the output of D. Amounts are in cents. For orders of $499.99, $500.00 and $500.01, look for totals of **51499, 50000 and 50001**. Adding one cent to the first order removes the entire delivery charge.

## Stop after the rejection and resume

Use a second folder to keep the first run intact. Each command with `--once` runs one execution and review cycle for each task ready at the start of that round.

```sh
python3 -B orchestrate.py en/matrix.json --run steps-en --once
python3 -B orchestrate.py en/matrix.json --run steps-en --once
```

Check `steps-en/status.md`. B needs a correction, C has passed and D is still waiting. Resume in the same folder without `--once`.

```sh
python3 -B orchestrate.py en/matrix.json --run steps-en
```

Check that B ran twice and C only once. To pause new rounds, create an empty file named `PAUSE` in the run folder. Remove it and repeat the resume command to continue. After three rejections or a processing error, the person responsible should investigate and follow the intervention instructions. Keep the history and submit the correction for fresh review.

## Try another project

The matrix describes work. It supplies no commands for the script to execute. The example makes no Git changes or deployments. To connect your own workers and reviewers, read the [adapter contract](../ADAPTERS.md) for `--executor` and `--auditor`. These programs may use AI and incur costs. The script still handles coordination.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
