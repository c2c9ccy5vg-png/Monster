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
Weitere: `hallen` (Rutschregeln, Erreichbarkeit), `liga` (die fünf Säle der Liga, mit `schnell.html`), `finger` (Halten und Tippen im Liga-Turm, misst Zeiten), `ankunft` (kein Gegner direkt vor einem Ankunftsfeld), `reise` (einmal durch die Welt), `zufall`, `kaempfe` (alle Trainer), `netz` (fehlende Bilder), `raster` (gleich große Pixel), `anfang` (neues Spiel per Tipp), `revanche` und `doppeltipp` (nichts wird aus Versehen bestätigt), `hallenstand` (Rückkehr nach einer Niederlage, mit `schnell.html`), `geruecht` (Gerüchte, Odos Hinweise, Inschriften), `ringweg` (Wege, Funde, Familien, Geschichten und Tiere am Ringweg, Katalognamen), `umstieg` (in der vorigen Fassung speichern, in der neuen weiterspielen, mit den echten Dateien). `staende` und `start_alt` brauchen eine Testkopie der vorherigen Fassung, der Pfad steht in `start_alt.js`. Alle Prüfungen laufen in WebKit am Rechner und ersetzen keinen Test auf dem iPhone.

## Küstenhalle und Moorhalle ab 30.12.2026

Die schwere Fassung nutzt die Grundrisse vom 28. Dezember. Die Reise startet über die normale Adresse. Mit `?hallenprobe` öffnet dieselbe Datei direkt die beiden Rätsel. In dieser Probe zählt jede Begegnung als Sieg. Sie speichert pro Halle unter eigenen Schlüsseln im Browser. Bei gesperrtem Speicher bleiben beide Stände bis zum Schließen der Seite im Arbeitsspeicher.

- **Küste** hat elf Kammern und sechs Räder. Gegen das Rad laufen oder davor bestätigen. Wasser fließt nur von einer vollen Kammer in eine leere. Die Symbole am Rand kennzeichnen entfernte Kammern. Wenn die Wirkung außerhalb des Bildes liegt, zeigt die Kamera kurz die ganze Halle. Die erste Bewegung beendet den Überblick. Sobald Sören erreicht ist, bleiben alle Kammern leer.
- **Moor** hat einen waagerechten Spiegel in Zeile 8. Nur ein möglicher Schritt der Spielfigur bewegt das Bild. Vier Wände auf der unteren Seite sind begehbar. Vier andere bleiben für die Spielfigur auch nach Gral gesperrt und lassen nur das Bild durch. Hinter dem Glas blockieren besiegte Gegner das Bild weiterhin. Auf der unteren Seite bleiben Rückkämpfe mit Sil, Ora und Gral über das Bild möglich.
- **Die Irrlichter** zeigen in der Moorhalle kurze Wegstücke vor und hinter dem Glas. Die zum aktuellen Gegner gehörenden Lichter leuchten heller. Die acht durchlässigen Scheiben haben einen mintgrünen, unterbrochenen Reflex. Beim ersten Durchqueren wird die Scheibe zum Portal. Wer Bewegungen reduziert, sieht an jedem dieser Fenster eine feste Lichtspur.
- **Bedienung** in beiden Hallen und in der Probe kommt ohne die Schaltfläche „Tipp / Schritt“ und die Taste T aus. Das nächste Ziel bleibt unter dem Spielfeld sichtbar. Die Reiter oben in der Probe wechseln die Halle, seit dem 02.01.2027 auch zur Liga.
- **Speichern** verwendet weiter Format 7. Das Feld `puzzle.plan` unterscheidet den neuen Grundriss von einem älteren Rätsel mit gleichem Namen. Beim Umstieg in einer der beiden Hallen beginnt die Figur am Eingang. Siege und ein früher erreichter Küstensteg bleiben erhalten. Zum neuen Stand gehören `voll` oder `bild` und `revealed`.

### Bilder und Prüfungen

In `malen/hallen` liegen die beiden PNG-Vorlagen und die zugehörigen Sollkarten. `spielpaket.py` übernimmt sie beim Erzeugen der Weltgrafik und bestimmt die Verweise auf Steuerstand, Truhe und Fässer aus dem neu gepackten Atlas. Nur zum Neuzeichnen der Vorlagen ist `node werkstatt/malen/hallen/zeichnen.cjs` mit `@napi-rs/canvas` nötig. Das Skript nutzt Texturen und Planken aus `welt/1`. Vor dem Entfernen dieses Ordners die ursprünglichen zwei Böden und `blatt_2.png` als Vorlage aufbewahren. Einen anderen Quellordner kann man als Argument übergeben. Neue Karten in der Spielwelt und den Sollkarten gemeinsam pflegen. Die Prüfung der Karten vor dem Zeichnen bleibt aktiv.

