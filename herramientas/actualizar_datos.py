#!/usr/bin/env python3
"""Copia a datos/ los resultados procesados que usa el notebook.

Los toma del repositorio de simulaciones, que se busca en este orden:
--sim-root, la variable de entorno SIM_ROOT o ../ElectroII_PhotonicCrystals.
Solo se copian archivos pequeños (bandas finales, mapas de reflectancia, tablas),
unos 3 MB en total, para que el notebook funcione sin el repositorio de simulaciones.
"""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATOS = REPO / "datos"

BANDAS = {"G0": "B_G0_sym_w8", "G1": "B_G1_sym_w24", "G2": "B_G2_sym_w24"}


def copiar(origen: Path, destino: Path) -> None:
    if not origen.exists():
        print(f"  falta  {origen}")
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(origen, destino)
    print(f"  copiado {destino.relative_to(REPO)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sim-root", type=Path,
                    default=Path(os.environ.get("SIM_ROOT", REPO.parent / "ElectroII_PhotonicCrystals")))
    sim = ap.parse_args().sim_root.resolve()
    print(f"repositorio de simulaciones: {sim}")

    for nombre in ("geometries_yang_fig1_ideal.yaml", "materials_yang_fig1_ideal.yaml",
                   "mpb_yang_fig1_ideal.yaml"):
        copiar(sim / "configs/benchmarks" / nombre, DATOS / "configs" / nombre)

    bench = sim / "runs/bands/kparallel_benchmark_2026-12-05"
    for geom, run in BANDAS.items():
        for archivo in sorted((bench / run).glob(f"{geom}_r*_kx*_kz*_*.npz")):
            copiar(archivo, DATOS / "bandas" / archivo.name)
    copiar(bench / "times.csv", DATOS / "bandas" / "benchmark_tiempos.csv")
    copiar(sim / "runs/bands/gap_edge_refinement_2026-12-05/refined_gap_edges.csv",
           DATOS / "bandas" / "bordes_refinados.csv")

    scat = sim / "runs/scattering"
    for geom in BANDAS:
        for archivo in sorted((scat / f"fig_s1_{geom}_N5_r024").glob("*_reflectance.npz")):
            copiar(archivo, DATOS / "reflectancia" / archivo.name)
    for carpeta in sorted((scat / "periods_check_r024").glob("G*_N*")):
        for archivo in sorted(carpeta.glob("*_reflectance.npz")):
            copiar(archivo, DATOS / "reflectancia" / archivo.name)


if __name__ == "__main__":
    main()
