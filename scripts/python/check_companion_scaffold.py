#!/usr/bin/env python3
"""Scaffold integrity checks for the Onuki 2007 companion.

This script checks repository structure, verification entries, bibliography,
and public-scope markers. It is a project-hygiene regression, not a scientific
verification layer.
"""

from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "README.md",
    "main.tex",
    "preamble.tex",
    "macros.tex",
    "SOURCE_USE_POLICY.md",
    "REUSE_STATUS.md",
    "docs/verification-index.md",
    "docs/check-map.csv",
    "docs/bounded-limitations.md",
    "docs/hand-calculation-standard.md",
    "references/onuki2007_companion.bib",
]


def test_required_files_exist() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    assert not missing, f"Missing required files: {missing}"


def test_check_map_schema_and_rows() -> None:
    with (ROOT / "docs/check-map.csv").open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == ["check_id", "topic", "entry_point", "scope_limit"]
        rows = list(reader)
    assert rows and len({row["check_id"] for row in rows}) == len(rows)
    for row in rows:
        assert None not in row and all(row.values()), row
        assert (ROOT / row["entry_point"]).is_file(), row


def test_no_source_pdfs_tracked_in_companion() -> None:
    manifest = ROOT / ".standalone/file-manifest.json"
    if manifest.is_file():
        files = json.loads(manifest.read_text(encoding="utf-8"))
        tracked_pdfs = [item["path"] for item in files if item["path"].endswith(".pdf")]
    else:
        tracked_pdfs = subprocess.check_output(
            ["git", "ls-files", "*.pdf"], cwd=ROOT, text=True
        ).splitlines()
    assert not tracked_pdfs, (
        "source or generated PDFs must remain untracked in the companion: "
        f"{tracked_pdfs}"
    )


def test_policy_declares_original_companion() -> None:
    text = " ".join((ROOT / "README.md").read_text().split())
    required = [
        "original guided-derivation companion",
        "does not reproduce the paper",
        "original paper is required reading",
    ]
    for phrase in required:
        assert phrase in text


def main() -> int:
    test_required_files_exist()
    test_check_map_schema_and_rows()
    test_no_source_pdfs_tracked_in_companion()
    test_policy_declares_original_companion()
    print("PASS: Onuki 2007 companion scaffold integrity")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
