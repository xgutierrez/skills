# Hoja de componentes

Qué hace cada pieza de la skill `presentacion`, cuándo usarla y qué datos pide.
Está escrita para que la entienda una persona o una IA sin leer el código.

## Cómo se arma una presentación

```
contenido.html  ──┐
tema (.css)     ──┼──►  scripts/armar.py  ──►  index.html  ──►  scripts/validar.py
logo (opcional) ──┘        (usa motor/motor.html)   (un solo archivo)
```

| Pieza | Dónde está | Se edita en cada presentación |
|---|---|---|
| Motor | `motor/motor.html` | No |
| Tema | `temas/claro.css`, `temas/oscuro.css`, o la marca de una empresa | No |
| Componentes | Dentro del motor; esta hoja explica cómo usarlos | No |
| Contenido | `contenido.html` de cada presentación | **Sí** |
| Guion y respaldo | `guion.md` y `respaldo.md` de cada presentación | **Sí** |
| Validador | `scripts/validar.py` | No |

---

## 1. Motor

**Qué hace:** hace funcionar la presentación en el navegador. Es el equivalente al
modo Presentación (F5) de PowerPoint.

| Función | Cómo se usa |
|---|---|
| Ajuste a la pantalla | La lámina mide 1280×720 (16:9) y se escala sola a cualquier pantalla |
| Apariciones por clic | Un elemento con `data-step="1"`, `"2"`… aparece en ese orden con → |
| Navegación | → o espacio: siguiente · ←: anterior · en el celular, deslizar |
| Nombre en la URL | Cada lámina tiene `data-name`; `index.html#hoy` abre directo en esa lámina `index.html#hoy/3` en su tercer clic e `index.html#hoy/0/pbi` con el filtro `pbi`. Con `?captura` se esconden botones y animaciones (lo usa `pptx.py`) |
| Barra de capítulos | Abajo a la izquierda; marca en qué parte de la historia se está |
| Logo | Se pone solo arriba a la derecha en las láminas con capítulo |
| Notas del orador | Tecla **N**: abre una ventana aparte con el tema, el guion, el mensaje a recordar, la frase de cierre y un cronómetro (total y por tema). Si el navegador bloquea la ventana, las notas salen en un panel sobre la lámina |
| Pantalla completa | Tecla **F** o botón ⛶ (también Cmd+Ctrl+F en el Mac). Desaparecen la barra del navegador y el enlace; los botones y el cursor se esconden tras 2 s sin mover el mouse y vuelven al moverlo |
| Modo documento | Tecla **D** o botón: todas las láminas en una página, con todo revelado. En pantalla ancha, cada lámina es una tarjeta 16:9 idéntica a la presentación (los filtros siguen funcionando). En el celular (menos de 820 px, se activa solo) el contenido fluye hacia abajo. Es el plan B si algo falla |
| Ayuda de teclas | Al abrir, aparece 6 s arriba: F pantalla completa · → avanzar · N notas · D documento. Vuelve con **?** |
| PDF | `python3 scripts/pdf.py index.html`: una lámina 16:9 por página, con todo revelado y sin botones. Usa Chrome, Edge o Brave sin abrir ventanas. No uses Cmd+P en Safari: imprime en A4 vertical y corta las láminas |
| Animación segura | Si el sistema tiene "reducir movimiento" activado, se apagan las animaciones |

**Reglas del motor:** declara UTF-8 al inicio (sin eso, las tildes salen como "Ã³"),
no usa internet (todo va dentro del archivo) y funciona abierto desde la carpeta.

---

## 2. Tema

**Qué hace:** define colores y tipografía. Los componentes nunca usan un color fijo:
usan estas variables, así que al cambiar el tema cambia toda la presentación.

