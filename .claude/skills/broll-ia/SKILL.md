---
name: broll-ia
description: Plans and brings in AI-generated B-roll and inserts made with open models (ComfyUI on your own GPU or a cheap rented one, through starbots-creative-studio) - shot plan, model and license check, cost approval, then procesar-inserts.ts and notas-director.json. Planea e integra B-roll generado con modelos abiertos (ComfyUI local o GPU barata por hora, vía starbots-creative-studio) - plan de tomas, licencia del modelo, aprobación de gasto y luego procesar-inserts.ts y notas-director.json. Use with /broll-ia, or when they say "generate b-roll", "AI inserts", "I have no footage for this part", "genera b-roll", "insertos con IA", "no tengo tomas para esta parte".
argument-hint: "<slug> [qué falta mostrar y en qué frase]"
---
<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT · edición Starbots de video-editor-architect -->

# /broll-ia

Responde en el idioma de `creador.json` → `idioma` (es/en). `CLAUDE.md` manda: **nada se gasta sin un sí** (la GPU
alquilada es gasto), las llaves nunca se leen ni se escriben aquí, los originales no se tocan.

Este repo **no genera** imágenes ni video: orquesta. La generación vive en
[starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio) (ComfyUI con modelos de pesos
abiertos, en tu GPU o en una alquilada por hora), sin pagar suscripciones de plataformas cerradas. Aquí se decide **qué**
generar, se revisa la **licencia** y se mete el resultado al reel con las herramientas de siempre.

## Cuándo sí y cuándo no

- **Sí**: B-roll **conceptual** (una metáfora visual, un ambiente, una transición, un fondo para un reel sin cara).
- **No**: como **prueba**. Un B-roll generado no demuestra nada; si el guion dice "esto pasó", se muestra la captura o la grabación real. Tampoco caras de personas reales, logos o marcas de terceros, ni UI inventada que parezca un producto real.
- **Texto, logos y UI** van en post (tarjetas, stickers, motion del editor), nunca "dibujados" por el modelo.

## Flujo

1. **Plan de tomas** (sin generar nada). Lee el guion o `proyectos/<slug>/transcripcion.json` y propone **máximo 3 grupos** de tomas para empezar. Por cada toma:

   | Campo | Ejemplo |
   |---|---|
   | id | `b01-ciudad-noche` |
   | frase donde entra | `desde_palabra: "ciudad#1"` |
   | propósito | ambiente / metáfora / transición / fondo |
   | tipo | imagen o video (duración 2–5 s) |
   | aspecto | 9:16 (o 16:9 para un insert en tarjeta) |
   | modelo sugerido y su licencia | ver `references/modelos-y-licencias.md` |
   | dónde corre | GPU propia (gratis) o alquilada (costo estimado y proveedor) |
   | prompt | descripción visual concreta, sin texto en la imagen |

2. **Aprobación**. Muestra el plan con el costo estimado (si hay GPU alquilada) y pide un **sí explícito** por el plan y el presupuesto. Sin sí, no se genera. GPU propia: igual se pide sí por el plan (tiempo y espacio en disco).
3. **Generar** en starbots-creative-studio, siguiendo sus instrucciones (ComfyUI, workflow, modelo). Si algo falla, **recupera lo que ya se generó** antes de reenviar (no se paga dos veces la misma toma).
4. **Revisar los originales**: abre cada archivo; descarta lo que tenga texto ilegible, manos o caras raras, logos que aparecen solos o algo que contradiga el guion.
5. **Meter al reel**:

   ```bash
   npx tsx herramientas/procesar-inserts.ts <slug> <archivo-o-carpeta>
   ```

   y en `proyectos/<slug>/notas-director.json`:

   ```json
   {
     "inserts": [
       {"asset": "p/<slug>/inserts/<id>.mp4", "tipo": "video", "layout": "pantalla-completa", "desde_palabra": "ciudad#1", "duracion": 2.5}
     ]
   }
   ```

   (`layout`: `tarjeta` o `pantalla-completa`; el id real lo imprime `procesar-inserts.ts`.) Luego `npx tsx herramientas/director.ts <slug>` y `/editar --slug <slug> --borrador`.
6. **Registrar**: en `proyectos/<slug>/broll-ia.md` apunta por toma el modelo, su versión, licencia, workflow, semilla y dónde corrió. Si el reel se publica con B-roll generado, se avisa donde la plataforma lo pida.

## Reglas

- Solo modelos con licencia que permita el uso que el creador le va a dar (comercial o no). Si la licencia tiene condiciones (territorio, ingresos, atribución, "no comercial"), se dicen **antes** del plan. Tabla en `references/modelos-y-licencias.md`; siempre manda la ficha oficial del modelo.
- Sin llaves en el repo ni en el chat: las del proveedor de GPU las maneja el creador en ese servicio.
- Las tomas generadas van a `entrada/` o a una carpeta del creador, nunca al repo; `procesar-inserts.ts` deja su copia en `proyectos/<slug>/inserts/`.
- Un B-roll generado nunca reemplaza una toma real del creador que exista.

## Procedencia

Síntesis propia. Ideas tomadas de la skill `generated-broll` de
[Ucmp0001/video-production-skills](https://github.com/Ucmp0001/video-production-skills) (MIT, pin `ea682de`): B-roll
conceptual no es evidencia, plan con propósito/modelo/duración/aspecto/costo antes de generar, pocos grupos al inicio,
texto y logos en post, aprobación por plan y presupuesto, recuperar tareas antes de reenviar, revisar originales y avisar
del uso de IA. Licencia completa en `third_party/licenses/Ucmp0001-video-production-skills.txt`.
