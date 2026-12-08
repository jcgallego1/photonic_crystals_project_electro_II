#!/usr/bin/env python3
"""Ejecuta un notebook y guarda sus salidas sin necesitar Jupyter.

El entorno photonic-crystals trae Meep y MPB pero no Jupyter. Este script ejecuta las
celdas de código en orden, en un mismo espacio de nombres, y guarda en el .ipynb el texto
impreso y las figuras de matplotlib (PNG). Así el notebook se ve completo en GitHub.

Con Jupyter instalado basta `jupyter nbconvert --to notebook --execute --inplace`.

Uso:  python herramientas/ejecutar_notebook.py simulaciones_cristales_fotonicos.ipynb
"""

from __future__ import annotations

import base64
import contextlib
import io
import json
import os
import sys
import time
import traceback
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def figuras_png() -> list[str]:
    salidas = []
    for numero in plt.get_fignums():
        buffer = io.BytesIO()
        plt.figure(numero).savefig(buffer, format="png", dpi=110, bbox_inches="tight")
        salidas.append(base64.b64encode(buffer.getvalue()).decode("ascii"))
    plt.close("all")
    return salidas


def main() -> None:
    ruta = Path(sys.argv[1]).resolve()
    nb = json.loads(ruta.read_text(encoding="utf-8"))
    os.chdir(ruta.parent)
    sys.path.insert(0, str(ruta.parent))
    plt.show = lambda *a, **k: None  # las figuras se recogen al final de cada celda
    espacio: dict = {"__name__": "__main__"}
    contador = 0
    for celda in nb["cells"]:
        if celda["cell_type"] != "code":
            continue
        contador += 1
        fuente = "".join(celda["source"])
        texto = io.StringIO()
        inicio = time.perf_counter()
        error = None
        with contextlib.redirect_stdout(texto), contextlib.redirect_stderr(texto):
            try:
                exec(compile(fuente, f"<celda {contador}>", "exec"), espacio)
            except Exception:  # noqa: BLE001
                error = traceback.format_exc()
        salidas = []
        if texto.getvalue():
            salidas.append({"output_type": "stream", "name": "stdout",
                            "text": texto.getvalue().splitlines(keepends=True)})
        for png in figuras_png():
            salidas.append({"output_type": "display_data", "metadata": {},
                            "data": {"image/png": png, "text/plain": ["<Figure>"]}})
        if error:
            salidas.append({"output_type": "error", "ename": "Error", "evalue": "",
                            "traceback": error.splitlines()})
        celda["outputs"] = salidas
        celda["execution_count"] = contador
        print(f"celda {contador}: {time.perf_counter() - inicio:.1f} s" + ("  ERROR" if error else ""),
              flush=True)
        if error:
            print(error, flush=True)
            break
    ruta.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
