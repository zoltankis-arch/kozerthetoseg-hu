Lefuttattam a mérőszkriptet (`python3 scripts/meres.py bemenet/03-hatosagi-level.md`). A kimenete:

# Mérés

> A mérőszám jelzés, nem ítélet. Felszíni jegyekből nem lehet megbízhatóan eldönteni, hogy egy mondat közérthető-e: Üveges (2026) magyar hivatali korpuszán a felszíni és szintaktikai jegyekből épített modell F1 = 0,58-at ért el. A számok azt mutatják meg, hol érdemes ránézni a szövegre.

Szavak: 83. Mondatok: 6. Címsorok: 0. Listaelemek: 0. Táblázatsorok: 0.

| Mutató | Érték |
|---|---|
| Átlagos mondathossz | 13,8 szó (medián 7,5) |
| Leghosszabb mondat | 37 szó |
| 20 szó feletti mondatok | 2 |
| 25 szó feletti mondatok | 2 |
| Főnevesítési jelöltek | 9 (10,8 / 100 szó) |
| „-ásra/-ésre kerül” | 5 |
| által / történő / való | 0 / 0 / 0 |
| illetve / illetőleg | 0 / 0 |
| Zárójelmélység | 1 (egymásba ágyazva: 0) |
| 15 betűnél hosszabb szavak | 1 |
| Hivatali fordulatok | 3 |
| Kettős tagadás jelöltjei | 0 |

## 20 szó feletti mondatok

- 3. mondat, 26 szó: Tájékoztatjuk, hogy a 2026. március 2-án benyújtott, építési engedély iránti kérelme elbí…
- 4. mondat, 37 szó: Fentiekre tekintettel felhívjuk, hogy a jelen felhívás kézhezvételétől számított 15 napon…

## Részletek

- Főnevesítési jelöltek: felhívás (2), benyújtására (1), csatolásra (1), elbírálásra (1), hiánypótlás (1), megszüntetésre (1), megállapításra (1), tájékoztatásunk (1)
- „kerül”-szerkezetek: elbírálásra került; megállapításra került; csatolásra nem került; benyújtására kerüljön; megszüntetésre kerül
- Hosszú szavak: tudomásulvételét
- Hivatali fordulatok: fentiekre tekintettel (1), tájékoztatjuk/tájékoztatom, hogy (1), kérjük … tudomásulvételét (1)

## Szabályonkénti jelzések

Súlyosság: a szabály alapértelmezett prioritása. Ellenőrzés: „gépi” = a szkript megbízhatóan jelzi; „jelölt” = olvasva kell eldönteni, valóban hiba-e.

| Szabály | Súlyosság | Ellenőrzés | Mit talált | Db | Példa | Javaslat |
|---|---|---|---|---|---|---|
| K012 | magas | jelölt | jogszabályhely a folyó szövegben (nézd meg, a mondat közepén áll-e) | 2 | …llenkező esetben az eljárás a 2016. évi CL. törvény 47. § (1) bekezdés b) pontja… |  |
| K020 | közepes | jelölt | 25 szónál hosszabb mondatok. | 2 |  |  |
| K035 | közepes | jelölt | Gyakori hivatali fordulatok listája alapján talált jelöltek. | 3 |  |  |
| K035 | közepes | jelölt | „tájékoztatjuk, hogy” | 1 | …ási felhívás Tisztelt Ügyfél! Tájékoztatjuk, hogy a 2026. március 2-án benyújto… | (hagyd el) |
| K036 | közepes | jelölt | Gyakori hivatali fordulatok listája alapján talált jelöltek. | 3 |  |  |
| K038 | közepes | jelölt | „postai úton, elektronikus úton, … útján” | 1 | …zési felületen keresztül vagy postai úton teljesíthető. Kérjük tájékozt… | postán, e-mailben, személyesen |
| K043 | közepes | gépi | „-ásra/-ésre kerül” szerkezetek. | 5 |  |  |
| K043 | közepes | gépi | „elbírálásra kerül” | 1 | …ítési engedély iránti kérelme elbírálásra került, melynek során megállapításra… | elbíráljuk |
| K045 | közepes | jelölt | Gyakori hivatali fordulatok listája alapján talált jelöltek. | 3 |  |  |
| K050 | közepes | jelölt | Gyakori hivatali fordulatok listája alapján talált jelöltek. | 3 |  |  |
| K050 | közepes | jelölt | „kérjük tájékoztatásunk tudomásulvételét” | 1 | …Kérjük tájékoztatásunk szíves tudomásulvételét. | (hagyd el, vagy köszönj el udvariasan) |
| K020 | alacsony | jelölt | Mondathossz: átlag, maximum és a küszöb feletti mondatok. | 2 |  |  |
| K023 | alacsony | jelölt | Mondathossz: átlag, maximum és a küszöb feletti mondatok. | 2 |  |  |
| K029 | alacsony | jelölt | 15 betűnél hosszabb szavak. | 1 |  |  |
| K032 | alacsony | jelölt | 15 betűnél hosszabb szavak. | 1 |  |  |
| K042 | alacsony | jelölt | Főnevesítési jelöltek (-ás/-és képzős főnevek). | 9 |  |  |

## Amit a mérés nem mutat meg

- Azt, hogy egy szó a szövegen belül két jelentésben szerepel-e.
- Azt, hogy az olvasó ismeri-e a szakszavakat.
- Azt, hogy a fő üzenet elöl áll-e, és kiderül-e, mit kell tennie az olvasónak.

## Mire figyeljen

Az átlagos mondathossz (13,8 szó) azért alacsony, mert a tárgysor és a megszólítás lehúzza. A két érdemi mondat 26 és 37 szavas, és a 4. mondat egyszerre közli a teendőt, a 15 napos határidőt és az eljárás megszüntetését, ezt érdemes legalább két mondatra bontani (K020, K023). Az öt „kerül”-szerkezet (K043) elrejti, ki mit csinál: nem derül ki belőle egyenesen, hogy a hatóság vizsgálta meg a kérelmet, és hogy az ügyfélnek kell beküldenie a tervezői nyilatkozatot. A törvényhely (2016. évi CL. törvény 47. § (1) bekezdés b) pont) a mondat közepén áll; előbb mondja ki saját szavaival, mi történik, ha a nyilatkozat nem érkezik meg, a hivatkozás pedig kerüljön a mondat végére (K012). A „Tájékoztatjuk, hogy” és a „Kérjük tájékoztatásunk szíves tudomásulvételét” elhagyható (K035, K050), a „postai úton” helyett elég a „postán” (K038).

Amit a szkript nem lát, de olvasva feltűnt: a fő üzenet (hiányzik a tervezői nyilatkozat, 15 napon belül küldje be) nem az első mondatban áll (K002, K003). A beküldéshez nincs megadva a felület neve vagy címe, a postacím és az ügyszám (K004). Mivel a levél határidőt és jogkövetkezményt közöl, átírás után érdemes néhány ügyféllel kipróbálni (K076, `proba` parancs).
