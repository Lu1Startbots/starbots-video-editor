<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT -->
# Storyboard y revisión

Síntesis propia. Procedencia en [procedencia.md](procedencia.md).

## Plantilla de storyboard

| # | Segundos (aprox.) | Voz | Se ve | Texto en pantalla | Capa en el editor |
|---|---|---|---|---|---|
| 1 | 0–3 | (gancho) | Primer cuadro: sujeto + acción en curso | Titular 2 renglones | `titular` |
| 2 | 3–8 | (tensión + rehook) | Zoom / insert de la prueba | Palabra clave | `tarjetas_forzadas` (los zooms los pone el director) |
| 3 | 8–20 | (desarrollo) | Demo / captura / B-roll | — | `inserts` (`p/<slug>/inserts/…`), `/grabar-demo` |
| 4 | 20–30 | (payoff) | El resultado | Número o frase corta | tarjeta o sticker |
| 5 | 30–35 | (CTA) | Toma del creador o cierre | "Comenta PALABRA" | tarjeta |

- Los segundos son **estimados** (≈ 2.5 palabras por segundo hablado); los reales salen de whisper al editar.
- "Se ve" nunca queda vacío. Si no hay nada que mostrar, la frase sobra o falta una prueba.
- Texto en pantalla dentro de la **zona segura** del editor (`src/estilo/zona-segura.ts`: capas entre y 220 y 1600 en la base 1080×1920; la columna de íconos a la derecha queda libre). La marca de agua ocupa por defecto la esquina inferior derecha de esa zona.

## Checklist de revisión (antes de grabar)

| Punto | PASS si… |
|---|---|
| Gancho | Pasa las 4 fallas de `/ganchos` y hay prueba en el video |
| Pregunta central | Hay una sola y la primera frase y el primer cuadro apuntan a ella |
| Loop | Se abre en 0–3 s y se cierra antes del CTA |
| Rehook | Hay uno antes del segundo 10 |
| Pruebas | Cada afirmación tiene clase (observado / inferido / desconocido) y fuente si es observada |
| Ritmo | Algo nuevo cada 5–8 s; ninguna escena sin nada que mostrar |
| CTA | Una sola acción, al final, sin relleno después |
| Voz | Suena al creador (`voice.md`), nada de su lista "Prohibido" |
| Duración | Dentro de lo que el creador suele publicar (ver su perfil de estilo) |
| Licencias | Todo B-roll, música, logo o captura de terceros tiene licencia o permiso (`biblioteca/LICENCIAS.md`) |
| IA | Si hay voz o B-roll generados con IA, se avisa donde la plataforma lo pida |

**FAIL** (no se graba hasta arreglarlo): afirmación observada sin fuente, promesa sin payoff, prueba que no existe,
material sin licencia. Lo demás son observaciones.

## Revisión del borrador (después de `/editar --borrador`)

Toma 3–5 capturas del borrador (inicio, rehook, mitad, payoff, CTA) y revisa: texto legible y dentro de la zona segura,
nada tapa la cara en el gancho, la marca de agua no choca con subtítulos, los inserts muestran lo que dice la voz. Lo que
haya que cambiar va con `/ajustar`.