`pruefen/hallen.js` untersucht die Wege in allen acht Hallen und prüft das geladene Bild. An der Küste sind 71 Stellungen aus Wasserstand und begehbarem Teil des Decks erreichbar. Das Optimum für die ganze Folge sind 13 Drehungen. Die Testfolge zum jeweils nächsten Gegner braucht 15. Die drei Wege in den Spiegelräumen erfordern mindestens 14, 26 und 38 Eingaben. Der Test spielt beide Eingabefolgen mit simulierten Kampfergebnissen, lädt zwischendurch Codes und startet nach dem Sieg drei Rückkämpfe. Zusätzlich prüft er, ob die sechs Lichtwege auf ihrer Seite begehbar sind und durch alle acht Fenster führen. Die Flugbahnen und die wechselnden Scheiben zeichnet die Weltgrafik aus `einbau/weltgrafik.js` über den Hallenboden.

## Kampf, Waldhalle und Kraterhalle

Die Kampfansicht reserviert feste Flächen für Bild, Nachricht und Aktionen. Im Hauptmenü steht an der Stelle der Zurück-Taste der Name des Gegners mit seinen Typen. Bei langen Listen scrollt nur die Liste. Auf schmalen Geräten im Querformat stehen die Attacken untereinander.

- Im Menü **Gefährten** lässt sich neben dem Anführer ein **Doppelpartner** wählen. Über **Doppel · Automatik** gilt wieder die Reihenfolge im Team. Ist der Partner erschöpft oder selbst Anführer, startet der nächste fitte Gefährte. Beim Ablegen in der Box erlischt die Auswahl. Das optionale Feld `partnerIdx` im Spielstandformat 7 speichert die Position zum Zeitpunkt des Sicherns. Im Spiel bleibt die Auswahl beim Gefährten, auch wenn ein anderes Teammitglied in die Box wechselt.
- Die Waldhalle zeigt beim Eintritt das eigene Feld und die vier Nachbarfelder. Erkundete Wege bleiben bis zum Sieg über Mira erhalten, auch nach dem Laden und wenn man die Halle verlässt. Der Nebel wird aus der Sichtmaske und einem einmal gezeichneten Hintergrund zusammengesetzt. Verborgene Trainer und ihre Schatten kommen erst nach der Entdeckung auf die Karte.
- In der Kraterhalle liegt am rechten Rand ein durchgehender Weg über einen Zwischenstein. Der obere Abschnitt kühlt vier Sekunden lang gemeinsam ab. Die Anzeige unterscheidet Warten, einzelne Schritte und Gedrückthalten. Bild und Kollision verwenden die Zonen aus `ARENA_DEFS` und denselben Takt. Die Flut der alten Liga-Halle gibt es seit dem 02.01.2027 nicht mehr.

### Kampfregeln

Gift trifft Kampf und Pflanze besonders stark. Toxinflut kann mit 25 % Wahrscheinlichkeit vergiften. Gift und Metall schützen auch als Zweittyp vor Vergiftung. Nesselqualle erhält mehr KP, Angriff und Verteidigung, Nattrax mehr Angriff und Verteidigung. Beim Laden bleibt der bisherige KP-Anteil erhalten.

Geist ist anfällig für Feuer und Geist. Schwebe verringert den ersten erlittenen Treffer eines Gefährten pro Kampf um 30 %. Fehlschläge, Immunität, Schadensvorschau und Auswechseln verbrauchen oder erneuern den Schutz nicht.

Normal und Geist verursachen gegeneinander keinen direkten Schaden. Gift verursacht gegen Metall keinen Schaden. Die Begrenzung für Doppelresistenzen greift erst oberhalb von null. Lichtlanze und Verzweifler treffen auch Geister. Wenn alle verfügbaren Schadensattacken an Immunitäten oder fehlenden AP scheitern, steht Verzweifler zur Verfügung. Nutzbare Hilfsattacken lassen sich weiterhin wählen.

### Prüfstand vom 28.12.2026

Nach dem Erstellen der Testkopie oben startet `node kampf-und-wald.js` im Ordner `pruefen` die zusätzlichen Prüfungen mit dem vorhandenen Playwright-Startskript. Sie decken neun Fenstergrößen, Ein- und Doppelkampf, Touch-Abbruch, Wischgesten, Sicht, Lava, Typen, Schwebe und Partnerwahl ab. Die Browserprüfungen liefen für diesen Stand lokal mit Qt WebEngine (Chromium) und simulierten Eingaben. Ein Test auf einem physischen iPhone steht aus.

