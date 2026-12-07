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
