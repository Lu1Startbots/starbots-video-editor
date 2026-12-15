// Copyright (c) 2026 Starbots (Luis Rendón)
// SPDX-License-Identifier: MIT
import React from 'react';
import {Img, staticFile} from 'remotion';
import {cajaMarcaAgua, resolverMarcaAgua} from '../estilo/marca-agua';

/**
 * Marca de agua (edición Starbots): el logo fijo en una esquina de la zona segura durante todo el reel, encima de
 * todas las capas. Vive dentro del contenedor base 1080×1920 (escalado ×4/3 en Reel.tsx). Forma, valores por defecto y
 * cómo apagarla: src/estilo/marca-agua.ts.
 */
export const CapaMarcaAgua: React.FC<{marca?: unknown}> = ({marca}) => {
	const m = resolverMarcaAgua(marca);
	if (!m.activa) return null;
	const c = cajaMarcaAgua(m);
	return (
		<div data-marca-agua style={{position: 'absolute', left: c.x0, top: c.y0, width: c.x1 - c.x0, height: c.y1 - c.y0, opacity: m.opacidad, pointerEvents: 'none'}}>
			<Img src={staticFile(m.logo)} style={{width: '100%', height: '100%', objectFit: 'contain'}} />
		</div>
	);
};
