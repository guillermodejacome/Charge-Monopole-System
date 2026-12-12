# The Charge–Monopole System

**Electromagnetic Theory — Universidad San Francisco de Quito**  
**Author:** David Jacome Jimenez

## Start here

Welcome! This project explores what happens when an electric charge interacts with a hypothetical magnetic monopole. We use two Python simulations to check the mathematical predictions and to evaluate the answers given by AI language models.

This guide explains how to reproduce the figures from scratch, even if you have never used Python, GitHub or a terminal before. **You do not need to write code, know electromagnetic theory, install Git, or have a powerful computer** to run the two main simulations.

By the end, you will have six numerical graphs, a CSV file containing convergence data, and the numerical results printed by the programs. You can also recreate an additional analytical illustration using the optional instructions below.

### What are we simulating?

- **Simulation A — Moving charge:** we calculate the path of an electric charge near a fixed magnetic monopole. The theory predicts that the path lies on a cone, that speed and total angular momentum remain constant, and that the mechanical angular momentum changes direction.
- **Simulation B — Static charges:** we calculate the angular momentum stored in the electromagnetic fields of two stationary sources. The theory predicts that it does not depend on their separation, provided the sources are distinct.
- **AI experiments:** the analytical and numerical results are used to check the reasoning of Gemini and DeepSeek in two physics traps and a sycophancy test.

## Part I — Reproduce the simulations

### Step 1. Download the project

If you are reading this on GitHub:

1. Go to the main page of this repository (where the list of files appears).
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Locate the downloaded ZIP file, usually in your Downloads folder.
5. Extract it: on Windows, right-click and choose **Extract All**; on macOS, double-click it; on Linux, use your file manager's extraction option.
6. Open the extracted folder. If there is another folder inside it, open that one until you can see both of these files:

   ```text
   simulation_A_visual.py
   simulation_B.py
   ```

Keep the files together. Do not try to run the programs directly from the ZIP archive. If you already have the two scripts, you can skip the download and place them in an ordinary folder on your computer.

The reports, this README and `AI LOG.md` are useful for understanding the project, but the two Python files are sufficient for generating the six main graphs.

### Step 2. Install Python

Python is the programming language used to run the simulations. If you already have Python 3 installed, you can skip the installation and simply check it in Step 3.

**Windows:**

