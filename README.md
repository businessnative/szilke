# Szilke Kerámiaműhely – bemutató oldal

**A Szilke Kerámiaműhely kitalált vállalkozás**: az árak, a nyitvatartás és az
elérhetőségek mintaadatok, a fotók mesterséges intelligenciával készült illusztrációk. Nincs benne kitalált vélemény,
ügyfél vagy eredmény. Az oldal `noindex`, a robots.txt minden keresőt kizár.

## Felépítés
- `src/content.py` – a teljes szöveg
- `src/build.py` – statikus generátor (külső függőség nélkül) → `out/szilke/`
- `src/tokens.css`, `src/base.css`, `src/site.css` – dizájnrendszer és mozgás
- `src/site.js` – menü, űrlap-ellenőrzés, GYIK, görgetett jelenet, belépők, mutatókövetés
- `src/fonts/` – Fraunces, Figtree (SIL OFL, a licencek mellettük)
- `src/static/` – fotók, papírszemcse, pettyes agyagtextúra (`speckle*.svg`, `tools/speckle.py` készíti), OG-kép, ikon

## Parancsok
```
python3 src/build.py                 # build
python3 tools/check.py               # H1, alt, linkek, horgonyok, tiltott szavak
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" python3 tools/audit.py "$PWD/out/szilke"
CHROME=... python3 tools/og.py       # OG-kép és touch-ikon újragenerálása (build után)
```

## Megnyitás böngészőben

```bash
python3 -m http.server 4176 -d out/szilke     # http://localhost:4176
```

A böngészős ellenőrző szkriptekhez Playwright kell, `pip install playwright && playwright install chromium`. A build nélküle is fut.

## Építsd meg a sajátodat az AI-modelleddel

Töltsd le vagy klónozd a repót, nyisd meg a mappát az AI-fejlesztőeszközödben, és másold be ezt a kérést.

```text
Olvasd el a README.md és az AGENTS.md fájlt, és indítsd el a projektet.
Ebből szeretnék saját változatot. Előbb kérdezz ki, egyszerre egy kérdéssel.
Ezekre térj ki: a műhely neve, a kurzusok, az árak, az időpontok, a fotók és az elérhetőség.
Utána cseréld le a mintaadatokat az enyémekre, és futtasd le az ellenőrzést.
Ne találj ki ügyfélvéleményt, eredményt vagy számot. Ami hiányzik, azt kérdezd meg.
A végén mutasd meg az oldalt böngészőben, számítógépes és mobilos méretben is.
```

Ezeket a fájlokat érdemes először átírni: `src/content.py`, `src/tokens.css`, `src/static/`.

## Licenc

A kód az MIT licenc szerint szabadon használható és módosítható, lásd a `LICENSE` fájlt. A betűkre és a stock fotókra a saját licencük vonatkozik.
