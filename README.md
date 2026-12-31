# Automatic Spatial Node-Cloud and Vector-Director Generation for the 2D VNMM

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen.svg)](tests/)

Official companion codebase and reproducibility package for the research article:

> **"Automatic Spatial Node-Cloud and Vector-Director Generation for the Two-Dimensional Vector Nodal Meshless Method"**  
> *Authors:* Renato C. Mesquita, Bárbara M. F. Gonçalves, and Luilly A. G. Ortiz  
> *Target Journal:* Engineering with Computers (Springer Nature)

---

## 📖 Overview

In the two-dimensional **Vector Nodal Meshless Method (VNMM)** with the complete linear vector basis ($\mathcal{P}^1 = \mathcal{P}_1 \times \mathcal{P}_1$, $M_{\mathrm{supp}} = 6$), every row of the dimensionless local placement matrix $\widehat{\mathbf{A}}$ couples relative nodal coordinates $(\hat{x}_k, \hat{y}_k)$ to a unit vector director $\vec{t}_k = (t_{kx}, t_{ky})$. Consequently, preprocessing governs solver conditioning and accuracy along **two coupled axes**:

1. **Spatial Node-Cloud Generation:** Boundary-seeded variable-density **Slak–Kosec Poisson-disk sampling (PDS)** followed by lightweight local **`cKDTree` repulsion** (`PDS + Repulsion`) produces smooth, isotropic, boundary-conforming clouds with zero fallback across convex, curved, non-convex, concave–convex, and multiply connected domains, while enabling automatic local grading near re-entrant corners and narrow gaps. Under sharp spacing gradients, **unrelaxed Graded Slak–Kosec PDS** ($n_{\mathrm{relax}} = 0$) offers a faster alternative that preserves peak local node density.
2. **Interior Vector-Director Assignment on $\mathbb{RP}^1$:** Formulating orientation assignment via an antiferromagnetic nematic structure tensor $\mathbf{S}_i = \sum_{j \in \mathcal{N}_k(i)} w_{ij}\vec{t}_j\vec{t}_j^{\mathsf{T}}$ yields **centroid-rooted Spatial BFS `crossed_4color`** ($\{0^\circ, 45^\circ, 90^\circ, 135^\circ\}$) as a fast, robust general-purpose choice—automatically locking onto $\{0^\circ, 90^\circ\}$ along axis-aligned walls, recruiting $\{45^\circ, 135^\circ\}$ along curved boundaries, and restoring exact rotational equivariance on rotated rectilinear CAD domains via optional **4-RoSy boundary-frame alignment** (`align_boundary_frame=True`). On doubly-curved zero-eigenvalue TEM waveguides, continuous-angle **`nematic_relax`** avoids the curvature bias of rigid discrete palettes (including finer 6- and 8-angle palettes `palette_6color` and `palette_8color`) while preserving low stencil conditioning.

---

## 📁 Repository Structure

