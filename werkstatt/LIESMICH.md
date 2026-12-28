# Werkstatt der Weltgrafik

Hier liegt alles, womit die Bilder in `welt/` entstehen. Das Spiel selbst braucht diesen Ordner nicht, wohl aber den Ordner `welt/`.

| Ordner | Inhalt |
|---|---|
| `malen` | Zeichenskripte in Python (numpy, scipy, Pillow). `spielpaket.py` malt alles, `kampf.py` und `kampf_innen.py` nur die Kampfhintergründe |
| `einbau` | `weltgrafik.js` ist der Block, der in der `index.html` vor `drawWorld` steht. `einbauen.py` hat ihn am 27.12.2026 in die Fassung mit 735.048 Bytes gesetzt |
| `pruefen` | Prüfungen mit Playwright und WebKit |

## Ein Bild ändern

Erst den neuesten Stand holen, dann im Ordner `malen` das passende Skript ändern und dort:

```
python3 spielpaket.py /tmp/bilder /tmp/angaben
python3 ../einbau/aktualisieren.py ../../index.html /tmp/bilder /tmp/angaben ../..
```

- `spielpaket.py` malt alle Orte (etwa 40 Sekunden). Gleiche Skripte ergeben bitgenau gleiche Bilder.
- `aktualisieren.py` setzt sie in die `index.html` ein und legt sie unter der nächsten Nummer ab (`welt/2`, `welt/3` und so weiter). So mischen Browser nie alte und neue Bilder.
- `index.html` und den neuen Ordner zusammen hochladen. Den alten Ordner erst bei der übernächsten Änderung löschen, weil Browser die vorige `index.html` noch eine Weile behalten.

`aktualisieren.py` meldet jeden Ort, dessen Karte im Spiel nicht mehr zum Bild passt.

## Eine Karte hat sich geändert

`orte.json` beschreibt die Orte so, wie sie **vor** dem Einbau waren. Neue Grundrisse und gesperrte Felder stehen in `spielpaket.py` bei `ort(...)` unter `rows=` und `sperr=`. Für einen geänderten Ort nur dessen Angaben anpassen, nicht die ganze Datei neu aus dem Spiel lesen, sonst werden gesperrte Felder als Felsen gemalt.

## Prüfen

```
cd pruefen && mkdir -p /tmp/test
python3 haken_alle.py ../../index.html /tmp/test/index.html     # Testkopie, erreicht alle Namen über window.G
python3 fuzz.py ../../index.html /tmp/test/schnell.html         # dasselbe ohne Wartezeiten
cp -r ../../welt /tmp/test/ && (cd /tmp/test && python3 -m http.server 8130 &)
NODE_PATH=$(npm root -g) node orte.js                            # 37 Orte in vier Spielständen
```
Weitere: `hallen` (Rutschregeln, Erreichbarkeit), `reise` (einmal durch die Welt), `zufall`, `kaempfe` (alle Trainer), `netz` (fehlende Bilder), `raster` (gleich große Pixel), `anfang` (neues Spiel per Tipp), `umstieg` (in der vorigen Fassung speichern, in der neuen weiterspielen, mit den echten Dateien). `staende` und `start_alt` brauchen eine Testkopie der vorherigen Fassung, der Pfad steht in `start_alt.js`. Alle Prüfungen laufen in WebKit am Rechner und ersetzen keinen Test auf dem iPhone.

## Küstenhalle und Moorhalle

Seit dem 28.12.2026 nutzen beide Hallen die Böden aus `welt/1` mit beweglichen Elementen im Spiel. `hallenKulissen()` ersetzt die alten Flutrinnen und Wandpositionen. Die Blöcke 978 bis 981 sind die vier Spiegel im Atlas. Bei einem neuen Atlas diese Nummern, die Karten in `ARENA_DEFS` und die zwei Prüfsummen gemeinsam kontrollieren. Die Version in `einbau/weltgrafik.js` und der entsprechende Abschnitt in `index.html` müssen übereinstimmen.

- In der Küstenhalle überträgt jedes Rad eine Stufe im Uhrzeigersinn. Der Steg bleibt nach der Lösung offen. Ein alter Spielstand am anderen Ufer behält den Zugang.
- In der Moorhalle folgt das Bild nur ausgeführten Schritten. Waagerechte Schritte sind gespiegelt. Die drei Durchgänge links erkennt man an den Irrlichtern. Für die Gegner rechts das Bild neben die Person führen und mit Häkchen oder Enter bestätigen. Nach Nebulas Niederlage ist die Trennung aufgehoben.
- Tipp oder Taste T erklärt erst die Regel. Schritt errechnet danach einen Zug ab der aktuellen Position. Die Suche läuft nur beim Anfordern des Hinweises.
- Spielstandformat 7 bleibt gültig. `spielerName`, `puzzle.stand` und `puzzle.bild` sind optional. In der alten, noch offenen Moorhalle beginnt das neue Rätsel am Eingang. Siege bleiben erhalten.

Die Prüfung `hallen.js` untersucht die Wege aller acht Hallen vor und nach dem Sieg. Hinzu kommen alle 85 Wasserverteilungen, die erreichbaren Paare aus Figur und Bild, Wege nach Umwegen und die Tippfolge bis zu beiden Meistern. Bei der Tippfolge werden Kampfergebnisse simuliert und zwischendurch Codes geladen. `anfang.js` prüft auch die Namenswahl, das Umbenennen und ältere Spielstände ohne Namen.
