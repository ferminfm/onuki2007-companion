from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_public_companion_uses_inspected_source_with_bounded_scope() -> None:
    paths = [
        "sections/01_introduction_navigation.tex",
        "sections/02a_vdw_baseline.tex",
        "sections/02d_hydrodynamic_equations.tex",
        "appendices/D_crosswalk_open_issues.tex",
        "appendices/E_korteweg_primary_source_crosswalk.tex",
    ]
    combined = "\n".join(_text(path) for path in paths)
    assert "direct Korteweg 1901 primary source is still missing locally" not in combined
    assert "direct Korteweg 1901 primary source remains missing locally" not in combined
    assert "conditional local" in combined
    assert "full model" in combined or "full-PDE" in combined
    assert "historical-influence" in combined or "historical derivation" in combined


def test_appendix_exposes_verified_formula_and_residual() -> None:
    appendix = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    required = [
        r"\label{eq:korteweg-capillary-tensor}",
        r"\label{eq:korteweg-capillary-divergence}",
        r"\label{eq:korteweg-onuki-map}",
        r"\label{eq:korteweg-onuki-residual}",
        r"\frac{nK}{T}(\grad n\cdot\grad T)\delta_{ij}",
        "KT01--KT14",
        "KO01--KO11",
        "unpublished simulation code",
    ]
    for item in required:
        assert item in appendix


def test_public_verification_paths_and_lean_theorems_exist() -> None:
    appendix_c = _text("appendices/C_verification_plan.tex")
    appendix_e = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    for path in [
        "scripts/wolfram/korteweg1901_tensor_trace.wls",
        "scripts/wolfram/korteweg_onuki_crosswalk_checks.wls",
        "scripts/python/korteweg1901_tensor_sympy.py",
        "scripts/python/korteweg1901_tensor_units.py",
        "scripts/python/korteweg_onuki_crosswalk_sympy.py",
        "formal/korteweg1901_mathlib/Korteweg1901/TensorKernels.lean",
    ]:
        assert (ROOT / path).is_file()
        assert path in appendix_c + appendix_e

    lean = _text("formal/korteweg1901_mathlib/Korteweg1901/TensorKernels.lean")
    for theorem in [
        "dyadic_gradient_stress_symmetric",
        "finite_stress_contraction_two_dim",
        "capillary_divergence_collection_kernel",
        "pressure_to_cauchy_force_bridge",
        "divergence_match_not_literal_tensor_match",
    ]:
        assert f"theorem {theorem}" in lean
        assert theorem in appendix_c + appendix_e


def test_public_korteweg_context_has_exact_static_and_thin_layer_anchors() -> None:
    appendix = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    assert "(57)--(58)" in appendix
    assert "printed page 17" in appendix
    assert "pages 23--24" in appendix
    assert "restricted structural comparisons" in appendix


def test_public_formal_and_trace_claims_are_bounded_and_exact() -> None:
    public = _text("appendices/C_verification_plan.tex") + _text(
        "appendices/E_korteweg_primary_source_crosswalk.tex"
    )
    assert "KO01--KO11" in public
    assert "complete transition rows" in public or "explicit transition traces" in public
    assert "formal/korteweg1901_mathlib/Korteweg1901/TensorKernels.lean" in public
    assert "do not prove a continuum PDE" in public


def test_tensor_map_does_not_encode_historical_influence_or_full_equality() -> None:
    figure = _text("figures/tikz/korteweg_onuki_tensor_map.tex")
    appendix = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    assert r"\draw[arrow] (k) -- (schema)" in figure
    assert r"\draw[arrow] (o) -- (schema)" in figure
    assert r"\draw[darrow] (schema) -- (restricted)" in figure
    assert "historical influence nor unrestricted equality" in appendix
    assert "full-PDE" in appendix or "continuum PDE" in appendix


def test_korteweg_partial_derivative_and_restrictions_are_typed():
    appendix = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    figure = _text("figures/tikz/korteweg_onuki_tensor_map.tex")
    assert r"M_n|_T:=\left(\frac{\partial M}{\partial n}\right)_T" in appendix
    assert "thermodynamic partial derivative at fixed temperature" in appendix
    assert "not a constitutive model branch" in appendix
    assert "sufficient source-supported restrictions" in figure


def test_scientific_boundaries_remain_explicit():
    appendix = _text("appendices/E_korteweg_primary_source_crosswalk.tex")
    crosswalk = _text("appendices/D_crosswalk_open_issues.tex")
    for token in (
        "not the whole Korteweg family",
        "does not establish an integrated balance or historical",
        "unpublished simulation code",
    ):
        assert token in appendix
    assert "source-branch discrepancy rather than an official erratum" in crosswalk
    assert "unpublished simulation-code branch remains unresolved" in crosswalk
    assert "Local flux-gauge identities do not imply integrated balance equalities" in crosswalk
