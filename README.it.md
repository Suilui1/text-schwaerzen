# Text schwärzen Plus

[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · Italiano · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)

Oscura il **testo** in immagini, PDF e file di testo — su Windows, Linux, macOS e Android.
Tutto avviene sul dispositivo: nessuna rete, nessun account, nulla viene inviato.
Il nome dice cosa fa: si oscura il *testo* nell'immagine, non l'immagine.

![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)

## Scaricare

| Sistema | File |
|---|---|
| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (installer: menu Start, collegamento, disinstallazione) o `.zip` senza installazione |
| macOS | `.pkg` (installa «Text schwärzen Plus.app»), `.dmg` o `-macos-rechner.zip` |
| Linux | `.deb`, `.tar.gz` o `-linux-installer.tar.gz` (usa il Python di sistema) |
| Android | `.apk` — non su Play Store; il dispositivo chiede il permesso una volta |

**Tutte le versioni:** https://github.com/Suilui1/text-schwaerzen-plus/releases/latest — ogni file nasce da un solo percorso di compilazione per i quattro sistemi.

## Cosa sa fare

- **Mirato automaticamente:** indirizzi, telefoni, IBAN, chiavi, intestazioni, formule di saluto, nomi, codici e numeri cliente
- **Tutto:** ogni riga di testo riconosciuta
- **Scelta delle parole:** le parole riconosciute come elenco con caselle; quelle spuntate vengono oscurate — al loro posto esatto nell'immagine, su tutte le pagine del PDF
- **Segnare a mano:** riquadro, evidenzia, sottolinea, barrato, linea, freccia, ellisse, testo, timbro, sfocatura — colore e spessore scelti, oggetti spostabili e ruotabili con una maniglia
- **Cerca nel PDF:** trova una parola su **tutte** le pagine e oscura ogni occorrenza
- **Leggere e cercare file di testo:** finestra propria, occorrenze segnate e contate
- **Otto lingue** nell'interfaccia (de, en, fr, es, it, pt, ja, zh)

## Perché con i PDF è sicuro

Dipingere riquadri sopra il testo sembra a posto, ma il testo resta sotto e si può selezionare e copiare. Questa applicazione riscrive ogni pagina come immagine. Il risultato non è più ricercabile — è il prezzo della sicurezza, ed è voluto.

## Limiti, detti apertamente

- Un controllo del risultato resta necessario: i nomi senza indirizzo o numero non vengono riconosciuti con certezza.
- La versione Android non ha ancora tutti gli strumenti della versione desktop.
- La versione macOS non è firmata né notarizzata (nessun account sviluppatore) — clic destro → Apri al primo avvio.

## Compilare e provare

```
pip install pillow pymupdf pytesseract
# più Tesseract con il file di lingua tedesco (deu.traineddata)
```
I pacchetti Windows e Linux contengono Tesseract; non c'è nulla da installare.
Un solo percorso di compilazione per i quattro sistemi: `.github/workflows/bauen.yml`.

## Come è stato provato

Ogni controllo si nomina e fallisce a voce alta — nessuno stampa soltanto.
- Desktop (macOS, Windows 10, Ubuntu 26.04): dodici serie verdi — ogni pulsante, ogni dialogo, ricerca PDF su tutte le pagine, visore di testo con ricerca, otto lingue, rotazione a 100/25/8/7 %, serie di colori, risultati identici byte per byte e pixel per pixel.
- Android: cinque test strumentati (UIAutomator) su un emulatore — finestra iniziale e menu, sei serie di colori, le otto lingue, i sette strumenti, disegno, annulla e fine.

## Codice e licenza

Codice: https://github.com/Suilui1/text-schwaerzen-plus · Licenza: vedi [LICENSE](LICENSE) · Risposte: [issues](https://github.com/Suilui1/text-schwaerzen-plus/issues)