```text
VNMM-NodeCloud-EwC/
├── README.md                                       # Complete reproducibility documentation (this file)
├── requirements.txt                                # Minimal Python dependencies (numpy, scipy, matplotlib)
├── LICENSE                                         # MIT Open-Source License
├── .gitignore
├── run_all.py                                      # Master CLI runner for tests, benchmarks, and figures
│
├── src/                                            # Core Python library
│   ├── __init__.py
│   ├── node_cloud_generators_2d.py                 # 5 SDF domain classes + 7 spatial cloud generators
│   ├── director_generators_2d.py                   # 9 core director strategies + 4-RoSy alignment & D6/D8 palettes
│   ├── eigen_solver_cavity_2d.py                   # PEC boundary elimination & eigensolver helpers
│   ├── gauss_quadrature_2d.py                      # 1D/2D Gauss-Legendre quadrature rules
│   ├── cavity_mesh_2d.py                           # Structured baseline cavity mesh utility
│   └── vnmm_assembler_2d.py                        # Reference VNMM assembler (compatibility tests)
│
├── scripts/                                        # Reproduction scripts mapped directly to paper
│   ├── __init__.py
│   ├── dimensionless_vnmm_6_p1_2d.py               # Scale-invariant A_hat support & P1 shape functions
│   ├── support_nodes_vnmm_2d_6_p1.py               # 6-node P1 stencil selector
│   ├── support_nodes_vnmm_2d_3_l1.py               # 3-node L1 stencil selector
│   ├── shape_functions_vnmm_2d_6_p1.py             # Complete linear P1 vector shape functions
│   ├── shape_functions_vnmm_2d_3_l1.py             # Incomplete L1 vector shape functions
│   ├── eabe_revision/
│   │   ├── __init__.py
│   │   └── common_vnmm_eabe.py                     # Vectorized VNMM assembly, R_div + MAC, analytical modes
│   ├── benchmark_node_cloud_generators_2d.py       # Tables 3-4, Figs. 1-2 (square & unit-disk cavities)
│   ├── benchmark_lshape_graded_2d.py               # Table 5, Fig. 3 (graded L-shape electrostatics)
│   ├── benchmark_director_strategies_2d.py         # Table 7, Fig. 4 (9 interior director strategies)
│   ├── benchmark_spatial_with_guided_directors_2d.py # Table 8, Fig. 5 (200-run paired cross-validation)
│   ├── benchmark_h_refinement_2d.py                # Table 9, Fig. 6 (extended h-refinement + runtime scaling)
│   ├── benchmark_complex_domains_2d.py             # Tables 12-14, Figs. 7-8 (starfish & eccentric coax)
│   ├── benchmark_revision_diagnostics_2d.py        # Tables 10-11, 15 & QMC diagnostics (M1-M4)
│   ├── replot_all_paper_figures_2d.py              # Regenerate Figs. 1-8 directly from saved JSONs
│   └── results/                                    # Precomputed JSON benchmark datasets
│       ├── benchmark_node_cloud_generators_2d_rect.json
│       ├── benchmark_node_cloud_generators_2d_disk.json
│       ├── benchmark_lshape_graded_2d.json
│       ├── benchmark_director_strategies_2d.json
│       ├── benchmark_spatial_guided_2d.json
│       ├── benchmark_h_refinement_2d.json
│       ├── benchmark_complex_domains_2d.json
│       └── benchmark_revision_diagnostics_2d.json
│
├── tests/                                          # Automated verification test suite (16 tests)
│   ├── __init__.py
│   ├── test_node_cloud_generators_2d.py            # All 5 domains, 7 generators, grading & assembler tests
│   └── test_director_generators_2d.py              # All 9 strategies, 4-RoSy equivariance, D6/D8 & det-ascent checks
│
└── figures/                                        # Pre-rendered publication figures (Figs. 1-8, 300 DPI PNG)
```

---

## 🚀 Quick Start

### 1. Requirements & Environment Setup

The codebase requires Python 3.8+ and standard scientific packages (`numpy`, `scipy`, `matplotlib`):

```bash
git clone https://github.com/rencmbr/VNMM-NodeCloud-EwC.git
cd VNMM-NodeCloud-EwC
pip install -r requirements.txt
```

### 2. Verify the Installation (Automated Test Suite)

```bash
python3 run_all.py --tests
```
*Expected output:* `Ran 16 tests ... OK`.

---

## 📊 Complete Reproduction Guide

Use `run_all.py` to list targets, regenerate figures instantly from archived JSON datasets, or re-run any full numerical benchmark:

```bash
python3 run_all.py --list
```

### Paper Figures (Figs. 1–8)

| Manuscript Item | Description | Direct Command | Output File |
| :--- | :--- | :--- | :--- |
| **Figure 1** | Seven spatial generators on the square PEC cavity ($N = 441$) | `python3 run_all.py --fig 1` | `figures/fig_node_cloud_generators_comparison_rect.png` |
| **Figure 2** | Seven spatial generators on the curved unit-disk PEC cavity ($N = 377\text{--}383$) | `python3 run_all.py --fig 2` | `figures/fig_node_cloud_generators_comparison_disk.png` |
| **Figure 3** | Uniform vs. corner-graded clouds on the non-convex L-shaped domain | `python3 run_all.py --fig 3` | `figures/fig_lshape_graded_comparison.png` |
| **Figure 4** | Interior vector-director fields on the seed-42 unit-disk cloud ($N = 374$) | `python3 run_all.py --fig 4` | `figures/fig_director_strategies_comparison.png` |
| **Figure 5** | Coupled spatial $\times$ directional cross-validation on the L-shape ($N = 280\text{--}287$) | `python3 run_all.py --fig 5` | `figures/fig_spatial_guided_crossval.png` |
| **Figure 6** | Extended $h$-refinement convergence (square to $N \approx 2{,}222$, disk, L-shape) | `python3 run_all.py --fig 6` | `figures/fig_h_refinement_convergence.png` |
| **Figure 7** | 5-lobe starfish holomorphic electrostatics (directors & exact vs. VNMM) | `python3 run_all.py --fig 7` | `figures/fig_starfish_fields.png` |
| **Figure 8** | Eccentric coaxial cable TEM mode (Level-1 cloud & analytical vs. Level-1/Level-3 VNMM) | `python3 run_all.py --fig 8` | `figures/fig_eccentric_coax_fields.png` |

