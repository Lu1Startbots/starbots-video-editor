<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/hero-dark-en-static.svg">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="assets/hero-light-en-static.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark-en.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light-en.svg">
    <img alt="Starbots Video Editor: Claude directs, Remotion renders and your brand signs every reel" src="assets/hero-dark-en.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#quick-start"><img src="https://img.shields.io/badge/Claude_Code-Agent-7016EF?style=for-the-badge&logo=claude&logoColor=white&labelColor=050307" alt="Claude Code agent"></a>
  <a href="https://www.remotion.dev"><img src="https://img.shields.io/badge/Remotion-4-A252FA?style=for-the-badge&labelColor=050307" alt="Remotion 4"></a>
  <a href="#requirements-and-costs"><img src="https://img.shields.io/badge/Windows_·_macOS-7016EF?style=for-the-badge&labelColor=050307" alt="Windows and macOS"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-A252FA?style=for-the-badge&labelColor=050307" alt="MIT license"></a>
  <a href="README.es.md"><img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-7016EF?style=for-the-badge&labelColor=050307" alt="Español"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Lang-English-A252FA?style=for-the-badge&labelColor=050307" alt="English"></a>
</p>

<p align="center"><b>Your editing style, your script, your voice (or a free one) and your brand on every reel. Claude edits; you approve.</b></p>

<p align="center">
Starbots Video Editor is a reel editor you run with Claude Code. You train <b>your</b> editing style (subtitles, keyword cards, pacing, cuts, sound) and Claude edits your raw footage with it: it decides what goes on screen and when, deterministic scripts do the math and <a href="https://www.remotion.dev">Remotion</a> renders the MP4. The Starbots edition adds what happens <b>before</b> editing (script and hook), <b>free, local</b> voice-over for faceless reels, B-roll from <b>open models</b> without paying pricey platforms, and the Starbots <b>watermark</b> on every reel.
</p>

<p align="center">
Based on <a href="https://github.com/soyenriquerocha/video-editor-architect">video-editor-architect</a> by Enrique Rocha (@soyenriquerocha), MIT license.
</p>

<p align="center">
  <a href="#whats-new-in-the-starbots-edition">What's new</a> ·
  <a href="#what-it-looks-like">What it looks like</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-it-does">What it does</a> ·
  <a href="#skills">Skills</a> ·
  <a href="#requirements-and-costs">Requirements and costs</a> ·
  <a href="#watermark">Watermark</a> ·
  <a href="#repo-structure">Structure</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#credits-and-licenses">Credits</a> ·
  <a href="#the-starbots-studio-series">The series</a>
</p>

---

## What's new in the Starbots edition

