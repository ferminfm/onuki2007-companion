#!/usr/bin/env python3
"""Copy tracked public sources into a deterministic local staging tree."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path


TOOL_VERSION = "2"
PUBLIC_FILES = {
    ".editorconfig",
    ".gitattributes",
    ".github/workflows/verify-open.yml",
    ".gitignore",
    "CITATION.cff",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "license-texts/CC-BY-4.0.txt",
    "license-texts/CC0-1.0.txt",
    "license-texts/MIT.txt",
    "Makefile",
    "README.md",
    "REPRODUCIBILITY.md",
    "REUSE.toml",
    "REUSE_STATUS.md",
    "SOURCE_USE_POLICY.md",
    "docs/bounded-limitations.md",
    "docs/check-map.csv",
    "docs/environment-matrix.md",
    "docs/expected-results.json",
    "docs/formal-scope.md",
    "docs/formal/README.md",
    "docs/formal/theorem-index.md",
    "docs/formal/theorem-to-paper-map.csv",
    "docs/hand-calculation-standard.md",
    "docs/link-manifest.json",
    "docs/prerequisites.md",
    "docs/python-verification.md",
    "docs/reproducibility-manifest.json",
    "docs/verification-index.md",
    "docs/wolfram-check-schema.json",
    "docs/wolfram-suite-manifest.json",
    "formal/korteweg1901_mathlib/Korteweg1901/TensorKernels.lean",
    "formal/korteweg1901_mathlib/README.md",
    "formal/korteweg1901_mathlib/lake-manifest.json",
    "formal/korteweg1901_mathlib/lakefile.lean",
    "formal/korteweg1901_mathlib/lean-toolchain",
    "macros.tex",
    "main.tex",
    "preamble.tex",
    "pyproject.toml",
    "references/onuki2007_companion.bib",
    "scripts/build.sh",
    "scripts/export_standalone.py",
    "scripts/generate_manuscript_link_macros.py",
    "scripts/reproduce_clean_export.sh",
    "scripts/run_verification.sh",
    "scripts/verify_clean_clone.sh",
    "scripts/verify_formal_project.sh",
    "scripts/verify_public_source_policy.py",
    "scripts/verify_standalone_export.py",
    "scripts/wolfram/generate_literate_notebook.wl",
}
# Match only files directly in these source directories.
PUBLIC_PATTERNS = {
    "appendices": "*.tex",
    "sections": "*.tex",
    "figures/tikz": "*.tex",
    "docs/topics": "*.md",
    "docs/wolfram": "*.md",
    "scripts/python": "*.py",
    "scripts/wolfram": "*.wls",
    "src/onuki2007_companion": "*.py",
    "tests": "test_*.py",
}


def public_path(name: str) -> bool:
    path = Path(name)
    pattern = PUBLIC_PATTERNS.get(path.parent.as_posix())
    return name in PUBLIC_FILES or (pattern is not None and path.match(pattern))


def run_git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def selected_paths(root: Path) -> list[str]:
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True).split("\0")
    files = [name for name in tracked if name and (root / name).exists()]
    unknown = [name for name in files if not public_path(name) or (root / name).is_symlink()]
    if unknown:
        raise SystemExit("unclassified tracked files: " + ", ".join(sorted(unknown)))
    return sorted(files)


def export(root: Path, output: Path, allow_dirty: bool) -> None:
    if output.resolve() == root.resolve() or root.resolve() in output.resolve().parents:
        raise SystemExit("output must be outside the source tree")
    if output.exists() and any(output.iterdir()):
        raise SystemExit("output directory must be absent or empty")
    status = run_git(root, "status", "--porcelain")
    if status and not allow_dirty:
        raise SystemExit("source has uncommitted changes. Use --allow-dirty for a local preview")
    output.mkdir(parents=True, exist_ok=True)
    files = selected_paths(root)
    rows = []
    for rel in files:
        source = root / rel
        if not source.is_file():
            raise SystemExit(f"declared export file is missing: {rel}")
        destination = output / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        rows.append({"path": rel, "sha256": sha256(source), "origin": rel})
    metadata = output / ".standalone"
    metadata.mkdir()
    tree_digest = hashlib.sha256(
        "".join(f"{row['sha256']}  {row['path']}\n" for row in rows).encode()
    ).hexdigest()
    metadata.joinpath("file-manifest.json").write_text(
        json.dumps(rows, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    metadata.joinpath("origin-map.json").write_text(
        json.dumps({row["path"]: row["origin"] for row in rows}, indent=2, sort_keys=True)
        + "\n",
        encoding="utf-8",
    )
    metadata.joinpath("export-metadata.json").write_text(
        json.dumps(
            {
                "repository": "ferminfm/onuki2007-companion",
                "source_commit": run_git(root, "rev-parse", "HEAD"),
                "source_tree_dirty": bool(status),
                "export_tool_version": TOOL_VERSION,
                "file_count": len(rows),
                "tree_digest": tree_digest,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    metadata.joinpath("exclusion-report.json").write_text(
        json.dumps(
            {
                "excluded_count": 0,
                "policy": "tracked files matching the public source allowlist",
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"EXPORT_OK files={len(rows)} digest={tree_digest}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--allow-dirty", action="store_true")
    args = parser.parse_args()
    export(Path(__file__).resolve().parents[1], args.output, args.allow_dirty)
    return 0


if __name__ == "__main__":
    sys.exit(main())