| Variable | Significado | Dónde se ve |
|---|---|---|
| `--paper`, `--surface` | Fondo de la lámina y de las tarjetas | Todo |
| `--ink`, `--muted` | Texto principal y secundario | Todo |
| `--accent`, `--on-accent` | Color de la marca y el texto sobre él | Portada, gracias, barra de progreso |
| `--accent-ink` | El acento en un tono que se lee en letra pequeña | Antetítulo, capítulo activo |
| `--accent-2` | Acento secundario | Barra de "Gracias" |
| `--hoy`, `--hoy-soft` | Situación actual o problema | Vista Hoy, flechas "mal", recuadros de error |
| `--prop`, `--prop-soft` | Propuesta o solución | Vista Propuesta, recuadros "bien" |
| `--warn`, `--warn-soft` | Alerta | Recuadros de alerta, insignias de alerta |
| `--extra`, `--extra-soft` | Algo transversal (gobierno, seguridad, código) | Banda y recuadros transversales |
| `--on-strong` | Texto sobre rellenos fuertes | Insignias, botón activo, recuadro "fuerte" |
| `--f-display`, `--f-body` | Tipografía de títulos y de texto | Todo |

| Tema | Cuándo |
|---|---|
| `claro` | Por defecto. Presentaciones de trabajo sin marca |
| `oscuro` | Explicar o enseñar; personales o técnicas (estilo video explicativo) |
| Marca de empresa | `~/Documents/RepoPersonal/skills/marcas/<empresa>/` con `tema.css` y `logos/` |

El validador revisa el contraste de cada par (texto sobre fondo). Si un color de
marca no llega a 4.5:1 en letra pequeña, se usa un tono oscurecido en `--accent-ink`,
`--hoy` o `--warn`.

---

## 3. Componentes

Un componente es un molde de lámina. Se escribe en `contenido.html` con su marcado,
y si necesita datos, se ponen en el bloque JSON `datos`.

**¿Qué molde uso?**

| Quiero mostrar… | Molde |
|---|---|
| La pregunta central y de qué trata | 3.1 Portada |
| Cómo funciona algo hoy y cómo será, con recorridos por audiencia | 3.2 Diagrama Hoy / Propuesta |
| Un sistema que se arma pieza a pieza (explicar o enseñar) | 3.2 con `paso` en los recuadros |
| Hallazgos o los siguientes pasos | 3.3 Tarjetas |
| Cada problema con su solución | 3.5 Problema → solución |
| Muchas cosas que se reducen a una | 3.6 Consolidación |
| Un número que lo dice todo | 3.9 Cifra clave |
| Dónde estábamos, dónde estamos y qué viene | 3.10 Línea de tiempo |
| Elegir entre opciones con criterios | 3.11 Comparar opciones |
| Un proceso que avanza en etapas | 3.7 Proceso por pasos |
| Varias entradas que llegan a una misma fuente | 3.8 Rutas hacia una fuente |
| El cierre | 3.4 Gracias |

Toda lámina de contenido lleva:

```html
<section class="slide" data-name="nombre-corto" data-chap="1">
  <div class="eyebrow a">Capítulo · Tema</div>
  <h2 class="a" style="--i:1">El título ya es la conclusión</h2>
  …el componente…
</section>
```

- `data-name`: nombre único, sin espacios. Va en la URL y conecta con las notas.
- `data-chap`: número del capítulo (1, 2, 3…). Sin él, la lámina no lleva logo ni barra.
- `class="a"` con `--i`: el elemento entra con una animación corta al llegar a la lámina.

### 3.1 Portada · listo

**Para qué:** abrir con la pregunta que le importa a la audiencia.
**Pide:** título (la promesa), subtítulo, la pregunta central y la fecha. Nada más.

```html
<section class="slide cover" data-name="inicio">
  <div class="band" aria-hidden="true"></div>
  <img class="logo a" alt="Logo" data-logo>          <!-- se quita solo si no hay logo -->
  <div style="display:grid;gap:20px;position:relative">
    <h1 class="a" style="--i:1">Título</h1>
    <p class="lead a" style="--i:2">Subtítulo</p>
    <p class="q a" style="--i:3">¿La pregunta central?</p>
  </div>
  <div class="historia a" style="--i:4"></div>       <!-- se llena con los capítulos -->
  <div class="date">Mes año</div>
</section>
```