| | video-editor-architect (original) | starbots-video-editor (this edition) |
|---|---|---|
| Editing engine (cuts, subtitles, cards, director, render, QA) | ✅ | ✅ same, its logic unchanged |
| Style trained from your reels or other creators' | ✅ | ✅ |
| **Watermark** on every reel | — | ✅ Starbots symbol, on by default, configurable or off ([details](#watermark)) |
| **Hook** in the first 3 s | Draft title + check against `voice.md` | ✅ + `/ganchos`: diagnosis with 4 failure modes, 3 options in different formats, rehook and open loop, all mapped to `notas-director.json` |
| **Script and storyboard** before recording | — | ✅ `/guion`: idea with evidence, script with hook → tension → payoff → CTA, storyboard, review and weekly plan |
| **Voice-over** for faceless reels | — | ✅ `/voz-local`: Kokoro-82M on your CPU, free and offline; WAV + timeline + SRT + vertical MP4 raw |
| **AI-generated B-roll** | — | ✅ `/broll-ia`: plan, licenses and cost for open models (ComfyUI) through [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio), brought in with `procesar-inserts.ts` |
| Third-party notices | `NOTICE`, `biblioteca/LICENCIAS.md` | ✅ + `THIRD_PARTY_NOTICES.md` and `third_party/licenses/` with every full license |
| Language | Spanish and English | Spanish first, full English |

## What it looks like

You type `/empezar` and the agent walks you through setup, one question at a time. After that, a new reel goes like this (trimmed):

```text
You       /guion "how to answer 50 customer messages in 5 minutes"

Claude    Central question: how do I reply fast without sounding like a bot?
          Pillar: tools · Format: teacher · ~35 s · CTA: "comment TEMPLATE"
          Claims: "50 messages in 5 min" → observed (your screenshot from 12/12) ✓
          5-scene storyboard ready. Shall we check it with /ganchos?

You       /ganchos

Claude    3 options (teacher · contrarian · proof first). I recommend #2:
          Voice: "Stop answering one by one."
          Title: "50 messages" / "in 5 minutes"
          First frame: your inbox with 50 unread → 0 in 2 s.
          Rehook (s 6): "and the trick isn't AI".

You       Recorded. /editar entrada/raw.mp4

Claude    Proposed text without dead air or repeats. Do you approve it?
          ...
          Draft ready: salida/borrador-v1.mp4 · passes X of Y rules (Z N/A)
          Starbots watermark bottom right, inside the safe zone.
```

If something costs money, Claude tells you how much and waits for your "yes" in that same turn. The skills answer in English when `creador.json` → `idioma` is `en`.

## Quick start

### Windows (PowerShell)

**Where:** everything runs in **PowerShell on your computer**. Open it: Windows key → type `PowerShell` → Enter.

1. Install Git, Node.js 24 and Claude Code (once). When done, **close PowerShell and open it again**:

   ```powershell
   winget install --id Git.Git -e
   winget install --id OpenJS.NodeJS.LTS -e
   irm https://claude.ai/install.ps1 | iex
   ```

2. Get the editor and install what's missing (ffmpeg, whisper.cpp and its models, uv and Python, yt-dlp, Chromium, fonts). `npm run instalar` shows the plan first; `-- --si` installs it:

   ```powershell
   cd $HOME\Documents
   git clone https://github.com/Lu1Startbots/starbots-video-editor.git my-editor
   cd my-editor
   npm ci
   npm run instalar
   npm run instalar -- --si
   ```

3. (Optional) Free voice-over. Downloads ~354 MB once:

   ```powershell
   uv pip install --python .venv\Scripts\python.exe -r herramientas/voz-local/requirements.txt
   .venv\Scripts\python.exe herramientas/voz-local/descargar_modelos.py
   ```

4. Open Claude Code in the folder and type `/empezar`:

   ```powershell
   claude
   ```

Every piece and what changes on Windows: [docs/install-windows.md](docs/install-windows.md).

### macOS (Terminal)

**Where:** everything runs in **Terminal on your Mac**. Open it: Cmd + Space → type `Terminal` → Enter.

1. Install Apple's tools, [Homebrew](https://brew.sh), Node.js 24 and Claude Code (once):

   ```bash
   xcode-select --install
   brew install node@24
   echo 'export PATH="/opt/homebrew/opt/node@24/bin:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   curl -fsSL https://claude.ai/install.sh | bash
   ```

2. Get the editor and install what's missing:

   ```bash
   cd ~/Documents
   git clone https://github.com/Lu1Startbots/starbots-video-editor.git my-editor
   cd my-editor
   npm ci
   npm run instalar
   npm run instalar -- --si
   ```

3. (Optional) Free voice-over:

   ```bash
   uv pip install --python .venv/bin/python -r herramientas/voz-local/requirements.txt
   .venv/bin/python herramientas/voz-local/descargar_modelos.py
   ```

4. Open Claude Code and type `/empezar` (saying "start" also works):

   ```bash
   claude
   ```

Every piece in detail: [docs/install-macos.md](docs/install-macos.md).

`npm run instalar` only installs what is missing. It never uses `sudo` and never touches your keys; anything that needs your password is printed for you to run. Afterwards, `npx tsx herramientas/doctor.ts` confirms everything is there.

## What it does

### Train your style

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-estilo-en-static.svg">
  <img alt="Three reels are read and fill a style profile that goes from testing to approved" src="assets/banner-estilo-en.svg" width="100%">
</picture>

You pick where it comes from: your own published reels (`/aprender-estilo`), creators you name (`/entrenar-estilo`), or `base-neutra` to edit today and train later. The result is a profile in `estilo/estilos/<id>/` that starts as `en-prueba` (testing) and becomes `aprobado` (approved) when you say so. Anything that could not be measured stays `N/A`, with a note on what is missing.

### Script and hook before recording *(Starbots)*

`/guion` turns an idea into a script with one central question, every claim with its class (observed, inferred, unknown) and its source, hook → tension → payoff → one CTA, and a storyboard where every line has something to show. `/ganchos` checks the first 3 seconds against 4 failure modes (too slow, confusing, irrelevant, not intriguing) and a 6-viewer panel, proposes 3 hooks in different formats and leaves the title, cards and first insert ready in `notas-director.json`.

### Cuts without dead air

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-cortes-en-static.svg">
  <img alt="The repeat, the filler and the dead air are struck, the text is approved and the rest closes up" src="assets/banner-cortes-en.svg" width="100%">
</picture>

whisper.cpp transcribes your raw footage on your machine and Claude proposes the text without silences or repeated takes. You approve it before anything gets cut. If your style asks for it, the take is sped up without changing the pitch of your voice. The original is never touched.

### Free voice-over *(Starbots)*

Faceless reel, or no time to record? `/voz-local` reads your script with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (open weights, Apache-2.0) on your CPU: no keys, no account, no per-minute fees. It delivers `narracion.wav`, a per-sentence timeline, an `.srt` and, if you want, a vertical `narracion.mp4` raw that `/editar` edits like any other.

### Subtitles and cards

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-subtitulos-en-static.svg">
  <img alt="Word-by-word subtitle, keyword card and a prompt that types itself" src="assets/banner-subtitulos-en.svg" width="100%">
</picture>

Two-to-three-word subtitles with your style's size and position, and keyword cards with what you say, word for word. When you say "ask Claude…", a prompt card types itself in so viewers can copy it.

### The director

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-director-en-static.svg">
  <img alt="Sticker, SFX, insert and demo tracks fill up; a meme is dropped because the profile says no memes" src="assets/banner-director-en.svg" width="100%">
</picture>

Claude decides what goes in and when: logos and stickers from your library, sound effects without repeats, your screenshots, and screen demos recorded with `/grabar-demo`. Its decisions go in `notas-director.json`, and your profile wins whenever it clashes with the draft.

### B-roll from open models *(Starbots)*

When part of the script has nothing to show, `/broll-ia` drafts a short shot plan (purpose, model, license, length, aspect and cost), asks for your yes before spending, and generation runs in [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio) with ComfyUI and open-weight models, on your GPU or one rented by the hour. The result comes in through `procesar-inserts.ts` like any insert. Generated B-roll is never used as proof of anything.

### Render, review and watermark

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-render-en-static.svg">
  <img alt="Render to final-v1.mp4, loudness at −14 LUFS and validation of safe zone, timing and overlaps" src="assets/banner-render-en.svg" width="100%">
</picture>

Remotion renders at 1440×2560 (and 4K if your raw footage is 4K) at −14 LUFS / −1.5 dBTP, with the Starbots watermark on top of everything, inside the safe zone. Before that, `validar.ts` checks the edit against fixed rules and reports "passes X of Y rules (Z N/A)"; after it, QA with contact sheets.

### Learns from your fixes

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-aprende-en-static.svg">
  <img alt="An adjustment request creates edicion-v3.json without touching v2 and is saved verbatim in the profile history" src="assets/banner-aprende-en.svg" width="100%">
</picture>

`/ajustar "<what to change>"` makes a new version (the previous one stays read-only). If it is a general preference, it goes to your profile in your own words, dated, so the next reel already starts with it.

## Skills

| Skill | What it does | Example |
|---|---|---|
| `/empezar` | Guided setup and first reel | `/empezar en` |
| `/guion` *(Starbots)* | Idea with evidence, script, storyboard and review before recording; weekly plan | `/guion "how to get paid upfront without losing clients"` · `/guion semana` |
| `/ganchos` *(Starbots)* | Diagnoses and writes the hook (0–3 s), rehook and open loop, and maps it to the editor | `/ganchos 2026-12-15-upfront` |
| `/voz-local` *(Starbots)* | Free, local voice-over with Kokoro-82M; vertical raw for `/editar` | `/voz-local script.md --slug 2026-12-15-upfront --video` |
| `/broll-ia` *(Starbots)* | Open-model B-roll: plan, licenses, cost with your yes, and into the reel | `/broll-ia 2026-12-15-upfront` |
| `/editar` (or "edit this video") | Edits a raw video end to end with a style | `/editar entrada/raw.mp4` |
| `/ajustar` | Applies your corrections to an edited reel as a new version | `/ajustar "subtitles higher"` |
| `/aprender-estilo` | Learns your style from your own published reels | `/aprender-estilo` |
| `/entrenar-estilo` | Trains a new style from creators you name | `/entrenar-estilo my-style @creator1 @creator2` |
| `/sfx` | Manages your sound-effects library | `/sfx revisar` |
| `/stickers` | Brand logos and your own PNG stickers | `/stickers logo github` |
| `/grabar-demo` | Records a web screen demo to use as an insert | `/grabar-demo https://example.com` |

The new skills' instructions are written in Spanish (like the tool and folder names); they answer in the creator's language.

### Design and video skills (separate)

They don't ship with the repo: each one installs separately, under its own license. [docs/skills.md](docs/skills.md) says what each is for and how to install it: Remotion's official skills, UI UX Pro Max, Emil Kowalski's skills, BRAG and Motion Architect. They are listed in `.claude/settings.json` but don't install themselves: trust the folder and run `claude plugin install <name>@starbots-video-editor --scope project` for each one you want.

## Requirements and costs

| | Windows | macOS |
|---|---|---|
| Install guide | [docs/install-windows.md](docs/install-windows.md) | [docs/install-macos.md](docs/install-macos.md) |
| Node.js | 24 or newer | 24 or newer |
| Also needed | ffmpeg, whisper.cpp, Python with uv, Chrome | ffmpeg, whisper.cpp, Python with uv, Chrome |
| Claude Code | yes | yes |
| Face tracking and OCR | Python (RapidOCR + MediaPipe in the uv `.venv`) | Apple Vision |
| Claude Code sandbox | no on native Windows (yes on WSL2) | yes |
| Local voice (optional) | ~354 MB model, CPU | ~354 MB model, CPU |
| AI B-roll (optional) | Your own or a rented NVIDIA GPU | Rented GPU (or Apple Silicon with small models) |

On native Windows the repo's rules still apply, but there is no sandbox enforcing them. If your models live in another folder, the guides explain `EDITOR_WHISPER_MODELO`, `EDITOR_VAD_MODELO`, `EDITOR_VAD_CLI` and `EDITOR_MODELOS` (the local voice uses `EDITOR_MODELOS/kokoro`).

### Costs

| What | Cost |
|---|---|
| Transcribe, cut, subtitles, director, render, QA | **$0** beyond your Claude plan: runs on your machine |
| `/guion`, `/ganchos` | **$0** beyond your Claude plan |
| `/voz-local` (Kokoro-82M) | **$0**: runs on your CPU, no keys |
| `/broll-ia` on your GPU | **$0** in money (power and disk) |
| `/broll-ia` on a rented GPU | Hourly, per provider; Claude states the estimate and waits for your "yes" |
| Apify (fetch reels with metrics), Gemini (analysis) | Optional, paid; they need your yes and `--si-gasto=<amount>` |

> [!WARNING]
> **Claude never reads, prints or asks for your keys.** They go in `~/.config/claude-editor/.env`, written by you. `npx tsx herramientas/doctor.ts` only says whether each one is present.

> [!NOTE]
> **Remotion license:** free for individuals, non-profits, evaluation and companies of up to 3 people. Companies with 4 or more need a Remotion Company License. Because `render.ts` calls `renderMedia()`, automated rendering may count as "automation" under their terms: check with Remotion if that applies to you. Details in [docs/remotion.md](docs/remotion.md).

## Watermark

Every reel carries the **white Starbots symbol** at **60 % opacity** in the **bottom-right corner of the safe zone** (inside x 135–945 · y 220–1600 on the 1080×1920 base), above every layer. Instagram's interface and icon column don't cover it, and it doesn't cover your face or your subtitles.

Configure it in `creador.json` → `marca_agua` (`armar-edl.ts` copies it into each edit):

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

| Field | Values | Default |
|---|---|---|
| `activa` (on) | `true` / `false` | `true` |
| `logo` | PNG relative to `public/` (put yours in `biblioteca/marca/` and record its license in `biblioteca/LICENCIAS.md`) | `biblioteca/marca/starbots-symbol-white-160.png` |
| `opacidad` (opacity) | 0.05–1 | 0.6 |
| `posicion` (corner) | `abajo-derecha` (bottom right), `abajo-izquierda` (bottom left), `arriba-derecha` (top right), `arriba-izquierda` (top left) | `abajo-derecha` |
| `tamano_px` (size) | 24–240 (px on the 1080×1920 base) | 64 |
| `margen_px` (margin) | 0–120 | 16 |

- **Turn it off:** `"marca_agua": {"activa": false}`.
- **Your own logo:** change `logo`. `validar.ts` checks that the file exists.
- **Older edits** (without the field) stay valid and render with the default watermark.
- Code: [`src/estilo/marca-agua.ts`](src/estilo/marca-agua.ts) (shape and position) and [`src/reel/MarcaAgua.tsx`](src/reel/MarcaAgua.tsx) (the layer).

## Repo structure

```text
starbots-video-editor/
├── .claude/skills/        skills: empezar, editar, ajustar, aprender-estilo, entrenar-estilo, sfx, stickers,
│                          grabar-demo + (Starbots) guion, ganchos, voz-local, broll-ia
├── assets/                hero and banners (assets/brand/: Starbots logos)
├── biblioteca/            your stickers, SFX, memes and fonts, each with its license (marca/: watermark logo)
├── docs/                  install (Windows, macOS), recommended skills, Remotion license
├── estilo/                learned styles (estilo/estilos/<id>/)
├── herramientas/          TypeScript and Python CLIs (voz-local/: Kokoro-82M voice-over)
├── pruebas/               the original engine's tests
├── src/                   Remotion: edit schema (esquema/), reel layers (reel/), style (estilo/)
├── third_party/licenses/  full licenses of everything incorporated
├── creador.example.json   your profile (copy it to creador.json)
├── CLAUDE.md · AGENTS.md  rules for the agent
├── NOTICE · LICENSE       original author's notice + Starbots; MIT
└── THIRD_PARTY_NOTICES.md where each piece comes from and under which license
```

Folders created by use and ignored by git: `entrada/`, `proyectos/<YYYY-MM-DD-topic>/`, `narraciones/<slug>/`, `public/` (links only). Tool names, folders and flags are in Spanish (`herramientas/` = tools, `crudo` = raw footage, `proyectos/` = projects, `estilo/` = style, `biblioteca/` = library, `narraciones/` = voice-overs).

### How your style is stored

Each style is a folder in `estilo/estilos/<id>/`: `perfil.md` (rules in plain words, what never goes, reference numbers with their n and source, and the history of your corrections, word for word and dated), `perfil.json` (the same values for the code, with a `motor` section), `aprendizajes.md` and `fuentes.json`. The registry is `estilo/estilos/estilos.json`. More in [estilo/estilos/README.md](estilo/estilos/README.md).

### What this repo does NOT include

No videos, stickers, sound effects, memes, font files or AI models. The only logos it ships are Starbots' (watermark and README). You add your own files and record each license in [biblioteca/LICENCIAS.md](biblioteca/LICENCIAS.md); models (whisper, Kokoro) download to `EDITOR_MODELOS`, outside the repo. It doesn't ship anyone's style either: yours comes from your reels or from the creators you name.

## FAQ

**Do I need to know how to code?**
No. `/empezar` guides you and explains each step. The technical part is installing Claude Code and pasting a few commands.

**Do my videos leave my computer?**
Transcription (whisper.cpp), the local voice (Kokoro) and rendering (Remotion) run on your machine. What Claude reads to direct the edit, like the transcript and the contact sheets, goes through your Claude Code session.

**Can I remove or change the watermark?**
Yes. `"marca_agua": {"activa": false}` in `creador.json` turns it off, and `logo` swaps it for yours. See [Watermark](#watermark).

**Does the local voice sound like me?**
No. Kokoro ships fixed voices (English: `af_heart`, `af_bella`, `am_michael`, and more; Spanish: `em_alex`, `ef_dora`, `em_santa`) and clones nobody. Use it for faceless reels or drafts; if you publish with it, disclose it is a generated voice where the platform asks.

**Do I need a GPU?**
Not for editing or the local voice. Only to generate B-roll with `/broll-ia` on your own machine; if you have none, you can rent one by the hour (with your yes and the cost stated first).

**Does it work on Windows?**
Yes. Face tracking and OCR run with Python instead of Apple Vision, and native Windows has no sandbox (WSL2 does). The [Windows guide](docs/install-windows.md) covers the differences.

**Does it post for me?**
No. It hands you the final MP4 (`salida/final-vN.mp4`) and you decide where it goes.

**What if I don't like something in the reel?**
Ask with `/ajustar`. You get a new version and the previous one stays as it was.

**Can I contribute?**
Yes: issues and PRs in English or Spanish. If you touch the engine, run `npx vitest run` and `npx tsc --noEmit` before opening the PR. Never commit videos, keys, models or data from your reels.

## Credits and licenses

- **Original project:** [video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) by **Enrique Rocha** ([@soyenriquerocha](https://www.instagram.com/soyenriquerocha) · [tododeia.com](https://www.tododeia.com)), MIT license. The whole engine, the tools, the original skills, the styles and the feature banners are his. His notice in [`NOTICE`](NOTICE) and the author headers in the code are kept intact.
- **Starbots edition:** Starbots (Luis Rendón) · [starbots.dev](https://starbots.dev). Watermark, the `/guion`, `/ganchos`, `/voz-local` and `/broll-ia` skills, `herramientas/voz-local/`, the hero and the series banner.
- **Third-party ideas** (original synthesis, no text copied): [hook-master-skill](https://github.com/liamrjohnston/hook-master-skill) (MIT), [hooksmith](https://github.com/arhamhi/hooksmith) (MIT), [PostPlusAI/hook-skills](https://github.com/PostPlusAI/hook-skills) (Apache-2.0, modified), [video-production-skills](https://github.com/Ucmp0001/video-production-skills) (MIT), [AttentionOS](https://github.com/evanbaker315/AttentionOS) (MIT).
- **Voice:** [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) by hexgrad (Apache-2.0 weights, downloaded separately) and [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT).
- **Remotion** has its own license (see [Requirements and costs](#requirements-and-costs)).

Full table with commits and what was taken from each: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Full licenses: [`third_party/licenses/`](third_party/licenses/).

## The Starbots Studio series

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-serie-en-static.svg">
  <img alt="The Starbots Studio series: starbots-video-editor, starbots-motion-studio and starbots-creative-studio" src="assets/banner-serie-en.svg" width="100%">
</picture>

| Repo | What for |
|---|---|
| **starbots-video-editor** (this one) | AI reels: script, hook, editing, local voice and watermark |
| [starbots-motion-studio](https://github.com/Lu1Startbots/starbots-motion-studio) | Motion graphics with Remotion and your brand identity |
| [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio) | Image and video with open models, on your GPU or a cheap hourly one |

The series is based on Enrique Rocha's Architect series ([video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect), [motion-architect](https://github.com/soyenriquerocha/motion-architect), [creative-architect](https://github.com/soyenriquerocha/creative-architect)).

## License

[MIT](LICENSE), with two copyright notices: the original one by Enrique Rocha (@soyenriquerocha) and Starbots (Luis Rendón). If you redistribute it, keep [`LICENSE`](LICENSE), [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/starbots-lockup-purple-black-160.png">
    <img alt="Starbots" src="assets/brand/starbots-lockup-purple-white-160.png" height="40">
  </picture>
</p>

<p align="center">
  Made by <a href="https://starbots.dev">Starbots</a> · <a href="https://starbots.dev">starbots.dev</a>
</p>

<!-- marca-agua:inicio -->

---

<sub>Hecho por **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://www.tododeia.com)⁠​‌‌​​‌​‌​‌‌‌​​‌​​​‌​‌‌​‌​​‌‌​​‌​​‌‌​​‌‌​​​‌‌​​‌​​​‌‌‌​​‌​​‌‌‌​​​​​‌‌​‌‌‌​​‌‌‌​​‌​​‌‌​‌‌‌⁠</sub>
<!-- marca-agua:fin -->
