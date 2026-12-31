#!/usr/bin/env python3
"""
Master Reproducibility Runner for:
"Automatic Spatial Node-Cloud and Vector-Director Generation for the
Two-Dimensional Vector Nodal Meshless Method"
Engineering with Computers (Springer Nature)

Usage:
    python3 run_all.py --help
    python3 run_all.py --list
    python3 run_all.py --tests
    python3 run_all.py --figures
    python3 run_all.py --fig 6
    python3 run_all.py --bench rect
    python3 run_all.py --benchmarks
    python3 run_all.py --all
"""

import argparse
import os
import subprocess
import sys
import time

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(ROOT_DIR, "scripts")
TESTS_DIR = os.path.join(ROOT_DIR, "tests")

FIGURES = {
    "1": {
        "name": "Figure 1",
        "desc": "Seven spatial generators on the square PEC cavity (N = 441)",
        "output": "figures/fig_node_cloud_generators_comparison_rect.png",
    },
    "2": {
        "name": "Figure 2",
        "desc": "Seven spatial generators on the curved unit-disk PEC cavity (N = 377-383)",
        "output": "figures/fig_node_cloud_generators_comparison_disk.png",
    },
    "3": {
        "name": "Figure 3",
        "desc": "Uniform vs. corner-graded clouds on the non-convex L-shaped domain (alpha = 2/3, 4/3)",
        "output": "figures/fig_lshape_graded_comparison.png",
    },
    "4": {
        "name": "Figure 4",
        "desc": "Interior vector-director fields on the seed-42 unit-disk PDS + Repulsion cloud",
        "output": "figures/fig_director_strategies_comparison.png",
    },
    "5": {
        "name": "Figure 5",
        "desc": "Coupled spatial x directional cross-validation on the L-shaped domain",
        "output": "figures/fig_spatial_guided_crossval.png",
    },
    "6": {
        "name": "Figure 6",
        "desc": "Extended h-refinement convergence (square to N~2222, disk, graded L-shape)",
        "output": "figures/fig_h_refinement_convergence.png",
    },
    "7": {
        "name": "Figure 7",
        "desc": "5-lobe starfish holomorphic electrostatics (directors & analytical vs. VNMM)",
        "output": "figures/fig_starfish_fields.png",
    },
    "8": {
        "name": "Figure 8",
        "desc": "Eccentric coaxial cable TEM mode (Level-1 cloud & analytical vs. Level-1/Level-3 VNMM)",
        "output": "figures/fig_eccentric_coax_fields.png",
    },
}

BENCHMARKS = {
    "rect": {
        "tables": "Table 3, Fig. 1",
        "desc": "5-seed spatial generator benchmark on the square PEC cavity (N = 441)",
        "cmd": ["scripts/benchmark_node_cloud_generators_2d.py", "--domain", "rect", "--seeds", "5"],
    },
    "disk": {
        "tables": "Table 4, Fig. 2",
        "desc": "5-seed spatial generator benchmark on the unit-disk PEC cavity (N = 377-383)",
        "cmd": ["scripts/benchmark_node_cloud_generators_2d.py", "--domain", "disk", "--seeds", "5"],
    },
    "lshape": {
        "tables": "Table 5, Fig. 3",
        "desc": "5-seed direct vector-E electrostatics on uniform vs. graded L-shape",
        "cmd": ["scripts/benchmark_lshape_graded_2d.py", "--seeds", "5"],
    },
    "directors": {
        "tables": "Table 7, Fig. 4",
        "desc": "5-seed benchmark of 9 interior director strategies on fixed PDS + Repulsion",
        "cmd": ["scripts/benchmark_director_strategies_2d.py"],
    },
    "crossval": {
        "tables": "Table 8, Fig. 5",
        "desc": "Paired 5-seed spatial x directional cross-validation (200 solves)",
        "cmd": ["scripts/benchmark_spatial_with_guided_directors_2d.py"],
    },
    "href": {
        "tables": "Table 9, Fig. 6",
        "desc": "3-seed h-refinement (square 6 levels to N~2222 + Sobol', disk, L-shape)",
        "cmd": ["scripts/benchmark_h_refinement_2d.py"],
    },
    "complex": {
        "tables": "Tables 12-14, Figs. 7-8",
        "desc": "5-seed benchmarks on 5-lobe starfish and eccentric coaxial cable",
        "cmd": ["scripts/benchmark_complex_domains_2d.py"],
    },
    "diagnostics": {
        "tables": "Tables 10-11, 15 & QMC",
        "desc": "All diagnostics: M1 (QMC), M2 (runtime), M3 (coax gap ref.), M4 (sensitivity)",
        "cmd": ["scripts/benchmark_revision_diagnostics_2d.py", "--part", "all"],
    },
    "diagnostics-m1": {
        "tables": "Sec. 4.4 (QMC)",
        "desc": "M1: s_div sweep (Sobol' vs. PDS+Rep) and L-shape div-curl least-squares QMC test",
        "cmd": ["scripts/benchmark_revision_diagnostics_2d.py", "--part", "m1"],
    },
    "diagnostics-m2": {
        "tables": "Table 10",
        "desc": "M2: Warm-up-excluded wall-clock runtime breakdown at N = 441",
        "cmd": ["scripts/benchmark_revision_diagnostics_2d.py", "--part", "m2"],
    },
    "diagnostics-m3": {
        "tables": "Table 15",
        "desc": "M3: 3-level 5-seed eccentric coaxial TEM gap-refinement (8 strategies, incl. D6/D8 palettes)",
        "cmd": ["scripts/benchmark_revision_diagnostics_2d.py", "--part", "m3"],
    },
    "diagnostics-m4": {
        "tables": "Table 11",
        "desc": "M4: Hyperparameter sensitivity (k, Tol_hat, n_relax)",
        "cmd": ["scripts/benchmark_revision_diagnostics_2d.py", "--part", "m4"],
    },
}

