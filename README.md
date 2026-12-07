# Motor loading and flagellar propulsion

Numerical data and figure-generation code for the Letter:

**T. Iqbal, “Motor loading determines whether hydrodynamic screening enhances or suppresses flagellar propulsion,” submitted to *Physical Review E* (2026).**

The results show how Brinkman screening changes helical resistance and how motor loading determines the resulting swimming response.

## Contents

| File | Description |
|---|---|
| `helix_response.csv` | Helical resistance coefficients, normalized by their Stokes values. |
| `swimmer_response.csv` | Fixed-rotation response `S`, motor resistance `K`, and fixed-torque response `T=S/K` for the reference swimmer. |
| `geometry_gap.csv` | Critical loading values at `κ=3` and `κ=10` across 25 body-shape and attachment-gap combinations. |
| `plot_results.py` | Generates the two numerical result figures from the CSV files. |
| `fig2_mechanism_response.pdf` | Unequal resistance growth and the corresponding swimmer responses. |
| `fig3_loading_boundary.pdf` | Linear motor response and geometry-dependent critical-loading ranges. |

The manuscript's geometry schematic (Figure 1) is not part of this numerical-data package.

## Reproduce the figures

Requires Python 3 and Matplotlib.

```bash
python -m pip install matplotlib
python plot_results.py
```

The script writes `fig2_mechanism_response.pdf` and `fig3_loading_boundary.pdf` in the same directory.

The CSV files contain tabulated results; this package does not include the hydrodynamic solver or the full computational archive.