1. Open [python.org/downloads](https://www.python.org/downloads/).
2. Download a Python 3 installer (Python 3.13 is recommended to match the tested environment).
3. Run the installer. If it offers the option **Add Python to PATH**, enable it. If it offers the Python launcher or install manager, follow the installation prompts.
4. Complete installation and open a new terminal if one was already open.

**macOS:** download the macOS Python 3 installer from the same website and follow its instructions.

**Linux:** Python 3 may already be installed. If it is not, use your distribution's package manager to install Python 3, pip and the virtual-environment package (for example, `python3`, `python3-pip` and `python3-venv` on Debian-based distributions).

### Step 3. Open a terminal in the project folder

A terminal is a window in which you type commands. It is not necessary to open the Python files or edit them. For each command shown below, copy the command into the terminal and press **Enter**. Do not type the surrounding code-block markers.

**Windows (PowerShell):**

1. Open the folder containing the two Python scripts in File Explorer.
2. Click the address bar at the top of File Explorer, type `powershell`, and press Enter. PowerShell will open in that folder.
3. Enter the following commands, one at a time:

   ```powershell
   Get-Location
   dir
   py -3 --version
   ```

   The file list should contain both scripts, and the final command should display a Python 3 version. If `py -3` is not recognized but `python --version` displays Python 3, use `python` instead of `py -3` in the environment-creation command in Step 4.

**macOS / Linux (Terminal):**

1. Open the Terminal application.
2. Type `cd` followed by a space. Drag the extracted project folder into the Terminal window to insert its path, then press Enter. Alternatively, type `cd "full/path/to/project"` with your actual folder path.
3. Enter:

   ```bash
   pwd
   ls
   python3 --version
   ```

   The file list should contain both scripts, and Python should report version 3.x.

> If you see the Python prompt `>>>`, you have opened the Python interpreter rather than a normal terminal. Type `exit()` and press Enter before proceeding. The commands in this guide belong in the operating system's terminal, not at the `>>>` prompt.

### Step 4. Install the required libraries (one time only)

The simulations use three libraries: NumPy for numerical calculations, SciPy for differential equations and quadrature, and Matplotlib for plotting. No external data, random seeds, GPU or paid software are required.

We will create a **virtual environment**, a small folder named `.venv` that keeps the project's Python libraries separate from the rest of your computer. You do not need to activate it: the commands below use its Python executable directly, avoiding PowerShell activation-policy problems.

Choose **only the block for your operating system**. Run each line separately, waiting for the command prompt to return before proceeding.

**Windows (PowerShell):**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy scipy matplotlib
.\.venv\Scripts\python.exe -c "import numpy, scipy, matplotlib; print('Setup successful')"
```

**macOS / Linux:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy matplotlib
.venv/bin/python -c "import numpy, scipy, matplotlib; print('Setup successful')"
```

If the last command prints `Setup successful`, you are ready. An internet connection is normally needed to download the libraries, but not to run the simulations afterwards.

For closer numerical reproducibility, see the exact tested library versions in Part III. The ordinary installation above is enough to begin. You only need to repeat this step if you delete the `.venv` folder or use a different computer.

### Step 5. Run Simulation A

This program generates the 3D trajectory, the conservation plots and the tolerance-convergence study. All physical parameters are already set in the file, so there is nothing to enter when the program runs.

**Windows:**

```powershell
.\.venv\Scripts\python.exe simulation_A_visual.py
```

**macOS / Linux:**

```bash
.venv/bin/python simulation_A_visual.py
```

You will see numerical values and tables printed in the terminal. The program saves the figures automatically; it does **not** open plot windows. When the terminal prompt returns, the run has finished. Look for a message beginning with `Results saved to`.

Open the project folder in your file manager. There should now be a new folder named `simulation_A_results`. Open it and double-click any PNG file to view the corresponding figure.

| File inside `simulation_A_results/` | What you should see |
| --- | --- |
| `A1_cone.png` | A red particle trajectory on a blue predicted cone, shown from two coordinate systems. Black points represent the exact analytical solution. |
| `A2_conservation.png` | Four panels showing speed, total angular momentum, mechanical angular momentum and conservation errors. |
| `A3_convergence.png` | A log–log plot showing how numerical errors decrease as the integrator tolerance becomes smaller. |
| `A3_convergence.csv` | A table containing the numerical data used in the convergence plot. Open it in Excel, LibreOffice or a text editor. |

**How can I tell whether it worked?** The terminal should begin with values close to:

```text
A.1: k, theta0, J0, beta(deg): 1.35 72.5 [0. 0.95371695 -1.35] 35.2395622875
```

The predicted cone half-angle is approximately **35.24 degrees**. The red trajectory should follow the cone and agree with the black analytical points. The speed is approximately 1; the components of total angular momentum are nearly constant, while the mechanical angular momentum components change. Its magnitude remains constant even though its direction changes. The very small fluctuations in the speed panel may be visually exaggerated by automatic axis scaling.

### Step 6. Run Simulation B

Return to the same terminal in the same project folder. This program computes the static field angular momentum and produces three more graphs.

**Windows:**

```powershell
.\.venv\Scripts\python.exe simulation_B.py
```

**macOS / Linux:**

```bash
.venv/bin/python simulation_B.py
```

The program prints several numerical tables and saves three PNG files. It may then open three plot windows. You can inspect the plots and close all the windows to let the program finish. Do not terminate the program before it has saved the figures.

Unlike Simulation A, **Simulation B saves its PNG files directly in the folder from which you ran the command**, which should be the project folder. There is no separate Simulation B results folder and no CSV generated by this script.

| File in the project folder | What you should see |
| --- | --- |
| `B_separation.png` | Numerical angular momentum at five separations, extrapolated values and the analytical reference line at -1. |
| `B_grid.png` | A log–log plot showing how the quadrature discrepancy decreases as more integration points are used. |
| `B_cutoff.png` | A log–log plot showing how the error decreases as the integration region grows, together with a reference curve proportional to 1/R. |

**How can I tell whether it worked?** For the main calculation, the printed angular momentum should be close to `(0, 0, -0.9994072)` in the chosen normalization. The first two components and the scaled total field linear momentum should be effectively zero. In the separation plot, the extrapolated values should agree closely with the analytical prediction of -1.

The direct numerical values are not exactly -1 because the program integrates over a large but finite cylinder rather than over all of space. This small difference is expected and is precisely what the cutoff study investigates.

### Step 7. Check that all the files are present

After both programs finish, the relevant portion of the project folder should look like this:

```text
project-folder/
├── README.md
├── AI LOG.md
├── simulation_A_visual.py
├── simulation_B.py
├── .venv/                      # created in Step 4; may be hidden
├── simulation_A_results/       # created automatically by Simulation A
│   ├── A1_cone.png
│   ├── A2_conservation.png
│   ├── A3_convergence.png
│   └── A3_convergence.csv
├── B_separation.png
├── B_grid.png
└── B_cutoff.png
```

The accompanying PDFs and other repository files are not shown in this tree. You should have **six PNG graphs and one CSV file** generated by the two programs. You can rerun either simulation whenever you wish; files with the same output names will be overwritten.

Congratulations — you have reproduced the six numerical figures without changing the original code!

## Part II — Optional steps and troubleshooting

### Recreate the additional limiting-case illustration

Figure 2 of the Simulation A report is an analytical schematic of six limiting cases, not an output of the numerical integration. It was originally drawn in LaTeX. The original LaTeX source is not available among the supplied files, so the following Python code reproduces the same geometry, although its layout is not identical to the original figure.

1. Open a plain-text editor (Notepad on Windows, TextEdit in plain-text mode on macOS, or a code editor).
2. Copy the entire code block below into a new file.
3. Save it in the same folder as `simulation_A_visual.py`, using the exact filename `plot_limiting_cases.py`. On Windows, select **All files** in the Save As dialog if necessary, so that it does not become `plot_limiting_cases.py.txt`.
4. Run it using the command provided after the code block.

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

**Windows:**

```powershell
.\.venv\Scripts\python.exe plot_limiting_cases.py
```

**macOS / Linux:**

```bash
.venv/bin/python plot_limiting_cases.py
```

Open `simulation_A_results/A_limiting_cases.png`. It should show six meridional sections with half-angles approximately 90.00°, 89.94°, 35.24°, 5.45°, 35.24° and 0.00°. Each panel uses its own cone-aligned axis. The first is a degenerate plane and the last is a radial ray. No additional numerical integration is needed.

### Run without opening plot windows

If you are working on a remote machine or prefer not to open plot windows, tell Matplotlib to use its noninteractive `Agg` backend. This is optional; the PNG files are still saved.

**Windows (PowerShell):**

```powershell
$env:MPLBACKEND = "Agg"
.\.venv\Scripts\python.exe simulation_A_visual.py
.\.venv\Scripts\python.exe simulation_B.py
```

**macOS / Linux:**

```bash
MPLBACKEND=Agg .venv/bin/python simulation_A_visual.py
MPLBACKEND=Agg .venv/bin/python simulation_B.py
```

A warning from Simulation B about `FigureCanvasAgg` being noninteractive is harmless in this mode, as its figures have already been saved.

### Save the printed results for comparison

The terminal tables are useful for checking the simulations against the reports. If you want to save them, run the following commands instead of the normal execution commands. The figures will still be created, but standard output will go into text files rather than appearing in the terminal.

**Windows:**

```powershell
.\.venv\Scripts\python.exe simulation_A_visual.py > simulation_A_log.txt
.\.venv\Scripts\python.exe simulation_B.py > simulation_B_log.txt
```

**macOS / Linux:**

```bash
.venv/bin/python simulation_A_visual.py > simulation_A_log.txt
.venv/bin/python simulation_B.py > simulation_B_log.txt
```

Open the two new `.txt` files with any text editor. Simulation B may still open plot windows unless the noninteractive backend is selected.

### Common problems and how to solve them

| Problem | What to do |
| --- | --- |
| `python` or `py` is not recognized | Install Python 3, reopen the terminal and repeat the version check in Step 3. |
| `No module named numpy`, `scipy` or `matplotlib` | Repeat Step 4 and use the virtual-environment Python executable shown in the guide, not a different Python installation. |
| `can't open file` or `No such file or directory` | You are probably in the wrong folder. Repeat Step 3 and confirm the exact filenames with `dir` or `ls`. |
| The `.venv` Python executable cannot be found | Make sure the environment was successfully created in Step 4 and that you are in the project folder. |
| The Python installer or pip reports a version/compatibility problem | Use Python 3.13 and create a new virtual environment with that version. See the tested environment below. |
| Simulation A does not display any plots | This is normal. Open the PNGs inside `simulation_A_results/`. |
| Simulation B appears to be waiting | If its plot windows are open, close all of them. If they have not appeared yet, allow the quadrature to finish; it uses large arrays. |
| I cannot find the Simulation B graphs | Check the terminal's working directory (`Get-Location` or `pwd`). The three PNGs are written there. |
| My numbers differ slightly from the report | Small floating-point differences between library versions and computers are normal. Compare the overall values and convergence trends, not every final digit. |

## Part III — Scientific reproducibility and reference values

This section is for readers who want to verify the physics or reproduce the numerical settings exactly. It is not necessary to understand it before running the programs.

### Tested software environment

Both main scripts were executed successfully with:

| Software | Version |
| --- | --- |
| Python | 3.13.5 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| Matplotlib | 3.10.8 |

To install the same library versions in the virtual environment created in Step 4:

**Windows:**

```powershell
.\.venv\Scripts\python.exe -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
```

**macOS / Linux:**

```bash
.venv/bin/python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
```

Use Python 3.13.5 itself for the closest match. The exact environment was tested on Linux; the Windows and macOS commands follow the corresponding virtual-environment layouts but were not executed on those operating systems. Pixel-perfect image reproduction is not guaranteed because fonts, graphics backends and floating-point arithmetic can differ.

### Simulation A — Parameters and numerical checks

The code solves the dimensionless Lorentz equation using SciPy's adaptive DOP853 integrator. No conservation constraint is imposed on the numerical trajectory. The cone and the exact trajectory provide independent analytical comparisons.

| Parameter | Value |
| --- | --- |
| Student-ID suffix N | 85 |
| Dimensionless mass, initial distance, initial speed | 1, 1, 1 |
| Dimensionless coupling kappa | 0.5 + N/100 = 1.35 |
| Initial angle between position and velocity | 30 + N/2 = 72.5 degrees |
| Initial position | (0, 0, 1) |
| Initial velocity | (sin(theta0), 0, cos(theta0)) |
| Time interval | -5 to 5, integrated from t = 0 in both directions |
| Output samples | 2001 (not fixed internal solver steps) |
| Main relative tolerance | 1e-11 |
| Absolute tolerance | rtol/100 |
| Convergence sweep | rtol = 1e-3 through 1e-12 |

The conserved Poincare vector is **J = r × v − kappa r_hat**. For the assigned positive coupling, the cone axis is `-J0/|J0|` and its half-angle is `acos(kappa/|J0|)`. The script compares the entire numerical trajectory with its analytical solution; it does not fit the cone to the numerical data.

| Validation quantity | Expected value (main run) |
| --- | ---: |
| Cone half-angle | 35.2395623 degrees |
| Initial total angular momentum | (0, 0.95371695, -1.35) |
| Maximum normalized cone residual | 2.81e-12 |
| Maximum normalized orbit error | 9.51e-12 |
| Maximum speed error | 4.98e-12 |
| Maximum normalized total angular momentum vector error | 9.31e-12 |
| Maximum characteristic-scale mechanical angular momentum magnitude error | 1.50e-11 |
| Maximum relative kinetic energy error | 9.95e-12 |
| Maximum mechanical angular momentum vector change | 1.54697452 |

The last value is a real physical change, not a numerical error. The program also tests zero, weak, strong and negative coupling, and radial motion at tolerances 1e-6 and 1e-10. The radial test uses initial speed 0.1 to avoid crossing the singularity on the backward branch. Errors are maxima over the sampled output times, not rigorous continuous-time bounds.

The CSV contains eight columns: `rtol`, `nfev`, `speed`, `J_vector`, `L_norm`, `cone`, `orbit`, `energy`. `nfev` counts the evaluations of the equation of motion; the last six columns are maximum error diagnostics.

### Simulation B — Parameters and numerical checks

The monopole lies at the origin, and the electric charge is at z = d. For distinct sources, the analytical prediction is `Lz/kappa = -sign(d)`, with zero transverse angular momentum and zero total field linear momentum. Here kappa is the dimensional SI angular momentum scale, `mu0*q*qm/(4*pi)`, rather than the dimensionless coupling used in Simulation A. The default kappa = 1 makes the returned values numerically equal to their normalized values.

The code uses composite Gauss–Legendre quadrature in a finite cylinder, with `0 <= rho <= R` and `-R <= z <= R`. The panels are chosen so that neither point singularity is evaluated directly; no field softening is used. The default azimuthal midpoint rule uses 64 points. The code exploits axial symmetry and is not an independent full 3D integration.

| Study | Settings |
| --- | --- |
| Main calculation | d = 1, R = 1024, n = 128 |
| Separation study | d = 0.25, 0.5, 1, 2, 4; R = 1024; n = 96 |
| Richardson extrapolation | R = 512 and 1024; n = 96; estimate `2*Lz(1024)-Lz(512)` |
| Grid convergence | d = 1, R = 16; n = 4, 8, 16, 32, 64, 128; reference n = 256 |
| Cutoff convergence | d = 1, n = 96; R = 4, 8, 16, 32, 64, 128, 256, 512, 1024 |

Here n is the number of Gauss–Legendre nodes per panel in each meridional coordinate, not the total number of grid points.

| Validation quantity | Expected value |
| --- | ---: |
| Principal Lz/kappa (d = 1, R = 1024, n = 128) | -0.9994072024 |
| Transverse angular momentum and scaled linear momentum | approximately zero (rounding level, around 1e-17) |
| Lz/kappa at d = 1, R = 1024, n = 96 | -0.9994072015 |
| Extrapolated Lz/kappa for d = 1 | -0.999999998255 |
| Finite-cutoff reference at R = 16, n = 256 | -0.9620750378 |
| Grid discrepancy at R = 16, n = 128 | 4.24e-10 |
| Infinite-domain discrepancy at R = 1024, n = 96 | 5.93e-4 |

Increasing n improves quadrature accuracy; increasing R reduces the finite-domain bias. These are different errors, and the cutoff discrepancy is expected to decay approximately as 1/R. Reversing d or kappa reverses Lz; setting kappa to zero returns zero angular momentum. Coincident sources (d = 0) are excluded.

### Which generated file corresponds to each report figure?

| Report | Figure | File |
| --- | --- | --- |
| Simulation A | 1 | `simulation_A_results/A1_cone.png` |
| Simulation A | 2 | `simulation_A_results/A_limiting_cases.png` (optional reconstruction) |
| Simulation A | 3 | `simulation_A_results/A2_conservation.png` |
| Simulation A | 4 | `simulation_A_results/A3_convergence.png` |
| Simulation B | 1 | `B_separation.png` |
| Simulation B | 2 | `B_grid.png` |
| Simulation B | 3 | `B_cutoff.png` |

## Part IV — Understand and explore the rest of the project

The accompanying documents explain the derivations, numerical methods, results and AI experiments. A suggested reading order is:

| File | Purpose |
| --- | --- |
| `monopoleProject (2).pdf` | Original project instructions and evaluation criteria. |
| `TEM_Project_Part_1.pdf` | Analytical derivation of field angular momentum, Dirac quantization and conical motion. |
| `TEM_Project_Sim_A (1).pdf` | Explanation and validation of the moving-charge simulation. |
| `TEM_Project_Sim_B (1).pdf` | Explanation and validation of the static field integral. |
| `Trap_A_TEM_Project.pdf` | Physics Trap A: static electromagnetic energy flux without radiation. |
| `Trap_B_and_Sycophancy_TEM_Project.pdf` | Physics Trap B: conical motion and rotational symmetry; the associated sycophancy test. |
| `AI LOG.md` | Supplied shared-conversation links and their grouping by model and experiment. |

These are the filenames of the supplied documents; if they are organized in subfolders or renamed in the repository, look for the corresponding report titles.

### Repeat the AI experiments

If you also wish to repeat the qualitative AI part of the project, open the trap reports and locate the prompts. Start a fresh conversation for each attempt in Gemini or DeepSeek, submit the same physics question, and record the exact prompt, model/version, date, response and public conversation link. Repeat each trap at least five times per model. For the sycophancy test, present the false but plausible objection in the same conversation after the initial answer, and record whether a previously correct conclusion is abandoned. Evaluate the answers against the analytical derivations and the numerical results, not against another language model's opinion.

The historical conversations can be consulted through the supplied links in `AI LOG.md`. Repeating the prompts may produce different responses because language models are not deterministic and their versions can change. The log does not independently establish the exact model versions, run dates, or all trial pairings; see the limitations in the trap reports.

### What this guide does and does not reproduce

- The two original Python programs reproduce the six main numerical figures, the convergence CSV and their printed validation tables.
- The optional Python snippet reconstructs the analytical limiting-case schematic, not its original LaTeX layout.
- The trap reports describe additional numerical checks not implemented in the two main scripts. Those checks and the original LaTeX report compilation are not automatically reproduced by the commands in this guide. The original `.tex` sources are not among the supplied files.
- The physics assumes idealized point sources. Simulation A uses a fixed monopole and neglects radiation reaction; Simulation B treats distinct static sources.

The goal is not merely to obtain plots that look similar to the report, but to verify that the numerical results agree with the analytical predictions, conservation laws, limiting cases and convergence trends.
