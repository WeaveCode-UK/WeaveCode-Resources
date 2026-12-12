# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Offline review of supplied VPS evidence. Python 3.9+ standard library."""
import argparse
import json
import math
import sys
from pathlib import Path

# The bilingual labels describe what TRUE means. An unknown fact is never a pass.
CONTROLS = {
    "access": ("Acesso administrativo e recuperação testados", "Admin access and recovery tested"),
    "exposure": ("Portas revisadas e banco restrito", "Ports reviewed and database restricted"),
    "proxy": ("HTTPS e destino do proxy conferidos", "HTTPS and proxy target checked"),
    "readiness": ("Aplicação e dependências prontas", "Application and dependencies ready"),
    "alert": ("Alerta recebido pelo responsável", "Alert received by the owner"),
    "backup": ("Cópia externa protegida e verificada", "Protected off-host copy verified"),
    "restore": ("Restauração isolada com dados conferidos", "Isolated restore and data check completed"),
    "recovery": ("Plano de reversão compatível ensaiado", "Compatible rollback rehearsed"),
}
LIMITS = {
    "backup_age_min": ("max_loss_min", "Idade do ponto recuperável", "Recoverable point age"),
    "recovery_min": ("max_outage_min", "Tempo até retomar a operação", "Time to business recovery"),
}
KEYS = set(CONTROLS) | set(LIMITS) | {x[0] for x in LIMITS.values()}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("chave repetida / duplicate key")
        result[key] = value
    return result


def review(data, lang="pt-BR"):
    if not isinstance(data, dict) or set(data) != KEYS:
        raise ValueError("campos incorretos / unexpected or missing fields")
    idx = int(lang == "en")
    rows = []
    for key, labels in CONTROLS.items():
        value = data[key]
        if value is not None and type(value) is not bool:
            raise ValueError(key + " (true, false, null)")
        rows.append((key, labels[idx], value))
    for field, (target, pt, en) in LIMITS.items():
        value, limit = data[field], data[target]
        for key, x in ((field, value), (target, limit)):
            if x is not None and (type(x) not in (float, int) or
                                  not 0 <= x < math.inf):
                raise ValueError(key + " (min >= 0, null)")
        label = (pt, en)[idx]
        status = None
        if value is not None and limit is not None:
            status = value <= limit
            label += f" ({value} min / {limit} min)"
        rows.append((field, label, status))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--lang", choices=("pt-BR", "en"), default="pt-BR")
    opt = parser.parse_args()
    try:
        data = json.loads(opt.report.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        rows = review(data, opt.lang)
    except (ValueError, OSError, RecursionError) as exc:
        print(f"Entrada inválida / invalid input — {exc}", file=sys.stderr)
        return 2
    labels = (("REVER", "REVIEW"), ("OK", "OK"), ("SEM PROVA", "UNKNOWN"))
    idx = int(opt.lang == "en")
    for key, label, value in rows:
        print(f"[{labels[2 if value is None else int(value)][idx]}] {key} · {label}")
    pending = sum(value is not True for _, _, value in rows)
    print((f"{pending} pendência(s). Decisão humana necessária.",
           f"{pending} open item(s). Human decision required.")[idx])
    return int(bool(pending))


if __name__ == "__main__":
    sys.exit(main())
