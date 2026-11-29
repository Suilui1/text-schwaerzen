package de.juliusk.textschwaerzen

import android.graphics.Bitmap

/**
 * Mißt, ob eine Schwärzung wirklich greift.
 *
 * Anlaß (29.11.2026): Julius meldete „verwischen geht nicht". Die Prüfungen dieses Projekts
 * sahen nur, ob die App LÄUFT — kein Test hat je ein Ergebnisbild angesehen. Dadurch kam
 * eine Fassung heraus, in der zwischen den Wort-Kästen Lücken und einzelne Buchstaben
 * stehenblieben.
 *
 * Diese Messung schaut je erkanntem Wort nach, wie viele Pixel im Kasten noch HELL sind
 * (lesbar). Weiß auf schwarzer Schrift wäre ebenso ein Befund: der Kasten soll durchgehend
 * dunkel sein.
 */
object Schwaeerzung {

    /** Anteil heller Pixel in einem Kasten (0.0 = alles schwarz, 1.0 = alles hell). */
    fun hellerAnteil(vorher: Bitmap, nachher: Bitmap, wort: Erkennung.Wort): Double {
        val links = wort.links.coerceAtLeast(0)
        val oben = wort.oben.coerceAtLeast(0)
        val rechts = wort.rechts.coerceAtMost(minOf(vorher.width, nachher.width) - 1)
        val unten = wort.unten.coerceAtMost(minOf(vorher.height, nachher.height) - 1)
        if (rechts <= links || unten <= oben) return 0.0
        var hell = 0
        var gesamt = 0
        var y = oben
        while (y <= unten) {
            var x = links
            while (x <= rechts) {
                val p = nachher.getPixel(x, y)
                val r = (p shr 16) and 0xFF
                val g = (p shr 8) and 0xFF
                val b = p and 0xFF
                val helligkeit = (r * 299 + g * 587 + b * 114) / 1000
                if (helligkeit > 128) hell++
                gesamt++
                x++
            }
            y++
        }
        return if (gesamt == 0) 0.0 else hell.toDouble() / gesamt
    }

    /** Kurzbericht für den Selbsttest: wie viele Wörter sind noch lesbar? */
    fun messen(vorher: Bitmap, nachher: Bitmap, woerter: List<Erkennung.Wort>): String {
        if (woerter.isEmpty()) return "Schwärzung: keine Wörter zu messen"
        var lesbar = 0
        var geprueft = 0
        for (wort in woerter) {
            val anteil = hellerAnteil(vorher, nachher, wort)
            geprueft++
            if (anteil > 0.20) lesbar++
        }
        return "Schwärzung: " + geprueft + " Wörter gemessen, " + lesbar + " noch lesbar" +
            (if (lesbar == 0) " — in Ordnung" else " — NICHT in Ordnung")
    }

    /**
     * Mißt das Werkzeug „Verwischen" (29.11.2026).
     *
     * Julius: „verwischen geht nicht". Ein Weichzeichner mit zu kleinem Radius macht Text
     * NICHT unleserlich. Diese Messung zeichnet Text auf ein Bild, verwischt den Bereich und
     * vergleicht den Kontrast (hellster minus dunkelster Pixel) vorher und nachher. Bleibt
     * der Kontrast hoch, sind die Zeichen noch da.
     */
    fun verwischenMessen(): String {
        val breite = 600
        val hoehe = 160
        val bild = Bitmap.createBitmap(breite, hoehe, Bitmap.Config.ARGB_8888)
        val stift = android.graphics.Canvas(bild)
        stift.drawColor(android.graphics.Color.WHITE)
        val maler = android.graphics.Paint().apply {
            color = android.graphics.Color.BLACK
            textSize = 64f
            isAntiAlias = true
        }
        stift.drawText("GEHEIM 12345", 20f, 100f, maler)
        val vorher = kontrast(bild, 20, 40, 560, 120)
        val form = Formen.Form("verwischen", 20f, 40f, 560f, 120f)
        Formen.zeichne(bild, listOf(form))
        val nachher = kontrast(bild, 20, 40, 560, 120)
        val urteil = if (nachher <= 40) "in Ordnung" else "ZEICHEN NOCH LESBAR"
        return "Verwischen: Kontrast " + vorher + " → " + nachher + " — " + urteil
    }

    /** Kontrast (hellster minus dunkelster Pixel) in einem Ausschnitt. */
    private fun kontrast(bild: Bitmap, links: Int, oben: Int, rechts: Int, unten: Int): Int {
        var hell = 0
        var dunkel = 255
        var y = oben.coerceAtLeast(0)
        while (y <= unten.coerceAtMost(bild.height - 1)) {
            var x = links.coerceAtLeast(0)
            while (x <= rechts.coerceAtMost(bild.width - 1)) {
                val p = bild.getPixel(x, y)
                val r = (p shr 16) and 0xFF
                val g = (p shr 8) and 0xFF
                val b = p and 0xFF
                val h = (r * 299 + g * 587 + b * 114) / 1000
                if (h > hell) hell = h
                if (h < dunkel) dunkel = h
                x++
            }
            y++
        }
        return hell - dunkel
    }
}
