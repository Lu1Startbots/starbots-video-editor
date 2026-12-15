<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT -->
# Rehooks, open loops y retención

Síntesis propia. Procedencia en [procedencia.md](procedencia.md).

## El sistema completo (no solo la primera frase)

```
0–1 s   primer cuadro + primera palabra (sujeto, acción en curso, prueba visible)
0–3 s   gancho hablado + titular   → se reconoce + le falta algo
3–10 s  rehook                      → confirma que se queda por buena razón
…       escalera de valor           → cada 5–8 s algo nuevo (dato, paso, giro)
payoff  la respuesta del open loop  → a la altura de la promesa
cierre  CTA concreto                → una acción, no tres
```

## Open loop

- Abre **una** pregunta en el gancho y **guarda la respuesta** (no la digas en la misma frase).
- Di cuándo llega si ayuda: "el tercero es el que nadie usa".
- Ciérrala antes del final; un loop que nunca se cierra se siente como trampa.
- Un loop nuevo puede abrirse justo antes de cerrar el anterior para el tramo medio.

## Rehook (3–10 s)

Es la segunda razón para quedarse. Tres tipos:

| Tipo | Ejemplo | En el editor |
|---|---|---|
| **Hablado** | "Y no, no es lo que estás pensando." / "Pero lo raro es el paso 2." | Ya está en la transcripción: no se corta en `texto-propuesto.md` |
| **Visual** | Cambio de plano, zoom, insert de la prueba, demo que arranca | Un insert o demo en `notas-director.json` → `inserts` (los zooms los decide el director con el estilo) |
| **Texto** | Tarjeta corta con la palabra clave o el número | `tarjetas_forzadas` con `desde_palabra` |

## Movimientos para no perderlos en el tramo medio

Si hay un tramo "muerto" (explicación sin imagen nueva más de ~5 s), usa uno:

1. **Prueba inmediata**: mostrar lo que se acaba de decir (captura, demo, B-roll).
2. **Imaginar el resultado**: "imagina que mañana…".
3. **Segundo contraste**: antes/después, caro/barato, lento/rápido.
4. **Nombrar el método**: ponerle nombre a lo que se explica ("la regla de los 3 mensajes").
5. **Responder la objeción** que el escéptico tiene en ese momento.
6. **Concretar**: cambiar lo abstracto por un caso con nombre, número o pantalla.

Regla útil de estudio: **cada escena muestra lo que dice la voz** y **nada queda quieto más de ~1 s** sin un cambio (zoom, corte, capa). El editor ya lo empuja con su ritmo de capas; si el creador quiere más, súbelo en el perfil de estilo, no a mano en cada reel.

## Checklist de los primeros 3 s (sobre el borrador)

- [ ] Cuadro 0: hay un sujeto claro y algo pasando (no una pantalla en negro, no un logo).
- [ ] Primera palabra útil antes de 0.5 s (sin aire al inicio: lo cuida `cortes.ts`).
- [ ] Titular visible antes de ~1.3 s y legible sin sonido.
- [ ] El titular no tapa la cara ni la boca (el plan del director lo protege; confírmalo en el borrador).
- [ ] La frase hablada y el titular no dicen lo mismo palabra por palabra.
- [ ] El open loop está claro y el payoff está en el video.
- [ ] Hay un rehook antes del segundo 10.
- [ ] La marca de agua no tapa nada importante (esquina inferior derecha de la zona segura; se mueve o se apaga en `creador.json` → `marca_agua`).

## Pistas visuales del gancho

Un buen primer cuadro tiene: **un solo sujeto**, **conflicto o tensión visible**, **acción ya en curso** (no "a punto de empezar"), **evidencia** a la vista y un **resultado sin terminar** (dan ganas de ver cómo acaba). Para comparar con reels de referencia usa `npx tsx herramientas/estilo/referencia.ts <mp4|URL> --estilo <id>` y abre su `gancho.jpg`.
