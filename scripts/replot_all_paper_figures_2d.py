#!/usr/bin/env python3
"""Regenerate all 8 manuscript figures from saved JSON benchmark results.

Avoids re-running PDE solves: only seed-42 point clouds are recreated for the
scatter-plot panels. Regenerated PNGs are saved to scripts/results/ and copied
into figures/.

Usage:
    python3 scripts/replot_all_paper_figures_2d.py          # all 8 figures
    python3 scripts/replot_all_paper_figures_2d.py --fig 6  # single figure (1..8)
"""

import argparse
import json
import os
import shutil
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, ".."))
SRC_DIR = os.path.join(ROOT_DIR, "src")
RESULTS_DIR = os.path.join(SCRIPT_DIR, "results")
FIGURES_DIR = os.path.join(ROOT_DIR, "figures")

for p in (ROOT_DIR, SRC_DIR, SCRIPT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

from node_cloud_generators_2d import (
    DiskDomain2D,
    LShapeDomain2D,
    RectDomain2D,
    generate_cartesian_cloud,
    generate_cvt_lloyd_cloud,
    generate_hexagonal_cloud,
    generate_pds_repulsion_cloud,
    generate_qmc_cloud,
    generate_slak_kosec_pds_cloud,
    make_corner_spacing_func,
)

import benchmark_node_cloud_generators_2d as b_ncg
import benchmark_lshape_graded_2d as b_ls
import benchmark_director_strategies_2d as b_dir
import benchmark_spatial_with_guided_directors_2d as b_cv
import benchmark_h_refinement_2d as b_hr
import benchmark_complex_domains_2d as b_cx_mod


def _load_json(name: str):
    with open(os.path.join(RESULTS_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def _save_copy(fname: str):
    os.makedirs(FIGURES_DIR, exist_ok=True)
    shutil.copy2(os.path.join(RESULTS_DIR, fname), os.path.join(FIGURES_DIR, fname))


def replot_rect():
    kind = "rect"
    data = _load_json(f"benchmark_node_cloud_generators_2d_{kind}.json")
    cfg = data["config"]
    h = cfg["h"]
    h_hex = cfg["h_hex"]
    n_int_target = cfg["n_int_qmc_target"]
    seed0 = cfg["seeds"][0]
    directors = cfg["directors"]
    domain = RectDomain2D(3.141592653589793, 3.141592653589793)

    gen_map = {
        "Cartesian": lambda: generate_cartesian_cloud(domain, h, director_mode=directors, seed=seed0),
        "Hexagonal": lambda: generate_hexagonal_cloud(domain, h, director_mode=directors, seed=seed0, h_interior=h_hex),
        "Halton (QMC)": lambda: generate_qmc_cloud(domain, h, sequence="halton", director_mode=directors, seed=seed0, n_interior_target=n_int_target),
        "Sobol (QMC)": lambda: generate_qmc_cloud(domain, h, sequence="sobol", director_mode=directors, seed=seed0, n_interior_target=n_int_target),
        "Slak-Kosec PDS": lambda: generate_slak_kosec_pds_cloud(domain, h, director_mode=directors, seed=seed0),
        "PDS + Repulsion": lambda: generate_pds_repulsion_cloud(domain, h, n_relax=12, director_mode=directors, seed=seed0),
        "CVT / Lloyd": lambda: generate_cvt_lloyd_cloud(domain, h, n_iter=25, eval_grid_n=180, director_mode=directors, seed=seed0),
    }
    results = data["results"]
    for r in results:
        coords, _, is_b = gen_map[r["name"]]()
        r["_coords"] = coords
        r["_is_boundary"] = is_b

    fname = "fig_node_cloud_generators_comparison_rect.png"
    out = os.path.join(RESULTS_DIR, fname)
    b_ncg._plot_comparison(results, domain, kind, len(cfg["seeds"]), cfg["equalize_n"], out)
    _save_copy(fname)
    print(f"Wrote figures/{fname}")


def replot_disk():
    kind = "disk"
    data = _load_json(f"benchmark_node_cloud_generators_2d_{kind}.json")
    cfg = data["config"]
    h = cfg["h"]
    h_hex = cfg["h_hex"]
    n_int_target = cfg["n_int_qmc_target"]
    seed0 = cfg["seeds"][0]
    directors = cfg["directors"]
    domain = DiskDomain2D(radius=1.0)

    gen_map = {
        "Cartesian": lambda: generate_cartesian_cloud(domain, h, director_mode=directors, seed=seed0),
        "Hexagonal": lambda: generate_hexagonal_cloud(domain, h, director_mode=directors, seed=seed0, h_interior=h_hex),
        "Halton (QMC)": lambda: generate_qmc_cloud(domain, h, sequence="halton", director_mode=directors, seed=seed0, n_interior_target=n_int_target),
        "Sobol (QMC)": lambda: generate_qmc_cloud(domain, h, sequence="sobol", director_mode=directors, seed=seed0, n_interior_target=n_int_target),
        "Slak-Kosec PDS": lambda: generate_slak_kosec_pds_cloud(domain, h, director_mode=directors, seed=seed0),
        "PDS + Repulsion": lambda: generate_pds_repulsion_cloud(domain, h, n_relax=12, director_mode=directors, seed=seed0),
        "CVT / Lloyd": lambda: generate_cvt_lloyd_cloud(domain, h, n_iter=25, eval_grid_n=180, director_mode=directors, seed=seed0),
    }
    results = data["results"]
    for r in results:
        coords, _, is_b = gen_map[r["name"]]()
        r["_coords"] = coords
        r["_is_boundary"] = is_b

    fname = "fig_node_cloud_generators_comparison_disk.png"
    out = os.path.join(RESULTS_DIR, fname)
    b_ncg._plot_comparison(results, domain, kind, len(cfg["seeds"]), cfg["equalize_n"], out)
    _save_copy(fname)
    print(f"Wrote figures/{fname}")


def replot_lshape():
    data = _load_json("benchmark_lshape_graded_2d.json")
    cfg = data["config"]
    seed0 = cfg["seeds"][0]
    directors = cfg["directors"]
    h_unif = cfg["h_unif"]
    h_min = cfg["h_min"]
    h_max = cfg["h_max"]
    power = cfg["power"]
    domain = LShapeDomain2D(half_size=cfg["half_size"])
    h_func = make_corner_spacing_func(corner=(0.0, 0.0), h_min=h_min, h_max=h_max, r_grad=1.0, power=power)

    gen_map = {
        "Cartesian (Unif)": lambda: generate_cartesian_cloud(domain, h_unif, director_mode=directors, seed=seed0),
        "PDS (Unif)": lambda: generate_slak_kosec_pds_cloud(domain, h_unif, director_mode=directors, seed=seed0),
        "PDS+Rep (Unif)": lambda: generate_pds_repulsion_cloud(domain, h_unif, n_relax=12, director_mode=directors, seed=seed0),
        "PDS (Graded)": lambda: generate_slak_kosec_pds_cloud(domain, h_max, h_func=h_func, director_mode=directors, seed=seed0),
        "PDS+Rep (Graded)": lambda: generate_pds_repulsion_cloud(domain, h_max, h_func=h_func, n_relax=12, director_mode=directors, seed=seed0),
        "CVT/Lloyd (Graded)": lambda: generate_cvt_lloyd_cloud(domain, h_max, h_func=h_func, n_iter=25, eval_grid_n=240, director_mode=directors, seed=seed0),
    }
    results = data["results"]
    for r in results:
        coords, _, is_b = gen_map[r["name"]]()
        r["_coords"] = coords
        r["_is_boundary"] = is_b

    fname = "fig_lshape_graded_comparison.png"
    out = os.path.join(RESULTS_DIR, fname)
    b_ls._plot_lshape_results(results, domain, len(cfg["seeds"]), out)
    _save_copy(fname)
    print(f"Wrote figures/{fname}")


def replot_directors():
    fname = "fig_director_strategies_comparison.png"
    out = os.path.join(RESULTS_DIR, fname)
    n_nodes = b_dir.plot_director_fields_comparison(out, seed=42)
    _save_copy(fname)
    print(f"Wrote figures/{fname} (N={n_nodes})")


def replot_crossval():
    fname = "fig_spatial_guided_crossval.png"
    out = os.path.join(RESULTS_DIR, fname)
    counts = b_cv.plot_lshape_crossval_fields(out, seed=42)
    _save_copy(fname)
    print(f"Wrote figures/{fname} (N={counts})")


def replot_h_refinement():
    data = _load_json("benchmark_h_refinement_2d.json")
    fname = "fig_h_refinement_convergence.png"
    out = os.path.join(RESULTS_DIR, fname)
    b_hr.plot_convergence(data["rect"], data["disk"], data["lshape"], out)
    _save_copy(fname)
    print(f"Wrote figures/{fname}")


def replot_complex(which: str = "both"):
    f_sf = "fig_starfish_fields.png"
    f_cx = "fig_eccentric_coax_fields.png"
    out_sf = os.path.join(RESULTS_DIR, f_sf)
    out_cx = os.path.join(RESULTS_DIR, f_cx)
    info = b_cx_mod.plot_complex_domain_fields(out_sf, out_cx, seed=42)
    if which in ("both", "starfish"):
        _save_copy(f_sf)
        print(f"Wrote figures/{f_sf} ({info['starfish']})")
    if which in ("both", "coax"):
        _save_copy(f_cx)
        print(f"Wrote figures/{f_cx} ({info['eccentric_coax']})")


def main():
    parser = argparse.ArgumentParser(description="Regenerate VNMM-NodeCloud manuscript figures.")
    parser.add_argument("--fig", choices=["1", "2", "3", "4", "5", "6", "7", "8"], default=None)
    args = parser.parse_args()

    dispatch = {
        "1": replot_rect,
        "2": replot_disk,
        "3": replot_lshape,
        "4": replot_directors,
        "5": replot_crossval,
        "6": replot_h_refinement,
        "7": lambda: replot_complex("starfish"),
        "8": lambda: replot_complex("coax"),
    }

    if args.fig is not None:
        dispatch[args.fig]()
    else:
        replot_rect()
        replot_disk()
        replot_lshape()
        replot_directors()
        replot_crossval()
        replot_h_refinement()
        replot_complex("both")


if __name__ == "__main__":
    main()
