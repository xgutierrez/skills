#!/usr/bin/env python3
"""Exporta la presentación a PDF: una lámina 16:9 por página, con todo revelado.

Uso:  python3 pdf.py index.html            crea index.pdf al lado

Usa Chrome, Edge, Brave o Chromium sin abrir ventanas (el diálogo de imprimir de
Safari no respeta el tamaño de la lámina). Nunca sobrescribe: si el PDF ya existe,
lo mueve a versiones/. Solo usa Python 3, sin librerías externas.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

NAVEGADORES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "chromium", "chromium-browser", "microsoft-edge",
]


def navegador():
    for n in NAVEGADORES:
        ruta = n if os.path.isabs(n) else shutil.which(n)
        if ruta and os.path.exists(ruta):
            return ruta
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 pdf.py index.html")
    html = os.path.abspath(sys.argv[1])
    if not os.path.isfile(html):
        sys.exit(f"No existe {html}")
    nav = navegador()
    if not nav:
        sys.exit("No encontré Chrome, Edge, Brave ni Chromium. Instala uno, o en Safari usa "
                 "Archivo → Exportar como PDF.")
    carpeta = os.path.dirname(html)
    salida = os.path.splitext(html)[0] + ".pdf"
    with tempfile.TemporaryDirectory() as perfil:
        tmp = os.path.join(perfil, "salida.pdf")
        cmd = [nav, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={perfil}",
               "--no-pdf-header-footer", "--virtual-time-budget=4000", f"--print-to-pdf={tmp}",
               "file://" + html]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not os.path.isfile(tmp):
            sys.exit("El navegador no creó el PDF:\n" + (r.stderr or r.stdout)[-800:])
        if os.path.exists(salida):
            versiones = os.path.join(carpeta, "versiones")
            os.makedirs(versiones, exist_ok=True)
            base = os.path.splitext(os.path.basename(salida))[0]
            destino = os.path.join(versiones, f"{base}-{datetime.now():%Y%m%d-%H%M%S}.pdf")
            shutil.move(salida, destino)
            print(f"  PDF anterior movido a {os.path.relpath(destino, carpeta)}")
        shutil.move(tmp, salida)
    print(f"  creado {salida}")


if __name__ == "__main__":
    main()
