package de.juliusk.textschwaerzen

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.provider.MediaStore
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File

/**
 * Prüft die VORSCHAU-Zeichnung so, wie die Ansicht sie aufruft: Anzeige-Rechteck kleiner
 * als das Bild, Marke in Bildkoordinaten. Vorher lag das Verwischen woanders als der Rahmen.
 */
@RunWith(AndroidJUnit4::class)
class VorschauFoto {

    @Test
    fun vorschauTrifftDieMarke() {
        // Bild 4000 x 3000, Anzeige nur 1000 x 750 (wie auf dem Gerät bei einer großen Foto)
        val bild = Bitmap.createBitmap(4000, 3000, Bitmap.Config.ARGB_8888)
        val stift = Canvas(bild)
        stift.drawColor(Color.WHITE)
        val maler = Paint().apply { color = Color.BLACK; textSize = 120f; isAntiAlias = true }
        for (i in 0 until 10) stift.drawText("GEHEIM 12345 Zeile $i", 400f, 600f + i * 220f, maler)

        val anzeige = Bitmap.createBitmap(1000, 750, Bitmap.Config.ARGB_8888)
        val leinwand = Canvas(anzeige)
        val z = RectF(0f, 100f, 1000f, 850f)          // Anzeige-Rechteck (beschnitten unten)
        z.bottom = 750f
        leinwand.drawBitmap(bild, null, z, null)
        val form = Form("verwischen", 0.10f, 0.20f, 0.60f, 0.40f)   // Marke im Bild
        // 3.12.2026 RICHTIGGESTELLT: Hier stand »z« — das Rechteck des GANZEN Bildes. Die
        // Funktion zeichnet die Verwischung aber in das Rechteck, das sie bekommt; mit »z«
        // wurde das ganze Bild verwischt. Die App übergibt das Marken-Rechteck
        // (MarkierActivity.kt: links/oben/rechts/unten aus z gerechnet) — der Test tut das
        // jetzt auch. Der Fehlschlag »Daneben ist das Bild unverändert (0)« war dieser
        // Testfehler, nicht die App; er bestand seit mindestens 2.10.50 unbemerkt.
        val marke = RectF(
            z.left + form.x0 * z.width(), z.top + form.y0 * z.height(),
            z.left + form.x1 * z.width(), z.top + form.y1 * z.height())
        Formen.verwischenZeichnen(
            leinwand, bild,
            form.x0 * bild.width, form.y0 * bild.height,
            form.x1 * bild.width, form.y1 * bild.height, marke)

        // Kontrast in der Anzeige: innerhalb der Marke muß er klein sein, daneben groß
        fun kontrastIn(x0: Int, y0: Int, x1: Int, y1: Int): Int {
            var hell = 0
            var dunkel = 255
            for (y in y0 until y1 step 5) for (x in x0 until x1 step 5) {
                val p = anzeige.getPixel(x, y)
                val g = (Color.red(p) * 299 + Color.green(p) * 587 + Color.blue(p) * 114) / 1000
                if (g > hell) hell = g
                if (g < dunkel) dunkel = g
            }
            return hell - dunkel
        }
        // Marke: x 0.10–0.60 der 4000 px = 400–2400 → in der Anzeige über z gemappt
        val links = (z.left + 0.10f * z.width()).toInt() + 20
        val rechts = (z.left + 0.60f * z.width()).toInt() - 20
        val oben = (z.top + 0.20f * z.height()).toInt() + 20
        val unten = (z.top + 0.40f * z.height()).toInt() - 20
        val drin = kontrastIn(links, oben, rechts, unten)
        val daneben = kontrastIn(links, minOf(unten + 60, 740), rechts, 749)
        println("Vorschau: Kontrast in der Marke $drin · daneben $daneben")
        assertTrue("In der Marke ist keine Verwischung zu sehen ($drin)", drin < 60)
        assertTrue("Daneben ist das Bild unverändert ($daneben)", daneben > 200)

        val kontext = ApplicationProvider.getApplicationContext<Context>()
        val datei = File(kontext.cacheDir, "vorschau.png")
        datei.outputStream().use { anzeige.compress(Bitmap.CompressFormat.PNG, 100, it) }
        val werte = android.content.ContentValues().apply {
            put(MediaStore.Downloads.DISPLAY_NAME, "vorschau-verwischen.png")
            put(MediaStore.Downloads.MIME_TYPE, "image/png")
            put(MediaStore.Downloads.RELATIVE_PATH, android.os.Environment.DIRECTORY_DOWNLOADS)
        }
        kontext.contentResolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, werte)?.let { u ->
            kontext.contentResolver.openOutputStream(u)?.use { ziel ->
                datei.inputStream().use { it.copyTo(ziel) }
            }
        }
    }
}
