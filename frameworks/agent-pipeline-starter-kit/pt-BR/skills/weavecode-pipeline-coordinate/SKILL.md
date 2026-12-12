---
name: weavecode-pipeline-coordinate
description: Supervisionar a fila de uma matriz aprovada, conferir dependências e retomar uma esteira de agentes por script quando houver bloqueio, falha ou pedido de revisão.
---

# Orquestrador

## Supervisione a fila

Quando o kit contiver `orchestrate.py`, confira a matriz e o histórico antes de iniciar. O script é o coordenador padrão. Não inicie uma segunda fila nem peça a um modelo que escolha, a cada rodada, qual tarefa executar. Se recebeu só a pasta desta skill, solicite o kit ou a matriz e o estado mais recente. Na ausência do script, faça um plano manual e indique o que falta verificar.

Use a pasta de execução aprovada. Confira o arquivo `status.md` e investigue os itens bloqueados. Ao receber uma falha do auditor, conserve a entrega e a revisão exata. Após três reprovações, leve a causa ao responsável. Registre a decisão antes de pedir uma nova tentativa. Não aprove entregas por conta própria nem altere o estado salvo para liberar dependências.

## Se precisar coordenar manualmente

Carregue a matriz revisada e o último registro persistido. Confira a revisão de base e o estado de cada dependência. Se a base mudou, revalide os itens afetados. Exija evidência de integração antes de entregar a uma tarefa as saídas das anteriores.

Escolha um grupo que respeite o limite de paralelismo, a disponibilidade de revisores e os recursos compartilhados. Abra uma sessão e uma área de trabalho isolada por item. Distribua apenas objetivo, referências necessárias, limites de contexto e escrita, critérios e teste. Não execute a tarefa pelo agente.

Registre início, revisão, responsável e transições. Diante de erro, congele dependentes e avalie se falta evidência, contexto ou decisão humana. Separe a parte incerta antes de escalar. Envie cada entrega para uma revisão independente e a aprovada para o despachante. No fim de cada rodada, salve o que mudou, o que está bloqueado e o próximo passo seguro.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
