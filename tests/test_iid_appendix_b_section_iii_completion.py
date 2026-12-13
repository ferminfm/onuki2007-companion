from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text()


def _flat(path: str) -> str:
    return " ".join(_read(path).split())


def test_public_sections_declare_scope_limits() -> None:
    iid = _flat("sections/02d_hydrodynamic_equations.tex")
    appendix_b = _flat("appendices/B_scaled_equations_plan.tex")
    section_iii = _flat("sections/03_numerical_results_overview.tex")
    assert r"\subsection{Summary of the Hydrodynamic Balances}" in iid
    assert "integrated energy and entropy balances. Both depend on boundary data." in iid
    assert r"\subsection*{Summary of the Scaled Equations}" in appendix_b
    assert "No unpublished numerical implementation branch is inferred" in appendix_b
    assert r"\subsection*{Summary of Scales and Estimates}" in section_iii
    assert "Published figures, time traces, boiling transitions" in section_iii
    assert "does not reproduce or validate them" in section_iii


def test_no_article_facing_blackboard_wording() -> None:
    article_files = [
        "sections/02d_hydrodynamic_equations.tex",
        "appendices/B_scaled_equations_plan.tex",
        "sections/03_numerical_results_overview.tex",
        "sections/03a_method_scaled_equations.tex",
        "sections/03b_adiabatic_expansion.tex",
        "sections/03c_piston_effect.tex",
        "sections/03d_heat_flow_two_phase.tex",
        "sections/03e_steady_heat_conduction.tex",
        "sections/03f_boiling_gravity.tex",
        "sections/03g_wetting_dynamics.tex",
    ]
    for path in article_files:
        assert "blackboard calculation" not in _read(path).lower()
        assert "blackboard derivation" not in _read(path).lower()


def test_public_scaling_and_scenario_boundaries_are_explicit():
    appendix_b = (ROOT / "appendices/B_scaled_equations_plan.tex").read_text(encoding="utf-8")
    section_iii = (ROOT / "sections/03_numerical_results_overview.tex").read_text(encoding="utf-8")
    assert "appendix\\_b\\_transition\\_trace.wls" in appendix_b
    assert "source object, substitution, intermediate" in appendix_b
    assert "dimensional-source scaling gives" in appendix_b
    assert "unpublished numerical implementation" in appendix_b
    assert "section\\_iii\\_simulation\\_estimates\\_checks.wls" in section_iii
    assert "does not validate the numerical results" in section_iii
    assert "does not reconstruct the simulation code" in section_iii


def test_scaling_code_mirrors_controls_and_dimensions_are_explicit():
    paths = [
        "scripts/python/appendix_b_scaling_definitions_sympy.py",
        "scripts/python/appendix_b_energy_boundary_sympy.py",
        "scripts/python/appendix_b_scaling_definitions_units.py",
        "scripts/python/appendix_b_energy_boundary_units.py",
        "scripts/wolfram/appendix_b_transition_trace.wls",
        "scripts/python/section_iii_simulation_estimates.py",
        "scripts/wolfram/section_iii_simulation_estimates_checks.wls",
    ]
    assert all((ROOT / path).is_file() for path in paths)
    combined = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in paths)
    for token in (
        "wrong-coordinate-derivative",
        "missing-kinetic-density",
        "wrong-gravity-sign",
        "mixed-velocity",
        "PASS_DIMENSIONAL",
        "UNRESOLVED_SOURCE_DEPENDENT",
        "NOT_REPRODUCED",
    ):
        assert token in combined
