# Planeje uma esteira de agentes

**[Baixar ZIP em português](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-pt-BR-1.2.0.zip)** · [Apresentação](README.md) · [English](../en/GUIDE.md)

Uma loja quer frete grátis a partir de R$ 500. Quem calcula a taxa e quem escreve o aviso do carrinho podem trabalhar ao mesmo tempo? Sim, desde que tenham combinado se R$ 500 exatos dão direito ao desconto. Este exemplo mostra onde separar trabalho e onde juntar as entregas para conferir o resultado.

## Rode a esteira sem um modelo de IA na coordenação

O trabalho de liberar tarefas, pedir revisão, devolver uma entrega e preservar o histórico segue regras. Nesta versão, o script cuida disso. O exemplo também inclui dois programas locais que fazem o papel do executor e do auditor. Você pode trocar esses dois programas por agentes sem mudar o coordenador.

Na pasta do kit, com Python 3.9 ou superior, rode o comando abaixo. No Windows, se necessário, use `py -3` no lugar de `python3`.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run demo
```

Abra `demo/status.md`. O cálculo do frete erra na primeira tentativa. Veja [como o script recupera a tarefa B sem repetir C](ORCHESTRATOR.md). Cada matriz e cada idioma precisam de uma pasta de execução própria.

## Confira a ordem planejada

Abra um terminal na raiz do kit, ao lado de `check_matrix.py`. Use Python 3.9 ou superior, sem instalar pacotes. Se necessário, no Windows troque `python3` por `py -3`.

```sh
python3 -B check_matrix.py pt-BR/matrix.json
python3 -B test_matrix.py
```

A [matriz preenchida](matrix.json) descreve uma loja fictícia. Os caminhos nela representam arquivos do projeto imaginado. O verificador `check_matrix.py` só lê o JSON e calcula uma ordem possível. Não abre os arquivos citados, chama modelos, dispara comandos ou cria branches.

| Rodada esperada | Decisão |
| --- | --- |
| 01 · A | Especificar frete de 1.500 centavos abaixo de 50.000 e zero a partir desse limite. |
| 02 · B + C | Depois de aceitar e integrar A, B altera o cálculo e C escreve o aviso. Compartilham apenas a leitura da regra. |
| 03 · D | Depois de integrar B e C, comparar o aviso e os totais do carrinho em conjunto. |

Para experimentar uma falha, copie a matriz para `minha-matriz.json` na raiz. Acrescente `"src/fee.py"` às leituras de C. Rode `python3 -B check_matrix.py minha-matriz.json`. O programa encerra com código 1 e aponta o conflito entre B e C. Se C realmente precisa do código de B, use `"after": ["B"]` em C e confira a nova sequência. Se só precisa da regra, remova a leitura extra. Ao reduzir o paralelismo para um, continue declarando as dependências reais.

## Crie sua matriz

Substitua as linhas da cópia pelos seus dados. Use JSON sem comentários. Cada tarefa, também chamada de *chunk*, entrega um resultado que outra pessoa consegue testar. Outros nomes mudam em relação ao artigo: o parecer do auditor é o laudo, uma tarefa bloqueada é um impasse e a área de trabalho isolada é a worktree.

| Campo | Como preencher |
| --- | --- |
| `parallelism` | Inteiro positivo na raiz. Limita o número de tarefas sugeridas por rodada. Comece com duas se houver capacidade de revisão. |
| `chunks` | Lista de 1 a 100 tarefas. Use o exemplo como modelo de campos obrigatórios. |
| `id`, `source`, `task` | Identificador único com até 32 caracteres, começando por letra maiúscula, seguido de maiúsculas, algarismos, hífen ou sublinhado. Informe requisito de origem e uma tarefa concreta. |
| `owner`, `risk`, `model` | Responsável, risco e perfil de modelo. São textos descritivos. |
| `limit` | Orçamento de contexto em tokens, inteiro positivo estimado para a tarefa. A equipe controla o consumo. |
| `after` | Lista de IDs predecessores diretos. Use `[]` na ausência de dependências. |
| `reads`, `writes` | Listas de caminhos relativos à raiz do projeto, com barra normal, sem curingas. Inclua pelo menos um caminho. Uma pasta abrange seus arquivos. |
| `accept`, `check` | Resultado observável e procedimento que pode comprová-lo. |

O verificador identifica IDs inválidos, dependências ausentes, ciclos e conflitos declarados de escrita com leitura ou escrita, inclusive entre pasta e arquivo, ignorando maiúsculas. Não detecta dependências omitidas, links simbólicos, mudanças de contrato ou disputas por serviços, ambientes e bancos. Um responsável precisa validar o plano e o acesso real.

## Distribua o trabalho

Seis papéis não exigem seis sessões de IA. A skill de coordenação ajuda uma pessoa ou um agente a configurar e supervisionar o script. A rotina de distribuição pode seguir sozinha. Escolha um idioma. Abra cada instrução em um agente compatível ou copie o corpo do arquivo para uma sessão dedicada. Uma pessoa pode assumir vários papéis. A revisão do próprio código deve ficar com outro revisor.

1. [Entrevistador](skills/weavecode-pipeline-interview/SKILL.md) registra decisões e exemplos.
2. [Gerente](skills/weavecode-pipeline-plan/SKILL.md) divide as tarefas e pede auditoria da matriz. No artigo, quem coordena a criação da matriz é o orquestrador, e o gerente resolve os impasses. Em uma esteira pequena, a mesma pessoa faz as duas coisas.
3. [Orquestrador](skills/weavecode-pipeline-coordinate/SKILL.md) confere as regras da fila e trata as exceções que o script sinaliza.
4. [Executor](skills/weavecode-pipeline-execute/SKILL.md) implementa em uma branch e área de trabalho isoladas por tarefa.
5. [Auditor](skills/weavecode-pipeline-audit/SKILL.md) confere a revisão exata em sessão nova.
6. [Despachante](skills/weavecode-pipeline-dispatch/SKILL.md) acompanha o pull request, os testes e as decisões de integração e publicação.

Para uma edição pequena com regra estável, experimente um modelo econômico já avaliado nessa tarefa. Para concorrência, mudanças difíceis de reverter ou regras ambíguas, reserve um revisor experiente e um modelo com capacidade demonstrada nesse tipo de análise. Quando a tarefa precisar de arquivos demais para o limite indicado, divida o escopo. Se uma falha persistir, reavalie o plano ou o modelo. O script bloqueia a tarefa após três reprovações. Uma decisão pendente do negócio exige o responsável.

## Retome sem contar com a memória da conversa

No exercício, o script atualiza o estado automaticamente. Para guardar decisões externas, copie o [registro de execução e auditoria](RECORD.md) por tarefa. Só o orquestrador consolida o estado geral. Salve as evidências em local de acesso autorizado. Para retomar, confira a base, a revisão atual, o último parecer e as dependências antes de liberar o próximo grupo.

Suponha que B calcule R$ 15 de frete para R$ 500 exatos. O auditor devolve B com a entrada e o valor observado. C pode avançar se continuar independente. D aguarda B corrigido, auditado de novo e integrado junto com C. Ao retomar, confira os totais esperados de R$ 514,99, R$ 500,00 e R$ 500,01 para os três subtotais da matriz. A queda no primeiro limite explica por que vale conferir o carrinho inteiro.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
