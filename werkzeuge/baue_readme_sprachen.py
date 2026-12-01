#!/usr/bin/env python3
"""Schreibt die README in acht Sprachen.

Anlaß 1.12.2026: Julius — »es fehlt mehrsprachiger text auf git«. Die App spricht acht
Sprachen, das Repository sprach eine. Auf GitHub liegt jetzt ENGLISCH als Standard
(der Leserkreis ist international), daneben sieben Übersetzungen. Jede Datei beginnt mit
einer Leiste, die auf alle acht verweist.

Die Zahlen (Fassung, Dateinamen) werden NICHT in den Text geschrieben, sondern auf
`/releases/latest` verwiesen — sonst veraltet die Seite bei jeder Fassung, und genau das
war der Fehler auf julius-k.de.
"""
from __future__ import annotations

import pathlib

HIER = pathlib.Path(__file__).resolve().parent.parent

SPRACHEN = [("en", "English"), ("de", "Deutsch"), ("fr", "Français"), ("es", "Español"),
            ("it", "Italiano"), ("pt", "Português"), ("ja", "日本語"), ("zh", "中文")]

BASIS = "https://github.com/Suilui1/text-schwaerzen-plus"

TEXTE = {
"en": dict(
titel="Text schwärzen Plus",
leiste="English · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Redacts **text** in images, PDFs and plain text files — on Windows, Linux, macOS and Android.",
      "Everything happens on the device: no network, no account, nothing is sent anywhere.",
      "The name says what it does: what gets redacted is the *text* inside the picture, not the picture."],
bild="![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)",
laden="## Download",
tabelle=["| System | File |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (installer: start menu, shortcut, uninstall) or `.zip` without installation |",
         "| macOS | `.pkg` (installs \"Text schwärzen Plus.app\"), `.dmg` or `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` or `-linux-installer.tar.gz` (uses the system's Python) |",
         "| Android | `.apk` — not in the Play Store; the device asks once for permission |"],
alle="**All versions:** " + BASIS + "/releases/latest — every file is built by one workflow for all four systems.",
kann="## What it can do",
punkte=["- **Targeted:** addresses, phone numbers, IBANs, keys, header lines, salutations, names, codes and customer numbers",
        "- **Everything:** every recognised line of text",
        "- **Word selection:** recognised words as a list with checkboxes; ticked words are redacted — at their exact spot in an image, on every page of a PDF",
        "- **Marking by hand:** box, highlight, underline, strike-through, line, arrow, ellipse, text, stamp, blur — colour and width selectable, objects movable and rotatable by a handle",
        "- **Search in a PDF:** finds a word on **all** pages and redacts every hit",
        "- **Viewing and searching text files:** its own window, hits marked and counted",
        "- **Eight languages** in the interface (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Why this is safe with PDFs",
pdftext="Painting boxes over text looks fine, but the text is still underneath and can be selected and copied. This app rewrites every page as an image. The result is no longer searchable — that is the price of safety, and it is intended.",
grenzen="## Limits, named openly",
grenzenliste=["- Always look at the result: names without an address or a number are not reliably detected.",
               "- The Android version does not yet have every tool of the desktop version.",
               "- The macOS build is neither signed nor notarised (no developer account) — right-click → Open on first start."],
bau="## Build and test",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# plus Tesseract with the German language file (deu.traineddata)", "```",
         "Windows and Linux packages ship Tesseract; nothing to install there.",
         "One build path for all four systems: `.github/workflows/bauen.yml`."],
tests="## How it was tested",
teststext=["Every check names itself and fails loudly — none of them just prints.",
           "- Desktop (macOS, Windows 10, Ubuntu 26.04): twelve suites, all green — every button, every dialog, PDF search across pages, text viewer with search, eight languages, rotation at 100/25/8/7 %, colour sets, byte- and pixel-identical results across systems.",
           "- Android: five instrumented tests (UIAutomator) on an emulator — start window and menu, six colour sets, all eight languages, all seven tools, drawing, undo and done."],
quelle="## Source and licence",
quellentext="Source: " + BASIS + " · Licence: see [LICENSE](LICENSE) · Feedback: [issues](" + BASIS + "/issues)",
),
"de": dict(
titel="Text schwärzen Plus",
leiste="[English](README.md) · Deutsch · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Schwärzt **Text** in Bildern, PDFs und Textdateien — auf Windows, Linux, macOS und Android.",
      "Alles geschieht auf dem Gerät: kein Netz, kein Konto, nichts wird verschickt.",
      "Der Name sagt, was es tut: geschwärzt wird der *Text* im Bild, nicht das Bild."],
