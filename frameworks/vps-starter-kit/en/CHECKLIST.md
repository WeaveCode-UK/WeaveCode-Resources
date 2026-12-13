# VPS decision meeting

Service ___ · version ___ · environment ___ · date and time zone ___ · owner ___

Normal peak ___ · test peak ___ · observed usage ___ · intervention threshold ___

Record evidence for each conclusion. Set any unsupported field to `null` in the JSON copy.

| Field | Evidence required | Value | Reference and date |
| --- | --- | --- | --- |
| `access` | Secondary administrative session and recovery tested | ___ | ___ |
| `exposure` | Published ports reviewed. Database restricted to intended network | ___ | ___ |
| `proxy` | Valid HTTPS and intended proxy target | ___ | ___ |
| `readiness` | Test order confirmed in database and application | ___ | ___ |
| `alert` | Owner acknowledged test alert | ___ | ___ |
| `backup` | Protected off-host copy with integrity check | ___ | ___ |
| `restore` | Isolated restore reconciled files and orders | ___ | ___ |
| `recovery` | Rollback rehearsed against compatible schema | ___ | ___ |
| `backup_age_min` | Minutes from the verified recovery point to the simulated incident | ___ | ___ |
| `max_loss_min` | Agreed maximum minutes of data loss (RPO) | ___ | ___ |
| `recovery_min` | Minutes from simulated incident to first validated operation | ___ | ___ |
| `max_outage_min` | Agreed maximum minutes of downtime (RTO) | ___ | ___ |

## Before deployment

- [ ] Identify previous version ___, candidate ___ and plan for data written after the switch ___.
- [ ] Agree a stop signal ___, observation window ___ and decision maker ___.
- [ ] Record issue ___, impact ___, owner ___, deadline ___ and retest ___.
- [ ] Decision and rationale ___ · approver ___ · time ___.

## After the switch or recovery

- [ ] Place a synthetic order. Check count, associated file and timestamp.
- [ ] Compare errors and latency against the agreed limit. Use the approved rollback plan if needed.
- [ ] Recheck data and alerts. Record outcome ___ and next review ___.

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
