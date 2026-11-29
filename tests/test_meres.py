import json
import re
import sys
import types

import meres
from conftest import EVALS, SKILL, futtat


def test_mondatbontas_roviditesek_es_datumok():
    szoveg = ("A határidő 2026. április 4-én jár le. Pl. Kovács J. Péter is beadta. "
              "A díj 5000 Ft. Fizesse be! A 3. § szerint kell eljárni. Kérdése van? Hívjon.")
    m = meres.mondatokra_bont(szoveg)
    assert m == [
        "A határidő 2026. április 4-én jár le.",
        "Pl. Kovács J. Péter is beadta.",
        "A díj 5000 Ft.",
        "Fizesse be!",
        "A 3. § szerint kell eljárni.",
        "Kérdése van?",
        "Hívjon.",
    ]


def test_markdown_elofeldolgozas():
    szoveg = ("---\nname: x\ndescription: frontmatter. Nem mondat.\n---\n<!-- megjegyzés. Ez nem mondat. -->\n# Cím\n\nElső bekezdés.\n\n"
              "- listaelem egy\n- listaelem kettő\n\n| a | b |\n|---|---|\n| c | d |\n\n"
              "```\nkód. Ez sem mondat.\n```\nA `kód` itt sorközi.")
    egysegek = meres.elofeldolgoz(szoveg)
    fajtak = [f for f, _ in egysegek]
    assert fajtak.count("cim") == 1
    assert fajtak.count("listaelem") == 2
    assert fajtak.count("tablazat") == 2
    teljes = " ".join(t for _, t in egysegek)
    assert "megjegyzés" not in teljes
    assert "frontmatter" not in teljes
    assert "Ez sem mondat" not in teljes
    assert "kód" not in teljes


def test_mutatok():
    szoveg = ("A határozat a kérelmező részére megküldésre kerül, illetve a Hatóság által történő "
              "felülvizsgálásra kerül sor (a GDPR (6. cikk (1) bekezdés)). Amennyiben kérdése van, "
              "a nyilatkozat nem mellőzhető. Az adatkezelési-tájékoztató-módosítás kötelező.")
    e, _ = meres.mer(szoveg)
    assert e["kerul_szerkezet"]["db"] == 2
    assert e["altal_torteno_valo"]["által"]["db"] == 1
    assert e["altal_torteno_valo"]["történő"]["db"] == 1
    assert e["illetve_illetoleg"]["illetve"] == 1
    assert e["zarojelmelyseg"]["legnagyobb_melyseg"] == 3
    assert e["tagadas"]["db"] == 1
    assert any(h["fordulat"] == "amennyiben" for h in e["hivatali_fordulatok"])
    assert e["hosszu_szavak"]["db"] >= 1
    assert e["fonevesites"]["jeloltek"] >= 2


def test_kuszob_feletti_mondatok():
    hosszu = " ".join(["szó"] * 25) + "."
    e, _ = meres.mer(hosszu + " Rövid mondat.")
    assert e["mondathossz"]["kuszob_feletti"] == 1
    assert e["mondathossz"]["maximum"] == 25


def test_lexikalizalt_fonev_nem_jelolt():
    e, _ = meres.mer("A kérdése és a szerződés bekezdése rendben van.")
    assert e["fonevesites"]["jeloltek"] == 0


def test_cli_markdown_es_json(tmp_path, capsys):
    f = tmp_path / "a.md"
    f.write_text("Megküldésre kerül a határozat. Ezt fizesse be!", encoding="utf-8")
    kod, ki, _ = futtat(meres, [str(f)], capsys)
    assert kod == 0
    assert ki.splitlines()[2].startswith("> A mérőszám jelzés, nem ítélet.")
    assert "két jelentésben" in ki
    kod, ki, _ = futtat(meres, ["--json", str(f)], capsys)
    assert kod == 0
    adat = json.loads(ki)
    assert list(adat)[0] == "figyelmeztetes"
    assert adat["kerul_szerkezet"]["db"] == 1