bild="![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)",
laden="## Herunterladen",
tabelle=["| System | Datei |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (Installer: Startmenü, Verknüpfung, Deinstallation) oder `.zip` ohne Installation |",
         "| macOS | `.pkg` (installiert »Text schwärzen Plus.app«), `.dmg` oder `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` oder `-linux-installer.tar.gz` (nutzt das Python des Systems) |",
         "| Android | `.apk` — nicht im Play Store; das Gerät fragt einmal nach der Erlaubnis |"],
alle="**Alle Fassungen:** " + BASIS + "/releases/latest — jede Datei entsteht in einem Bauweg für alle vier Systeme.",
kann="## Was es kann",
punkte=["- **Automatisch gezielt:** Adressen, Telefonnummern, IBANs, Schlüssel, Kopfzeilen, Grußzeilen, Namen, Codes und Kundennummern",
        "- **Alles:** jede erkannte Textzeile",
        "- **Wortauswahl:** die erkannten Wörter als Liste mit Kästchen; angekreuzte Wörter werden geschwärzt — im Bild an genau ihrer Stelle, im PDF auf allen Seiten",
        "- **Markieren von Hand:** Kasten, Markieren, Unterstreichen, Durchstreichen, Linie, Pfeil, Ellipse, Text, Stempel, Verwischen — Farbe und Dicke wählbar, Objekte verschieben und am Griff drehen",
        "- **Suchen im PDF:** findet ein Wort auf **allen** Seiten und schwärzt jeden Treffer",
        "- **Textdateien ansehen und durchsuchen:** eigenes Fenster, Treffer markiert und gezählt",
        "- **Acht Sprachen** in der Oberfläche (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Warum das bei PDF sicher ist",
pdftext="Kästen über den Text zu malen sieht gut aus, aber der Text steht weiter darunter und läßt sich markieren und kopieren. Diese App schreibt jede Seite als Bild neu. Das Ergebnis ist nicht mehr durchsuchbar — das ist der Preis für Sicherheit, und es ist Absicht.",
grenzen="## Grenzen, offen benannt",
grenzenliste=["- Ein Blick auf das Ergebnis bleibt nötig: Namen ohne Adresse oder Nummer erkennt die Automatik nicht sicher.",
               "- Die Android-Fassung hat noch nicht alle Werkzeuge der Rechner-Fassung.",
               "- Die Mac-Fassung ist nicht signiert und nicht notarisiert (kein Entwicklerkonto) — beim ersten Start Rechtsklick → Öffnen."],
bau="## Bauen und prüfen",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# dazu Tesseract mit deutscher Sprachdatei (deu.traineddata)", "```",
         "Die Windows- und Linux-Pakete bringen Tesseract mit; dort ist nichts zu installieren.",
         "Ein Bauweg für alle vier Systeme: `.github/workflows/bauen.yml`."],
tests="## Wie geprüft wurde",
teststext=["Jede Prüfung nennt sich selbst und bricht ab — keine druckt nur.",
           "- Rechner (macOS, Windows 10, Ubuntu 26.04): zwölf Prüfreihen grün — jeder Knopf, jeder Dialog, PDF-Suche über alle Seiten, Textansicht mit Suche, acht Sprachen, Drehen bei 100/25/8/7 %, Farbsätze, byte- und pixelgleiche Ergebnisse über alle Systeme.",
           "- Android: fünf Gerätetests (UIAutomator) auf einem Emulator — Startfenster und Menü, sechs Farbsätze, alle acht Sprachen, alle sieben Werkzeuge, Zeichnen, Rückgängig und Fertig."],
