---
name: guion
description: Plans and writes a reel before recording - idea and evidence, script with hook, retention beats and one CTA, a shot list/storyboard, and a review against the creator's voice and style - so /editar gets a raw that already works. Planea y escribe un reel antes de grabar - idea y evidencia, guion con gancho, retención y un CTA, storyboard y revisión con la voz y el estilo del creador. Use with /guion, or when they say "write the script", "plan my next reel", "what should I post this week", "storyboard", "escríbeme el guion", "planea mi próximo reel", "qué subo esta semana", "hazme el storyboard".
argument-hint: "<tema o idea> [duración objetivo, formato, pruebas que tienes] | semana"
---
<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT · edición Starbots de video-editor-architect -->

# /guion

Responde en el idioma de `creador.json` → `idioma` (es/en). `CLAUDE.md` manda: nada de métricas inventadas, nada se
gasta sin un sí, el texto final es del creador.

`/editar` hace magia con un buen crudo, pero no arregla un video sin idea. Esta skill va **antes de grabar**:

```
idea → evidencia → guion (gancho · tensión · payoff · CTA) → storyboard → revisión → (grabar | /voz-local) → /editar
```

Para el gancho en sí usa `/ganchos`; aquí se arma todo lo demás.

## 1. Idea y evidencia

- **Una pregunta central** por reel: la que el espectador se haría. Si hay dos, son dos reels.
- **Pilar**: a qué tema fijo del creador pertenece (ver `references/plan-y-ciclo.md`). Si no encaja en ninguno, dilo.
- **Evidencia** para cada afirmación del guion, con su clase:
  - **observado** (lo vio o lo midió el creador; fecha y dónde),
  - **inferido** (deducción razonable; se dice como opinión),
  - **desconocido** (no se afirma, o se busca la fuente antes de grabar).
  Cada número va con su fuente o no va. Esto queda en la tabla "Afirmaciones" del guion.
- **Pruebas en pantalla** que existen o se pueden grabar (captura, demo con `/grabar-demo`, antes/después, B-roll propio o generado con `/broll-ia`).

## 2. Guion

Formato del archivo (un `.md`, p. ej. `guiones/<fecha>-<tema>.md`; la carpeta la decide el creador):

```markdown
# <título de trabajo>
- Pregunta central: …
- Pilar: …   · Formato: (maestro | experimento | contrario | investigador | adivino)
- Duración estimada: ~35 s (≈ 2.5 palabras por segundo; se confirma al grabar)
- CTA: (una sola acción: "comenta PALABRA", "guárdalo", "sígueme para la parte 2")

## Gancho (0–3 s)
Voz: …            Titular: … / …            Primer cuadro: …

## Tensión
(el problema o el loop abierto; un rehook antes del segundo 10)

## Desarrollo
1. … [prueba en pantalla: …]
2. … [prueba: …]

## Payoff
(la respuesta, a la altura del gancho)

## Cierre
(CTA; nada después del CTA)

## Afirmaciones
| Afirmación | Clase | Fuente / fecha |
```

Reglas del texto: frases cortas que se dicen de corrido; una idea por frase; palabras del espectador, no del sector; cada
5–8 s algo nuevo; **cada frase tiene algo que mostrar** (si no, se reescribe o se corta). Nada de "hola, bienvenidos" ni
"en este video": el gancho va primero.

## 3. Storyboard

Una tabla, una fila por escena (o por frase si el reel es corto). Plantilla en `references/storyboard-y-revision.md`.
Cada escena dice: segundos aproximados, lo que dice la voz, lo que se ve (toma, insert, demo, motion), el texto en
pantalla y su capa en el editor (titular, tarjeta, sticker, insert). Si el creador ya tiene reels publicados, mira
3–5 cuadros reales de su estilo (`estilo/estilos/<id>/perfil.md`, `gancho.jpg` de `referencia.ts`) antes de proponer
encuadres.

## 4. Revisión antes de grabar

Pasa el checklist de `references/storyboard-y-revision.md` (gancho, loop, pruebas, ritmo, CTA, voz, zona segura,
licencias). Marca **FAIL** si hay una afirmación sin fuente, una promesa sin payoff o un tramo sin nada que mostrar.
Da al creador **dos caminos** cuando haya duda real (p. ej. "contrario" vs "experimento"), no cinco.

## 5. Grabar o narrar

- Con cara: el creador graba leyendo o de memoria. Pasa el crudo a `/editar`; el texto aprobado del paso de cortes debería parecerse al guion (si el creador improvisó algo mejor, gana lo que dijo).
- Sin cara: escribe al lado `<guion>.voz.md` con **solo lo que se dice** (gancho, tensión, desarrollo, payoff y CTA, en orden; sin "Titular", "Primer cuadro", tablas ni notas), pásalo a `/voz-local` con `--video` y luego `/editar` sobre `narraciones/<slug>/narracion.mp4` con inserts.

## /guion semana

Plan de la semana: tabla con fecha, título de trabajo, pilar, 3 ganchos candidatos (de formatos distintos), duración
estimada, pruebas que hacen falta y esfuerzo (bajo/medio/alto). Reglas en `references/plan-y-ciclo.md` (no repetir
una idea en 12 semanas, ningún pilar > 50 % de la semana, series fijas). No se publica nada desde aquí.

## Procedencia

Síntesis propia; fuentes y licencias en `references/procedencia.md` y `THIRD_PARTY_NOTICES.md`.
