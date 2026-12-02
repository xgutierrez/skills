# Narrativas por objetivo

El estándar para armar la historia de cualquier presentación. Primero se elige el
**objetivo**; el objetivo define el **recorrido** (qué láminas van y en qué orden), y
cada lámina usa un **molde** de `COMPONENTES.md`.

## La base: una historia, no una lista

Todas las narrativas siguen el Story Spine (Kenn Adams, popularizado por Pixar): cada
parte es consecuencia de la anterior. Sobre esa base se apoyan el contraste "lo que es
→ lo que podría ser" de Nancy Duarte y la lógica de Barbara Minto (Situación →
Complicación → Pregunta → Respuesta).

| Story Spine | En una presentación |
|---|---|
| Había una vez… | Contexto: quién y qué hace |
| Cada día… | Cómo funciona hoy |
| Hasta que un día… | El problema, el cambio o la oportunidad |
| Por eso… (2 o 3 veces) | Consecuencias, con evidencia |
| Hasta que finalmente… | La propuesta o la solución |
| Desde entonces… | El beneficio y el pedido |

**Reglas para todas las narrativas**

1. **Se abre con la pregunta que le importa a la audiencia**, no con la agenda.
2. **El título de cada lámina es la conclusión** (formato aserción-evidencia de
   Michael Alley): una frase con verbo arriba y la evidencia visual abajo. Leyendo
   solo los títulos se entiende toda la historia.
3. **Se cierra con un pedido concreto**: qué decidir, qué hacer o qué recordar.
4. **5 o 6 temas como máximo.** Se presenta por temas, no por láminas.
5. **Toda cifra tiene fuente** en `respaldo.md`. Si no ayuda a decidir, no entra.

## Elegir el objetivo

| Si la audiencia debe… | Objetivo |
|---|---|
| Aprobar, elegir o dar recursos | 1. Decidir |
| Saber cómo va algo y destrabarlo | 2. Informar avance |
| Entender o saber hacer algo | 3. Explicar o enseñar |
| Interesarse en una idea nueva | 4. Proponer una idea |
| Entender qué falló y confiar en la corrección | 5. Reportar un incidente |
| Sentir o inspirarse (charla, historia propia) | 6. Contar |

Si dudas entre dos, elige por **el cierre**: ¿qué quieres que pase cuando termines?

---

## 1. Decidir

**Cuándo:** la gerencia o un comité debe aprobar un enfoque, elegir entre opciones o
asignar recursos. **Duración típica:** 15 a 25 minutos, 8 a 10 láminas.
**Preguntas extra del brief:** ¿qué decisión exacta pides?, ¿quién decide?, ¿qué
objeción esperas?

| # | Lámina | Responde | Molde | Título de ejemplo |
|---|---|---|---|---|
| 1 | Portada | ¿Qué pregunta resolvemos? | Portada | "Una sola cifra en la que toda la empresa confíe" |
| 2 | Hoy | ¿Cómo funciona hoy? | Diagrama (vista Hoy) | "La misma información se copia en cuatro plataformas" |
| 3 | Hallazgos | ¿Por qué es un problema? | Tarjetas o Cifra clave | "Por qué los usuarios ven cifras distintas" |
| 4 | Propuesta | ¿A dónde queremos llegar? | Diagrama (vista Propuesta) | "Una plataforma, una ruta, una definición de cada cifra" |
| 5 | Cómo | ¿Qué cambia en la práctica? | Consolidación o Proceso por pasos | "Las herramientas se conectan, no copian" |
| 6 | Problema → solución | ¿Cada hallazgo tiene respuesta? | Problema → solución | "Cada problema que encontramos tiene su solución" |
| 7 | Opciones (si hay que elegir) | ¿Por qué esta y no otra? | Comparar opciones | "Migrar en dos tandas protege el cierre de año" |
| 8 | Lo que sigue | ¿Qué pedimos hoy? | Tarjetas numeradas | "Lo que sigue" |
| 9 | Gracias | | Gracias | |

