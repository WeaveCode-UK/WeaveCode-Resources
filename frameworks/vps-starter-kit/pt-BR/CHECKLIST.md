# Reunião de decisão da VPS

Serviço ___ · versão ___ · ambiente ___ · data e fuso ___ · responsável ___

Pico normal ___ · pico de teste ___ · consumo observado ___ · limite de intervenção ___

Registre a prova de cada conclusão. Para qualquer campo sem evidência, use `null` na cópia do JSON.

| Campo | O que comprovar | Valor | Referência da prova e data |
| --- | --- | --- | --- |
| `access` | Segunda sessão administrativa e recuperação testadas | ___ | ___ |
| `exposure` | Portas publicadas conferidas. Banco restrito à rede prevista | ___ | ___ |
| `proxy` | HTTPS válido e destino correto do proxy | ___ | ___ |
| `readiness` | Pedido fictício confirmado no banco e na aplicação | ___ | ___ |
| `alert` | Responsável confirmou o recebimento do alerta de teste | ___ | ___ |
| `backup` | Cópia externa protegida com integridade verificada | ___ | ___ |
| `restore` | Restauração isolada reconciliou arquivos e pedidos | ___ | ___ |
| `recovery` | Reversão ensaiada com versão de banco compatível | ___ | ___ |
| `backup_age_min` | Minutos desde o ponto recuperável validado na hora do exercício | ___ | ___ |
| `max_loss_min` | Perda máxima de dados aceita em minutos (RPO) | ___ | ___ |
| `recovery_min` | Minutos do incidente simulado à primeira operação validada | ___ | ___ |
| `max_outage_min` | Tempo máximo aceitável de indisponibilidade em minutos (RTO) | ___ | ___ |

## Antes da entrega

- [ ] Identificar versão anterior ___, candidata ___ e plano para dados escritos após a troca ___.
- [ ] Definir sinal para interromper ___, tempo de observação ___ e quem decide ___.
- [ ] Registrar pendência ___, impacto ___, dono ___, prazo ___ e novo teste ___.
- [ ] Decisão e justificativa ___ · aprovador ___ · horário ___.

## Após a troca ou recuperação

- [ ] Executar um pedido sintético. Conferir quantidade, arquivo relacionado e horário.
- [ ] Comparar erros e latência com o limite definido. Reverter pelo plano aprovado se necessário.
- [ ] Confirmar dados e alertas novamente. Registrar resultado ___ e próxima revisão ___.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
