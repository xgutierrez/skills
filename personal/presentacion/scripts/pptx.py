#!/usr/bin/env python3
"""Exporta la presentación a PowerPoint (.pptx) para enviarla o presentarla sin navegador.

Uso:
  python3 pptx.py index.html                 una diapositiva por lámina; cada clic es
                                             una animación dentro de la diapositiva
  python3 pptx.py index.html --una-por-clic  una diapositiva por cada clic
  python3 pptx.py index.html --sin-filtros   sin los recorridos por filtro de los diagramas

Cada clic del HTML se fotografía. En el modo por defecto, las fotos de una lámina se
apilan en la misma diapositiva y cada clic hace aparecer la siguiente con un
desvanecido. En los diagramas con filtros, después de los clics se agregan el
recorrido de cada filtro (Sandboxes, Power BI…) y al final el conjunto completo.
Las notas del orador salen del guion (tema, mensaje, cierre y "Decir").

Lo que no pasa al PPTX: el botón Hoy/Propuesta y la explicación al pulsar un recuadro.
El texto de las láminas va como imagen: para cambiarlo, edita contenido.html y vuelve
a exportar.

Usa Chrome, Edge, Brave o Chromium sin abrir ventanas. Solo Python 3, sin librerías
externas. Nunca sobrescribe: si el PPTX ya existe, lo mueve a versiones/.
"""
import argparse
import html as H
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdf import navegador  # noqa: E402

ANCHO, ALTO = 12192000, 6858000  # 16:9 en EMU
NS = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')
XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
GRUPO = ('<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
         '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/>'
         '<a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>')


def chrome(nav, perfil, *args):
    cmd = [nav, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
           f"--user-data-dir={perfil}", "--virtual-time-budget=3000", *args]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120)


def laminas(nav, url):
    """Lee el DOM ya armado: nombre, título y número de clics de cada lámina."""
    with tempfile.TemporaryDirectory() as perfil:
        dom = chrome(nav, perfil, "--dump-dom", url).stdout
    salida = []
    for m in re.finditer(r'<section class="slide[^"]*"[^>]*data-name="([^"]+)"[^>]*>(.*?)</section>', dom, re.S):
        nombre, cuerpo = m.group(1), m.group(2)
        pasos = [int(x) for x in re.findall(r'data-step="(\d+)"', cuerpo)]
        t = re.search(r"<h[12][^>]*>(.*?)</h[12]>", cuerpo, re.S)
        titulo = H.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else nombre
        filtros = list(dict.fromkeys(re.findall(r'data-f="([^"]+)"', cuerpo)))
        nombres = dict(re.findall(r'data-f="([^"]+)"[^>]*>([^<]*)<', cuerpo))
        salida.append({"nombre": nombre, "clics": max(pasos, default=0), "titulo": titulo,
                       "filtros": filtros, "nombres_filtro": nombres})
    return salida


def foto(args):
    nav, url, destino = args
    with tempfile.TemporaryDirectory() as perfil:
        chrome(nav, perfil, f"--screenshot={destino}", "--window-size=1920,1080",
               "--force-device-scale-factor=1", url)
    return os.path.isfile(destino)


def parrafos(texto):
    out = []
    for linea in texto.split("\n"):
        out.append(f'<a:p><a:r><a:rPr lang="es-ES" dirty="0"/><a:t>{H.escape(linea)}</a:t></a:r></a:p>'
                   if linea.strip() else '<a:p><a:endParaRPr lang="es-ES"/></a:p>')
    return "".join(out) or '<a:p><a:endParaRPr lang="es-ES"/></a:p>'


