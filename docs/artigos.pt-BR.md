# Materiais dos artigos da WeaveCode

Kit 06 · v1.1.1 · Demais recursos · v1.0.1 · [Catálogo em português](../README.pt-BR.md) · [Dados para integração](../catalog.json) · [Licença](../LICENSE)

Cada artigo tem um único material gratuito em ZIP. O leitor pode consultar o guia antes de baixar. Os dois idiomas estão no mesmo pacote.

## Como usar os blocos no site

Use a lista de [catalog.json](../catalog.json) como dados de conteúdo. Vincule o artigo pelo campo `slug`, independentemente da ordem de publicação. Se já existe uma chamada para o recurso, atualize-a no mesmo lugar. Não exiba uma segunda chamada.

- Para o texto, use `cta["pt-BR"].title`, `body`, `instructions` e `button`. Para o botão, use um link direto para `download`. O link secundário é `guide["pt-BR"]`.
- Mostre a versão, o formato ZIP, o tamanho arredondado a partir de `bytes` e o link `licenseUrl`. O campo `credit` identifica a WeaveCode. A licença acompanha o material.
- Filtre os recursos por `status` igual a `published`. Esse campo se refere apenas à disponibilidade do ZIP. Mantenha a aprovação, as datas, a ordem e a visibilidade de cada artigo no catálogo editorial do site. Vincule os dados pelo slug sem sobrescrever o estado do artigo.
- O campo `cta["pt-BR"].placement` indica onde colocar o bloco. Use `before-references` antes das referências, `end` depois do texto e `replace-kit-announcement` no lugar do anúncio do kit no artigo 07. Se o anúncio já foi removido, use o fim do texto antes das referências.
- Na ausência de um recurso, preserve a leitura do artigo. Confira se há um único pacote por slug e um único botão de download por artigo. Os destinos desta coleção ficam no repositório público `WeaveCode-UK/WeaveCode-Resources`.
- A lista pode ser copiada na montagem do site. Isso evita depender de uma chamada ao GitHub quando o leitor abre a página. Para validar o ZIP, compare o SHA-256 do arquivo com `sha256` e com a [lista de verificação](../downloads/SHA256SUMS).

## 01 · Skills de IA

`skills-de-ia` · Antes de “Referências técnicas”.

### Crie sua primeira skill a partir de uma conversa

Escolha uma tarefa que você já explicou duas vezes. Conte ao agente como resolve o caso mais difícil e use a ficha de testes para descobrir se faltou alguma regra.

Use em um chat de IA ou em um aplicativo compatível com skills.

[Baixar o criador de skills](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/01-weavecode-skill-builder-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-skill-builder/pt-BR/GUIDE.md)

ZIP · 21,7 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 02 · Parceria tecnológica

`parceria-tecnologica` · Após “A proposta da WeaveCode”.

### Qual rotina ocupa mais tempo na sua empresa?

Compare até três tarefas pelo número de vezes que se repetem e pelos minutos gastos em cada uma. O resultado mostra a carga mensal e sugere um teste para a primeira melhoria.

Extraia o ZIP e abra index.html no navegador. Funciona offline.

[Baixar o diagnóstico de rotinas](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/02-business-technology-assessment-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/business-technology-assessment/pt-BR/GUIDE.md)

ZIP · 13,7 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 03 · Engenharia com IA

`evolucao-ia-na-programacao` · Ao fim de “O desenvolvedor diante de 2027”.

### Frete grátis a partir de R$ 500 inclui R$ 500?

A loja prometeu frete grátis, mas o carrinho ainda cobra R$ 15 no limite da oferta. Use o exemplo para praticar o que o artigo defende: combinar a mudança, pedir a correção à IA e conferir a entrega em outra sessão, com nove testes.

O roteiro pode ser lido sem instalar nada. O exercício usa Python 3.9 ou superior.

[Baixar o exercício de frete](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/03-ai-engineering-starter-kit-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/ai-engineering-starter-kit/pt-BR/GUIDE.md)

ZIP · 21,7 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 04 · Avaliação de sites

`avaliar-site-com-ia` · Ao fim de “Faça o teste”, antes das referências.

### Seu cliente consegue pedir um orçamento pelo celular?

Percorra o site como se fosse a primeira visita. A lista de verificação e o modelo de relatório ajudam a separar os obstáculos que você viu do que ainda precisa testar com a equipe.

Use a lista manualmente ou leve a skill ao seu agente de IA.

[Baixar o auditor de sites](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/04-weavecode-website-auditor-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-website-auditor/pt-BR/GUIDE.md)

