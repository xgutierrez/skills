#!/usr/bin/env python3
"""Revisa una presentación armada (index.html) antes de entregarla.

Uso:  python3 validar.py index.html [--max-palabras 60]

ERROR = hay que corregirlo.  AVISO = revisarlo y decidir.
Termina con código 1 si hay errores. Solo usa Python 3, sin librerías externas.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser

errores, avisos = [], []


# ---------- contraste (WCAG 2.x) ----------
def lum(hexa: str) -> float:
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a: str, b: str) -> float:
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (texto, fondo, mínimo, para qué se usa, es_error)
PARES = [
    ("ink", "paper", 4.5, "texto principal", True),
    ("ink", "surface", 4.5, "texto en tarjetas", True),
    ("muted", "paper", 4.5, "texto secundario", True),
    ("muted", "surface", 4.5, "texto secundario en tarjetas", True),
    ("hoy", "hoy-soft", 4.5, "etiquetas de problema", True),
    ("prop", "prop-soft", 4.5, "etiquetas de propuesta", True),
    ("warn", "warn-soft", 4.5, "etiquetas de alerta", True),
    ("extra", "extra-soft", 4.5, "recuadros transversales", True),
    ("on-accent", "accent", 4.5, "texto sobre el color de marca (capítulo activo)", True),
    ("on-strong", "prop", 4.5, "insignias y recuadros fuertes", True),
    ("on-strong", "hoy", 4.5, "botón Hoy activo", True),
    ("on-strong", "warn", 4.5, "insignias de alerta", True),
    ("on-strong", "extra", 4.5, "banda transversal", True),
    ("accent", "paper", 4.5, "texto pequeño en color de marca (antetítulo)", True),
]


def revisar_contraste(html: str):
    m = re.search(r'<style id="tema">(.*?)</style>', html, re.S)
    if not m:
        avisos.append("No encontré el bloque del tema: no revisé contraste")
        return
    var = dict(re.findall(r"--([a-z0-9-]+)\s*:\s*(#[0-9A-Fa-f]{3,6})\b", m.group(1)))
    if "accent-ink" in var:  # el tema define un tono del acento para texto pequeño
        var["accent"] = var["accent-ink"]
    for t, f, minimo, uso, grave in PARES:
        if t not in var or f not in var:
            errores.append(f"Tema: falta la variable --{t} o --{f}")
            continue
        r = contraste(var[t], var[f])
        if r < minimo:
            msg = f"Contraste {r:.2f}:1 de --{t} sobre --{f} ({uso}); mínimo {minimo}:1"
            if grave:
                errores.append(msg)
            elif r < 3:
                errores.append(msg + " y ni siquiera llega a 3:1 para texto grande")
            else:
                avisos.append(msg + ". Sirve solo para texto grande (24 px o 19 px en negrita)")


# ---------- láminas ----------
class Laminas(HTMLParser):
    """Junta texto y data-step de cada <section class="slide">, sin contar svg, script ni style."""
    SALTA = {"script", "style", "svg"}

    def __init__(self):
        super().__init__()
        self.laminas, self.pila, self.salto, self.actual = [], [], 0, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "slide" in (a.get("class") or "").split():
            self.actual = {"nombre": a.get("data-name", "?"), "texto": [], "pasos": [], "diagramas": [], "chap": a.get("data-chap")}
            self.laminas.append(self.actual)
            self.pila.append("section-slide")
            return
        if tag in self.SALTA:
            self.salto += 1
        if self.actual is not None:
            if "data-step" in a:
                self.actual["pasos"].append(int(a["data-step"]))
            if "data-diagrama" in a:
                self.actual["diagramas"].append((a["data-diagrama"], a.get("data-vista")))
            for comp in ("data-consolidacion", "data-rutas", "data-proceso"):
                if comp in a:
                    self.actual.setdefault("comps", []).append((comp[5:], a[comp]))
        if tag not in ("img", "br", "meta", "input", "path", "circle", "rect", "line"):
            self.pila.append(tag)

    def handle_endtag(self, tag):
        if tag in self.SALTA and self.salto:
            self.salto -= 1
        while self.pila:
            t = self.pila.pop()
            if t == "section-slide":
                self.actual = None
                break
            if t == tag:
                break

    def handle_data(self, data):
        if self.actual is not None and not self.salto:
            self.actual["texto"].append(data)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("archivo")
    p.add_argument("--max-palabras", type=int, default=60)
    a = p.parse_args()
    crudo = open(a.archivo, "rb").read()
    html = crudo.decode("utf-8", errors="replace")

    # 1. UTF-8 declarado al inicio
    cabeza = crudo[:1024].decode("utf-8", errors="ignore").lower()
    for marca, que in (("<!doctype html>", "<!doctype html>"), ('lang="', 'lang="es"'), ('charset="utf-8"', '<meta charset="utf-8">')):
        if marca not in cabeza:
            errores.append(f"Falta {que} en los primeros 1024 bytes (las tildes saldrían rotas)")

    # 2. caracteres rotos
    for roto in ("Ã", "Â", "â€", "�"):
        if roto in html:
            errores.append(f"Hay caracteres rotos ({roto!r}): el texto se guardó con otra codificación")

    # 3. recursos externos
    externos = re.findall(r'(?:src|href)\s*=\s*["\'](https?:)?//', html) + re.findall(r"url\(\s*['\"]?https?:", html) + re.findall(r"@import", html)
    if externos:
        errores.append(f"Hay {len(externos)} recurso(s) externos: todo debe ir dentro del archivo (se presenta sin internet)")

    # 4. datos
    m = re.search(r'<script type="application/json" id="datos">(.*?)</script>', html, re.S)
    datos = {}
    if not m:
        errores.append("Falta el bloque de datos JSON")
    else:
        try:
            datos = json.loads(m.group(1).replace("<\\/", "</"))
        except json.JSONDecodeError as e:
            errores.append(f"El JSON de datos no es válido: {e}")

    pasos_diagrama = {}
    for did, G in (datos.get("diagramas") or {}).items():
        filtros = [f[0] for f in G.get("filtros", [["todo", "Todo"]])]
        for vn, V in (G.get("vistas") or {}).items():
            rec = V.get("recuadros") or {}
            donde = f"Diagrama {did}/{vn}"
            for e in V.get("flechas", []):
                for extremo in e[:2]:
                    if extremo not in rec:
                        errores.append(f"{donde}: la flecha {e[0]}→{e[1]} usa '{extremo}', que no existe")
                for t in (e[2] if len(e) > 2 else "").split():
                    if t != "mal" and t not in filtros:
                        avisos.append(f"{donde}: la flecha {e[0]}→{e[1]} tiene el filtro '{t}', que no está en filtros")
            for k in (V.get("glosario") or {}):
                if k not in rec and k not in ("__grupo", "__banda"):
                    errores.append(f"{donde}: el glosario explica '{k}', que no es un recuadro")
            for k in rec if G.get("explicacion", True) else []:
                if k not in (V.get("glosario") or {}):
                    avisos.append(f"{donde}: el recuadro '{k}' no tiene explicación en el glosario")
            for ins in V.get("insignias", []):
                if ins[0] not in rec:
                    errores.append(f"{donde}: la insignia '{ins[1]}' está sobre '{ins[0]}', que no existe")
            for k in (V.get("textos") or {}):
                if k not in filtros:
                    avisos.append(f"{donde}: hay texto para el filtro '{k}', que no está en filtros")
            ps = [n.get("paso") for n in rec.values()] + [e[4] for e in V.get("flechas", []) if len(e) > 4 and e[4]]
            if V.get("banda", {}).get("paso"):
                ps.append(V["banda"]["paso"])
            pasos_diagrama[(did, vn)] = [x for x in ps if x]

    # 5. láminas: palabras, pasos, notas
    lp = Laminas()
    lp.feed(html.split('<script type="application/json"')[0])
    if not lp.laminas:
        errores.append("No encontré láminas (<section class=\"slide\">)")
    notas = datos.get("notas") or {}
    temas = datos.get("temas") or []
    en_temas = {n for t in temas for n in t.get("laminas", [])}
    nombres = [l["nombre"] for l in lp.laminas]
    for l in lp.laminas:
        palabras = len(re.findall(r"\w+", " ".join(l["texto"])))
        if palabras > a.max_palabras:
            errores.append(f"Lámina '{l['nombre']}': {palabras} palabras (máximo {a.max_palabras}). Convierte texto en gráfico")
        pasos = list(l["pasos"])
        for did, vista in l["diagramas"]:
            vista = vista or next(iter((datos.get("diagramas", {}).get(did, {}).get("vistas") or {"": 0})))
            pasos += pasos_diagrama.get((did, vista), [])
            if did not in (datos.get("diagramas") or {}):
                errores.append(f"Lámina '{l['nombre']}': usa el diagrama '{did}', que no está en los datos")
        for tipo, cid in l.get("comps", []):
            coleccion = {"consolidacion": "consolidaciones", "rutas": "rutas", "proceso": "procesos"}[tipo]
            C = (datos.get(coleccion) or {}).get(cid)
            if not C:
                errores.append(f"Lámina '{l['nombre']}': usa {tipo} '{cid}', que no está en datos.{coleccion}")
                continue
            if tipo == "consolidacion":
                pasos += [1, 2] + ([3] if any(len(x) > 2 and x[2] for x in C["derecha"]["items"]) else [])
            elif tipo == "rutas":
                pasos += list(range(1, len(C["rutas"]) + 1)) + ([len(C["rutas"]) + 1] if C.get("validado") else [])
                for r in C["rutas"]:
                    if r.get("puerta") and r["puerta"] not in (C.get("puertas") or {}):
                        errores.append(f"Rutas '{cid}': la ruta '{r['t']}' usa la puerta '{r['puerta']}', que no existe")
            elif tipo == "proceso":
                pasos += list(range(1, len(C["pasos"]) + 1))
                if C.get("diagrama"):
                    dg = (datos.get("diagramas") or {}).get(C["diagrama"])
                    if not dg:
                        errores.append(f"Proceso '{cid}': usa el diagrama '{C['diagrama']}', que no existe")
                    else:
                        pasos += pasos_diagrama.get((C["diagrama"], next(iter(dg["vistas"]))), [])
        if pasos:
            unicos = sorted(set(pasos))
            if unicos != list(range(1, len(unicos) + 1)):
                errores.append(f"Lámina '{l['nombre']}': los pasos {unicos} no son consecutivos desde 1")
        if l["nombre"] not in notas:
            avisos.append(f"Lámina '{l['nombre']}': no tiene guion en notas")
        if temas and l["nombre"] not in en_temas:
            avisos.append(f"Lámina '{l['nombre']}': no pertenece a ningún tema del guion")
    if len(set(nombres)) != len(nombres):
        errores.append("Hay dos láminas con el mismo data-name")

    # 6. contraste del tema y letra mínima
    revisar_contraste(html)
    chicas = sorted({float(x) for x in re.findall(r"font-size[:=]\s*\"?(\d+(?:\.\d+)?)px", html) if float(x) < 12} |
                    {float(x) for x in re.findall(r'font-size="(\d+(?:\.\d+)?)"', html) if float(x) < 12})
    if chicas:
        avisos.append(f"Hay letra menor a 12 px ({', '.join(str(c) for c in chicas)}): no se leerá proyectada")

    print(f"Revisé {a.archivo}: {len(lp.laminas)} láminas, {len(datos.get('diagramas') or {})} diagramas")
    for e in errores:
        print(f"  ERROR  {e}")
    for w in avisos:
        print(f"  AVISO  {w}")
    if not errores and not avisos:
        print("  Todo en orden.")
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
