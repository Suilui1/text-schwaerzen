package de.juliusk.textschwaerzen

import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Sucht Ersatzschreibweisen in angezeigten deutschen Texten.
 *
 * Anlaß 1.12.2026 (Julius, mit Bildschirmfotos): Android zeigte »Text geschwaerzt«,
 * »5 Zeilen, 4 geschwaerzt« und »Woerter erkannt« statt »geschwärzt« und »Wörter«.
 * Die Texte standen fest im Code, nicht in der Sprachtabelle — deshalb fand sie keine
 * Übersetzungsprüfung.
 *
 * Gesucht werden ganze Wendungen, keine Wortstämme: der Werkzeugschlüssel »schwaerzen«
 * und der Protokollname »Textschwaerzen« sind richtig und sollen nicht gemeldet werden.
 */
class RechtschreibungTest {

    private val verdacht = listOf("geschwaerzt", "Geschwaerzt", "Woerter erkannt",
                                  "groesseres", "Zeilen, 4 geschwaerzt")

    private val quelltexte = listOf(
        "src/main/java/de/juliusk/textschwaerzen/MainActivity.kt",
        "src/main/java/de/juliusk/textschwaerzen/MarkierActivity.kt",
        "src/main/java/de/juliusk/textschwaerzen/BereichActivity.kt",
        "src/main/java/de/juliusk/textschwaerzen/Texte.kt")

    @Test
    fun deutscheTafelOhneErsatzschreibweise() {
        val treffer = mutableListOf<String>()
        for (text in Texte.texteJeSprache()["de"].orEmpty().values) {
            for (wort in verdacht) {
                if (text.contains(wort)) treffer.add(text)
            }
        }
        assertTrue("Ersatzschreibweise in der deutschen Tafel: $treffer", treffer.isEmpty())
    }

    // Der QUELLTEXT wird in tests/pruefe_android_texte.py geprüft (Python kann
    // Zeichenketten sauber von Kommentaren trennen; in Kotlin wäre das ein eigener Parser).
}