quelle="## Quelltext und Lizenz",
quellentext="Quelltext: " + BASIS + " · Lizenz: siehe [LICENSE](LICENSE) · Rückmeldung: [Issues](" + BASIS + "/issues)",
),
}

# Französisch, Spanisch, Italienisch, Portugiesisch, Japanisch, Chinesisch: aus dem
# englischen Gerüst, mit übersetzten Abschnitten.
UEBERSETZUNGEN = {
"fr": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · Français · [Español](README.es.md) · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Masque le **texte** dans les images, les PDF et les fichiers texte — sous Windows, Linux, macOS et Android.",
      "Tout se fait sur l'appareil : pas de réseau, pas de compte, rien n'est envoyé.",
      "Le nom dit ce qu'elle fait : c'est le *texte* dans l'image qui est masqué, pas l'image."],
laden="## Téléchargement",
tabelle=["| Système | Fichier |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (installateur : menu Démarrer, raccourci, désinstallation) ou `.zip` sans installation |",
         "| macOS | `.pkg` (installe « Text schwärzen Plus.app »), `.dmg` ou `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` ou `-linux-installer.tar.gz` (utilise le Python du système) |",
         "| Android | `.apk` — pas sur le Play Store ; l'appareil demande une fois l'autorisation |"],
alle="**Toutes les versions :** " + BASIS + "/releases/latest — chaque fichier est produit par un seul chemin de compilation pour les quatre systèmes.",
kann="## Ce qu'elle sait faire",
punkte=["- **Ciblé automatiquement :** adresses, téléphones, IBAN, clés, en-têtes, formules de politesse, noms, codes et numéros de client",
        "- **Tout :** chaque ligne de texte reconnue",
        "- **Choix des mots :** les mots reconnus sous forme de liste à cocher ; les mots cochés sont masqués — à leur place exacte dans l'image, sur toutes les pages d'un PDF",
        "- **Marquage à la main :** rectangle, surlignage, soulignement, barré, ligne, flèche, ellipse, texte, tampon, flou — couleur et épaisseur au choix, objets déplaçables et rotatifs par une poignée",
        "- **Recherche dans un PDF :** trouve un mot sur **toutes** les pages et masque chaque occurrence",
        "- **Lire et chercher dans les fichiers texte :** fenêtre propre, occurrences marquées et comptées",
        "- **Huit langues** d'interface (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Pourquoi c'est sûr avec les PDF",
pdftext="Peindre des rectangles sur le texte paraît correct, mais le texte reste dessous et peut être sélectionné et copié. Cette application réécrit chaque page en image. Le résultat n'est plus interrogeable — c'est le prix de la sécurité, et c'est voulu.",
grenzen="## Limites, dites ouvertement",
grenzenliste=["- Un coup d'œil sur le résultat reste nécessaire : les noms sans adresse ni numéro ne sont pas reconnus avec certitude.",
               "- La version Android n'a pas encore tous les outils de la version bureau.",
               "- La version macOS n'est ni signée ni notariée (pas de compte développeur) — clic droit → Ouvrir au premier démarrage."],
bau="## Compiler et tester",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# plus Tesseract avec le fichier de langue allemand (deu.traineddata)", "```",
         "Les paquets Windows et Linux contiennent Tesseract ; rien à installer.",
         "Un seul chemin de compilation pour les quatre systèmes : `.github/workflows/bauen.yml`."],
tests="## Comment cela a été testé",
teststext=["Chaque contrôle se nomme et échoue bruyamment — aucun ne se contente d'afficher.",
           "- Bureau (macOS, Windows 10, Ubuntu 26.04) : douze séries vertes — chaque bouton, chaque dialogue, recherche PDF sur toutes les pages, visionneuse de texte avec recherche, huit langues, rotation à 100/25/8/7 %, jeux de couleurs, résultats identiques octet par octet et pixel par pixel.",
           "- Android : cinq tests instrumentés (UIAutomator) sur un émulateur — fenêtre de départ et menu, six jeux de couleurs, les huit langues, les sept outils, dessin, annulation et fin."],
