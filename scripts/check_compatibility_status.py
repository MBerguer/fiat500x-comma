#!/usr/bin/env python3
"""Monitor pasivo (solo lectura) del estado de compatibilidad del Fiat 500X
en repositorios públicos de openpilot, opendbc y OBDb.

No se conecta a ningún vehículo ni escribe en ningún sistema externo.
Solo realiza peticiones HTTP GET a la API pública de GitHub y a docs/CARS.md.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

USER_AGENT = "fiat500x-comma-readonly-monitor/1.0"
TIMEOUT_SECONDS = 20


def http_get_text(url: str, accept: str | None = None) -> str:
    headers = {"User-Agent": USER_AGENT}
    if accept:
        headers["Accept"] = accept
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        return resp.read().decode("utf-8", errors="replace")


def gh_json(url: str) -> dict | list:
    raw = http_get_text(url, accept="application/vnd.github.v3+json")
    return json.loads(raw)


def check_openpilot_cars_md() -> dict:
    url = "https://raw.githubusercontent.com/commaai/openpilot/master/docs/CARS.md"
    text = http_get_text(url)
    fiat_lines = []
    renegade_lines = []
    fca_lines = []
    for line in text.splitlines():
        low = line.lower()
        if not line.startswith("|"):
            continue
        if "fiat" in low or "500x" in low:
            fiat_lines.append(line)
        if "renegade" in low:
            renegade_lines.append(line)
        if any(b in low for b in ("|chrysler|", "|dodge|", "|jeep|", "|ram|")):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) >= 5:
                fca_lines.append(f"{parts[1]} {parts[2]} (pkg: {parts[3]}, long: {parts[4]})")
    return {
        "fiat_or_500x_matches": fiat_lines,
        "renegade_matches": renegade_lines,
        "fca_official_count": len(fca_lines),
        "fca_official_models": fca_lines,
    }


def check_opendbc() -> dict:
    repo = gh_json("https://api.github.com/repos/commaai/opendbc")
    dirs = gh_json("https://api.github.com/repos/commaai/opendbc/contents/opendbc/car")
    brands = sorted(d["name"] for d in dirs if d.get("type") == "dir")

    q = urllib.parse.quote("repo:commaai/opendbc 500X OR Renegade OR Fiat")
    issues = gh_json(f"https://api.github.com/search/issues?q={q}&per_page=10")
    items = [
        {
            "number": it["number"],
            "state": it["state"],
            "title": it["title"],
            "url": it["html_url"],
        }
        for it in issues.get("items", [])
    ]
    return {
        "pushed_at": repo.get("pushed_at"),
        "has_fiat_brand_dir": "fiat" in brands,
        "brands": brands,
        "search_total_count": issues.get("total_count", 0),
        "search_items": items,
    }


def check_obdb_fiat_500x() -> dict:
    repo = gh_json("https://api.github.com/repos/OBDb/FIAT-500X")
    branch = repo.get("default_branch", "main")
    sig_raw = http_get_text(
        f"https://raw.githubusercontent.com/OBDb/FIAT-500X/{branch}/signalsets/v3/default.json"
    )
    sig = json.loads(sig_raw)
    cmds = sig.get("commands", [])
    headers: dict[str, int] = {}
    for cmd in cmds:
        hdr = str(cmd.get("hdr", "unknown"))
        headers[hdr] = headers.get(hdr, 0) + 1
    return {
        "pushed_at": repo.get("pushed_at"),
        "default_branch": branch,
        "license": (repo.get("license") or {}).get("spdx_id"),
        "command_count": len(cmds),
        "ecu_headers": headers,
        "note": "Solo lectura diagnóstica OBD/UDS. Contactar a obdb@clutch.engineering antes de reutilizar en un producto.",
    }


def main() -> int:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"=== Monitor pasivo Fiat 500X / openpilot ({now}) ===\n")

    try:
        cars = check_openpilot_cars_md()
        print("[1] commaai/openpilot (docs/CARS.md)")
        print(f"    - Coincidencias Fiat / 500X : {len(cars['fiat_or_500x_matches'])}")
        print(f"    - Coincidencias Renegade    : {len(cars['renegade_matches'])}")
        print(f"    - Modelos FCA oficiales     : {cars['fca_official_count']}")
        for m in cars["fca_official_models"]:
            print(f"      * {m}")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"[1] Error consultando openpilot/docs/CARS.md: {exc}", file=sys.stderr)

    print()
    try:
        odb = check_opendbc()
        print("[2] commaai/opendbc")
        print(f"    - Último push               : {odb['pushed_at']}")
        print(f"    - Carpeta opendbc/car/fiat  : {'SI' if odb['has_fiat_brand_dir'] else 'NO'}")
        print(f"    - Issues/PRs (500X/Renegade/Fiat): {odb['search_total_count']}")
        for it in odb["search_items"]:
            print(f"      * #{it['number']} [{it['state']}] {it['title']} -> {it['url']}")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"[2] Error consultando commaai/opendbc: {exc}", file=sys.stderr)

    print()
    try:
        obdb = check_obdb_fiat_500x()
        print("[3] OBDb/FIAT-500X (solo diagnóstico pasivo)")
        print(f"    - Último push               : {obdb['pushed_at']}")
        print(f"    - Licencia                  : {obdb['license']}")
        print(f"    - Comandos en default.json  : {obdb['command_count']}")
        print(f"    - Cabeceras ECU (29-bit)    : {obdb['ecu_headers']}")
        print(f"    - Aviso                     : {obdb['note']}")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"[3] Error consultando OBDb/FIAT-500X: {exc}", file=sys.stderr)

    print("\n[4] CommaGuide (revisión manual recomendada): https://commaguide.com/cars/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
