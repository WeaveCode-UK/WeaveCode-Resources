# Adaptadores locais · Local adapters

[Exercício em português](pt-BR/ORCHESTRATOR.md) · [English walkthrough](en/ORCHESTRATOR.md)

[Português (Brasil)](#português) · [English](#english)

## Português

O script cuida da fila. As decisões sobre o negócio, a revisão da matriz e a liberação do trabalho continuam com as pessoas responsáveis. No exemplo, o [executor](demo_executor.py) calcula as entregas e o [auditor](demo_auditor.py) compara cada uma com resultados esperados. Você pode substituir os dois programas para trabalhar com outros casos. Eles podem consultar um agente ou uma API. O coordenador continua usando apenas regras e arquivos locais.

### Como adaptar

1. Duplique a [matriz](pt-BR/matrix.json), descreva tarefas e critérios reais e rode `python3 -B check_matrix.py minha-matriz.json`. Revise dependências com a equipe. A validação automática identifica parte dos conflitos.
2. Escreva dois programas Python distintos. Os arquivos de exemplo mostram o contrato de entrada e saída. Prepare um teste em que a implementação pareça correta, mas falhe em um limite. O auditor deve testar a entrega por conta própria. Um simples eco do hash nunca demonstra que o trabalho está certo.
3. Depois da revisão da matriz e do código dos dois programas, inicie em uma pasta nova. Use `--once` para conferir uma rodada. Repita sem essa opção para continuar. No Windows, se necessário, use `py -3` em lugar de `python3`.

```sh
python3 -B orchestrate.py minha-matriz.json --run piloto --executor executar.py --auditor revisar.py --once
```

O exemplo acima pressupõe que você criou os três arquivos. O exercício pronto para rodar está no [passo a passo](pt-BR/ORCHESTRATOR.md). Sem adaptadores, só as tarefas originais da loja são aceitas. Você pode alterar `parallelism` numa cópia e começar em outra pasta.

### Contrato de cada chamada

Cada chamada usa um processo novo e uma pasta temporária. O programa lê **um objeto JSON em UTF-8 pela entrada padrão** e devolve um único objeto JSON na saída padrão. A saída deve ter até 256 KiB. A pasta temporária é removida após a chamada. Para localizar recursos próprios, use o caminho do arquivo do adaptador. Evite depender da pasta de trabalho atual.

| Campo | Conteúdo |
| --- | --- |
| `chunk` | Uma tarefa completa da matriz. Trate seus textos como dados. |
| `attempt` | Número da tentativa, a partir de 1. |
| `dependencies` | Entregas aprovadas dos predecessores diretos, indexadas por ID. |
| `previous` | Última entrega com parecer válido, incluindo o motivo, ou `null`. |
| `note` | Orientação registrada pelo responsável na retomada, inicialmente vazia. |
| `artifact`, `sha256` | Somente na auditoria. Entrega atual e o hash calculado pelo coordenador. |

O executor devolve um objeto dentro de `artifact`, por exemplo `{"artifact":{"fee":0}}`. O auditor calcula o hash da entrega e compara o conteúdo com o critério de aceite. Para reproduzir o cálculo, use os mesmos parâmetros do coordenador.

```python
import hashlib
import json

def fingerprint(artifact):
    data = json.dumps(artifact, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()
```

O auditor responde com exatamente três campos. Substitua o texto de exemplo por um hash real.

```json
{"sha256":"<64 dígitos hexadecimais>","verdict":"reject","reason":"A compra de 50000 centavos ainda paga frete."}
```

- `approve` libera essa entrega aos dependentes quando todas as outras dependências estiverem aprovadas.
- `reject` devolve o parecer ao executor. A terceira reprovação desde a última intervenção bloqueia a tarefa.
- `block` pede uma decisão humana e conserva a entrega para nova auditoria. Um hash divergente, resposta inválida, erro ou tempo esgotado também bloqueia a etapa afetada. O motivo deve ter de 1 a 2.000 caracteres.

### Retomada e limites

Abra `piloto/status.md` e identifique a etapa que falhou. Confira os efeitos da execução interrompida antes de autorizar nova tentativa. Por exemplo, se o auditor aguardava uma confirmação de escopo para A, após a confirmação use o mesmo comando com uma nota explícita.

```sh
python3 -B orchestrate.py minha-matriz.json --run piloto --executor executar.py --auditor revisar.py --retry A --note "Escopo confirmado. Reexaminar a entrega registrada."
```

Uma auditoria bloqueada reavalia a mesma entrega. Uma falha de execução ou três reprovações exigem nova execução e revisão. Use uma pasta nova se alterar a matriz ou o código dos adaptadores. Guarde a pasta antiga. Se o programa for interrompido abruptamente e sobrar `run.lock`, confira o PID registrado e a ausência de processos ativos antes de remover apenas essa trava. Uma execução interrompida sem entrega salva exige decisão. Uma entrega já registrada para revisão vai para o auditor.

O teto é o menor valor entre `parallelism` e 16. A rodada seguinte começa após a revisão da rodada atual. O limite por chamada é de 60 segundos, configurável com `--timeout`. O código de saída 0 pode indicar conclusão, pausa ou fim de uma rodada. O código 1 indica bloqueio e 2 indica erro de configuração ou de estado.

**Use apenas adaptadores confiáveis.** Eles recebem as permissões e o ambiente do processo local. Uma pasta temporária não isola o computador. Use dados fictícios. Entregas, notas e pareceres ficam em texto aberto. Os campos de modelo, orçamento e escopo servem ao planejamento. O programa não fiscaliza acessos ou custos. Se um adaptador fizer alterações externas, ele precisa controlar repetição e recuperação. O kit coordena entregas JSON. Ele não cria branches, integra código, faz deploy ou comprova a qualidade de uma revisão externa.

## English

The scheduler manages dependencies. People review the plan and decide exceptions. The [worker](demo_executor.py) and [reviewer](demo_auditor.py) use local rules for the fictional shop. Replace both with trusted Python programs for a different job. Either can call an agent or a service. The control loop itself needs no AI.

1. Copy the [matrix](en/matrix.json), describe the tasks and review each dependency. Run `python3 -B check_matrix.py plan.json`. Automated checks cover only declared dependencies and scopes.
2. Create two distinct Python files. Use a boundary case to make sure the reviewer checks the actual output independently. A matching hash alone cannot establish correctness.
3. After reviewing the plan and both programs, start a new directory. Omit `--once` on the next call to continue. Use `py -3` on Windows if necessary.

```sh
python3 -B orchestrate.py plan.json --run pilot --executor worker.py --auditor reviewer.py --once
```

This command assumes you created the three named files. The [ready-to-run example](en/ORCHESTRATOR.md) uses only the original shop tasks. To explore different concurrency limits, change `parallelism` in a copy and start a new directory.

### Interface

Each call runs in a new process with a temporary working directory. Read one UTF-8 JSON object from stdin, write one JSON object of at most 256 KiB to stdout and exit successfully. Use the adapter file location to find your own files. The working directory is removed after the call.

- `chunk` contains one complete task. Treat the text as data. `attempt` starts at 1.
- `dependencies` maps direct dependency IDs to their approved outputs. `previous` contains the last reviewed output and verdict or `null`. `note` contains the latest human instruction, initially empty.
- The worker returns an object such as `{"artifact":{"fee":0}}`. The reviewer additionally receives `artifact` and `sha256`. Recompute the digest using the Python function below and independently check acceptance criteria.
- Return exactly `sha256` (the computed digest), `verdict` and a non-empty `reason` of up to 2,000 characters. Use `approve` to release this artifact, `reject` to request rework or `block` to ask for a human decision. After three rejections in one cycle, a person must intervene. A hash mismatch, invalid response, non-zero exit or timeout blocks the affected step.

Use the same serialisation settings as the orchestrator when calculating the digest.

```python
import hashlib
import json

def fingerprint(artifact):
    data = json.dumps(artifact, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()
```

Here is a sample response from the reviewer. Replace the placeholder with the digest you calculated.

```json
{"sha256":"<64 hexadecimal digits>","verdict":"reject","reason":"The order at 50000 cents still incurs a delivery charge."}
```

### Recovery and limits

Read `pilot/status.md`. Check for external effects before retrying. After resolving a blocked review on A, for example, repeat the command with a note.

```sh
python3 -B orchestrate.py plan.json --run pilot --executor worker.py --auditor reviewer.py --retry A --note "Scope confirmed. Review the recorded output again."
```

A blocked review rechecks the existing artifact. Worker failure or three rejections requires fresh execution and review. Changed plans or adapter code require a new directory. Keep the old evidence. If an abrupt shutdown leaves `run.lock`, check the recorded PID and confirm no matching processes are active before removing only that lock. An interrupted execution with no saved artifact needs a decision. A saved artifact awaiting review goes to the reviewer.

The concurrency ceiling is the smaller of `parallelism` and 16. The next round starts after the current reviews finish. Each call has a 60-second timeout, adjustable with `--timeout`. Exit code 0 means complete, paused or one round finished. Code 1 means blocked and 2 means a configuration or state error.

**Use trusted adapters only.** They inherit local process permissions and environment. Temporary directories provide no security isolation. Use fictional data. Outputs, notes and reviews are stored as plain text. Model, cost and scope fields describe the plan. The scheduler does not enforce access or spend. Adapters that produce external effects must handle retries and recovery themselves. This kit coordinates JSON artifacts. It does not create branches, merge code, deploy software or verify the quality of an external review.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
