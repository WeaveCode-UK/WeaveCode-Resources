# Da primeira falha ao pedido de revisão

**[Baixar ZIP em português](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/07-git-cicd-starter-kit-pt-BR-1.1.0.zip)** · [Apresentação](README.md) · [English](../en/GUIDE.md)

Uma visita começa às 10h e dura duas horas. A pessoa que marcou a visita pode ficar em casa até as 12h, inclusive. A agenda fictícia rejeita a visita. Sua tarefa é corrigir a regra, preservar o teste que revelou o erro e preparar a revisão.

O Git guarda as versões locais. O GitHub hospeda repositórios e organiza revisões e verificações. As três primeiras etapas funcionam sem criar uma conta ou enviar arquivos.

## 1. Reproduza em uma cópia descartável

Instale o [Git](https://git-scm.com/downloads/) 2.28 ou mais recente e [Python](https://www.python.org/downloads/) 3.9 ou posterior. No Windows, use Git Bash e, se necessário, substitua `python3` por `py -3`. Copie a pasta [demo](../demo/) para uma pasta vazia fora de qualquer repositório. Abra o terminal na pasta que contém `demo/`. Se ainda não configurou a autoria de commits, defina-a após o `git init` com `git config --local user.name "Seu nome"` e `git config --local user.email "seu-email@example.com"`. Use dados próprios adequados à visibilidade do projeto.

Rode uma linha de cada vez. Antes de cada commit, confira o conteúdo de `git diff --staged`. O primeiro commit é um ponto de partida local com um erro deliberado.

```sh
git --version
python3 --version
git init -b main
git status --short
git add demo/booking.py demo/test_booking.py demo/fix.patch
git diff --staged --check
git diff --staged
git commit -m "test: reproduzir a falha da agenda no horário limite"
git switch -c fix/limite-de-horario
python3 -B -m unittest discover -s demo -v
```

São quatro testes. Apenas `test_finishes_at_deadline` deve falhar. Leia o [teste](../demo/test_booking.py) e a [regra](../demo/booking.py). Os parâmetros representam minutos. Começar aos 600, trabalhar por 120 e terminar aos 720 atende ao combinado. Se aparecer outro erro, consulte o [roteiro de diagnóstico](OPERATIONS.md) antes de prosseguir.

## 2. Corrija e guarde a prova

Abra [fix.patch](../demo/fix.patch). A mudança aceita a igualdade no horário limite. Rode as etapas abaixo na mesma pasta e prossiga até o commit apenas se os quatro testes passarem. O patch se aplica uma vez à cópia inicial.

```sh
git apply --check demo/fix.patch
git apply demo/fix.patch
python3 -B -m unittest discover -s demo -v
git diff --check
git diff -- demo/booking.py
git add demo/booking.py
git diff --staged
git commit -m "fix: aceitar a visita que termina exatamente no limite"
git rev-parse HEAD
```

Guarde o identificador completo do commit e o resultado dos quatro testes. Eles demonstram a regra de horário para os casos cobertos. Duas pessoas disputando a última vaga exigiriam outro teste.

## 3. Faça uma revisão independente

Escolha uma pasta irmã ainda inexistente. Uma segunda árvore de trabalho permite examinar o mesmo commit em uma cópia separada. Ela compartilha o histórico e as referências do Git com o projeto.

```sh
git worktree add --detach ../agenda-revisao HEAD
git worktree list
git -C ../agenda-revisao rev-parse HEAD
```

O revisor abre outro terminal em `../agenda-revisao`, compara o identificador com o do executor e roda `python3 -B -m unittest discover -s demo -v`. Peça que examine também `git diff main...HEAD` e proponha um caso que faltou, por exemplo um serviço que termina um minuto depois do limite. Para trabalho paralelo com escrita, separe as atribuições e crie uma branch por tarefa com `git worktree add -b docs/agenda ../agenda-docs HEAD`. Só remova a cópia de revisão com `git worktree remove ../agenda-revisao` quando o revisor confirmar que terminou e que não há mudanças pendentes.

## 4. Se quiser treinar a colaboração no GitHub

1. Use um repositório de treinamento vazio, de preferência privado, sem README inicial. Instale o [GitHub CLI](https://cli.github.com/). Use `gh auth login --web` e `gh auth status` em ambiente próprio. Para Git por HTTPS, configure o auxiliar com `gh auth setup-git`. Também pode utilizar SSH conforme a política da sua equipe. Nunca cole senhas ou tokens nas URLs ou nas conversas.
2. Examine o histórico e os arquivos rastreados. Deixe segredos, dados pessoais e configurações de máquina fora do Git. Se uma credencial já entrou no histórico, interrompa o envio, comunique o responsável e revogue ou rotacione a credencial. Apenas adicionar uma regra ao `.gitignore` deixaria a versão anterior no histórico.
3. Adicione o endereço correto usando `git remote add origin URL_DO_REPOSITORIO` e confira `git remote -v`. No exercício, a base contém o erro deliberado. Com autorização, envie a base com `git push -u origin main` e a correção com `git push -u origin fix/limite-de-horario`. Mantenha este laboratório separado das branches de produção.
4. Abra um pull request de `fix/limite-de-horario` para `main` com o [modelo de PR](PULL_REQUEST.md). O laboratório usa a estrutura mais simples, com `main` e uma branch temporária. Em um projeto com `develop`, como no passo a passo do artigo, o destino do pull request é a `develop`. Depois da revisão, integre conforme a [política](POLICY.md). Configure as verificações na etapa seguinte, em outro PR. O histórico com a falha servirá de evidência.

## 5. Ative verificações apenas no laboratório autorizado

Os exemplos permanecem inertes no pacote. Copie [checks.yml.example](../workflows/checks.yml.example) e [rehearse.yml.example](../workflows/rehearse.yml.example) para `.github/workflows/` do laboratório, retirando apenas o sufixo `.example`. Revise as permissões, o caminho da pasta `demo/`, o custo de execução e a versão da ação oficial de checkout. Mantenha a referência por SHA completo e verifique as atualizações antes de adotar.

- O primeiro fluxo executa os testes para PRs destinados à main, atualizações da main e a merge queue do GitHub. Observe o nome do check remoto e a revisão executada antes de torná-lo obrigatório. Registre o SHA da proposta e o da integração simulada quando forem diferentes.
- O segundo é uma simulação acionada manualmente. Quando o fluxo existir na branch padrão, selecione `main` em Actions, forneça o SHA completo dessa revisão e confira o resumo. Um SHA divergente deve falhar. O fluxo termina depois dos testes, sem implantar.

Integração contínua testa alterações com frequência. Entrega contínua mantém um candidato pronto para liberação. Implantação contínua automatiza a entrada em produção de candidatos elegíveis. O laboratório pratica CI e uma verificação de candidato. Para uma entrega real use o [roteiro de autorização e recuperação](OPERATIONS.md).

Para delegar a conferência, forneça a um agente a [skill de revisão](skills/git-delivery-review/SKILL.md) com o diff e os resultados anonimizados.

## Documentação

[Git](https://git-scm.com/downloads/) · [Worktrees](https://git-scm.com/docs/git-worktree) · [GitHub CLI](https://cli.github.com/manual/gh_auth_login) · [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) · [Segurança no GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use) · [Proteção de branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [actions/checkout v6.0.2](https://github.com/actions/checkout/releases/tag/v6.0.2)

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
