# Esteira de agentes

**Português (Brasil)** · [English](../en/README.md) · [Todos os materiais](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/README.pt-BR.md)

**[Baixar ZIP em português](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/06-agent-pipeline-starter-kit-pt-BR-1.2.0.zip)** · [Guia de uso](GUIDE.md) · 06 · v1.2.0

## Quem coordena a esteira quando o orquestrador é um script?

O [orquestrador em Python](../orchestrate.py) abre processos separados para executar e revisar cada entrega. A matriz define as dependências. O script controla a fila, as tentativas e a retomada. O exemplo inclui um erro proposital de frete e roda offline, sem IA, cadastro ou chave de API.

Extraia o ZIP. Abra o terminal na pasta que contém o script. Use Python 3.9 ou superior. No Windows, se necessário, troque `python3` por `py -3`.

```sh
python3 -B orchestrate.py pt-BR/matrix.json --run demo
```

Confira `demo/status.md`. B e C começam na mesma rodada. O auditor devolve B para correção. C permanece aprovada. D só começa quando o cálculo e o aviso do carrinho estão aprovados. Rode o comando outra vez e confira que o histórico não ganhou uma nova tentativa.

- [Executar, pausar e retomar](../pt-BR/ORCHESTRATOR.md)
- [Montar a matriz e usar as seis skills](../pt-BR/GUIDE.md)
- [Conectar seus próprios executores e auditores](../ADAPTERS.md#português)

### Testes locais

```sh
python3 -B test_matrix.py
python3 -B test_orchestrate.py
```

---

Criação original da [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE) · [Créditos e condições de uso](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/docs/licensing/NOTICE.md#português)
