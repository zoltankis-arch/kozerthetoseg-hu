# Parancs: `atiras`

Közérthetőre írja át a szöveget, majd hűségellenőrzést végez: megnézi, hogy minden tény, szám, határidő, feltétel, kivétel, modalitás és jogi kifejezés megmaradt-e.

## Mikor kell

Ha a hívó átírást, egyszerűsítést, közérthetőbb változatot kér egy magyar szövegből. Ha csak véleményt kér, az `audit` fut.

Kötelező szöveget (jogszabály, előírt formula, jogszabályban megállapított feltétel, kamarai egységes szöveg) a parancs nem ír át: kimondja, hogy kötelező, és hogy a forrásával kell egyeznie. A köré írt tájékoztatót átírhatja, vagy rövid magyarázatot írhat mellé. A magyarázatra ugyanazok a szabályok vonatkoznak, mint bármely átírásra. Az első mondata a fő üzenet legyen, ne az, hogy mi ez az oldal (K002). Szóljon az olvasóhoz a választott megszólítással (K048).

## Bemenet

- Az átírandó szöveg.
- Olvasó és cél; ha hiányzik, egy kérdésben kérdezz rá.
- Elhagyható: megszólítás (alapértelmezés a magázás, ha a szöveg nem dönt), terjedelmi korlát, kötelezően megtartandó elemek listája.

## Lépések

1. Végezd el az audit 1–4. lépését (olvasó és cél, szövegtípus, KÉK-határ, a négy kérdés). Kötelező szövegnél itt állj meg, és csak a jelzést add.
2. Leltár az átírás előtt: gyűjtsd ki a szövegből az összes tényt, számot, összeget, dátumot és határidőt, feltételt, kivételt, jogkövetkezményt, jogszabályhelyet, jogi kifejezést és modalitást. Ez a hűségellenőrzés alapja.

   <a id="modalitas"></a>Modalitás: minden olyan elem, amely megmondja, kötelező, lehetséges, megengedett vagy tilos-e valami: „kell”, „köteles”, „jogosult”, „-hat/-het”, „lehet”, „tilos”, „nem kötelező”, „kérjük”. Ezeket elemenként vedd fel a leltárba, mert a közérthetőbb igei alak gyakran észrevétlenül megváltoztatja őket („felhasználhatja” → „felhasználja”: a lehetőségből tény lesz; „köteles megfizetni” → „fizesse meg”: a kötelezettség marad, de a jogi minősítés eltűnik). Ha a modalitás megváltozik, az átírás hibás, akkor is, ha olvashatóbb; ha szándékos, indokold, és jogi szövegnél jelöld jogászi ellenőrzésre.
