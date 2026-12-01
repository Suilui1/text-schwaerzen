package de.juliusk.textschwaerzen

import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Sucht Ersatzschreibweisen in ANGEZEIGTEN deutschen Texten.
 *
 * Anlaß 1.12.2026 (Julius, mit Bildschirmfotos): Die Android-Fassung zeigte »Text
 * geschwaerzt«, »5 Zeilen, 4 geschwaerzt« und »Woerter erkannt« — statt »geschwärzt«
 * und »Wörter«. Die Texte standen fest im Code, nicht in der Sprachtabelle, deshalb
 * fand sie keine Übersetzungsprüfung.
 *
 * Geprüft wird die deutsche Tafel und der deutsche Quelltext von MainActivity und
 * MarkierActivity: Wörter wie »schwaerz«, »Woerter«, »groess« sind dort ein Fehler.
 * Bezeichner (Variablen, Dateinamen) bleiben unangetastet — der Test sieht nur
 * Zeichenketten.
 */
class RechtschreibungTest {

    // Nur ANGEZEIGTE Sätze: Bezeichner wie der Werkzeugschlüssel "schwaerzen" oder der
    // Protokollname "Textschwaerzen" sind richtig und dürfen nicht gemeldet werden.
    // Regel: ein Text ohne Leerzeichen ist ein Bezeichner, kein Satz.
    private val verdacht = listOf("schwaerz", "Woerter", "groesser", "Geschwaerzt")

    private fun zeichenketten(inhalt: String): List<String> =
        Regex("\"([^\"\\\\]*(?:\\\\.[^\"\\\\]*)*)\"").findAll(inhalt).map { it.groupValues[1] }.toList()

    @Test
    fun deutscheTafelOhneErsatzschreibweise() {
        val treffer = mutableListOf<String>()
        for (text in Texte.texteJeSprache()["de"].orEmpty().values) {
            for wort in verdacht {
                if (text.contains(wort, ignoreCase = false)) treffer += text
            }
        }
        assertTrue("Ersatzschreibweise in der deutschen Tafel: $treffer", treffer.isEmpty())
    }

    @Test
    fun quelltexteOhneErsatzschreibweise() {
        // Die Prüfung läuft in der Bauumgebung: dort liegt der Quelltext neben dem Test.
        val dateien = listOf("src/main/java/de/juliusk/textschwaerzen/MainActivity.kt",
                             "src/main/java/de/juliusk/textschwaerzen/MarkierActivity.kt",
                             "src/main/java/de/juliusk/textschwaerzen/BereichActivity.kt")
        val treffer = mutableListOf<String>()
        for (name in dateien) {
            val datei = java.io.File(name)
            if (!datei.exists()) continue
            for (text in zeichenketten(datei.readText())) {
                if (!text.contains(' ')) continue          // Bezeichner, kein Anzeigetext
                for (wort in verdacht) {
                    if (text.contains(wort)) treffer += "$name: $text"
                }
            }
        }
        assertTrue("Ersatzschreibweise im Quelltext: $treffer", treffer.isEmpty())
    }
}
