# Was der Loop abdeckt

Die 11 Stages bleiben bestehen. Die wesentlichen Änderungen betreffen das Gedächtnis des Systems: Welcher Konflikt ist noch offen? Wessen Rückmeldung fehlt? Hat der Actor die Methode tatsächlich ausprobiert, die er übernehmen will?

[[code/loop/Flowcharts.md|Flowcharts]] · [[code/loop/Plan.md|Prüfplan]] · [[code/loop/Transitions.md|Transitions]] · [[code/loop/README.md|Modelle und Nachweise]] · [[code/loop/Baseline-20261223-1345.zip|Gesicherte erste Fassung]]

## Zwei Gegenbeispiele aus der ersten Fassung

1. **Ein erkannter Konflikt verschwand.** In Evaluation führte NewConflict nach Reflection, setzte aber den Konfliktstatus nicht. Direkt danach war Decline möglich. Auch Affirm, Define, Match, Fits, Satisfy und Close führten ohne Decision zum Abschluss. Die alte Prüfung bemerkte nur den Verlust eines bereits gesetzten Status. Nun prüft sie auch seine Entstehung. [[code/loop/Flowcharts.md#An unexpected conflict|Korrigierter Ablauf]]
2. **Der Zweck war erreicht, die Methode aber ungetestet.** Nach Proceed konnte eine Änderung die Ausführung unterbrechen. Bestätigte sich das gewünschte Ergebnis trotzdem, durfte Learning die Methode übernehmen. Im Kern bleibt Erfolg ohne eigenes Handeln erlaubt. Für Adopt verlangt Learning jetzt einen eigenen Versuch und einen ununterbrochenen Nachweis seines Ergebnisses. [[code/loop/Flowcharts.md#Adopting a method|Übernahme einer Methode]]

## Änderungsregister

### Added

- [[code/loop/Shared.qnt|Shared]] betrachtet eine Handlungsoption relativ zum Nichtstun. Jeder der beiden Parents kann profitieren, unbeeinflusst bleiben oder Schaden nehmen. Unknown ist kein neutrales Ergebnis. Nur neun vollständig bewertete Paare kommen bis Decision. Wenn eine Wirkung schadet, muss ein Konflikt offen sein.
- An diesem Seam verspricht der Child Loop beiden Parents eine Rückmeldung. Proceed erneuert beide Zusagen. ReceiptA ersetzt ReceiptB nicht. Erst nach beiden darf Settle die letzte Verpflichtung austragen. Die Reihenfolge ist frei. Das ist eine explizite Vereinbarung in diesem Modell, keine universelle Pflicht für jede Beziehung.
- [[code/loop/scenarios.py|Drei gekoppelte Loops]] prüfen getrennte Entscheidungen, eine gemeinsam genutzte Ausführungskapazität und die Reihenfolge von Ergebnis, Wahrnehmung und Bestätigung.

### Changed

- Nur Proceed, ChangeIntent, Inaction, Reject oder Stop bei Decision dürfen einen offenen Konflikt auflösen. Wait und CompareAgain dürfen es nicht. Ein neuer Entwurf löscht Bewertungen, aber keinen offenen Konflikt und keine Zusage.
- Ein erneuter Vergleich in Shared braucht neue Bewertungen. Die Bewertung einer verworfenen Option ist kein Beleg für ihre Alternative.
- Learning unterscheidet den Erfolg des Vorhabens vom Nachweis der Methode. Die konservative Regel lässt Partial und Failed als Erfahrungen zu, nicht als hinreichenden Nachweis für Adopt.
- Die [[Simplified Loop.md|Handzeichnung]] bleibt eine Übersicht. Die generierten Ansichten zeigen die tatsächlich erreichbaren Kanten. Für jede Stage stehen nun auch die Leitfragen und Grenzen der Prüfung hier.

### Removed

Zwei bisher erlaubte Abkürzungen entfallen: einen Konflikt verlieren und eine ungetestete Methode übernehmen. Im neuen gemeinsamen Modell ist auch ein Abschluss ohne beide vereinbarten Bestätigungen gesperrt. Keine Stage und kein benanntes Kernereignis wurden gestrichen. Die 80 sichtbaren Routen blieben gleich. Ihre Bedingungen veränderten sich. Der Kern hat jetzt 423 statt 426 erreichbare Zustände und 1.339 statt 1.366 Kanten. Deshalb reicht ein Vergleich der Bilder allein nicht.

### Derived

- Verification und Validation bleiben Pfade. Erfüllter Contract und erfüllter Intent sind verschiedene Urteile über dasselbe Ergebnis. Die Reihenfolge ist frei.
- Upward und Downward Recursion beschreiben dieselbe Zweckbeziehung. Warum jemand eine Beziehung entdeckt hat, ändert die Richtung dieser Beziehung nicht. Feedback darf in beide Richtungen laufen. Delegation verändert die Zuständigkeit, nicht den Zweck.
- Die drei Fragen aus Reflection bleiben getrennt: Purpose fragt „Which higher-level intentions does this serve?“, Alignment fragt „Which other intentions does this support?“ und Conflict fragt „Which other intentions does this undermine?“ Ein Effektpaar ist noch keine Entscheidung darüber, welcher Nachteil vertretbar ist.
- Attention bezeichnet hier die Auswahl einer Beobachtung. Uncertainty kann fehlende Evidenz oder eine unklare Bewertung bedeuten. Resources beschränken die Zulässigkeit eines Plans. Keine dieser Fragen erfordert in den geprüften Abläufen eine zusätzliche Stage.

## Prüfung der Stages

Die Namen verlinken auf die ausgehenden Wege. Für jede aktive Stage ab Sensemaking gibt es zusätzlich Changed für neue Evidenz und BlockedBySeam für fehlende Voraussetzungen. Bei Awareness beginnt die fachliche Verarbeitung erst mit Notice. Im Rollenmodell kann der Actor dort auf eine Berechtigung warten.

| Stage | Was geschieht bei Erfolg, Widerspruch oder fehlender Information? | Was das Modell nicht entscheidet |
|---|---|---|
| [[code/loop/Flowcharts.md#Awareness\|01 Awareness]] | Notice führt zu Sensemaking. Die Umgebung kann auch ohne Execution etwas ändern. | Welche gleichzeitige Beobachtung zuerst Aufmerksamkeit erhält. |
| [[code/loop/Flowcharts.md#Sensemaking\|02 Sensemaking]] | Bedeutung führt zu Intent, zur Überprüfung oder zu einer bewussten Nichtverfolgung. Bei Unklarheit erneut beobachten. | Welche widersprüchliche Interpretation stimmt. |
| [[code/loop/Flowcharts.md#Intent\|03 Intent]] | Formulate führt immer zu Reflection. Clarify verlangt vor dem nächsten Entwurf eine neue Interpretation. NeedInput führt zu Awareness. | Ob sich zwei Formulierungen inhaltlich unterscheiden. |
| [[code/loop/Flowcharts.md#Reflection\|04 Reflection]] | Zweck bestätigen, Konflikt festhalten, revidieren oder weiter untersuchen. Zweifel allein beenden keine Verpflichtung. | Werte, Prioritäten und die tatsächliche Identität des Zwecks. |
| [[code/loop/Flowcharts.md#Success Criteria\|05 Success Criteria]] | Define verlangt Contract und Proof-Anforderung. Bei unklarer Grundlage beobachten, bei fraglichem Zweck reflektieren. | Ob Kriterien erfüllbar, widerspruchsfrei und messbar sind. |
| [[code/loop/Flowcharts.md#Gap Analysis\|06 Gap Analysis]] | Unknown liefert keinen negativen Beleg. Match ersetzt Validation nicht. Mangelhafte Kriterien lassen sich korrigieren. | Ob ein Messwert verlässlich ist. |
| [[code/loop/Flowcharts.md#Exploration\|07 Exploration]] | Optionen suchen, die Lücke neu beurteilen oder Informationen beschaffen. Nichtstun, Übertragung und Stopp sind mögliche Antworten. | Wann die Suche hinreichend viele Alternativen erfasst hat. |
| [[code/loop/Flowcharts.md#Evaluation\|08 Evaluation]] | In Shared beide Wirkungen prüfen. Bei einem neuen Konflikt zurück zu Reflection, bei Unsicherheit beobachten. | Wie sich ungleichartige Schäden und Nutzen gewichten lassen. |
| [[code/loop/Flowcharts.md#Decision\|09 Decision]] | Entscheiden, neu vergleichen oder warten. Stop verlangt eine frühere Bindung, Reject deren Abwesenheit. | Welche Risiken der Actor akzeptieren sollte. |
| [[code/loop/Flowcharts.md#Planning\|10 Planning]] | Ready setzt einen Plan voraus. Dependency blockiert. Neue Kosten oder fehlende Machbarkeit führen zurück. | Allgemeine Terminplanung und die Verteilung beliebig vieler Ressourcen. |
| [[code/loop/Flowcharts.md#Execution\|11 Execution]] | Act, Partial und Failed führen zur Beobachtung zurück. Vor der Handlung ist Replan möglich. | Welche Nebenwirkung kausal auf das Handeln zurückgeht. Es gibt keine automatische Rücknahme. |

## Loop States und Beziehungen

Active enthält die aktuelle Stage. Deferred ist eine Wahl, Blocked eine fehlende Voraussetzung. Resume und Unblock führen immer über Awareness. Achieved kann vor dem Abschluss durch Reopen wieder aktiv werden. Abandoning erlaubt keine stillschweigende Rückkehr zur Verfolgung. MoreDue kann im System nach Settle neue Folgen melden. Completed, Abandoned und Dismissed beenden die Episode. Nur eine neue Episode kann danach Arbeit aufnehmen.

[[code/loop/Graph.qnt|Graph]] prüft Richtung, Zyklen, gemeinsame Children und Benachrichtigung beim Entfernen einer Beziehung. [[code/loop/System.qnt|System]] prüft Capability, Authority, Responsibility und Autonomy oder aktuelle Zustimmung. Die Annahme der Delegation übernimmt keine fremde Zustimmung. Eine Mitteilung verändert die Beurteilungsgrundlage und ist keine Weisung, alle abhängigen Loops zu schließen.

Im Szenario warten beide Parents auf den gemeinsamen Child Loop. Jeder kann nach dessen Bericht erneut handeln oder selbst aufhören. Das ergibt 16 Fälle: zwei Ergebnisse des Child Loops, zwei Reihenfolgen der Bestätigung und je zwei Entscheidungen der Parents. Die Prüfung betrachtet alle erlaubten Reihenfolgen der gewählten Pfade, nicht alle denkbaren drei Loops. Die Kapazitätsregel reserviert genau einen Platz zwischen Ready und Act. Stoppt der Child Loop, entscheiden beide Parents trotzdem selbst über ihren weiteren Weg.

## Unresolved

- **Wahrnehmung und Wissen.** Memory, Context und Learning unterscheiden Speichern, gegenwärtige Relevanz und methodische Änderung. Der Inhalt einzelner Beliefs, widersprüchliche Quellen, Vergessen, eine priorisierte Warteschlange und Fristen bleiben offen. Mehrere Hinweise können zu einem Signal zusammenfallen.
- **Zwecke und Entscheidungen.** Ein offener Konflikt ist im Kern eine Sammelmarkierung. Shared unterscheidet die Wirkung auf A und B, aber nicht mehrere unabhängig lösbare Konflikte mit eigener Identität. Werte, Prioritäten und Kosten liefert der Actor. Ob ein Zweckkonflikt zwischen zwei Alternativen wirklich derselbe ist, entscheidet kein Beweis.
- **Zusammenarbeit.** Communication, Coordination und Delegation sind in Ausschnitten ausführbar. Collaboration mit mehreren gleichzeitig entscheidungsberechtigten Actors, Verhandlung und Streit über die Erfüllung eines Seam sind nicht spezifiziert. Eine generelle Zustellgarantie gibt es nicht.
- **Rekursion und Lernen.** Drei gekoppelte Pfade sind kein unbegrenzt wachsender Loop Graph. Ein eigener Loop für verantwortliches Beenden ist möglich, aber nicht automatisch erzeugt. Learning modelliert die Übernahme einer Methode und die Mitteilung. Dass der ursprüngliche Loop die Änderung dauerhaft verwendet und dadurch besser wird, ist nicht nachgewiesen.
- **Fortschritt.** Jeder modellierte Zustand hat einen möglichen Weg zum Ende. Die Umwelt darf trotzdem schweigen oder immer neue Informationen liefern. Auch eine als neu bezeichnete Bewertung kann inhaltlich unverändert sein.

## Zwei Prüfungen nach den Korrekturen

1. **Vom fachlichen Vertrag zum einzelnen Zustand.** [[code/loop/tests/coverage.py|Die Abnahmeprüfung]] kombiniert die separate Übergangsreferenz mit den Voraussetzungen jedes erreichbaren Kernzustands. Von 1.611 möglichen Zuordnungen sind 1.339 erlaubt und 272 gesperrt. Kein Widerspruch in diesem Umfang. Die Flowcharts prüfen zusätzlich die gerenderten Pfeile und Texte aller 80 Routen.
2. **Von den Folgen zurück zu den Voraussetzungen.** Übernahme rückwärts bis zu Act verfolgt, Besitzerwechsel in allen 11 Stages, Zustellung in fünf nicht abgeschlossenen Zuständen und alle neun Wirkungspaare geprüft. Im gekoppelten Szenario müssen die Parents den Bericht vor der Bestätigung wahrnehmen. Das Entfernen dieser Bedingung oder der Kapazitätsgrenze liefert jeweils ein Gegenbeispiel. Keine weitere Regel war für diese Fälle nötig.

Die beiden Prüfungen verwenden dieselben Zustandsgraphen, aber andere Fragen und Prüfverfahren. Das ist das Abbruchkriterium für diesen Umfang. Es ist kein Beweis, dass jede mögliche Anforderung bekannt ist.
