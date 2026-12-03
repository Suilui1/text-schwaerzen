# Text schwärzen Plus 2.10.66

## Die Gerätetests im Bau waren unsichtbar — jetzt zählen sie

Seit mindestens vier Fassungen lief ein Android-Test im Bau **fehl**, ohne daß es jemand sah:
Der Schritt hatte »Fehler erlauben«, damit ein nicht startender Emulator den Bau nicht rot
macht. Dadurch blieb auch ein echter Fehlschlag unsichtbar.

**Gefunden und behoben:**

- Der Test **»Vorschau trifft die Marke«** scheiterte seit mindestens 2.10.50. Ursache war der
  **Test selbst**: er übergab das Rechteck des ganzen Bildes statt das der Marke. Die App rechnet
  richtig. Der Test rechnet jetzt genauso wie die App.
- Der Test der Werkzeugleiste erwartete »Farbe« in der Leiste. Seit »Farbe« im
  Markieren-Dialog sitzt, gehört sie dorthin — der Test prüft jetzt beides: die sechs Werkzeuge
  der Leiste und die Farbwahl im Dialog.
- Der Bau wertet den Testbericht jetzt aus: **kein Bericht** (Emulator startet nicht) = nur
  Warnung, **Bericht mit Fehlschlägen** = Baufehler.

Am Programm selbst ändert sich nichts.
