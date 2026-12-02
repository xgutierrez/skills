# skills

Todas mis skills para agentes de IA en un solo repositorio: lo personal y lo de cada
empresa. En mi Mac solo clono este repositorio.

Cada empresa tiene su carpeta en `empresas/`, con exactamente lo que va en el
repositorio de esa empresa. `sincronizar-empresa.sh` la publica allí para que la use
su equipo, y trae de vuelta lo que el equipo mejore.

| Carpeta | Qué va | Dónde se usa |
|---|---|---|
| `personal/` | Lo que solo me sirve a mí: mi forma de escribir correos, `guardar-en-skill` | Mis equipos y mis cuentas de Claude y ChatGPT |
| `empresas/pronaca/` | El estándar de datos y las skills de Pronaca, con su perfil | Mi Mac y el repositorio de Pronaca, para todo el equipo |
| `marcas/` | La marca de cada empresa (colores, tipografía, logos) para mis presentaciones | Solo mi Mac: no se publica en la empresa ni va en los `.zip` |

## Instalar en el Mac

```bash
git clone https://github.com/xgutierrez/skills.git ~/Documents/RepoPersonal/skills
~/Documents/RepoPersonal/skills/instalar.sh
```

| Herramienta | Cómo le llegan las skills |
|---|---|
| Claude Code | Pronaca por `~/.claude/skills`; personal por la cuenta de Claude |
| Cursor y Grok | Leen `~/.claude/skills` y `~/.agents/skills`: les llega todo |
| Codex y ChatGPT de escritorio | Personal por `~/.agents/skills` (Pronaca con `--codex`) |
| App de Claude y ChatGPT web | Los `.zip` de `./crear-zips.sh`, solo de `personal/` |

Cada skill se enlaza en una sola carpeta para que ninguna herramienta la vea dos
veces.

## Publicar una empresa en su repositorio

La primera vez, con el repositorio de la empresa creado y **vacío**:

```bash
git remote add empresa-pronaca <url del repositorio de pronaca>
./sincronizar-empresa.sh pronaca subir
```

Después:

| Quiero | Comando |
|---|---|
| Que el equipo reciba mis cambios | `./sincronizar-empresa.sh pronaca subir` |
| Traer lo que mejoró el equipo | `./sincronizar-empresa.sh pronaca traer` |

Si `subir` es rechazado, es que el equipo subió algo: ejecuta `traer` y luego
`subir`. Nunca se fuerza un push.

El repositorio de la empresa solo recibe `empresas/<empresa>/`: nada de `personal/`
llega allí.

## Si `instalar.sh` dice OMITIDO

`OMITIDO` significa que en `~/.claude/skills` o `~/.agents/skills` ya hay una carpeta
con ese nombre que **no es un enlace a este repositorio** (por ejemplo, una copia que
quedó de los repositorios anteriores). El script no la toca por seguridad.

```bash
./instalar.sh --reemplazar
```

Mueve lo viejo a un respaldo (`~/.respaldo-skills/<fecha-hora>/`, el mensaje dice la
ruta exacta) y deja en su lugar el enlace a la última versión. No borra nada. Sirve
igual para Claude Code, Cursor y Grok, porque todos leen esas dos carpetas. Abre una
sesión nueva después: las skills se leen al iniciar.

Con la skill ya enlazada, `git pull` basta para tener siempre la última versión.

## Cómo funciona todo (para retomar el tema)

```
GitHub xgutierrez/skills  (privado, un solo repo)
├── personal/            ──> ~/.agents/skills ──> Cursor, Grok, Codex
│                        └─> .zip (crear-zips.sh) ──> app de Claude / ChatGPT web
└── empresas/pronaca/    ──> ~/.claude/skills ──> Claude Code, Cursor, Grok
        │
        └── sincronizar-empresa.sh subir/traer (git subtree)
                    │
                    ▼
GitHub xgutierrez/skills-pronaca  (solo lo de Pronaca)
        └──> PC de Pronaca (Windows): clon en %USERPROFILE%\.cursor\skills\
```

Decisiones tomadas y por qué:

| Decisión | Motivo |
|---|---|
| Un solo repo en mi Mac con `personal/` y `empresas/` | Un único lugar que administrar |
| Repo aparte `skills-pronaca` con solo lo de Pronaca | El equipo recibe el estándar sin mis cosas personales; sirve de respaldo si salgo de la empresa |
| `git subtree` para publicar la carpeta de Pronaca | Un solo clon, sin copiar archivos a mano |
| Cada skill se enlaza en una sola carpeta | Cursor y Grok leen varias carpetas; así no salen repetidas |
| Windows sin enlaces: se clona dentro de `.cursor\skills` | Los enlaces simbólicos en Windows exigen permisos |
| Zips solo de `personal/`, descripción de 200 caracteres como máximo | La app de Claude lo exige; lo de Pronaca no se sube a cuentas personales |
| Eliminé la skill `correos-base` y la sincronización de copias | Era demasiado complejo; lo personal vive en un solo sitio |

Estado al 26-nov-2026: ambos repos publicados en GitHub; 12 skills de Pronaca; 2
personales (`mi-estilo-correos`, `guardar-en-skill`). Pendiente: confirmar con
Pronaca si el repo del equipo puede vivir en su Azure DevOps (basta cambiar la URL del
remoto `empresa-pronaca`).

## Subir las skills personales a la app de Claude y a ChatGPT

```bash
./crear-zips.sh
```

Deja un `.zip` por skill en `dist/<fecha>/`, y comprueba antes que cada descripción
tenga como máximo 200 caracteres (límite de la app de Claude).

- Claude: Customize → Skills → + → Create skill → Upload a skill.
- ChatGPT: Plugins → Skills → Create → Upload from your computer (si tu plan lo
  permite).

## Mejorar una skill

1. Abre este repositorio en Cursor o Claude Code y pide el cambio (o "guarda esto en
   una skill").
2. Revisa el diff, haz commit y push.
3. Si es de una empresa: `./sincronizar-empresa.sh <empresa> subir`.
4. Si es personal y la usas en la app de Claude o ChatGPT: `./crear-zips.sh` y sube
   el `.zip` nuevo.

## Añadir otra empresa

Copia `empresas/pronaca/` como `empresas/<empresa>/`, cambia `empresa/perfil.md` e
`identificadores.md`, quita las skills que solo sirven en Pronaca y publícala con
`sincronizar-empresa.sh`.

## Estructura

```
skills/
├── instalar.sh              enlaza todo en el Mac
├── crear-zips.sh            .zip de personal/ para Claude y ChatGPT
├── sincronizar-empresa.sh   publica o trae empresas/<empresa> con git subtree
├── personal/                mis skills
└── empresas/
    └── pronaca/             lo que ve el repositorio de Pronaca
        ├── empresa/         perfil, identificadores, avisos
        └── skills/          12 skills
```

Este repositorio es **privado**: `empresas/*/empresa/identificadores.md` tiene
información interna. Nunca se guardan contraseñas ni tokens.