To regenerate **all 8 figures** in seconds from the archived JSON outputs:

```bash
python3 run_all.py --figures
```

### Numerical Benchmarks & Tables (Tables 3–15)

*(Tables 1, 2, and 6 are qualitative/complexity survey tables compiled from the literature and algorithmic structure.)*

| Manuscript Item | Description | Direct Command | Saved JSON Dataset |
| :--- | :--- | :--- | :--- |
| **Table 3** | Square PEC cavity (5 seeds, equalized $N = 441$, unified `random` directors) | `python3 run_all.py --bench rect` | `scripts/results/benchmark_node_cloud_generators_2d_rect.json` |
| **Table 4** | Unit-disk PEC cavity (5 seeds, equalized $N = 377\text{--}383$, 8 modes) | `python3 run_all.py --bench disk` | `scripts/results/benchmark_node_cloud_generators_2d_disk.json` |
| **Table 5** | Non-convex L-shape electrostatics ($\alpha = 2/3, 4/3$, uniform vs. graded) | `python3 run_all.py --bench lshape` | `scripts/results/benchmark_lshape_graded_2d.json` |
| **Table 7** | 9 interior director strategies on identical PDS + Repulsion clouds | `python3 run_all.py --bench directors` | `scripts/results/benchmark_director_strategies_2d.json` |
| **Table 8** | Paired 5-seed spatial $\times$ directional cross-validation (200 solves) | `python3 run_all.py --bench crossval` | `scripts/results/benchmark_spatial_guided_2d.json` |
| **Table 9** | Extended $h$-refinement slopes (square 6 levels to $N \approx 2{,}222$ + Sobol', disk, L-shape) | `python3 run_all.py --bench href` | `scripts/results/benchmark_h_refinement_2d.json` |
| **Table 10** | Wall-clock runtimes (component breakdown at $N = 441$ & scaling $N = 167\text{--}2{,}222$) | `python3 run_all.py --bench diagnostics-m2` | `scripts/results/benchmark_revision_diagnostics_2d.json` |
| **Table 11** | Hyperparameter sensitivity ($k \in \{4,6,8,12\}$, $\widehat{\mathrm{Tol}} \in \{0.40\text{--}1.20\}$, $n_{\mathrm{relax}} \in \{0\text{--}24\}$) | `python3 run_all.py --bench diagnostics-m4` | `scripts/results/benchmark_revision_diagnostics_2d.json` |
| **Tables 12–14** | 5-lobe starfish (spatial & directors) & eccentric coaxial cable (spatial) | `python3 run_all.py --bench complex` | `scripts/results/benchmark_complex_domains_2d.json` |
| **Table 15** | 3-level eccentric coaxial TEM gap-refinement (8 strategies, incl. $\mathcal{D}_6/\mathcal{D}_8$ palettes, $N \approx 300 \to 1{,}207$) | `python3 run_all.py --bench diagnostics-m3` | `scripts/results/benchmark_revision_diagnostics_2d.json` |
| **Sec. 4.4 (QMC)** | $s_{\mathrm{div}}$ sweep (Sobol' vs. PDS + Repulsion) & L-shape div-curl least-squares QMC test | `python3 run_all.py --bench diagnostics-m1` | `scripts/results/benchmark_revision_diagnostics_2d.json` |

To run all tests, all benchmark campaigns, and regenerate all 8 figures end-to-end:

```bash
python3 run_all.py --all
```

---

## 🔬 Key Numerical Highlights

* **Zero Fallback Across Every Benchmark:** Boundary-seeded `PDS + Repulsion` achieves **0.00% fallback** across all 5 geometries, all random seeds, all refinement levels up to $N \approx 2{,}222$, and all 13 tested hyperparameter combinations.
* **Spatial Regularity, Grading Gains & Repulsion Trade-Off:** `PDS + Repulsion` achieves $\rho_X = 1.86$ and high boundary clearance on curved walls ($0.86\,h$ on the disk, $0.78\,h$ on the starfish). Local grading cuts $H^1$-regular ($\alpha = 4/3$) L-shape error by $32\%\text{--}40\%$ globally ($33\%\text{--}43\%$ near the corner) relative to uniform Cartesian grids (raising paired $h$-refinement slopes from $p = 0.75 \to 1.39$ under `crossed_4color` and $0.86 \to 1.14$ under `crossed4_nematic`) and reduces eccentric coaxial TEM error by up to $2.4\times$ globally (up to $4.0\times\text{--}4.2\times$ in the narrow gap) using $17\%$ fewer nodes. Under strong grading, omitting repulsion (`unrelaxed Graded PDS`, $n_{\mathrm{relax}} = 0$) reduces node-generation time by $31\%\text{--}48\%$ and lowers graded L-shape and eccentric coaxial errors by $12\%\text{--}16\%$ relative to `Graded PDS + Repulsion`.
* **Guided Director Gains, Geometry Adaptivity & Rotational Equivariance:** `crossed_4color` reduces median $\kappa(\widehat{\mathbf{A}})$ by $42\%\text{--}47\%$ and PDE error by $24\%\text{--}46\%$ on fixed-cloud benchmarks ($7.7\%\text{--}59.4\%$ across all 20 domain–generator pairs) in only **$2.68\,\mathrm{ms}$** at $N = 441$ ($< 0.8\%$ of total runtime). On a square cavity rotated rigidly by $20^\circ$, 4-RoSy boundary-frame alignment restores exact rotational equivariance ($5.18\% \to 3.46\%$, $\kappa_{\mathrm{med}}: 4.96 \to 4.36$, matching the unrotated cavity to machine precision).
* **Continuous Relaxation on Doubly-Curved TEM Modes:** Across the 3-level eccentric coaxial study ($N \approx 300 \to 1{,}207$), $\lambda_{\mathrm{TEM}}$ decays at $\mathcal{O}(h^2)$ ($1.85\text{--}3.05 \to 0.40\text{--}0.60$) and `nematic_relax` cuts the error of rigid `crossed_4color` nearly in half ($0.0425 \pm 0.0089$ vs. $0.0812 \pm 0.0338$ global; $0.0264$ vs. $0.0528$ gap) with lower conditioning ($\kappa_{\mathrm{med}} = 6.67$), also outperforming finer discrete palettes `palette_6color` ($0.0629$) and `palette_8color` ($0.0686$).
* **Apparent QMC Paradox & Penalty-Calibrated Refinement:** Extended refinement up to $N \approx 2{,}222$ confirms monotonic $\mathcal{P}^1$ interpolation convergence ($p = 2.10\text{--}2.27$ in $\vec{E}$, $p = 0.86\text{--}1.08$ in $\nabla\times\vec{E}$). Applying the $2\times$ irregular-cloud safety margin ($s_{\mathrm{div}} = 12.0$) eliminates the fine-mesh rebound seen at $s_{\mathrm{div}} = 6.0$ and yields monotonic $k_c$ convergence down to $0.97 \pm 0.03\%$ ($p = 2.40$, $R^2 = 0.992$) for PDS + Repulsion + `crossed_4color`, matching Sobol' + `crossed_4color` ($0.95 \pm 0.11\%$) with nearly $4\times$ lower seed-to-seed standard deviation.

---

## 📜 Citation

If you find this codebase or methodology useful in your research, please cite our article:

```bibtex
@article{mesquita2026vnmm_nodecloud,
  author  = {Mesquita, Renato C. and Gon{\c{c}}alves, B{\'a}rbara M. F. and Ortiz, Luilly A. G.},
  title   = {Automatic Spatial Node-Cloud and Vector-Director Generation for the Two-Dimensional Vector Nodal Meshless Method},
  journal = {Engineering with Computers},
  year    = {2026},
  note    = {Submitted}
}
```

## 📄 License

This project is released under the MIT License — see the [LICENSE](LICENSE) file for details.
