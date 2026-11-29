# Változásnapló

Minden lényeges változás ebben a fájlban szerepel. A formátum a
[Keep a Changelog](https://keepachangelog.com/hu/1.1.0/) ajánlását követi,
a verziózás a [Szemantikus verziókezelést](https://semver.org/lang/hu/).

Verzióemelés: új forrás vagy új szabály: minor; megfogalmazás-javítás:
patch; szabály visszavonása vagy parancs átnevezése: major.

## [Kiadatlan]

## [1.8.0] - 2026-11-29

### Hozzáadva

- Vak páros bírálat szabályonként (`tools/vak_biralat.py`, roadmap 19. pont). A bíráló a két átírt szöveget a katalógus 83 szabálya mentén veti össze; nem tudja, melyik készült a skill-lel, és nem látja az elvárásokat. A kimenetről szóló megjegyzések (például „A skill nem talál ki határidőt”) mindkét szövegből kimaradnak. Az összesítés (`tools/eval_osszesit.py`) szabályonként is közli az eredményt.
- Az első futás a meglévő 9 átírási evalon (az iteráció 2 kimenetein, újragenerálás nélkül): az 5 összevethető evalban a bíráló mind az ötször a skill-lel készült szöveget tartotta jobbnak; a szabályonkénti döntések közül 52 a skill, 22 az alapváltozat javára dőlt el (190 döntetlen). A kötelező szöveges evalok közül kettőben (5., 14.) az alapváltozat nyert, mert szabadabban magyarázott.

### Változott

- A mérés mutatónként is kaphat saját súlyosságot (`meres.METRIKA_SULYOSSAG`). A szakértői előtte–utána párokon kalibrálva (65 pár, NAV 2024b, Világos Beszéd 2025, EU 2013): a főnevesítési jelölt (K042) alacsony, mert az átírt mondatok majdnem felében is megmaradt. Az „által / történő / való” mutató közepes marad: minden átírásból eltűnt.
- A főnevesítési jelölt kihagyja a szakértői átírásokban megmaradó bevett szakszavakat: bevallás, eljárás, ellenőrzés, kapcsolattartás, lefoglalás, nyugellátás, szolgáltatás, vámkezelés, változás.
- A hosszú szó mutatója (K029, K032) alacsony súlyosságú. A szakértői párokon nem választotta szét a két változatot: hosszú szó 12 átírt és 10 eredeti mondatban volt.
- A mondathossz két szintű (K020): a 20 szó feletti mondat alacsony súlyú jelölt, a 25 szó feletti közepes (új mutató: `mondathossz_25`). A 65 szakértői párban egy átírt mondat sem volt 25 szónál hosszabb.
- A K080 keresőmintája magázó szövegben csak az E/1-es és T/1-es ható igét jelzi (új mintamező: `regex_magazo`). A szakértői párokban a „kérelmezheti” az olvasó lehetőségéről szólt, mégis jelzett.
- A „szükség esetén” állandósult kifejezés, a K022 szótárpárja nem jelzi.
- A zárójelmélység (K024) nem számolja a mondat végén álló zárójelet. A Világos Beszéd által ajánlott forma (jogszabályhely zárójelben a mondat végén) eddig beágyazott közbevetésként jelzett, és ütközött a K012-vel.

### Javítva

- A több szabályhoz kötött beépített mutató (például a hosszú szavak a K029 és a K032 alatt, a mondathossz a K020 és a K023 alatt) az összesítésben egyszer számít. Új függvény: `meres.egyszer_szamolva()`; ezt használja a `--max-jelzes` és a `tools/eval_osszesit.py`. A jelentés szabályonkénti táblázata nem változott.
- Az evalok jelzésszám-átlaga csak az összevethető átírásokból számol. Kötelező szövegnél (5., 6., 14. eval) és auditnál (1. eval) a skill szándékosan nem ír át szabadon, ezért ezek kimaradnak; az `evals.json` és az iteráció metaadata `jelzes_osszevetheto` mezővel jelöli őket. A két javítás után az érték skill-lel 8,7, nélküle 9,6 jelzés 100 szóra (5 átírás); a korábbi 10,8 és 9,6 ezt a két hibát tartalmazta. A „Változott” rész kalibrációja után: 2,6 és 2,5.
- Ha egy szótárpárt egy beépített mutató is számol (a „történő”, „által”, „való” szót az „által / történő / való” mutató), az összesítésben egyszer számít (`meres.MUTATO_SZOTAR_FEDES`). A NAV 2024b párjain a „történő” 20 mondatban kétszer jelzett.
- A kettős tagadás jelölése (K026, K046) nem veszi tagadó szónak a „kizárólag”, „kizárólagos” alakot. A NAV 2024b előtte–utána párjain ez volt az egyetlen ilyen jelzés a szakértői átírásban („Ha nem ön a kizárólagos tulajdonos…”).

A szabálykatalógus verziója 1.4.1: a K020 mérése és a K080 keresőmintája változott, új szabály vagy forrás nincs.

A kalibráció eredménye: a 65 szakértői előtte–utána pár eredeti mondatai közül 53-ban van magas vagy közepes jelzés, az átírt mondatok közül 5-ben (korábban 29-ben jelzett csak a főnevesítési jelölt).

## [1.7.1] - 2026-11-25

### Javítva

- Az `atiras` parancs új 4. lépése, az olvasói átolvasás, mondatonként megnézi az átírt szöveget az olvasó helyéből: valódi cselekvő áll-e az alany helyén (K044), azt írja-e le, amit az olvasó lát, kap vagy tesz (K008), az olvasó szavait használja-e a kiadó belső fogalmai helyett (K029), szerepel-e ugyanaz az esemény kétszer (K035), maradt-e hivatali ige (K036), kimondja-e, mi következik az olvasóra (K006, K007), és természetes-e a mondat (K028).
- Új 5. lépés, „Így mondanád el”: a skill a tények leltárából úgy is elmondja a tartalmat, ahogy egy ügyintéző szóban mondaná, a két változatot felolvasva összeveti (K075), és a természetesebbet tartja meg, ha minden tény megvan benne.
- Szócsere: a köznyelvi szóra cserél, ha a különbség az olvasó dolgán nem változtat, és ilyenkor a kiadó ellenőrzését kéri; a szakszó csak akkor marad, ha a különbség az olvasó teendőjét megváltoztatná (például kódnál a „karakter” nem „betű”). Nem jogi, nem kötelező szövegben a jogi hangzású szó is cserélhető.
- Szemléltető példa: a skill írhat példát, ha az a forrás szabályából egyértelműen levezethető, példaként jelölve, kiadói ellenőrzésre.

### Hozzáadva

- Négy új eval kitalált szövegekkel: képes alany és olvasói következmény (16.), az olvasó nézőpontja és szavai (17.), jelszóképzés pontos szócserével (18.), természetes hangzás (19.).

A szabálykatalógus nem változott, a forráskatalógus verziója 1.4.0 marad.

## [1.7.0] - 2026-11-23

### Hozzáadva

- Három új forrás a forráskatalógusban (1.4.0), összesen 136 leltártétellel:
  - Gergely Vera: *Közérthető fogalmazás* (kozerthetofogalmazas.hu), mind a 25 aloldal, 100 tétel. A tételek meglévő szabályokba olvadnak; új részletek: sorhossz és sorköz (K053), betűméret (K055), táblázatigazítás (K066), folyamatábra (K067), Cloze-teszt és a szöveg teljesítményének mérése (K076).
  - Pátkai Nándor (2017): *A közérthető jogalkotásról – Az általános közigazgatási rendtartás nyelvezete*, 26 tétel. A jogi modul új szakasza (`references/jogi.md#akr`) az Ákr. kodifikációs elveiről; új fogalomütközés: „jogerős” és „végleges”.
  - Gönczi Rita könnyen érthető kommunikációs módszertana (2025), 10 tétel. A KÉK-határ (`references/kek-hatar.md`) kiegészült a nyelven belüli szintekkel és a KÉK mondattani szabályaival (legfeljebb 8 szavas mondat, legfeljebb két tagmondat).
- Két új eltérésbejegyzés: K044 (a cselekvő elhallgatása a felelősség elmosására nem elfogadott kivétel) és K056 (a skill a helyesírási szabályzatot követi, az érthetőségért átfogalmazást javasol, nem szabálytalan írásmódot).

### Változott

- `tests/test_ellenorzes.py`: a forrás nélküli szabály tesztje a K057-et használja, mert a K031-nek már két forrása van.

### Nem került be

- A budapest.hu *Hogyan írjunk közérthetően? Kézikönyv* és a Szakcikk Adatbázis 3501111. dokumentuma (Horváth Péter 2021-es cikke) már szerepelt a katalógusban (`vilagos-beszed-kezikonyv-2025`, `horvath-2021`).

## [1.6.0] - 2026-11-23

### Változott

- Az evalok (`evals.json`, `szovegek/`) kikerültek a skill mappájából a repó gyökerébe, az `evals/` mappába; ide költözött az `eredmenyek/` is (`evals/eredmenyek/`). A telepített skill 72 KB-tal kisebb, és csak a futáshoz szükséges fájlokat tartalmazza.
- A licencszövegek a `LICENSES/` mappába kerültek (`MIT.txt`, `CC-BY-4.0.txt`), a gyökérben csak az áttekintő `LICENSE` maradt. A `SECURITY.md` és a `CODE_OF_CONDUCT.md` a `.github/` mappába, a `ROADMAP.md` a `docs/roadmap.md` helyre költözött.
- A Claude-piactér pluginbejegyzése a `skills/kozerthetoseg-hu/` mappára mutat, így a Claude csak a skillt telepíti, a repó többi részét nem. A `.claude-plugin/plugin.json` törölve, a mezői a piactér bejegyzésébe kerültek.
- README: az előtte–utána példa közvetlenül a bevezető után áll, alatta az összevetés eredménye egy bekezdésben. Új szakasz: öt tipikus hiba és a munkafolyamat leírása. A használatnál három hívási forma szerepel.

### Javítva

- Az `ellenorzes.py` az 1.5.0 óta nem találta a CHANGELOG-ot, mert a skill egy szinttel mélyebbre került. Most a skill mappájától felfelé keresi, az evalokkal együtt. Ha egyik sincs meg (telepített skill), az ellenőrzésük kimarad, és ez nem hiba.

### Hozzáadva

- `AGENTS.md`: útmutató a repón dolgozó kódoló agenteknek.

## [1.5.1] - 2026-11-22

### Hozzáadva

- Claude-piactér: `.claude-plugin/marketplace.json` és `.claude-plugin/plugin.json`. A pluginnak a Claude asztali alkalmazásában, a Coworkben és a claude.ai-on a Customize, Plugins, Add marketplace lépéssel lehet felvenni a piacteret, Claude Code-ban a `/plugin marketplace add` paranccsal. A `claude plugin validate` hiba nélkül fut rá.
- README: telepítés Claude-pluginként, lépésről lépésre.

A skill viselkedése nem változott.

## [1.5.0] - 2026-11-22

### Változott

- A skill a `kozerthetoseg-hu/` mappából a `skills/kozerthetoseg-hu/` mappába költözött, az [Agent Plugins 1.0.0](https://agent-plugins.org/) rögzített helyére. A telepítési parancsok ennek megfelelően változtak (`cp -r kozerthetoseg-hu/skills/kozerthetoseg-hu …`). A Codex-plugin a `./skills/` mappát adja meg.

### Hozzáadva

- `plugin.json` a repó gyökerében, az Agent Plugins 1.0.0 manifestje: `$schema`, név, verzió, leírás, szerző, licenc, kulcsszavak.
- `tests/test_plugin.py`: a manifest a szabvány zárt mezőlistáját és névszabályát követi, a skill a `skills/` alatt van, és a `plugin.json`, a SKILL.md, a Codex-plugin és a CITATION.cff verziója egyezik.

## [1.4.0] - 2026-11-22

### Hozzáadva

- Összehasonlító evalok: 14 eval skill-lel és nélküle, ugyanazzal a modellel, vak bírálóval. A nyers válaszok, az értékelések és az összesítés az `eredmenyek/iteracio-2/` mappában vannak. A `tools/eval_osszesit.py` újraszámolja a közölt számokat, a CI `--ellenoriz` kapcsolóval futtatja.
- Nyomáspróbák (13–15. eval): felére rövidítés kivételekkel, törvényszöveg átírása kérésre, hiányzó határidő beírása.
- Előtte–utána példák: `examples/`, négy szöveg eredetije, átírása és a változtatások listája.
- README: „Mennyit javít?” szakasz az eredményekkel és a korlátaikkal.

A szabálykatalógus nem változott, ezért a forráskatalógus verziója 1.3.0 marad.

## [1.3.0] - 2026-11-20

### Hozzáadva

- Szabályvezérelt mérés: minden szabály `ellenorzes` (gépi, vegyes, ítélet) és `sulyossag` mezőt kapott, a gépileg jelezhetők `[[minta]]` keresőmintát. A `meres.py` minden jelzést szabályazonosítóhoz köt („Szabályonkénti jelzések” táblázat, JSON-ban `jelzesek`).
- Szótár: `assets/adatok/szotar.toml`, 64 körülményes kifejezés egyszerűbb megfelelővel, forrással és „mikor ne cseréld” megjegyzéssel; olvasható változata a generált `references/szotar.md`. A mérés javaslatként jelzi, az `atiras` forrásként használja.
- `meres.py --max-jelzes N --szint …`: 1-es kilépési kód, ha a jelzések száma túllépi a határt (dokumentációs CI-hez).
- Ellenőrzés: a szótár sémája, regexei és hivatkozásai; a minták regexei; minden gépi vagy vegyes szabályhoz tartozik mérés.
- A szabályindex súlyosságot és ellenőrzési módot is mutat.

## [1.2.0] - 2026-11-20

### Hozzáadva

- Tömör szabályindex (`references/szabaly-index.md`, kb. 10 KB) és csoportonkénti részletfájlok (`references/szabalyok-<csoport>.md`). A skill ezeket tölti be a 96 KB-os teljes katalógus helyett.
- Generált ellenőrző lista (`references/ellenorzo-lista.md`): minden szabály új `kerdes` mezőt kapott, egy eldöntendő kérdést. Az `atiras` utolsó lépése ezzel ellenőriz.
- Modalitás a hűségellenőrzésben: az `atiras` leltára a „kell”, „köteles”, „jogosult”, „-hat/-het”, „tilos” és hasonló elemeket is gyűjti. A 2. eval ezt ellenőrzi.
- Fejlesztési terv: ROADMAP.md.

- SECURITY.md és issue-sablon-beállítás (config.yml).
- Külön licencfájl a két licenc teljes szövegével (LICENSE-MIT, LICENSE-CC-BY-4.0); a LICENSE áttekintést ad.
- Jelvények a README elején.

### Javítva

- Az issue-sablonok a repó meglévő címkéit használják.
- README: a skill saját `audit` és `atiras` parancsával átnézve. Új rész arról, mi az a skill és hogyan kezdd; lépésenkénti telepítés; kérdés formájú alcímek; az elsődleges források helyes száma (öt).
- A referenciákban „jogszabály által” helyett „jogszabályban” (K042).
- README: új rész a tudásbázis 17 forrásáról, forrásonként a hivatkozással, a felhasználás céljával, a tételszámmal és az elérhetőséggel. Egy teszt ellenőrzi, hogy minden forrás szerepel benne.
- A NAV két kötetének forrásrekordja megkapta a kiadó nyilvános oldalát.

## [1.1.0] - 2026-11-20

### Hozzáadva

- Új forrás: Világos Beszéd: Hogyan írjunk közérthetően? Kézikönyv (Budapest Főváros Főpolgármesteri Hivatal, 2025), a kisokos bővített változata. 13 fejezet, 125 leltártétel; a tételek meglévő szabályokba olvadtak, új szabály nem kellett.
- Eltérésbejegyzés a K020 (mondathossz) és a K023 (tagmondatok száma) szabályban: a kézikönyv mondathossz-küszöbe szigorúbb, a tagmondatszáma engedékenyebb.

### Javítva

- A forrássablon és a `forras-felvetel` leírása egyértelműen mondja meg, mit kell írni a licencmezőbe, ha a forrás nem nevez meg licencet.

## [1.0.0] - 2026-11-20

### Hozzáadva

- A skill első kiadása hat paranccsal: `audit`, `atiras`, `meres`, `proba`, `forras-felvetel`, `ellenorzes`.
- Szabálykatalógus 83 szabállyal (K001–K083), 11 csoportban, saját példákkal.
- Forráskatalógus 16 forrással és 342 leltártétellel; a négy elsődleges dokumentum (Világos Beszéd kisokos, NAV: Az érthető hivatal 1–2., Európai Bizottság: A pontos fogalmazás művészete) teljes leltára.
- Jogi modul (Jszr., Jat., Air., Ptk. 6:102–6:103., GDPR 12. cikk, WP260, EUB C-26/13).
- Szövegtípus-döntés (Balogh, Bennion, NAV) és KÉK-határ.
- Szkriptek: `meres.py`, `ellenorzes.py`, `generalas.py`, `uj_forras.py`, `uj_szabaly.py`; pytest-tesztek; CI.

[Kiadatlan]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.7.1...HEAD
[1.7.1]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.5.1...v1.6.0
[1.5.1]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/zoltankis-arch/kozerthetoseg-hu/releases/tag/v1.0.0
