<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1334" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1334" width="120"></p>

# ARA 1334 — Taller de Literatura

**Un escritorio salmón que convierte una inspiración literaria en un plan de proyecto — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1334/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1334 crea proyectos inspirados en literatura. Dale una inspiración (obra, autor y/o tema), una forma (cuento, novela corta, obra de teatro, ensayo o colección), un tono, restricciones y un número de días, y dispone de forma determinista:

- 5 ideas de título construidas desde tu tema
- Una estructura (capítulos/escenas/secciones/piezas) con la función narrativa de cada unidad y su meta de palabras — las metas suman exactamente el total de la forma
- Un prompt de escritura para cada día, en fases explorar → borrador → profundizar → revisar → pulir, con fechas, metas de palabras y minutos de sesión
- Una lista de revisión, incluida transformar (no copiar) la inspiración

La página web es un escritorio salmón oscuro: hojas rayadas superpuestas muestran el título de trabajo, la estructura y el prompt de hoy, y el formulario regenera todo el plan en pantalla. Interfaz completa en inglés (por defecto), portugués y español, con selector visible y preferencia guardada.

## Interfaz

![ARA 1334](assets/print.png)

## Gráfico generado por el propio código

Metas diarias de palabras (barras) y progreso acumulado (línea) del proyecto demo:

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas — solo la biblioteca estándar de Python 3.

```bash
./bin/ara1334 demo                          # demo determinista sin conexión (fecha fija 2026-12-17)
./bin/ara1334 demo --lang es                # también: --lang pt
./bin/ara1334 create exemplo/projeto.json   # plan desde tu propio JSON
./bin/ara1334 grafico assets/grafico.svg
./bin/ara1334 serve                         # http://127.0.0.1:13340
make check
```

Entrada de ejemplo (`exemplo/projeto.json`):

```json
{"inspiration": {"work": "Dom Casmurro", "author": "Machado de Assis",
                 "theme": "jealousy and unreliable memory in a coastal town"},
 "form": "novella", "tone": "melancholic",
 "constraints": ["first-person narrator", "letters as documents"],
 "days": 14, "session_minutes": 45, "start_date": "2026-12-17"}
```

Formas: `short_story` cuento (6.000 palabras), `novella` novela corta (30.000), `play` obra de teatro (12.000), `essay` ensayo (5.000), `collection` colección (18.000). Tonos: `lyrical`, `ironic`, `dark`, `hopeful`, `playful`, `melancholic`. Días: 1–90. Una entrada no válida falla con un error claro que nombra el campo y los valores aceptados.

## Salida de la demo (real)

```text
ARA 1334 — Literature Atelier (demo, 2026-12-17)
Inspired by: Dom Casmurro · Machado de Assis · novella · melancholic · 14 days (2026-12-17 → 2026-12-30) · 30000 words · ~2143 words/day
Constraints: first-person narrator; letters as documents; no chapter over 4,500 words

Title ideas:
  · The Last Jealousy and unreliable memory of the Season
  · The Jealousy and unreliable memory Papers
  · What the jealousy and unreliable memory Kept
  · An Inventory of jealousy and unreliable memory
  · Notes on jealousy and unreliable memory

Structure:
  1. Chapter 1 — Opening hook — 3177 words
     Opening hook — a concrete image that poses the central question
  2. Chapter 2 — Inciting incident — 3529 words
     Inciting incident — the event that breaks the ordinary world
  3. Chapter 3 — Escalation — 3882 words
     Escalation — each choice raises the cost of the theme
  4. Chapter 4 — Midpoint turn — 4235 words
     Midpoint turn — new information reverses what seemed true
  5. Chapter 5 — Complication — 4059 words
     Complication — the constraint bites and options narrow
  6. Chapter 6 — Crisis — 4412 words
     Crisis — the hardest choice, with no clean way out
  … (daily prompts for 14 days + revision checklist)
```

## API (solo local, 127.0.0.1:13340)

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1334", "porta": 13340}` |
| `GET /api/demo` | Plan demo en JSON (acepta `?lang=pt` / `?lang=es`) |
| `POST /api/create` | JSON del proyecto (mismo formato del ejemplo, más `"lang"` opcional) → plan completo; `400` con `error` claro si la entrada no es válida |

## Pruebas

```bash
make test    # unittest: núcleo, todas las formas, validación, servidor, página trilingüe + READMEs
make check   # pruebas + diff del gráfico (byte a byte) + demo + create en el ejemplo
```

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:13340`, sin peticiones externas, sin CDN, sin telemetría y sin dependencias. Tus temas, restricciones y planes nunca salen de tu máquina.

## Límites honestos

El plan se genera con reglas locales a partir de tus entradas. **No** escribe la obra, no lee el libro inspirador por ti ni sustituye la lectura y la edición humanas — los prompts son andamiaje, y la escritura (y el juicio) son tuyos. Al inspirarte en literatura existente, transforma en vez de copiar y respeta los derechos de autor: citas mínimas y atribuidas, y comprueba la situación de derechos de obras recientes antes de publicar cualquier derivado.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