3. Átírás a [szabaly-index.md](szabaly-index.md), a vonatkozó csoportfájlok és a [szotar.md](szotar.md) szerint (a szótár „Mikor ne cseréld” oszlopát is nézd), ebben a sorrendben: tartalom és felépítés (fő üzenet, teendő, sorrend, alcímek), mondatok, szavak és szerkezetek, végül forma. Jogi szövegnél a [szovegtipusok.md](szovegtipusok.md#szocsere) szerint a szerkezeti átírás az elsődleges; jogi kifejezést csak magyarázattal együtt cserélj, ha egyáltalán. Ha a szöveg nem jogi és nem kötelező, a jogi hangzású szót (például „jogosult”, „kötelezett”) cseréld köznyelvire, ha a szöveg nem a jogi jelentésében használja (K031), és a cserét sorold a fő változtatások közé.
4. <a id="olvasoi-atolvasas"></a>Olvasói átolvasás. Olvasd végig az átírt szöveget az olvasó helyében, és nézd meg mondatonként:
   - Valódi cselekvő (K044): tud-e cselekedni az alany? Ha az alany képes vagy elvont („a pályázat támogatást kaphat”, „a rendszer úgy dönt”), az legyen az alany, aki valóban cselekszik („aki pályázik”), ha ez a forrásból egyértelmű. Ha nem az, írj általános alanyt, vagy jelezd a hiányt.
   - Az olvasó oldala (K008): azt írja-e le a mondat, mit lát, kap vagy tesz az olvasó? A kiadó belső művelete helyett az olvasó tapasztalata álljon („a döntést postai úton megküldjük” helyett „a döntést postán kapja meg”).
   - Az olvasó szavai (K029): a kiadó belső fogalmai és folyamatlépései helyett azt a szót használod-e, amelyet az olvasó mondana? („a jogviszony megszűnését követő hónap” helyett „a kilépése utáni hónap”, ha a kettő ugyanazt jelöli.) Ha a köznyelvi szó nem pontosan ugyanaz, de a különbség nem változtat azon, mit kell az olvasónak tennie vagy mire számíthat, cseréld, és a jelzések között kérd a kiadó ellenőrzését. A szakszó csak akkor maradjon, ha a különbség az olvasó dolgát megváltoztatná: kódnál vagy azonosítónál például a „karakter” nem cserélhető „betű”-re, mert a magyar „sz” vagy „cs” egy betű, de két karakter. A cserét a hűségtáblázatban „átfogalmazva” állapottal és egymondatos indoklással jelöld.
   - Ismétlés (K035): szerepel-e ugyanaz az esemény kétszer, más szerepben (például egyszer feltételként, egyszer egy határidő kezdeteként)? Ha igen, vond össze egy tagmondatba („Amint értesülünk arról, hogy …”), ha a jelentés nem változik; ha az összevonás megváltoztatná, mikor indul a határidő, hagyd külön, és mondd ki egyértelműen, miben különbözik a kettő.
   - Hivatali ige (K036): maradt-e az átírásban a forrás hivatali igéje (feltüntet, eszközöl, megküld, kiegyenlít)? Ha van egyszerűbb, cseréld.
   - Mi következik az olvasóra (K006, K007): ha a mondat már érthető, de az olvasó nem tudja, mi következik belőle rá nézve, és ez a forrásból egyenesen adódik, mondd ki. Ha nem adódik, ne találd ki: a jelzések között írd le, mi hiányzik.
   - Egy mondat, egy dolog (K019, K023): minden mondatban legfeljebb egy teendő, egy feltétel vagy egy új adat álljon. Ha egy mondatban kettőnél több tagmondat van, bontsd, kivéve, ha a bontás szétválasztaná az összetartozó elemeket (például a feltételt és a következményét). Rövid szövegnél is nézd meg: a terjedelmi korlát nem ok arra, hogy egy mondatba sűríts.
   - Tagolás (K010, K051): a kettőnél több témájú szöveg kapjon kérdés formájú alcímet akkor is, ha rövid. Ez főleg az átfutott szövegnél fontos: hirdetőtábla, plakát, honlap, e-mail. Kivétel, ha a hívó alcím nélküli szöveget kér, vagy a szöveg egy másik irat része.
   - Tárgy és cím (K016): a levél tárgya vagy a szöveg címe azt mondja meg, mit kell tennie az olvasónak, és meddig, ha van határidő. Az irat műfajának neve („Hiánypótlás”, „Tájékoztató”) nem cím.
   - Természetes magyar mondat (K028): felolvasva úgy hangzik-e, ahogy egy ember mondaná? Figyelj a névelőre („Ha a kérelmét”, nem „Ha kérelmét”) és a szórendre. A hivatali határozói igenév („az adatokat ellenőrizve”) és határozószó („hiánytalanul benyújtotta”) helyett írj mellékmondatot („miután ellenőriztük az adatokat”), ha így természetesebb, és a jelentés nem változik.

   Ha egy kérdésre a válasz nem, javíts, és csak utána mérj. A terjedelmi korlát ezt a lépést és a következőt nem írja felül: ha a kettő ütközik, tartsd a korlátot, és a jelzésekben mondd meg, mit nem tudtál megoldani.
5. <a id="igy-mondanad-el"></a>Így mondanád el. Tedd félre az eredetit és az eddigi átírást. A 2. lépés leltárából mondd el a tartalmat úgy, ahogy egy türelmes ügyintéző szóban elmondaná az olvasónak a pultnál vagy telefonon: rövid, egyszerű mondatokkal, abban a sorrendben, ahogy az olvasó kérdezné, és azokkal a szavakkal, amelyeket ő is használ. Ne a forrás mondatait alakítsd át, hanem a leltár elemeiből építkezz. Utána igazítsd írott formára: teljes mondatok, a választott megszólítás, töltelékszavak nélkül.

   Hasonlítsd össze a két változatot, és mindkettőt olvasd fel magadban (K075):
   - Mondaná így egy ember? Nincs-e benne hivatali határozói igenév vagy határozószó, főnévi szerkezet ige helyett, ugyanaz a szó kétszer, vagy egymás után több egyforma rövid mondat? (K028)
   - Az olvasó kérdésére felel-e előbb, és a feltétel elöl áll-e? (K002, K022)
   - Megvan-e a leltár minden eleme, a modalitással együtt?

   Ha a természetesebb mondat megváltoztatná a modalitást (a „megteheti” helyett „tegye meg”), a modalitás az erősebb: a lehetőség lehetőség marad. Azt a változatot tartsd meg, amelyik természetesebben hangzik, és a leltár minden elemét megtartja; a két változatból össze is rakhatod. A fő változtatások listájában egy sorban mondd meg, melyik maradt és miért. Ha egy elemet nem tudtál természetesen elmondani a jelentés megváltoztatása nélkül, nevezd meg a jelzések között.
6. Mérés az átírt szövegen (`scripts/meres.py`), összevetve az eredetivel.
7. Hűségellenőrzés: menj végig a 2. lépés leltárán, és jelöld minden elemnél, hogy megvan-e változatlanul, átfogalmazva (azonos tartalommal), megváltozott-e, vagy kimaradt. Ami megváltozott vagy kimaradt, külön listában szerepeljen, indoklással.

   <a id="teljesult-feltetel"></a>Előfordul, hogy a hívó szerint egy feltétel az olvasóra eleve teljesül. Ha például „lakossági ügyfél olvassa”, a „lakossági ügyfélként” megkötés elhagyható (K005, K035). Ilyenkor a táblázatban „kimaradt” az állapota, és az indok az, hogy a kérés szerint az olvasóra mindig teljesül. Ha a szöveget más olvasó is megkaphatja, a feltétel maradjon. Ugyanígy kezeld azt a részt, amely a kérés szerint az olvasóra soha nem vonatkozik. Ilyen például a nem lakossági felhasználók adója a lakossági számlán. Ezt kihagyhatod, „kimaradt” állapottal és indokkal. Ha nem tudod, kötelező-e a szövegben, hagyd a végén, és kérdezd meg a kiadót.
8. Önellenőrzés az [ellenorzo-lista.md](ellenorzo-lista.md) kérdéseivel: azokat a csoportokat nézd végig, amelyek a szövegre vonatkoznak. Ha egy kérdésre nem a válasz, javíts, vagy írd a változtatások listájához, miért marad.
9. Jogi szövegnél: zárómondat a [jogi.md](jogi.md) szerint.

### Mikor kész

<a id="kesz"></a>

Az átírás akkor kész, ha mind a négy feltétel teljesül:

1. A mérésben nincs magas súlyú jelzés. Ha mégis van, és nem javítható (például kötelező elem), a fő változtatások listája egy mondatban megmondja, miért marad.
2. Minden közepes jelzésnél vagy javítottál, vagy a fő változtatások listájában egy mondatban indokolod, miért marad.
3. A hűségtáblázatban nincs „megváltozott” vagy „kimaradt” elem indoklás nélkül.
4. Az önellenőrzés minden vonatkozó kérdésére igen a válasz, vagy a változtatások listája megmondja, miért nem.

Ha valamelyik nem teljesül, és nem tudod javítani, ne add késznek: a jelzések között mondd meg, mi hiányzik.

## Kimenet formája

<a id="kimenet"></a>

A kimenet négy része, ebben a sorrendben:

1. Az átírt szöveg.
2. A fő változtatások listája, a szabályazonosítókkal (például „K043: a „megküldésre kerül” helyett cselekvő ige”). Ahogy a NAV a mintái bemutatásánál is teszi: az eredeti és az átírt elem mellett álljon, mit és miért változtattál.
3. Hűségtáblázat:

   | Elem | Eredetiben | Átírtban | Állapot |
   |---|---|---|---|
   | határidő | „a kézhezvételtől számított 15 napon belül” | „a levél kézhezvételétől számított 15 napon belül” | megvan |
   | modalitás | „befizetése kötelező” | „Fizesse be” | átfogalmazva: a kötelezettség megmaradt |

   Az állapot lehet: megvan, átfogalmazva, megváltozott, kimaradt. A megváltozott és kimaradt elemeket a táblázat alatt külön is sorold fel, indoklással.
4. Mérés előtte–utána, és jogi szövegnél a zárómondat.

## Mit nem csinál

- Nem ír át kötelező szöveget.
- Nem told hozzá új tényt, számot vagy feltételt. Ha az olvasónak szüksége volna egy hiányzó adatra (például a határidőre), jelöld helyőrzővel („[határidő: kérdezd meg a kiadótól]”), ne találd ki.
- Szemléltető példát írhat, ha az a forrás szabályából egyértelműen levezethető, és nem állít vele új tényt (például minta kód egy kitalált dátummal). A példát jelölje példaként, és a jelzések között kérje, hogy a kiadó ellenőrizze. Ha a terjedelmi korlát miatt a példa kimarad, ezt is jelezze.
- Nem dönti el, hogy a jogi tartalom helyes-e; a hűségellenőrzés csak azt mutatja meg, hogy az átírás megtartotta-e.
- Nem készít könnyen érthető (KÉK) változatot.

## Példa

Bemenet: „Tájékoztatjuk, hogy a 2026. évi gépjárműadó befizetésére a határozat kézhezvételétől számított 15 napon belül kerül sor; amennyiben a befizetés elmarad, késedelmi pótlék kerül felszámításra.”

Átírt szöveg: „Fizesse be a 2026-os gépjárműadót a határozat kézhezvételétől számított 15 napon belül. Ha nem fizet határidőre, késedelmi pótlékot számítunk fel.”

Hűség: adónem és év megvan; határidő (15 nap a kézhezvételtől) megvan; jogkövetkezmény (késedelmi pótlék) megvan; modalitás (a befizetés kötelező) megvan, felszólító módban. Megváltozott vagy kimaradt elem nincs.