**Cierre:** la primera tarjeta es la decisión de hoy. Se pide y se espera la respuesta.
**Evitar:** fechas, esfuerzos y costos en la propuesta (estimar es el paso siguiente);
culpar a personas ("el problema es de diseño").

## 2. Informar avance

**Cuándo:** estado de un proyecto ante tu jefe o un comité. **Duración típica:** 5 a
10 minutos, 5 o 6 láminas.
**Preguntas extra del brief:** ¿cuál era el compromiso?, ¿vamos según el plan?, ¿qué
bloqueo necesita a la audiencia?

| # | Lámina | Responde | Molde | Título de ejemplo |
|---|---|---|---|---|
| 1 | Portada | ¿Cómo vamos, en una frase? | Portada | "Vamos al 70 % y el cierre depende de una decisión" |
| 2 | Dónde estamos | ¿Qué parte del camino recorrimos? | Línea de tiempo | "La migración va según el plan; el riesgo está en enero" |
| 3 | Qué logramos | ¿Qué resultados hay? | Cifra clave | "Ya migramos 7 de cada 10 reportes, sin diferencias" |
| 4 | Riesgos o decisión | ¿Qué puede salir mal? | Tarjetas o Comparar opciones | "Migrar en dos tandas protege el cierre" |
| 5 | Lo que necesito | ¿Qué pido? | Tarjetas numeradas | "Tres cosas para cerrar en marzo" |

**Cierre:** lo que necesitas de la audiencia, con fecha si aplica (aquí sí van fechas).
**Evitar:** contar la historia completa del proyecto; listar tareas en vez de resultados.

## 3. Explicar o enseñar

**Cuándo:** capacitar a un equipo o explicar un concepto o una arquitectura.
**Duración típica:** 20 a 45 minutos, por bloques de 10 minutos.
**Preguntas extra del brief:** ¿qué saben ya?, ¿qué deben saber hacer al final?, ¿hay
práctica?

| # | Lámina | Responde | Molde | Título de ejemplo |
|---|---|---|---|---|
| 1 | Portada | ¿Qué vas a poder hacer al final? | Portada | "Despliega un job a producción sin pasos a mano" |
| 2 | Por qué importa | ¿Qué problema resuelve? | Cifra clave o Diagrama (Hoy) | "Hoy cada despliegue se copia a mano" |
| 3 | El concepto | ¿Qué es? | Diagrama que crece (con `paso`) | "Un bundle empaqueta código, configuración y destino" |
| 4 | Cómo funciona | ¿Qué pasos sigue? | Proceso por pasos | "Del commit a producción en cuatro pasos" |
| 5 | Ejemplo | ¿Cómo se ve en un caso real? | Diagrama o Proceso | "Así se despliega el job de ventas" |
| 6 | Errores comunes | ¿Qué suele fallar? | Problema → solución | "Tres errores y cómo evitarlos" |
| 7 | Resumen | ¿Qué recuerdo? | Tarjetas | "Lo que hay que recordar" |

**Cierre:** un resumen de 3 ideas o un ejercicio. Tema oscuro recomendado.
**Evitar:** más de una idea nueva por lámina; explicar antes de mostrar por qué importa.

## 4. Proponer una idea

**Cuándo:** una iniciativa nueva que aún no tiene datos ni presupuesto.
**Duración típica:** 10 a 15 minutos, 6 o 7 láminas.
**Preguntas extra del brief:** ¿qué oportunidad ves?, ¿qué pasa si no se hace nada?,
¿cuál es el piloto más pequeño posible?