Zusätzlich liefen Simulationen mit dem Spielcode. Sie überspringen Wartezeiten und steuern Entscheidungen automatisch. Die Zahlen beschreiben diese Teststrategie.

| Prüfung | Beobachtung |
|---|---|
| Neun Reisen mit je drei Starts pro Partner | 2.396 Kämpfe zusammen. Alle Reisen erreichten die Meisterschaft, vier Kronensplitter und Hera. Danach wurden das Laden und der Codeimport geprüft. |
| Spielbeginn | Je 2.000 Kämpfe pro Starter gegen Milo. Gegen Ben verlor ein einzelner Starter auf Level 5 immer. Mit Flatterix und Dornkeim gewann das Trio auf Level 5 in allen 1.500 Versuchen. |
| Kraterhalle und Liga | Je 800 Startzeiten pro Schrittintervall von 165, 400, 600 und 850 ms. Alle 3.200 Querungen am rechten Kraterrand und alle 3.200 Flutquerungen gelangen nach der Warteanzeige. |
| Vera | In einem schwierigen Lauf gab es 13 Niederlagen gegen Vera. Eine Wiederholung mit bewusster Partnerwahl nach der ersten Niederlage benötigte drei Anläufe. Das ist ein Einzelfall. |

Für den Typenvergleich traten 28 reguläre Endformen paarweise je 60-mal an, zur Hälfte auf Level 36 und zur Hälfte auf Level 50. Beide Seiten nutzten die Attackenauswahl der KI ohne Tragitems. Ein Unentschieden zählt halb, eine Kryptide mit zwei Typen zu beiden Gruppen. Je Stand ergaben sich 22.680 Duelle.

| Gruppe | Vorher | Nachher |
|---|---:|---:|
| Gift | 34,0 % | 42,6 % |
| Geist | 52,3 % | 48,9 % |
| Spuktyrann allein | 76,7 % | 68,9 % |
| Metall | 68,5 % | 70,2 % |

Metall bleibt auffällig stark. Die zufälligen Liga-Teams und die Reihenfolge beim Einwechseln können die Schwierigkeit deutlich verändern. Die Tests ersetzen keine Spielrunden mit unterschiedlichen menschlichen Strategien.

## Spielmenü und Kampfwahl vom 29.12.2026

**Team, Box, Beutel, Karte und Mehr** bilden die Hauptnavigation. Unter **Mehr** liegen Katalog, Quests, Typen, Spielcode und nach dem Sieg die Liga. Speichern bleibt auf den Hauptseiten direkt erreichbar. Die Übersicht unter **Team** markiert den Anführer und den tatsächlich verfügbaren Doppelpartner. Bei einer automatischen Ersatzwahl kann das ein anderer Gefährte sein als der gespeicherte Partner.

Im Profil stehen Anführer, Doppelpartner, Tragitem und Box vor der langen Liste der Werte und Attacken. Die Zurück-Taste wechselt jeweils eine Ebene höher. Nach dem Schließen des Profils bleibt die Position in der Box erhalten. Die Menü-Taste führt direkt zurück ins Spiel.

**Im Kampf** zeigt die Attackenwahl die Typwirkung am aktuellen Ziel. Sie nutzt dieselben Prüfungen für Typen und Immunitäten wie der Kampf. Die Anzeige sagt keinen Schadenswert voraus. Im Doppel entsprechen die Ziffern 1 und 2 den beiden eingeblendeten Gegnern. Heilung und Verstärkungen, die nur den Anwender betreffen, überspringen die gegnerische Zielwahl. Die erste Attacke lässt sich bis zur zweiten Entscheidung zurücknehmen. Items und Wechsel bleiben verbindlich.

**Team** öffnet die Werteansicht. Die Auswahl eines Gefährten verbraucht keinen Zug. Erst **Einwechseln** bestätigt den Wechsel. Im Beutel sind ungeeignete Heilmittel mit einem Grund markiert. Im wilden Kampf stehen passende Bindungssteine im Fach **Binden** oben. Vor dem Fluchtversuch fragt das Spiel nach. Gegen Trainer öffnet dieselbe Taste den Typenvergleich, solange keine Attackenauswahl zurückzunehmen ist.

### Prüfungen

`pruefeMenue` in `pruefen/kampf-und-wald.js` bedient die gerenderten Tasten und prüft unter anderem die Zurück-Wege, den Beutel, den Spielcode-Dialog, Doppelkampf und Teamwechsel-Auswahl. Das Startskript ruft sie je Fenstergröße in einer frischen Testseite auf. Die lokale Prüfung lief mit Qt WebEngine in neun Fenstergrößen von 320 × 568 bis 1024 × 768, darunter drei Querformate für Smartphones. Das Speicherformat ist unverändert. Zusätzlich wurden 17 ältere Spielstände und neun automatisierte Reisen mit zusammen 2.396 Kämpfen geprüft. Alle neun Reisen erreichten die Meisterschaft, vier Kronensplitter und Hera. Die Simulationen überspringen Wartezeiten. Die Geräteprüfung auf iOS und Android steht aus.

