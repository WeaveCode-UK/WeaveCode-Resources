# Agent Pipeline Starter Kit

**English** · [Português (Brasil)](../pt-BR/README.md) · [All resources](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/README.md)

**[Download English ZIP](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-en-1.2.0.zip)** · [User guide](GUIDE.md) · 06 · v1.2.0

## Who coordinates the pipeline when a script runs it?

The [Python orchestrator](../orchestrate.py) starts separate worker and reviewer processes. The matrix defines dependencies. The script schedules jobs, handles retries and saves progress. The offline example includes a deliberate delivery fee error and needs no AI model, account or API key.

Extract the ZIP and open a terminal in the directory containing the script. Use Python 3.9 or later. On Windows, substitute `py -3` for `python3` if needed.

```sh
python3 -B orchestrate.py en/matrix.json --run demo-en
```

Open `demo-en/status.md`. B and C start in the same round. Only B needs a second attempt. D waits for both approvals. Run the command again to verify that completed work is not repeated. Use separate run directories for different matrices, including the two languages.

- [Run, pause and resume](../en/ORCHESTRATOR.md)
- [Prepare a matrix and use the six skills](../en/GUIDE.md)
- [Connect your own workers and reviewers](../ADAPTERS.md#english)

### Local tests

```sh
python3 -B test_matrix.py
python3 -B test_orchestrate.py
```

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · [Credits and terms](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/docs/licensing/NOTICE.md#english)