quelle="## Code source et licence",
quellentext="Code source : " + BASIS + " · Licence : voir [LICENSE](LICENSE) · Retour : [issues](" + BASIS + "/issues)",
),
"es": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · Español · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Oculta el **texto** en imágenes, PDF y archivos de texto — en Windows, Linux, macOS y Android.",
      "Todo ocurre en el dispositivo: sin red, sin cuenta, no se envía nada.",
      "El nombre dice lo que hace: se oculta el *texto* de la imagen, no la imagen."],
laden="## Descargar",
tabelle=["| Sistema | Archivo |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (instalador: menú Inicio, acceso directo, desinstalación) o `.zip` sin instalación |",
         "| macOS | `.pkg` (instala «Text schwärzen Plus.app»), `.dmg` o `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` o `-linux-installer.tar.gz` (usa el Python del sistema) |",
         "| Android | `.apk` — no está en Play Store; el dispositivo pide permiso una vez |"],
alle="**Todas las versiones:** " + BASIS + "/releases/latest — cada archivo se produce en una sola vía de compilación para los cuatro sistemas.",
kann="## Lo que sabe hacer",
punkte=["- **Dirigido automáticamente:** direcciones, teléfonos, IBAN, claves, cabeceras, saludos, nombres, códigos y números de cliente",
        "- **Todo:** cada línea de texto reconocida",
        "- **Selección de palabras:** las palabras reconocidas como lista con casillas; las marcadas se ocultan — en su lugar exacto en la imagen, en todas las páginas del PDF",
        "- **Marcar a mano:** recuadro, resaltar, subrayar, tachar, línea, flecha, elipse, texto, sello, desenfoque — color y grosor elegibles, objetos movibles y giratorios por un tirador",
        "- **Buscar en PDF:** encuentra una palabra en **todas** las páginas y oculta cada aparición",
        "- **Ver y buscar archivos de texto:** ventana propia, apariciones marcadas y contadas",
        "- **Ocho idiomas** en la interfaz (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Por qué es seguro con PDF",
pdftext="Pintar recuadros sobre el texto se ve bien, pero el texto sigue debajo y se puede seleccionar y copiar. Esta aplicación reescribe cada página como imagen. El resultado ya no es buscable — ese es el precio de la seguridad, y es intencionado.",
grenzen="## Límites, dichos abiertamente",
grenzenliste=["- Siempre hay que mirar el resultado: los nombres sin dirección ni número no se reconocen con seguridad.",
               "- La versión de Android aún no tiene todas las herramientas de la de escritorio.",
               "- La versión de macOS no está firmada ni notarizada (sin cuenta de desarrollador) — clic derecho → Abrir la primera vez."],
bau="## Compilar y probar",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# más Tesseract con el archivo de idioma alemán (deu.traineddata)", "```",
         "Los paquetes de Windows y Linux incluyen Tesseract; no hay que instalar nada.",
         "Una sola vía de compilación para los cuatro sistemas: `.github/workflows/bauen.yml`."],
tests="## Cómo se probó",
teststext=["Cada comprobación se nombra y falla en voz alta — ninguna solo imprime.",
           "- Escritorio (macOS, Windows 10, Ubuntu 26.04): doce series en verde — cada botón, cada diálogo, búsqueda en PDF por todas las páginas, visor de texto con búsqueda, ocho idiomas, giro a 100/25/8/7 %, juegos de color, resultados idénticos byte a byte y píxel a píxel.",
           "- Android: cinco pruebas instrumentadas (UIAutomator) en un emulador — ventana inicial y menú, seis juegos de color, los ocho idiomas, las siete herramientas, dibujo, deshacer y fin."],
quelle="## Código y licencia",
quellentext="Código: " + BASIS + " · Licencia: véase [LICENSE](LICENSE) · Comentarios: [issues](" + BASIS + "/issues)",
),
"it": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · Italiano · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Oscura il **testo** in immagini, PDF e file di testo — su Windows, Linux, macOS e Android.",
      "Tutto avviene sul dispositivo: nessuna rete, nessun account, nulla viene inviato.",
      "Il nome dice cosa fa: si oscura il *testo* nell'immagine, non l'immagine."],
