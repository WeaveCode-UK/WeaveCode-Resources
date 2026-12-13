# What could you recover if your VPS stopped working now?

**[Download English ZIP](https://raw.githubusercontent.com/WeaveCode-UK/WeaveCode-Resources/main/downloads/05-vps-starter-kit-en-1.1.0.zip)** · [Overview](README.md) · [Português (Brasil)](../pt-BR/GUIDE.md)

Before sizing an Ubuntu VPS, agree how long the business can operate without the application and how many orders it could reconstruct. A shop processing twenty orders per hour with a one-hour data loss target should plan for roughly twenty orders at risk at that rate.

## Try a five-minute review

Extract the kit. From the directory containing `check.py`, use Python 3.9 or newer. On Windows, replace `python3` with `py -3`.

```sh
python3 -B check.py sample.json --lang en
```

Our fictional shop accepts one hour of data loss and one hour of downtime. Expect three open items. The latest recoverable point is 90 minutes old, the rollback rehearsal failed and nobody has confirmed receiving the alert. The restore took 42 minutes. That meets the downtime target while leaving 30 minutes of extra data loss exposure.

The program reads a local file without a network connection, credentials or server access. Its conclusions rely on your inputs. It cannot measure actual uptime or deploy changes.

## Plan a proportionate service

1. **Demand.** Record peak requests, memory under load, response time, daily file growth and backup windows. Check headroom under a representative peak in a test environment. Where measurements are missing, record a hypothesis and a trigger for revisiting it.
2. **Access.** Plan individual admin accounts, key-based access and provider recovery. Assign update ownership. When changing access, keep the existing session until an additional session works. See [Ubuntu OpenSSH](https://documentation.ubuntu.com/server/how-to/security/openssh-server/).
3. **Request path.** Sketch browser → HTTPS reverse proxy → application → private database. Map each published port to its intended audience. Review [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/) separately from host rules. Check [Docker and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/).
4. **Containers.** Identify the exact image version, persistent volumes, required permissions and source of secrets. Check the [Nginx reverse proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) destination. Verify readiness using an operation that depends on the actual services. [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/) supports waiting for health checks.
5. **Monitoring.** Try a fictional purchase. Did exactly one order arrive? How long did it take? Track volume, errors, latency and saturation. Record how the on-call person receives a test alert and what they should do.
6. **Recovery.** Include the database and files in the same plan. Keep protected copies off the VPS. Restore into an isolated environment with outbound messages, billing and external integrations disabled. Check data integrity and elapsed time until the first useful operation.
7. **Deployment.** Record the current and candidate images, who can approve the change, when to stop and how to roll back. For schema changes, prove compatibility or rehearse a recovery alternative. Repeat the fictional purchase after the change and after the rollback.

## Use your own evidence

Fill in the [decision worksheet](CHECKLIST.md). Copy [blank.json](../blank.json) to `review.json`. Use JSON values only. Keep the file private and leave out credentials, addresses, names and logs. Use `true` for a verified pass, `false` for a failure and `null` for unknown. The four final fields accept non-negative minutes or `null`.

```sh
python3 -B check.py review.json --lang en
python3 -B -m unittest -v test_check
```

Exit code 0 means the supplied evidence has no open items. 1 indicates a failure or missing evidence. 2 indicates invalid input. A human retains release authority.

## Work with an agent

Share only the redacted worksheet. Use the [evidence skill](skills/vps-evidence-review/SKILL.md) to identify gaps or the [restore skill](skills/vps-restore-drill/SKILL.md) to prepare a recovery exercise. Paste the instructions into an agent or use the skill folder in a compatible tool. Ask for a read-only plan.

Review one version at a time. Reassess the evidence whenever the image, provider or backup strategy changes.

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)
