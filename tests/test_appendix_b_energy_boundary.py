from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text()


def _flat(path: str) -> str:
    return " ".join(_read(path).split())


def test_sympy_energy_boundary_checks_pass() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/appendix_b_energy_boundary_sympy.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Appendix B energy/boundary SymPy checks" in result.stdout
    assert "energy_density_b4_reconstruction" in result.stdout
    assert "expected_nonzero_missing_kinetic_density_factor" in result.stdout
    assert "expected_nonzero_wrong_gravity_power_sign" in result.stdout
    assert "expected_nonzero_mixed_dimensional_scaled_velocity" in result.stdout
    assert "expected_nonzero_omitted_global_wall_transfer" in result.stdout


def test_pint_energy_boundary_checks_pass() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/appendix_b_energy_boundary_units.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Appendix B energy/boundary Pint checks" in result.stdout
    assert "energy_density_scaled" in result.stdout
    assert "boundary_rhs_scaled" in result.stdout


def test_appendix_b_contains_energy_and_boundary_scaling() -> None:
    text = _flat("appendices/B_scaled_equations_plan.tex")
    required = [
        "Scaled Total-Energy Density",
        "E_T=\\phi\\Theta-\\phi^2+\\frac{\\sigma}{2}\\phi |V|^2",
        "\\nabla\\cdot(\\phi\\nabla\\Theta)-g^*\\phi V_z",
        "\\nu\\cdot\\nabla\\phi=\\frac{\\phi-5/6}{2\\sqrt{2}}",
        "does not by itself specify the heat boundary data",
    ]
    for phrase in required:
        assert phrase in text
