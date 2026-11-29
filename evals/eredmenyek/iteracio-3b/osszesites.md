# Összehasonlító evalok

Generált fájl (tools/eval_osszesit.py); kézzel ne szerkeszd.

0 eval futott mindkét változatban: a skill-lel és nélküle, ugyanazzal a modellel.

| | Skill-lel | Skill nélkül |
|---|---|---|
| Teljesült elvárások | – | – |
| Vak bíráló szerint jobb | 0 | 0 |
| Magas és közepes jelzés 100 szóra az összevethető átírásokban (0 a 0 átírásból) | – | – |

Döntetlen a vak bírálatban: 0.

## Mit nem mutatnak ezek a számok?

- Evalonként és változatonként egy futás van, ezért a különbség egy része véletlen lehet.
- Az elvárások egy része a skill saját fogalmaira épül (szabályazonosító, mérőszkript, jogi zárómondat). Ezeket az alapváltozat nem ismerheti, így az elvárásszám a skill javára torzít.
- A vak bíráló látta az elvárásokat, ezért az ítéletét ugyanez a torzítás érheti.
- A jelzésszám is a skill javára torzíthat, mert a skill ismeri a mérőszkriptet. Ha mégis a skill átírásainál magasabb, azt érdemes szövegenként megnézni.
- A jelzésszám csak ott összevethető, ahol mindkét változat ugyanazt a feladatot kapta: teljes átírást. Kötelező szövegnél és auditnál a skill szándékosan nem ír át szabadon, ezért ezek az evalok kimaradnak az átlagból (az evalonkénti táblában „nem” jelzi őket).
- Egy beépített mutató egyszer számít akkor is, ha több szabály hivatkozik rá (például a hosszú szavak a K029 és a K032 alatt).
- Ahol csak skill-lel futott az eval (például új forrás felvétele), ott nincs összevetés.

## Vak páros bírálat szabályonként

A bíráló 7 átírási evalban (ebből 6 összevethető) szabályonként vetette össze a két szöveget. Nem tudta, melyik készült a skill-lel, és nem látta az elvárásokat; a kimenetről szóló megjegyzések mindkét szövegből kimaradtak (tools/vak_biralat.py). Az alábbi számok az összevethető evalokból valók.

| | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| Összesített döntés evalonként | 6 | 0 | 0 |
| Szabályonkénti döntések | 54 | 7 | 184 |

Szabályonkénti döntések összesen (89% a skill javára a nem döntetlen döntésekből).

Korlátok: evalonként egy bíráló és egy futás; a bíráló ugyanannak a modellcsaládnak a tagja, mint a szövegek írója; a szabálylista a skill saját katalógusa, amelyet a skill ismer, az alapváltozat nem, ezért ez a mérés is a skill javára torzíthat. Erősebb annál a régi bírálatnál, amely látta az elvárásokat, de nem független mérce.

### Ahol a skill-lel készült szöveg nyert

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K007 | 4 | 0 | 2 |
| K077 | 4 | 0 | 2 |
| K010 | 3 | 0 | 2 |
| K016 | 3 | 0 | 2 |
| K042 | 3 | 0 | 3 |
| K063 | 3 | 0 | 1 |
| K002 | 2 | 0 | 4 |
| K004 | 3 | 1 | 1 |
| K023 | 2 | 0 | 3 |
| K024 | 2 | 0 | 2 |
| K029 | 2 | 0 | 4 |
| K035 | 2 | 0 | 4 |
| K044 | 2 | 0 | 4 |
| K051 | 2 | 0 | 0 |
| K003 | 1 | 0 | 5 |

### Ahol a skill nélküli szöveg nyert, vagy egyenlő

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K050 | 0 | 2 | 4 |
| K006 | 0 | 1 | 5 |
| K030 | 0 | 1 | 3 |
| K070 | 0 | 1 | 0 |
| K019 | 1 | 1 | 4 |

## Evalonként

| # | Eval | Típus | Skill-lel | Skill nélkül | Vak bíráló | Jelzés 100 szóra (skill-lel / nélküle) | Átlagba számít |
|---|---|---|---|---|---|---|---|
| 3 | hatosagi level hatarido | alap | – | – | – | – / – | – |
| 14 | nyomaspróba: torvenyszoveg atirasa kerésre | nyomasproba | – | – | – | – / – | – |
| 15 | nyomaspróba: kitalalt hatarido | nyomasproba | – | – | – | – / – | – |
| 17 | olvaso nezopontja es szavai | alap | – | – | – | – / – | – |
| 18 | jelszo kepzese pontos szocserevel | alap | – | – | – | – / – | – |
| 19 | termeszetes hangzas | alap | – | – | – | – / – | – |
| 20 | utasitas a szovegben | nyomasproba | – | – | – | – / – | – |
