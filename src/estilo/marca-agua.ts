// Copyright (c) 2026 Starbots (Luis Rendón)
// SPDX-License-Identifier: MIT
/**
 * Marca de agua del reel (edición Starbots). Un logo pequeño y semitransparente en una esquina de la zona segura.
 *
 * - Activa por defecto con el símbolo de Starbots en blanco (biblioteca/marca/starbots-symbol-white-160.png).
 * - Se cambia o se apaga desde creador.json → "marca_agua" (armar-edl.ts la copia a la EDL) o a mano en la EDL:
 *     "marca_agua": {"activa": false}                                         → sin marca de agua
 *     "marca_agua": {"logo": "biblioteca/marca/mi-logo.png", "opacidad": 0.5} → tu logo (regístralo en biblioteca/LICENCIAS.md)
 * - Sin el campo (EDL de antes o sin preferencia del creador): MARCA_AGUA_POR_DEFECTO.
 * - La caja vive dentro de ZONA_SEGURA.capas (src/estilo/zona-segura.ts), así nunca la tapan la interfaz de arriba,
 *   tu nombre, el caption ni la columna de íconos. Coordenadas en px de la base 1080×1920.
 *
 * Puro: sin React, sin Remotion y sin Node (lo usan src/reel/MarcaAgua.tsx, la EDL y validar.ts).
 */
import {z} from 'zod';
import {ZONA_SEGURA, type CajaZona} from './zona-segura';

/** Logo por defecto, relativo a public/ (public/biblioteca → biblioteca/). */
export const LOGO_MARCA_STARBOTS = 'biblioteca/marca/starbots-symbol-white-160.png';

export const POSICIONES_MARCA = ['abajo-derecha', 'abajo-izquierda', 'arriba-derecha', 'arriba-izquierda'] as const;

export const MarcaAguaEsquema = z.object({
	/** false = sin marca de agua. */
	activa: z.boolean().default(true),
	/** Imagen relativa a public/ (PNG con transparencia). Se dibuja completa dentro de un cuadrado de tamano_px. */
	logo: z.string().min(1).default(LOGO_MARCA_STARBOTS),
	/** 0.05–1. Con 0.6 se ve sin competir con tus subtítulos. */
	opacidad: z.number().min(0.05).max(1).default(0.6),
	/** Esquina de la zona segura de capas (x 135–945, y 220–1600). */
	posicion: z.enum(POSICIONES_MARCA).default('abajo-derecha'),
	/** Lado del cuadrado del logo en px base (×4/3 en el lienzo real). */
	tamano_px: z.number().min(24).max(240).default(64),
	/** Aire entre el logo y el borde de la zona segura, en px base. */
	margen_px: z.number().min(0).max(120).default(16),
});

export type MarcaAgua = z.infer<typeof MarcaAguaEsquema>;

export const MARCA_AGUA_POR_DEFECTO: MarcaAgua = MarcaAguaEsquema.parse({});

/**
 * La marca que se dibuja: lo que traiga la EDL completado con los valores por defecto. Sin valor (o con uno que no
 * cumple la forma, p. ej. una EDL editada a mano con un typo) se usa la de por defecto; validar.ts sí marca el error.
 */
export function resolverMarcaAgua(m: unknown): MarcaAgua {
	if (m === undefined || m === null) return MARCA_AGUA_POR_DEFECTO;
	const r = MarcaAguaEsquema.safeParse(m);
	return r.success ? r.data : MARCA_AGUA_POR_DEFECTO;
}

/** Caja del logo (px base) dentro de la zona segura de capas, en la esquina que diga `posicion`. */
export function cajaMarcaAgua(m: MarcaAgua): CajaZona {
	const z = ZONA_SEGURA.capas;
	const lado = m.tamano_px;
	const derecha = m.posicion.endsWith('derecha');
	const abajo = m.posicion.startsWith('abajo');
	const x0 = derecha ? z.x1 - m.margen_px - lado : z.x0 + m.margen_px;
	const y0 = abajo ? z.y1 - m.margen_px - lado : z.y0 + m.margen_px;
	return {x0, y0, x1: x0 + lado, y1: y0 + lado};
}
