# Da regra do balcão ao teste de aceite

**[Baixar ZIP em português](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/03-ai-engineering-starter-kit-pt-BR-1.1.0.zip)** · [Apresentação](README.md) · [English](../en/GUIDE.md)

Uma loja promete frete grátis a partir de R$ 500. Uma cliente chega a R$ 500 exatos e vê R$ 15 de frete. O dono pede “conserta o preço”. Como garantir que o agente ajuste a regra certa sem mudar o preço dos produtos?

Este exercício ensina a combinar uma mudança pequena, observar uma falha e pedir uma revisão independente. Se você cuida do negócio, use o quadro e o [registro de entrega](RECORD.md) com quem desenvolve o sistema. Quem quiser testar o exemplo precisa de Python 3.9 ou superior. Tudo roda localmente, sem pacotes externos.

## 1. Defina o resultado antes de editar

Use a [skill de planejamento](skills/weavecode-plan-change/SKILL.md) em um agente compatível ou cole suas instruções no chat junto com o pedido. Para uma tarefa real, substitua nomes e números sensíveis por dados fictícios.

> Ao montar um orçamento, cobre R$ 15 de frete se o subtotal dos produtos for menor que R$ 500. A partir de R$ 500, inclusive, cobre zero. Preserve a validação dos valores de entrada. Quero um plano e casos de teste. Não edite ainda.

| Subtotal | Centavos de entrada | Frete esperado | Por que verificar |
| --- | --- | --- | --- |
| R$ 499,99 | 49999 | R$ 15 | Protege a faixa inferior |
| R$ 500,00 | 50000 | Zero | Reproduz a reclamação |
| R$ 500,01 | 50001 | Zero | Protege a faixa superior |

A função recebe um subtotal em centavos inteiros e devolve só o frete. Descontos e formas de pagamento ficam fora do exercício. Num projeto real, se ainda não estiver claro quando aplicar os descontos, resolva essa dúvida com a loja antes de mudar o código.

## 2. Reproduza a reclamação

Abra o terminal na raiz deste kit, onde fica a pasta `lab`. Trabalhe numa cópia do exemplo. No Windows, você pode substituir `python3` por `py -3`. Leia os arquivos antes de executar código recebido de terceiros.

```sh
python3 -B lab/verify.py baseline
python3 -B lab/verify.py request
```

Com os arquivos originais, a primeira execução confirma o comportamento antigo em 9 de 9 casos. A segunda testa o pedido novo e falha em um caso, com código de saída 1. Procure a linha `50000 -> 1500  [expected 0]`. O laboratório é o mesmo nos dois idiomas, por isso a saída aparece em inglês: `expected 0` quer dizer que o esperado era zero. Você acabou de localizar a diferença entre manter o comportamento atual e atender ao pedido.

## 3. Faça uma mudança pequena

Se estiver num repositório Git, confira `git status --short`, registre o commit de partida com `git rev-parse HEAD` e trabalhe em uma branch própria. Preserve mudanças de outras pessoas. Em uma cópia simples basta guardar o original em separado.

> Altere somente lab/quote.py para cumprir os três exemplos. Deixe o verificador intacto. Rode python3 -B lab/verify.py request. Mostre a alteração e o resultado real, incluindo falhas e comandos não executados.

Leia a diferença antes de fazer commit. Verifique o conjunto completo de arquivos modificados, inclusive novos. Em Git, prepare só a mudança combinada, confira `git diff --staged` e identifique o commit que seguirá para revisão.

## 4. Confira sem entregar a resposta

Em uma sessão nova, passe os critérios, o commit de partida, a mudança e os testes à [skill de revisão](skills/weavecode-review-change/SKILL.md). Peça ao revisor para escolher mais uma entrada. Ele deve testar `request` no arquivo alterado. A comparação com a regra antiga agora falha no limite por uma razão prevista.

Para consultar a solução de referência, execute `python3 -B lab/verify.py solution`. Ela roda [outro arquivo](../lab/solution/quote.py). Um resultado 9/9 nessa opção só valida a referência.

## 5. Entregue algo que o responsável consiga conferir

Preencha o [registro](RECORD.md). Num sistema real, peça que a loja simule os três orçamentos no ambiente de teste e veja também o valor na confirmação. Se a tela mostrar outro preço, reabra o caso. O exercício verifica uma função. A tela, a cobrança e a autorização para publicar dependem de verificações próprias.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