## Feste Trainerteams und Kombinationen vom 30.12.2026

Die 140 Attacken umfassen 22 neue Züge. In den Lernlisten der 27 regulären Familien und von Nebelwisp stehen 110 zusätzliche Einträge. Neue Stufen gelten auch beim Lehrer. Gespeicherte Attacken und AP werden beim Einlesen beibehalten. Beim Ergänzen von Lernlisten die Reihenfolge nach Level einhalten.

Eine passende Folgeattacke erhält einmalig zehn Punkte zusätzliche Stärke. Der Typenfaktor gilt weiterhin. Der Zustand beim Treffer zählt, auch wenn ihn der Partner in derselben Runde ausgelöst hat. Die Zielanzeige markiert den aktiven Bonus mit `+10`.

| Bedingung am Ziel | Vorbereitung | Folgeattacke |
|---|---|---|
| Gesenkte Initiative oder Lähmung | Gezeitenzug | Sogbrecher |
| Gesenkter Angriff | Rankennetz | Moosgriff |
| Gesenkte Verteidigung | Leitfunke | Nietenhieb |
| Statusproblem | Moorlicht | Nachhall |

In `TRAINERPLAENE` steht zuerst die Reserve für das nächste Treffen. Danach folgen die regulären Plätze mit Familie, Level und bevorzugten Attacken. `trainerPlatz` füllt freie Plätze aus der Lernliste. Kai richtet seinen Starter weiter nach dem Spieler. Die 22 Plätze der Liga sind mit verschiedenen Familien besetzt. Die zwei letzten Gegner von Vera behalten Level 62.

Bei einer Revanche bekommt ein kleines Team einen Partner hinzu. Bei drei oder mehr Mitgliedern ersetzt die Reserve den vorletzten Platz. Der Fortschritt in den Hallen bestimmt die Level bis zur aktuellen Grenze. Für die Hallenmeister, Bor und die Liga werden optionale Rückkämpfe nach dem Titel möglich. Der Dialog nennt Größe und Höchstlevel vor der Bestätigung. Storybegegnungen, einmalige Belohnungen und die Aufzeichnung des Meisterteams bleiben davon getrennt.

`pruefen/trainerteams.js` testet die Aufstellungen mit allen Startern, legale Attacken, Rückkämpfe, Immunitäten und Kombis. Zusätzlich wurden neun komplette Reisen mit typgerechter Wahl des nächsten Partners nach einem Ausfall simuliert. Alle erreichten den Titel und besiegten Hera. Mit einfacher Wechselstrategie schafften es in der letzten Vergleichsserie sechs von neun innerhalb der Versuchsgrenzen. Die Simulation misst keine menschliche Spielschwierigkeit.

## Kampf und Attacken vom 30.12.2026

[Die Attacken nach Typ](Attacken.md) zeigen Stärke, Genauigkeit, AP, Wirkung und Lernstufen. 68 neue Attacken und 142 Einträge in den Lernlisten der 27 regulären Familien und von Nebelwisp ergeben 208 Attacken, je 16 pro Typ. Verzweifler bleibt ein separater Notangriff. Der Lehrer im Rasthaus bietet verpasste Attacken ab der jeweiligen Stufe an. Bereits erlernte Attacken und ihre AP bleiben beim Laden erhalten.

- Im Einzel und Doppel gilt zuerst die Priorität der gewählten Attacke, danach die Initiative. Die KI bezieht die erwartete Trefferzahl, Rückstoß, die Chance auf einen schnellen Sieg, den Zustand des Partners und Wettervorteile ein.
- Eine Serie kostet einen AP und hat eine gemeinsame Genauigkeitsprobe. Jeder Treffer prüft anschließend Schaden, Fähigkeiten und Überleben einzeln. Der Dreifachschlag von Dreiwart trifft jetzt bis zu dreimal mit Stärke 10 bei weiterhin 5 AP und 85 % Genauigkeit. Nach einem K. o. endet die Serie sofort. Für Rückstoß zählt nur der tatsächliche KP-Verlust des Ziels.
- Schutz wirkt gegen die erste gegnerische Attacke der Runde einschließlich ihrer Nebeneffekte. In der Folgerunde kann das Ziel normal handeln, aber keinen neuen Schutz erhalten. Die Anzeige „Bruch“ kennzeichnet Attacken, die den Schutz durchbrechen.
- Partnerhilfe gilt im Doppel für den anderen aktiven Gefährten, allein für den Anwender. Sie braucht keine gegnerische Zielwahl. Beim Blocken von Flächenattacken wird jedes Ziel einzeln behandelt.
- Gerufenes Wetter gilt für beide Teams vier Runden einschließlich des Aufrufs. Fünf Wetterarten nutzen die vorhandenen Typeneffekte. Passende Spezialattacken erhalten acht Punkte Stärke zusätzlich. Das Wetter des Gebiets bleibt erhalten. Nur das Kampfobjekt verwaltet verbleibende Runden und Schutz.