def test_determinisztikus(capsys):
    f = EVALS / "szovegek" / "03-hatosagi-level.md"
    _, egy, _ = futtat(meres, ["--json", str(f)], capsys)
    _, ketto, _ = futtat(meres, ["--json", str(f)], capsys)
    assert egy == ketto


def test_hibak(tmp_path, capsys):
    kod, _, hiba = futtat(meres, [str(tmp_path / "nincs.md")], capsys)
    assert kod == 2 and "nem található" in hiba
    ures = tmp_path / "ures.md"
    ures.write_text("  \n", encoding="utf-8")
    kod, _, hiba = futtat(meres, [str(ures)], capsys)
    assert kod == 2 and "üres" in hiba
    kod, _, hiba = futtat(meres, ["--kuszob", "0", str(ures)], capsys)
    assert kod == 2


def test_huspacy_hianyzik(tmp_path, capsys, monkeypatch):
    monkeypatch.setitem(sys.modules, "spacy", None)
    f = tmp_path / "a.md"
    f.write_text("Egy mondat.", encoding="utf-8")
    kod, _, hiba = futtat(meres, ["--huspacy", str(f)], capsys)
    assert kod == 3
    assert "HuSpaCy" in hiba


def test_huspacy_mukodik_hamis_modellel(tmp_path, capsys, monkeypatch):
    class Tok:
        def __init__(self, dep):
            self.dep_ = dep
            self.head = self

    def nlp(szoveg):
        gyoker, a, b = Tok("ROOT"), Tok("nsubj"), Tok("advcl")
        a.head, b.head = gyoker, a
        return [gyoker, a, b]

    hamis = types.SimpleNamespace(load=lambda nev: nlp)
    monkeypatch.setitem(sys.modules, "spacy", hamis)
    f = tmp_path / "a.md"
    f.write_text("Egy mondat. Még egy mondat.", encoding="utf-8")
    kod, ki, _ = futtat(meres, ["--json", "--huspacy", str(f)], capsys)
    assert kod == 0
    h = json.loads(ki)["huspacy"]
    assert h["fuggosegi_melyseg_max"] == 2
    assert h["beagyazott_tagmondatok"] == 2


def test_szabalyonkenti_jelzesek(tmp_path, capsys):
    f = tmp_path / "level.md"
    f.write_text("Amennyiben a kérelem elbírálásra kerül, tájékoztatjuk, hogy a döntés és/vagy "
                 "a határozat postai úton megküldésre kerül.", encoding="utf-8")
    kod, ki, _ = futtat(meres, ["--json", str(f)], capsys)
    assert kod == 0
    j = json.loads(ki)["jelzesek"]
    szabalyok = {x["szabaly"] for x in j}
    assert {"K036", "K043", "K047", "K038"} <= szabalyok
    szotar = [x for x in j if x["honnan"] == "szótár" and "amennyiben" in x["mi"]]
    assert szotar and szotar[0]["javaslat"] == "ha"
    assert all(x["sulyossag"] in ("magas", "kozepes", "alacsony") for x in j)


def test_kozertheto_szovegben_nincs_magas_jelzes(capsys):
    f = EVALS / "szovegek" / "08-kozertheto-level.md"
    kod, _, _ = futtat(meres, ["--max-jelzes", "0", "--szint", "magas", str(f)], capsys)
    assert kod == 0


def test_kuszob_tullepes_kilepesi_kod(capsys):
    f = EVALS / "szovegek" / "03-hatosagi-level.md"
    kod, _, hiba = futtat(meres, ["--max-jelzes", "0", str(f)], capsys)
    assert kod == 1 and "meghaladja" in hiba


def test_ugyanarra_ugyanazt_adja(capsys):
    f = EVALS / "szovegek" / "02-adatkezelesi-reszlet.md"
    _, egy, _ = futtat(meres, ["--json", str(f)], capsys)
    _, ketto, _ = futtat(meres, ["--json", str(f)], capsys)
    assert egy == ketto


