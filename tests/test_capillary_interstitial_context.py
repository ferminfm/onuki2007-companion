from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _flat(path: str) -> str:
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


def test_open_issues_appendix_mentions_context_without_formula_import() -> None:
    text = _flat("appendices/D_crosswalk_open_issues.tex")
    assert "External capillarity and interstitial-working context" in text
    assert "cited only for contextual comparisons" in text
    assert "does not use them to derive Onuki's equations" in text
    assert "Korteweg's Eq.~(20) from page images of the 1901 paper" in text


def test_no_external_context_overclaims() -> None:
    combined = _flat("appendices/D_crosswalk_open_issues.tex")
    forbidden = [
        "Onuki derives from Dunn",
        "Dunn--Serrin closes Onuki",
        "Korteweg 1901 establishes full equivalence",
        "global energy flux is closed",
        "PDE well-posedness follows",
        "historical influence established",
    ]
    for phrase in forbidden:
        assert phrase not in combined
