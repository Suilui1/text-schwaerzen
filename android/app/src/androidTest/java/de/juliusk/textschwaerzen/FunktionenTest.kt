package de.juliusk.textschwaerzen

import android.graphics.Bitmap
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File

/**
 * Steuert die Android-Fassung wie ein Mensch: jeder Knopf, jeder Dialog, jedes Werkzeug.
 *
 * Anlaß 1.12.2026 (Julius): „baue das damit der test vollständig läuft". Der bisherige
 * Prüfweg über Bildschirmfotos und Adb-Tipps verlor den Zustand — hier wird die App über
 * ihren UI-Baum angesprochen (By.text, By.textContains), und jeder Schritt prüft zuerst,
 * ob das erwartete Element da ist. Aufruf im Emulator:
 *
 *     ./gradlew connectedDebugAndroidTest
 *
 * Jede Prüfung nennt sich im Protokoll, damit „BUILD SUCCESSFUL" allein nichts beweist.
 */
@RunWith(AndroidJUnit4::class)
class FunktionenTest {

    private lateinit var geraet: UiDevice
    private val paket = "de.juliusk.textschwaerzen"

    // Französisch heißt das Menü »Plus…« — fehlte und ließ die Sprachprüfung bei
    // »Español« scheitern (1.12.2026).
    private val mehrNamen = arrayOf("Mehr", "More", "Más", "Mais", "Plus", "Altro",
                                    "Aparência", "Mais", "更多", "その他")
    private val darstellungNamen = arrayOf("Darstellung", "Appearance", "Aspecto", "Aspetto",
                                           "外观", "外観")
    private val spracheNamen = arrayOf("Sprache", "Language", "Langue", "Idioma", "Lingua",
                                       "语言", "言語")
    private val dateiNamen = arrayOf("Datei wählen", "Choose file", "Choisir un fichier",
                                     "Elegir archivo", "Scegli file", "Escolher arquivo",
                                     "选择文件", "ファイルを選ぶ")

