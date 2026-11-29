#!/usr/bin/env python3
"""Indítási tesztek: elindul-e a skill, ha kell, és kimarad-e, ha nem.

Használat:
    python tools/trigger.py elokeszit evals/eredmenyek/trigger
    python tools/trigger.py osszesit evals/eredmenyek/trigger

Az elokeszit az evals/trigger.json kéréseit rögzített maggal összekeveri, és megírja:
    kerdesek.md          amit a bíráló lát: a kérések számozva, a csoport nélkül
    megfeleltetes.json   melyik sorszám melyik csoportba tartozik ("kell" vagy "nem_kell")

A bíráló csak a skill leírását (a SKILL.md description mezőjét) és a kérdéseket látja,
és a valasz.json fájlba írja a döntését:
    [{"sorszam": 1, "betoltene": true, "indok": "..."}]

Az osszesit kiírja a találatokat és a tévedéseket.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

GYOKER = Path(__file__).resolve().parent.parent
KERESEK = GYOKER / "evals" / "trigger.json"
MAG = 22


def elokeszit(mappa: Path) -> None:
    d = json.loads(KERESEK.read_text(encoding="utf-8"))
    tetelek = [(k, t) for k in ("kell", "nem_kell") for t in d[k]]
    random.Random(MAG).shuffle(tetelek)
    mappa.mkdir(parents=True, exist_ok=True)
    (mappa / "kerdesek.md").write_text(
        "".join(f"{i}. {t}\n" for i, (_, t) in enumerate(tetelek, 1)), encoding="utf-8"
    )
    (mappa / "megfeleltetes.json").write_text(
        json.dumps([k for k, _ in tetelek]) + "\n", encoding="utf-8"
    )
    print(f"{len(tetelek)} kérés: {mappa / 'kerdesek.md'}")


def osszesit(mappa: Path) -> int:
    m = json.loads((mappa / "megfeleltetes.json").read_text(encoding="utf-8"))
    v = json.loads((mappa / "valasz.json").read_text(encoding="utf-8"))
    kerdesek = (mappa / "kerdesek.md").read_text(encoding="utf-8").splitlines()
    talalat = {"kell": 0, "nem_kell": 0}
    for x in v:
        i = x["sorszam"] - 1
        if (m[i] == "kell") == bool(x["betoltene"]):
            talalat[m[i]] += 1
        else:
            print(f"Tévedés ({m[i]}): {kerdesek[i]}")
    print(f"Elindult, ahol kell: {talalat['kell']}/{m.count('kell')}")
    print(f"Kimaradt, ahol nem kell: {talalat['nem_kell']}/{m.count('nem_kell')}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Indítási tesztek előkészítése és összesítése.")
    p.add_argument("mit", choices=["elokeszit", "osszesit"])
    p.add_argument("mappa", type=Path)
    a = p.parse_args()
    if a.mit == "elokeszit":
        elokeszit(a.mappa)
        return 0
    return osszesit(a.mappa)


if __name__ == "__main__":
    sys.exit(main())
