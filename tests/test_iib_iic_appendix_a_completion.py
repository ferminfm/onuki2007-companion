from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_sections_summarize_derivations_and_limits() -> None:
    checks = {
        "sections/02b_gradient_entropy_energy.tex": "Summary of the Entropy Variation",
        "sections/02c_equilibrium_conditions.tex": "Summary of the Equilibrium Conditions",
        "appendices/A_reversible_stress_plan.tex": "Summary of the Reversible Stress Derivation",
    }
    for path, heading in checks.items():
        text = _read(path)
        marker = rf"\subsection{{{heading}}}"
        assert marker in text
        summary = text.split(marker, 1)[1].split(r"\subsection", 1)[0]
        assert "does not" in summary


def test_thermodynamic_public_sections_expose_required_steps():
    iia = (ROOT / "sections/02a_vdw_baseline.tex").read_text(encoding="utf-8")
    iib = (ROOT / "sections/02b_gradient_entropy_energy.tex").read_text(encoding="utf-8")
    iic = (ROOT / "sections/02c_equilibrium_conditions.tex").read_text(encoding="utf-8")

    for token in (
        r"\left(\frac{\partial T}{\partial n}\right)_s",
        r"\dd p=n\,\dd\mu",
        r"[M n_x\eta]_{\partial}",
        r"\mu_{\rm cx}",
        r"\omega-\omega_{\rm cx}",
        "monotone",
        r"eq:iia-surface-tension-density-change",
    ):
        assert token in iia

    for token in (
        r"\hat e_\varepsilon=\hat e+\varepsilon\xi",
        r"M_n|_T",
        r"\grad M=M_n|_T\,\grad n+M_T|_n\,\grad T",
        r"\int_{\partial\Omega}",
        "fixed density variation",
        "global entropy/energy",
    ):
        assert token in iib

    for token in (
        r"T=\frac{1}{k_B\beta}",
        r"\hat\mu=k_B T\lambda_N=\mathrm{constant}",
        r"\left(\frac{\partial f_s}{\partial n}\right)_T",
        r"M\nu\cdot\grad n-a_s+b_s(n-n_c)=0",
        "so the constant is zero",
        "monotone interface",
    ):
        assert token in iic


def test_thermodynamic_code_mirrors_and_negative_controls_are_explicit():
    paths = [
        "scripts/python/section_iia_vdw_baseline_sympy.py",
        "scripts/wolfram/section_iia_vdw_baseline_checks.wls",
        "scripts/python/section_iib_gradient_entropy_sympy.py",
        "scripts/wolfram/section_iib_gradient_entropy_checks.wls",
        "scripts/python/section_iic_equilibrium_wall_sympy.py",
        "scripts/wolfram/section_iic_equilibrium_wall_checks.wls",
        "tests/test_section_iia_vdw_baseline.py",
        "tests/test_section_iib_gradient_entropy.py",
        "tests/test_section_iic_equilibrium_wall.py",
    ]
    assert all((ROOT / path).is_file() for path in paths)
    combined = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in paths)
    assert "expected_nonzero" in combined.lower() or "negative" in combined.lower()
    assert "surface_tension_monotone_density_change" in combined
    assert "surface_tension_wrong_orientation_negative_control" in combined
    assert "formal erratum" in (ROOT / "sections/02a_vdw_baseline.tex").read_text(encoding="utf-8").lower()


def test_stress_public_derivations_expose_required_steps():
    iid = (ROOT / "sections/02d_hydrodynamic_equations.tex").read_text(encoding="utf-8")
    appa = (ROOT / "appendices/A_reversible_stress_plan.tex").read_text(encoding="utf-8")

    for token in (
        r"eq:iid-local-entropy-time-variation",
        r"eq:iid-entropy-flux-before-gradient-combination",
        r"eq:iid-entropy-flux-mass-balance-combination",
        r"D_tn+n\grad\cdot v",
        "boundary heat",
        "surface-energy",
    ):
        assert token in iid

    for token in (
        r"eq:app-a-material-density-gradient",
        r"eq:app-a-material-gradient-variation",
        r"eq:app-a-material-gradient-ibp",
        r"eq:app-a-material-gradient-scalar-bulk",
        r"C_c^2(\Omega;\mathbb{R}^d)",
        "wall-touching",
    ):
        assert token in appa


def test_stress_code_mirrors_negative_controls_and_units_are_explicit():
    paths = [
        "scripts/python/section_iid_hydrodynamic_balance_sympy.py",
        "scripts/wolfram/section_iid_hydrodynamic_balance_checks.wls",
        "scripts/python/section_iid_hydrodynamic_balance_units.py",
        "scripts/python/appendix_a_reversible_stress_sympy.py",
        "scripts/wolfram/appendix_a_reversible_stress_checks.wls",
        "tests/test_section_iid_hydrodynamic_balances.py",
        "tests/test_appendix_a_reversible_stress.py",
    ]
    assert all((ROOT / path).is_file() for path in paths)
    combined = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in paths)
    assert "entropy_flux_reconstruction_eq_249" in combined
    assert "expected_nonzero_entropy_flux_without_number_balance" in combined
    assert "material_gradient_ibp_with_boundary_A3" in combined
    assert "expected_nonzero_omitted_material_gradient_boundary" in combined
    assert "PASS_DIMENSIONAL" in combined


def test_stress_preserves_local_global_and_variation_boundaries():
    iid = (ROOT / "sections/02d_hydrodynamic_equations.tex").read_text(encoding="utf-8")
    appa = (ROOT / "appendices/A_reversible_stress_plan.tex").read_text(encoding="utf-8")
    assert "not obtained from the local flux identity alone" in iid
    assert "boundary heat" in iid and "surface-energy" in iid
    assert "wall-touching" in appa
    assert "does not manufacture that global" in appa
