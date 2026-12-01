# Text schwärzen Plus

[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · Español · [Italiano](README.it.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [中文](README.zh.md)

Oculta el **texto** en imágenes, PDF y archivos de texto — en Windows, Linux, macOS y Android.
Todo ocurre en el dispositivo: sin red, sin cuenta, no se envía nada.
El nombre dice lo que hace: se oculta el *texto* de la imagen, no la imagen.

![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)

## Descargar

| Sistema | Archivo |
|---|---|
| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (instalador: menú Inicio, acceso directo, desinstalación) o `.zip` sin instalación |
| macOS | `.pkg` (instala «Text schwärzen Plus.app»), `.dmg` o `-macos-rechner.zip` |
| Linux | `.deb`, `.tar.gz` o `-linux-installer.tar.gz` (usa el Python del sistema) |
| Android | `.apk` — no está en Play Store; el dispositivo pide permiso una vez |

**Todas las versiones:** https://github.com/Suilui1/text-schwaerzen-plus/releases/latest — cada archivo se produce en una sola vía de compilación para los cuatro sistemas.

## Lo que sabe hacer

- **Dirigido automáticamente:** direcciones, teléfonos, IBAN, claves, cabeceras, saludos, nombres, códigos y números de cliente
- **Todo:** cada línea de texto reconocida
- **Selección de palabras:** las palabras reconocidas como lista con casillas; las marcadas se ocultan — en su lugar exacto en la imagen, en todas las páginas del PDF
- **Marcar a mano:** recuadro, resaltar, subrayar, tachar, línea, flecha, elipse, texto, sello, desenfoque — color y grosor elegibles, objetos movibles y giratorios por un tirador
- **Buscar en PDF:** encuentra una palabra en **todas** las páginas y oculta cada aparición
- **Ver y buscar archivos de texto:** ventana propia, apariciones marcadas y contadas
- **Ocho idiomas** en la interfaz (de, en, fr, es, it, pt, ja, zh)

## Por qué es seguro con PDF

Pintar recuadros sobre el texto se ve bien, pero el texto sigue debajo y se puede seleccionar y copiar. Esta aplicación reescribe cada página como imagen. El resultado ya no es buscable — ese es el precio de la seguridad, y es intencionado.

## Límites, dichos abiertamente

- Siempre hay que mirar el resultado: los nombres sin dirección ni número no se reconocen con seguridad.
- La versión de Android aún no tiene todas las herramientas de la de escritorio.
- La versión de macOS no está firmada ni notarizada (sin cuenta de desarrollador) — clic derecho → Abrir la primera vez.

## Compilar y probar

```
pip install pillow pymupdf pytesseract
# más Tesseract con el archivo de idioma alemán (deu.traineddata)
```
Los paquetes de Windows y Linux incluyen Tesseract; no hay que instalar nada.
Una sola vía de compilación para los cuatro sistemas: `.github/workflows/bauen.yml`.

## Cómo se probó

Cada comprobación se nombra y falla en voz alta — ninguna solo imprime.
- Escritorio (macOS, Windows 10, Ubuntu 26.04): doce series en verde — cada botón, cada diálogo, búsqueda en PDF por todas las páginas, visor de texto con búsqueda, ocho idiomas, giro a 100/25/8/7 %, juegos de color, resultados idénticos byte a byte y píxel a píxel.
- Android: cinco pruebas instrumentadas (UIAutomator) en un emulador — ventana inicial y menú, seis juegos de color, los ocho idiomas, las siete herramientas, dibujo, deshacer y fin.

## Código y licencia

Código: https://github.com/Suilui1/text-schwaerzen-plus · Licencia: véase [LICENSE](LICENSE) · Comentarios: [issues](https://github.com/Suilui1/text-schwaerzen-plus/issues)
