# Marca PRONACA para presentaciones

Tema de marca para la skill personal `presentacion`. Las presentaciones son solo
mías, así que la marca vive en `marcas/`: no va en `personal/` (que se empaqueta en
los `.zip`) ni en `empresas/pronaca/` (que se publica en el repositorio del equipo).

| Archivo | Qué es |
|---|---|
| `tema.css` | Colores y tipografía de PRONACA con los nombres de variable de la skill |
| `logos/logo-principal.png` | Logo rojo. Se usa en la portada y arriba a la derecha de cada lámina |

## De dónde sale

- Paleta oficial 2025: rojo `#FA0026`, verde `#004B49`, morado `#6D0957`, naranja
  `#F26B43`, amarillo `#FBAE40`, ámbar `#D9661F`, gris `#F9F9F9` (skill `pronaca-pptx`).
- Logo: el mismo de la presentación de arquitectura de datos (diciembre 2026).

## Ajustes por legibilidad

El rojo `#FA0026` sobre blanco da 4.1:1 y el ámbar `#D9661F` sobre su fondo suave da
3.1:1. No llegan al mínimo de 4.5:1 para texto pequeño. Por eso:

- `--accent` conserva el rojo de marca para áreas grandes (portada, gracias).
- `--hoy` y `--warn` usan el mismo tono oscurecido (`#C8001E`, `#B04A0F`) para texto
  pequeño y etiquetas.

## Trampa conocida

El logo blanco no se veía (salía en blanco). En la lámina roja de gracias se usa el
logo rojo sobre una tarjeta blanca.

## Uso

```bash
python3 <skill>/scripts/armar.py <carpeta> --tema ~/Documents/RepoPersonal/skills/marcas/pronaca
```
