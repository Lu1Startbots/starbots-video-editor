# Copyright (c) 2026 Starbots (Luis Rendón)
# SPDX-License-Identifier: MIT
"""
descargar_modelos.py — baja los pesos de Kokoro-82M en ONNX para la voz local (edición Starbots).

    python herramientas/voz-local/descargar_modelos.py            # baja lo que falte y verifica sha256
    python herramientas/voz-local/descargar_modelos.py --revisar  # solo dice qué hay y qué falta (no baja nada)

- Destino: EDITOR_MODELOS/kokoro (por defecto ~/.cache/video-editor/modelos/kokoro), nunca dentro del repo.
- Origen: las releases públicas de github.com/thewh1teagle/kokoro-onnx (dominio permitido en el sandbox del repo).
- Pesos: Kokoro-82M de hexgrad, licencia Apache-2.0 (https://huggingface.co/hexgrad/Kokoro-82M). Envoltorio ONNX:
  kokoro-onnx, MIT. Los textos de las licencias están en third_party/licenses/.
- Cada archivo se verifica con su sha256; si no cuadra, se borra y sale con código 3.
- La síntesis (narrar.py) nunca llama a ningún servicio: todo corre en tu compu.

Códigos de salida: 0 bien · 1 fallo interno · 2 argumentos inválidos · 3 red o archivo que no cuadra.
"""
from __future__ import annotations

import hashlib
import os
import sys
import urllib.request
from pathlib import Path

# Windows: con la salida en un pipe la consola usa cp1252 y no sabe escribir ✔, → ni otras letras; todo va en UTF-8.
for _flujo in (sys.stdout, sys.stderr):
	try:
		_flujo.reconfigure(encoding='utf-8', errors='replace')
	except (AttributeError, ValueError):
		pass

MODELOS = (
	{
		'archivo': 'kokoro-v1.0.onnx',
		'url': 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx',
		'bytes': 325505369,
		'sha256': 'beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a',
	},
	{
		'archivo': 'voices-v1.0.bin',
		'url': 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin',
		'bytes': 28214398,
		'sha256': 'bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d',
	},
)


def salir(que: str, porque: str, siguiente: str, codigo: int) -> None:
	sys.stderr.write(f'No pude {que}: {porque}. Siguiente paso: {siguiente}.\n')
	sys.exit(codigo)


def carpeta_modelos() -> Path:
	base = os.environ.get('EDITOR_MODELOS') or str(Path.home() / '.cache' / 'video-editor' / 'modelos')
	return Path(base).expanduser() / 'kokoro'


def sha256(ruta: Path) -> str:
	h = hashlib.sha256()
	with ruta.open('rb') as f:
		for trozo in iter(lambda: f.read(1 << 20), b''):
			h.update(trozo)
	return h.hexdigest()


def estado(modelo: dict, carpeta: Path) -> str:
	ruta = carpeta / modelo['archivo']
	if not ruta.exists():
		return 'falta'
	if ruta.stat().st_size != modelo['bytes']:
		return 'incompleto'
	return 'ok' if sha256(ruta) == modelo['sha256'] else 'no-cuadra'


def bajar(modelo: dict, carpeta: Path) -> None:
	carpeta.mkdir(parents=True, exist_ok=True)
	destino = carpeta / modelo['archivo']
	temporal = destino.with_suffix(destino.suffix + '.parcial')
	mb = modelo['bytes'] / 1e6
	print(f'Bajando {modelo["archivo"]} ({mb:.0f} MB)…', flush=True)
	try:
		with urllib.request.urlopen(modelo['url'], timeout=60) as r, temporal.open('wb') as f:
			bajado = 0
			siguiente_aviso = 0.1
			while True:
				trozo = r.read(1 << 20)
				if not trozo:
					break
				f.write(trozo)
				bajado += len(trozo)
				if bajado / modelo['bytes'] >= siguiente_aviso:
					print(f'  {int(siguiente_aviso * 100)} %', flush=True)
					siguiente_aviso += 0.1
	except Exception as error:  # red, proxy, sandbox
		temporal.unlink(missing_ok=True)
		salir(f'bajar {modelo["archivo"]}', f'{type(error).__name__}: {error}', 'revisa tu internet (o corre este comando fuera del sandbox) y vuelve a intentarlo', 3)
	if sha256(temporal) != modelo['sha256']:
		temporal.unlink(missing_ok=True)
		salir(f'verificar {modelo["archivo"]}', 'su sha256 no es el esperado (descarga dañada o archivo cambiado en el origen)', 'vuelve a correr el comando; si se repite, avisa en un issue del repo', 3)
	temporal.replace(destino)
	print(f'  listo: {destino}', flush=True)


def main(argv: list[str]) -> None:
	solo_revisar = '--revisar' in argv
	desconocidos = [a for a in argv if a != '--revisar']
	if desconocidos:
		salir('leer los argumentos', f'no conozco {" ".join(desconocidos)}', 'usa: python herramientas/voz-local/descargar_modelos.py [--revisar]', 2)
	carpeta = carpeta_modelos()
	faltan = []
	for m in MODELOS:
		e = estado(m, carpeta)
		print(f'{"✔" if e == "ok" else "✖"} {m["archivo"]}: {e} ({carpeta / m["archivo"]})')
		if e != 'ok':
			faltan.append(m)
	if not faltan:
		print('Voz local lista: los modelos están completos.')
		return
	if solo_revisar:
		total = sum(m['bytes'] for m in faltan) / 1e6
		print(f'Faltan {len(faltan)} archivo(s), {total:.0f} MB. Para bajarlos: python herramientas/voz-local/descargar_modelos.py')
		sys.exit(2)
	for m in faltan:
		(carpeta / m['archivo']).unlink(missing_ok=True)
		bajar(m, carpeta)
	print('Voz local lista: los modelos están completos y verificados.')


if __name__ == '__main__':
	main(sys.argv[1:])
