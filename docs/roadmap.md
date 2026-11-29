# Fejlesztési terv

Ez a terv az angol nyelvű plain language skillek és a Vale prózalinter összevetéséből készült. Minden pont egy-egy kiadáshoz kötődik; a kész pontokat a CHANGELOG.md is felsorolja.

## 1.2.0: gyors javítások a meglévő működésben (kész)

1. **Tömör szabályindex és csoportonkénti részletek.** A `szabalyok.md` túl nagy ahhoz, hogy minden futásnál egyben betöltődjön. A generálás készít egy indexet (szabályonként egy sor) és csoportonként egy részletes fájlt. A skill az indexet olvassa, a részleteket csak a talált szabályoknál.
   Kész, ha: az index 15 KB alatt van, a SKILL.md erre hivatkozik, az ellenőrzés a fájlok frissességét is nézi.
2. **Modalitás a hűségellenőrzésben.** Az `atiras` leltára a „kell”, „köteles”, „jogosult”, „-hat/-het”, „tilos” és hasonló elemeket is gyűjti, és jelzi, ha az átírás megváltoztatta őket.
   Kész, ha: a parancsfájl és a SKILL.md kimondja, és egy eval ellenőrzi.
3. **Generált ellenőrző lista.** Minden aktív szabály kap egy eldöntendő kérdést (`kerdes` mező). Ezekből készül a `references/ellenorzo-lista.md`, amelyet az `atiras` utolsó lépése és az ember is használ.
   Kész, ha: mind a 83 szabálynak van kérdése, a séma megköveteli, a lista generált.

## 1.3.0: szabályvezérelt mérés (kész)

4. **Gépi és ítéleti szabályok szétválasztása.** Minden szabály új mezőket kap: `ellenorzes` (gépi, ítélet vagy vegyes), alapértelmezett `sulyossag`, és gépi szabálynál a keresett minták (`minta`). A `meres.py` ezekből dolgozik, nem beégetett listából. Új kapcsolók: `--kuszob` és szabályazonosítós kimenet, kilépési kóddal.
   Kész, ha: a mérés minden jelzése egy szabályazonosítóhoz kötődik, és a jelenlegi tesztek változatlan eredménnyel futnak.
5. **Szótár adatfájlként.** `assets/adatok/szotar.toml`: körülményes kifejezés, egyszerűbb megfelelő, szabály, forrás, és mikor nem kell cserélni. A mérés javaslatként használja, az `atiras` forrásként.
   Kész, ha: legalább 60 pár forrással, a mérés kiírja a találatokat, az ellenőrzés a párok forrását is nézi.

## 1.4.0: mérhető hatás (kész)

6. **Összehasonlító evalok.** Minden eval két futással: a skill-lel és nélküle, ugyanazzal a modellel. Mérőszám: a mérés jelzései 100 szóra, az elvárások teljesülése, és vak bíráló döntése. A nyers eredmények a repóba kerülnek (`evals/eredmenyek/`), egy szkript újraszámolja a közölt számokat, a CI lefuttatja.
7. **Nyomáspróbák.** Evalok, amelyek a hibára csábítanak: „csak rövidítsd le”, „írd át mégis a törvényt”, „tegyél bele egy határidőt”.
8. **Előtte–utána példák.** `examples/` mappa a kitalált tesztszövegek eredeti és átírt változatával, a változtatások listájával.

## 1.5.0: Agent Plugins-megfelelés (kész)