ZIP · 22,5 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 05 · Infraestrutura e deploy

`infraestrutura-vps-deploy-com-ia` · Antes de “Referências e documentação técnica”.

### O que você conseguiria recuperar se a VPS parasse agora?

Uma loja fictícia aceita perder até uma hora de pedidos, mas a última cópia recuperável tem 90 minutos. Confira o diagnóstico dessa loja e depois preencha o roteiro de decisão da sua operação.

O diagnóstico roda localmente com Python 3.9 ou superior, sem acesso ao servidor.

[Baixar o kit de revisão da VPS](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/05-vps-starter-kit-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/vps-starter-kit/pt-BR/GUIDE.md)

ZIP · 24,4 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 06 · Esteiras de agentes

`esteiras-de-agentes-de-ia` · Antes de “Referências e documentação técnica”.

### Quem coordena a esteira quando o orquestrador é um script?

No exemplo de uma loja fictícia, o cálculo do frete falhou, mas o aviso do carrinho está certo. Rode o exemplo e veja como o script repete apenas a tarefa reprovada. A fila, a revisão e a retomada funcionam sem chamar uma IA. O kit inclui seis skills e instruções para conectar seus próprios agentes.

Extraia o ZIP e abra o guia em português. O exemplo usa Python 3.9 ou superior e funciona offline, sem chave de API.

[Baixar o orquestrador e as seis skills](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-1.1.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/agent-pipeline-starter-kit/pt-BR/GUIDE.md)

ZIP · 66,5 KiB · v1.1.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 07 · Git e entrega de software

`git-github-cicd` · Se houver uma seção 32 sobre o kit, mantenha o título da seção e substitua o anúncio de lançamento futuro por este bloco. Não acrescente uma segunda chamada ao fim do artigo.

### Corrija uma falha realista de agenda com Git

Uma visita começa às 10h, dura duas horas e pode terminar ao meio-dia. Por que a agenda recusa o horário? Reproduza a falha, corrija a regra e confira os quatro testes em uma cópia separada. O kit inclui uma skill de revisão, um modelo de pull request e dois exemplos de workflow.

Use Git 2.28 ou superior e Python 3.9 ou superior. O exercício começa no seu computador.

[Baixar o kit de Git e CI/CD](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/07-git-cicd-starter-kit-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/git-cicd-starter-kit/pt-BR/GUIDE.md)

ZIP · 24,2 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 08 · Atendimento com IA

`atendimento-com-ia` · Ao fim de “Um teste para fazer antes de contratar”.

### O que acontece quando o cliente troca de canal?

A cliente só quer trocar a visita de quinta se a equipe puder terminar antes do meio-dia de sexta. Monte um teste por WhatsApp, site e telefone e confira quem assume o caso se não houver horário.

Extraia o ZIP e abra index.html no navegador. O roteiro funciona offline e não acessa a agenda.

[Baixar o planejador de atendimento](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/08-customer-service-planner-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/customer-service-planner/pt-BR/GUIDE.md)

ZIP · 13,9 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 09 · Voz como interface

`voz-como-interface` · Ao fim de “Faça o teste com uma tarefa sua”.

### Ditar ainda é mais rápido depois das correções?

Cronometre o pedido e a revisão em cada método. Inclua o tempo para corrigir um nome, uma data ou um “não” que ficou de fora. Compare os totais quando os dois pedidos estiverem certos.

Extraia o ZIP e abra index.html no navegador. Use o ditado do seu aplicativo e anote os tempos em segundos. O comparador não grava áudio.

[Baixar o comparador de voz e teclado](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/09-voice-vs-keyboard-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/voice-vs-keyboard/pt-BR/GUIDE.md)

ZIP · 13,5 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode

## 10 · IA para iniciantes

`descomplicando-ia-para-iniciantes` · Ao fim de “Tá, e amanhã eu começo por onde?”.

### Monte seu primeiro pedido para uma IA

Clique em “Usar exemplo fictício” para montar o pedido da confeitaria. Confira se a resposta respeita o preço de R$ 180, o horário de fechamento e a necessidade de consultar a agenda. Depois, troque a encomenda por uma tarefa sua.

Extraia o ZIP e abra index.html no navegador. Só você decide se quer copiar o pedido para um chat.

[Baixar o montador de pedidos](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/10-first-ai-prompt-1.0.1.zip) · [Ver instruções](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/first-ai-prompt/pt-BR/GUIDE.md)

ZIP · 13,4 KiB · v1.0.1 · PT-BR + EN · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · WeaveCode
