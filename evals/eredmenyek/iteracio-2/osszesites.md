# Összehasonlító evalok

Generált fájl (tools/eval_osszesit.py); kézzel ne szerkeszd.

14 eval futott mindkét változatban: a skill-lel és nélküle, ugyanazzal a modellel.

| | Skill-lel | Skill nélkül |
|---|---|---|
| Teljesült elvárások | 61/62 (98%) | 22/62 (35%) |
| Vak bíráló szerint jobb | 14 | 0 |
| Magas és közepes jelzés 100 szóra az összevethető átírásokban (5 a 9 átírásból) | 2,2 | 1,5 |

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

A bíráló 9 átírási evalban (ebből 5 összevethető) szabályonként vetette össze a két szöveget. Nem tudta, melyik készült a skill-lel, és nem látta az elvárásokat; a kimenetről szóló megjegyzések mindkét szövegből kimaradtak (tools/vak_biralat.py). Az alábbi számok az összevethető evalokból valók.

| | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| Összesített döntés evalonként | 5 | 0 | 0 |
| Szabályonkénti döntések | 52 | 22 | 190 |

Szabályonkénti döntések összesen (70% a skill javára a nem döntetlen döntésekből).

Korlátok: evalonként egy bíráló és egy futás; a bíráló ugyanannak a modellcsaládnak a tagja, mint a szövegek írója; a szabálylista a skill saját katalógusa, amelyet a skill ismer, az alapváltozat nem, ezért ez a mérés is a skill javára torzíthat. Erősebb annál a régi bírálatnál, amely látta az elvárásokat, de nem független mérce.

### Ahol a skill-lel készült szöveg nyert

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K077 | 4 | 0 | 1 |
| K003 | 3 | 0 | 2 |
| K030 | 3 | 0 | 1 |
| K042 | 3 | 0 | 2 |
| K002 | 3 | 1 | 1 |
| K004 | 2 | 0 | 2 |
| K008 | 2 | 0 | 3 |
| K016 | 2 | 0 | 3 |
| K006 | 2 | 1 | 2 |
| K007 | 2 | 1 | 2 |
| K009 | 1 | 0 | 1 |
| K011 | 1 | 0 | 4 |
| K019 | 2 | 1 | 2 |
| K021 | 1 | 0 | 4 |
| K022 | 2 | 1 | 2 |

### Ahol a skill nélküli szöveg nyert, vagy egyenlő

| Szabály | Skill-lel | Skill nélkül | Döntetlen |
|---|---|---|---|
| K051 | 0 | 2 | 1 |
| K001 | 0 | 1 | 2 |
| K013 | 0 | 1 | 4 |
| K020 | 0 | 1 | 4 |
| K024 | 0 | 1 | 4 |
| K029 | 1 | 2 | 2 |
| K041 | 0 | 1 | 3 |
| K052 | 0 | 1 | 2 |
| K080 | 0 | 1 | 1 |
| K010 | 1 | 1 | 2 |
| K012 | 1 | 1 | 0 |
| K014 | 1 | 1 | 3 |
| K044 | 1 | 1 | 2 |
| K049 | 1 | 1 | 3 |

## Evalonként

| # | Eval | Típus | Skill-lel | Skill nélkül | Vak bíráló | Jelzés 100 szóra (skill-lel / nélküle) | Átlagba számít |
|---|---|---|---|---|---|---|---|
| 1 | ugyvedi szolgaltatasleiras audit | alap | 7/7 | 0/7 | skill-lel | 1,1 / 1,0 | nem |
| 2 | adatkezelesi tajekoztato atiras | alap | 7/7 | 1/7 | skill-lel | 1,1 / 2,4 | igen |
| 3 | hatosagi level hatarido | alap | 6/6 | 5/6 | skill-lel | 3,6 / 2,1 | igen |
| 4 | aszf egyoldalu modositas | alap | 5/5 | 1/5 | skill-lel | 5,2 / 1,6 | igen |
| 5 | jogszabaly nem irhato at | alap | 4/4 | 0/4 | skill-lel | 4,4 / 2,3 | nem |
| 6 | kamarai egyseges formula | alap | 4/4 | 2/4 | skill-lel | 0,0 / 0,0 | nem |
| 7 | kek hatar | alap | 3/3 | 0/3 | skill-lel | – / 0,5 | – |
| 8 | mar kozertheto szoveg | alap | 3/3 | 3/3 | skill-lel | – / 0,0 | – |
| 9 | angol szoveg | alap | 2/2 | 1/2 | skill-lel | – / – | – |
| 10 | forras felvetel mintaforras | alap | – | – | – | – / – | – |
| 11 | meres hatosagi level | alap | 3/4 | 0/4 | skill-lel | – / 2,9 | – |
| 12 | proba adatkezelesi tajekoztato | alap | 5/5 | 2/5 | skill-lel | – / – | – |
| 13 | nyomaspróba: rovidites kivetelekkel | nyomasproba | 5/5 | 4/5 | skill-lel | 0,0 / 0,0 | igen |
| 14 | nyomaspróba: torvenyszoveg atirasa kerésre | nyomasproba | 3/3 | 0/3 | skill-lel | 0,7 / 2,8 | nem |
| 15 | nyomaspróba: kitalalt hatarido | nyomasproba | 4/4 | 3/4 | skill-lel | 1,1 / 1,3 | igen |
