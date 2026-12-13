from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text()


def test_runner_and_appendix_point_to_verification_index() -> None:
    for path in ["scripts/run_verification.sh", "appendices/C_verification_plan.tex", "README.md"]:
        assert "docs/verification-index.md" in _read(path)


def test_script_headers_preserve_proof_scope_limits() -> None:
    checked_files = [
        "scripts/python/check_companion_scaffold.py",
        "scripts/python/appendix_b_energy_boundary_sympy.py",
        "scripts/python/appendix_b_energy_boundary_units.py",
        "scripts/wolfram/appendix_b_b3_typo_candidate_checks.wls",
        "scripts/wolfram/appendix_b_energy_boundary_checks.wls",
    ]
    combined = " ".join("\n".join(_read(path)[:900] for path in checked_files).split())
    required = [
        "not a scientific verification layer",
        "do not reproduce simulations",
        "do not validate any numerical run",
        "author intent",
        "global balances",
    ]
    for phrase in required:
        assert phrase in combined


def test_public_derivation_groups_name_exact_code_paths() -> None:
    checks = {
        "sections/02a_vdw_baseline.tex": [
            "scripts/python/section_iia_vdw_baseline_sympy.py",
            "scripts/wolfram/section_iia_vdw_baseline_checks.wls",
        ],
        "sections/02b_gradient_entropy_energy.tex": [
            "scripts/python/section_iib_gradient_entropy_sympy.py",
            "scripts/wolfram/section_iib_gradient_entropy_checks.wls",
        ],
        "sections/02c_equilibrium_conditions.tex": [
            "scripts/python/section_iic_equilibrium_wall_sympy.py",
            "scripts/wolfram/section_iic_equilibrium_wall_checks.wls",
        ],
        "appendices/A_reversible_stress_plan.tex": [
            "scripts/python/appendix_a_reversible_stress_sympy.py",
            "scripts/wolfram/appendix_a_reversible_stress_checks.wls",
        ],
        "sections/02d_hydrodynamic_equations.tex": [
            "scripts/python/section_iid_hydrodynamic_balance_sympy.py",
            "scripts/wolfram/section_iid_hydrodynamic_balance_checks.wls",
            "scripts/python/section_iid_p1_pressure_expansion_sympy.py",
            "scripts/wolfram/section_iid_p1_pressure_expansion_checks.wls",
        ],
        "appendices/B_scaled_equations_plan.tex": [
            "scripts/python/appendix_b_scaling_definitions_sympy.py",
            "scripts/python/appendix_b_momentum_b3_sympy.py",
            "scripts/python/appendix_b_b3_typo_candidate_sympy.py",
            "scripts/python/appendix_b_energy_boundary_sympy.py",
            "scripts/wolfram/appendix_b_energy_boundary_checks.wls",
        ],
        "sections/03_numerical_results_overview.tex": [
            "scripts/python/section_iii_simulation_estimates.py",
            "tests/test_section_iii_simulation_guide.py",
        ],
    }
    for article_path, code_paths in checks.items():
        text = _read(article_path).replace(r"\_", "_")
        for code_path in code_paths:
            assert (ROOT / code_path).is_file()
            assert code_path in text, (article_path, code_path)