TEMA = XML + '''<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Presentación">
<a:themeElements><a:clrScheme name="Presentación">
<a:dk1><a:srgbClr val="000000"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="1A1A1A"/></a:dk2><a:lt2><a:srgbClr val="F7F7F5"/></a:lt2>
<a:accent1><a:srgbClr val="3445C9"/></a:accent1><a:accent2><a:srgbClr val="0B6B5E"/></a:accent2><a:accent3><a:srgbClr val="B42318"/></a:accent3>
<a:accent4><a:srgbClr val="9A4A00"/></a:accent4><a:accent5><a:srgbClr val="5B2FB8"/></a:accent5><a:accent6><a:srgbClr val="575757"/></a:accent6>
<a:hlink><a:srgbClr val="3445C9"/></a:hlink><a:folHlink><a:srgbClr val="5B2FB8"/></a:folHlink></a:clrScheme>
<a:fontScheme name="Presentación"><a:majorFont><a:latin typeface="Aptos Display"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>
<a:minorFont><a:latin typeface="Aptos"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>
<a:fmtScheme name="Presentación"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
<a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
</a:fmtScheme></a:themeElements></a:theme>'''

CLRMAP = ('<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" '
          'accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>')


def animacion(ids):
    """Clic → aparece cada imagen (desvanecido), en el orden de ids."""
    n, pasos = 3, []
    for spid in ids:
        a, b, c, d, e = n, n + 1, n + 2, n + 3, n + 4
        n += 5
        pasos.append(
            f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{e}" dur="400"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + "".join(pasos) +
            '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
            '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')


