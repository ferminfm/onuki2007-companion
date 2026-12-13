from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_sympy_tensor_reconstruction_passes() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/korteweg1901_tensor_sympy.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Korteweg 1901 tensor SymPy checks" in result.stdout
    assert "divergence_x_collected" in result.stdout
    assert "expected_nonzero_wrong_sign_force" in result.stdout


def test_pint_tensor_dimensions_pass() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/korteweg1901_tensor_units.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Korteweg 1901 tensor Pint checks" in result.stdout
    assert "stress_divergence_force_density" in result.stdout


def test_tensor_reconstruction_trace_is_complete() -> None:
    script = (ROOT / "scripts/wolfram/korteweg1901_tensor_trace.wls").read_text(encoding="utf-8")
    assert re.findall(r'recordStep\["(KT\d+)"', script) == [f"KT{i:02d}" for i in range(1, 15)]


def test_formal_project_has_only_bounded_kernels_and_no_proof_gaps() -> None:
    source = (ROOT / "formal/korteweg1901_mathlib/Korteweg1901/TensorKernels.lean").read_text(encoding="utf-8")
    lowered = source.lower()
    assert not re.search(r"\b(sorry|admit|axiom)\b", lowered)
    required = [
        "dyadic_gradient_stress_symmetric",
        "finite_stress_contraction_two_dim",
        "capillary_divergence_collection_kernel",
        "pressure_to_cauchy_force_bridge",
        "divergence_match_not_literal_tensor_match",
        "dyadic_quadratic_nonnegative",
    ]
    for theorem in required:
        assert f"theorem {theorem}" in source


def test_no_full_model_or_energy_retrofit_claim() -> None:
    combined = "\n".join(
        (ROOT / path).read_text(encoding="utf-8")
        for path in [
            "appendices/E_korteweg_primary_source_crosswalk.tex",
            "docs/formal-scope.md",
        ]
    )
    forbidden = [
        "Korteweg's model is formally verified",
        "Onuki equivalence is proved",
        "Korteweg derived interstitial working",
        "full PDE equivalence",
    ]
    for phrase in forbidden:
        assert phrase not in combined
