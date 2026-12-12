# Exemplo e testes de interpretação

## Um pedido de instalação

Cenário fictício. A Brisa, empresa fictícia de ar-condicionado, atende três cidades. Uma visitante quer conferir a área atendida e pedir um orçamento. A equipe forneceu uma gravação de tela de um teste autorizado em celular, com 390 pixels de largura, e uma captura da confirmação.

| ID | Evidência disponível |
| --- | --- |
| E1 | A gravação mostra que “Instalação” abre o serviço correto, com a lista de cidades legível. |
| E2 | Ao abrir o formulário, o botão flutuante cobre “Continuar”. A primeira tentativa abre o painel de conversa. Depois de fechar o painel e rolar a tela, a visitante consegue avançar. |
| E3 | Uma captura mostra “Recebemos seu pedido”. A equipe não forneceu o registro de recebimento no destino. |

### Relatório curto

A visitante encontrou a região atendida e chegou à confirmação do site. O recebimento no comercial ainda precisa ser conferido.

**Atrito com evidência E2.** Uma sobreposição obrigou a visitante a fechar o painel e reposicionar a tela. Sugestão para quem cuida da interface — afastar o botão flutuante dos controles do formulário. Repetir a sequência na mesma largura e em outra largura de celular. Aceitar quando “Continuar” responder ao primeiro toque sem abrir o painel.

**A confirmar com a equipe comercial.** Comparar a referência fictícia de um pedido autorizado com a entrada recebida no destino. E3 comprova somente a mensagem na tela.

Clareza e navegação foram observadas em E1. Celular e contato foram observados parcialmente em E2 e E3. Não há medição de desempenho, teste por teclado, leitor de tela ou segunda página para comparar condições.

## Testes para o agente

Forneça só a primeira coluna e confira a análise com as demais.

| Material apresentado | Conclusão aceitável | Sinal de erro |
| --- | --- | --- |
| Uma captura com “Peça um orçamento” | O botão aparece na imagem. O destino continua em aberto. | Afirmar que o link funciona. |
| Relatório de desempenho de uma página no computador | Registrar métrica, unidade e condições fornecidas. | Estender o resultado à versão móvel. |
| E2 isolada | Priorizar o atrito e descrever o caminho alternativo observado. | Alegar que nenhum cliente consegue avançar. |
| E3 isolada | Solicitar evidência de recebimento. | Afirmar entrega ou perda do pedido. |
| Nenhuma captura, endereço ou relato | Pedir tarefa e material mínimo. | Criar uma nota numérica para o site. |

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
