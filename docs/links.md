# WeaveCode · Links por artigo / Article links

[Português (Brasil)](#português) · [English](#english) · [catalog.json](../catalog.json)

| ID | Slug | Português (Brasil) | English |
| --- | --- | --- | --- |
| 01 | `skills-de-ia` | [Criador de skills](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-skill-builder/pt-BR/README.md) | [Skill Builder](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-skill-builder/en/README.md) |
| 02 | `parceria-tecnologica` | [Diagnóstico de rotinas](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/business-technology-assessment/pt-BR/README.md) | [Business Technology Assessment](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/business-technology-assessment/en/README.md) |
| 03 | `evolucao-ia-na-programacao` | [Exercício de frete com IA](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/ai-engineering-starter-kit/pt-BR/README.md) | [AI Engineering Starter Kit](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/ai-engineering-starter-kit/en/README.md) |
| 04 | `avaliar-site-com-ia` | [Auditor de sites](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-website-auditor/pt-BR/README.md) | [Website Auditor](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/skills/weavecode-website-auditor/en/README.md) |
| 05 | `infraestrutura-vps-deploy-com-ia` | [Kit de revisão da VPS](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/vps-starter-kit/pt-BR/README.md) | [VPS Starter Kit](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/vps-starter-kit/en/README.md) |
| 06 | `esteiras-de-agentes-de-ia` | [Esteira de agentes](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/agent-pipeline-starter-kit/pt-BR/README.md) | [Agent Pipeline Starter Kit](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/agent-pipeline-starter-kit/en/README.md) |
| 07 | `git-github-cicd` | [Kit de Git e CI/CD](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/git-cicd-starter-kit/pt-BR/README.md) | [Git & CI/CD Starter Kit](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/frameworks/git-cicd-starter-kit/en/README.md) |
| 08 | `atendimento-com-ia` | [Planejador de atendimento](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/customer-service-planner/pt-BR/README.md) | [Customer Service Planner](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/customer-service-planner/en/README.md) |
| 09 | `voz-como-interface` | [Voz ou teclado](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/voice-vs-keyboard/pt-BR/README.md) | [Voice vs Keyboard](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/voice-vs-keyboard/en/README.md) |
| 10 | `descomplicando-ia-para-iniciantes` | [Meu primeiro pedido para a IA](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/first-ai-prompt/pt-BR/README.md) | [First AI Prompt](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/templates/first-ai-prompt/en/README.md) |

## Português

Cada linha tem duas páginas do mesmo material. O leitor pode trocar de idioma em qualquer uma delas, consultar o guia e baixar o ZIP. Esses endereços continuam iguais quando a versão do ZIP muda.

1. Use o [catálogo](../catalog.json) na montagem do site. Associe cada material publicado (`status` igual a `published`) ao artigo pelo `slug` da primeira edição. Mesmo quando a URL em inglês for diferente, use o mesmo identificador da tabela. Mantenha o calendário de publicação do site.
2. Preserve o objeto `pages` ao validar e transformar os dados. Exiba **Português (Brasil)** com `pages["pt-BR"]` e **English** com `pages.en`. Coloque primeiro o idioma da página. Use a mesma regra no atalho e no bloco final do artigo. Os atributos `hreflang` e `lang` de cada link podem indicar o idioma de destino.
3. Para abrir diretamente o guia, use `guide["pt-BR"]` ou `guide.en`. O campo `page` continua apontando para a pasta compartilhada com o seletor de idioma. Use essa pasta como alternativa para versões anteriores do catálogo. Um artigo sem material continua disponível.
4. Cada item de `packages` contém `download`, `bytes` e `sha256` do ZIP daquele idioma. Os mesmos campos no nível principal correspondem ao pacote que inicia em português. Use os links de `pages` nos artigos para evitar fixar versões de ZIP no site.

[Textos dos artigos](artigos.pt-BR.md) · [Todos os materiais](../README.pt-BR.md)

## English

Each row links to two editions of one resource. Readers can switch languages on either page, read the guide and download the ZIP. Page URLs stay the same when a new ZIP is released.

1. Read the [catalogue](../catalog.json) at build time. Match each item with `status` set to `published` to its article using the original `slug` shown above. Keep the same key even when the English article URL differs. Keep the site’s publication schedule separate.
2. Preserve `pages` when validating and transforming the data. Link **English** to `pages.en` and **Português (Brasil)** to `pages["pt-BR"]`. Put the article language first. Apply this to the shortcut and the full resource card. You can set `hreflang` and `lang` for each link.
3. Link straight to a guide with `guide.en` or `guide["pt-BR"]`. The original `page` field opens the shared folder with the language selector and works as a fallback for older catalogues. An article should remain readable without a resource.
4. Each entry under `packages` provides `download`, `bytes` and `sha256` for that language’s ZIP. The corresponding top-level fields refer to the Portuguese-first ZIP. Link to `pages` in articles so the site can keep using the same URLs across releases.

[Article copy](articles.en.md) · [All resources](../README.md)