FULL_BENCH_ORDER = ["rect", "disk", "lshape", "directors", "crossval", "href", "complex", "diagnostics"]


def _run_py(args):
    cmd = [sys.executable] + args
    t0 = time.perf_counter()
    res = subprocess.run(cmd, cwd=ROOT_DIR)
    dt = time.perf_counter() - t0
    if res.returncode != 0:
        print(f"\n[ERROR] Command failed ({res.returncode}): {' '.join(cmd)}")
        sys.exit(res.returncode)
    print(f"[DONE] ({dt:.1f} s) {' '.join(args)}")


def run_tests():
    print("=" * 80)
    print("RUNNING AUTOMATED UNIT TESTS (16 TESTS)")
    print("=" * 80)
    _run_py(["-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"])


def list_targets():
    print("\n=== FIGURES (fast regeneration from precomputed JSONs into figures/) ===")
    for k, v in FIGURES.items():
        print(f"  --fig {k} : {v['desc']} -> {v['output']}")
    print("\n=== BENCHMARKS (full PDE runs saving to scripts/results/*.json) ===")
    for k, v in BENCHMARKS.items():
        print(f"  --bench {k:<15} [{v['tables']:<22}] {v['desc']}")
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Reproducibility CLI for VNMM-NodeCloud-EwC"
    )
    parser.add_argument("--list", action="store_true", help="List available figures and benchmarks.")
    parser.add_argument("--tests", action="store_true", help="Run automated unit tests (16 tests).")
    parser.add_argument("--figures", action="store_true", help="Regenerate all 8 figures from saved JSONs.")
    parser.add_argument("--fig", choices=list(FIGURES.keys()), default=None, help="Regenerate a single figure (1..8).")
    parser.add_argument("--bench", choices=list(BENCHMARKS.keys()), default=None, help="Run a single benchmark suite.")
    parser.add_argument("--benchmarks", action="store_true", help="Run all 8 benchmark suites end-to-end.")
    parser.add_argument("--all", action="store_true", help="Run tests, all benchmarks, and regenerate all figures.")
    args = parser.parse_args()

    if len(sys.argv) == 1 or args.list:
        list_targets()
        return

    if args.tests or args.all:
        run_tests()

    if args.bench is not None:
        _run_py(BENCHMARKS[args.bench]["cmd"])

    if args.benchmarks or args.all:
        for name in FULL_BENCH_ORDER:
            print("\n" + "=" * 80)
            print(f"RUNNING BENCHMARK: {name} ({BENCHMARKS[name]['tables']})")
            print("=" * 80)
            _run_py(BENCHMARKS[name]["cmd"])

    if args.fig is not None:
        _run_py(["scripts/replot_all_paper_figures_2d.py", "--fig", args.fig])

    if args.figures or args.all:
        _run_py(["scripts/replot_all_paper_figures_2d.py"])


if __name__ == "__main__":
    main()
