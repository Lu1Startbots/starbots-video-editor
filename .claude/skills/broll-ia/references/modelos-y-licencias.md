<!-- Copyright (c) 2026 Starbots (Luis Rendón) · starbots.dev · MIT -->
# Modelos abiertos para B-roll y sus licencias

Tabla **orientativa** (2026-12-15) para planear. La licencia que vale es la de la **ficha oficial** del modelo en la
versión exacta que se use: ábrela antes de generar algo que se vaya a publicar o a cobrar. Este repo no incluye ni
descarga ningún modelo de esta tabla.

## Video

| Modelo | Dónde | Licencia de los pesos | Condiciones a decirle al creador |
|---|---|---|---|
| Wan 2.1 / Wan 2.2 | [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) · [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | Apache-2.0 | Permisiva. Pide GPU con bastante VRAM en las versiones grandes; hay versiones chicas |
| Mochi 1 | [genmoai/mochi](https://github.com/genmoai/mochi) | Apache-2.0 | Permisiva; pesada para GPU de casa |
| LTX-Video | [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) | Cambió entre versiones | Revisa la licencia de la versión exacta: las recientes usan una licencia propia de pesos abiertos con condiciones comerciales |
| HunyuanVideo | [Tencent/HunyuanVideo](https://github.com/Tencent/HunyuanVideo) | Tencent Hunyuan Community License | **No aplica** en la Unión Europea, Reino Unido ni Corea del Sur, y tiene condiciones para servicios muy grandes. Léela completa |
| CogVideoX | [THUDM/CogVideo](https://github.com/THUDM/CogVideo) | Depende del tamaño | La versión 2B y la 5B tienen licencias distintas; revisa la del tamaño que uses |

## Imagen (para fondos, inserts fijos o como primer cuadro de imagen-a-video)

| Modelo | Dónde | Licencia | Condiciones |
|---|---|---|---|
| FLUX.1 [schnell] | [black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) | Apache-2.0 | Permisiva |
| FLUX.1 [dev] | [black-forest-labs/FLUX.1-dev](https://huggingface.co/black-forest-labs/FLUX.1-dev) | FLUX.1 [dev] Non-Commercial License | **No comercial** para el modelo; lee qué dice sobre las imágenes generadas antes de usarlas en algo que se cobra |
| Stable Diffusion XL | [stabilityai/stable-diffusion-xl-base-1.0](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) | CreativeML Open RAIL++-M | Uso permitido con restricciones de uso (lista en la licencia) |
| Stable Diffusion 3.5 | [stabilityai](https://huggingface.co/stabilityai) | Stability AI Community License | Gratis bajo un tope de ingresos anuales; arriba de eso pide licencia empresarial |

## Dónde corre

| Opción | Costo | Cuándo |
|---|---|---|
| **GPU propia** con [ComfyUI](https://github.com/comfyanonymous/ComfyUI) (GPL-3.0; se usa como programa aparte, este repo no incluye su código) | Luz y disco | Si tienes NVIDIA con VRAM suficiente para el modelo |
| **GPU por hora** (proveedores tipo RunPod, Vast.ai u otros) | Por hora; los precios cambian, se consultan el día que se usan | Modelos grandes o sin GPU propia. **Es gasto: pide un sí con el monto estimado** |
| **Gratis en la nube** (cuotas gratuitas, notebooks) | 0, con límites | Pruebas cortas; no para un plan con fecha |

Cómo levantar ComfyUI, qué workflows usar y cómo bajar cada modelo: [starbots-creative-studio](https://github.com/Lu1Startbots/starbots-creative-studio).

## Buenas prácticas

- Empieza con 3 grupos de tomas; genera más solo si los primeros sirven.
- Prompts visuales concretos (sujeto, acción, luz, lente, movimiento de cámara), **sin texto** dentro de la imagen.
- 9:16 para pantalla completa; 16:9 o 1:1 si va en tarjeta.
- 2–5 s por toma de video; el editor la recorta con `duracion` y `trim_desde`.
- Guarda semilla y workflow para poder repetir una toma.
