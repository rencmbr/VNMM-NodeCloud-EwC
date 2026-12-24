"""
VNMM-NodeCloud-EwC core package: 2D spatial node-cloud generators,
interior vector-director assignment strategies, and VNMM solver utilities.
"""

from .cavity_mesh_2d import generate_cavity_mesh, gerar_malha_cavidade
from .gauss_quadrature_2d import (
    get_gauss_points_weights_1d,
    generate_quadrature_cells,
    obter_pontos_pesos_gauss_1d,
    gerar_celulas_quadratura,
)
from .vnmm_assembler_2d import (
    assemble_vnmm_matrices_2d,
    montar_matrizes_vnmm_2d,
)
from .eigen_solver_cavity_2d import (
    apply_pec_boundary_conditions,
    solve_generalized_eigenvalue_problem,
    solve_cavity_eigenvalues,
    ANALYTICAL_REFERENCE_MODES,
    MODOS_ANALITICOS_REF,
    aplicar_condicao_pec,
    aplicar_condicoes_contorno_pec,
    resolver_problema_autovalores,
    resolver_problema_autovalor_generalizado,
    resolver_autovalores_cavidade,
)
from .node_cloud_generators_2d import (
    Domain2D,
    RectDomain2D,
    DiskDomain2D,
    LShapeDomain2D,
    StarfishDomain2D,
    EccentricCoaxDomain2D,
    make_corner_spacing_func,
    compute_geometric_metrics,
    generate_cartesian_cloud,
    generate_hexagonal_cloud,
    generate_qmc_cloud,
    generate_slak_kosec_pds_cloud,
    generate_pds_repulsion_cloud,
    generate_cvt_lloyd_cloud,
)
from .director_generators_2d import (
    DIRECTOR_STRATEGIES,
    assign_directors,
    compute_director_metrics,
)

__all__ = [
    "generate_cavity_mesh",
    "gerar_malha_cavidade",
    "get_gauss_points_weights_1d",
    "generate_quadrature_cells",
    "obter_pontos_pesos_gauss_1d",
    "gerar_celulas_quadratura",
    "assemble_vnmm_matrices_2d",
    "montar_matrizes_vnmm_2d",
    "apply_pec_boundary_conditions",
    "solve_generalized_eigenvalue_problem",
    "solve_cavity_eigenvalues",
    "ANALYTICAL_REFERENCE_MODES",
    "MODOS_ANALITICOS_REF",
    "aplicar_condicao_pec",
    "aplicar_condicoes_contorno_pec",
    "resolver_problema_autovalores",
    "resolver_problema_autovalor_generalizado",
    "resolver_autovalores_cavidade",
    "Domain2D",
    "RectDomain2D",
    "DiskDomain2D",
    "LShapeDomain2D",
    "StarfishDomain2D",
    "EccentricCoaxDomain2D",
    "make_corner_spacing_func",
    "compute_geometric_metrics",
    "generate_cartesian_cloud",
    "generate_hexagonal_cloud",
    "generate_qmc_cloud",
    "generate_slak_kosec_pds_cloud",
    "generate_pds_repulsion_cloud",
    "generate_cvt_lloyd_cloud",
    "DIRECTOR_STRATEGIES",
    "assign_directors",
    "compute_director_metrics",
]
