---
name: presentacion
description: "Crea presentaciones en HTML interactivo con narrativa de historia, diagramas Hoy/Propuesta y notas del orador, con tema neutro o de marca. Úsala al pedir una presentación, deck o láminas."
---

# Presentación interactiva

Arma presentaciones de trabajo o personales como un solo archivo HTML que se abre
desde la carpeta y se presenta a pantalla completa. Explica lo complejo con diagramas
interactivos en vez de texto, cuenta una historia y respalda cada cifra con su fuente.

Tres documentos guían el trabajo; léelos en este orden:

| Documento | Para qué |
|---|---|
| `narrativas.md` | El estándar de narrativa: qué recorrido sigue cada objetivo |
| `COMPONENTES.md` | Los moldes de lámina y qué datos pide cada uno |
| `plantillas/` | Brief, guion y respaldo que se llenan en cada presentación |

## Cuándo usar otro formato

- Piden un archivo para enviar por correo o editar en PowerPoint: usa la skill de
  pptx (o la de marca de la empresa, por ejemplo `pronaca-pptx`).
- Todo lo demás para exponer: esta skill.

## Pasos

1. **Brief.** Completa `plantillas/brief.md` (objetivo, audiencia, duración, pedido,
   marca) con una sola tanda de preguntas. Pregunta solo lo que falte.
2. **Recorrido.** Elige el objetivo en `narrativas.md` y toma su recorrido como punto
   de partida. Escribe la historia en las seis frases del Story Spine.
3. **Investiga y respalda.** Verifica cada cifra y afirmación en fuentes oficiales o
   datos medidos, y anótala en `<proyecto>/respaldo.md` (plantilla en
   `plantillas/respaldo.md`). Lo que no tiene fuente no entra.
4. **Esquema (storyboard).** Muestra la tabla tema · lámina · título-conclusión ·
   molde · clics (formato en `narrativas.md`). Leer solo los títulos debe contar la
   historia. **Espera el visto bueno antes de construir.**
5. **Contenido.** Escribe `<proyecto>/contenido.html` con el molde de cada lámina.
   Parte del ejemplo más parecido: `ejemplo/` (decidir) o `ejemplo-avance/`
   (informar avance).
6. **Guion.** Llena `<proyecto>/guion.md` (plantilla en `plantillas/guion.md`) y copia
   la guía por temas a `datos.temas` y el "Decir" de cada lámina a `datos.notas`.
7. **Arma y valida:**
   ```bash
   python3 <skill>/scripts/armar.py <proyecto> --tema claro|oscuro|<carpeta-de-marca>
   python3 <skill>/scripts/validar.py <proyecto>/index.html
   ```
   Corrige todos los ERROR. Abre el HTML y recorre cada lámina con →.
8. **Entrega** `index.html`, `guion.md` y `respaldo.md` en la carpeta del proyecto.
   Si piden un archivo para enviar:
   - PDF: `python3 <skill>/scripts/pdf.py <proyecto>/index.html`
   - PowerPoint: `python3 <skill>/scripts/pptx.py <proyecto>/index.html`. Una
     diapositiva por lámina; cada clic aparece con animación dentro de ella. En los
     diagramas con filtros se agrega el recorrido de cada filtro (Sandboxes, Power BI…) y
     al final el conjunto completo. Las notas salen del guion e indican qué muestra cada
     clic. El texto va como imagen: para cambiarlo se edita `contenido.html` y se vuelve a
     exportar. Si piden un PowerPoint editable de la empresa, usa su skill de marca (por
     ejemplo `pronaca-pptx`) con el mismo guion.
   No publiques nada sin que lo pidan.
9. **Recuérdale cómo presentar:** abrir `index.html`, pulsar **F** (pantalla completa),
   **→** para avanzar y **N** para las notas en la laptop.

## Reglas de contenido

- **El título de cada lámina ya es la conclusión.** Leyendo solo los títulos se
  entiende la historia. "La misma información se copia en cuatro plataformas", no
  "Arquitectura actual".
- **Una idea por lámina, máximo 60 palabras** sin contar diagramas. Si algo queda
  técnico, conviértelo en gráfico; no lo resumas con más texto.
- **Cada problema encadenado a su solución.** Tono neutral: el problema es de diseño,
  no de personas.
- **Lenguaje de negocio.** "Dato tal cual llega / limpio / oficial", no bronze /
  silver / gold. Los términos técnicos, solo si preguntan.
- **Sin fechas, esfuerzos ni estadísticas de calidad en la presentación** de una
  propuesta: el cierre pide aprobar el enfoque; estimar es el paso siguiente.
- **Nada de pies de página "Base: …"** en las láminas: las fuentes van en el respaldo.
- **Portada** con la pregunta central y solo la fecha. **Última lámina de contenido:
  "Lo que sigue"**, tarjetas numeradas en orden de decisión.
- **Presentar por temas, no por láminas:** 5 o 6 temas, cada uno con un mensaje a
  recordar y una frase de cierre.

## Reglas de diseño (UX/UI)

- **Contraste mínimo 4.5:1** para texto normal y 3:1 para texto grande (24 px, o 19 px
  en negrita) y para íconos con significado. El validador lo revisa en el tema.
- **El color nunca va solo:** el estado Hoy/Propuesta también se nombra en el botón y
  en la etiqueta.
- **Máximo tres colores con significado** por lámina: problema, propuesta y uno
  transversal.
- **Letra mínima:** 18 px en el texto de la lámina, 13 px en etiquetas de diagrama.
- **Animación segura:** solo movimiento que explica algo (flujo, aparición). Nada
  parpadea más de tres veces por segundo. Se respeta "reducir movimiento".
- **Etiquetas de grupo dentro del grupo** y ninguna flecha cruza un recuadro.

## Marca de una empresa

El tema de marca vive en `~/Documents/RepoPersonal/skills/marcas/<empresa>/`
(`tema.css` y `logos/`), nunca dentro de esta skill ni en `empresas/`, porque las
presentaciones son personales. Si no existe (por ejemplo
en la app de Claude), usa el tema claro o el archivo de marca que adjunten, y dilo.

## Trampas conocidas

- Sin `<meta charset="utf-8">` al inicio, las tildes salen como "Ã³" al abrir desde la
  carpeta. El motor ya lo trae; no lo quites.
- Aptos no está en Google Fonts: el tema usa Aptos con Arial de respaldo.
- Al probar con automatización, las teclas repetidas pueden fallar: usa clics por
  JavaScript sobre el botón →.
