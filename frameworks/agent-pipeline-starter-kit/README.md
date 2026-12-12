# WeaveCode Agent Pipeline Starter Kit

**06 · 1.1.1** · [Download ZIP](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-1.1.1.zip) · [PT-BR](pt-BR/GUIDE.md) · [English](en/GUIDE.md)

## Quem distribui as tarefas quando o orquestrador é um script?

O [orquestrador em Python](orchestrate.py) abre processos separados para executar e revisar cada entrega. A matriz define as dependências. O script controla a fila, as tentativas e a retomada. O exemplo inclui um erro proposital de frete e roda offline, sem IA, cadastro ou chave de API.

Extraia o ZIP. Abra o terminal na pasta que contém o script. Use Python 3.9 ou superior. No Windows, se necessário, troque `python3` por `py -3`.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run demo
```

Confira `demo/status.md`. B e C começam na mesma rodada. O auditor devolve B para correção. C permanece aprovada. D só começa quando o cálculo e o aviso do carrinho estão aprovados. Rode o comando outra vez e confira que o histórico não ganhou uma nova tentativa.

- [Executar, pausar e retomar](pt-BR/ORCHESTRATOR.md)
- [Montar a matriz e usar as seis skills](pt-BR/GUIDE.md)
- [Conectar seus próprios executores e auditores](ADAPTERS.md)
- [Créditos e condições de uso](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/docs/licensing/NOTICE.md)

## What happens when a script runs the queue?

The [Python orchestrator](orchestrate.py) starts separate worker and reviewer processes. The matrix defines dependencies. The script schedules jobs, handles retries and saves progress. The offline example includes a deliberate delivery fee error and needs no AI model, account or API key.

Extract the ZIP and open a terminal in the directory containing the script. Use Python 3.9 or later. On Windows, substitute `py -3` for `python3` if needed.

```sh
python3 -B orchestrate.py en/matrix.json --run demo-en
```

Open `demo-en/status.md`. B and C start in the same round. Only B needs a second attempt. D waits for both approvals. Run the command again to verify that completed work is not repeated. Use separate run directories for different matrices, including the two languages.

- [Run, pause and resume](en/ORCHESTRATOR.md)
- [Prepare a matrix and use the six skills](en/GUIDE.md)
- [Connect your own workers and reviewers](ADAPTERS.md)
- [Credits and terms](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/docs/licensing/NOTICE.md)

## Testes locais · Local tests

```sh
python3 -B test_matrix.py
python3 -B test_orchestrate.py
```

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