| # | Lámina | Responde | Molde | Título de ejemplo |
|---|---|---|---|---|
| 1 | Portada | ¿Qué oportunidad hay? | Portada | "Podemos responder preguntas de ventas en Teams" |
| 2 | Hoy | ¿Cómo se hace ahora? | Diagrama (Hoy) o Proceso | "Hoy una pregunta de ventas tarda dos días" |
| 3 | Si no hacemos nada | ¿Qué perdemos? | Cifra clave | "Cada mes se piden 40 reportes a mano" |
| 4 | La idea | ¿Qué proponemos? | Diagrama (Propuesta) o Rutas | "Preguntar en Teams, siempre sobre la misma cifra" |
| 5 | Cómo funcionaría | ¿Es viable? | Proceso por pasos | "Funciona con lo que ya tenemos" |
| 6 | El piloto | ¿Qué pedimos? | Tarjetas o Comparar opciones | "Un piloto de un mes con un área" |

**Cierre:** un piloto pequeño, medible y con fecha de revisión.
**Evitar:** prometer resultados sin evidencia; pedir todo el presupuesto de entrada.

## 5. Reportar un incidente

**Cuándo:** explicar una falla (un proceso que no corrió, una cifra errada).
**Duración típica:** 5 a 10 minutos, 5 o 6 láminas.
**Preguntas extra del brief:** ¿qué pasó y cuándo?, ¿a quién afectó?, ¿qué está
corregido y qué falta?

| # | Lámina | Responde | Molde | Título de ejemplo |
|---|---|---|---|---|
| 1 | Portada | ¿Qué pasó, en una frase? | Portada | "El cierre del martes se publicó con 6 horas de atraso" |
| 2 | Qué pasó | ¿En qué orden? | Línea de tiempo | "La carga falló a las 2:00 y se detectó a las 7:00" |
| 3 | Impacto | ¿A quién y cuánto afectó? | Cifra clave | "Tres informes y un área afectados" |
| 4 | Causa | ¿Por qué pasó? | Proceso por pasos o Diagrama | "Un cambio de formato en la fuente rompió la carga" |
| 5 | Qué cambia | ¿Cómo evitamos que vuelva? | Problema → solución | "Tres controles para que no vuelva a pasar" |

**Cierre:** lo que ya está corregido y lo que falta, con dueño.
**Evitar:** buscar culpables; minimizar el impacto; tecnicismos en la causa.

## 6. Contar

**Cuándo:** una charla personal, una historia propia, inspirar.
**Duración típica:** libre. Pocas láminas, muy visuales.

Se usa el Story Spine tal cual, una o dos láminas por frase, con imágenes o una sola
cifra grande. Tema oscuro recomendado. Sin capítulos ni barra inferior si distraen.

**Cierre:** "Desde entonces…": qué cambió y qué se llevan.

---

## El esquema (storyboard) antes de construir

Igual que los estudios de Disney dibujaban cada escena antes de animar, la skill
muestra el esquema y espera aprobación antes de escribir el HTML:

| # | Tema | Lámina | Título-conclusión | Molde | Clics |
|---|---|---|---|---|---|
| 1 | La pregunta | inicio | Una sola cifra en la que toda la empresa confíe | Portada | 0 |
| 2 | Por qué no confiamos | hoy | La misma información se copia en cuatro plataformas | Diagrama Hoy | filtros |

Leer la columna de títulos de corrido debe contar la historia completa.

## Fuentes

- Nancy Duarte, estructura "lo que es / lo que podría ser":
  [The secret structure of great talks](https://www.duarte.com/resources/secret-structure-great-talks/)
- Michael Alley, aserción-evidencia:
  [Research on slide design (Penn State)](https://writing.engr.psu.edu/research.html)
- Richard Mayer, principios de aprendizaje multimedia (coherencia, señalización, segmentación):
  [Research-Based Principles for Designing Multimedia Instruction](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Kenn Adams, Story Spine:
  [NPR: Meet the creator of the Story Spine](https://www.npr.org/transcripts/nx-s1-5750619)
- Storyboard de Disney: [Walt Disney Animation Studios · Story](https://disneyanimation.com/process/story/)
- Barbara Minto, *The Pyramid Principle* (SCQA).