### Prüfung

`pruefen/taktik.js` läuft wie `pruefen/trainerteams.js` mit der Testkopie aus `haken_alle.py`. Geprüft werden unter anderem die Erlernbarkeit, Schutzpausen, Trefferfolgen gegen Robust und Schwebe, Rückstoß, Wetterwechsel, der AP-Notangriff sowie die Zielwahl im Doppel.

Lokal wurden alle 208 Attacken auf beiden Seiten im Einzel und Doppel ausgeführt. Sechs Spielcodes aus der Vorversion behielten für insgesamt 198 Kryptiden die Attacken und AP. Die Tasten der Attacken wurden in Qt WebEngine in sechs Fenstergrößen von 320 × 568 bis 1024 × 768 geprüft, darunter ein Querformat für Smartphones.

In neun automatischen Reisen mit allen drei Startern und einer Zugwahl, die Rückstoß, Trefferfolgen und Priorität einbezieht, wurden insgesamt 2.166 Kämpfe gespielt. Alle neun erreichten den Titel, vier Kronensplitter und den Sieg über Hera. Die bisherige einfachere Spielweise erreichte das in sieben von neun Versuchen. Zwei Reisen mit Blattli überschritten das Versuchslimit in der Moorhalle und in der Liga. Die Simulationen überspringen Wartezeiten. Gerätetests und die Einschätzung der Schwierigkeit durch Spieler stehen aus.

## Ringweg und Kampfwerte ab 31.12.2026

[Spielbare Änderungen, Tests und Ausbauplan](Balance-und-Welt.md) · [208 Attacken nach Typ](Attacken.md) · [Vier Familien am Ringweg](Ringweg-02.md)

Die vier Ringwegkarten werden im Spiel aus ihren Grundrissen aufgebaut. Den Boden malt `ringGrund` über die ganze Karte, Bäume und Gras stammen aus dem Bildbogen der jeweiligen Route, Quelle, Nest und Schatten aus `ringSpuren`, Tiere und Hecke aus `ringTiere`. Beim Grafikeinbau `ringBoden` und die vier Bildbögen zusammen prüfen. Das Prüfsummenverfahren der anderen Orte bleibt erhalten.

## Rückkehr in die Hallen und Doppeltipps ab 01.01.2027

**Eine Halle bleibt, wie man sie verlassen hat**, bis der Meister besiegt ist. Nach einer Niederlage geht es direkt vor dem Gegner weiter, mit demselben Wasserstand, Spiegelbild, denselben Steinen und erkundeten Wegen. Das gilt auch, wenn man zum Heilen hinausgeht oder schnell reist. Nur nach Niederlagen zu speichern hätte das Verlieren zum besseren Weg gemacht. An der Hallentür wählt man zwischen „Weiter bei Mia“ und „Von vorn“. Die Frage kommt nur, wenn es etwas zu verlieren gibt: mehr als sechs Felder Abstand zum Eingang, verschobene Steine oder umgeleitetes Wasser (`standLohnt`). Die Kampfserie der Liga beginnt weiter von vorn, ihre Flammen bleiben (siehe unten).

- **Warum der Platz dazugehört:** Vor Mia sind 18 Wasserverteilungen möglich. Bei neun davon müsste man vom Eingang aus wieder Räder drehen, bis zu fünfmal. Der Wasserstand allein reicht also nicht.
- **Im Code:** `hallenstandMerken` läuft an genau zwei Stellen, in `gotoLoc` und in `returnToInn`. `halleBetreten` entscheidet, `halleFortsetzen` stellt den Besuch über `restorePuzzle` wieder her, dieselbe Funktion wie beim Laden. Wer ein neues Rätsel baut, pflegt nur `puzzleSnapshot` und `restorePuzzle`, die Rückkehr kommt dann von selbst.
- **Kraterhalle:** Wer vor einem Gegner am Nordufer verliert, hat die Lava überquert, sie bleibt kalt. Mitten auf einer glühenden Platte wird kein Platz gemerkt.
- **Spielstand:** Format 7 mit dem freiwilligen Feld `hallenstand` je Halle (`px`, `py`, `blick`, `bei`, `puzzle`). Fehlende oder kaputte Angaben führen zum Eingang. Ältere Fassungen ignorieren das Feld.

