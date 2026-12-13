from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text()


def _flat(path: str) -> str:
    return " ".join(_read(path).split())


def test_sympy_momentum_b3_checks_pass() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/appendix_b_momentum_b3_sympy.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Appendix B momentum/B3 SymPy checks" in result.stdout
    assert "printed_minus_dimensional_source_b3_residual" in result.stdout
    assert "b3_branch_status_regression" in result.stdout


def test_appendix_b_preserves_both_b3_branches() -> None:
    text = _flat("appendices/B_scaled_equations_plan.tex")
    required = [
        "dimensional-source-consistent scaled branch",
        "\\mathsf{M}^{\\mathrm{src}}_{ij}",
        "\\mathsf{M}^{\\mathrm{print}}_{ij}",
        "2\\Theta(\\phi-1)\\Delta\\phi\\,\\delta_{ij}",
        "high-confidence typographical-omission candidate in the printed formula",
        "not an official erratum",
        "not evidence about the unpublished numerical implementation",
    ]
    for phrase in required:
        assert phrase in text
