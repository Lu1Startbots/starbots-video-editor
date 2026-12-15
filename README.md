<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/hero-dark-static.svg">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="assets/hero-light-static.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Starbots Video Editor: Claude dirige, Remotion renderiza y tu marca firma cada reel" src="assets/hero-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#inicio-rápido"><img src="https://img.shields.io/badge/Claude_Code-Agente-7016EF?style=for-the-badge&logo=claude&logoColor=white&labelColor=050307" alt="Agente para Claude Code"></a>
  <a href="https://www.remotion.dev"><img src="https://img.shields.io/badge/Remotion-4-A252FA?style=for-the-badge&labelColor=050307" alt="Remotion 4"></a>
  <a href="#requisitos-y-costos"><img src="https://img.shields.io/badge/Windows_·_macOS-7016EF?style=for-the-badge&labelColor=050307" alt="Windows y macOS"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licencia-MIT-A252FA?style=for-the-badge&labelColor=050307" alt="Licencia MIT"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-7016EF?style=for-the-badge&labelColor=050307" alt="Español"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/Lang-English-A252FA?style=for-the-badge&labelColor=050307" alt="English"></a>
</p>

<p align="center"><b>Tu estilo de edición, tu guion, tu voz (o una gratis) y tu marca en cada reel. Claude edita; tú apruebas.</b></p>

<p align="center">
Starbots Video Editor es un editor de reels que corres con Claude Code. Entrenas <b>tu</b> estilo de edición (subtítulos, tarjetas de palabra clave, ritmo, cortes, sonido) y Claude edita tus crudos con él: decide qué sale en pantalla y cuándo, los scripts hacen las cuentas y <a href="https://www.remotion.dev">Remotion</a> renderiza el MP4. La edición Starbots le suma lo que pasa <b>antes</b> de editar (guion y gancho), voz en off <b>gratis y local</b> para reels sin cara, B-roll con <b>modelos abiertos</b> sin pagar plataformas caras, y la <b>marca de agua</b> de Starbots en cada reel.
</p>

<p align="center">
Basado en <a href="https://github.com/soyenriquerocha/video-editor-architect">video-editor-architect</a> de Enrique Rocha (@soyenriquerocha), licencia MIT.
</p>

<p align="center">
  <a href="#qué-hay-de-nuevo-en-la-edición-starbots">Qué hay de nuevo</a> ·
  <a href="#así-se-ve">Así se ve</a> ·
  <a href="#inicio-rápido">Inicio rápido</a> ·
  <a href="#qué-hace">Qué hace</a> ·
  <a href="#skills">Skills</a> ·
  <a href="#requisitos-y-costos">Requisitos y costos</a> ·
  <a href="#marca-de-agua">Marca de agua</a> ·
  <a href="#estructura-del-repo">Estructura</a> ·
  <a href="#preguntas-frecuentes">FAQ</a> ·
  <a href="#créditos-y-licencias">Créditos</a> ·
  <a href="#la-serie-starbots-studio">La serie</a>
</p>

---

## Qué hay de nuevo en la edición Starbots