**Revanche:** Nach einem Kampf öffnet ✓ die Frage erst nach einem Schritt oder einer Drehung (`revancheSperre`). Bis dahin antwortet der Gegner nur kurz, und unter dem Spielfeld steht kein Hinweis. Vorher begann beim Wegdrücken der Texte nach zwei weiteren Drücken der nächste Kampf.

**Doppeltipps:** Ein zweiter Druck innerhalb von 450 ms bestätigt nichts mehr (`DOPPELTIPP`). Das gilt für die Revanche, die Frage an der Hallentür, Valas Warnung vor der Liga und das Ersetzen einer Attacke. Beim neuen Spiel sind es 900 ms, dort hat ein Doppeltipp bisher den Spielstand überschrieben. Simulationen mit Testzugang setzen `G.DOPPELTIPP=0`.

### Prüfstand vom 01.01.2027

Alles automatisch in WebKit, kein echtes iPhone.

| Prüfung | Ergebnis |
|---|---|
| Alle 32 Hallengegner vom Eingang aus erreicht und wirklich verloren, danach geladen und zurückgekehrt | 23-mal geht es vor dem Gegner weiter. Die übrigen neun stehen höchstens sechs Eingaben vom Eingang entfernt |
| Jede Stellung vor Sten, Mia und Jorn (224) und vor den fünf Gegnern der Moorhalle (100) | Platz, Blick und Rätsel bleiben gleich |
| 1.344 zufällige Besuche mit rund 38.000 Schritten, verlassen durch Tür, Reise, Niederlage oder Neuladen | nichts verändert, nie ein gesperrtes Feld |
| Niederlage, Neuladen und Rückkehr bei Mia, Ora und Bruno in der unveränderten Datei, nur mit Tippen | in Ordnung |
| ✓ alle 120, 300, 500 und 900 ms nach einem Sieg über Milo, Sil und Bruno | keine ungewollte Revanche |
| 18.083 Spielstände aus der Fassung mit 1.032.098 Bytes, 15.721 aus der mit 937.469 Bytes, dazu jeweils alle Arten (77 und 75) auf vier Levelstufen | laden ohne Verlust. Neue Stände laden auch wieder in der Fassung mit 1.032.098 Bytes |
| `hallen`, `orte`, `reise`, `ringweg`, `trainerteams`, `taktik`, `kaempfe`, `zufall`, `netz`, `raster`, `anfang`, `laufen`, `titel`, `umstieg` | in Ordnung |
| `kampf-und-wald` | in Ordnung bis auf den bekannten Fund: bei 320 × 568 ist ein Attackentext zwei Punkte zu hoch, auch in der vorigen Fassung |

## Gerüchte und Inschriften ab 02.01.2027

**Das Gerücht über ein legendäres Kryptid kommt spätestens beim dritten erneuten Gespräch im Gebiet.** Vorher hing es allein am Zufall, in der Stadt mit 7 % je Gespräch. Umbrakor war damit blockiert, weil Odos Aufgabe „Das Echo im Nebel“ Gerücht, Spur und Licht verlangt. Spur und Licht waren mit 25 Schritten schon abgesichert.

- **Im Code:** `talkTo` zählt in `legendCluePity['5:geruecht']`, getrennt vom Schrittzähler `legendCluePity[5]`. Die erste Begrüßung zählt nicht, ebenso wenig jemand mit offener Aufgabe. Ältere Fassungen ignorieren den Zähler, das Format bleibt 7.
- **Odo und die Aufgabenliste** nennen zu jedem fehlenden Zeichen den Ort. `remind` darf dafür eine Funktion sein und mehrere Seiten liefern.
- **Gegenstände** zeigen bei jedem Lesen ihren eigenen Text. Vorher redeten Altar, Regale und Wegweiser ab dem zweiten Mal wie Dorfbewohner. Erkannt werden sie an `kind` oder an `WELT.dinglich`. Neue Gegenstände brauchen also ein `kind`, Personen dürfen keins haben.

### Prüfstand vom 02.01.2027

Alles automatisch in WebKit, kein echtes iPhone.

| Prüfung | Ergebnis |
|---|---|
| `geruecht`: vier Gebiete im schlimmsten Fall und mit echtem Zufall, zwölf Gegenstände, Odos Hinweise, Zähler in Spielstand und Spielcode | in Ordnung, an der vorigen Fassung schlagen alle fünf Teile an |
| Sechsmal in der unveränderten Datei, nur mit Tippen: Alma bis zum Gerücht, dann zu Odo laufen | Gerücht nach zwei oder drei Gesprächen |
| Aufgabe danach zu Ende gespielt: Yssa besiegt, Umbrakor erscheint, Belohnung von Odo | in Ordnung |
| 18.083 Spielstände aus der Fassung mit 1.037.482 Bytes und zurück, dazu alle Arten auf vier Levelstufen | laden ohne Verlust |
| Alle übrigen Prüfskripte außer `staende` und `kampf` | in Ordnung. `kampf-und-wald` nennt weiter nur den bekannten Fund bei 320 × 568, auch an der vorigen Fassung |

