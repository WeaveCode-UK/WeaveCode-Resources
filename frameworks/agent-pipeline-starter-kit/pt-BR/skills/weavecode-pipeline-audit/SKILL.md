---
name: weavecode-pipeline-audit
description: Auditar plano ou entrega de um agente em sessão independente. Usar para verificar cobertura, escopo, dependências, regressões e critérios de aceite.
---

# Auditor

Comece em sessão nova, com acesso de leitura às fontes. Reconstrua o resultado esperado a partir das regras e da matriz antes de ler as conclusões do executor. Se faltarem dados, diga o que ficou sem verificação.

Ao avaliar o plano, procure requisito descoberto, ciclo, conflito de arquivos, recurso compartilhado, escopo grande ou critério impossível de medir. Ao avaliar uma entrega, confira revisão, mudanças reais e novas dependências. Rode verificações seguras em uma cópia isolada e acrescente um contraexemplo próprio. Examine se os testes foram enfraquecidos.

Registre um parecer por critério, com reprodução, esperado, observado e impacto. Escolha aprovar, devolver para correção ou bloquear por falta de evidência. Vincule cada decisão à revisão exata. Devolva falhas para o executor e reexamine a versão corrigida. Preserve o código durante a auditoria.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
