# O que você conseguiria recuperar se a VPS parasse agora?

**[Baixar ZIP em português](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/05-vps-starter-kit-pt-BR-1.1.0.zip)** · [Apresentação](README.md) · [English](../en/GUIDE.md)

Antes de escolher o tamanho de uma VPS Ubuntu, descubra quanto tempo a empresa pode ficar sem o sistema e quantos pedidos admite reconstruir em uma recuperação. Uma loja que registra vinte pedidos por hora e aceita perder no máximo uma hora de dados precisa saber quais seriam os últimos vinte pedidos afetados, em média.

## Teste em cinco minutos

Descompacte o pacote. Na pasta que contém `check.py`, execute com Python 3.9 ou mais recente. No Windows, substitua `python3` por `py -3`.

```sh
python3 -B check.py sample.json
```

A loja fictícia aceitou uma hora de perda e uma hora de parada. O arquivo traz três pendências. O último ponto recuperável tem 90 minutos, o ensaio de reversão falhou e ninguém confirmou o alerta. A restauração levou 42 minutos. Isso atende à meta de tempo de parada, mas ainda há 30 minutos de dados além da perda tolerada.

O programa lê um arquivo local. Dispensa contas, acesso à rede e conexão com o servidor. O resultado depende dos dados fornecidos. Ele não mede disponibilidade real nem publica alterações.

## Desenhe uma operação proporcional

1. **Demanda.** Anote o pico de requisições, a memória sob carga, o tempo de resposta, o crescimento diário dos arquivos e as janelas de cópia. Compare a margem de capacidade com um pico representativo em ambiente de teste. Sem medidas, registre uma hipótese e um limite que acionará uma revisão.
2. **Acesso.** Planeje contas administrativas individuais, chaves e recuperação pelo provedor. Defina quem aplica atualizações. Em uma mudança de acesso, preserve a sessão existente e valide outra antes de encerrá-la. Confira o [guia de OpenSSH do Ubuntu](https://documentation.ubuntu.com/server/how-to/security/openssh-server/).
3. **Caminho do pedido.** Descreva o fluxo navegador → proxy reverso HTTPS → aplicação → banco privado. Mapeie cada porta publicada e o público previsto. A [publicação de portas do Docker](https://docs.docker.com/engine/network/port-publishing/) merece revisão separada das regras do host. Consulte também [Docker e firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/).
4. **Contêineres (containers).** Identifique a versão exata da imagem, os volumes persistentes, as permissões necessárias e a origem dos segredos. Valide o destino do [proxy reverso](https://nginx.org/en/docs/http/ngx_http_proxy_module.html). Só considere o serviço pronto depois de testar uma operação com as dependências necessárias. A [ordem de início do Compose](https://docs.docker.com/compose/how-tos/startup-order/) permite aguardar verificações de saúde.
5. **Monitoramento.** Use o exemplo de uma compra fictícia. O pedido chegou uma única vez? Quanto demorou? Acompanhe volume, erros, latência e saturação. Registre como o plantonista recebe um alerta de teste e o que deve fazer.
6. **Recuperação.** Inclua banco e arquivos no mesmo plano. Mantenha cópias protegidas fora da VPS. Restaure em um ambiente isolado com mensagens, cobranças e integrações externas desativadas. Confira dados e tempo até a primeira operação útil.
7. **Entrega (deploy).** Registre imagem anterior e candidata, aprovador, critérios de interrupção e reversão (rollback). Se o banco mudar de formato, comprove compatibilidade ou ensaie uma recuperação alternativa. Rode a operação fictícia após a mudança e após a reversão.

## Use evidências próprias

Preencha o [roteiro de decisão](CHECKLIST.md). Faça uma cópia de [blank.json](../blank.json) com o nome `review.json`. Digite apenas valores JSON. Mantenha o arquivo em área privada, sem credenciais, endereços, nomes pessoais ou logs. Use `true` para verificado com êxito, `false` para falha e `null` para desconhecido. As quatro medidas finais recebem minutos não negativos ou `null`.

```sh
python3 -B check.py review.json
python3 -B -m unittest -v test_check
```

O código de saída 0 indica ausência de pendências declaradas. 1 significa falha ou falta de evidência. 2 indica dados inválidos. A autorização continua com a pessoa responsável.

## Trabalhe com um agente

Compartilhe apenas o roteiro anonimizado. Para revisar lacunas, use a [skill de evidências](skills/vps-evidence-review/SKILL.md). Para planejar um exercício de recuperação, use a [skill de restauração](skills/vps-restore-drill/SKILL.md). Cole as instruções em um agente ou use a pasta da skill no formato aceito pela sua ferramenta. Peça um plano em modo de leitura.

Aplique a revisão em uma versão específica. Quando trocar de imagem, de provedor ou de estratégia de backup, confirme quais evidências ainda são válidas.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