| | video-editor-architect (original) | starbots-video-editor (esta edición) |
|---|---|---|
| Motor de edición (cortes, subtítulos, tarjetas, director, render, QA) | ✅ | ✅ igual, sin cambios en su lógica |
| Estilo entrenado con tus reels o los de otros creadores | ✅ | ✅ |
| **Marca de agua** en cada reel | — | ✅ símbolo de Starbots, activa por defecto, configurable o apagable ([detalles](#marca-de-agua)) |
| **Gancho** de los primeros 3 s | Titular borrador + revisión con `voice.md` | ✅ + `/ganchos`: diagnóstico con 4 fallas, 3 opciones de formatos distintos, rehook y open loop, y todo bajado a `notas-director.json` |
| **Guion y storyboard** antes de grabar | — | ✅ `/guion`: idea con evidencia, guion con gancho → tensión → payoff → CTA, storyboard, revisión y plan semanal |
| **Voz en off** para reels sin cara | — | ✅ `/voz-local`: Kokoro-82M en tu CPU, gratis y sin internet; WAV + timeline + SRT + crudo vertical MP4 |
| **B-roll generado con IA** | — | ✅ `/broll-ia`: plan, licencias y costo de modelos abiertos (ComfyUI) vía [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio), y entrada al reel con `procesar-inserts.ts` |
| Avisos de terceros | `NOTICE`, `biblioteca/LICENCIAS.md` | ✅ + `THIRD_PARTY_NOTICES.md` y `third_party/licenses/` con cada licencia completa |
| Idioma | Español e inglés | Español primero, inglés completo |

## Así se ve

Escribes `/empezar` y el agente te lleva paso a paso, una pregunta a la vez. Después, un reel nuevo va así (recortado):

```text
Tú        /guion "cómo contestar 50 mensajes de clientes en 5 minutos"

Claude    Pregunta central: ¿cómo contesto rápido sin sonar a robot?
          Pilar: herramientas · Formato: maestro · ~35 s · CTA: "comenta PLANTILLA"
          Afirmaciones: "50 mensajes en 5 min" → observado (tu captura del 12/12) ✓
          Storyboard de 5 escenas listo. ¿Lo revisamos con /ganchos?

Tú        /ganchos

Claude    3 opciones (maestro · contrario · prueba primero). Recomiendo la 2:
          Voz: "Deja de contestar uno por uno."
          Titular: "50 mensajes" / "en 5 minutos"
          Primer cuadro: tu bandeja con 50 sin leer → 0 en 2 s.
          Rehook (s 6): "y el truco no es la IA".

Tú        Grabé. /editar entrada/crudo.mp4

Claude    Texto propuesto sin aires ni repeticiones. ¿Lo apruebas?
          ...
          Borrador listo: salida/borrador-v1.mp4 · cumple X de Y reglas (Z N/A)
          Marca de agua de Starbots abajo a la derecha, dentro de la zona segura.
```

Si algo cuesta dinero, Claude te dice cuánto y espera tu "sí" en ese mismo turno.

## Inicio rápido

### Windows (PowerShell)

**Dónde:** todo se corre en **PowerShell de tu compu**. Ábrelo así: tecla Windows → escribe `PowerShell` → Enter.

1. Instala Git, Node.js 24 y Claude Code (una sola vez). Al terminar, **cierra PowerShell y ábrelo otra vez**:

   ```powershell
   winget install --id Git.Git -e
   winget install --id OpenJS.NodeJS.LTS -e
   irm https://claude.ai/install.ps1 | iex
   ```

2. Baja el editor e instala lo que falte (ffmpeg, whisper.cpp y sus modelos, uv y Python, yt-dlp, Chromium, fuentes). `npm run instalar` primero te muestra el plan; `-- --si` lo instala:

   ```powershell
   cd $HOME\Documents
   git clone https://github.com/Lu1Startbots/starbots-video-editor.git mi-editor
   cd mi-editor
   npm ci
   npm run instalar
   npm run instalar -- --si
   ```

3. (Opcional) Voz en off gratis. Baja ~354 MB una sola vez:

   ```powershell
   uv pip install --python .venv\Scripts\python.exe -r herramientas/voz-local/requirements.txt
   .venv\Scripts\python.exe herramientas/voz-local/descargar_modelos.py
   ```

4. Abre Claude Code dentro de la carpeta y escribe `/empezar`:

   ```powershell
   claude
   ```

Detalle de cada pieza y qué cambia en Windows: [docs/instalar-windows.es.md](docs/instalar-windows.es.md).

### macOS (Terminal)

**Dónde:** todo se corre en **Terminal de tu Mac**. Ábrelo así: Cmd + Espacio → escribe `Terminal` → Enter.

1. Instala las herramientas de Apple, [Homebrew](https://brew.sh), Node.js 24 y Claude Code (una sola vez):

   ```bash
   xcode-select --install
   brew install node@24
   echo 'export PATH="/opt/homebrew/opt/node@24/bin:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   curl -fsSL https://claude.ai/install.sh | bash
   ```

2. Baja el editor e instala lo que falte:

   ```bash
   cd ~/Documents
   git clone https://github.com/Lu1Startbots/starbots-video-editor.git mi-editor
   cd mi-editor
   npm ci
   npm run instalar
   npm run instalar -- --si
   ```

3. (Opcional) Voz en off gratis:

   ```bash
   uv pip install --python .venv/bin/python -r herramientas/voz-local/requirements.txt
   .venv/bin/python herramientas/voz-local/descargar_modelos.py
   ```

4. Abre Claude Code y escribe `/empezar`:

   ```bash
   claude
   ```

Detalle de cada pieza: [docs/instalar-macos.es.md](docs/instalar-macos.es.md).

`npm run instalar` solo instala lo que falta. Nunca usa `sudo` ni toca tus llaves; lo que pide contraseña te lo da para que lo corras tú. Después, `npx tsx herramientas/doctor.ts` confirma que todo está.

## Qué hace

### Entrena tu estilo

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-estilo-static.svg">
  <img alt="Tres reels se leen y llenan un perfil de estilo que pasa de en-prueba a aprobado" src="assets/banner-estilo.svg" width="100%">
</picture>

Tú eliges de dónde sale: tus reels publicados (`/aprender-estilo`), creadores que tú nombres (`/entrenar-estilo`) o `base-neutra` para editar hoy y entrenar después. El resultado es un perfil en `estilo/estilos/<id>/` que empieza `en-prueba` y pasa a `aprobado` cuando tú lo dices. Lo que no se pudo medir queda como `N/A`, con lo que falta.

### Guion y gancho antes de grabar *(Starbots)*

`/guion` convierte una idea en un guion con una sola pregunta central, cada afirmación con su clase (observado, inferido, desconocido) y su fuente, gancho → tensión → payoff → un CTA, y un storyboard donde cada frase tiene algo que mostrar. `/ganchos` revisa los primeros 3 segundos con 4 fallas (tarda, confunde, no le importa, no le intriga) y un panel de 6 espectadores, propone 3 ganchos de formatos distintos y deja el titular, las tarjetas y el primer insert listos en `notas-director.json`.

### Cortes sin aires

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-cortes-static.svg">
  <img alt="Se tachan la repetición, la muletilla y el aire, se aprueba el texto y lo demás se junta" src="assets/banner-cortes.svg" width="100%">
</picture>

whisper.cpp transcribe tu crudo en tu compu y Claude te propone el texto sin silencios ni tomas repetidas. Tú lo apruebas antes de cortar nada. Si tu estilo lo pide, la toma se acelera sin cambiar el tono de tu voz. El original no se toca.

### Voz en off gratis *(Starbots)*

¿Reel sin cara o sin tiempo de grabar? `/voz-local` lee tu guion con [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (pesos abiertos, Apache-2.0) en tu CPU: sin llaves, sin cuenta y sin pagar por minuto. Entrega `narracion.wav`, un timeline por frase, un `.srt` y, si quieres, un crudo vertical `narracion.mp4` que `/editar` edita como cualquier otro.

### Subtítulos y tarjetas

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-subtitulos-static.svg">
  <img alt="Subtítulo palabra por palabra, tarjeta de palabra clave y un prompt que se escribe solo" src="assets/banner-subtitulos.svg" width="100%">
</picture>

Subtítulos de 2–3 palabras con el tamaño y la posición de tu estilo, y tarjetas de palabra clave con lo que dices, literal. Cuando dices "le pides a Claude…", aparece una tarjeta de prompt que se escribe sola para que la gente la copie.

### El director

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-director-static.svg">
  <img alt="Pistas de sticker, SFX, insert y demo que se llenan; un meme sale porque el perfil dice sin memes" src="assets/banner-director.svg" width="100%">
</picture>

Claude decide qué entra y cuándo: logos y stickers de tu biblioteca, efectos de sonido sin repetir, tus capturas y demos de pantalla grabadas con `/grabar-demo`. Lo que decide va en `notas-director.json`, y tu perfil gana cuando choca con el borrador.

### B-roll con modelos abiertos *(Starbots)*

Cuando una parte del guion no tiene qué mostrar, `/broll-ia` arma un plan corto de tomas (propósito, modelo, licencia, duración, aspecto y costo), te pide un sí antes de gastar, y la generación corre en [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio) con ComfyUI y modelos de pesos abiertos, en tu GPU o en una alquilada por hora. El resultado entra al reel con `procesar-inserts.ts` como cualquier insert. Un B-roll generado nunca se usa como prueba de algo.

### Render, revisión y marca de agua

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-render-static.svg">
  <img alt="Render a final-v1.mp4, sonoridad a −14 LUFS y validación de zona segura, tiempos y encimados" src="assets/banner-render.svg" width="100%">
</picture>

Remotion renderiza a 1440×2560 (y en 4K si tu crudo es 4K) a −14 LUFS / −1.5 dBTP, con la marca de agua de Starbots encima de todo, dentro de la zona segura. Antes, `validar.ts` revisa la edición con reglas fijas y te dice "cumple X de Y reglas (Z N/A)"; después, QA con hojas de contacto.

### Aprende de tus correcciones

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-aprende-static.svg">
  <img alt="Un pedido de ajuste crea edicion-v3.json sin tocar la v2 y queda literal en el historial del perfil" src="assets/banner-aprende.svg" width="100%">
</picture>

Con `/ajustar "<qué cambiar>"` sale una versión nueva (la anterior queda de solo lectura). Si es una preferencia general, se guarda en tu perfil con tus palabras y la fecha, así el siguiente reel ya arranca con ella.

## Skills

| Skill | Qué hace | Ejemplo |
|---|---|---|
| `/empezar` | Configuración guiada y primer reel | `/empezar` |
| `/guion` *(Starbots)* | Idea con evidencia, guion, storyboard y revisión antes de grabar; plan semanal | `/guion "cómo cobrar por adelantado sin perder clientes"` · `/guion semana` |
| `/ganchos` *(Starbots)* | Diagnostica y escribe el gancho (0–3 s), rehook y open loop, y lo baja al editor | `/ganchos 2026-12-15-cobrar` |
| `/voz-local` *(Starbots)* | Voz en off gratis y local con Kokoro-82M; crudo vertical para `/editar` | `/voz-local guion.md --slug 2026-12-15-cobrar --video` |
| `/broll-ia` *(Starbots)* | B-roll con modelos abiertos: plan, licencias, costo con tu sí, y entrada al reel | `/broll-ia 2026-12-15-cobrar` |
| `/editar` (o "edita este video") | Edita un crudo de principio a fin con un estilo | `/editar entrada/crudo.mp4` |
| `/ajustar` | Aplica tus correcciones a un reel ya editado en una versión nueva | `/ajustar "subtítulos más arriba"` |
| `/aprender-estilo` | Aprende tu estilo de tus reels publicados | `/aprender-estilo` |
| `/entrenar-estilo` | Entrena un estilo nuevo a partir de creadores que tú nombres | `/entrenar-estilo mi-estilo @creador1 @creador2` |
| `/sfx` | Maneja tu biblioteca de efectos de sonido | `/sfx revisar` |
| `/stickers` | Logos de marca y tus propios stickers en PNG | `/stickers logo github` |
| `/grabar-demo` | Graba una demo de pantalla web para usarla como insert | `/grabar-demo https://ejemplo.com` |

### Habilidades de diseño y video (aparte)

No vienen dentro del repo: cada una se instala aparte, con su licencia. En [docs/habilidades.es.md](docs/habilidades.es.md) está para qué sirve cada una y cómo instalarla: las skills oficiales de Remotion, UI UX Pro Max, las de Emil Kowalski, BRAG y Motion Architect. Vienen anotadas en `.claude/settings.json`, pero no se instalan solas: confía en la carpeta y corre `claude plugin install <nombre>@video-editor-architect --scope project` por cada una que quieras.

## Requisitos y costos

| | Windows | macOS |
|---|---|---|
| Guía de instalación | [docs/instalar-windows.es.md](docs/instalar-windows.es.md) | [docs/instalar-macos.es.md](docs/instalar-macos.es.md) |
| Node.js | 24 o más nuevo | 24 o más nuevo |
| También | ffmpeg, whisper.cpp, Python con uv, Chrome | ffmpeg, whisper.cpp, Python con uv, Chrome |
| Claude Code | sí | sí |
| Cara y OCR | Python (RapidOCR + MediaPipe en el `.venv` de uv) | Apple Vision |
| Sandbox de Claude Code | no en Windows nativo (sí en WSL2) | sí |
| Voz local (opcional) | ~354 MB de modelo, CPU | ~354 MB de modelo, CPU |
| B-roll con IA (opcional) | GPU NVIDIA propia o alquilada | GPU alquilada (o Apple Silicon con modelos chicos) |

En Windows nativo las reglas del repo siguen valiendo, pero no hay sandbox que las haga cumplir. Si tus modelos viven en otra carpeta, las guías explican `EDITOR_WHISPER_MODELO`, `EDITOR_VAD_MODELO`, `EDITOR_VAD_CLI` y `EDITOR_MODELOS` (la voz local usa `EDITOR_MODELOS/kokoro`).

### Costos

| Qué | Costo |
|---|---|
| Transcribir, cortar, subtítulos, director, render, QA | **$0** aparte de tu plan de Claude: corre en tu compu |
| `/guion`, `/ganchos` | **$0** aparte de tu plan de Claude |
| `/voz-local` (Kokoro-82M) | **$0**: corre en tu CPU, sin llaves |
| `/broll-ia` en tu GPU | **$0** en dinero (luz y disco) |
| `/broll-ia` en GPU alquilada | Por hora según el proveedor; Claude te dice el estimado y espera tu "sí" |
| Apify (bajar reels con métricas), Gemini (análisis) | Opcionales, de pago; necesitan tu sí y `--si-gasto=<monto>` |

> [!WARNING]
> **Claude nunca lee, imprime ni te pide tus llaves.** Van en `~/.config/claude-editor/.env` y las escribes tú. `npx tsx herramientas/doctor.ts` solo dice si cada una está.

> [!NOTE]
> **Licencia de Remotion:** gratis para personas, organizaciones sin fines de lucro, evaluación y empresas de hasta 3 personas. Las empresas de 4 o más necesitan la Company License de Remotion. Como `render.ts` llama a `renderMedia()`, el render automático puede contar como "automation" en sus términos: consúltalo con Remotion si te aplica. Detalles en [docs/remotion.es.md](docs/remotion.es.md).

## Marca de agua

Cada reel lleva el **símbolo de Starbots en blanco**, a **60 % de opacidad**, en la **esquina inferior derecha de la zona segura** (dentro de x 135–945 · y 220–1600 en la base 1080×1920), encima de todas las capas. Así no la tapan la interfaz de Instagram ni la columna de íconos, y no tapa tu cara ni tus subtítulos.

Se configura en `creador.json` → `marca_agua` (al armar cada edición, `armar-edl.ts` la copia a la EDL):

```json
"marca_agua": {
  "activa": true,
  "logo": "biblioteca/marca/starbots-symbol-white-160.png",
  "opacidad": 0.6,
  "posicion": "abajo-derecha",
  "tamano_px": 64,
  "margen_px": 16
}
```

| Campo | Valores | Por defecto |
|---|---|---|
| `activa` | `true` / `false` | `true` |
| `logo` | PNG relativo a `public/` (pon el tuyo en `biblioteca/marca/` y anota su licencia en `biblioteca/LICENCIAS.md`) | `biblioteca/marca/starbots-symbol-white-160.png` |
| `opacidad` | 0.05–1 | 0.6 |
| `posicion` | `abajo-derecha`, `abajo-izquierda`, `arriba-derecha`, `arriba-izquierda` | `abajo-derecha` |
| `tamano_px` | 24–240 (px de la base 1080×1920) | 64 |
| `margen_px` | 0–120 | 16 |

- **Apagarla:** `"marca_agua": {"activa": false}`.
- **Tu propio logo:** cambia `logo`. `validar.ts` revisa que el archivo exista.
- **Ediciones viejas** (sin el campo) siguen siendo válidas y se renderizan con la marca por defecto.
- Código: [`src/estilo/marca-agua.ts`](src/estilo/marca-agua.ts) (forma y posición) y [`src/reel/MarcaAgua.tsx`](src/reel/MarcaAgua.tsx) (la capa).

## Estructura del repo

```text
starbots-video-editor/
├── .claude/skills/        skills: empezar, editar, ajustar, aprender-estilo, entrenar-estilo, sfx, stickers,
│                          grabar-demo + (Starbots) guion, ganchos, voz-local, broll-ia
├── assets/                hero y banners (assets/brand/: logos de Starbots)
├── biblioteca/            tus stickers, SFX, memes y fuentes, cada uno con su licencia (marca/: logo de la marca de agua)
├── docs/                  instalación (Windows, macOS), skills recomendadas, licencia de Remotion
├── estilo/                estilos aprendidos (estilo/estilos/<id>/)
├── herramientas/          CLIs en TypeScript y Python (voz-local/: voz en off con Kokoro-82M)
├── pruebas/               pruebas del motor original
├── src/                   Remotion: esquema de la edición (esquema/), capas del reel (reel/), estilo (estilo/)
├── third_party/licenses/  licencias completas de lo que se incorporó
├── creador.example.json   tu perfil (cópialo a creador.json)
├── CLAUDE.md · AGENTS.md  reglas para el agente
├── NOTICE · LICENSE       aviso del autor original + Starbots; MIT
└── THIRD_PARTY_NOTICES.md de dónde sale cada cosa y con qué licencia
```

Carpetas que crea el uso y git ignora: `entrada/`, `proyectos/<AAAA-MM-DD-tema>/`, `narraciones/<slug>/`, `public/` (solo enlaces).

### Cómo se guarda tu estilo

Cada estilo es una carpeta en `estilo/estilos/<id>/`: `perfil.md` (reglas en palabras normales, lo que nunca va, números de referencia con su n y su fuente, e historial de tus correcciones, literal y con fecha), `perfil.json` (los mismos valores para el código, con una sección `motor`), `aprendizajes.md` y `fuentes.json`. El registro es `estilo/estilos/estilos.json`. Más en [estilo/estilos/README.md](estilo/estilos/README.md).

### Lo que este repo NO trae

Ni videos, ni stickers, ni efectos de sonido, ni memes, ni fuentes, ni modelos de IA. Los únicos logos que trae son los de Starbots (marca de agua y README). Cada quien pone sus archivos y anota la licencia en [biblioteca/LICENCIAS.md](biblioteca/LICENCIAS.md); los modelos (whisper, Kokoro) se bajan a `EDITOR_MODELOS`, fuera del repo. Tampoco trae el estilo de nadie: el tuyo sale de tus reels o de los creadores que tú nombres.

## Preguntas frecuentes

**¿Necesito saber programar?**
No. `/empezar` te guía y te explica cada paso. Lo técnico es instalar Claude Code y pegar unos comandos.

**¿Mis videos salen de mi compu?**
La transcripción (whisper.cpp), la voz local (Kokoro) y el render (Remotion) corren en tu compu. Lo que Claude lee para dirigir, como el texto y las hojas de contacto, pasa por tu sesión de Claude Code.

**¿Puedo quitar o cambiar la marca de agua?**
Sí. `"marca_agua": {"activa": false}` en `creador.json` la apaga, y `logo` la cambia por la tuya. Ver [Marca de agua](#marca-de-agua).

**¿La voz local suena como yo?**
No. Kokoro trae voces fijas (en español: `em_alex`, `ef_dora`, `em_santa`) y no clona a nadie. Úsala para reels sin cara o borradores; si publicas con ella, avisa que es voz generada cuando la plataforma lo pida.

**¿Necesito una GPU?**
Para editar y para la voz local, no. Solo para generar B-roll con `/broll-ia` en tu propia máquina; si no tienes, se puede alquilar por hora (con tu sí y el costo dicho antes).

**¿Funciona en Windows?**
Sí. La cara y el OCR corren con Python en lugar de Apple Vision, y en Windows nativo no hay sandbox (en WSL2 sí). La [guía de Windows](docs/instalar-windows.es.md) explica las diferencias.

**¿Publica por mí?**
No. Te entrega el MP4 final (`salida/final-vN.mp4`) y tú decides dónde subirlo.

**¿Y si no me gusta algo del reel?**
Pídelo con `/ajustar`. Sale una versión nueva y la anterior se queda como estaba.

**¿Puedo contribuir?**
Sí: issues y PRs en español o inglés. Si tocas el motor, corre `npx vitest run` y `npx tsc --noEmit` antes de abrir el PR. Nunca subas videos, llaves, modelos ni datos de tus reels.

## Créditos y licencias

- **Proyecto original:** [video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) de **Enrique Rocha** ([@soyenriquerocha](https://www.instagram.com/soyenriquerocha) · [tododeia.com](https://www.tododeia.com)), licencia MIT. Todo el motor, las herramientas, las skills originales, los estilos y los banners de funciones son suyos. Su aviso en [`NOTICE`](NOTICE) y los encabezados de autor en el código se conservan intactos.
- **Edición Starbots:** Starbots (Luis Rendón) · [starbots.dev](https://starbots.dev). Marca de agua, skills `/guion`, `/ganchos`, `/voz-local` y `/broll-ia`, `herramientas/voz-local/`, hero y banner de la serie.
- **Ideas de terceros** (síntesis propia, sin copiar texto): [hook-master-skill](https://github.com/liamrjohnston/hook-master-skill) (MIT), [hooksmith](https://github.com/arhamhi/hooksmith) (MIT), [PostPlusAI/hook-skills](https://github.com/PostPlusAI/hook-skills) (Apache-2.0, modificado), [video-production-skills](https://github.com/Ucmp0001/video-production-skills) (MIT), [AttentionOS](https://github.com/evanbaker315/AttentionOS) (MIT).
- **Voz:** [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) de hexgrad (pesos Apache-2.0, se bajan aparte) y [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT).
- **Remotion** tiene su propia licencia (ver [Requisitos y costos](#requisitos-y-costos)).

Tabla completa con commits y qué se tomó de cada uno: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Licencias completas: [`third_party/licenses/`](third_party/licenses/).

## La serie Starbots Studio

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-serie-static.svg">
  <img alt="La serie Starbots Studio: starbots-video-editor, starbots-motion-studio y starbots-creative-studio" src="assets/banner-serie.svg" width="100%">
</picture>

| Repo | Para qué |
|---|---|
| **starbots-video-editor** (este) | Reels con IA: guion, gancho, edición, voz local y marca de agua |
| [starbots-motion-studio](https://github.com/Lu1Startbots/starbots-motion-studio) | Motion graphics con Remotion y tu identidad de marca |
| [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio) | Imagen y video con modelos abiertos, en tu GPU o una barata por hora |

La serie se basa en la serie Architect de Enrique Rocha ([video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect), [motion-architect](https://github.com/soyenriquerocha/motion-architect), [creative-architect](https://github.com/soyenriquerocha/creative-architect)).

## Licencia

[MIT](LICENSE), con dos avisos de copyright: el original de Enrique Rocha (@soyenriquerocha) y el de Starbots (Luis Rendón). Si lo redistribuyes, conserva [`LICENSE`](LICENSE), [`NOTICE`](NOTICE) y [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/starbots-lockup-purple-black-160.png">
    <img alt="Starbots" src="assets/brand/starbots-lockup-purple-white-160.png" height="40">
  </picture>
</p>

<p align="center">
  Hecho por <a href="https://starbots.dev">Starbots</a> · <a href="https://starbots.dev">starbots.dev</a>
</p>

<!-- marca-agua:inicio -->

---

<sub>Hecho por **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://www.tododeia.com)⁠​‌‌​​‌​‌​‌‌‌​​‌​​​‌​‌‌​‌​​‌‌​​‌​​‌‌​​‌‌​​​‌‌​​‌​​​‌‌‌​​‌​​‌‌‌​​​​​‌‌​‌‌‌​​‌‌‌​​‌​​‌‌​‌‌‌⁠</sub>
<!-- marca-agua:fin -->
