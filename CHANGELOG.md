# Changelog

Todos los cambios de la edición Starbots. El proyecto base es
[video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) de Enrique Rocha (@soyenriquerocha),
MIT, tomado en el commit `ac8e7d8dd3c8e51830cc060f3c2d507c5ab108ee`.

## Sin publicar — 2026-12-16

### Cambiado

- El README principal ahora está en inglés (`README.md`); el español pasa a `README.es.md`. El bloque `marca-agua` del autor original se copia tal cual al final del README en inglés y sigue intacto en el español.

## 1.0.0-starbots — 2026-12-15

Primera versión de **starbots-video-editor**.

### Añadido

- **Marca de agua** en cada reel: símbolo blanco de Starbots, 60 % de opacidad, esquina inferior derecha de la zona segura, activa por defecto. Campo opcional `marca_agua` en la EDL (`src/estilo/marca-agua.ts`, `src/reel/MarcaAgua.tsx`), configurable desde `creador.json` (`armar-edl.ts` lo copia), revisado por `validar.ts` (R11) cuando viene en la EDL. Logo en `biblioteca/marca/` con su fila en `biblioteca/LICENCIAS.md`.
- **Skill `/ganchos`**: diagnóstico de los primeros 3 s (4 fallas, panel de 6 espectadores), 3 ganchos de formatos distintos, open loop, rehook y mapeo a `notas-director.json`.
- **Skill `/guion`**: idea con evidencia (observado / inferido / desconocido), guion con gancho → tensión → payoff → CTA, storyboard, revisión antes de grabar y plan semanal.
- **Skill `/voz-local`** y `herramientas/voz-local/`: voz en off gratis y local con Kokoro-82M (kokoro-onnx), descarga de modelos bajo demanda con sha256, salida WAV + timeline JSON + SRT y crudo vertical MP4 opcional para `/editar`.
- **Skill `/broll-ia`**: plan de B-roll con modelos abiertos (ComfyUI vía starbots-creative-studio), tabla de licencias de modelos, gasto solo con un sí y entrada al reel con `procesar-inserts.ts`.
- `THIRD_PARTY_NOTICES.md` y `third_party/licenses/` con la licencia completa de cada fuente.
- Hero (oscuro/claro, animado/estático, es/en) y banner de la serie Starbots Studio; logos en `assets/brand/`.
- `creador.example.json`: ejemplos de `marca_agua` y `voz_local`.

### Cambiado

- `README.md` y `README.en.md` reescritos con el estándar Starbots (qué hay de nuevo, inicio rápido Windows y macOS, costos, marca de agua, estructura, FAQ, créditos). El bloque `marca-agua` del autor original queda intacto al final del README.
- `LICENSE`: MIT con dos avisos de copyright (original primero, luego Starbots). `NOTICE`: aviso original sin cambios + bloque Starbots debajo.
- `package.json`: nombre, versión, descripción, autor, colaborador original, repositorio. Dependencias sin cambios.
- `CLAUDE.md`, `AGENTS.md`, `docs/skills.md`, `docs/habilidades.es.md` y la skill `/empezar`: secciones de la edición Starbots.
- `.gitignore`: ignora `narraciones/` y deja versionar el logo de la marca de agua.

### Sin cambios

- La lógica del motor (cortes, subtítulos, director, render, QA), las pruebas, las skills originales, los estilos y los banners de funciones.
