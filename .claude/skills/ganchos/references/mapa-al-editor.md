<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT -->
# Del gancho al editor

Cómo se convierte cada pieza del gancho en algo que el pipeline de `/editar` ya entiende. Nada de esto cambia el
esquema: todo va por `notas-director.json`, el texto aprobado y el perfil de estilo.

| Pieza del gancho | Dónde vive | Cómo |
|---|---|---|
| Frase hablada | Audio del crudo | Si el gancho ya está pero tarde, propón cortar lo de antes en `texto-propuesto.md` (paso "cortes"). Si no lo dijo, se regraba o se usa `/voz-local` para un borrador; nunca se inventa audio con su voz. |
| Titular | `notas-director.json` → `titular` | `"titular": "Deja de perder\nclientes por chat"` (2 renglones ≤ 24 caracteres). Con caja propia: `{"texto": "…", "caja": {"x": 540, "y": 300}}`. |
| Palabra clave del rehook | `tarjetas_forzadas` | `{"texto": "Paso 2", "desde_palabra": "paso#1"}` (≤ 48 caracteres; tus tarjetas van de 2–3 palabras). |
| Prueba en el cuadro 0–3 | `inserts` | Primero `npx tsx herramientas/procesar-inserts.ts <slug> <archivo>`; luego `{"asset": "p/<slug>/inserts/<id>.mp4", "layout": "tarjeta", "desde": 0.2, "duracion": 2.5}`. |
| Logo de la marca que nombra | `stickers_forzados` | `{"id_catalogo": "logo-github-tile", "desde_palabra": "GitHub#1"}` (si falta: `/stickers`). |
| Quitar algo que compite con el gancho | `quitar` | Ruta del asset o id de la capa propuesta por el director. |
| Ritmo del arranque | Perfil de estilo | `estilo/estilos/<id>/perfil.json` → `motor` (no a mano en cada reel). Cambios de estilo: `/entrenar-estilo`. |

Después de escribir `notas-director.json`: `npx tsx herramientas/director.ts <slug>` y sigue con `/editar --slug <slug> --borrador`.

## HOOKS.md

Archivo opcional en la raíz (ignóralo si el creador no lo quiere). Se crea **solo con su sí**. Forma sugerida:

```markdown
# HOOKS.md
- Nicho: (en una frase)
- Quién lo ve: (una persona concreta: edad, trabajo, qué le duele)
- Pruebas que tengo: (resultados, capturas, clientes con permiso, números que puedo respaldar y de dónde salen)
- Mi voz: (cómo hablo; palabras que sí digo)
- Formatos que me funcionan: (con 1 ejemplo cada uno, fecha y reel)
- CTA habitual: (una sola acción)
- Prohibido: (palabras, promesas o temas que no toco)
- Aprendizajes: (fechados: "2026-12-15 · los ganchos con pantalla primero retienen mejor en mis reels de herramientas")
```

Los aprendizajes se apuntan con fecha y fuente (el reel y qué se observó). Si no hay datos, se escribe "sin datos aún",
nunca un número supuesto.
