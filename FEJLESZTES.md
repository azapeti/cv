# A kétnyelvű önéletrajz szerkesztése és közzététele

A szöveget csak a `cv.hu.md` és a `cv.en.md` fájlban szerkeszd, UTF-8 kódolással. A két változatot külön kell frissíteni. Az első `#` címsor a név, a további `#` címsorok a fő szakaszok, a `##` címsorok az alcímek. Új félkövér címke például: `**Nyelvek:** magyar, angol`.

## Helyi előnézet

A projekt gyökerében, telepített [uv](https://docs.astral.sh/uv/getting-started/installation/) mellett:

```sh
uv sync --locked
uv run --locked playwright install --only-shell chromium
uv run --locked python build.py
uv run --locked python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

A Playwright böngészőjét csak az első build előtt és Playwright-frissítéskor kell telepíteni. Ha Linuxon hiányoznak a rendszerkönyvtárak, a telepítőnek add meg a `--with-deps` kapcsolót is.

Nyisd meg a [magyar](http://127.0.0.1:8765/?lang=hu) vagy az [angol](http://127.0.0.1:8765/?lang=en) nézetet. Szerkesztés után másik terminálban futtasd újra az `uv run --locked python build.py` parancsot, majd frissítsd az oldalt. Leállítás: `Ctrl+C`. A `docs/` generált kimenet. Ne szerkeszd kézzel, de commitold a forrásokkal együtt.

## Önéletrajz a GitHub README-ben

A `build.py` a `README.md` (HU) és `README.en.md` (EN) fájlt is újragenerálja. A GitHub nem futtat JavaScriptet a README-ben, ezért a nyelvváltó a két fájl között navigál. Ezeket ne szerkeszd kézzel. A források módosítása után helyben futtasd a buildet, majd a frissített README-ket is commitold a forrásokkal együtt:

```sh
uv run --locked python build.py
git add cv.hu.md cv.en.md README.md README.en.md docs/
```

A GitHub webes szerkesztőjében végzett közvetlen forrásmódosítás önmagában nem frissíti a README-ket.

## Webes megjelenés és nyomtatás

A felső sáv görgetéskor is elérhető. Az **Aa** gomb nyitja a betűméret és a betűtípus beállításait. A hold és a nap gombjával válthatsz sötét és világos mód között. JavaScript nélkül a magyar CV látható. A kiválasztott nyelv a címsorban lévő URL-lel megosztható. A betűméretet, a betűtípust (Serif / Sans) és a témát (Világos / Sötét) a böngésző helyben megjegyzi, ha engedélyezett a helyi tárolás.

A build mindkét nyelvhez CMU Serif és CMU Sans Serif betűtípussal is készít szöveges A4-es PDF-et. A weboldal PDF-linkje a kiválasztott nyelvet és betűtípust követi. A képernyőn beállított betűméret és téma nem módosítja a PDF-et. A README-k és az alábbi címek a Serif változatra mutatnak; a Sans változathoz a `.pdf` elé illeszd be a `_Sans` utótagot:

- HU: https://azapeti.github.io/cv/Rikk_Peter_CV_HU.pdf
- EN: https://azapeti.github.io/cv/Peter_Rikk_CV_EN.pdf

A böngésző saját nyomtatási parancsa a kiválasztott betűtípust használja. Válaszd az A4-es lapméretet, 100%-os méretarányt, és kapcsold ki a böngésző fejlécét és láblécét.

## GitHub Pages

**A telefonszám, az e-mail-cím és a kivágott portré nyilvános.** A weboldal, a PDF-ek és a README-k az `assets/portrait.jpg` fájlt használják. A teljes `kep.jpg` csoportkép a projekt gyökerében maradjon, ne az `assets/` mappában. Nyilvános tárolóban már a forrás feltöltésével is olvashatóvá válnak.

Egyszeri beállítás: [Settings → Pages](https://github.com/azapeti/cv/settings/pages) → **Deploy from a branch** → **main** → **/docs** → **Save**.

A GitHub Pages a `main` ág `docs/` mappáját teszi közzé, a `build.py` fájlt nem futtatja. Minden módosítás után futtasd helyben az `uv run --locked python build.py` parancsot, majd commitold a forrásokkal együtt a `docs/` mappát és a két README-t. A `git push origin main` után a közzététel automatikus.

## Betűtípus

A Computer Modern Unicode **CMU Serif** és **CMU Sans Serif** négy-négy metszete (normál, félkövér, dőlt, félkövér dőlt) helyben található. A [forrás WOFF-fájljait](https://github.com/aaaakshat/cm-web-fonts/tree/333f55ec19733c28cdc43567ecf72eafd6b0af61/font) a fontTools tömörítette WOFF2 formátumba, karakterkészlet-szűkítés nélkül. Mind a nyolc tartalmazza a magyar ékezetes betűket, köztük az Ő, ő, Ű és ű karaktereket. [SIL Open Font License 1.1](assets/fonts/LICENSE).
