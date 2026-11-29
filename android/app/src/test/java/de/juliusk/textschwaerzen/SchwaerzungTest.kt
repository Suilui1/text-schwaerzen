package de.juliusk.textschwaerzen

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Prüft, ob der Schwärzungskasten eine Zeile WIRKLICH ganz abdeckt.
 *
 * Anlaß (29.11.2026): Julius meldete „verwischen geht nicht". Die App zeichnete je WORT
 * einen Kasten; dadurch blieben die Zwischenräume weiß, und ein Buchstabe am Wortrand war
 * im Ergebnis noch lesbar. KEINE Prüfung hatte je den Kasten selbst gemessen — nur Build,
 * Lint, Oberfläche und Sprachen. Dieser Test schließt die Lücke.
 *
 * Er prüft die Rechnung, nicht das Bild: der Kasten einer Zeile muß vom linken Rand des
 * ersten Worts bis zum rechten Rand des letzten Worts reichen (also die Lücken einschließen)
 * und ringsum den Rand haben.
 */
class SchwaerzungTest {

    private fun wort(text: String, links: Int, oben: Int, rechts: Int, unten: Int) =
        Erkennung.Wort(text, links, oben, rechts, unten)

    @Test
    fun eineZeileAusZweiWoerternDecktDieLueckeAb() {
        // „Max" von x=40..120, „Mustermann" von x=160..400 — dazwischen 40 px Lücke.
        val zeile = listOf(wort("Max", 40, 100, 120, 140),
                           wort("Mustermann", 160, 102, 400, 142))
        val rahmen = zeilenRahmen(zeile)!!
        val rand = randFuer(42)
        assertTrue("links zu weit rechts: ${rahmen.links}", rahmen.links <= 40 - rand)
        assertTrue("rechts zu weit links: ${rahmen.rechts}", rahmen.rechts >= 400 + rand)
        // Die Lücke zwischen den Wörtern liegt IM Kasten.
        assertTrue("Lücke nicht abgedeckt", rahmen.links < 120 && rahmen.rechts > 160)
    }

    @Test
    fun derKastenHatUeberallEinenRand() {
        val zeile = listOf(wort("Hauptstrasse", 30, 200, 380, 250))
        val rahmen = zeilenRahmen(zeile)!!
        val rand = randFuer(50)
        assertEquals(30 - rand, rahmen.links)
        assertEquals(200 - rand, rahmen.oben)
        assertEquals(380 + rand, rahmen.rechts)
        assertEquals(250 + rand, rahmen.unten)
    }

    @Test
    fun derRandIstMindestensVierPixel() {
        // Sehr kleine Schrift: ein Sechstel von 12 px wäre 2 — der Rand bleibt trotzdem 4.
        assertEquals(4, randFuer(12))
        assertEquals(4, randFuer(23))
        assertEquals(10, randFuer(60))
    }

    @Test
    fun eineLeereZeileErgibtKeinenKasten() {
        assertNull(zeilenRahmen(emptyList()))
    }

    @Test
    fun woerterInBeliebigerReihenfolgeErgebenDenselbenKasten() {
        val a = wort("A", 100, 10, 140, 40)
        val b = wort("B", 300, 10, 360, 40)
        assertEquals(zeilenRahmen(listOf(a, b)), zeilenRahmen(listOf(b, a)))
    }
}
