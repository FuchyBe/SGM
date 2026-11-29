# -*- coding: utf-8 -*-
"""Relève les retours CHIFFRÉS de SGM sur le relais ntfy et les range tels quels (jamais déchiffrés ici).

Lancé toutes les heures par .github/workflows/retours-releve.yml (dépôt public) : les pièces jointes ntfy expirent
après quelques heures. Usage : python scripts/retours_releve.py <dossier> [--server URL] [--topic NOM]
Le dossier reçoit <référence>.sgmfb et .state (id du dernier message lu). Idempotent : un fichier déjà présent est
ignoré. Le contenu vient d'Internet : il n'est jamais exécuté ni ouvert, seulement copié s'il a le bon format.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

SERVER = "https://ntfy.sh"
TOPIC = "sgm-retours-69b99cbb31dac1dad98ff334"          # identique à FEEDBACK_TOPIC de statics_manager.py
MAGIC = b"SGMFB1"
MAX_SIZE = 12 * 1024 * 1024
REF_RE = re.compile(r"SGM-(?:BUG|IDEA)-[23456789ABCDEFGHJKMNPQRSTUVWXYZ]{4}")


def get(url: str, limit: int = MAX_SIZE) -> bytes:
    with urlopen(Request(url, headers={"User-Agent": "SGM-retours-releve"}), timeout=60) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("trop gros")
    return data


def collect(folder: Path, server: str = SERVER, topic: str = TOPIC) -> list:
    folder.mkdir(parents=True, exist_ok=True)
    state = folder / ".state"
    since = state.read_text(encoding="utf-8").strip() if state.is_file() else "all"
    if not re.fullmatch(r"all|\d+[hm]|[A-Za-z0-9]{6,20}", since):
        since = "all"
    lines = get(f"{server.rstrip('/')}/{topic}/json?poll=1&since={since}", 4 * 1024 * 1024).decode("utf-8", "replace")
    saved, last = [], None
    for line in lines.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") != "message":
            continue
        ref = str(ev.get("message", "")).strip()
        att = ev.get("attachment") or {}
        url = str(att.get("url", ""))
        if REF_RE.fullmatch(ref) and url.startswith(server.rstrip("/") + "/"):
            out = folder / f"{ref}.sgmfb"
            if not out.exists():
                try:
                    blob = get(url)
                except Exception as e:               # pièce jointe expirée ou réseau : on s'arrête avant
                    print(f"{ref} : téléchargement impossible ({e}), nouvel essai au prochain relevé", file=sys.stderr)
                    break
                if blob.startswith(MAGIC):
                    out.write_bytes(blob)
                    saved.append(out.name)
        last = str(ev.get("id", "")) or last
    if last and re.fullmatch(r"[A-Za-z0-9]{6,20}", last):
        state.write_text(last, encoding="utf-8")
    return saved


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--server", default=SERVER)
    ap.add_argument("--topic", default=TOPIC)
    a = ap.parse_args()
    got = collect(Path(a.folder), a.server, a.topic)
    print(f"{len(got)} nouveau(x) retour(s) chiffré(s)" + (" : " + ", ".join(got) if got else ""))
