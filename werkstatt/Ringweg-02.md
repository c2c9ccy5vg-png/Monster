# Vier Familien am Ringweg

Gebaut im Zweig `codex/ringweg-02` vom 02.01.2027 auf `5586d80`, danach im Gameplay-Chat per Git mit `9712d11` (Gerücht, Odo, Inschriften) zusammengeführt. Was dabei geändert wurde, steht unten unter „Nacharbeit beim Zusammenführen“.

## Zum Ausprobieren

Vorher eine Kopie des Spielcodes aufheben. Das Spiel speichert automatisch. An der ersten Abzweigung auf Route 1 nach Bruno mit ✓ in den Quellhain gehen. Jede neue Familie hat einen eigenen Lebensraum im hohen Gras. Alle Gespräche sind freiwillig.

| Ort | Nr. | Entwicklung | Erste Begegnung | Zweite Person |
|---|---|---|---|---|
| Quellhain | 78–80 | Mooskalb → ab 14 Farnrind → ab 30 Hainochse | Hirtin Fenna (8, 20) | Chronist Arved (14, 9) |
| Windbruch | 81–83 | Klette → ab 14 Hakenpelz → ab 30 Wanderdorn | Späherin Jette (10, 15) | Hirte Peer (16, 7) |
| Muschelgrund | 84–86 | Schilfschnabel → ab 16 Halmflöter → ab 30 Teichkantor | Netzmacherin Tove (7, 8) | Taucher Pelle (8, 16) |
| Glutgrat | 87–89 | Brandmolch → ab 16 Quellmolch → ab 32 Thermolotl | Schmiedin Nuri (11, 9) | Ascheleser Tamo (6, 20) |

- Quellhain und Windbruch in beiden Reihenfolgen besuchen. Die jeweils zweite Geschichte greift die erste auf. Arved kennt eine Überlieferung zu Silvarion. Die Rinder entwickeln sich unabhängig davon.
- Bei Tove vor und nach den Klangsteinen sowie nach dem Fund an der Perlbank vorbeischauen. Die Erzählung gibt Hinweise. Sie aktiviert keine Steine. Die Quelle am Glutgrat liegt vollständig auf neun zuvor gesperrten Lavafeldern.
- Peer und Pelle zeigen auf Wunsch je eine bebilderte Zugfolge. Sie ist wiederholbar und verändert weder die Gruppe noch AP oder Geld. Die acht Personen verwenden vorhandene regionale Figurenbilder mit eigenen Namen und Gesprächen.
- Farnrind, Hainochse A und Wanderdorn sind die unveränderten PNGs aus dem Nachzug. Auch die Ranken sind im gelieferten Bild geblieben. Variante B liegt separat in `entwuerfe/hainochse_wurzel.png`. Der Katalog verwendet nur A.
- In `einbau/weltgrafik.js` steht der gleiche Zeichenblock wie in der Spielseite, mit Platzhalter für die Weltdaten. Für die Tiere wird `weltKryptid` verwendet. Sie stehen fest wie Leute (`ringTierAuf`), man läuft um sie herum. Nur wenn sie die Spielfigur verdecken, scheint sie durch.

## Kämpfe

Alle vier Reihen verwenden vorhandene Attacken. Die Herde hat Robust, die Klette-Reihe Dornenpanzer und die Molche Felsenfest. Schilfschnabel und Halmflöter behalten Regenerator. Nur Teichkantor bekommt Schilfakkord.

