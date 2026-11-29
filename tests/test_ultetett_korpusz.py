"""Átvételi teszt a mérőszkripthez: ültetett hibák és tiszta kontrollszöveg.

Minden gépi vagy vegyes ellenőrzésű, közepes vagy magas súlyú jelzéshez van egy
kitalált mondat, amelyben a hiba biztosan benne van; ezen a mérésnek jeleznie kell.
A tiszta kontrollszöveg ugyanezeket a tartalmakat közérthetően mondja el; ezen nem
lehet közepes vagy magas jelzés. A mondatok saját szövegek, egyik forrásból sem valók.

A mérce a szakértői előtte–utána párokon végzett kalibráció (docs/roadmap.md, 13. pont):
a 65 szakértői átírásból 4 mondatban maradt közepes vagy magas jelzés.
"""
import sys
from pathlib import Path

import pytest

GYOKER = Path(__file__).resolve().parent.parent
SKILL = GYOKER / "skills" / "kozerthetoseg-hu"
sys.path.insert(0, str(SKILL / "scripts"))
import meres  # noqa: E402

SZABALYOK, SZOTAR = meres.katalogus_betolt(SKILL)

# (szabály, ültetett hibás szöveg)
ULTETETT = [
    ("K012", "A 2017. évi CLI. törvény 50. § (1) bekezdése alapján a határidő 30 nap, amelyet a kézhezvételtől számítunk."),
    ("K020", "A kérelmet a lakóhely szerint illetékes kormányhivatalnál személyesen, postán vagy elektronikusan is "
             "benyújthatja, de a hiányzó mellékleteket minden esetben a hiánypótlási felhívásban megadott határidőn belül "
             "pótolnia kell, különben az eljárást megszüntetjük."),
    ("K024", "A díjat (a Díjszabás (2. melléklet) szerint) a hónap végéig fizesse be."),
    ("K026", "Nem kizárt, hogy a kérelmét nem tudjuk elfogadni."),
    ("K035", "Fentiekre tekintettel kérjük, küldje vissza a nyomtatványt."),
    ("K042", "A dokumentumok bemutatása által történő azonosítás után kapja meg a kártyát."),
    ("K043", "A döntés megküldésére postai úton kerül sor, a díj pedig levonásra kerül."),
    ("K047", "A kérelmet a tulajdonos, illetve a bérlő nyújthatja be."),
    ("K080", "A Szolgáltató a díjat évente egyszer módosíthatja."),
]

KONTROLL = """# Lomtalanítás Kertvárosban

Április 18-án, szombaton lomtalanítás lesz Kertvárosban. A lomot előző nap, pénteken 18 órától teheti ki a ház elé.

Festéket, akkumulátort és gumiabroncsot ne tegyen ki. Ezeket a hulladékudvarban vesszük át, hétköznap 8 és 16 óra között.

Ha kérdése van, hívja ügyfélszolgálatunkat a 06 1 234 5678-as számon.
"""


def jelzesek(szoveg: str) -> list[dict]:
    e, _ = meres.mer(szoveg, 20, 15)
    folyo = e.pop("_folyo")
    return [j for j in meres.egyszer_szamolva(meres.jelzesek(folyo, e, SZABALYOK, SZOTAR))
            if j["sulyossag"] in ("magas", "kozepes")]


@pytest.mark.parametrize("szabaly,szoveg", ULTETETT, ids=[s for s, _ in ULTETETT])
def test_az_ultetett_hibat_jelzi(szabaly, szoveg):
    talalt = {sid for j in jelzesek(szoveg) for sid in j.get("szabalyok", [j["szabaly"]])}
    assert szabaly in talalt, f"{szabaly} nem jelzett; talált: {sorted(talalt)}"


def test_a_tiszta_kontrollszovegen_nincs_kozepes_vagy_magas_jelzes():
    maradt = [(j["szabaly"], j["mi"]) for j in jelzesek(KONTROLL)]
    assert maradt == []
