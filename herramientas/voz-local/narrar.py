# Copyright (c) 2026 Starbots (Luis Rendón)
# SPDX-License-Identifier: MIT
"""
narrar.py — voz en off gratis y local con Kokoro-82M (edición Starbots). Convierte un guion en una pista de voz que
el editor usa como si fuera tu crudo: para reels sin cara, voz en off sobre B-roll o un borrador antes de grabar.

    python herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema
    python herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema --video --fondo color:#050307
    python herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema --video --fondo entrada/broll.mp4
    python herramientas/voz-local/narrar.py --voces                                  # lista las voces del modelo

Opciones: --voz <id> (es: em_alex, ef_dora, em_santa · en: af_heart, af_bella, am_michael…), --idioma es|en,
--velocidad 0.5–2 (1.0 natural), --pausa <s> entre frases (0.25), --pronunciacion <json>, --video, --fondo
color:#RRGGBB | <imagen> | <video>, --forzar (vuelve a sintetizar aunque haya caché).
Por defecto voz, velocidad e idioma salen de creador.json (voz_local.voz, voz_local.velocidad, idioma).

Sale en narraciones/<slug>/ (carpeta ignorada por git; se puede regenerar):
  - narracion.wav            PCM 16 bits, mono, 24 kHz, pico a −1 dBFS (el render final la deja a −14 LUFS).
  - narracion.timeline.json  frase por frase: texto, texto hablado, desde/hasta en segundos, voz, velocidad, hashes.
  - narracion.srt            un cue por frase (alineado a los clips medidos, NO a palabras; las palabras las mide
                             whisper cuando el reel pasa por /editar).
  - narracion.mp4            con --video: 1080×1920, 30 fps, H.264 + AAC 48 kHz, la voz sobre el fondo elegido. Es
                             un crudo normal: npx tsx herramientas/editar.ts narraciones/<slug>/narracion.mp4 --slug <slug>
  - frases/                  caché por frase (texto + voz + velocidad); otra corrida reutiliza lo que no cambió.

Reglas: nunca recorta ni acelera una onda generada para que "quepa"; solo quita el silencio digital del principio y
del final de cada frase. No llama a ningún servicio (los modelos se bajan una vez con descargar_modelos.py).
Códigos: 0 bien · 1 fallo interno · 2 argumentos, guion o modelos que faltan · 3 ffmpeg falló.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

# Windows: con la salida en un pipe la consola usa cp1252 y no sabe escribir ✔, → ni otras letras; todo va en UTF-8.
for _flujo in (sys.stdout, sys.stderr):
	try:
		_flujo.reconfigure(encoding='utf-8', errors='replace')
	except (AttributeError, ValueError):
		pass

RAIZ = Path(__file__).resolve().parents[2]
TASA_DESTINO = 48000
PATRON_SLUG = re.compile(r'^[a-z0-9_][a-z0-9_-]{0,79}$')
IDIOMAS_KOKORO = {'es': 'es', 'en': 'en-us'}
VOZ_POR_IDIOMA = {'es': 'em_alex', 'en': 'af_heart'}
MAX_FRASE = 120
MIN_FRASE = 40  # Kokoro suena débil en frases muy cortas: se juntan con la siguiente
os.environ.setdefault('OMP_NUM_THREADS', '4')


def salir(que: str, porque: str, siguiente: str, codigo: int) -> None:
	sys.stderr.write(f'No pude {que}: {porque}. Siguiente paso: {siguiente}.\n')
	sys.exit(codigo)


def carpeta_modelos() -> Path:
	base = os.environ.get('EDITOR_MODELOS') or str(Path.home() / '.cache' / 'video-editor' / 'modelos')
	return Path(base).expanduser() / 'kokoro'


def leer_creador() -> dict:
	ruta = RAIZ / 'creador.json'
	if not ruta.exists():
		return {}
	try:
		return json.loads(ruta.read_text(encoding='utf-8'))
	except Exception:
		salir('leer creador.json', 'no es JSON válido', 'corrígelo con creador.example.json como guía', 2)
	return {}


# ───────────────────────────── guion → frases ─────────────────────────────


def limpiar_markdown(texto: str) -> str:
	"""Quita lo que no se dice: encabezados, bloques de código, comentarios HTML, viñetas, negritas y enlaces."""
	texto = re.sub(r'```.*?```', ' ', texto, flags=re.S)
	texto = re.sub(r'<!--.*?-->', ' ', texto, flags=re.S)
	lineas = []
	for linea in texto.splitlines():
		s = linea.strip()
		if not s or s.startswith('#') or s.startswith('>') or s.startswith('|') or re.fullmatch(r'[-*_]{3,}', s):
			continue
		s = re.sub(r'^([-*+]|\d+[.)])\s+', '', s)
		s = re.sub(r'^(\*\*|__)[^*_]{1,40}?:\s*(\*\*|__)\s*', '', s)  # "**Gancho:** …": la etiqueta no se lee
		s = re.sub(r'^(\*\*|__)[^*_]{1,40}?(\*\*|__):\s*', '', s)  # "**Gancho**: …"
		s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
		s = re.sub(r'[*_`]+', '', s)
		s = re.sub(r'\[(pausa|PAUSA|beat|BEAT)\]', '', s)
		lineas.append(s)
	return ' '.join(lineas)


def partir_en_frases(texto: str) -> list[str]:
	"""Frases ≤ MAX_FRASE caracteres, cortadas en punto, luego en coma; las muy cortas se juntan con la siguiente."""
	texto = ' '.join(texto.split())
	if not texto:
		return []
	oraciones = re.split(r'(?<=[.!?…])\s+', texto)
	piezas: list[str] = []
	for oracion in oraciones:
		if len(oracion) <= MAX_FRASE:
			piezas.append(oracion)
			continue
		pendiente = ''
		for clausula in re.split(r'(?<=[,;:])\s+', oracion):
			candidato = f'{pendiente} {clausula}'.strip()
			if pendiente and len(candidato) > MAX_FRASE:
				piezas.append(pendiente)
				pendiente = clausula
			else:
				pendiente = candidato
		if pendiente:
			piezas.append(pendiente)
	cortadas: list[str] = []
	for p in piezas:
		if len(p) <= MAX_FRASE:
			cortadas.append(p)
		else:
			cortadas.extend(textwrap.wrap(p, width=MAX_FRASE, break_long_words=False, break_on_hyphens=False))
	juntas: list[str] = []
	for p in cortadas:
		if juntas and len(juntas[-1]) < MIN_FRASE and len(juntas[-1]) + 1 + len(p) <= MAX_FRASE:
			juntas[-1] = f'{juntas[-1]} {p}'
		else:
			juntas.append(p)
	assert ' '.join(' '.join(juntas).split()) == texto, 'partir_en_frases cambió el texto'
	return juntas


def leer_guion(ruta: Path) -> list[dict]:
	if not ruta.exists():
		salir('leer el guion', f'no existe {ruta}', 'revisa la ruta de --guion', 2)
	crudo = ruta.read_text(encoding='utf-8')
	if ruta.suffix.lower() == '.json':
		try:
			datos = json.loads(crudo)
		except json.JSONDecodeError as error:
			salir('leer el guion', f'{ruta.name} no es JSON válido ({error})', 'corrígelo o usa un .md/.txt', 2)
		lista = datos.get('segmentos') or datos.get('segments') or []
		segmentos = []
		for i, s in enumerate(lista, 1):
			texto = (s.get('texto') or s.get('text') or '').strip()
			if texto:
				segmentos.append({'id': str(s.get('id') or f'F{i:02d}'), 'texto': ' '.join(texto.split())})
		if not segmentos:
			salir('leer el guion', f'{ruta.name} no trae "segmentos" con "texto"', 'usa {"segmentos": [{"id": "F01", "texto": "…"}]}', 2)
		return segmentos
	frases = partir_en_frases(limpiar_markdown(crudo))
	if not frases:
		salir('leer el guion', f'{ruta.name} no tiene texto que decir', 'escribe el guion (los encabezados # no se leen en voz alta)', 2)
	return [{'id': f'F{i:02d}', 'texto': f} for i, f in enumerate(frases, 1)]


def leer_pronunciacion(ruta: Path | None) -> dict[str, str]:
	if ruta is None:
		por_defecto = RAIZ / 'biblioteca' / 'pronunciacion.json'
		if not por_defecto.exists():
			return {}
		ruta = por_defecto
	if not ruta.exists():
		salir('leer la pronunciación', f'no existe {ruta}', 'revisa --pronunciacion', 2)
	try:
		datos = json.loads(ruta.read_text(encoding='utf-8'))
	except json.JSONDecodeError as error:
		salir('leer la pronunciación', f'{ruta.name} no es JSON válido ({error})', 'corrígelo', 2)
	reemplazos = datos.get('reemplazos', datos)
	return {k: v for k, v in reemplazos.items() if isinstance(k, str) and isinstance(v, str) and not k.startswith('_')}


def texto_hablado(texto: str, reemplazos: dict[str, str]) -> str:
	"""Solo cambia cómo se PRONUNCIA (marcas, siglas); el texto del guion y del SRT queda igual."""
	for original in sorted(reemplazos, key=len, reverse=True):
		texto = re.sub(r'(?<!\w)' + re.escape(original) + r'(?!\w)', reemplazos[original], texto)
	return texto


# ───────────────────────────── síntesis ─────────────────────────────


def motor_kokoro():
	try:
		import onnxruntime as ort
		from kokoro_onnx import Kokoro
	except ImportError:
		salir('cargar Kokoro', 'faltan paquetes de Python (kokoro-onnx, onnxruntime, soundfile)', 'instala herramientas/voz-local/requirements.txt en el .venv (ver la skill /voz-local)', 2)
	carpeta = carpeta_modelos()
	modelo, voces = carpeta / 'kokoro-v1.0.onnx', carpeta / 'voices-v1.0.bin'
	if not modelo.exists() or not voces.exists():
		salir('cargar Kokoro', f'faltan los modelos en {carpeta}', 'corre python herramientas/voz-local/descargar_modelos.py (~354 MB, una sola vez)', 2)
	opciones = ort.SessionOptions()
	opciones.intra_op_num_threads = int(os.environ.get('OMP_NUM_THREADS', '4'))
	sesion = ort.InferenceSession(str(modelo), sess_options=opciones, providers=['CPUExecutionProvider'])
	return Kokoro.from_session(sesion, str(voces))


def clave_cache(texto: str, voz: str, velocidad: float, idioma: str) -> str:
	return hashlib.sha256(f'kokoro-v1.0|{voz}|{velocidad:.3f}|{idioma}|{texto}'.encode('utf-8')).hexdigest()[:12]


def sintetizar(motor, texto: str, voz: str, velocidad: float, idioma: str):
	import numpy as np

	muestras, tasa = motor.create(texto, voice=voz, speed=velocidad, lang=idioma)
	activas = np.flatnonzero(np.abs(muestras) > 0.003)
	if len(activas) == 0:
		salir('sintetizar una frase', f'Kokoro devolvió silencio para «{texto[:60]}»', 'revisa el texto (¿solo símbolos?) o prueba otra voz', 1)
	margen = int(tasa * 0.06)
	# Solo se quita el silencio digital de las orillas; nunca se recorta voz ni se acelera para que quepa.
	return muestras[max(0, activas[0] - margen) : min(len(muestras), activas[-1] + margen)], tasa


def sha256_archivo(ruta: Path) -> str:
	h = hashlib.sha256()
	with ruta.open('rb') as f:
		for trozo in iter(lambda: f.read(1 << 20), b''):
			h.update(trozo)
	return h.hexdigest()


def nombre_guion(ruta: Path) -> str:
	"""Ruta del guion relativa al repo (o solo su nombre si vive afuera): el timeline no guarda rutas de tu compu."""
	try:
		return ruta.resolve().relative_to(RAIZ).as_posix()
	except ValueError:
		return ruta.name


def marca_srt(segundos: float) -> str:
	ms = round(segundos * 1000)
	return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


# ───────────────────────────── video ─────────────────────────────


def hacer_video(wav: Path, mp4: Path, fondo: str, duracion: float) -> None:
	ffmpeg = shutil.which('ffmpeg')
	if not ffmpeg:
		salir('hacer el video', 'no encuentro ffmpeg', 'corre npx tsx herramientas/instalar.ts (o instala ffmpeg) y repite con --video', 2)
	vf = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p'
	if fondo.startswith('color:'):
		color = fondo[len('color:') :].lstrip('#')
		if not re.fullmatch(r'[0-9A-Fa-f]{6}', color):
			salir('hacer el video', f'"{fondo}" no es un color', 'usa --fondo color:#RRGGBB', 2)
		entrada = ['-f', 'lavfi', '-i', f'color=c=0x{color}:s=1080x1920:r=30']
		vf = 'format=yuv420p'
	else:
		ruta = Path(fondo)
		if not ruta.exists():
			salir('hacer el video', f'no existe el fondo {fondo}', 'revisa la ruta de --fondo', 2)
		if ruta.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'):
			entrada = ['-loop', '1', '-i', str(ruta)]
		else:
			entrada = ['-stream_loop', '-1', '-i', str(ruta)]
	cmd = [
		ffmpeg, '-y', '-loglevel', 'error', *entrada, '-i', str(wav),
		'-map', '0:v:0', '-map', '1:a:0', '-vf', vf, '-r', '30',
		'-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
		'-c:a', 'aac', '-b:a', '192k', '-ar', str(TASA_DESTINO), '-t', f'{duracion:.3f}', '-movflags', '+faststart', str(mp4),
	]
	r = subprocess.run(cmd, capture_output=True, text=True)
	if r.returncode != 0:
		salir('hacer el video', (r.stderr or 'ffmpeg falló').strip().splitlines()[-1], 'revisa el archivo de --fondo o usa --fondo color:#050307', 3)


# ───────────────────────────── main ─────────────────────────────


def main(argv: list[str]) -> None:
	creador = leer_creador()
	pref = creador.get('voz_local') if isinstance(creador.get('voz_local'), dict) else {}
	p = argparse.ArgumentParser(prog='narrar.py', description='Voz en off local con Kokoro-82M (edición Starbots).')
	p.add_argument('--guion', type=Path)
	p.add_argument('--slug')
	p.add_argument('--voz', default=pref.get('voz'))
	p.add_argument('--idioma', choices=sorted(IDIOMAS_KOKORO), default=creador.get('idioma') if creador.get('idioma') in IDIOMAS_KOKORO else 'es')
	p.add_argument('--velocidad', type=float, default=float(pref.get('velocidad') or 1.0))
	p.add_argument('--pausa', type=float, default=0.25)
	p.add_argument('--pronunciacion', type=Path)
	p.add_argument('--video', action='store_true')
	p.add_argument('--fondo', default='color:#050307')
	p.add_argument('--forzar', action='store_true')
	p.add_argument('--voces', action='store_true', help='lista las voces del modelo y sale')
	a = p.parse_args(argv)

	if a.voces:
		motor = motor_kokoro()
		voces = sorted(motor.get_voices())
		print('Español: ' + ', '.join(v for v in voces if v[:2] in ('ef', 'em')))
		print('Inglés (EE. UU.): ' + ', '.join(v for v in voces if v[:2] in ('af', 'am')))
		print(f'Todas ({len(voces)}): ' + ', '.join(voces))
		return
	if not a.guion or not a.slug:
		salir('leer los argumentos', 'faltan --guion o --slug', 'usa: python herramientas/voz-local/narrar.py --guion guion.md --slug 2026-12-15-tema', 2)
	if not PATRON_SLUG.fullmatch(a.slug):
		salir('leer los argumentos', f'"{a.slug}" no es un slug válido', 'usa solo minúsculas, números, "_" y "-" (p. ej. 2026-12-15-tema)', 2)
	if not 0.5 <= a.velocidad <= 2:
		salir('leer los argumentos', f'--velocidad {a.velocidad} está fuera de 0.5–2', 'usa algo entre 0.9 y 1.15 para reels', 2)
	if not 0 <= a.pausa <= 2:
		salir('leer los argumentos', f'--pausa {a.pausa} está fuera de 0–2 s', 'usa 0.2–0.4', 2)

	import numpy as np
	import soundfile as sf

	idioma = IDIOMAS_KOKORO[a.idioma]
	voz = a.voz or VOZ_POR_IDIOMA[a.idioma]
	segmentos = leer_guion(a.guion)
	reemplazos = leer_pronunciacion(a.pronunciacion)
	motor = motor_kokoro()
	if voz not in motor.get_voices():
		salir('elegir la voz', f'"{voz}" no está en el modelo', 'corre narrar.py --voces para ver las que hay', 2)

	salida = RAIZ / 'narraciones' / a.slug
	(salida / 'frases').mkdir(parents=True, exist_ok=True)
	clips = []
	for s in segmentos:
		hablado = texto_hablado(s['texto'], reemplazos)
		ruta = salida / 'frases' / f'{s["id"]}-{clave_cache(hablado, voz, a.velocidad, idioma)}.wav'
		if ruta.exists() and not a.forzar:
			muestras, tasa = sf.read(ruta, dtype='float32')
		else:
			muestras, tasa = sintetizar(motor, hablado, voz, a.velocidad, idioma)
			sf.write(ruta, muestras, tasa, subtype='PCM_16')
		clips.append((s, hablado, muestras, tasa))
		print(f'{s["id"]} {len(muestras) / tasa:5.2f} s  {s["texto"][:70]}', flush=True)
	usadas = {f'{s["id"]}-{clave_cache(h, voz, a.velocidad, idioma)}.wav' for s, h, *_ in clips}
	for viejo in (salida / 'frases').glob('*.wav'):
		if viejo.name not in usadas:
			viejo.unlink()  # caché de frases que ya no están en el guion
	tasas = {t for *_, t in clips}
	if len(tasas) != 1:
		salir('juntar las frases', f'salieron tasas distintas ({sorted(tasas)})', 'borra narraciones/<slug>/frases y repite', 1)
	tasa = tasas.pop()

	inicio, final = 0.3, 0.5
	duracion = inicio + sum(len(m) / tasa for *_, m, _ in clips) + a.pausa * (len(clips) - 1) + final
	pista = np.zeros(int(round(duracion * tasa)) + 1, dtype=np.float32)
	actual = inicio
	linea = []
	for s, hablado, muestras, _ in clips:
		i0 = int(round(actual * tasa))
		pista[i0 : i0 + len(muestras)] = muestras
		fin = (i0 + len(muestras)) / tasa
		linea.append({'id': s['id'], 'texto': s['texto'], 'texto_hablado': hablado, 'desde': round(i0 / tasa, 3), 'hasta': round(fin, 3), 'duracion': round(len(muestras) / tasa, 3)})
		actual = fin + a.pausa
	pico = float(np.max(np.abs(pista)))
	if pico > 0:
		pista *= 0.891 / pico  # −1 dBFS; la sonoridad final (−14 LUFS) la pone render.ts
	wav = salida / 'narracion.wav'
	sf.write(wav, pista, tasa, subtype='PCM_16')

	modelos = {n: sha256_archivo(carpeta_modelos() / n) for n in ('kokoro-v1.0.onnx', 'voices-v1.0.bin')}
	datos = {
		'motor': 'kokoro-onnx', 'modelo': 'Kokoro-82M v1.0 (Apache-2.0)', 'sha256_modelos': modelos,
		'voz': voz, 'idioma': a.idioma, 'velocidad': a.velocidad, 'pausa_s': a.pausa, 'tasa_hz': tasa,
		'duracion_s': round(len(pista) / tasa, 3), 'guion': nombre_guion(a.guion), 'segmentos': linea,
		'nota': 'Tiempos por frase medidos sobre los clips generados; los tiempos por palabra los mide whisper en /editar.',
	}
	(salida / 'narracion.timeline.json').write_text(json.dumps(datos, ensure_ascii=False, indent='\t') + '\n', encoding='utf-8')
	cues = [f'{i}\n{marca_srt(s["desde"])} --> {marca_srt(s["hasta"])}\n' + '\n'.join(textwrap.wrap(s['texto'], width=42)) + '\n' for i, s in enumerate(linea, 1)]
	(salida / 'narracion.srt').write_text('\n'.join(cues), encoding='utf-8')

	print(f'Voz lista: narraciones/{a.slug}/narracion.wav · {datos["duracion_s"]:.2f} s · {len(linea)} frases · voz {voz} · velocidad {a.velocidad}')
	if a.video:
		mp4 = salida / 'narracion.mp4'
		hacer_video(wav, mp4, a.fondo, len(pista) / tasa)
		print(f'Crudo listo: narraciones/{a.slug}/narracion.mp4 → npx tsx herramientas/editar.ts narraciones/{a.slug}/narracion.mp4 --slug {a.slug}')


if __name__ == '__main__':
	main(sys.argv[1:])