- Schilfakkord gilt auf beiden Seiten, auch im zweiten aktiven Doppelplatz. Steht Teichkantor zu Beginn auf dem Feld, regnet es zwei Runden. Ein Wechsel löst die Fähigkeit nicht aus. Ein bestehender Regen bleibt erhalten. Nach Ablauf kehrt das Ortswetter zurück. Regenlied bleibt bei vier Runden.
- Peer zeigt Rankennetz und Moosgriff, Pelle Blattwall und Regenbrecher. Der Muschelgrund hat Dauerregen. Für einen sichtbaren Wetterwechsel eignet sich der sonnige Glutgrat.
- Bei Wanderdorn verdrängten ab Level 48 zwei Steinattacken seine Kombination. Die automatische Auswahl priorisiert jetzt Rankennetz, Dornenspurt, Schutzbruch und Vorstoß. Bruchkante und Schuttstrom bleiben lernbar. Basiswerte und selbst gewählte Attacken bleiben erhalten.
- Vergleich der automatischen Auswahl auf Level 60 mit identischem Startwert 1027, neutralem Wetter und wechselnden Seiten. Gegen jede der 27 bisherigen regulären Familien liefen je 40 Einzelkämpfe mit der Trainer-KI. Vorher gewann Wanderdorn 428 von 1.080 Kämpfen (39,6 %), danach 572 (53,0 %). Das ist eine Simulation ohne Wechsel und Items.

## Speichern und prüfen

Das Format bleibt bei 7. Die vier Geschichten verwenden `state.events` mit `ring:geschichte:` und der Ortskennung. Steht eine neue Person auf einem alten Speicherfeld, lädt die Spielfigur auf einem freien Nachbarfeld. Alle acht Fälle wurden geprüft.

**Grenze beim Zurückwechseln** Ältere Fassungen kennen nur 77 Arten. Sobald eine neue Art in Team, Box oder Champion-Team steht, lehnen sie den Code ab. Bei den Tests blieben die bisherigen Spielstände beim abgewiesenen Import erhalten. Für die Rückkehr zum alten Spiel den ursprünglichen Code verwenden.

Die Testkopie nach `LIESMICH.md` mit `pruefen/haken_alle.py` bauen, dann `node ringweg.js`. In der Seite geht auch `await pruefeRingweg()`, das schließt `pruefeRingfamilien()` ein und verändert den Testspielstand.

Lokal mit Node und Qt WebEngine geprüft, für die Hallentests mit verkürzten Wartezeiten. Der Prüflauf umfasste 89 Katalogeinträge, die zwölf neuen Arten auf beiden Kampfseiten, alle acht Entwicklungen, 60.000 Wildbegegnungen, elf Wegverbindungen, alle Gesprächsentscheidungen, beide Vorführungen, Wetter, Spielcodes, Trainerteams und die Rückkehr in die Hallen. Die 77 bisherigen Arten wurden einzeln mit erzeugten Spielständen in beide Richtungen getestet. Ein echter iPhone-Test und eine vollständige Reise stehen aus.

## Nacharbeit beim Zusammenführen

Gameplay-Chat, 02.01.2027. Werte, Attacken, Entwicklungen, Fundorte, Texte und die zwölf Bilder sind unverändert übernommen.

- **Tiere stehen fest.** Vorher wurden sie beim Näherkommen durchsichtig, und man konnte durch den Hainochsen laufen. Steht ein alter Spielstand auf einem dieser Felder, geht es auf dem Nachbarfeld weiter.
- **Zweite Herde bei Hirtin Fenna.** Sie fragt nach dem grünen Rücken „da drüben“, zu sehen war an dieser Stelle keiner.
- **Hecke im Windbruch neu gezeichnet** (`ringHecke`), vorher ein Rechteck mit flachem Boden. Das Wegfeld 11, 14 bleibt frei.
- **Erzählungen stehen beim Wiederkommen unter dem Titel der Geschichte.** Vorher sprach Tove von sich in der dritten Person.
- **Katalog:** „Schilfschnabel“ bricht nicht mehr mitten im Wort um. Bei höchstens 340 Punkten Breite gibt es drei statt vier Spalten, dort brachen vorher 16 Namen um.
- **`ringweg.js` prüft jetzt auch mit `node ringweg.js`.** Vorher lief die Datei in Node ohne jede Prüfung durch.
