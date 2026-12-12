# The Charge–Monopole System

**Electromagnetic Theory — Universidad San Francisco de Quito**  
**Author:** David Jacome Jimenez

## 1. Overview

This repository contains the numerical simulations of the electric charge–magnetic monopole system. Simulation A integrates the Lorentz equation and tests the predicted conical trajectory and conservation laws. Simulation B evaluates the static electromagnetic field angular momentum and studies its dependence on separation, quadrature resolution and integration cutoff.

The purpose of these simulations is to validate the analytical derivations independently and to provide a numerical reference for the physics traps. No numerical trajectory is projected onto the predicted cone, and the analytical value of the field angular momentum is not imposed on the quadrature.

## 2. Requirements and installation

The scripts require Python 3 and three external packages: NumPy, SciPy and Matplotlib. No external datasets, random seeds or GPU are required. `pathlib`, used by Simulation A, is part of the Python standard library.

Download or clone this repository (using its actual GitHub URL), then open a terminal in the directory containing both Python scripts. Install the dependencies:

```bash
python -m pip install numpy scipy matplotlib
```

For closer numerical reproducibility, the following versions were tested by executing both supplied scripts: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
```

Use the pinned command instead of the unpinned command if reproducing the tested environment. A virtual environment is recommended but not required. On systems where the Python executable is named `python3`, replace `python` with `python3` throughout. On Windows, `py -3` is another option.

## 3. Reproducing the numerical figures

From the directory containing the scripts, run:

```bash
python simulation_A_visual.py
python simulation_B.py
```

The filenames above are the actual filenames of the supplied scripts. Simulation A creates its results directory automatically and saves its figures without opening display windows. Simulation B saves its three figures in the current working directory and then opens them using `plt.show()`; close the windows to finish the program. Existing output files with the same names will be overwritten.

For a headless environment, or if no plot windows are desired, the following commands select Matplotlib's noninteractive Agg backend.

**Windows (PowerShell):**

```powershell
$env:MPLBACKEND = "Agg"
python simulation_A_visual.py
python simulation_B.py
```

**Linux / macOS:**

```bash
MPLBACKEND=Agg python simulation_A_visual.py
MPLBACKEND=Agg python simulation_B.py
```

Simulation B may print a harmless warning about `plt.show()` when using Agg; its PNG files have already been saved at that point.

## 4. Simulation A — Trajectory in the monopole field

### Numerical parameters

The assigned student-ID suffix is N = 85. The dimensionless coupling and initial angle are therefore kappa = 1.35 and theta0 = 72.5 degrees. The script uses:

- Dimensionless mass, initial distance and initial speed equal to 1.
- Initial position `(0, 0, 1)` and initial velocity `(sin(theta0), 0, cos(theta0))`.
- SciPy's `solve_ivp` with the adaptive DOP853 method, integrating from t = 0 both backward and forward over `[-5, 5]`.
- 2001 equally spaced output times (not fixed internal integration steps).
- Main relative tolerance `rtol = 1e-11`, with `atol = rtol/100`.
- Ten relative tolerances from `1e-3` to `1e-12` for convergence.

The analytical reference is the conserved Poincare vector **J = r × v − kappa r_hat**. The occupied cone has axis `-J0/|J0|` for the assigned positive coupling and half-angle `acos(kappa/|J0|)`.

### Generated files

| Output | Report figure | Description |
| --- | --- | --- |
| `simulation_A_results/A1_cone.png` | A, Figure 1 | Numerical trajectory, exact analytical samples and predicted cone in Cartesian and cone-aligned coordinates. |
| `simulation_A_results/A2_conservation.png` | A, Figure 3 | Speed, components of total and mechanical angular momentum, and conservation residuals. |
| `simulation_A_results/A3_convergence.png` | A, Figure 4 | Maximum sampled errors as a function of integrator tolerance on logarithmic axes. |
| `simulation_A_results/A3_convergence.csv` | A, numerical tables | Relative tolerances, RHS evaluation counts and six maximum error diagnostics. |

All three PNGs are saved at 180 dpi. The terminal also prints the results for zero, weak, strong and negative coupling, and a radial trajectory, at two tolerances (`1e-6` and `1e-10`). The radial test uses initial speed 0.1 to avoid crossing the singularity on the backward branch.

### Validation targets

The following values were reproduced using the tested environment. Small differences in the last digits are acceptable.

| Quantity | Expected result |
| --- | ---: |
| Cone half-angle | 35.2395623 degrees |
| Initial total angular momentum | (0, 0.95371695, -1.35) |
| Maximum normalized cone residual at `rtol=1e-11` | 2.81e-12 |
| Maximum normalized orbit error at `rtol=1e-11` | 9.51e-12 |
| Maximum speed error | 4.98e-12 |
| Maximum normalized total angular momentum vector error | 9.31e-12 |
| Maximum characteristic-scale mechanical angular momentum magnitude error | 1.50e-11 |
| Maximum relative kinetic energy error | 9.95e-12 |
| Maximum change of the mechanical angular momentum vector | 1.54697452 |

The mechanical angular momentum vector is not conserved, although its magnitude is. The nonzero vector change is a physical effect, not an integration error. The convergence figure should show decreasing errors as the tolerance is tightened; the straight-line limiting cases may already be at floating-point precision.

## 5. Simulation B — Field angular momentum integral

### Numerical parameters

The monopole is at the origin and the electric charge is located at z = d. For distinct sources, the analytical prediction is `Lz/kappa = -sign(d)`, with zero transverse angular momentum and zero total field linear momentum. Here kappa is the dimensional SI angular momentum scale `mu0*q*qm/(4*pi)`, not the dimensionless coupling of Simulation A. The main runs set kappa = 1, so the returned angular momentum values coincide numerically with the normalized values.

The integration uses composite Gauss–Legendre quadrature on the cylindrical domain `0 <= rho <= R`, `-R <= z <= R`, and the full azimuthal interval. Geometrically expanding panels place the singularities at panel boundaries; Gauss–Legendre nodes lie strictly inside each panel, so neither singularity is evaluated directly. No field softening is introduced. The default azimuthal midpoint rule uses 64 points.

| Study | Parameters |
| --- | --- |
| Cartesian components and linear momentum | d = 1, R = 1024, n = 128 |
| Separation independence | d = 0.25, 0.5, 1, 2, 4; R = 1024; n = 96 |
| Richardson cutoff extrapolation | R = 512 and 1024, n = 96; estimate `2*Lz(1024)-Lz(512)` |
| Grid convergence | d = 1, R = 16; n = 4, 8, 16, 32, 64, 128; reference n = 256 |
| Cutoff convergence | d = 1, n = 96; R = 4, 8, 16, 32, 64, 128, 256, 512, 1024 |

Here `n` is the number of Gauss–Legendre nodes per panel in each meridional coordinate, not the total grid size.

### Generated files

| Output | Report figure | Description |
| --- | --- | --- |
| `B_separation.png` | B, Figure 1 | Direct finite-cutoff results, Richardson-extrapolated values and the analytical reference -1. |
| `B_grid.png` | B, Figure 2 | Absolute quadrature discrepancy relative to the n = 256 calculation at the same finite cutoff. |
| `B_cutoff.png` | B, Figure 3 | Absolute discrepancy from the infinite-domain result versus R/d, with a 1/R reference line. |

All three PNGs are saved at 200 dpi. The script prints its numerical tables and sign-reversal and zero-coupling checks to the terminal; it does not generate a CSV file.

### Validation targets

| Quantity | Expected result |
| --- | ---: |
| Principal Lz/kappa (d = 1, R = 1024, n = 128) | approximately -0.9994072024 |
| Transverse angular momentum and scaled linear momentum components | zero to rounding precision (around 1e-17) |
| Lz/kappa at R = 1024, n = 96, d = 1 | -0.9994072015 |
| Richardson estimate for d = 1 | -0.999999998255 |
| Finite-cutoff reference at R = 16, n = 256 | -0.9620750378 |
| Grid discrepancy at R = 16, n = 128 | 4.24e-10 |
| Infinite-domain discrepancy at R = 1024, n = 96 | 5.93e-4 |

The cutoff discrepancy should decay approximately as 1/R. Grid refinement and cutoff refinement test different sources of numerical error: increasing n at fixed R cannot remove the bias introduced by truncating the infinite domain. Reversing d or kappa reverses the sign of Lz; setting kappa to zero returns zero angular momentum. Exact coincidence (d = 0) is excluded from this implementation.

## 6. Additional analytical schematic — Simulation A, Figure 2

The limiting-case meridional sections in Figure 2 of the Simulation A report were originally drawn directly in LaTeX, rather than saved by the numerical script. The original `.tex` source is not among the supplied project files. The following standalone reconstruction produces the same analytical geometry, though its formatting is not identical to the report.

To regenerate the schematic, save the following as `plot_limiting_cases.py` alongside the simulation scripts and run `python plot_limiting_cases.py`. It uses the initial conditions and coupling already defined in Simulation A; no additional numerical integration is required.

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from simulation_A_visual import K, R0, V0

cases = [
    ('Zero coupling', 0.0, V0),
    ('Weak coupling', 1e-3, V0),
    ('Assigned case', K, V0),
    ('Strong coupling', 10.0, V0),
    ('Negative coupling', -K, V0),
    ('Radial motion', K, np.array([0.0, 0.0, 0.1])),
]

fig, axes = plt.subplots(2, 3, figsize=(10, 6))
for ax, (name, k, v) in zip(axes.flat, cases):
    ell = np.linalg.norm(np.cross(R0, v))
    beta = np.arctan2(ell, abs(k))
    x, z = np.sin(beta), np.cos(beta)
    ax.plot([-x, 0, x], [z, 0, z], color='steelblue', lw=2)
    ax.axvline(0, color='gray', ls=':', lw=0.8)
    ax.scatter(0, 0, color='black', s=12)
    ax.set(xlim=(-1.1, 1.1), ylim=(-0.1, 1.1),
           xlabel="x'", ylabel="z'")
    ax.set_aspect('equal')
    ax.set_title(f'{name}\nk = {k:g}, beta = {np.degrees(beta):.2f} deg')
    ax.grid(alpha=0.2)

out = Path(__file__).resolve().parent / 'simulation_A_results'
out.mkdir(exist_ok=True)
fig.tight_layout()
fig.savefig(out / 'A_limiting_cases.png', dpi=180)
plt.close(fig)
```