def test_a_tobb_szabalyhoz_kotott_mutato_egyszer_szamit():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    szoveg = "A kötelezettségvállalási nyilatkozatot a nyilvántartásbavételi kérelemmel együtt küldje el."
    e, _ = meres.mer(szoveg, 20, 15)
    folyo = e.pop("_folyo")
    j = meres.jelzesek(folyo, e, szabalyok, szotar)
    hosszu = [x for x in j if x["honnan"] == "mutató" and x["mi"] == meres.METRIKAK["hosszu_szavak"]]
    assert len(hosszu) >= 2
    egyszer = [x for x in meres.egyszer_szamolva(j)
               if x["honnan"] == "mutató" and x["mi"] == meres.METRIKAK["hosszu_szavak"]]
    assert len(egyszer) == 1
    assert sorted(egyszer[0]["szabalyok"]) == sorted(x["szabaly"] for x in hosszu)


def test_a_kizarolagos_nem_tagado_szo():
    e, _ = meres.mer("Ha nem ön a kizárólagos tulajdonos, szerezzen be hozzájáruló nyilatkozatot!", 20, 15)
    assert e["tagadas"]["db"] == 0
    e, _ = meres.mer("Nem zárja ki a kérelmet, de nem kizárt, hogy hiánypótlás kell.", 20, 15)
    assert e["tagadas"]["db"] == 1


def test_a_mutatoval_fedett_szotarpar_egyszer_szamit():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    e, _ = meres.mer("A NAV intézkedik a helyes adónemre történő átvezetésről.", 20, 15)
    folyo = e.pop("_folyo")
    j = meres.jelzesek(folyo, e, szabalyok, szotar)
    assert any(x["honnan"] == "szótár" and x["mi"] == "„történő”" for x in j)
    egyszer = meres.egyszer_szamolva(j)
    assert not any(x["honnan"] == "szótár" and x["mi"] == "„történő”" for x in egyszer)
    assert any(x["honnan"] == "mutató" and x["mi"] == meres.METRIKAK["altal_torteno_valo"] for x in egyszer)


def test_a_fonevesitesi_jelolt_alacsony_a_torteno_kozepes():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    e, _ = meres.mer("A bevallás elektronikus úton történő benyújtására a megállapítás után kerül sor.", 20, 15)
    folyo = e.pop("_folyo")
    j = {x["mi"]: x for x in meres.jelzesek(folyo, e, szabalyok, szotar) if x["honnan"] == "mutató"}
    assert j[meres.METRIKAK["fonevesites"]]["sulyossag"] == "alacsony"
    assert j[meres.METRIKAK["altal_torteno_valo"]]["sulyossag"] == "kozepes"


def test_a_bevett_szakszo_nem_fonevesitesi_jelolt():
    e, _ = meres.mer("Az eljárás során a bevallást és az ellenőrzések eredményét a szolgáltatás változásaival együtt nézzük.", 20, 15)
    szavak = {d["szo"] for d in e["fonevesites"]["leggyakoribbak"]}
    assert not szavak & {"eljárás", "bevallást", "ellenőrzések", "szolgáltatás", "változásaival"}


def test_a_hosszu_szo_alacsony_sulyossagu():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    e, _ = meres.mer("Az ügyfélszolgálatunkon a kötelezettségvállalási nyilatkozatot is átvesszük.", 20, 15)
    folyo = e.pop("_folyo")
    j = [x for x in meres.jelzesek(folyo, e, szabalyok, szotar) if x["mi"] == meres.METRIKAK["hosszu_szavak"]]
    assert j and all(x["sulyossag"] == "alacsony" for x in j)


def test_a_mondathossz_ket_szintje():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    huszonkettő = "Ez " + " ".join(["szó"] * 21) + " vége."
    harminc = "Az " + " ".join(["szó"] * 29) + " vége."
    e, _ = meres.mer(huszonkettő + " " + harminc, 20, 15)
    assert e["mondathossz"]["kuszob_feletti"] == 2
    assert e["mondathossz"]["eros_kuszob_feletti"] == 1
    folyo = e.pop("_folyo")
    j = {(x["szabaly"], x["mi"]): x for x in meres.jelzesek(folyo, e, szabalyok, szotar)}
    assert j[("K020", meres.METRIKAK["mondathossz"])]["sulyossag"] == "alacsony"
    assert j[("K020", meres.METRIKAK["mondathossz_25"])]["sulyossag"] == "kozepes"