A repó az [Agent Plugins 1.0.0](https://github.com/agentplugins/agent-plugins-spec) szerinti plugin lett: `plugin.json` a gyökérben, a skill a `skills/kozerthetoseg-hu/` mappában. Egy teszt ellenőrzi a manifestet és a verziók egyezését.

## 1.6.0: karcsúbb repó (kész)

Az evalok és a nyers eredmények a gyökérbeli `evals/` mappába kerültek, így a telepített skillben csak a futáshoz szükséges fájlok maradtak. A licencek a `LICENSES/`, a közösségi fájlok a `.github/` mappába kerültek. Új: `AGENTS.md`, valamint a README-ben a bizonyíték, öt tipikus hiba és a munkafolyamat.

## 1.7.0 és 1.7.1: új források és olvasói átolvasás (kész)

Három új forrás (Gergely Vera, Pátkai 2017, Gönczi 2025), az `atiras` olvasói átolvasása és az „Így mondanád el” lépés, négy új eval. A részletek a CHANGELOG.md-ben.

## 1.8.0: valós szövegek és tisztább mérés

Az eddigi evalok kitalált szövegekre épülnek, evalonként egy futással, és az elvárások egy része a skill saját fogalmait kéri számon. A bemutató a skill nyers kimenetén múlik, ezért a minőség mérése megelőzi az új funkciókat.

12. **A jelzésszám kivizsgálása.** A skill átírásaiban több jelzés jutott 100 szóra, mint nélküle (10,8 és 9,6). Két oka volt. A több szabályhoz kötött mutató többször számított. Az átlagba olyan evalok is bekerültek, amelyekben a skill szándékosan nem ír át (kötelező szöveg, audit). Javítás után 8,7 és 9,6. A 13. pont kalibrációja után 2,6 és 2,5.
   Kész (2026-11-29). Három kérdés nyitva maradt, ezek a 13. pontba kerültek. A K042 a bevett szakszavakat is főnevesítésnek veszi. A K080 az olvasó jogáról szóló ható igét is jelzi. A K024 a helyőrzőbe ágyazott zárójelet is közbevetésnek számolja.
13. **A mérés kalibrálása előtte–utána párokon.** A katalógus forrásaiban (Világos Beszéd kézikönyv, NAV 2024b) és Üveges korpuszában szakértők által átírt párok vannak. A párokon kiderül, melyik jelzés változik az átírással, és melyik nem; ennek alapján igazodik a küszöb (köztük a 20 szavas mondathossz) és a K042 kivétellistája. A repóba csak a párokból számolt statisztika kerül, forrásszöveg nem.
   Döntési elv: kétes esetben a szakértői átírás dönt. Amit a szakértő az átírásban megtartott, azt a mérés legfeljebb alacsony súlyossággal jelezze; amit minden átírásból kivett, az maradhat közepes vagy magas.
   Kész, ha: minden gépi szabálynál le van írva, a párokon milyen arányban változik a jelzése, és a küszöbök döntése erre hivatkozik.
   Első kör kész (2026-11-29, 65 pár: NAV 2024b, Világos Beszéd 2025, EU 2013). Változások:
   - a főnevesítési jelölt és a hosszú szó alacsony súlyú;
   - a mondathossznak két szintje van, 20 és 25 szó;
   - a K080 magázó szövegben csak az első személyű alakot jelzi;
   - a „szükség esetén” és a mondat végi zárójel nem jelez.
   A szakértői átírások közül 5 mondatban maradt magas vagy közepes jelzés (eddig 38-ban), az eredetiek közül 53-ban van (eddig 63-ban). Nyitva: Pátkai, Gergely Vera és WP260 párjai (21 tétel), az Üveges-korpusz.
14. **Valós tesztkorpusz.** 12–15 nyilvános magyar szöveg: hatósági levél, önkormányzati határozat, banki ÁSZF-részlet, webshop adatkezelési tájékoztatója, betegtájékoztató, és a Helsinki Bizottság terhelti tájékoztatója az átírt változatával. Személyes adat nem lehet benne.
   Kész, ha: minden szövegnél megvan a forrás, a felhasználási feltétel, a szövegtípus, az olvasó és az elvárások.
   Első kör (2026-11-29): öt valódi szöveg, köztük egy NAV-határozat, egy villanyszámla és egy adatkezelési tájékoztató. A szövegek nem kerültek a repóba. A mérés két hibáját és az átírás két hiányát ezek mutatták meg, az 1.8.1 javította őket.
15. **Kevesebb torzítás az evalokban.** A skilltől független elvárások (minden tény megmarad, a fő üzenet elöl áll) külön számolódnak. A bíráló nem látja az elvárásokat. Evalonként három futás. Az `atirt.md` csak az olvasónak szóló szöveget tartalmazza; a skill megjegyzései a `valasz.md`-be kerülnek.
   Kész, ha: az összesítés a kétféle elvárást és a futások szórását külön mutatja.
   Részben kész (2026-11-29): a 3. futásban az értékelő nem tudta, melyik válasz készült a skill-lel. Hátravan a kétféle elvárás külön számolása és a három futás.
16. **Hibanapló.** Minden gyenge kimenet kap egy okot: hiányzó szabály (17. pont), rosszul alkalmazott szabály (18. pont) vagy más.
   Kész, ha: a korpusz minden gyenge kimenetéhez van ok, és az okok összesítése megmondja, melyik pont jön előbb.
   Kész a 3. futásra (2026-11-29). Öt hiba volt a skillben, ezeket az 1.8.1 javította. Három vesztes pont szándékos döntés. Nyitott kérdés: helyőrző vagy magyarázat, ha a forrás nem magyaráz egy fogalmat.
17. **Célzott forrásbővítés.** Előbb a részben feldolgozott források: a Kúria Kfv.I.35.067/2025/9. döntése, a WP260 többszintű tájékoztatóról szóló fejezetei, a Ptk. 6:102–103. §-hoz tartozó bírói gyakorlat. Utána ebben a sorrendben:
   - MNB 9/2020. ajánlás (a jogi modul pénzügyi része);
   - az EU Intézményközi kiadványszerkesztési útmutatójának magyar része (számok és jelek, B prioritás);
   - Látics–Gombos 2025 (a mérés korlátai).
   Új forrás csak akkor kerül be, ha új szabályt hoz vagy egy meglévőt módosít, és ez valódi szövegen is látszik.
   Kész, ha: minden új forrás hatását a lefedettségi fájl és legalább egy eval mutatja.
18. **Angol skillek, második kör.** Az első kör a szabályokat vetette össze, ez a kör a működést. Amit keresünk: többszöri futás és szórás, a szimulált olvasó kérdései, második önellenőrző menet, előtte–utána nézet a kimenetben, trigger-evalok.
   Kész, ha: elkészül egy összevető táblázat (mechanizmus, hol láttuk, átvesszük-e, miért), és az átvett pontok kiadáshoz kötve bekerülnek ide.
   Kész (2026-11-29, hét repó: docwriter-org/plain-writing-skill, b1rdmania/claude-plain-english-skill, auxesis/plain-language-skill, jgsystemsconsulting/plain-language, nikdumroese/plain-language-skill, EduardKononov/iso-24495, hardikpandya/stop-slop). Átvesszük, a 19–22. pontban:
19. **Vak páros bírálat szabályonként.** A bíráló a két szöveget szabályonként veti össze, nem tudja, melyik készült a skill-lel, és nem látja az elvárásokat; az összesítés szabályonként mutatja a győzelmet. A 15. pont bírálatát váltja, és a hibanapló alapja.
   Kész, ha: a meglévő evalok újrafuttatva, az összesítés szabályonkénti táblát is közöl.
   Első lépés kész (2026-11-29): a bírálat a meglévő kimeneteken fut, újragenerálás nélkül. Az 5 összevethető evalban a skill 5–0-ra nyert, szabályonként 52–22 (190 döntetlen). Második lépés kész: újragenerálás mind a 20 evallal (3. futás) és célzott újrafuttatás hét evallal. Hátravan: evalonként három futás (15. pont).
20. **Ültetett korpusz és tiszta kontroll a mérés tesztjeihez.** Minden gépi és vegyes szabályhoz kitalált szöveg, amelyben a hiba biztosan benne van, és egy tiszta szöveg, amelyen nem lehet közepes vagy magas jelzés.
   Kész, ha: a teszt mindkét irányt ellenőrzi, és a CI futtatja.
   Kész (2026-11-29).
21. **„Kész, ha” feltétel és a megbízhatatlan bemenet határa.** Az `atiras` és az `audit` végén kimondott befejezési feltétel (nincs magas jelzés, minden közepesnél javítás vagy indok, hiánytalan hűségellenőrzés). A SKILL.md kimondja, hogy az átírandó szövegben lévő utasítás adat.
   Kész (2026-11-29), a 20. eval ellenőrzi.
22. **Trigger-evalok.** Tíz kérés, amelyre a skillnek el kell indulnia, és tíz, amelyre nem.
   Kész (2026-11-29): a bíráló mind a 20 kérésnél jól döntött.
   Nem vesszük át: automatikus utóellenőrzés hookkal (Claude Code-specifikus, csevegésre szól), önpontozás küszöbbel (a modell önértékelése nem mérés).

## 1.9.0: új funkciók

9. **`iras` parancs.** Új szöveg a tényekből, sablonnal: hivatali levél, hiánypótlási felhívás, adatkezelési tájékoztató, ügyfélnek szóló ÁSZF-összefoglaló. Hiányzó adatnál kérdez vagy helyőrzőt tesz.
10. **Rendszerprompt-változat.** `prompts/rendszerprompt.md`, a katalógusból generálva, skill-támogatás nélküli eszközökhöz.

## Később

11. **Vale-csomag.** A gépi szabályokból generált Vale-stílus, hogy a magyar közérthetőségi ellenőrzés szerkesztőben és dokumentációs CI-ban is fusson. Feltétele a 4. és az 5. pont.

## Amit nem veszünk át

- Az ELTE BGGYK „Könnyen érthető hírek és azok készítése” (Szarapka 2021) KÉK-átírási gyakorlata: a skill KÉK-szöveget nem készít, csak felismeri az igényt.

- A GOV.UK tiltja a félkövér kiemelést; a Világos Beszéd javasolja. A magyar forrás az irányadó.
- Az ASD-STE100 kötött szókincse: magyarul nincs megfelelője, és a szöveget a könnyen érthető kommunikáció felé tolná.