laden="## Scaricare",
tabelle=["| Sistema | File |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (installer: menu Start, collegamento, disinstallazione) o `.zip` senza installazione |",
         "| macOS | `.pkg` (installa «Text schwärzen Plus.app»), `.dmg` o `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` o `-linux-installer.tar.gz` (usa il Python di sistema) |",
         "| Android | `.apk` — non su Play Store; il dispositivo chiede il permesso una volta |"],
alle="**Tutte le versioni:** " + BASIS + "/releases/latest — ogni file nasce da un solo percorso di compilazione per i quattro sistemi.",
kann="## Cosa sa fare",
punkte=["- **Mirato automaticamente:** indirizzi, telefoni, IBAN, chiavi, intestazioni, formule di saluto, nomi, codici e numeri cliente",
        "- **Tutto:** ogni riga di testo riconosciuta",
        "- **Scelta delle parole:** le parole riconosciute come elenco con caselle; quelle spuntate vengono oscurate — al loro posto esatto nell'immagine, su tutte le pagine del PDF",
        "- **Segnare a mano:** riquadro, evidenzia, sottolinea, barrato, linea, freccia, ellisse, testo, timbro, sfocatura — colore e spessore scelti, oggetti spostabili e ruotabili con una maniglia",
        "- **Cerca nel PDF:** trova una parola su **tutte** le pagine e oscura ogni occorrenza",
        "- **Leggere e cercare file di testo:** finestra propria, occorrenze segnate e contate",
        "- **Otto lingue** nell'interfaccia (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Perché con i PDF è sicuro",
pdftext="Dipingere riquadri sopra il testo sembra a posto, ma il testo resta sotto e si può selezionare e copiare. Questa applicazione riscrive ogni pagina come immagine. Il risultato non è più ricercabile — è il prezzo della sicurezza, ed è voluto.",
grenzen="## Limiti, detti apertamente",
grenzenliste=["- Un controllo del risultato resta necessario: i nomi senza indirizzo o numero non vengono riconosciuti con certezza.",
               "- La versione Android non ha ancora tutti gli strumenti della versione desktop.",
               "- La versione macOS non è firmata né notarizzata (nessun account sviluppatore) — clic destro → Apri al primo avvio."],
bau="## Compilare e provare",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# più Tesseract con il file di lingua tedesco (deu.traineddata)", "```",
         "I pacchetti Windows e Linux contengono Tesseract; non c'è nulla da installare.",
         "Un solo percorso di compilazione per i quattro sistemi: `.github/workflows/bauen.yml`."],
tests="## Come è stato provato",
teststext=["Ogni controllo si nomina e fallisce a voce alta — nessuno stampa soltanto.",
           "- Desktop (macOS, Windows 10, Ubuntu 26.04): dodici serie verdi — ogni pulsante, ogni dialogo, ricerca PDF su tutte le pagine, visore di testo con ricerca, otto lingue, rotazione a 100/25/8/7 %, serie di colori, risultati identici byte per byte e pixel per pixel.",
           "- Android: cinque test strumentati (UIAutomator) su un emulatore — finestra iniziale e menu, sei serie di colori, le otto lingue, i sette strumenti, disegno, annulla e fine."],
quelle="## Codice e licenza",
quellentext="Codice: " + BASIS + " · Licenza: vedi [LICENSE](LICENSE) · Risposte: [issues](" + BASIS + "/issues)",
),
"pt": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · Português · [日本語](README.ja.md) · [中文](README.zh.md)",
satz=["Tarja o **texto** em imagens, PDFs e arquivos de texto — no Windows, Linux, macOS e Android.",
      "Tudo acontece no aparelho: sem rede, sem conta, nada é enviado.",
      "O nome diz o que faz: o que é tarjado é o *texto* na imagem, não a imagem."],
laden="## Baixar",
tabelle=["| Sistema | Arquivo |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (instalador: menu Iniciar, atalho, desinstalação) ou `.zip` sem instalação |",
         "| macOS | `.pkg` (instala «Text schwärzen Plus.app»), `.dmg` ou `-macos-rechner.zip` |",
         "| Linux | `.deb`, `.tar.gz` ou `-linux-installer.tar.gz` (usa o Python do sistema) |",
         "| Android | `.apk` — não está na Play Store; o aparelho pede permissão uma vez |"],
