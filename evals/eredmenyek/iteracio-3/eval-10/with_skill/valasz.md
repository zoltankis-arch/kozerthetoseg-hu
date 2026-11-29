Felvettem a Mintaváros Önkormányzata levélírási lapját a skill forrásai közé. Új szabályt nem hozott: mindhárom pontját egy meglévő szabály már kimondja. A mondathosszról viszont mást mond, mint a skill, ezért a K020-ba eltérésbejegyzés került.

## 1. A forrásfájl

`assets/adatok/forrasok/mintavaros-levelirasi-lap-2026.toml`

- Rövid név: Mintaváros 2026; prioritás: A; feldolgozottság: teljes.
- Licenc: a lap szerint szabadon terjeszthető a forrás megjelölésével.
- URL nincs megadva, ezért a rekord bibliográfiai adattal hivatkozik a lapra.
- Egy fejezet („Levélírás a mintavárosi hivatalban”, 1. oldal), három tétel. Mindhárom tétel szabály típusú.

## 2. Leképezés

| Tétel | Tartalom (saját szavakkal) | Cél |
|---|---|---|
| #001 | A levél az első mondatában mondja meg, miről szól. | K002 (összevonva) |
| #002 | Egy mondat legfeljebb 18 szó lehet. | K020 (összevonva, eltéréssel) |
| #003 | „amennyiben” helyett „ha” | K036 (összevonva) |

Szabályba került 3 tétel, mindhárom összevonással. Referenciába 0, kihagyva 0. A #003-at az „amennyiben” szótári pár forráslistájához is hozzáadtam (`assets/adatok/szotar.toml`).

## 3. Új szabályok és eltérések

Új szabály nincs.

Új eltérésbejegyzés a K020-ban: a lap minden mondatra 18 szavas felső határt ad. A skill továbbra is az átlagot követi (15–20 szó), és a 20 szónál hosszabb mondatot csak jelöltként mutatja. A merev határt azért nem veszi át, mert hivatali szövegben egy pontos feltétel gyakran hosszabb mondatot kíván. Üveges (2026) eredménye szerint a felszíni hossz önmagában nem dönti el az érthetőséget, és a lap nem ad kutatási alátámasztást a 18 szóhoz.

## 4. Tétel nélküli fejezet

Nincs. A lap utolsó mondata (szabadon terjeszthető) felhasználási feltétel, ezért a licenc mezőbe került, nem tételnek.

## 5. Generálás és ellenőrzés

A `generalas.py` frissítette a generált referenciákat: `szabalyok.md`, `szabaly-index.md`, `szotar.md`, `forrasok.md`, `lefedettseg.md`, `szabalyok-cel-es-tartalom.md`, `szabalyok-mondat.md`, `szabalyok-szo.md`.

Az `ellenorzes.py` ebben a másolatban egy hibát jelez: a SKILL.md `name` mezője (kozerthetoseg-hu) nem egyezik a mappa nevével (skill). Ez a másolat elhelyezéséből adódik, nem a felvételből: a változatlan skillmásolat ugyanezt a hibát adja. Egy kozerthetoseg-hu nevű ideiglenes másolatban az ellenőrzés zöld: 21 forrás, 606 leltártétel, 83 aktív és 0 visszavont szabály.

## 6. Verzió és CHANGELOG

Új forrás került be, ezért minor emelést végeztem:

- forráskatalógus: 1.4.1 → 1.5.0 (`assets/adatok/katalogus.toml` és a SKILL.md `metadata.forraskatalogus` mezője);
- skill: 1.8.0 → 1.9.0 (SKILL.md `metadata.version`).

A skill mappájában nincs CHANGELOG.md, ezért a bejegyzés szövegét itt adom meg:

> ### Hozzáadva
> - Új forrás: Mintaváros Önkormányzata, Levélírási lap (2026), A prioritás. Három tétele a K002, a K020 és a K036 szabályba került.
> - K020: eltérésbejegyzés a lap 18 szavas mondathatáráról. A skill továbbra is a 15–20 szavas átlagot követi.

Megjegyzés: a lap kitalált mintaforrás. A nyilvános repóba csak akkor kerüljön be, ha valódi forrás váltja fel.
