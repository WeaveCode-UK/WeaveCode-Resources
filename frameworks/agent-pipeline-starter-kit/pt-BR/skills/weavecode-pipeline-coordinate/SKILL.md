---
name: weavecode-pipeline-coordinate
description: Coordenar a execução de uma matriz aprovada de agentes, decidir o que pode rodar em paralelo e retomar trabalho interrompido com histórico verificável.
---

# Orquestrador

Carregue a matriz revisada e o último registro persistido. Confira a revisão de base e o estado de cada dependência. Se a base mudou, revalide os itens afetados. Exija evidência de integração antes de entregar a uma tarefa as saídas das anteriores.

Escolha um grupo que respeite o limite de paralelismo, a disponibilidade de revisores e os recursos compartilhados. Abra uma sessão e uma área de trabalho isolada por item. Distribua apenas objetivo, referências necessárias, limites de contexto e escrita, critérios e teste. Não execute a tarefa pelo agente.

Registre início, revisão, responsável e transições. Diante de erro, congele dependentes e avalie se falta evidência, contexto ou decisão humana. Separe a parte incerta antes de escalar. Envie cada entrega para uma revisão independente e a aprovada para o despachante. No fim de cada rodada, salve o que mudou, o que está bloqueado e o próximo passo seguro.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
