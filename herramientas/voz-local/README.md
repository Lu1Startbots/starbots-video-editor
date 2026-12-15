# Voz local (edición Starbots)

Narración gratis y sin internet con [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (pesos Apache-2.0) vía
[kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT). Guía completa: la skill `/voz-local`
(`.claude/skills/voz-local/SKILL.md`).

| Archivo | Para qué |
|---|---|
| `requirements.txt` | Paquetes de Python (van al mismo `.venv` del proyecto) |
| `descargar_modelos.py` | Baja y verifica (sha256) los ~354 MB del modelo a `EDITOR_MODELOS/kokoro`; `--revisar` solo informa |
| `narrar.py` | Guion → `narraciones/<slug>/narracion.wav` + `.timeline.json` + `.srt` (+ `.mp4` con `--video`) |

Los modelos nunca se guardan en el repo. Licencias completas: `third_party/licenses/hexgrad-Kokoro-82M.txt` y
`third_party/licenses/thewh1teagle-kokoro-onnx.txt`.

---

Free, offline narration with Kokoro-82M through kokoro-onnx. Full guide: the `/voz-local` skill. Models are downloaded
on demand to `EDITOR_MODELOS/kokoro` (default `~/.cache/video-editor/modelos/kokoro`) and verified by sha256; they are
never committed.