alle="**Todas as versões:** " + BASIS + "/releases/latest — cada arquivo nasce de um único caminho de compilação para os quatro sistemas.",
kann="## O que ele sabe fazer",
punkte=["- **Dirigido automaticamente:** endereços, telefones, IBAN, chaves, cabeçalhos, saudações, nomes, códigos e números de cliente",
        "- **Tudo:** cada linha de texto reconhecida",
        "- **Escolha de palavras:** as palavras reconhecidas como lista com caixas; as marcadas são tarjadas — no lugar exato na imagem, em todas as páginas do PDF",
        "- **Marcar à mão:** retângulo, realce, sublinhado, tachado, linha, seta, elipse, texto, carimbo, desfoque — cor e espessura escolhidas, objetos movíveis e giratórios por uma alça",
        "- **Buscar no PDF:** encontra uma palavra em **todas** as páginas e tarja cada ocorrência",
        "- **Ver e buscar arquivos de texto:** janela própria, ocorrências marcadas e contadas",
        "- **Oito idiomas** na interface (de, en, fr, es, it, pt, ja, zh)"],
pdfkopf="## Por que é seguro com PDF",
pdftext="Pintar retângulos sobre o texto parece bom, mas o texto continua embaixo e pode ser selecionado e copiado. Este aplicativo reescreve cada página como imagem. O resultado não é mais pesquisável — esse é o preço da segurança, e é intencional.",
grenzen="## Limites, ditos abertamente",
grenzenliste=["- Sempre é preciso olhar o resultado: nomes sem endereço ou número não são reconhecidos com segurança.",
               "- A versão Android ainda não tem todas as ferramentas da versão de computador.",
               "- A versão macOS não é assinada nem notarizada (sem conta de desenvolvedor) — clique direito → Abrir na primeira vez."],
bau="## Compilar e testar",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# mais Tesseract com o arquivo de idioma alemão (deu.traineddata)", "```",
         "Os pacotes Windows e Linux trazem o Tesseract; não há nada a instalar.",
         "Um único caminho de compilação para os quatro sistemas: `.github/workflows/bauen.yml`."],
tests="## Como foi testado",
teststext=["Cada verificação se nomeia e falha em voz alta — nenhuma apenas imprime.",
           "- Computador (macOS, Windows 10, Ubuntu 26.04): doze séries verdes — cada botão, cada diálogo, busca em PDF por todas as páginas, visualizador de texto com busca, oito idiomas, rotação a 100/25/8/7 %, conjuntos de cores, resultados idênticos byte a byte e pixel a pixel.",
           "- Android: cinco testes instrumentados (UIAutomator) num emulador — janela inicial e menu, seis conjuntos de cores, os oito idiomas, as sete ferramentas, desenho, desfazer e fim."],
quelle="## Código e licença",
quellentext="Código: " + BASIS + " · Licença: veja [LICENSE](LICENSE) · Retorno: [issues](" + BASIS + "/issues)",
),
"ja": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Português](README.pt.md) · 日本語 · [中文](README.zh.md)",
satz=["画像・PDF・テキストファイルの**文字**を黒塗りします — Windows・Linux・macOS・Android で動作。",
      "すべて端末内で行われます。ネットワークもアカウントも不要で、何も送信されません。",
      "名前が示すとおり、黒塗りするのは画像の中の*文字*であり、画像そのものではありません。"],
laden="## ダウンロード",
tabelle=["| システム | ファイル |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe`（インストーラー：スタートメニュー、ショートカット、アンインストール）またはインストール不要の `.zip` |",
         "| macOS | `.pkg`（「Text schwärzen Plus.app」をインストール）、`.dmg`、`-macos-rechner.zip` |",
         "| Linux | `.deb`、`.tar.gz`、`-linux-installer.tar.gz`（システムの Python を使用） |",
         "| Android | `.apk` — Play ストアにはありません。初回のみ端末が許可を求めます |"],