### 3.2 Diagrama Hoy / Propuesta · listo

**Para qué:** explicar un sistema o proceso con recuadros y flechas, y comparar cómo
es hoy con cómo será. Es el corazón de la skill.

**Qué hace en pantalla:**

| Interacción | Resultado |
|---|---|
| Botón Hoy / Propuesta | Cambia de vista |
| Filtros por audiencia | Resaltan solo la ruta de ese consumidor y muestran su explicación abajo |
| Pulsar un recuadro | Muestra abajo qué significa (glosario) |
| → en la vista inicial | Si los recuadros tienen `paso`, el diagrama se arma pieza a pieza (patrón del video de Databricks) |
| Flechas | Se mueven suavemente para mostrar la dirección del flujo |

**Marcado:**

```html
<div class="diagrama a" style="--i:2" data-diagrama="compras" data-vista="hoy"></div>
```

**Datos** (`datos.diagramas.<id>`):

```json
{
  "titulo": "Proceso de compras",
  "ancho": 1152, "alto": 400,
  "filtros": [["todo", "Todo"], ["fin", "Finanzas"]],
  "vistas": {
    "hoy": {
      "etiqueta": "Hoy", "tono": "hoy",
      "grupo": {"x": 392, "y": 60, "w": 400, "h": 220, "t": "Área de compras"},
      "banda": {"x": 392, "y": 14, "w": 400, "h": 34, "t": "Reglas", "s": "montos · plazos", "paso": 4},
      "recuadros": {
        "oc":  {"x": 604, "y": 100, "w": 170, "h": 70, "t": "Orden de compra", "s": ["se digita en el ERP"], "tipo": "normal", "paso": 1},
        "fin": {"x": 896, "y": 20, "w": 256, "h": 72, "t": "Finanzas", "s": ["paga"], "tipo": "consumidor"}
      },
      "flechas": [["oc", "fin", "fin mal"]],
      "insignias": [["oc", "doble digitación", "alerta"]],
      "textos": {"todo": "Lo que se lee sin filtro.", "fin": "Lo que se lee con el filtro Finanzas."},
      "glosario": {"oc": "Orden de compra: el documento que se envía al proveedor."}
    },
    "propuesta": { "…": "misma forma, con tono prop" }
  }
}
```

| Campo | Qué es |
|---|---|
| `x, y, w, h` | Posición y tamaño en un lienzo de 1152 de ancho. Consumidores a la derecha (x 896, ancho 256) |
| `t`, `s` | Título y líneas de subtítulo (máximo 2 o 3 líneas cortas) |
| `tipo` | `normal`, `alerta`, `error`, `bien`, `fuerte` (relleno sólido), `extra` (morado, para algo transversal como el código), `consumidor` (texto a la izquierda), `retira` (punteado gris), `transversal` (barra de una línea) |
| `arriba` | Opcional. Título y subtítulo en una línea arriba a la izquierda: para un recuadro que contiene otros |
| `paso` | Opcional. En la vista inicial, el recuadro aparece en ese clic |
| `filtros` (en un recuadro) | Opcional. Mantiene encendido el recuadro con esos filtros aunque no tenga flechas |
| `flechas` | `[de, a, "filtros que la resaltan", forma, paso, y]`. Si incluye `mal`, se pinta con el color del problema |
| Forma de la flecha | Vacía: curva automática · `arco`: por arriba · `bajo`: curva por debajo · `baja`: sale por abajo y entra por la izquierda · `abajo`: baja, cruza y entra por la izquierda (la `y` del recorrido es el sexto valor) · `arriba` · `vuelta` |
| `alto_max` (en el diagrama) | Opcional. Alto máximo en pantalla, en px, cuando comparte la lámina con otros elementos |
| `explicacion: false` (en el diagrama) | Opcional. Quita el cuadro de explicación de abajo |
| `grupo` | Recuadro punteado que agrupa; su etiqueta va dentro, arriba a la izquierda |
| `banda` | Barra transversal sobre el grupo (por ejemplo, gobierno). En el glosario es `__banda` |
| `insignias` | Etiqueta sobre un recuadro: `[id, texto]` o `[id, texto, "alerta"]` |
| `textos` | Explicación de cada filtro. `todo` es la que se ve al entrar |
| `glosario` | Qué significa cada recuadro, en lenguaje de negocio |

