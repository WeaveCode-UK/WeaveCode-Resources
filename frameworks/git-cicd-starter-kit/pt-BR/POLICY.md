# Política de colaboração

[Apresentação](README.md) · [English](../en/POLICY.md)

Copie, adapte e mantenha a versão acordada no projeto.

- Branch de integração ___ (exemplo `main`). Quem pode integrar ___.
- Branches curtas por tarefa, como `fix/limite-de-horario`, `feat/remarcacao`, `docs/agenda`. Cada worktree deve ter dono ___ e caminhos permitidos ___.
- Commit com uma mudança coerente. Revise o diff preparado e mantenha testes de regressão. Registre o SHA.
- PR com regra observável, evidências, limites e plano de recuperação. Quem implementa não aprova a própria alteração. Em projeto individual, registre explicitamente a falta de revisão independente.
- Método de integração ___ · revisores ___ · verificações obrigatórias ___ · prazo de resposta ___ · exceções autorizadas por ___ e registradas em ___.

## Checklist de proteção da branch

- [ ] Confirmar permissões e recursos disponíveis para o plano e o repositório.
- [ ] Exigir PR e, se houver equipe, aprovação independente. Rever aprovações após novos commits.
- [ ] Selecionar checks com nomes únicos e origem confirmada após uma execução real. Conferir a merge queue do GitHub, quando usada.
- [ ] Restringir push direto, reescrita de histórico, exclusão e exceções administrativas.
- [ ] Proteger mudanças nos workflows. Testar em PR descartável que uma falha impede a integração e que a correção libera o caminho.
- [ ] Revisar os acessos e as exceções em ___.

Prefira permissões mínimas e runners descartáveis. Em runners próprios use ambientes isolados sem credenciais permanentes, com descarte entre execuções. Evite código de origem não confiável em máquinas internas. Para PRs externos use verificações sem segredos e sem privilégios de escrita.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