alle="**すべての版：** " + BASIS + "/releases/latest — どのファイルも、四つのシステム共通の一つのビルド経路で作られます。",
kann="## できること",
punkte=["- **自動で狙う：** 住所、電話番号、IBAN、キー、見出し行、挨拶文、氏名、コード、顧客番号",
        "- **すべて：** 認識したすべての行",
        "- **語の選択：** 認識した語をチェックボックス付きの一覧で表示し、選んだ語を黒塗り — 画像ではその位置、PDF では全ページ",
        "- **手で印を付ける：** 四角、ハイライト、下線、取り消し線、線、矢印、楕円、テキスト、スタンプ、ぼかし — 色と太さを選択でき、移動と取っ手での回転も可能",
        "- **PDF 内の検索：** **すべての**ページで語を探し、見つかった箇所を黒塗り",
        "- **テキストファイルの表示と検索：** 専用ウィンドウ、一致箇所を強調して数を表示",
        "- **八つの言語**（de, en, fr, es, it, pt, ja, zh）"],
pdfkopf="## PDF で安全な理由",
pdftext="文字の上に四角を描くと見た目は整いますが、下の文字は残り、選択もコピーもできます。このアプリは各ページを画像として書き直します。結果は検索できなくなります — それが安全の代償であり、意図したことです。",
grenzen="## 限界（率直に）",
grenzenliste=["- 結果を一度見る必要は残ります。住所や番号のない氏名は確実には認識できません。",
               "- Android 版はパソコン版のすべての道具をまだ備えていません。",
               "- macOS 版は署名も公証も受けていません（開発者アカウントなし）— 初回起動は右クリック →「開く」。"],
bau="## ビルドと確認",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# さらに Tesseract とドイツ語の言語ファイル（deu.traineddata）", "```",
         "Windows 版と Linux 版は Tesseract を同梱しているので、何もインストールする必要はありません。",
         "四つのシステム共通のビルド経路は一つ：`.github/workflows/bauen.yml`。"],
tests="## どのように確認したか",
teststext=["どの確認も自分の名前を出し、失敗すれば止まります。印刷するだけの確認はありません。",
           "- パソコン（macOS、Windows 10、Ubuntu 26.04）：十二の確認列がすべて緑 — すべてのボタン、すべてのダイアログ、全ページにわたる PDF 検索、検索付きテキスト表示、八言語、100/25/8/7 % での回転、配色、システム間でバイトも画素も一致する結果。",
           "- Android：エミュレーター上の機器テスト五件（UIAutomator）— 開始画面とメニュー、六つの配色、八言語、七つの道具、描画、取り消し、完了。"],
