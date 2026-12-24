# Rikk Péter – kétnyelvű önéletrajz

[Magyar önéletrajz](https://azapeti.github.io/cv/?lang=hu) · [English CV](https://azapeti.github.io/cv/?lang=en)

A szöveget csak a `cv.hu.md` és a `cv.en.md` fájlban szerkeszd, UTF-8 kódolással. A két változatot külön kell frissíteni. Az első `#` címsor a név, a további `#` címsorok a fő szakaszok, a `##` címsorok az alcímek. Új félkövér címke például: `**Nyelvek:** magyar, angol`.

## Helyi előnézet

A projekt gyökerében, telepített [uv](https://docs.astral.sh/uv/getting-started/installation/) mellett:

```sh
uv sync --locked
uv run --locked python build.py
uv run --locked python -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Nyisd meg a [magyar](http://127.0.0.1:8765/?lang=hu) vagy az [angol](http://127.0.0.1:8765/?lang=en) nézetet. Szerkesztés után másik terminálban futtasd újra a második parancsot, majd frissítsd az oldalt. Leállítás: `Ctrl+C`. A `dist/` generált kimenet, nem kell szerkeszteni vagy commitolni.

JavaScript nélkül a magyar CV látható. A kiválasztott nyelv a címsorban lévő URL-lel megosztható. A betűméretet, a betűtípust (Serif / Sans) és a témát (Világos / Sötét) a böngésző helyben megjegyzi, ha engedélyezett a helyi tárolás.

A PDF a kiválasztott nyelvet és betűtípust használja, mindig fehér háttérrel. Nyomtatásnál válaszd az A4-es lapméretet, 100%-os méretarányt, és kapcsold ki a böngésző fejlécét és láblécét.

## GitHub Pages

**Közzététel előtt ellenőrizd a telefonszámot és az e-mail-címet: mindkettő nyilvános lesz.** Nyilvános tárolóban már a forrás feltöltésével is olvashatóvá válnak.

1. A jóváhagyott tárolóban állítsd be a publikálásra szánt ágat alapértelmezettként. A **Settings → Pages → Build and deployment → Source** mezőben válaszd a **GitHub Actions** lehetőséget.
2. A `.github/workflows/pages.yml` az alapértelmezett ágra küldött változásokból újraépíti az oldalt, és csak a `dist/` tartalmát telepíti. Kézi indítás ugyanerről az ágról: **Actions → GitHub Pages → Run workflow**.
3. A sikeres telepítésnél jelzett URL végére írd a `?lang=hu` vagy a `?lang=en` paramétert. Később elég a két Markdown-fájl módosítását commitolni és feltölteni.

[GitHub Pages: egyéni munkafolyamatok](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Betűtípus

A Computer Modern Unicode **CMU Serif** és **CMU Sans Serif** négy-négy metszete (normál, félkövér, dőlt, félkövér dőlt) helyben található. A [forrás WOFF-fájljait](https://github.com/aaaakshat/cm-web-fonts/tree/333f55ec19733c28cdc43567ecf72eafd6b0af61/font) a fontTools tömörítette WOFF2 formátumba, karakterkészlet-szűkítés nélkül. Mind a nyolc tartalmazza a magyar ékezetes betűket, köztük az Ő, ő, Ű és ű karaktereket. [SIL Open Font License 1.1](assets/fonts/LICENSE).