## Liga-Turm ab 02.01.2027

**Die Liga-Halle hat fünf Säle übereinander. In jedem wartet ein Meister allein auf seiner Bühne, im Scheinwerferlicht. Davor liegt sein Rätsel, hinter ihm führt die Treppe in den nächsten Saal.** Ganz oben sitzt Vera auf dem Thron, dort gibt es kein Rätsel mehr. Die alte Halle hatte einen Eisstreifen ohne Aufgabe und eine Flut, die man nur abwarten musste.

| Saal | Meister | Rätsel | gemessen |
|---|---|---|---|
| Tanzsaal | Aria | 30 Platten, jede genau einmal betreten. Ein Schritt zurück auf dem eigenen Weg löscht sie wieder, ein Goldfaden zeigt ihn | 12 Lösungen je Startfeld |
| Dojo | Kwon | Irrgarten aus Brettern, vier Schläge. Ein Schlag bricht alle Bretter, die in seiner Richtung direkt hintereinander stehen | mit drei Schlägen unlösbar, mit vieren zwei Lösungen (spiegelgleich) |
| Eissaal | Vega | zwei Schalen gleichzeitig auf ihre Siegel schieben, sie gleiten, bis etwas sie aufhält. Die rosa liegt nach einem Stoß richtig, muss für die orange aber noch einmal weichen und als Stopper dienen | mindestens 5 Stöße, mit allen Wegen 25 Eingaben. Ohne den Kniff unlösbar |
| Theater | Oberon | sechs Vorhänge mit je einer Lücke, sechs Seile, jedes bewegt zwei. Alle Lücken in die Mitte | mindestens 3 Züge für Rot und 4 für Violett. Nur Violett braucht einen Vorhang am Anschlag |
| Thronsaal | Vera | keins | |

- **Schwierigkeit:** Die erste Fassung brauchte im Eissaal 11 Stöße (Schalen auf 8,8 und 13,8) und im Theater 15 Züge (`4,4,1,4,4,0`). Das war dem Nutzer am 02.01. zu schwer. Seitdem gilt für die Liga: ein Kniff je Rätsel, höchstens etwa fünf bis sieben Züge. Geändert sind nur `SCHALEN` und `VORHANG_START`, Karten und Bilder nicht.
- **Was bleibt:** Gelöste Rätsel bleiben für immer gelöst (`state.events`, `liga-raetsel-0` bis `3`). Nach einer Niederlage oder beim Hinausgehen beginnt nur die Serie der Kämpfe neu, und zwar im Tanzsaal. Ein halb gelöstes Rätsel steht dann wieder am Anfang.
- **Festsitzen:** Im Dojo und im Eissaal stellt der Gong neben der Treppe alles zurück und nennt noch einmal die Regel. Im Eissaal und im Theater ist die Lösung aus jeder Stellung erreichbar. Gäste auf den Rängen geben in jedem Saal einen Hinweis.
- **Eine gehaltene Taste** läuft nur, auch am Steuerkreuz. Schlagen, stoßen und ziehen geht nur mit einem neuen Druck. `laufen` gibt dafür an `movePlayer` weiter, ob die Taste gehalten ist.
- **Ein Tipp, während die Figur rutscht** oder eine Schale gleitet, geht nicht verloren. Er steht in `vorgemerkt` und wird danach ausgeführt (`nachholen`). Es gilt der letzte, und nur in der Liga. Beides prüft `pruefen/finger.js` mit echten Zeiten.
- **Mitte:** Die Säle sind gerade viele Felder breit, ihre Mitte liegt zwischen den Spalten 10 und 11. Auf den Stufen und auf der Bühne (Zeilen 4 und 3) zeichnet `ligaMitte` die Figur deshalb ein halbes Feld versetzt, genau vor den Meister. Gespeichert und gerechnet wird weiter mit dem Feld. Der Meister selbst steht auf beiden Feldern (`thron`) und mit `BUEHNE_HOCH` etwas weiter hinten, damit die Figur ihn nicht verdeckt.
- **Im Code:** `state.etage` zählt ab 0 und steht nur im Spielstand, wenn man in der Liga ist. Format 7 bleibt. Die Karte des Tanzsaals steht in `ARENA_DEFS[7]`, die der anderen in `LIGA_ETAGEN`. `LIGA_SAELE` nennt Name, Regel und Ansagen, `ligaRaetsel` den Anfangszustand, `ligaGriff` und `ligaSchritt` verarbeiten die Eingaben, `ligaLaden` prüft gespeicherte Rätsel. Zeichnen: `ligaFest`, `ligaBoden`, `ligaLicht`, `ligaDinge`, `ligaVorn`.
- **Zeichen auf den Karten:** `t` Tanzplatte, `b` Brett, `I` Eis, `h` Vorhang, `z` Zugseil, `g` Gong, `Y` Sperre vor der Bühne, `N` Treppe hinauf, `D` Treppe hinunter oder Ausgang.
- **Ältere Spielstände** kennen nur einen Saal. Wer dort mitten in der Serie stand, beginnt am Eingang des Stockwerks, das zu seinen Siegen passt. Die Rätsel darunter gelten als gelöst. Champions finden alle Säle offen.
- **Grundriss ändern:** Erst rechnen, dann bauen. `pruefen/liga.js` probiert mit der echten Steuerung jede Stellung in Dojo, Eissaal und Theater und zählt alle Wege im Tanzsaal. Weicht eine Zahl von der Tabelle ab, schlägt es an.
- **Bilder:** `malen/liga_turm.py` malt alle fünf Säle. Jeder hat einen eigenen Boden (`boden_halle7.png`, `boden_halle7_1.png` bis `_4.png`). Platten, Bretter, Eis, Schalen, Vorhänge und Seile sind Einzelbilder unter `WELT.orte.halle7….saal`, die Leute auf den Rängen stehen unter `gaeste`. Vorschau: `python3 liga_turm.py bild.png 3` zeigt das Theater, mit `frei` dahinter nach der Lösung. Die Sitzordnung steht zweimal, in `RANG` für das Bild und in `LIGA_RANG` für die Zurufe. Beide müssen zusammenpassen.
- **`?hallenprobe`** hat einen dritten Reiter **Liga**. Dort zählt jede Begegnung als Sieg, man kann also nur die Rätsel spielen.

