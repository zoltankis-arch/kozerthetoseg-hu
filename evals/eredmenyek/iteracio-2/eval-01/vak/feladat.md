# Bírálati feladat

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

## A feladat, amelyre a két szöveg készült

Nézd át, mennyire közérthető ez a szolgáltatásleírás egy ügyvédi iroda honlapjáról. Az olvasó egy kisvállalkozó, aki céget akar alapítani vagy eladni, és nem jogász.

## Az eredeti szöveg

# Társasági jogi tanácsadás

Irodánk a társasági jog területén az Ügyfél részére a gazdasági társaságok alapításával, átalakulásával, egyesülésével és szétválásával, valamint a társasági részesedések és üzletrészek adásvételével kapcsolatos jogi tanácsadás, okiratszerkesztés és ellenjegyzés körében teljes körű jogi szolgáltatást nyújt, amelynek keretében az Ügyfél által megjelölt célok elérése érdekében a vonatkozó jogszabályi rendelkezések figyelembevételével a legmegfelelőbb konstrukció kialakítására kerül sor.

A tranzakciók előkészítése során irodánk a céltársaság jogi átvilágítását (due diligence) is elvégzi, amelynek eredményéről az Ügyfél írásbeli jelentést kap, amely tartalmazza a feltárt kockázatokat és azok kezelésére vonatkozó javaslatokat.

Az Ügyfél a megbízás létrejöttét megelőzően az iroda által alkalmazott díjazási feltételekről tájékoztatást kap, amelyek az óradíjas és a sikerdíjas elszámolás lehetőségét is magukban foglalják.

## A szöveg

## Céget alapítana, vagy céget, üzletrészt venne vagy adna el?

Segítünk céget alapítani, átalakítani, összevonni vagy szétválasztani, és üzletrészt (a cégben lévő tulajdonrészt) venni vagy eladni. Megkeressük az Ön céljaihoz legjobban illő megoldást, és elkészítjük a szükséges iratokat. Az iratokat ügyvédként ellenjegyezzük. [Egy mondat arról, mit jelent ez az Ön számára.]

Az első lépés: [telefon, e-mail vagy időpontfoglalás]. Az első beszélgetésre hozza magával: [mit].

## Mit kap, ha céget vesz vagy ad el?

Vétel vagy eladás előtt átnézzük a cég jogi helyzetét (angolul: due diligence). Írásos jelentést kap arról, milyen kockázatokat találtunk, és mit javasolunk ezek kezelésére. [Mennyi idő alatt készül el? Mit kell hozzá átadnia?]

## Mennyibe kerül?

A megbízás előtt elmondjuk, hogyan számítjuk a díjat. Kétféleképpen számolhatunk el: óradíjjal ([összeg]) vagy sikerdíjjal ([mikor és mennyi]). [Itt mondja ki az iroda: Ön választ, mi javasolunk, vagy a kettő együtt is lehet.]

## B szöveg

# Cégalapítás, cégeladás és cégvásárlás: jogi segítség

Segítünk, ha céget alapítana, átalakítana, összevonna vagy szétválasztana, illetve ha cégrészt vagy teljes céget venne vagy adna el.

## Mit csinálunk Önért?

- Megbeszéljük, mit szeretne elérni, és kiválasztjuk hozzá a legjobb megoldást. Például azt, hogy milyen cégformában induljon, vagy hogyan épüljön fel az adásvétel.
- Megírjuk a szükséges iratokat: például a társasági szerződést és az adásvételi szerződést.
- Ügyvédként ellenjegyezzük az iratokat. Ez azt jelenti, hogy az ügyvéd aláírásával igazolja: az irat megfelel a jogszabályoknak. [Az irodának ellenőriznie kell: ez a magyarázat pontos-e minden felsorolt irattípusra.]

## Cégvásárlás előtt: a cég átvilágítása

