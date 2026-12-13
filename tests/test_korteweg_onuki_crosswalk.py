from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_sympy_crosswalk_residuals_pass() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/python/korteweg_onuki_crosswalk_sympy.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "PASS: Korteweg--Onuki crosswalk SymPy checks" in result.stdout
    assert "general_nonisothermal_tensor_residual" in result.stdout
    assert "expected_nonzero_general_force_residual" in result.stdout


def test_crosswalk_trace_anchors_and_premises() -> None:
    script = (ROOT / "scripts/wolfram/korteweg_onuki_crosswalk_checks.wls").read_text(encoding="utf-8")
    for token in ("recordStep", "traceHeaders", "premise", "transformation"):
        assert token in script
    for step in range(1, 12):
        assert f'recordStep["KO{step:02d}"' in script
