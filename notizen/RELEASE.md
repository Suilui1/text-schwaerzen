# Text schwärzen Plus 2.10.73

## Rückgängig und Alles löschen arbeiten wieder verläßlich

Wurde eine Markierung entfernt, verschwanden die übrigen Markierungen **vom Bildschirm**,
blieben aber im Dokument. Wer danach speicherte, bekam ein anderes Bild als das, was zu
sehen war. Jetzt bleibt die Anzeige bei dem, was gespeichert wird.

## Fehlende Datei wird klar gemeldet

Ein Aufruf auf der Befehlszeile mit einer nicht vorhandenen Datei endete bisher mit einer
Fehlermeldung aus dem Innern des Programms — unter Linux als langer Ablaufbericht, unter
Windows als Dialog, der auf einen Klick wartete. Jetzt steht dort **eine** Zeile:

    Fehler: Datei nicht gefunden: /pfad/zur/datei

und das Programm endet mit der Rückgabe 2. Damit läßt es sich auch in Skripten verwenden,
ohne daß jemand einen Dialog wegklicken muß.

## Unverändert

Texterkennung (Apple Vision auf dem Mac, Tesseract auf Windows und Linux), das Werkzeug
»Schwärzen« mit fester schwarzer Füllung, der Selbsttest als Knopf und über `--selbsttest`,
sowie die Paketquelle für Ubuntu (`apt update && apt upgrade`).

## Nicht geprüft

- Android: nicht auf einem echten Gerät (nur Emulator).
- Der Intel-MacBook wird nachgezogen, sobald er wieder läuft.
