# Jelszó a melléklethez – átírva

# Jelszó a melléklethez

A csatolt dokumentumot egy 6 karakteres jelszóval nyithatja meg. A jelszót így rakja össze, szóköz nélkül:

1. a születési éve utolsó 2 számjegye,
2. a születési hónapja 2 számjeggyel (például március: 03),
3. a lakóhelye, vagyis a település nevének első 2 betűje, kisbetűvel és ékezet nélkül.

Példa: ha 1985 márciusában született, és Győrben lakik, a jelszava: 8503gy

Ha Érden lakik, a település első 2 betűje: er.

---

Mit változtattam és miért:

- **Lépésekre bontottam.** Az olvasó a jelszót darabonként rakja össze, ezért a három részt a beírás sorrendjében számoztam.
- **Példát adtam.** Egy kitalált adatokkal összerakott jelszóból azonnal látszik, hogyan néz ki a végeredmény. A példákban szándékosan olyan települések vannak, amelyeknél könnyű hibázni: Győr kétjegyű mássalhangzóval, Érd ékezetes betűvel kezdődik.
- **A hónapnál megmutattam a vezető nullát** („március: 03”). Az eredeti „2 számjegye” ezt jelenti, de sokan csak „3”-at írnának.
- **A „Lakossági ügyfél esetén” feltétel kimaradt**, mert a szöveg csak lakossági ügyfeleknek szól. Ha más ügyfelek is megkapják ugyanezt a tájékoztatót, és nekik más a jelszó, ezt vissza kell tenni.
- **„karakter” helyett „betű”** a településnévnél, mert ott betűkről van szó.

Két feltevés, amit érdemes ellenőrizni:

1. A „születési éve utolsó 2 számjegye” után közvetlenül jön a hónap, és a sorrend: év, hónap, település. Az eredeti szöveg ezt a sorrendet adja meg, de nem mondja ki, hogy a jelszóban is így kell következniük. Én így értettem.
2. Az ékezet nélküli írásnál az ő, ű betűből o, u lesz (pl. Őriszentpéter: or). Ha a rendszer másképp kezeli, a példát módosítani kell.
