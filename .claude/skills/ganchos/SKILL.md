---
name: ganchos
description: Diagnoses and writes the hook of a reel (first 0-3 s) - spoken line, on-screen title, first frame, rehook and open loop - and maps it to the editor (title, subtitles, cards, notas-director.json, style profile). Diagnostica y escribe el gancho de un reel (0-3 s) - frase hablada, titular, primer cuadro, rehook y open loop - y lo baja al editor. Use with /ganchos, or when they say "fix the hook", "why do people swipe", "give me hooks for this", "the first 3 seconds", "arregla el gancho", "dame ganchos", "por qué se van al segundo 2", "mejora el inicio".
argument-hint: "<slug | guion.md | idea en una frase> [nicho, quién lo ve, prueba que tienes]"
---
<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT · edición Starbots de video-editor-architect -->

# /ganchos

Responde en el idioma de `creador.json` → `idioma` (es/en). Las reglas de `CLAUDE.md` mandan (nada de métricas inventadas, el texto del creador no se reescribe sin su sí).

El gancho tiene **dos trabajos** y los dos pasan en los primeros 3 segundos: que la persona correcta se **reconozca** ("esto es para mí") y que sienta que **le falta algo** (una pregunta abierta que solo se cierra si se queda). Si falla uno, se va.

Este editor ya trabaja el gancho: `herramientas/lib/director/titular.ts` saca un titular borrador de la primera cláusula (2 renglones de ≤ 24 caracteres) y lo revisa contra `voice.md` (número, "tú/tu" o tensión; nada de la lista "Prohibido"); el plan del director da un bono a las capas tempranas y mide la primera capa (`ritmo.primera_capa_s`); `herramientas/estilo/referencia.ts` saca `gancho.jpg` (los primeros 3 s a 4 cuadros por segundo) de un reel de referencia. Esta skill pone **criterio** encima de eso.

## Qué necesitas antes de escribir

1. **Qué pasa en el video** (el guion, la transcripción `proyectos/<slug>/transcripcion.json`, `texto-propuesto.md` o una frase del creador).
2. **Quién lo ve** (una persona concreta, no "todos") y **qué prueba hay** (un resultado, una pantalla, un antes/después, un número que el creador puede respaldar).
3. **Su voz**: `voice.md` (ruta en `creador.json` → `voz`) y el estilo activo (`estilo/estilos/<id>/perfil.md`).
4. Si existe, `HOOKS.md` en la raíz con nicho, espectador, pruebas, formatos que le funcionan, CTA y palabras prohibidas. Si no existe y el creador va a usar esto seguido, ofrece crearlo con [references/mapa-al-editor.md](references/mapa-al-editor.md#hooksmd) (no lo crees sin su sí).

Si falta la prueba, dilo: un gancho que promete algo que el video no muestra es el peor gancho.

## Flujo

1. **Diagnóstico** del gancho actual (si hay): pásalo por las 4 fallas y el panel de espectadores de [references/diagnostico-y-formatos.md](references/diagnostico-y-formatos.md). Una línea por falla: sí/no y por qué, citando el segundo exacto de la transcripción.
2. **Opciones**: escribe **3 ganchos de formatos distintos** (no tres versiones del mismo). Cada uno con:
   - **Frase hablada** (lo que dice en 0–3 s; ≤ 15 palabras; sin saludo ni "en este video").
   - **Titular en pantalla** (2 renglones ≤ 24 caracteres; dice *qué pasó*; la voz dice *por qué o cómo*).
   - **Primer cuadro** (qué se ve en el cuadro 0: un sujeto, acción ya en curso, la prueba a la vista).
   - **Open loop** (qué pregunta deja abierta) y **dónde se cierra** (segundo aproximado del payoff).
   - **Rehook** entre los 3 y 10 s (ver [references/rehooks-y-retencion.md](references/rehooks-y-retencion.md)).
   - **Riesgo** honesto (p. ej. "promete más de lo que muestras al segundo 20").
3. **Recomienda uno** y di por qué en una línea (qué falla evita, qué prueba usa).
4. **Bájalo al editor** con [references/mapa-al-editor.md](references/mapa-al-editor.md): titular en `notas-director.json`, tarjeta o sticker del gancho, primer insert, cortes del arranque. Si el reel aún no se graba, deja el gancho en el guion (`/guion`).
5. **Revisa el borrador**: en `/editar --slug <slug> --borrador`, mira los primeros 3 s del borrador (`proyectos/<slug>/salida/borrador-vN.mp4`) con el checklist de la referencia de retención. Si la primera capa llega después de ~1.3 s o el titular tapa la cara, dilo.

## Reglas que no se rompen

- **Sin cifras inventadas.** Un número entra al gancho solo si el creador lo puede respaldar (su dato, su captura, su fuente). "La mayoría", "casi nadie" o un rango honesto valen más que un 87 % inventado.
- **Sin promesas que el video no cumple**, sin "viral garantizado", sin tendencias que no se pueden mostrar, sin citas falsas, sin tiempos inventados ("en 5 minutos") si no es verdad.
- **Salud, dinero y legal**: nada de "sin dolor", "seguro", "garantizado". Si el tema es delicado, gancho de curiosidad, no de promesa.
- **No se ataca al espectador** ("si no sabes esto eres tonto"); se nombra su situación.
- **Deseo, no tarea**: "deja de perder clientes por WhatsApp" > "aprende a configurar respuestas rápidas".
- **El payoff tiene que estar a la altura** del gancho y llegar antes de que se aburra.
- **No reescribas lo que el creador dijo** en el video: si el mejor gancho está en el segundo 14, propón moverlo con un corte (`texto-propuesto.md`) o regrabar la primera frase; nunca inventes una frase que no dijo para el audio.

## Salida

Una tarjeta corta (≈ 300–500 palabras): diagnóstico (si había gancho), 3 opciones con sus 6 campos, la recomendada, y los cambios exactos para el editor (JSON listo para `notas-director.json` y qué corte del arranque proponer). Nada más.

## Procedencia

Síntesis propia en español de ideas de varios repos abiertos (MIT y Apache-2.0) y de un plugin propio de Starbots; no copia sus textos. Lista completa, licencias y aviso de modificación en [references/procedencia.md](references/procedencia.md) y en `THIRD_PARTY_NOTICES.md`.