**Reglas:** máximo unos 12 recuadros por vista; nombres de negocio, no técnicos; la
explicación de cada recuadro en una o dos frases; ninguna flecha cruza un recuadro
(si lo hace, mueve el recuadro o usa otra forma de flecha).

### 3.3 Tarjetas · listo

**Para qué:** hallazgos o "Lo que sigue" (pasos numerados en orden de decisión).
**Pide:** número, ícono, título corto y una línea. Entre 3 y 6 tarjetas.

```html
<div class="tarjetas" style="--cols:3">
  <div class="tarjeta" data-step="1"><div class="n">1</div><span class="ico" data-ico="check"></span><b>Aprobar el enfoque</b><span>una línea</span></div>
</div>
```

Íconos disponibles (todas las láminas): `layers users clock code check coins shield doc scale target chat grid flag mail`.

### 3.4 Gracias · listo

**Para qué:** cerrar con la marca y abrir preguntas. **Pide:** 3 o 4 ideas a recordar.

```html
<section class="slide thanks" data-name="gracias">
  <h1 class="a" style="--i:1">Gracias</h1>
  <div class="bar a" style="--i:2"></div>
  <p class="a" style="--i:3">¿Preguntas?</p>
  <div class="pillars a" style="--i:4"><span>Idea 1</span><span>Idea 2</span></div>
  <!-- opcionales: <div class="dot"></div> círculo de acento · <div class="logobox"><img data-logo alt=""></div> · <div class="web">sitio.com</div> -->
</section>
```

### 3.5 Problema → solución · listo

**Para qué:** encadenar cada problema con su solución, una fila por clic.
**Pide:** problema en pocas palabras, solución en negrita y una línea. Entre 3 y 6
filas (con más filas, pasa a dos columnas con `--cols:2` y textos más cortos).

```html
<div class="leyenda a" style="--i:2"><span class="lp">Lo que pasa hoy</span><span class="la">→</span><span class="ls">Cómo lo resolvemos</span></div>
<div class="pslist" style="--cols:1">
  <div class="ps" data-step="1">
    <div class="pb"><span class="ico" data-ico="doc"></span><span>Doble digitación</span></div>
    <span class="arr">→</span>
    <div class="so"><b>Registro único</b><span>la orden se crea una vez</span></div>
  </div>
</div>
```

### 3.6 Consolidación · listo

**Para qué:** mostrar que varias cosas se reducen a una. A la izquierda lo que se
retira, al centro lo que se queda y a la derecha lo que se conecta.

| Clic | Aparece |
|---|---|
| 1 | Lo que se retira, con flechas hacia el centro |
| 2 | Lo que se conecta |
| 3 | Lo que se conecta y es nuevo (destacado), si hay |

```html
<div class="svgcomp scroll-x" data-consolidacion="canales"></div>
<div class="beneficios" data-step="4">   <!-- opcional: franja de beneficios -->
  <div class="beneficio"><span class="ico" data-ico="check"></span>Una solicitud por compra</div>
</div>
```

```json
"consolidaciones": {
  "canales": {
    "titulo": "Canales de solicitud", "alto": 380,
    "izquierda": {"titulo": "Se reemplazan por el portal", "items": [["Correo", "solicitudes sueltas"]]},
    "centro": {"t": "Portal", "s": "pide y aprueba", "s2": "solicitud · estado · reglas"},
    "derecha": {"titulo": "Se conectan", "items": [["ERP", "registra la orden"], ["Tablero", "nuevo", true]]}
  }
}
```

