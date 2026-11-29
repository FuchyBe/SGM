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
from urllib.error import HTTPError
from urllib.request import Request, urlopen

SERVER = "https://ntfy.sh"
TOPIC = "sgm-retours-69b99cbb31dac1dad98ff334"          # identique à FEEDBACK_TOPIC de statics_manager.py
MAGIC = b"SGMFB1"
MAX_SIZE = 12 * 1024 * 1024
MAX_FILES = 20                     # par relevé : le topic est public, n'importe qui peut y publier
MAX_TOTAL = 50 * 1024 * 1024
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
    saved, last, total = [], None, 0
    for line in lines.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") != "message":
            continue
        if len(saved) >= MAX_FILES or total >= MAX_TOTAL:      # le reste au prochain relevé
            break
        ref = str(ev.get("message", "")).strip()
        mid = str(ev.get("id", ""))
        att = ev.get("attachment") or {}
        url = str(att.get("url", ""))
        if REF_RE.fullmatch(ref) and re.fullmatch(r"[A-Za-z0-9]{6,20}", mid) and url.startswith(server.rstrip("/") + "/"):
            out = folder / f"{ref}-{mid}.sgmfb"                 # id ntfy : deux retours de même référence coexistent
            if not out.exists():
                try:
                    blob = get(url)
                except HTTPError as e:                          # pièce jointe expirée ou fausse : on passe
                    print(f"{ref} : pièce jointe illisible (HTTP {e.code}), ignorée", file=sys.stderr)
                    blob = b""
                except ValueError:
                    print(f"{ref} : pièce jointe trop grosse, ignorée", file=sys.stderr)
                    blob = b""
                except Exception as e:                          # panne réseau : nouvel essai au prochain relevé
                    print(f"{ref} : réseau indisponible ({e}), arrêt", file=sys.stderr)
                    break
                if blob.startswith(MAGIC):
                    out.write_bytes(blob)
                    saved.append(out.name)
                    total += len(blob)
        last = mid or last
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