quelle="## ソースとライセンス",
quellentext="ソース：" + BASIS + " · ライセンス：[LICENSE](LICENSE) · ご意見：[issues](" + BASIS + "/issues)",
),
"zh": dict(
leiste="[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · 中文",
satz=["遮蔽图片、PDF 和文本文件中的**文字** — 支持 Windows、Linux、macOS 和 Android。",
      "一切都在本机完成：不联网、不需要账户，不发送任何内容。",
      "名字说明了它的作用：被遮蔽的是图片中的*文字*，而不是图片本身。"],
laden="## 下载",
tabelle=["| 系统 | 文件 |", "|---|---|",
         "| Windows | `Text-schwaerzen-Plus-windows-setup.exe`（安装程序：开始菜单、快捷方式、卸载）或不需安装的 `.zip` |",
         "| macOS | `.pkg`（安装 “Text schwärzen Plus.app”）、`.dmg` 或 `-macos-rechner.zip` |",
         "| Linux | `.deb`、`.tar.gz` 或 `-linux-installer.tar.gz`（使用系统的 Python） |",
         "| Android | `.apk` — 不在 Play 商店；设备只询问一次权限 |"],
alle="**所有版本：** " + BASIS + "/releases/latest — 每个文件都由四个系统共用的一条构建流程生成。",
kann="## 它能做什么",
punkte=["- **自动定位：** 地址、电话、IBAN、密钥、标题行、问候语、姓名、代码和客户编号",
        "- **全部：** 每一行识别到的文字",
        "- **选词：** 识别到的词以带复选框的列表显示，勾选的词被遮蔽 — 在图片中的准确位置，在 PDF 的所有页面",
        "- **手动标记：** 方框、高亮、下划线、删除线、线、箭头、椭圆、文字、印章、模糊 — 可选颜色和粗细，可移动并可拖动把手旋转",
        "- **在 PDF 中搜索：** 在**所有**页面查找词，并遮蔽每一处",
        "- **查看和搜索文本文件：** 独立窗口，标出并统计匹配",
        "- **八种语言**界面（de, en, fr, es, it, pt, ja, zh）"],
pdfkopf="## 为什么在 PDF 上安全",
pdftext="在文字上画方框看起来不错，但文字仍在下面，可以被选中和复制。本程序把每一页重写为图片，结果无法再检索 — 这就是安全的代价，也是有意为之。",
grenzen="## 限度（坦率说明）",
grenzenliste=["- 仍需看一眼结果：没有地址或号码的姓名无法可靠识别。",
               "- Android 版本尚未具备桌面版本的全部工具。",
               "- macOS 版本未经签名和公证（没有开发者账户）— 首次启动请右键 → 打开。"],
bau="## 构建与检查",
bautext=["```", "pip install pillow pymupdf pytesseract",
         "# 另需 Tesseract 和德语语言文件（deu.traineddata）", "```",
         "Windows 和 Linux 版本自带 Tesseract，无需安装。",
         "四个系统共用一条构建流程：`.github/workflows/bauen.yml`。"],
tests="## 如何检验",
teststext=["每项检查都自报名称，失败就停止 — 没有一项只是打印。",
           "- 电脑（macOS、Windows 10、Ubuntu 26.04）：十二条检查全部通过 — 每个按钮、每个对话框、跨所有页面的 PDF 搜索、带搜索的文本查看、八种语言、100/25/8/7 % 的旋转、配色，各系统结果逐字节、逐像素一致。",
           "- Android：模拟器上的五项设备测试（UIAutomator）— 起始窗口与菜单、六种配色、八种语言、七件工具、绘制、撤销与完成。"],
quelle="## 源代码与许可",
quellentext="源代码：" + BASIS + " · 许可：[LICENSE](LICENSE) · 反馈：[issues](" + BASIS + "/issues)",
),
}

KOPF = """# {titel}

{leiste}

{satz}

{bild}

"""


def baue(sprache: str) -> str:
    """Setzt eine README aus Kopf, Tabellen und Abschnitten zusammen."""
    # Grundgerüst ist Englisch; jede weitere Sprache überschreibt ihre Abschnitte.
    b = dict(TEXTE["en"])
    if sprache in TEXTE:
        b.update(TEXTE[sprache])
    if sprache in UEBERSETZUNGEN:
        b.update(UEBERSETZUNGEN[sprache])
    b.setdefault("titel", "Text schwärzen Plus")
    b.setdefault("bild", "![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)")
    teile = [KOPF.format(titel=b["titel"], leiste=b["leiste"],
                         satz="\n".join(b["satz"]), bild=b["bild"])]
    teile.append(b["laden"] + "\n\n" + "\n".join(b["tabelle"]) + "\n\n" + b["alle"] + "\n\n")
    teile.append(b["kann"] + "\n\n" + "\n".join(b["punkte"]) + "\n\n")
    teile.append(b["pdfkopf"] + "\n\n" + b["pdftext"] + "\n\n")
    teile.append(b["grenzen"] + "\n\n" + "\n".join(b["grenzenliste"]) + "\n\n")
    teile.append(b["bau"] + "\n\n" + "\n".join(b["bautext"]) + "\n\n")
    teile.append(b["tests"] + "\n\n" + "\n".join(b["teststext"]) + "\n\n")
    teile.append(b["quelle"] + "\n\n" + b["quellentext"] + "\n")
    return "".join(teile)


def main() -> int:
    for sprache, name in SPRACHEN:
        datei = HIER / ("README.md" if sprache == "en" else "README.%s.md" % sprache)
        text = baue(sprache)
        datei.write_text(text, encoding="utf-8")
        print("%-12s %-16s %d Zeilen" % (sprache, datei.name, len(text.splitlines())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
