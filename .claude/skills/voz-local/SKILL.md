---
name: voz-local
description: Turns a script into a free, offline voice-over with Kokoro-82M (open weights, runs on CPU) - WAV + per-sentence timeline + SRT, and optionally a vertical MP4 "raw" that /editar edits like any other. Convierte un guion en voz en off gratis y local con Kokoro-82M - WAV + línea de tiempo + SRT y, si quieres, un crudo vertical MP4 que /editar edita como cualquier otro. Use with /voz-local, or when they say "voice-over", "faceless reel", "narrate this script", "AI voice without paying", "voz en off", "reel sin cara", "narra este guion", "voz con IA gratis".
argument-hint: "<guion.md|.txt|.json> [--slug s] [--voz em_alex|ef_dora|…] [--video --fondo color:#050307|imagen|video]"
---
<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT · edición Starbots de video-editor-architect -->

# /voz-local

Responde en el idioma de `creador.json` → `idioma` (es/en).

Voz en off **gratis y sin internet** (después de bajar el modelo una vez) para reels sin cara, voz sobre B-roll o un
borrador antes de grabar. Usa **Kokoro-82M** (pesos abiertos, Apache-2.0) con **kokoro-onnx** (MIT) en la CPU. No hay
llaves, ni cuentas, ni gasto. El código vive en `herramientas/voz-local/`.

> **No es la voz del creador.** Es una voz sintética. Si el reel se publica con ella, dilo en el caption o en pantalla
> cuando la plataforma lo pida (contenido generado con IA). Nunca se usa para imitar a una persona real.

## 1. Instalar (una vez)

Dónde: en la terminal **de tu compu** (Windows: PowerShell; macOS: Terminal), dentro de la carpeta del repo.

```powershell
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r herramientas/voz-local/requirements.txt
.venv\Scripts\python.exe herramientas/voz-local/descargar_modelos.py
```

```bash
uv venv .venv --python 3.12        # macOS / Linux
uv pip install --python .venv/bin/python -r herramientas/voz-local/requirements.txt
.venv/bin/python herramientas/voz-local/descargar_modelos.py
```

- Si el `.venv` ya existe (lo crea `npm run instalar`), sáltate `uv venv`. `numpy` y `onnxruntime` tienen las mismas versiones que `herramientas/py/requirements.txt`, así que conviven.
- El modelo (~354 MB: `kokoro-v1.0.onnx` + `voices-v1.0.bin`) se baja de las releases de GitHub de kokoro-onnx a `EDITOR_MODELOS/kokoro` (por defecto `~/.cache/video-editor/modelos/kokoro`), **nunca al repo**, y se verifica con sha256. `--revisar` solo dice qué falta.
- Si estás dentro del sandbox de Claude Code y la descarga falla por red, corre ese comando tú en tu terminal.

## 2. Guion

Un `.md` o `.txt` con **solo lo que se dice**, o un `.json` con `{"segmentos": [{"id": "F01", "texto": "…"}]}`. En el `.md` no se leen los encabezados `#`, las citas `>`, las tablas, los bloques de código, los comentarios `<!-- -->` ni una etiqueta en negrita al inicio de la línea (`**Gancho:** …`); las viñetas y todo lo demás sí se leen. Lo ideal: el `.voz.md` que deja `/guion` (con el gancho de `/ganchos`), no el guion completo con su storyboard.

Pronunciación de marcas y siglas: `biblioteca/pronunciacion.json` (opcional) con `{"reemplazos": {"Starbots": "Stárbots", "API": "a pe i"}}`. Solo cambia cómo se **dice**; el texto del SRT y del timeline queda igual.

## 3. Narrar

```powershell
.venv\Scripts\python.exe herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema
.venv\Scripts\python.exe herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema --video --fondo color:#050307
```

(macOS: `.venv/bin/python …`). Voces: `--voces` las lista. Español: `em_alex` (hombre, por defecto), `ef_dora` (mujer), `em_santa` (hombre). Inglés: `af_heart`, `af_bella`, `am_michael`, entre otras. La voz y la velocidad por defecto salen de `creador.json` → `voz_local`. Para reels: `--velocidad` entre 1.0 y 1.15; `--pausa` 0.2–0.35 s.

Sale en `narraciones/<slug>/` (ignorada por git):

| Archivo | Qué es |
|---|---|
| `narracion.wav` | Mono, 24 kHz, PCM 16 bits, pico a −1 dBFS (el render final la deja a −14 LUFS) |
| `narracion.timeline.json` | Frase por frase: texto, texto hablado, `desde`/`hasta`/`duracion` en segundos, voz, velocidad, sha256 de los modelos |
| `narracion.srt` | Un cue por frase |
| `narracion.mp4` | Con `--video`: 1080×1920, 30 fps, H.264 + AAC 48 kHz; la voz sobre el fondo (color, imagen o video en loop) |
| `frases/` | Caché por frase: si cambias una línea del guion, solo esa se vuelve a sintetizar |

Nunca se recorta ni se acelera una frase para que "quepa": solo se quita el silencio digital de sus orillas.

## 4. Editar el reel

El `narracion.mp4` es un **crudo** más:

```bash
npx tsx herramientas/editar.ts narraciones/<slug>/narracion.mp4 --slug <slug>
```

Pasa por todo el pipeline (whisper mide las palabras, cortes, subtítulos, director, render). Como no hay cara, la etapa
`cara` avisa que no vio ninguna: es normal; los stickers van a la banda baja. Lo que da vida a un reel sin cara son los
**inserts**: B-roll propio, capturas, demos (`/grabar-demo`), motion graphics o B-roll generado con modelos abiertos
(`/broll-ia`). Pon el fondo más simple (`color:#050307`) y deja que los inserts hagan el trabajo.

## Reglas

- No llama a ningún servicio para sintetizar. Si alguien pide una voz de pago (ElevenLabs u otra), eso es gasto: se pide un sí con `--si-gasto` como dice `CLAUDE.md`, y no es parte de esta skill.
- No clona voces. Kokoro trae voces fijas; no se entrena con la voz de nadie.
- Licencias: pesos Kokoro-82M Apache-2.0 (hexgrad), kokoro-onnx MIT (thewh1teagle); textos en `third_party/licenses/`. Según su ficha, Kokoro se entrenó solo con audio permisivo o sin copyright (incluido audio sintético y audio CC BY, que la ficha acredita): [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M).
- Códigos de salida: 0 bien · 1 fallo interno · 2 argumentos, guion o modelos que faltan · 3 ffmpeg o descarga fallaron.
