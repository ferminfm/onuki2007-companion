from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text()


def test_manuscript_uses_neutral_language() -> None:
    public_files = ["README.md", "main.tex"]
    forbidden = [
        "batch-internal",
        "repair queue",
        "blackboard-level",
        "blackboard calculation",
        "blackboard derivation",
        "is an official erratum",
        "official erratum is established",
        "author intent is established",
        "simulation-code branch is identified",
    ]
    public_files.extend(
        str(path.relative_to(ROOT))
        for folder in ("sections", "appendices", "figures/tikz")
        for path in (ROOT / folder).glob("*.tex")
    )
    for path in public_files:
        lowered = _read(path).lower().replace(r"\_", "_")
        for phrase in forbidden:
            assert phrase not in lowered, (path, phrase)


def test_b3_claim_remains_strong_but_bounded() -> None:
    appendix_b = " ".join(
        _read("appendices/B_scaled_equations_plan.tex").lower().split()
    )
    assert "high-confidence typographical-omission candidate" in appendix_b
    assert "under the dimensional-source derivation" in appendix_b
    assert "not an official erratum" in appendix_b
    assert "not evidence about the unpublished numerical implementation" in appendix_b


def test_abstract_and_readme_match_actual_coverage():
    abstract = _read("main.tex")
    readme = _read("README.md")
    assert "Section II.A equilibrium baseline" in abstract
    assert "Appendix E reconstructs" in abstract
    assert "Section II.A derives" in readme
    assert "II.A/II.B/II.C/II.D" in readme


def test_independent_reader_claim_labels_are_bounded():
    scope = (ROOT / "sections/00_companion_scope.tex").read_text(encoding="utf-8")
    iia = (ROOT / "sections/02a_vdw_baseline.tex").read_text(encoding="utf-8")
    iii = (ROOT / "sections/03a_method_scaled_equations.tex").read_text(encoding="utf-8")
    appb = (ROOT / "appendices/B_scaled_equations_plan.tex").read_text(encoding="utf-8")

    assert 'badge beginning with ``Companion\'\'' in scope
    assert "companionbranchbadge{derived 2.5 branch}" in iia
    assert "companionbranchbadge{scaled from 2.47--2.48}" in appb
    assert "not an independent derivation of the denominator" in iii
    assert "high-confidence typographical-omission candidate" in appb
