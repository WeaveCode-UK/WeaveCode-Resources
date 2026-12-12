# Como coordenar uma esteira sem usar IA

Uma loja promete frete grátis a partir de R$ 500. Quem escreveu o aviso acertou, mas o cálculo ainda cobra R$ 15 em uma compra de R$ 500 exatos. **Qual tarefa precisa ser refeita?**

O script lê as dependências da [matriz](matrix.json) e os pareceres do auditor para decidir o próximo passo. A cada tentativa, ele inicia um processo para executar a tarefa e outro para conferir o resultado. Neste exercício, ambos usam regras locais. Tudo funciona offline, sem modelo de IA, chave de API ou pacotes adicionais.

## Rode o exemplo

Extraia o ZIP e abra um terminal na pasta que contém `orchestrate.py`. Use Python 3.9 ou superior. No Windows, troque `python3` por `py -3` se necessário.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run demo
```

Abra `demo/status.md` e acompanhe a tabela, o histórico de eventos e os pedidos de intervenção. Procure estas quatro rodadas.

| Rodada | O que acontece |
| --- | --- |
| 1 | A define frete de R$ 15 abaixo de R$ 500 e zero a partir desse valor. O auditor aprova a regra. |
| 2 | B calcula o frete e C escreve o aviso em paralelo. O auditor aprova C e reprova B pelo erro proposital no limite. |
| 3 | Só B refaz o cálculo. O auditor confere a correção. C continua aprovada. |
| 4 | Com B e C aprovadas, D compara o aviso com os totais do carrinho. |

Em `demo/state.json` ficam as entregas, os pareceres e o histórico de tentativas. Busque `totals` na entrega de D. Os valores estão em centavos. Para compras de R$ 499,99, R$ 500,00 e R$ 500,01, procure os totais **51499, 50000 e 50001**. Um centavo a mais na primeira compra elimina o frete inteiro.

## Pare depois da reprovação e retome

Use outra pasta para preservar o primeiro teste. Cada comando com `--once` roda um ciclo de execução e auditoria por tarefa liberada naquela rodada.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run etapas --once
python3 -B orchestrate.py pt-BR/matrix.json --run etapas --once
```

Confira `etapas/status.md`. B precisa de correção, C já passou e D ainda espera. Retome na mesma pasta sem `--once`.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run etapas
```

Confira que B teve duas tentativas e C apenas uma. Para segurar novas rodadas, crie um arquivo vazio chamado `PAUSE` na pasta da execução. Para continuar, remova o arquivo e repita o comando de retomada. Após três reprovações ou um erro de execução, a pessoa responsável deve examinar a causa e seguir as instruções de intervenção. Preserve o histórico e submeta a correção a nova auditoria.

## Leve a ideia para outro projeto

A matriz descreve o trabalho. Ela não fornece comandos para o script executar. O exemplo não altera um repositório Git nem publica software. Para ligar outros executores e auditores, consulte o [contrato dos adaptadores](../ADAPTERS.md) e as opções `--executor` e `--auditor`. Esses programas podem usar IA e gerar custos. A coordenação continua a cargo do script.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
