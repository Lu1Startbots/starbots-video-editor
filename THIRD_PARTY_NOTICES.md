# Avisos de terceros · Third-party notices

**starbots-video-editor** (edición Starbots) se basa en
[video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) de **Enrique Rocha
(@soyenriquerocha)**, licencia MIT, e incorpora ideas y trabajo de los proyectos de abajo. Cada licencia completa está en
`third_party/licenses/<owner>-<repo>.txt`.

*starbots-video-editor (Starbots edition) is based on video-editor-architect by Enrique Rocha (@soyenriquerocha), MIT
license, and incorporates ideas and work from the projects below. Each full license text is in `third_party/licenses/`.*

## Lo que se incorporó · What was incorporated

| Proyecto · Project | Autor · Author | Licencia · License | Commit / pin | Qué se tomó · What was taken | Dónde · Where |
|---|---|---|---|---|---|
| [soyenriquerocha/video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) | Enrique Rocha (@soyenriquerocha) | MIT | `ac8e7d8dd3c8e51830cc060f3c2d507c5ab108ee` | **Todo el proyecto base**: motor, herramientas, skills, estilos, pruebas, documentación y banners de funciones. Los avisos de autor, el bloque `marca-agua` y los encabezados `id: er-2f298797` se conservan sin cambios | Todo el repo; licencia en `LICENSE` y `third_party/licenses/soyenriquerocha-video-editor-architect.txt` |
| [liamrjohnston/hook-master-skill](https://github.com/liamrjohnston/hook-master-skill) | Liam Johnston | MIT | `287053a825efc992e38653a66fc298925293bf36` | Ideas (reescritas en español, sin copiar texto): dos trabajos del gancho, 4 fallas, panel de espectadores, formatos, movimientos para tramos muertos, reglas de honestidad | `.claude/skills/ganchos/`, `.claude/skills/guion/` |
| [arhamhi/hooksmith](https://github.com/arhamhi/hooksmith) | Hooksmith contributors | MIT | `1a1c13c313fe7c314233fccb2aa6bd2e8564373e` | Ideas (reescritas): gancho como sistema, open loop, rehook, texto vs. voz, anti-patrones, archivo de configuración del creador | `.claude/skills/ganchos/` |
| [PostPlusAI/hook-skills](https://github.com/PostPlusAI/hook-skills) | PostPlusAI | Apache-2.0 | `c67f1cb84ccd283697b7a56d683c9b2c0deac4d8` | Ideas (reescritas): mecanismos de gancho y rasgos de un primer cuadro fuerte. **Modificado** (ver abajo) | `.claude/skills/ganchos/` |
| [Ucmp0001/video-production-skills](https://github.com/Ucmp0001/video-production-skills) | Video Production Skills contributors | MIT | `ea682de6edf7520a73bdd3c69c0f1651729b6ca5` | Ideas (reescritas): guion por pregunta central y mapa de afirmaciones; reglas de B-roll generado (no es evidencia, plan y aprobación de costo, texto en post) | `.claude/skills/guion/`, `.claude/skills/broll-ia/` |
| [evanbaker315/AttentionOS](https://github.com/evanbaker315/AttentionOS) | The AttentionOS Authors | MIT | `2ebb8615641defd38e688e58fef2edc1a0a4e2d0` | Ideas (reescritas): ciclo de contenido con aprendizaje, pilares, brand kit, números respaldados, remix de estructura | `.claude/skills/guion/references/plan-y-ciclo.md` |
| [thewh1teagle/kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | thewh1teagle | MIT | `kokoro-onnx==0.6.1` (PyPI); modelos de la release `model-files-v1.1` | Dependencia de Python (no se incluye código); los archivos ONNX se bajan bajo demanda y se verifican con sha256 | `herramientas/voz-local/` |
| [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | hexgrad | Apache-2.0 (pesos) | `kokoro-v1.0.onnx` sha256 `beb0d184…df3a`, `voices-v1.0.bin` sha256 `bca610b8…bf7d` | Modelo de voz. **No se incluye en el repo**: lo baja `descargar_modelos.py` a la carpeta de modelos del usuario | `herramientas/voz-local/` |
| Proyecto propio de narración de Starbots | Starbots | MIT | — | Lógica de síntesis por frases, recorte de silencio, pausas, normalización y timeline, reescrita para este editor | `herramientas/voz-local/narrar.py` |
| Plugin interno de estudio de video de Starbots | Starbots | MIT | — | Ideas: clases de evidencia, storyboard, QA con capturas, reglas de plan semanal | `.claude/skills/guion/`, `.claude/skills/ganchos/` |
| Marca Starbots (logos) | Starbots | Marca de Starbots: uso tal cual como marca de agua de esta plantilla | — | Símbolo y lockup en PNG | `biblioteca/marca/`, `assets/brand/` |

### Aviso de modificación (Apache-2.0, sección 4.b) · Modification notice

Las ideas tomadas de **PostPlusAI/hook-skills** (Apache-2.0) fueron **modificadas** por Starbots el 2026-12-15:
traducidas al español, resumidas, reorganizadas y adaptadas a este editor. No se incluye ningún archivo de ese
repositorio. Licencia completa: `third_party/licenses/PostPlusAI-hook-skills.txt`.

*Ideas taken from PostPlusAI/hook-skills (Apache-2.0) were **modified** by Starbots on 2026-12-15: translated into
Spanish, summarized, reorganized and adapted to this editor. No file from that repository is included.*

## Dependencias que se instalan aparte · Dependencies installed separately

Estas no viven en el repo; las instala el usuario y cada una trae su licencia:

| Paquete | Licencia | Para qué |
|---|---|---|
| `kokoro-onnx` | MIT | Voz local |
| `onnxruntime` | MIT | Correr el modelo ONNX en la CPU |
| `numpy` | BSD-3-Clause | Audio |
| `soundfile` | BSD-3-Clause | Leer y escribir WAV |
| Dependencias de Node y Python del proyecto base | Ver `package.json`, `package-lock.json`, `herramientas/py/requirements.txt` y la sección de licencias del README (Remotion tiene su propia licencia) | Motor del editor |

## Material de la biblioteca · Library material

Fuentes, stickers, logos, SFX y memes de `biblioteca/` tienen su fila (licencia, URL, fecha, sha256) en
`biblioteca/LICENCIAS.md`, como en el proyecto original.

## Referencias que solo se enlazan · Linked only

Los modelos de imagen y video de `.claude/skills/broll-ia/references/modelos-y-licencias.md` (Wan, Mochi, LTX-Video,
HunyuanVideo, CogVideoX, FLUX.1, Stable Diffusion) y [ComfyUI](https://github.com/comfyanonymous/ComfyUI) solo se
enlazan: este repo no incluye ni descarga su código ni sus pesos.