El tercer valor `true` en un elemento de la derecha lo destaca y lo deja para el clic 3.
Máximo unos 6 elementos por lado. El nombre del centro, corto (hasta 12 letras).

### 3.7 Proceso por pasos · listo

**Para qué:** recorrer un proceso con →. Arriba, botones con cada paso (se puede
saltar a uno); al medio, la cadena de pasos que se va armando; abajo, la leyenda del
paso actual.

```html
<div class="proceso a" style="--i:2;display:grid;gap:14px" data-proceso="compra"></div>
```

```json
"procesos": {
  "compra": {
    "inicio": "Pulse → para recorrer una compra de principio a fin.",
    "pasos": [["Pide en el portal", "El área llena una sola solicitud.", "doc"]]
  }
}
```

Cada paso es `[título corto, explicación de una frase, ícono opcional]`. Entre 3 y 6
pasos.

Para un proceso con dibujo propio, agrega `"diagrama": "<id>"`: en vez de la cadena se
dibuja ese diagrama (de una sola vista, con `paso` en sus recuadros y flechas,
`explicacion: false` y `alto_max`), entre los botones y la leyenda. Con
`"solo_leyenda": true` no dibuja nada al medio.

### 3.8 Rutas hacia una fuente · listo

**Para qué:** varias formas de entrar (canales, herramientas) que llegan a una misma
fuente. Una ruta por clic; al final, lo que ya se probó.

```html
<div class="svgcomp scroll-x" data-rutas="pedidos"></div>
```

```json
"rutas": {
  "pedidos": {
    "origen": {"t": "Quien pide", "s": ["correo, Teams", "o el portal"]},
    "rutas": [
      {"t": "Portal web", "s": "formulario completo", "etiqueta": "recomendado", "puerta": "por", "destacada": true},
      {"t": "Correo", "s": "se lee y se convierte", "etiqueta": "a evaluar", "puerta": "lec", "tono": "extra"}
    ],
    "puertas": {"por": {"t": "Portal", "s": ["valida las reglas"], "recomendada": true},
                "lec": {"t": "Lectura automática", "s": ["convierte el correo"]}},
    "fuente": {"t": "Registro único", "s": ["de compras"]},
    "final": {"t": "ERP", "s": ["orden", "oficial"]},
    "nota": "con los permisos de quien pide",
    "validado": {"titulo": "Probado con el área piloto",
                 "items": [[true, "Una solicitud de prueba llegó al ERP"], [false, "Falta: conectar Teams"]]}
  }
}
```

| Campo | Qué es |
|---|---|
| `rutas` | Cada forma de entrar. `letra` es opcional (A, B, C… por defecto) |
| `puerta` | Paso intermedio por el que pasa la ruta. Sin puerta, la ruta va directo a la fuente. Una puerta puede llevar `"tono": "extra"` (morado) o `"y"` para fijar su altura |
| `final` | Opcional: lo que está detrás de la fuente |
| `nota` | Opcional: etiqueta bajo la fuente |
| `validado` | Opcional: lo que ya se probó (`true`) y lo que falta (`false`). Aparece en el último clic |

Máximo 4 rutas. Las puertas aparecen junto con la primera ruta que las usa.

### 3.9 Cifra clave · listo

**Para qué:** que un número cuente la historia. De 1 a 4 cifras por lámina; cada una
debe estar en `respaldo.md`.

```html
<div class="cifras centrar" style="--cols:3">
  <div class="cifra" data-step="1"><div class="valor">70<small>%</small></div><b>reportes migrados</b><span>84 de 120</span><span class="tag t-prop">según el plan</span></div>
</div>
```

Para una sola cifra enorme con su explicación al lado:

```html
<div class="cifra sola centrar"><div class="valor">6<small>h</small></div><div><b>de atraso en el cierre</b><span>tres informes afectados</span></div></div>
```

La etiqueta usa `t-prop` (bien), `t-warn` (riesgo) o `t-hoy` (problema), siempre con
texto: el color nunca va solo.

### 3.10 Línea de tiempo · listo

