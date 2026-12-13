from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _flat(path: str) -> str:
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


def test_public_text_states_source_literature_boundaries() -> None:
    combined = "\n".join(
        _flat(path)
        for path in [
            "sections/01_introduction_navigation.tex",
            "sections/02d_hydrodynamic_equations.tex",
            "sections/03e_steady_heat_conduction.tex",
            "appendices/D_crosswalk_open_issues.tex",
        ]
    )
    required = [
        "page images of Korteweg's 1901 paper",
        "Fourier-type conductive branch",
        "source-stated model inputs",
        "does not derive the conductive law",
        "source-stated local Gibbs--Duhem differential",
        "Other external formulas remain excluded",
    ]
    for phrase in required:
        assert phrase in combined
