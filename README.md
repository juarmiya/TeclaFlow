# ⌨️ TeclaFlow

Aplicación de escritorio para **Windows** diseñada para aprender y perfeccionar la mecanografía en **español (teclado ISO con Ñ y tildes)** sin mirar el teclado, 100% offline y con seguimiento inteligente de tu progreso.

---

## ✨ Características principales

- **📚 Curso guiado en 24 lecciones (5 etapas):** Desde las teclas guía (`F` y `J`) hasta tildes, mayúsculas con Shift, números, puntuación y nivel Pro (50–60+ PPM).
- **🖐️ Guía visual en tiempo real:** Teclado mecánico interactivo en pantalla + esquema de manos que te indica exactamente qué dedo usar en cada tecla (compatible con técnica estándar de **4 dedos/mano** o **3 dedos/mano sin meñique**).
- **🏎️ Carrera Fantasma y Ranking ELO:** Compite contra tu propio récord fantasma o contra Bots (20 a 65 PPM) para subir tu puntuación ELO estilo ajedrez.
- **⚡ Práctica libre:**
  - Contrarreloj de 30 y 60 segundos con palabras en español.
  - Frases reales con tildes y puntuación.
  - Modo **«Mis teclas difíciles»** generado automáticamente según tus fallos.
  - Práctica con tu propio texto personalizado.
- **📊 Dashboard Pro de progreso:**
  - **Coach automático** con recomendaciones según tu rendimiento.
  - Gráfica de evolución de velocidad (PPM) y precisión (%).
  - **Mapa de calor del teclado** por porcentaje de acierto.
  - Comparativa de precisión por mano y por dedo.
  - Detector de confusiones exactas (qué tecla pulsas por error).
  - Racha diaria y objetivo de minutos al día.
- **🌙 Modo oscuro / claro y sonido activable.**
- **🔒 Privacidad total:** Funciona sin internet. Tu progreso se guarda únicamente en tu ordenador (`%APPDATA%\MecanografiaFacil\progreso.json`).

---

## 📸 Capturas de pantalla

### Pantalla principal
![Pantalla principal de TeclaFlow](capturas/inicio.png)

### Práctica guiada con teclado y manos en tiempo real
![Práctica guiada en TeclaFlow](capturas/practica.png)

### Dashboard de progreso y Coach Automático
![Dashboard de progreso y evolución](capturas/progreso.png)

### Mapa de calor, precisión por dedo y detector de confusiones
![Mapa de calor del teclado y confusiones](capturas/mapa-calor.png)

---

## ⬇️ Descargar y usar (Windows — sin instalar Python)

Si solo quieres usar la aplicación sin tocar código:

1. Ve a la sección de [**Releases**](https://github.com/juarmiya/TeclaFlow/releases/latest) de este repositorio.
2. Descarga el archivo **`TeclaFlow.exe`** de la última versión (`v1.0.0`).
3. Haz doble clic para abrirla. No requiere instalación.

> **Nota sobre Windows Defender:** Al ser una aplicación independiente sin certificado comercial de pago, Windows puede mostrar un aviso de SmartScreen la primera vez. Pulsa en *«Más información»* → *«Ejecutar de todas formas»*.

---

## 🛠️ Ejecutar desde el código fuente

Requisitos: **Python 3.10 o superior** (en Windows, Edge WebView2 suele venir preinstalado).

1. Clona este repositorio:
   ```bash
   git clone https://github.com/juarmiya/TeclaFlow.git
   cd TeclaFlow
   ```

2. Instala la dependencia necesaria:
   ```bash
   pip install pywebview
   ```

3. Ejecuta la aplicación:
   ```bash
   python app.py
   ```

### Compilar tu propio `.exe` (opcional)

Si quieres generar el ejecutable con PyInstaller:

```bash
pip install pyinstaller
pyinstaller MecanografiaFacil.spec
```

El ejecutable aparecerá dentro de la carpeta `dist/`.

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

## ☕ Apoya el proyecto

**TeclaFlow** es gratuito y de código abierto. Si te resulta útil para aprender o mejorar tu mecanografía, puedes invitarme a un café en Ko-fi:

[![Apóyame en Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/juarmiya)
