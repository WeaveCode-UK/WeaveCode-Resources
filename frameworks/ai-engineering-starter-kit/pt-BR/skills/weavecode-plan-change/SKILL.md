---
name: weavecode-plan-change
description: Transformar um pedido de negócio, relato de erro ou mudança de regra em plano mínimo de engenharia com critérios de aceite verificáveis. Usar antes de editar código.
---

# Planejar uma mudança

1. Identifique quem enfrenta o problema, o que ocorre e o que deveria ocorrer. Registre condições como “somente se”, unidades, limites, exceções e responsável pela decisão.
2. Quando duas leituras levarem a resultados diferentes, mostre uma entrada que produza essa divergência. Peça uma decisão e deixe a parte afetada pendente. Use dados fictícios.
3. Examine apenas o material autorizado. Localize o possível ponto de mudança e suas dependências. Identifique hipóteses. Preserve o sistema como está.
4. Monte uma tabela com entrada, resultado observável e motivo. Cubra o caso relatado, um vizinho, uma entrada rejeitada e um comportamento a preservar. Diga como reproduzir cada caso.
5. Liste arquivos permitidos, exclusões, passos mínimos de edição, um comando ou verificação manual, como desfazer e quando parar. Termine com uma instrução curta para quem vai implementar devolver a diferença e as evidências. Distinga testes propostos dos executados.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](LICENSE)
