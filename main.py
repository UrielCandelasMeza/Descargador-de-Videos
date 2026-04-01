#!/usr/bin/env python3
"""
yt_downloader.py — Descargador de videos de YouTube
Requiere: pip install yt-dlp
"""

import os
import sys
import platform
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("❌ yt-dlp no está instalado. Ejecuta: pip install yt-dlp")
    sys.exit(1)


# ─── Detectar carpeta de descargas según SO ────────────────────────────────────

def get_downloads_folder() -> Path:
    sistema = platform.system()

    if sistema == "Windows":
        # En Windows, usa la carpeta Downloads del usuario actual
        downloads = Path.home() / "Downloads"
    elif sistema == "Darwin":
        # macOS
        downloads = Path.home() / "Downloads"
    else:
        # Linux u otros Unix
        # Intenta leer xdg-user-dirs si existe (más correcto en Linux)
        xdg_dirs = Path.home() / ".config" / "user-dirs.dirs"
        downloads = Path.home() / "Downloads"  # fallback

        if xdg_dirs.exists():
            with open(xdg_dirs, "r") as f:
                for line in f:
                    if line.startswith("XDG_DOWNLOAD_DIR"):
                        # Línea tipo: XDG_DOWNLOAD_DIR="$HOME/Descargas"
                        valor = line.split("=", 1)[1].strip().strip('"')
                        valor = valor.replace("$HOME", str(Path.home()))
                        downloads = Path(valor)
                        break

    downloads.mkdir(parents=True, exist_ok=True)
    return downloads


# ─── Opciones de descarga ──────────────────────────────────────────────────────

def build_options(output_dir: Path, formato: str, solo_audio: bool) -> dict:
    if solo_audio:
        # Descarga solo audio y lo convierte a mp3
        opts = {
            "format": "bestaudio/best",
            "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
            "quiet": False,
            "no_warnings": False,
        }
    else:
        # Descarga video según formato elegido
        fmt_map = {
            "1": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "2": "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080]",
            "3": "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720]",
            "4": "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480]",
        }
        opts = {
            "format": fmt_map.get(formato, fmt_map["1"]),
            "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
            "merge_output_format": "mp4",
            "quiet": False,
            "no_warnings": False,
        }

    return opts


# ─── Menú interactivo ──────────────────────────────────────────────────────────

def mostrar_menu():
    print("\n" + "═" * 50)
    print("  🎬  YouTube Downloader  —  yt-dlp")
    print("═" * 50)


def pedir_url() -> str:
    while True:
        url = input("\n📎 URL del video o playlist: ").strip()
        if url.startswith("http"):
            return url
        print("⚠️  Ingresa una URL válida (debe comenzar con http).")


def pedir_modo() -> bool:
    print("\n¿Qué deseas descargar?")
    print("  [1] Video")
    print("  [2] Solo audio (MP3)")
    while True:
        eleccion = input("→ ").strip()
        if eleccion == "1":
            return False
        if eleccion == "2":
            return True
        print("⚠️  Elige 1 o 2.")


def pedir_calidad() -> str:
    print("\nCalidad de video:")
    print("  [1] Mejor calidad disponible")
    print("  [2] 1080p máximo")
    print("  [3] 720p máximo")
    print("  [4] 480p máximo")
    while True:
        eleccion = input("→ ").strip()
        if eleccion in ("1", "2", "3", "4"):
            return eleccion
        print("⚠️  Elige entre 1 y 4.")


def pedir_carpeta(default: Path) -> Path:
    print(f"\n📁 Carpeta de descarga detectada: {default}")
    cambiar = input("   ¿Usar esta carpeta? [S/n]: ").strip().lower()
    if cambiar in ("n", "no"):
        nueva = input("   Nueva ruta: ").strip()
        ruta = Path(nueva).expanduser()
        ruta.mkdir(parents=True, exist_ok=True)
        return ruta
    return default


# ─── Descarga ──────────────────────────────────────────────────────────────────

def descargar(url: str, opts: dict):
    print("\n⏬ Iniciando descarga...\n")
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([url])
        print("\n✅ ¡Descarga completada!")
    except yt_dlp.utils.DownloadError as e:
        print(f"\n❌ Error al descargar: {e}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Descarga cancelada por el usuario.")


# ─── Main ──────────────────────────────────────────────────────────────────────

def main():
    mostrar_menu()

    # 1. URL
    url = pedir_url()

    # 2. Modo (video o audio)
    solo_audio = pedir_modo()

    # 3. Calidad (solo si es video)
    formato = "1"
    if not solo_audio:
        formato = pedir_calidad()

    # 4. Carpeta de destino
    carpeta_default = get_downloads_folder()
    carpeta = pedir_carpeta(carpeta_default)

    # 5. Construir opciones y descargar
    opts = build_options(carpeta, formato, solo_audio)
    print(f"\n💾 Guardando en: {carpeta}")
    descargar(url, opts)

    # 6. Opción de descargar otro
    print()
    otro = input("¿Descargar otro video? [s/N]: ").strip().lower()
    if otro in ("s", "si", "sí", "yes", "y"):
        main()
    else:
        print("\n👋 ¡Hasta luego!\n")


if __name__ == "__main__":
    main()