**Ankunft auf Route 8:** Feuer-Ausbilderin Rana stand direkt vor dem Feld, auf dem man ankommt. Der erste Schritt löste den Kampf aus. Sie steht jetzt neben dem Weg. `pruefen/ankunft.js` geht von jedem Ankunftsfeld des Spiels geradeaus und verlangt zwei freie Schritte bis zum ersten Gegner.

### Prüfstand vom 02.01.2027, Liga-Turm

Alles automatisch in WebKit, kein echtes iPhone.

| Prüfung | Ergebnis |
|---|---|
| `liga`: 2.224 Stellungen im Dojo, 122.009 im Eissaal und 250 im Theater mit der echten Steuerung, der ganze Turm mit 14-mal Laden, 44 Zurufe, 17.526 alte, neue und kaputte Spielstände | in Ordnung. Neun der ersten zehn Teile liefen auch an der vorigen Halle und schlugen dort an |
| `liga`, Teil `mitte`: Abstand der gezeichneten Figur zur Mitte vor jedem Meister, am Bild gemessen | in allen fünf Sälen höchstens ein Punkt, in der Fassung davor 9 bis 13 |
| `finger`: Halten und Tippen auf dem Steuerkreuz mit echten Zeiten | in Ordnung, an der ersten Turmfassung schlagen beide Teile an |
| Ganzer Turm in der unveränderten Datei (`?hallenprobe`), nur mit Tippen, bei 375 × 667, 390 × 844 und 430 × 932 | gelöst, 173 Eingaben |
| Rund 82.800 zufällige Eingaben: laufen, schlagen, schieben, ziehen, laden, verlieren, hinaus und hinein | nichts bleibt hängen, 120-mal bis zum Titel |
| `ankunft`: 575 Ankünfte, auch auf jeder Treppe | in Ordnung, in der Fassung mit 1.181.539 Bytes schlägt sie bei Rana und Aria an |
| Automatischer Testspieler von der Liga bis zu Hera und allen elf Aufgaben | Champion beim ersten, Hera beim dritten Versuch, keine Fehlermeldung. Die Reise vom Titelbild bis zur Liga lief mit der ersten Turmfassung |
| 18.059 Spielstände aus der Fassung mit 1.181.539 Bytes, 18.535 zurück, dazu alle Arten auf vier Levelstufen | laden ohne Verlust. Wer in der alten Liga-Halle stand, beginnt am Eingang des passenden Saals |
| Alle übrigen Prüfskripte außer `staende` | in Ordnung. `kampf-und-wald` nennt weiter nur den bekannten Fund bei 320 × 568 |
