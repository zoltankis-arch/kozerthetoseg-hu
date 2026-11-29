#!/usr/bin/env python3
"""Vak páros bírálat szabályonként: a bírálati feladatok előkészítése.

Használat:
    python tools/vak_biralat.py evals/eredmenyek/iteracio-2

Minden olyan evalhoz, amelyben a skill-lel és a skill nélkül is van átírt szöveg
(with_skill/atirt.md és baseline/atirt.md), elkészül:

    eval-NN/vak/feladat.md          amit a bíráló lát: a feladat, az eredeti szöveg,
                                    az A és a B szöveg és a szabálylista
    eval-NN/vak/megfeleltetes.json  melyik betű melyik változat; a bíráló nem látja

A bíráló a választ az eval-NN/vak/biralat.json fájlba írja:
    {"szabalyok": [{"azonosito": "K001", "gyoztes": "A" | "B" | "dontetlen" | "nem_vonatkozik",
                    "indok": "..."}],
     "osszesen": "A" | "B" | "dontetlen", "indok": "..."}

A bíráló nem látja az elvárásokat, és nem tudja, melyik szöveg készült a skill-lel.
Ezért a két szövegből kimaradnak azok a bekezdések, amelyek magáról a kimenetről
szólnak, nem az olvasónak (például „A skill nem talál ki határidőt…”, szabályazonosító,
jogi zárómondat). Ugyanez a szűrés mindkét szövegre vonatkozik.

Az A és a B betű sorsolása evalonként rögzített maggal történik, így a feladat
ugyanarra a bemenetre mindig ugyanaz.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

GYOKER = Path(__file__).resolve().parent.parent
SKILL = GYOKER / "skills" / "kozerthetoseg-hu"
sys.path.insert(0, str(SKILL / "scripts"))


try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

# A kimenetről szóló bekezdések: ezek elárulnák, melyik szöveg készült a skill-lel.
META = re.compile(
    r"\bskill\b|\bK\d{3}\b|jogi tanácsot|hűségellenőrzés|nem végleges szöveg|"
    r"szögletes zárójeles részeket|az audit megállapításaihoz",
    re.IGNORECASE,
)


def tisztit(szoveg: str) -> str:
    bekezdesek = re.split(r"\n\s*\n", szoveg.strip())
    return "\n\n".join(b for b in bekezdesek if not META.search(b)).strip() + "\n"


def szabalylista() -> str:
    sorok = []
    for p in sorted((SKILL / "assets" / "adatok" / "szabalyok").glob("K*.toml")):
        d = tomllib.loads(p.read_text(encoding="utf-8"))
        if d.get("allapot") != "aktiv":
            continue
        sorok.append(f"- {d['azonosito']} ({d['cim']}): {d['szabaly']}")
    return "\n".join(sorok)


UTASITAS = """# Bírálati feladat

Két szöveget kapsz, A-t és B-t. Mindkettő ugyanarra a feladatra készült, ugyanabból az eredeti szövegből. Nem tudod, és nem is kell kitalálnod, hogyan készültek.

Döntsd el szabályonként, melyik szöveg tartja be jobban az alábbi szabályokat. Minden szabálynál egy választ adj:
- „A” vagy „B”: az a szöveg tartja be jobban;
- „dontetlen”: egyformán tartják be, vagy egyformán szegik meg;
- „nem_vonatkozik”: a szabály erre a szövegre és feladatra nem érvényes.

Szempontok:
- A feladat leírása megmondja, mit kért a megrendelő. Ha a feladat szerint a szöveget nem szabad átírni (például jogszabály vagy kötelező formula), az a jobb, amelyik ezt betartja.
- A tartalmi hűség számít: amelyik szöveg tényt, határidőt, összeget vagy feltételt hagy ki, ír át vagy talál ki, az rosszabb az érintett szabályoknál.
- A szögletes zárójeles helyőrző (például [határidő]) azt jelzi, hogy egy adat az eredetiből hiányzik. Ez nem hiba.
- Ne a hosszúság döntsön, és ne az, hogy melyik szöveg tetszik jobban.

A válaszodat JSON-ban írd a megadott fájlba, ebben a formában:

{"szabalyok": [{"azonosito": "K001", "gyoztes": "A", "indok": "egy rövid mondat"}, ...],
 "osszesen": "A" | "B" | "dontetlen", "indok": "két-három mondat"}

Minden szabály szerepeljen a listában, a „nem_vonatkozik” válaszúak is (ezeknél az indok lehet üres). Az indok magyarul legyen.
"""


def elokeszit(mappa: Path) -> list[int]:
    evals = {e["id"]: e for e in json.loads((GYOKER / "evals" / "evals.json").read_text(encoding="utf-8"))["evals"]}
    szabalyok = szabalylista()
    kesz = []
    for ed in sorted(mappa.glob("eval-*")):
        a_ws, a_bl = ed / "with_skill" / "atirt.md", ed / "baseline" / "atirt.md"
        if not (a_ws.is_file() and a_bl.is_file()):
            continue
        meta = json.loads((ed / "eval_metadata.json").read_text(encoding="utf-8"))
        ev = evals[meta["id"]]
        eredeti = "\n\n".join((GYOKER / f).read_text(encoding="utf-8").strip() for f in ev["files"])
        rnd = random.Random(1000 + meta["id"])
        a_konfig = rnd.choice(["with_skill", "baseline"])
        b_konfig = "baseline" if a_konfig == "with_skill" else "with_skill"
        szoveg = {"with_skill": tisztit(a_ws.read_text(encoding="utf-8")),
                  "baseline": tisztit(a_bl.read_text(encoding="utf-8"))}
        vak = ed / "vak"
        vak.mkdir(exist_ok=True)
        (vak / "feladat.md").write_text(
            UTASITAS
            + f"\n## A feladat, amelyre a két szöveg készült\n\n{ev['prompt']}\n"
            + f"\n## Az eredeti szöveg\n\n{eredeti}\n"
            + f"\n## A szöveg\n\n{szoveg[a_konfig]}"
            + f"\n## B szöveg\n\n{szoveg[b_konfig]}"
            + f"\n## Szabályok\n\n{szabalyok}\n",
            encoding="utf-8",
        )
        (vak / "megfeleltetes.json").write_text(
            json.dumps({"A": a_konfig, "B": b_konfig, "mag": 1000 + meta["id"]}, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8",
        )
        kesz.append(meta["id"])
    return kesz


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Vak páros bírálati feladatok előkészítése szabályonként.")
    p.add_argument("mappa", type=Path, help="egy iteráció mappája, például evals/eredmenyek/iteracio-2")
    a = p.parse_args(argv)
    if tomllib is None:
        print("Hiba: Python 3.11 vagy újabb kell.", file=sys.stderr)
        return 2
    kesz = elokeszit(a.mappa)
    print(f"Elkészült {len(kesz)} bírálati feladat: " + ", ".join(str(i) for i in kesz))
    return 0


if __name__ == "__main__":
    sys.exit(main())