def test_a_hato_ige_magazo_szovegben_csak_a_kiado_alakjat_jelzi():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    def k080(szoveg):
        e, _ = meres.mer(szoveg, 20, 15)
        folyo = e.pop("_folyo")
        return sum(x["db"] for x in meres.jelzesek(folyo, e, szabalyok, szotar) if x["szabaly"] == "K080")
    assert k080("Ha segítségre van szüksége, Ön a kormányhivatalnál kérelmezheti.") == 0
    assert k080("Az Ön adatait harmadik félnek is átadhatjuk.") == 1
    assert k080("A szolgáltató az adatokat harmadik félnek is átadhatja.") == 1


def test_a_szukseg_eseten_nem_jelzes():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    def eseten(szoveg):
        e, _ = meres.mer(szoveg, 20, 15)
        folyo = e.pop("_folyo")
        return [x for x in meres.jelzesek(folyo, e, szabalyok, szotar) if x["mi"] == "„esetén”"]
    assert not eseten("Szükség esetén igényelhet határidő-módosítást.")
    assert eseten("Késedelmes fizetés esetén kamatot számítunk fel.")


def test_a_mondat_vegi_zarojeles_hivatkozas_nem_kozbevetes():
    vegen = "A BKK látja el a feladatokat (a 20/2012. [III. 14.] Főv. Kgy. rendelet 1. § [1] bekezdése alapján)."
    kozben = "A BKK (a 20/2012. [III. 14.] Főv. Kgy. rendelet alapján) látja el a feladatokat."
    e, _ = meres.mer(vegen, 20, 15)
    assert e["zarojelmelyseg"]["egymasba_agyazott"] == 0
    e, _ = meres.mer(kozben, 20, 15)
    assert e["zarojelmelyseg"]["egymasba_agyazott"] > 0


def test_jogszabaly_rovidites_szam_elott_nem_mondathatar():
    szoveg = ("A panaszra a Be. 369. § (1) bekezdése vonatkozik. A Btk. 396. § szerint minősül. "
              "Postacím: 8201 Veszprém Pf. 134. Fizesse be. 5 napja van rá.")
    assert meres.mondatokra_bont(szoveg) == [
        "A panaszra a Be. 369. § (1) bekezdése vonatkozik.",
        "A Btk. 396. § szerint minősül.",
        "Postacím: 8201 Veszprém Pf. 134.",
        "Fizesse be.",
        "5 napja van rá.",
    ]


def test_a_jelentesben_egy_talalat_egy_sor():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    szoveg = ("Tájékoztatjuk, hogy a kérelmet a hivatal által kiadott nyomtatványon kell benyújtani. "
              "Felhívjuk figyelmét, hogy a határidő 15 nap.")
    e, _ = meres.mer(szoveg, 20, 15)
    folyo = e.pop("_folyo")
    e["jelzesek"] = meres.jelzesek(folyo, e, szabalyok, szotar)
    sorok = [s for s in meres.markdown(e).splitlines() if re.match(r"\| K\d", s)]
    mik = [s.split(" | ")[3] for s in sorok]
    assert len(mik) == len(set(mik))
    assert not any("„által”, „történő”, „való”" in m for m in mik)
    assert any(s.startswith("| K035, K036") for s in sorok)


def test_az_eseten_kozepes_sulyossagu():
    szabalyok, szotar = meres.katalogus_betolt(SKILL)
    e, _ = meres.mer("Késedelmes fizetés esetén kamatot számítunk fel.", 20, 15)
    folyo = e.pop("_folyo")
    j = [x for x in meres.jelzesek(folyo, e, szabalyok, szotar) if x["mi"] == "„esetén”"]
    assert j and j[0]["sulyossag"] == "kozepes"