def construir(fotos, salida, titulo):
    """fotos: lista de diapositivas {pngs: [...], notas, titulo, nueva}. Varias pngs = animación por clic."""
    n = len(fotos)
    ct = ['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
          '<Default Extension="xml" ContentType="application/xml"/>',
          '<Default Extension="png" ContentType="image/png"/>',
          '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
          '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
          '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
          '<Override PartName="/ppt/notesMasters/notesMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"/>',
          '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
          '<Override PartName="/ppt/theme/theme2.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>']
    for i in range(1, n + 1):
        ct.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
        ct.append(f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>')
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        w = z.writestr
        w("[Content_Types].xml", XML + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' + "".join(ct) + "</Types>")
        w("_rels/.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
          f'<Relationship Id="rId1" Type="{REL}/officeDocument" Target="ppt/presentation.xml"/>'
          '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
          f'<Relationship Id="rId3" Type="{REL}/extended-properties" Target="docProps/app.xml"/></Relationships>')
        w("docProps/core.xml", XML + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
          'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
          f'<dc:title>{H.escape(titulo)}</dc:title><dcterms:created xsi:type="dcterms:W3CDTF">{ahora}</dcterms:created></cp:coreProperties>')
        w("docProps/app.xml", XML + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
          f'<Application>presentacion/pptx.py</Application><Slides>{n}</Slides></Properties>')
        ids = "".join(f'<p:sldId id="{256 + i}" r:id="rId{10 + i}"/>' for i in range(n))
        w("ppt/presentation.xml", XML + f'<p:presentation {NS} saveSubsetFonts="1">'
          '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
          '<p:notesMasterIdLst><p:notesMasterId r:id="rId2"/></p:notesMasterIdLst>'
          f'<p:sldIdLst>{ids}</p:sldIdLst><p:sldSz cx="{ANCHO}" cy="{ALTO}"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
        rels = (f'<Relationship Id="rId1" Type="{REL}/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
                f'<Relationship Id="rId2" Type="{REL}/notesMaster" Target="notesMasters/notesMaster1.xml"/>'
                f'<Relationship Id="rId3" Type="{REL}/theme" Target="theme/theme1.xml"/>' +
                "".join(f'<Relationship Id="rId{10 + i}" Type="{REL}/slide" Target="slides/slide{i + 1}.xml"/>' for i in range(n)))
        w("ppt/_rels/presentation.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rels}</Relationships>')
        w("ppt/theme/theme1.xml", TEMA)
        w("ppt/theme/theme2.xml", TEMA)
        w("ppt/slideMasters/slideMaster1.xml", XML + f'<p:sldMaster {NS}><p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg><p:spTree>{GRUPO}</p:spTree></p:cSld>{CLRMAP}'
          '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
          '<p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>')
        w("ppt/slideMasters/_rels/slideMaster1.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
          f'<Relationship Id="rId1" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
          f'<Relationship Id="rId2" Type="{REL}/theme" Target="../theme/theme1.xml"/></Relationships>')
        w("ppt/slideLayouts/slideLayout1.xml", XML + f'<p:sldLayout {NS} type="blank" preserve="1"><p:cSld name="Lámina"><p:spTree>{GRUPO}</p:spTree></p:cSld>'
          '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        w("ppt/slideLayouts/_rels/slideLayout1.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
          f'<Relationship Id="rId1" Type="{REL}/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>')
        ph_img = ('<p:sp><p:nvSpPr><p:cNvPr id="2" name="Imagen de diapositiva"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" noChangeAspect="1"/></p:cNvSpPr>'
                  '<p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr>{xf}</p:spPr></p:sp>')
        ph_body = ('<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notas"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
                   '<p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr>{xf}</p:spPr>'
                   '<p:txBody><a:bodyPr/><a:lstStyle/>{txt}</p:txBody></p:sp>')
        xf_img = '<a:xfrm><a:off x="381000" y="685800"/><a:ext cx="6096000" cy="3429000"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        xf_body = '<a:xfrm><a:off x="685800" y="4343400"/><a:ext cx="5486400" cy="4114800"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        w("ppt/notesMasters/notesMaster1.xml", XML + f'<p:notesMaster {NS}><p:cSld><p:spTree>{GRUPO}' +
          ph_img.format(xf=xf_img) + ph_body.format(xf=xf_body, txt='<a:p><a:endParaRPr lang="es-ES"/></a:p>') +
          f'</p:spTree></p:cSld>{CLRMAP}</p:notesMaster>')
        w("ppt/notesMasters/_rels/notesMaster1.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
          f'<Relationship Id="rId1" Type="{REL}/theme" Target="../theme/theme2.xml"/></Relationships>')
        img = 0
        for i, f in enumerate(fotos, 1):
            pics, rels_img, ids = "", "", []
            for j, png in enumerate(f["pngs"]):
                img += 1
                z.write(png, f"ppt/media/imagen{img}.png")
                spid, rid = 2 + j, f"rId{10 + j}"
                ids.append(spid)
                nombre = "Lámina" if j == 0 else f"Clic {j}"
                pics += (f'<p:pic><p:nvPicPr><p:cNvPr id="{spid}" name="{nombre}" descr="{H.escape(f["titulo"])}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
                         f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
                         f'<p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{ANCHO}" cy="{ALTO}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
                rels_img += f'<Relationship Id="{rid}" Type="{REL}/image" Target="../media/imagen{img}.png"/>'
            vel = "med" if f["nueva"] else "fast"
            timing = animacion(ids[1:]) if len(ids) > 1 else ""
            w(f"ppt/slides/slide{i}.xml", XML + f'<p:sld {NS}><p:cSld><p:spTree>{GRUPO}{pics}'
              f'</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr><p:transition spd="{vel}"><p:fade/></p:transition>{timing}</p:sld>')
            w(f"ppt/slides/_rels/slide{i}.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              f'<Relationship Id="rId1" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
              f'<Relationship Id="rId3" Type="{REL}/notesSlide" Target="../notesSlides/notesSlide{i}.xml"/>{rels_img}</Relationships>')
            w(f"ppt/notesSlides/notesSlide{i}.xml", XML + f'<p:notes {NS}><p:cSld><p:spTree>{GRUPO}' +
              ph_img.format(xf="") + ph_body.format(xf="", txt=parrafos(f["notas"])) +
              '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>')
            w(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", XML + f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              f'<Relationship Id="rId1" Type="{REL}/notesMaster" Target="../notesMasters/notesMaster1.xml"/>'
              f'<Relationship Id="rId2" Type="{REL}/slide" Target="../slides/slide{i}.xml"/></Relationships>')


def main():
    p = argparse.ArgumentParser(description="Exporta index.html a PowerPoint")
    p.add_argument("archivo")
    p.add_argument("--una-por-clic", action="store_true", help="una diapositiva por clic, sin animaciones")
    p.add_argument("--sin-filtros", action="store_true", help="no agregar el recorrido de cada filtro")
    a = p.parse_args()
    html = os.path.abspath(a.archivo)
    if not os.path.isfile(html):
        sys.exit(f"No existe {html}")
    nav = navegador()
    if not nav:
        sys.exit("No encontré Chrome, Edge, Brave ni Chromium: hace falta uno para fotografiar las láminas.")
    texto = open(html, encoding="utf-8").read()
    m = re.search(r'<script type="application/json" id="datos">(.*?)</script>', texto, re.S)
    datos = json.loads(m.group(1).replace("<\\/", "</")) if m else {}
    temas, notas = datos.get("temas") or [], datos.get("notas") or {}
    base = "file://" + html + "?captura"

    lams = laminas(nav, base)
    if not lams:
        sys.exit("No pude leer las láminas del HTML.")
    with tempfile.TemporaryDirectory() as tmp:
        trabajos, diapos = [], []

        def captura(hash_):
            png = os.path.join(tmp, f"{len(trabajos):03d}.png")
            trabajos.append((nav, f"{base}#{hash_}", png))
            return png

        for L in lams:
            ti = next((i for i, t in enumerate(temas) if L["nombre"] in t.get("laminas", [])), -1)
            cab = ""
            if ti >= 0:
                T = temas[ti]
                tiempo = f" · {T['minutos']} min" if T.get("minutos") else ""
                cab = (f"TEMA {ti + 1} DE {len(temas)} · {T.get('nombre', '')}{tiempo}\n"
                       f"Mensaje: {T.get('mensaje', '')}\nCierre del tema: {T.get('cierre', '')}\n\n")
            # cuadros: cada clic; luego, en diagramas con filtros, cada recorrido y el conjunto completo
            cuadros = [(f"{L['nombre']}/{k}", f"Clic {k}") for k in range(L["clics"] + 1)]
            filtros = [] if a.sin_filtros else L["filtros"][1:]
            for f in filtros:
                cuadros.append((f"{L['nombre']}/{L['clics']}/{f}", f"Recorrido: {L['nombres_filtro'].get(f, f)}"))
            if filtros:
                cuadros.append((f"{L['nombre']}/{L['clics']}/{L['filtros'][0]}", "Conjunto completo"))
            orden = "\n".join(f"{i}. {d}" for i, (_, d) in enumerate(cuadros[1:], 1))
            nota = cab + notas.get(L["nombre"], "") + (f"\n\nClics en esta lámina:\n{orden}" if orden else "")
            if a.una_por_clic:
                for j, (h, d) in enumerate(cuadros):
                    diapos.append({"pngs": [captura(h)], "titulo": L["titulo"], "nueva": j == 0,
                                   "notas": nota + (f"\n\n[{d}]" if j else "")})
            else:
                diapos.append({"pngs": [captura(h) for h, _ in cuadros], "titulo": L["titulo"], "nueva": True, "notas": nota})
        print(f"  {len(lams)} láminas, {len(trabajos)} capturas, {len(diapos)} diapositivas…")
        with ThreadPoolExecutor(max_workers=4) as ex:
            ok = list(ex.map(foto, trabajos))
        if not all(ok):
            sys.exit(f"Falló la captura de {ok.count(False)} imágenes.")
        salida = os.path.splitext(html)[0] + ".pptx"
        if os.path.exists(salida):
            versiones = os.path.join(os.path.dirname(html), "versiones")
            os.makedirs(versiones, exist_ok=True)
            nombre = os.path.splitext(os.path.basename(salida))[0]
            destino = os.path.join(versiones, f"{nombre}-{datetime.now():%Y%m%d-%H%M%S}.pptx")
            shutil.move(salida, destino)
            print(f"  PPTX anterior movido a {os.path.relpath(destino, os.path.dirname(html))}")
        construir(diapos, salida, datos.get("titulo", "Presentación"))
    print(f"  creado {salida}")


if __name__ == "__main__":
    main()