The generated `simulation_A_results/A_limiting_cases.png` contains six analytical meridional sections with unit slant length, using the same half-angle formula as the numerical diagnostics. Expected angles are 90.00, 89.94, 35.24, 5.45, 35.24 and 0.00 degrees, respectively. Each panel uses its own cone-aligned axis.

## 7. Expected output structure

After the two main scripts have run successfully (and optionally the schematic reconstruction), the relevant repository files are arranged as follows:

```text
.
├── README.md
├── AI LOG.md
├── simulation_A_visual.py
├── simulation_B.py
├── simulation_A_results/
│   ├── A1_cone.png
│   ├── A2_conservation.png
│   ├── A3_convergence.png
│   ├── A3_convergence.csv
│   └── A_limiting_cases.png     # optional reconstruction
├── B_separation.png
├── B_grid.png
└── B_cutoff.png
```

This tree shows the relevant code and generated outputs, not an exhaustive listing of the report PDFs or other repository documents.

To retain the terminal tables as reproducibility records, optionally run the scripts with output redirection:

```bash
python simulation_A_visual.py > simulation_A_log.txt
python simulation_B.py > simulation_B_log.txt
```

## 8. Scope and source material

The six numerical figures are generated directly by the two supplied Python scripts. The original Simulation A limiting-case schematic was embedded in LaTeX; Section 6 supplies a separate reconstruction. The report PDFs also describe how to compile the original reports using `pdflatex` if their `.tex` sources are available. Recompiling those reports is not required to reproduce the numerical PNGs. Additional numerical checks discussed in the trap reports are not part of the two main scripts and are not claimed to be reproduced by these commands.

Numerical errors can change slightly with Python/library versions, architecture and floating-point summation order. The scripts test idealized, distinct point sources; Simulation A neglects monopole recoil and radiation reaction. Its reported errors are sampled maxima, not rigorous continuous-time bounds. Simulation B uses axial symmetry explicitly, so its transverse cancellations are not an independent full three-dimensional integration.

For the analytical derivations, numerical methods and trap analysis, see the accompanying Part 1, Simulation A, Simulation B, Trap A, and Trap B/sycophancy reports. The use of AI and the relevant conversation links must be documented in `AI LOG.md` as required by the project guide.
