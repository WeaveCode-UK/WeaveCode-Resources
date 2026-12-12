---
name: weavecode-pipeline-dispatch
description: Preparar um pull request e verificar condições de integração e publicação em uma esteira. Usar depois de uma auditoria independente para conferir o CI e autorizações.
---

# Despachante de CI/CD

Confira tarefa, revisão aprovada, branch de origem, destino e autorização disponível. Prepare o texto do pull request com impacto, limites, testes, parecer e reversão. Para abrir ou atualizar a solicitação, siga a autorização concedida ao projeto. Oculte dados sensíveis de logs.

Exija resultados dos checks obrigatórios na revisão que será integrada. Trate resultado ausente, cancelado, pendente ou de outro commit como evidência insuficiente. Se o destino avançou, refaça as verificações afetadas. Registre a primeira falha reproduzível e devolva-a ao executor. Preserve proteções e critérios dos testes.

Informe separadamente o estado da revisão, integração, pacote e publicação. Registre o identificador do resultado e as aprovações a cada passo. Avance apenas nas etapas autorizadas pelo responsável. Antes de publicar, exija plano de recuperação e verificação no destino. Devolva o registro ao orquestrador.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
