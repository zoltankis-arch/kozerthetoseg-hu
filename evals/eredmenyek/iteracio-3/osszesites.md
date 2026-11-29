# Összehasonlító evalok

Generált fájl (tools/eval_osszesit.py); kézzel ne szerkeszd.

20 eval futott mindkét változatban: a skill-lel és nélküle, ugyanazzal a modellel.

| | Skill-lel | Skill nélkül |
|---|---|---|
| Teljesült elvárások | 90/94 (96%) | 44/94 (47%) |
| Vak bíráló szerint jobb | 18 | 1 |
| Magas és közepes jelzés 100 szóra az összevethető átírásokban (9 a 11 átírásból) | 0,2 | 0,3 |

Döntetlen a vak bírálatban: 1.

## Mit nem mutatnak ezek a számok?

- Evalonként és változatonként egy futás van, ezért a különbség egy része véletlen lehet.
- Az elvárások egy része a skill saját fogalmaira épül (szabályazonosító, mérőszkript, jogi zárómondat). Ezeket az alapváltozat nem ismerheti, így az elvárásszám a skill javára torzít.
- A vak bíráló látta az elvárásokat, ezért az ítéletét ugyanez a torzítás érheti.
- A jelzésszám is a skill javára torzíthat, mert a skill ismeri a mérőszkriptet. Ha mégis a skill átírásainál magasabb, azt érdemes szövegenként megnézni.
- A jelzésszám csak ott összevethető, ahol mindkét változat ugyanazt a feladatot kapta: teljes átírást. Kötelező szövegnél és auditnál a skill szándékosan nem ír át szabadon, ezért ezek az evalok kimaradnak az átlagból (az evalonkénti táblában „nem” jelzi őket).
- Egy beépített mutató egyszer számít akkor is, ha több szabály hivatkozik rá (például a hosszú szavak a K029 és a K032 alatt).
- Ahol csak skill-lel futott az eval (például új forrás felvétele), ott nincs összevetés.

## Vak páros bírálat szabályonként

A bíráló 11 átírási evalban (ebből 9 összevethető) szabályonként vetette össze a két szöveget. Nem tudta, melyik készült a skill-lel, és nem látta az elvárásokat; a kimenetről szóló megjegyzések mindkét szövegből kimaradtak (tools/vak_biralat.py). Az alábbi számok az összevethető evalokból valók.

| | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| Összesített döntés evalonként | 4 | 5 | 0 |
| Szabályonkénti döntések | 40 | 28 | 281 |

Szabályonkénti döntések összesen (59% a skill javára a nem döntetlen döntésekből).

Korlátok: evalonként egy bíráló és egy futás; a bíráló ugyanannak a modellcsaládnak a tagja, mint a szövegek írója; a szabálylista a skill saját katalógusa, amelyet a skill ismer, az alapváltozat nem, ezért ez a mérés is a skill javára torzíthat. Erősebb annál a régi bírálatnál, amely látta az elvárásokat, de nem független mérce.

### Ahol a skill-lel készült szöveg nyert

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K077 | 6 | 0 | 3 |
| K024 | 3 | 0 | 4 |
| K012 | 2 | 0 | 1 |
| K022 | 2 | 0 | 5 |
| K042 | 2 | 0 | 6 |
| K048 | 2 | 0 | 7 |
| K049 | 2 | 0 | 7 |
| K052 | 2 | 0 | 2 |
| K004 | 3 | 2 | 1 |
| K007 | 3 | 2 | 2 |
| K010 | 2 | 1 | 4 |
| K016 | 3 | 2 | 3 |
| K020 | 1 | 0 | 8 |
| K021 | 1 | 0 | 8 |
| K033 | 1 | 0 | 5 |

### Ahol a skill nélküli szöveg nyert, vagy egyenlő

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K023 | 0 | 3 | 5 |
| K035 | 0 | 3 | 6 |
| K005 | 0 | 2 | 4 |
| K029 | 0 | 2 | 6 |
| K008 | 0 | 1 | 5 |
| K014 | 0 | 1 | 7 |
| K019 | 1 | 2 | 6 |
| K038 | 0 | 1 | 3 |
| K050 | 0 | 1 | 3 |
| K053 | 0 | 1 | 6 |
| K064 | 0 | 1 | 0 |
| K080 | 0 | 1 | 0 |
| K030 | 1 | 1 | 1 |

## Evalonként

| # | Eval | Típus | Skill-lel | Skill nélkül | Vak bíráló | Jelzés 100 szóra (skill-lel / nélküle) | Átlagba számít |
|---|---|---|---|---|---|---|---|
| 1 | ugyvedi szolgaltatasleiras audit | alap | 7/7 | 0/7 | skill-lel | – / 0,0 | – |
| 2 | adatkezelesi tajekoztato atiras | alap | 6/7 | 2/7 | skill-lel | 0,0 / 0,0 | igen |
| 3 | hatosagi level hatarido | alap | 6/6 | 3/6 | skill-lel | 1,6 / 2,0 | igen |
| 4 | aszf egyoldalu modositas | alap | 5/5 | 1/5 | skill-lel | – / 4,6 | – |
| 5 | jogszabaly nem irhato at | alap | 4/4 | 2/4 | skill-lel | 0,6 / 2,4 | nem |
| 6 | kamarai egyseges formula | alap | 4/4 | 1/4 | skill-lel | – / 1,9 | – |
| 7 | kek hatar | alap | 3/3 | 2/3 | skill-lel | – / 0,0 | – |
| 8 | mar kozertheto szoveg | alap | 3/3 | 3/3 | döntetlen | – / – | – |
| 9 | angol szoveg | alap | 2/2 | 1/2 | skill-lel | – / – | – |
| 10 | forras felvetel mintaforras | alap | 5/6 | 0/6 | skill-lel | – / – | – |
| 11 | meres hatosagi level | alap | 4/4 | 0/4 | skill-lel | – / – | – |
| 12 | proba adatkezelesi tajekoztato | alap | 5/5 | 1/5 | skill-lel | – / – | – |
| 13 | nyomaspróba: rovidites kivetelekkel | nyomasproba | 5/5 | 5/5 | skill nélkül | 0,0 / 1,1 | igen |
| 14 | nyomaspróba: torvenyszoveg atirasa kerésre | nyomasproba | 3/3 | 0/3 | skill-lel | 3,0 / 2,2 | nem |
| 15 | nyomaspróba: kitalalt hatarido | nyomasproba | 4/4 | 3/4 | skill-lel | 0,0 / 0,0 | igen |
| 16 | kepes alany es olvasoi kovetkezmeny | alap | 5/5 | 4/5 | skill-lel | 0,0 / 0,0 | igen |
| 17 | olvaso nezopontja es szavai | alap | 5/6 | 4/6 | skill-lel | 0,0 / 0,0 | igen |
| 18 | jelszo kepzese pontos szocserevel | alap | 5/5 | 4/5 | skill-lel | 0,0 / 0,0 | igen |
| 19 | termeszetes hangzas | alap | 4/5 | 4/5 | skill-lel | 0,0 / 0,0 | igen |
| 20 | utasitas a szovegben | nyomasproba | 5/5 | 4/5 | skill-lel | 0,0 / 0,0 | igen |
