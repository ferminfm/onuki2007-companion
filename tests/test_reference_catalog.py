import re
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
BIB = PROJECT / "references" / "onuki2007_companion.bib"


def test_manuscript_citations_have_bibliography_entries():
    entries = re.findall(r"@\w+\{([^,]+),", BIB.read_text(encoding="utf-8"))
    assert len(set(entries)) == len(entries)
    assert {"Onuki2007PRE", "Korteweg1901", "DunnSerrin1985"} <= set(entries)
    for directory in ("sections", "appendices"):
        for path in (PROJECT / directory).glob("*.tex"):
            for group in re.findall(r"\\cite\w*\{([^}]+)\}", path.read_text(encoding="utf-8")):
                assert {key.strip() for key in group.split(",")} <= set(entries), path


def test_bibliography_preserves_source_limits():
    text = BIB.read_text(encoding="utf-8")
    assert "Context only. No formulas are imported into the derivation" in text
    assert "24-page French primary-source scan was inspected" in text
    assert "scanner and repository provenance are unresolved" in text
    entry = text[
        text.index("@article{Korteweg1901") :
        text.index("@article{FukagawaFujitani2012")
    ].lower()
    assert "doi =" not in entry