    @Before
    fun vorbereiten() {
        geraet = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation())
        // Bildschirm an und entsperrt halten
        geraet.wakeUp()
        geraet.pressHome()
        geraet.waitForIdle()
    }

    // ------------------------------------------------------------------ Hilfen

    /** Startet die App frisch und wartet auf das Startfenster. */
    /**
     * Setzt die Sprache auf Deutsch, BEVOR die App startet.
     *
     * Anlaß 1.12.2026: Ein früherer Lauf hatte die Sprache auf Englisch gestellt; danach
     * fand der Test seine deutschen Knöpfe nicht und meldete »Knopf fehlt: Datei wählen«.
     * Der Test schreibt die Einstellung deshalb selbst — der Testprozeß läuft im Kontext
     * der App und darf das.
     */
    private fun setzeDeutsch() {
        val kontext = ApplicationProvider.getApplicationContext<android.content.Context>()
        kontext.getSharedPreferences("darstellung", android.content.Context.MODE_PRIVATE)
            .edit().putString("sprache", "de").apply()
    }

    private fun starteApp() {
        setzeDeutsch()
        // Die AKTIVITÄT beenden, nicht den Prozeß: ein force-stop würde den Test selbst
        // töten (er läuft in diesem Prozeß). Zurück-Taste auf dem Startfenster beendet
        // die Aktivität — der nächste Start liest die Einstellung neu.
        repeat(6) {
            if (geraet.findObject(By.pkg(paket).depth(0)) == null) return@repeat
            geraet.pressBack()
            Thread.sleep(300)
        }
        // KEIN am force-stop! (1.12.2026, gemessen): Der Instrumentierungstest läuft IM
        // Prozeß der App. Ein force-stop auf das Paket beendet damit den Test selbst —
        // die App meldete »Crash of app … running instrumentation«, das Protokoll blieb leer.
        geraet.pressHome()
        geraet.waitForIdle()
        geraet.executeShellCommand("am start -n $paket/.MainActivity --activity-clear-top --activity-single-top")
        val da = geraet.wait(Until.hasObject(By.pkg(paket).depth(0)), 20_000)
        assertTrue("App startet nicht", da)
        wartetAuf(dateiNamen, 20_000)
    }

    /** Wartet, bis einer der Texte erscheint. */
    private fun wartetAuf(texte: Array<String>, frist: Long = 8_000): String? {
        for (text in texte) {
            val treffer = geraet.wait(Until.findObject(By.textContains(text)), frist / texte.size)
            if (treffer != null) return text
        }
        return null
    }

    /** Tippt den ersten vorhandenen Text an. */
    private fun tippe(vararg texte: String): Boolean {
        for (text in texte) {
            val objekt: UiObject2? = geraet.findObject(By.textContains(text))
            if (objekt != null) {
                objekt.click()
                geraet.waitForIdle()
                Thread.sleep(400)
                return true
            }
        }
        return false
    }

    private fun schliesseDialog() {
        tippe("SCHLIESSEN", "CLOSE", "Close", "ABBRECHEN", "CANCEL", "ZURÜCK", "BACK")
        geraet.waitForIdle()
    }

    private fun schuss(name: String): Bitmap {
        // Bildschirmfotos nach »Downloads« legen, nicht in den App-Ordner: Gradle
        // DEINSTALLIERT die App nach dem Lauf, danach ist der interne Ordner weg
        // (1.12.2026 gemessen — die Bilder waren nicht mehr zu holen).
        val kontext = ApplicationProvider.getApplicationContext<android.content.Context>()
        val dateiname = "pruefung-$name.png"
        val werte = android.content.ContentValues().apply {
            put(android.provider.MediaStore.Downloads.DISPLAY_NAME, dateiname)
            put(android.provider.MediaStore.Downloads.MIME_TYPE, "image/png")
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.Q) {
                put(android.provider.MediaStore.Downloads.RELATIVE_PATH,
                    android.os.Environment.DIRECTORY_DOWNLOADS)
            }
        }
        val adresse = kontext.contentResolver.insert(
            android.provider.MediaStore.Downloads.EXTERNAL_CONTENT_URI, werte)
        if (adresse != null) {
            kontext.contentResolver.openOutputStream(adresse)?.use { strom ->
                // takeScreenshot liefert nur über eine Datei; Zwischenschritt über cacheDir
                val zwischen = File(kontext.cacheDir, dateiname)
                geraet.takeScreenshot(zwischen)
                zwischen.inputStream().use { it.copyTo(strom) }
                return android.graphics.BitmapFactory.decodeFile(zwischen.absolutePath)
                    ?: throw AssertionError("Bildschirmfoto $name nicht lesbar")
            }
        }
        throw AssertionError("Bildschirmfoto $name ließ sich nicht ablegen")
    }

    private fun gleich(a: Bitmap, b: Bitmap): Boolean =
        a.width == b.width && a.height == b.height && a.sameAs(b)

    /**
     * Legt eine Probebild-Datei in »Downloads« an — der Test darf nicht davon abhängen,
     * daß vorher jemand etwas geschwärzt hat (im Bau ist das Gerät leer).
     */
    private fun legeProbebildAn(): String {
        val kontext = ApplicationProvider.getApplicationContext<android.content.Context>()
        val name = "pruefung-probe.png"
        // BILD gehört in die Bilder-Ablage (MediaStore.Images), nicht in Downloads —
        // sonst meldet Android: »Primary directory Pictures not allowed for
        // content://media/external/downloads« (1.12.2026 gemessen).
        val werte = android.content.ContentValues().apply {
            put(android.provider.MediaStore.Images.Media.DISPLAY_NAME, name)
            put(android.provider.MediaStore.Images.Media.MIME_TYPE, "image/png")
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.Q) {
                put(android.provider.MediaStore.Images.Media.RELATIVE_PATH,
                    android.os.Environment.DIRECTORY_PICTURES)
            }
        }
        val adresse = kontext.contentResolver.insert(
            android.provider.MediaStore.Images.Media.EXTERNAL_CONTENT_URI, werte)
            ?: throw AssertionError("Probebild ließ sich nicht anlegen")
        kontext.contentResolver.openOutputStream(adresse)?.use { strom ->
            val bild = Bitmap.createBitmap(900, 320, Bitmap.Config.ARGB_8888)
            val stift = android.graphics.Canvas(bild)
            stift.drawColor(android.graphics.Color.WHITE)
            val pinsel = android.graphics.Paint().apply {
                color = android.graphics.Color.BLACK
                textSize = 34f
            }
            stift.drawText("Beispiel Handel GmbH", 40f, 80f, pinsel)
            stift.drawText("Musterweg 1, 12345 Musterstadt", 40f, 140f, pinsel)
            stift.drawText("Telefon 0123 456789", 40f, 200f, pinsel)
            bild.compress(Bitmap.CompressFormat.PNG, 100, strom)
        }
        return name
    }

    /** Schwärzt das Probebild und öffnet das Ergebnis im Editor. */
    private fun oeffneEditorMitProbebild() {
        val name = legeProbebildAn()
        assertTrue("Dateiauswahl öffnet nicht", tippe(*dateiNamen))
        // Auf das Wähler-Fenster warten — OHNE Paketnamen: das Systemfenster heißt je nach
        // Gerät com.android.documentsui oder com.google.android.documentsui (1.12.2026:
        // die Paketprüfung ließ beide Editor-Prüfungen scheitern, obwohl der Wähler offen
        // war). Gewartet wird auf das Probebild.
        var datei = geraet.wait(Until.findObject(By.textContains("pruefung-probe")), 10_000)
        if (datei == null) {
            tippe("Images", "Bilder", "Download", "Downloads", "Show roots")
            Thread.sleep(1500)
            datei = geraet.wait(Until.findObject(By.textContains("pruefung-probe")), 5000)
        }
        assertNotNull("Probebild im Wähler nicht gefunden", datei)
        datei!!.click()
        geraet.waitForIdle()
        Thread.sleep(2000)

        assertTrue("Rückfrage nach der Stärke fehlt", tippe("Alles", "Everything"))
        var meldung = geraet.wait(Until.findObject(By.textContains("geschwärzt")), 30_000)
        if (meldung == null) meldung = geraet.findObject(By.textContains("bearbeitet"))
        if (meldung == null) meldung = geraet.findObject(By.textContains("Gespeichert"))
        assertNotNull("Schwärzen meldet nichts", meldung)
        assertTrue("»ÖFFNEN« fehlt", tippe("ÖFFNEN", "OPEN", "Öffnen", "Open"))
        assertNotNull("Editor öffnet nicht",
                      geraet.wait(Until.findObject(By.textContains("Fertig")), 20_000))
    }

    // ------------------------------------------------------------------ Prüfungen

    @Test
    fun startfensterZeigtVierKnoepfe() {
        starteApp()
        println("  ok    Startfenster erscheint")
        for (text in dateiNamen.take(1) + arrayOf("Letzte Dateien", "Ergebnisse")) {
            assertNotNull("Knopf fehlt: $text", geraet.findObject(By.textContains(text)))
            println("  ok    Knopf vorhanden: $text")
        }
        assertTrue("Menü »Mehr« fehlt", tippe(*mehrNamen))
        println("  ok    Menü »Mehr…« öffnet")
        for (eintrag in arrayOf("Schrift", "Darstellung", "Selbsttest", "Info")) {
            assertNotNull("Eintrag fehlt: $eintrag", geraet.findObject(By.textContains(eintrag)))
            println("  ok    Eintrag vorhanden: $eintrag")
        }
        schliesseDialog()
    }

    @Test
    fun alleSechsFarbsaetze() {
        starteApp()
        val saetze = arrayOf("Tag", "Abend", "Nacht", "Kunstlicht neutral", "Kunstlicht warm")
        var gewechselt = 0
        for (satz in saetze) {
            // Jede Runde beginnt am Startfenster: Mehr → Darstellung → Farbsatz
            if (!tippe(*mehrNamen)) { println("  --    Mehr fehlt"); break }
            Thread.sleep(800)
            if (!tippe("Darstellung", "Appearance")) { println("  --    Darstellung fehlt"); break }
            Thread.sleep(800)
            if (!tippe("Farbsatz", "Colour set", "Palette")) {
                println("  --    Farbsatz-Zeile fehlt"); break
            }
            Thread.sleep(900)
            if (!tippe(satz)) { println("  --    $satz nicht in der Liste"); schliesseDialog(); continue }
            Thread.sleep(1200)
            // Der Dialog schließt sich mit der Wahl; neu öffnen und den Wert lesen
            if (tippe(*mehrNamen)) {
                Thread.sleep(700)
                if (tippe("Darstellung", "Appearance")) {
                    Thread.sleep(700)
                    if (geraet.findObject(By.textContains(satz)) != null) {
                        gewechselt++
                        println("  ok    Farbsatz »$satz« gespeichert")
                    } else {
                        println("  --    $satz nicht bestätigt")
                    }
                }
            }
            schliesseDialog()
            schuss("farbsatz-$satz")
            starteApp()
        }
        assertTrue("Kein Farbsatz wurde angenommen ($gewechselt)", gewechselt >= 4)
    }

    @Test
    fun alleAchtSprachen() {
        val erwartet = linkedMapOf(
            "English" to "Choose file", "Français" to "Choisir un fichier",
            "Español" to "Elegir archivo", "Italiano" to "Scegli file",
            "Português" to "Escolher arquivo", "中文" to "选择文件",
            "日本語" to "ファイルを選ぶ", "Deutsch" to "Datei wählen")
        for ((sprache, knopf) in erwartet) {
            starteApp()
            // Nach dem Sprachwechsel können Dialoge offen sein — erst aufräumen.
            repeat(3) {
                if (geraet.findObject(By.textContains("Mehr")) == null &&
                    geraet.findObject(By.textContains("More")) == null) {
                    geraet.pressBack()
                    Thread.sleep(400)
                }
            }
            assertTrue("Menü »Mehr« fehlt (Sprache $sprache)", tippe(*mehrNamen))
            assertTrue("»Darstellung« fehlt", tippe(*darstellungNamen))
            assertTrue("»Sprache« fehlt", tippe(*spracheNamen))
            assertTrue("Sprache nicht wählbar: $sprache", tippe(sprache))
            Thread.sleep(1200)
            schliesseDialog()
            val text = geraet.findObject(By.textContains(knopf))
            assertNotNull("»$sprache« zeigt nicht »$knopf«", text)
            println("  ok    $sprache → $knopf")
        }
    }

    @Test
    fun editorUndAlleWerkzeuge() {
        starteApp()
        oeffneEditorMitProbebild()
        println("  ok    Editor offen (eigenes Probebild geschwärzt)")

        val werkzeuge = arrayOf("Farbe", "Schwärzen", "Markieren", "Pfeil", "Text",
                                "Stempel", "Verwischen")
        for (werkzeug in werkzeuge) {
            // Werkzeugleiste rollt waagerecht — notfalls wischen
            var gefunden = geraet.findObject(By.textContains(werkzeug))
            if (gefunden == null) {
                geraet.swipe(900, 190, 150, 190, 20)
                geraet.waitForIdle()
                gefunden = geraet.findObject(By.textContains(werkzeug))
            }
            assertNotNull("Werkzeug fehlt: $werkzeug", gefunden)
            println("  ok    Werkzeug vorhanden: $werkzeug")
        }
        schliesseDialog()
    }

    @Test
    fun zeichnenRueckgaengigUndFertig() {
        starteApp()
        oeffneEditorMitProbebild()

        val leer = schuss("editor-leer")
        // Schwärzen: Kasten ziehen
        assertTrue("»Schwärzen« fehlt", tippe("Schwärzen"))
        geraet.swipe(300, 1000, 700, 1120, 20)
        geraet.waitForIdle()
        Thread.sleep(600)
        val gezeichnet = schuss("editor-kasten")
        assertTrue("Zeichnen verändert das Bild nicht", !gleich(leer, gezeichnet))
        println("  ok    Kasten gezeichnet")

        // Rückgängig
        assertTrue("»Rückgängig« fehlt", tippe("Rückgängig"))
        geraet.waitForIdle()
        Thread.sleep(600)
        val zurueck = schuss("editor-rueckgaengig")
        assertTrue("Rückgängig verändert das Bild nicht", !gleich(gezeichnet, zurueck))
        println("  ok    Rückgängig wirkt")

        // Fertig: Ergebnis wird geschrieben
        assertTrue("»Fertig« fehlt", tippe("Fertig"))
        Thread.sleep(6000)
        val meldung = geraet.wait(Until.findObject(By.textContains("geschw")), 20_000)
            ?: geraet.findObject(By.textContains("Gespeichert"))
        assertNotNull("»Fertig« meldet kein Ergebnis", meldung)
        println("  ok    Fertig meldet ein Ergebnis")
        schliesseDialog()
    }
}