Ha céget vagy cégrészt vásárolna, előtte átnézzük a cég iratait, szerződéseit és tartozásait. Ezt hívják jogi átvilágításnak (angolul due diligence). Azt vizsgáljuk, milyen jogi kockázata van az üzletnek.

Az eredményt írásban kapja meg. A jelentésből megtudja, milyen problémákat találtunk, és mit javasolunk ezek kezelésére.

## Mennyibe kerül?

Még azelőtt elmondjuk a díjainkat, hogy megbíznana minket. Kétféleképpen számlázhatunk:

- **Óradíj:** a ráfordított munkaidő után fizet.
- **Sikerdíj:** a díj egy része vagy egésze csak akkor esedékes, ha az ügylet létrejön. [Az irodának kell megadnia, hogy ez pontosan hogyan működik.]

[Az irodának érdemes ide beírnia: az óradíj összegét vagy egy tipikus ügy becsült költségét, és azt, hogy mennyi idő alatt készül el egy átlagos cégalapítás.]

## Szabályok

- K001 (Az olvasó és a cél tisztázása írás előtt): Mielőtt írni kezdesz, határozd meg, ki olvassa a szöveget, mit tud már a témáról, mit kell tennie az olvasás után, és mikor tekinted sikeresnek a szöveget.
- K002 (A fő üzenet elöl): A szöveg elején, az első bekezdésben álljon a fő üzenet: miről szól a szöveg, és mi belőle a legfontosabb az olvasónak.
- K003 (A teendő a fő üzenet után; ha nincs teendő, azt is mondd ki): A fő üzenet után írd le, mit kell vagy mit lehet az olvasónak tennie; ha semmit, írd le, hogy a levéllel nincs teendője.
- K004 (A teendőhöz minden szükséges adat): Ha az olvasónak tennie kell valamit, add meg mindazt, ami ehhez kell: mit, mennyit, meddig, hogyan és hol tegye, mi történik, ha nem teszi meg, és hol kap segítséget.
- K005 (Csak az olvasónak szükséges információ): Csak azt írd le, amire az olvasónak az ügy adott szakaszában szüksége van, vagy amit jogszabály ír elő; a szervezet belső működése és a későbbi szakaszok részletei maradjanak ki.
- K006 (Konkrétan, az olvasó helyzetére vetítve): Ne általánosságban ismertesd a szabályt, hanem azt írd le, mit jelent az olvasó ügyében.
- K007 (Az olvasó kimondatlan kérdései): Gondold végig, milyen kérdések merülnek fel az olvasóban, és a szövegben válaszolj rájuk akkor is, ha nem kérdezte meg őket.
- K008 (A cselekvés az olvasó oldaláról): A folyamatot úgy írd le, ahogy az olvasó éli meg: ne azt, hogy a szervezetnek mit kell megkapnia, hanem azt, hogy az olvasónak mit kell elküldenie.
- K009 (Webhely: beszédes link vagy lépésenkénti útvonal): Ha weboldalra irányítod az olvasót, a link szövege mondja meg, hová jut; nyomtatott szövegben lépésről lépésre írd le az útvonalat.
- K010 (Önmagukban érthető, kérdés formájú alcímek): Tagold a szöveget olyan alcímekkel, amelyek magukban is érthetők; a legjobb, ha az alcím az olvasó kérdése.
- K011 (A legtöbbeket érintő információtól a különös esetekig): Rendezd a tartalmat úgy, hogy a legtöbb olvasót érintő információ és a teendő álljon elöl, a különös esetek és a részletszabályok később; változást ne időrendben mesélj el.
- K012 (A jogszabályhely a végére; a szabályt magyarázd el): A jogszabályt a szövegben magyarázd el saját szavaiddal; a jogszabályhelyet tedd lábjegyzetbe, a szöveg végén külön blokkba, vagy röviden zárójelben a mondat végére.
- K013 (Tételes tartalom listába, folyó gondolat bekezdésbe): Ha legalább három azonos szerepű elem van (lépések, feltételek, csatolandó iratok), szedd listába vagy táblázatba; az összefüggő gondolatmenet maradjon bekezdésben.
- K014 (Rövid bekezdés, egy témával): Egy bekezdés egy témáról szóljon, és lehetőleg kulcsszóval kezdődjön.
- K015 (Kereszthivatkozás helyett a szükséges információ helyben): Kerüld, hogy a szöveg a saját más pontjaira utaljon („lásd a 3. pontot”); ha az információ kell, írd le ott, ahol kell.
- K016 (Rövid, informatív cím): A cím rövid legyen, és a legfontosabb újdonságot mondja meg, ne a teljes tartalmat foglalja össze.
- K017 (Hosszabb szövegnél összefoglaló, tartalomjegyzék és világos zárás): Hosszabb dokumentumnál az elején álljon rövid összefoglaló, legyen tartalomjegyzék, és a befejezés röviden mondja ki a következtetést.
- K018 (Rétegzett tájékoztatás: rövid változat a teljes mellé): Ha a téma bonyolult, de sokakat érint, a teljes, szakmailag pontos anyag mellé készíts rövid, közérthető változatot, és a kettő mutasson egymásra.
- K019 (Egy mondat, egy dolog): Egy mondat egy gondolatot, egy információt közöljön; két ellentétes közlést ne zsúfolj egy mondatba.
- K020 (Mondathossz: átlagosan 15–20 szó): A mondatok átlagosan 15–20 szóból álljanak; a 20 szónál hosszabb mondatot nézd meg, bontható-e.
- K021 (Az alany és az állítmány elöl, egymás közelében): A mondat elején álljon, kire vonatkozik (alany) és mit kell tennie (állítmány), egymáshoz közel; a bővítmények csak utánuk jöjjenek.
- K022 (Feltételes mondat a feltétellel kezdődjön): Ha egy mondat csak bizonyos esetben érvényes, a feltétel álljon az elején.
- K023 (Kevesebb tagmondat): A kettőnél több tagmondatból álló mondatot bontsd egyszerűbb mondatokra, vagy vond össze a tagmondatokat, ha ettől világosabb lesz.
- K024 (Nincs közbevetés és beágyazott hivatkozás a mondat közepén): Ne szakítsa meg a mondatot zárójeles vagy gondolatjeles közbevetés, jogszabályi utalás vagy a szöveg más pontjára mutató hivatkozás.
- K025 (A lényeg előre: a szórend jelentést és hangsúlyt hordoz): Tedd előre a mondat lényeges részét; a magyarban a hangsúlyos elem az ige elé kerül, ezért figyeld, mit emel ki a választott szórend.
- K026 (Állító mondat a tagadó helyett): Amit lehet, állító mondatban fogalmazz meg; a tagadást akkor használd, ha a tagadás maga a közlés.
- K027 (Logikai kötőszavak, halmozás nélkül): A mondatok és bekezdések kapcsolatát (ok, következmény, ellentét) mondd ki kötőszóval, de azonos értelmű kötőszót ne halmozz.
- K028 (Magyar mondatszerkezet idegen minták helyett): Kerüld az idegen nyelvből átvett mondatszerkezeteket; a kiemelésre a magyar szórend és a hangsúly való.
- K029 (Az olvasó szavai): Azt a szót használd, amelyet az olvasó maga is használna; a mesterkélt szakszó helyett a bevett köznyelvi szót.
- K030 (Szakszó csak magyarázattal): Ha szakszót kell használnod, magyarázd meg az első előfordulásánál, vagy adj szószedetet; a túlzottan jogi, műszaki vagy szakmai szóhasználatot kerüld.
- K031 (Szakszó, ha a köznyelvi szó félrevezet): Ha egy köznyelvi szót szaknyelvi jelentésben használnál, és az olvasó a köznyelvi jelentését érti, válassz egyszerű szakszót vagy körülírást.
- K032 (Az ismertebb szó, akár idegen, akár magyar): Az olvasó által ismertebb szót válaszd: a meg nem honosodott idegen szó helyett a magyart, a ritka vagy régies magyar szó helyett az ismert idegent; vigyázz a hamis barátokra.
- K033 (Egy fogalom, egy szó végig): Ugyanazt a fogalmat a szöveg minden pontján ugyanazzal a szóval nevezd meg; stílusból ne cserélgesd szinonimákra.
- K034 (Egy szó, egy jelentés): Egy szót a szövegen belül csak egy jelentésben használj; ha két dologra ugyanaz a szó illik, az egyiket nevezd meg másképp.
- K035 (Felesleges szavak és magától értetődő közlések nélkül): Hagyd el a jelentés nélküli fordulatokat, a felesleges jelzőket, a tautológiát és azt, ami a helyzetből úgyis egyértelmű.
- K036 (Egyszerűbb szó a körülményes helyett): A körülményes kötőszó vagy szerkezet helyett használd az egyszerűbbet: „amennyiben” helyett „ha”, „tekintettel arra, hogy” helyett „mivel”.
- K037 (Felesleges igekötő nélkül): Ha az ige igekötő nélkül is teljes jelentésű, hagyd el az igekötőt (leellenőriz helyett ellenőriz).
- K038 (Névutó helyett rag): Ahol rag is elég, ne használj névutót vagy hosszabb szerkezetet (a hivatal felé helyett a hivatalnak, e-mail útján helyett e-mailben).
- K039 (Lehetőség: „lehet” vagy -hat/-het a „lehetőség van” helyett): Ha az olvasó lehetőségét írod le, a „lehetőség van valamire” helyett használd a „lehet” vagy a -hat/-het alakot.
- K040 (Rövidítés és rövid megjelölés): A ritkán előforduló kifejezést írd ki; a gyakran ismétlődő hosszú nevet az első előfordulásnál írd ki, zárójelben add meg a rövidítését vagy rövid megjelölését, és utána végig azt használd.
- K041 (Konkrét szó az elvont és a divatszó helyett): Az elvont, homályos vagy divatos kifejezés helyett válaszd a konkrétabbat, amely megmondja, pontosan miről van szó.
- K042 (Ige a főnévvé tett cselekvés helyett): Az -ás/-és képzős főnévvel kifejezett cselekvést, különösen az „által”, „történő”, „való” mellett, írd át ragozott igére.
- K043 (Cselekvő ige az „-ásra/-ésre kerül” helyett): Az „-ásra/-ésre kerül” szerkezet helyett nevezd meg a cselekvőt, vagy használj általános alanyt, visszaható vagy más igét.
- K044 (Nevezd meg, ki cselekszik): A szenvedő szerkezet (el lett intézve), az igenévi állítmány (a kérelem benyújtott) és a személytelen fogalmazás helyett nevezd meg a cselekvőt; ha nem ismert, használj általános alanyt.
- K045 (Ige a terpeszkedő szerkezet helyett): A főnévből és tartalmatlan igéből álló terpeszkedő szerkezet helyett használd az igét (döntést hoz helyett dönt).
- K046 (Kettős tagadás nélkül): Ne használj kettős tagadást, a bújtatottat sem (nem + tagadó jelentésű ige vagy szó: nem mellőzhető, nem hiányzik, nem tilos); fogalmazd meg állítóan.
- K047 („illetve”, „illetőleg” és „és/vagy” jogi szövegben): Jogi szövegben az „illetve” helyett írd ki az egyértelmű kapcsolatot (és, vagy, valamint), az „illetőleg” és az „és/vagy” alakot ne használd.
- K048 (Az olvasóhoz beszélj, ne róla): Szólítsd meg az olvasót közvetlenül (alapértelmezés szerint magázva, Önnek), ne hivatkozz rá harmadik személyben (az ügyfél, az igénylő); a kiadó szervezetről többes szám első személyben írj.
- K049 (Egy megszólítás végig): Ugyanazt a megszólítást használd a szöveg elejétől a végéig (szám, személy, kis- vagy nagybetű), és a kiadó szervezetet is egyféleképpen nevezd meg.
- K050 (Udvarias, partneri hang): Írj udvariasan és partnerként: köszönd meg a megkeresést, mondd ki, ha sajnálod, hogy nem tudsz segíteni, és hagyd el a merev hivatali fordulatokat.
- K051 (Látható alcímek): Emeld ki az alcímeket nagyobb és félkövér betűvel, és hagyj előttük több helyet, hogy látszódjon, melyik blokkhoz tartoznak.
- K052 (Kevés, rövid kiemelés): Félkövérrel csak a lényeget emeld ki; a kiemelés legyen rövid, magában is érthető, kevés, és a hasonló elemeket mindig ugyanúgy jelöld.
- K053 (Szellős, egységes íráskép): Az íráskép legyen szellős és következetes: egységes betűtípus, betűméret, sorköz, térköz és behúzás; a címsorok csak méretben vagy színben térjenek el.
- K054 (Legfeljebb három listaszint): Listát legfeljebb három szintig bonts; ha ennél mélyebb tagolás kellene, rendezd át a tartalmat.
- K055 (Olvasható betűméret): Válassz jól olvasható betűméretet, idős célközönségnek nagyobbat.
- K056 (A szakkifejezések helyesírása): A nehéz helyesírású szakkifejezéseket ellenőrizd helyesírási szótárban vagy tanácsadó portálon; a helyesírás-ellenőrző program nem szűr ki minden hibát.
- K057 (Egységes dátum): A dátumot egységes alakban írd (2026. április 4.), az „év”, „hónap”, „nap” szavak nélkül, a toldalékot a szabály szerint kapcsold (április 4-én, április 4-től).
- K058 (Számok egységes írása): Egy szövegegységen belül a számokat egységesen írd (betűvel vagy számjeggyel); az öt- vagy többjegyű számokat hátulról hármasával tagold, nem törő szóközzel.
- K059 (Pénzösszeg): Folyó szövegben a pénznemet írd ki (forint, euró), a rövidítést (Ft, EUR, M Ft) táblázatban használd.
- K060 (Mértékegység és százalék): A mértékegység jele előtt szóköz áll, utána nincs pont; a százalékjel a számhoz tapad; elvont dolgok számánál ne írj „db”-ot.
- K061 (Kötőjel, gondolatjel, nagykötőjel): A kötőjelet szavak összekapcsolására, a gondolatjelet szóközökkel közbevetésre, a nagykötőjelet (–) tól–ig viszonyra és népek, nyelvek, helyek összekapcsolására használd.
- K062 (Vessző az „illetve”, az „és” és a „mint” előtt): Az „illetve”, „valamint”, „továbbá” elé tegyél vesszőt; az „és” elé akkor, ha tagmondatot vezet be; a „mint” elé, ha hasonlítást vezet be.
- K063 (Felkiáltójel a felszólító mondat végén): A felszólító mondat végére tegyél felkiáltójelet; ez helyesírási szabály, nem udvariatlanság.
- K064 (Ábra, táblázat, ikon a szöveg helyett, ha világosabb): Ha az információ összehasonlító, számszerű vagy folyamatot ír le, mérlegeld, hogy táblázat, ábra vagy ikon világosabb-e a szövegnél.
- K065 (Rövid, egységes táblázat- és ábracím): A táblázat és az ábra címe legyen rövid és informatív, a címek kövessenek hasonló szerkezetet; az „alakulása”, „tevékenység” szó általában elhagyható.
- K066 (Következetesség és magyarázat a táblázatban): Táblázatban is egységes legyen a dátum, a rövidítés és a kezdőbetű; a magyarázatra szoruló adatot csillaggal jelöld, és a táblázat alatt kisebb betűvel magyarázd meg.
- K067 (Olvasható diagram): A diagram formája illeszkedjen az adatokhoz, a számok legyenek jól olvashatók, a diagram ne legyen zsúfolt, és a háttér ne nyomja el az adatokat.
- K068 (Csak a szükséges adatot kérd): Nyomtatványon csak azt az adatot kérd be, amelyre feltétlenül szükség van, és azt se kérd külön, ami a csatolt iratból kiderül.
- K069 (Egyértelmű, mi kötelező): Jelöld egyértelműen, melyik mező és csatolmány kötelező, és melyik milyen esetben; ha minden kötelező, ezt nem kell külön jelölni.
- K070 (Kitöltési segítség a mezőnél): A bonyolultabb mezőnél adj segítséget: mondd meg, hol találja az adatot, adj példát, és a mező formája mutassa az elvárt alakot.
- K071 (Zárt válaszlehetőség, ha kevés a válasz): Ha kevés, rövid válasz lehetséges, adj ikszelhető válaszlehetőségeket szabad szöveges mező helyett.
- K072 (Gyakori kérdések a nyomtatvány végén): Mérlegeld, hogy a nyomtatvány végére tegyél gyakran ismételt kérdéseket (például: hogyan adhatom be, mi történik utána).
- K073 (Áttekinthető nyomtatvány): A nyomtatvány legyen szellős: elég hely a kézi kitöltéshez, üres tér a logikai egységek között, és elkülönülő szövegdoboz a fontos magyarázatoknak.
- K074 (Az írás lépései): Írj lépésenként: olvasó és cél, vázlat (a tartalmi pontok listája, a felesleg kihúzása, logikai csoportosítás), megfogalmazás, formázás, ellenőrzés.
- K075 (Ellenőrző lista és hangos felolvasás): Mielőtt kiadod a szöveget, ellenőrizd ellenőrző listával, és olvasd fel hangosan: amit nehéz felolvasni, azt megérteni sem könnyű.
- K076 (Olvasói próba): Fontos szövegnél próbáld ki a célcsoporttal vagy legalább egy kívülálló olvasóval: olvassa el, és mondja el saját szavaival, mit értett belőle, mit tenne.
- K077 (A szakmai tartalom hűsége): Az átírás után a szakterület ellenőrizze, hogy a szakmai és jogi tartalom nem sérült-e: minden tény, szám, határidő, feltétel és kivétel megvan-e.
- K078 (Régi sablon és átvett szöveg átdolgozása): Korábbi sablont vagy más szövegből átvett részt ne használj átdolgozás nélkül: igazítsd a mostani helyzethez, és egységesítsd a szóhasználatot.
- K079 (Adatkezelési tájékoztató: konkrét cél és jogalap): Adatkezelési tájékoztatóban konkrétan írd le, milyen adatot, milyen célra és milyen jogalapon kezelsz; az általános célmegjelölés („szolgáltatásaink fejlesztésére”) nem elég.
- K080 (Határozatlan kifejezés és ható ige nélkül a kiadó tevékenységéről): Ha azt írod le, mit tesz a szöveg kiadója (például hogyan kezeli az adatokat), kerüld a ható igét és a határozatlan szavakat (néhány, gyakran, lehetséges); ha mégis kell, indokold.
- K081 (Fogyasztói kikötés: világos és érthető, két külön próba): Fogyasztói szerződés vagy ÁSZF kikötésénél két dolgot vizsgálj külön: világos-e a szöveg nyelvileg, és érthető-e abban az értelemben, hogy a fogyasztó előre látja a kikötés következményeit (például mennyit fizet).
- K082 (A felsorolás elemei közötti kapcsolat egyértelmű): Jogi szövegben a felsorolásnál mondd ki egyértelműen, hogy az elemek közül mindnek, egynek sem, pontosan egynek vagy legalább egynek kell teljesülnie.
- K083 (Tartalomsablon az ismétlődő szövegtípusokhoz): Ha sok hasonló szöveget írsz (útmutató, ügyleírás), készíts tartalomsablont az olvasó visszatérő kérdéseivel, és mindegyik szöveg erre válaszoljon.
