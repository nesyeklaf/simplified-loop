# Vollständigkeitsprüfung des Loops

Stand 23. Dezember 2026. Die erste Runde ist abgeschlossen. [[code/loop/Coverage.md|Ergebnisse und offene Fragen]] · [[code/loop/README.md#Reproduce|Prüfung wiederholen]]

Ausgangspunkt ist die erste geprüfte Fassung mit 11 Stages, 8 Loop States und 61 benannten Ereignissen. Die Zeichnung [[Simplified Loop.md]] bleibt eine von Hand lesbare Übersicht. Die ausführbaren Regeln stehen in Quint. Die [[code/loop/Flowcharts.md|Flowcharts]] entstehen aus den erreichbaren Übergängen, nicht aus einer zweiten Liste erlaubter Wege.

## Ziel und Grenze

Kann ein Actor einen Zweck erkennen, hinterfragen, verfolgen, mit anderen abstimmen, ändern, abschließen und aus der Erfahrung lernen, ohne dabei fremde Zwecke, Evidenz oder Verpflichtungen stillschweigend zu verlieren? Geprüft werden Entscheidungen und ihre Voraussetzungen. Ob ein Zweck gut oder eine Beobachtung wahr ist, bleibt eine Beurteilung des Actors.

## Vorgehen

1. Sichere die erste geprüfte Fassung. Verwende die ursprünglichen Designentscheidungen und Gegenbeispiele als unabhängige Anforderungen.
2. Prüfe jede Stage und jeden ausgehenden Übergang auf Erfolg, Widerspruch, fehlende Information und Blockade. Prüfe jeden Loop State auf Eintritt, Unterbrechung, Rückkehr und Abschluss. Unterscheide mögliche Wege von garantiertem Fortschritt.
3. Untersuche die Beziehungen separat und in Kombination: mehrere Intents, betroffene Parents, geteilte Arbeit, Actor-Wechsel, Zusagen, Folgen eines Stopps und Rückmeldung an den ursprünglichen Loop.
4. Prüfe neue Begriffe auf Notwendigkeit. Halte pro Befund fest: Added, Changed, Removed, Derived oder Unresolved. Prüfe neue Regeln wieder auf Gegenbeispiele. Eine neue Stage braucht eine eigene Aufgabe, nicht nur einen anderen Kontext.
5. Stelle Fehler am alten Modell nach. Korrigiere Regeln in Quint, prüfe die erreichbaren Graphen, beweise ausgewählte Eigenschaften in Lean und teste mit gezielt beschädigten Varianten. Trenne Modellregeln, externe Urteile und offene Fragen.
6. Erzeuge navigierbare Flowcharts und belegte Beispielpfade aus den geprüften Kanten. Prüfe, dass keine erreichbare Route fehlt, keine erfunden wurde und der Stand zum Quelltext passt. Erhalte die editierbare Zeichnung.
7. Wiederhole die Prüfung an der geänderten Version. Dokumentiere neue Befunde und verbleibende Grenzen in [[code/loop/Coverage.md|Abdeckung und Entscheidungen]].

## Abbruchkriterium

Zwei aufeinanderfolgende Durchgänge über dieselben Anforderungen ohne neue inhaltliche Lücke innerhalb des deklarierten Umfangs. Sobald ein Gegenbeispiel eine neue Regel erfordert, beginnt die Zählung erneut. Ein identischer Testlauf allein zählt nicht. Offene Fragen bleiben sichtbar. Ein endliches Modell beweist keine absolute Vollständigkeit.
