# 🎬 Video Downloader

Descargador de videos y audio de YouTube por terminal, hecho en Python con `yt-dlp`.
Detecta automáticamente la carpeta de descargas según el sistema operativo.

---

## Requisitos del sistema

- Python 3.8+
- `ffmpeg` instalado y disponible en el PATH (necesario para convertir a MP3 y para mezclar video+audio en la mejor calidad)

### Instalar ffmpeg

**Linux (Debian/Ubuntu/Mint)**

```bash
sudo apt install ffmpeg
```

**Linux (Arch)**

```bash
sudo pacman -S ffmpeg
```

**Windows**
Descarga el binario desde https://ffmpeg.org/download.html y agrégalo al PATH del sistema.

**macOS**

```bash
brew install ffmpeg
```

---

## Instalación

1. Clona o descarga este repositorio.
2. Instala las dependencias con el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## Uso

```bash
python yt_downloader.py
```

El script te guiará paso a paso:

1. **URL** — pega la URL del video o playlist de YouTube
2. **Modo** — elige entre descargar video o solo audio (MP3)
3. **Calidad** — si elegiste video, selecciona la resolución máxima
4. **Carpeta** — confirma o cambia la carpeta de destino

### Carpeta de descargas por SO

| Sistema operativo | Carpeta detectada automáticamente                                             |
| ----------------- | ----------------------------------------------------------------------------- |
| Linux             | `~/Downloads` o la definida en `~/.config/user-dirs.dirs` (ej. `~/Descargas`) |
| Windows           | `C:\Users\<usuario>\Downloads`                                                |
| macOS             | `~/Downloads`                                                                 |

Puedes cambiarla manualmente cuando el script te lo pregunte.

---

## requirements.txt

```
yt-dlp>=2024.1.1
```

> `yt-dlp` es el único paquete Python requerido. `ffmpeg` es una herramienta del sistema, no va en el `requirements.txt`.

---

## Actualizar yt-dlp

YouTube cambia sus APIs con frecuencia. Si algo falla, actualiza primero:

```bash
pip install -U yt-dlp
```

---

## Notas

- Funciona con videos individuales y playlists completas.
- El audio se exporta en **MP3 a 192 kbps**.
- El video se descarga en **MP4** siempre que sea posible.
- Si la mejor calidad tiene video y audio separados, `ffmpeg` los combina automáticamente.
