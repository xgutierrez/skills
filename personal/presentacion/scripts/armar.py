#!/usr/bin/env python3
"""Arma la presentación: une el motor, un tema y el contenido en un solo index.html.

Uso:
  python3 armar.py <carpeta>                       tema claro, sin logo
  python3 armar.py <carpeta> --tema oscuro
  python3 armar.py <carpeta> --tema <carpeta-de-marca>   usa su tema.css y su logo
  python3 armar.py <carpeta> --tema ruta/tema.css --logo ruta/logo.png

<carpeta> tiene contenido.html: las <section class="slide"> y un bloque
<script type="application/json" id="datos"> con capítulos, notas y diagramas.

Nunca sobrescribe: si index.html ya existe, lo mueve a versiones/ con fecha y hora.
Solo usa Python 3, sin librerías externas.
"""
import argparse
import base64
import json
import mimetypes
import os
import re
import shutil
import sys
from datetime import datetime

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATOS_RE = re.compile(r'<script type="application/json" id="datos">(.*?)</script>', re.S)


def data_uri(ruta: str) -> str:
    tipo = mimetypes.guess_type(ruta)[0] or "image/png"
    with open(ruta, "rb") as f:
        return f"data:{tipo};base64,{base64.b64encode(f.read()).decode()}"


def resolver_tema(tema: str, logo: str | None):
    """Devuelve (css, logo, marca). tema puede ser claro, oscuro, un .css o una carpeta de marca."""
    marca = ""
    if tema in ("claro", "oscuro"):
        css_ruta = os.path.join(SKILL, "temas", f"{tema}.css")
    elif os.path.isdir(tema):
        css_ruta = os.path.join(tema, "tema.css")
        carpeta_logos = os.path.join(tema, "logos")
        if not logo and os.path.isdir(carpeta_logos):
            pngs = sorted(f for f in os.listdir(carpeta_logos) if f.lower().endswith((".png", ".svg", ".jpg")))
            principal = [f for f in pngs if "principal" in f] or pngs
            logo = os.path.join(carpeta_logos, principal[0]) if principal else None
        marca = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(tema)))) if os.path.basename(os.path.abspath(tema)) == "marca" else ""
    else:
        css_ruta = tema
    if not os.path.isfile(css_ruta):
        sys.exit(f"No encuentro el tema: {css_ruta}")
    return open(css_ruta, encoding="utf-8").read(), logo, marca.upper()


def main():
    p = argparse.ArgumentParser(description="Arma index.html desde contenido.html")
    p.add_argument("carpeta")
    p.add_argument("--tema", default="claro")
    p.add_argument("--logo")
    p.add_argument("--salida", default="index.html")
    a = p.parse_args()

    contenido_ruta = os.path.join(a.carpeta, "contenido.html")
    if not os.path.isfile(contenido_ruta):
        sys.exit(f"Falta {contenido_ruta}")
    contenido = open(contenido_ruta, encoding="utf-8").read()
    m = DATOS_RE.search(contenido)
    if not m:
        sys.exit('contenido.html necesita <script type="application/json" id="datos">…</script>')
    try:
        datos = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        sys.exit(f"El JSON de datos tiene un error en la línea {e.lineno}: {e.msg}")
    laminas = DATOS_RE.sub("", contenido).strip()

    css, logo, marca = resolver_tema(a.tema, a.logo)
    if logo:
        datos["logo"] = data_uri(logo)
        if marca and not datos.get("marca"):
            datos["marca"] = marca
    else:
        datos.setdefault("logo", "")

    motor = open(os.path.join(SKILL, "motor", "motor.html"), encoding="utf-8").read()
    html = (motor.replace("{{TITULO}}", datos.get("titulo", "Presentación"))
                 .replace("{{TEMA}}", css)
                 .replace("{{LAMINAS}}", laminas)
                 .replace("{{DATOS}}", json.dumps(datos, ensure_ascii=False, indent=1).replace("</", "<\\/")))

    salida = os.path.join(a.carpeta, a.salida)
    if os.path.exists(salida):
        versiones = os.path.join(a.carpeta, "versiones")
        os.makedirs(versiones, exist_ok=True)
        base, ext = os.path.splitext(a.salida)
        respaldo = os.path.join(versiones, f"{base}-{datetime.now():%Y%m%d-%H%M%S}{ext}")
        shutil.move(salida, respaldo)
        print(f"  versión anterior movida a {os.path.relpath(respaldo, a.carpeta)}")
    with open(salida, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  creado {salida}  ({len(html)//1024} KB)")
    print(f"  revisa con: python3 {os.path.join(SKILL, 'scripts', 'validar.py')} {salida}")


if __name__ == "__main__":
    main()
