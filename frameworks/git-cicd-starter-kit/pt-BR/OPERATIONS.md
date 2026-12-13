# Papéis e decisões de entrega

[Apresentação](README.md) · [English](../en/OPERATIONS.md)

## Quem faz o quê

| Papel | Instrução | Evidência que deve deixar |
| --- | --- | --- |
| Orquestrador | Defina um único dono por tarefa, dependências e limite de escrita. Resolva conflitos de escopo antes de paralelizar. | Mapa de tarefas, dependências e worktrees |
| Executor | Reproduza o problema, altere o mínimo necessário e rode testes específicos e gerais. | Diff, SHA e resultados antes e depois |
| Auditor | Abra uma sessão independente no mesmo SHA, confira a regra original, leia o diff e tente uma condição esquecida. | Veredito, evidência, risco e próximo teste |
| Despachante de CI/CD | Compare revisão, branch, checks e autorizações. Aguarde se o candidato mudou. | Registro de integração e autorização distinta de entrega |

## Se a integração contínua falhar

- [ ] Registrar execução, evento, branch, SHA testado, primeiro erro útil e versão do ambiente. Omitir segredos.
- [ ] Distinguir falha de instalação, versão, permissão, regra funcional, teste instável ou indisponibilidade externa.
- [ ] Reproduzir o mesmo comando local em cópia limpa. Se o erro só aparecer no CI, comparar sistema, dependências e dados de teste.
- [ ] Guardar um caso mínimo. Corrigir a causa sem excluir o teste para obter aprovação. Documentar qualquer repetição.
- [ ] Pedir nova revisão e executar checks no SHA atualizado. Registrar pendências e responsável.

## Registro de entrega e recuperação

- [ ] Implementação ___ · SHA ___ · testes locais ___.
- [ ] Revisão ___ · responsável ___ · evidência independente ___.
- [ ] Integração ___ · checks remotos ___ · SHA integrado ___ · artefato verificável ___.
- [ ] Liberação ___ · candidato exato ___ · ambiente ___ · autorização ___ · janela ___ · observador ___.
- [ ] Recuperação preparada ___ · versão estável ___ · compatibilidade de dados ___ · perda admissível ___.
- [ ] Implantação ___ · horário ___ · teste funcional ___ · erros, latência e janela de observação ___.

Se o limite ___ for ultrapassado, interrompa a expansão. Registre o impacto, preserve as evidências e avise ___. O responsável decide entre retornar ao artefato conhecido, criar uma correção em PR ou executar uma recuperação de dados aprovada. Reconcilie as operações recentes antes de restaurar dados. Verifique a jornada novamente e registre resultado, horário e prevenção da recorrência.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