**Para qué:** mostrar el recorrido de un proyecto o de un incidente. De 3 a 6 hitos.

```html
<div class="linea centrar">
  <div class="hito hecho"><span class="fecha">Sep</span><b>Piloto</b><span>un área, sin diferencias</span></div>
  <div class="hito ahora" data-step="1"><span class="fecha">Nov</span><b>Migración masiva</b><span>84 reportes listos</span></div>
  <div class="hito viene" data-step="2"><span class="fecha">Ene</span><b>Reportes de cierre</b><span>coinciden con el cierre</span></div>
</div>
```

| Estado | Se ve |
|---|---|
| `hecho` | Punto lleno, color de propuesta |
| `ahora` | Punto grande con el color de marca y la palabra "hoy" junto a la fecha |
| `viene` | Punto punteado, texto atenuado |

En "Decidir" no van fechas; en "Informar avance" y "Reportar un incidente" sí.

### 3.11 Comparar opciones · listo

**Para qué:** elegir entre 2 o 3 opciones con 3 a 5 criterios. Una fila por clic; la
columna recomendada queda resaltada con la etiqueta "Recomendada".

```html
<table class="comparar centrar a" style="--i:2" data-rec="2">
  <thead><tr><th></th><th>Opción A<span>una línea</span></th><th>Opción B<span>una línea</span></th></tr></thead>
  <tbody>
    <tr data-step="1"><th>Riesgo</th><td><i class="no"></i>alto</td><td><i class="si"></i>bajo</td></tr>
  </tbody>
</table>
```

- `data-rec`: número de la opción recomendada (1 = la primera). Sin él, ninguna se resalta.
- `<i class="si">`, `<i class="no">`, `<i class="medio">` ponen ✓, ✗ y ~ en un círculo de
  color, **siempre seguidos de una palabra**.

### Utilidad: centrar

Agrega la clase `centrar` a un componente para que quede centrado verticalmente en el
espacio libre de la lámina (útil cuando hay poco contenido).

---

## 4. Datos generales (`contenido.html`)

Al final de `contenido.html` va un bloque:

```html
<script type="application/json" id="datos">
{
  "titulo": "Texto de la pestaña",
  "capitulos": ["Situación", "Propuesta", "Lo que sigue"],
  "temas": [
    {"nombre": "Cómo compramos hoy", "laminas": ["inicio", "hoy"], "minutos": 3,
     "mensaje": "Lo que la audiencia debe recordar", "cierre": "La frase que cierra el tema"}
  ],
  "notas": {"hoy": "Guion de la lámina 'hoy'."},
  "diagramas": {}
}
</script>
```

- `capitulos` alimenta la barra inferior y la portada.
- `temas` y `notas` salen del guion y alimentan la ventana de notas (tecla N).
- `logo` lo pone `armar.py` desde el tema de marca; no se escribe a mano.

---

## 5. Scripts

| Script | Qué hace |
|---|---|
| `scripts/armar.py <carpeta> [--tema claro\|oscuro\|<carpeta-marca>]` | Une motor, tema, logo y contenido en `index.html`. Si ya existía, mueve el anterior a `versiones/` |
| `scripts/pptx.py <index.html>` | Crea `index.pptx`: una diapositiva por lámina con la imagen exacta; cada clic aparece con animación (desvanecido) en la misma diapositiva. En diagramas con filtros agrega cada recorrido y al final el conjunto completo. Notas del guion con la lista de clics. Opciones: `--una-por-clic` (una diapositiva por clic, sin animaciones) y `--sin-filtros` |
| `scripts/pdf.py <index.html>` | Crea `index.pdf` con una lámina por página. Si ya existía, mueve el anterior a `versiones/` |
| `scripts/validar.py <index.html>` | Revisa UTF-8, caracteres rotos, recursos externos, palabras por lámina (máximo 60), pasos consecutivos (también los que generan los componentes), flechas y glosario del diagrama, que cada componente tenga sus datos, notas por lámina y contraste del tema |
