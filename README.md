# Cristales fotónicos 3D de prismas en capas: cuaderno de métodos

Cuaderno de Jupyter del proyecto de Electrodinámica II. Explica, junto a la teoría, el código
usado para simular un cristal fotónico 3D formado por columnas de prismas apilados. El
problema de partida es el reflector selectivo en polarización de Yang et al. (2026). Se
estudia cómo cambia la respuesta al cambiar la forma de la sección: triángulo (G0),
trapecio (G1) y elipse (G2).

## Contenido

| Archivo | Qué es |
|---|---|
| `simulaciones_cristales_fotonicos.ipynb` | El cuaderno: teoría, código y resultados, ya ejecutado. |
| `informe_comprimido.pdf` | El informe completo, versión comprimida. |
| `datos/` | Resultados de producción que lee el cuaderno (unos 3 MB). |
| `herramientas/actualizar_datos.py` | Vuelve a copiar `datos/` desde el repositorio de simulaciones. |
| `herramientas/ejecutar_notebook.py` | Ejecuta el cuaderno y guarda sus salidas sin necesitar Jupyter. |
| `environment.yml` | Entorno conda con Meep/MPB y JupyterLab. |

El cuaderno recorre estos temas:

1. la celda unitaria y las tres secciones;
2. la ecuación maestra, la invariancia de escala y el teorema de Bloch;
3. cómo resuelve MPB el problema de autovalores;
4. la simetría espejo $M_y$, la paridad de los modos y su auditoría con los campos;
5. las bandas proyectadas sobre $k_z$, las brechas de simetría y la reducción por simetría;
6. las bandas y brechas de producción, con los bordes refinados a 96 px/a;
7. la optimización del muestreo en $\mathbf k$ (simetría y paralelismo) y su benchmark;
8. la reflectancia de una pila finita con Meep (incidencia oblicua con condiciones de Bloch);
9. el efecto de la forma: correlación bandas–reflexión, número de periodos y selectividad;
10. las conclusiones y las limitaciones.

## Dos tipos de celdas

- **Demostración.** Lanzan MPB y Meep a resolución baja: cada una tarda entre unos segundos y
  medio minuto. Muestran el método en funcionamiento, pero sus números no son los finales.
- **Resultados.** Leen `datos/`, calculados con los scripts del repositorio de simulaciones
  a mayor resolución: bandas a 32 px/a sobre 101×33 puntos k, y reflectancias a 24 px/a.

Si Meep no está instalado, el cuaderno lo detecta y omite las demostraciones. También se
pueden desactivar a mano con `EJECUTAR_DEMOS = False` en la primera celda de código.

## Ejecutar

Meep/MPB no tiene paquete para Windows; en Windows hay que usar WSL.

```bash
mamba env create -f environment.yml        # o conda
conda activate photonic-notebook
jupyter lab simulaciones_cristales_fotonicos.ipynb
```

Si ya existe el entorno `photonic-crystals` del repositorio de simulaciones, basta añadirle
JupyterLab con `mamba install -n photonic-crystals jupyterlab`.

Ese entorno no trae Jupyter. Para regenerar las salidas guardadas en el cuaderno sin
instalarlo:

```bash
python herramientas/ejecutar_notebook.py simulaciones_cristales_fotonicos.ipynb
```

El script ejecuta todas las celdas en orden y tarda alrededor de un minuto.

## Origen de los datos

Las simulaciones de producción están en un repositorio aparte (`ElectroII_PhotonicCrystals`).
`datos/` es una copia de sus resultados finales:

- `datos/configs/`: geometrías, materiales y parámetros de MPB (caso ideal de la Fig. 1b de
  Yang: f = 0.75, h = 0.25, n = 3.5/1.5).
- `datos/bandas/`:
  - bandas proyectadas de G0, G1 y G2 por sector de paridad;
  - bordes de brecha refinados;
  - tiempos del benchmark.
- `datos/reflectancia/`:
  - mapas R(kx, f) y T(kx, f) de 5 periodos;
  - columnas de 10 y 20 periodos a kx = 0 y 0.1.

Para actualizar `datos/` después de nuevas simulaciones, ejecuta el script desde la raíz del
repositorio. Por defecto busca `../ElectroII_PhotonicCrystals`; también acepta la variable de
entorno `SIM_ROOT`.

```bash
python herramientas/actualizar_datos.py --sim-root ../ElectroII_PhotonicCrystals
```

## Referencias

- Yang et al., *Polarization-dependent angularly selective dielectric reflector*, Nature
  Communications (2026).
- S. G. Johnson y J. D. Joannopoulos, *Block-iterative frequency-domain methods for Maxwell's
  equations in a planewave basis*, Opt. Express 8, 173 (2001). (MPB)
- A. F. Oskooi et al., *MEEP: A flexible free-software package for electromagnetic
  simulations by the FDTD method*, Comput. Phys. Commun. 181, 687 (2010).
- J. D. Joannopoulos et al., *Photonic Crystals: Molding the Flow of Light*, 2.ª ed.,
  Princeton (2008).
