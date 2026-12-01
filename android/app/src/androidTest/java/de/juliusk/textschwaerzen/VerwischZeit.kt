package de.juliusk.textschwaerzen

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/**
 * Zeit und Wirkung des Verwischens auf einem FOTO (4000 × 3000) — das ist Julius' Fall.
 *
 * Anlaß 1.12.2026: »auch hier verwischen auswahl nicht sichtbar« (Bild aus einem Auto).
 * Verdacht: der starke Weichzeichner rechnete über zu viele Punkte und brauchte Sekunden.
 */
@RunWith(AndroidJUnit4::class)
class VerwischZeit {

    @Test
    fun fotoVerwischenSchnellUndWirksam() {
        val bild = Bitmap.createBitmap(4000, 3000, Bitmap.Config.ARGB_8888)
        val stift = Canvas(bild)
        stift.drawColor(Color.WHITE)
        val maler = Paint().apply { color = Color.BLACK; textSize = 120f; isAntiAlias = true }
        for (i in 0 until 12) {
            stift.drawText("GEHEIM 12345 Zeile $i", 200f, 400f + i * 180f, maler)
        }
        fun kontrast(): Int {
            var hell = 0
            var dunkel = 255
            var y = 600
            while (y < 2400) {
                var x = 400
                while (x < 3600) {
                    val p = bild.getPixel(x, y)
                    val g = (Color.red(p) * 299 + Color.green(p) * 587 + Color.blue(p) * 114) / 1000
                    if (g > hell) hell = g
                    if (g < dunkel) dunkel = g
                    x += 17
                }
                y += 17
            }
            return hell - dunkel
        }
        val vorher = kontrast()
        val start = System.currentTimeMillis()
        Formen.zeichne(bild, listOf(Form("verwischen", 0.05f, 0.10f, 0.90f, 0.80f)))
        val dauer = System.currentTimeMillis() - start
        val nachher = kontrast()
        println("Foto 4000x3000: Kontrast $vorher → $nachher, Dauer $dauer ms")
        assertTrue("Verwischen zu langsam: $dauer ms", dauer < 1500)
        assertTrue("Verwischen ohne Wirkung: $nachher", nachher < vorher / 2)
    }
}
